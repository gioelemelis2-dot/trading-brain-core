#!/usr/bin/env python3
"""Controlli quantitativi supplementari della revisione indipendente (Parti A, B, C).

Calcola:
A1. Disallineamento di sigma nella regola di futilita' (M36): sigma_plan vs sigma_vera.
A2. Confronto di disegni alternativi a 36 mesi: M36 (36 letture OBF), Q36 (12 letture OBF),
    S36 (6 letture semestrali OBF), G36 (futilita' trimestrale/mensile + sola lettura finale a 1.96),
    F36 (lettura unica).
B1. Probabilita' che 3 stimatori indipendenti N(0, (ln 2)^2) nei log-odds attivino la soglia di
    disaccordo del fattore 4 sulle quote (§4.3 punto 4) per solo rumore casuale.
C1. Verifica statica AST dei valori/dipendenze sfuggiti a scansione.py sui sorgenti 273eab5.

Solo libreria standard Python 3.9+. Nessun import di moduli `brain`, nessuna rete, nessun dato.
"""

import ast
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rev_metodo_orizzonte as O  # noqa: E402


def eval_mismatched_futility(
    months: int,
    tpm: float,
    sigma_true: float,
    sigma_plan: float,
    mu: float,
    c: float,
    step_months: int = 1,
    fut_start: int = 6,
    fut_cp: float = 0.10,
    early_efficacy: bool = True,
) -> dict:
    """Valuta un disegno sequenziale dove la soglia di futilita' al mese k e' fissata usando
    sigma_plan (non sigma_true), mentre i dati reali hanno varianza sigma_true^2."""
    look_months = list(range(step_months, months + 1, step_months))
    K = len(look_months)
    n_trades = [m * tpm for m in look_months]
    infos_true = [n / (sigma_true * sigma_true) for n in n_trades]
    infos_plan = [n / (sigma_plan * sigma_plan) for n in n_trades]

    if early_efficacy:
        zu = [c * math.sqrt(months / m) for m in look_months]
    else:
        zu = [None] * (K - 1) + [c]
    z_fin = zu[-1]

    # Soglia di futilita' espressa in scala Z_k = (R_bar - 0.20) / (sigma_true / sqrt(n_k)):
    # Se la regola usa la media campionaria R_bar e assume sigma_plan per la potenza condizionale:
    # R_bar - 0.20 < (sigma_plan / n_k) * (z_fin * sqrt(n_K) - (0.05/sigma_plan)*(n_K - n_k) + z_cp * sqrt(n_K - n_k))
    # Dividendo per (sigma_true / sqrt(n_k)) si ottiene la soglia in Z_k vero!
    z_cp = O.phi_inv(fut_cp)
    nK = n_trades[-1]
    zl = [None] * K
    for idx, m in enumerate(look_months[:-1]):
        if m >= fut_start and n_trades[idx] >= 100.0:
            nk = n_trades[idx]
            rem_n = nK - nk
            r_minus_020_thresh = (sigma_plan / nk) * (
                z_fin * math.sqrt(nK) - (0.05 / sigma_plan) * rem_n + z_cp * math.sqrt(rem_n)
            )
            zl[idx] = r_minus_020_thresh / (sigma_true / math.sqrt(nk))

    res = O.eval_sequential_gl(infos_true, zu, zl, delta=(mu - 0.20), n_nodes=6)
    exp_m = 0.0
    for idx, m in enumerate(look_months[:-1]):
        exp_m += m * (res["prob_prom_by_look"][idx] + res["prob_fut_by_look"][idx])
    p_fin = max(0.0, 1.0 - sum(res["prob_prom_by_look"][:-1]) - sum(res["prob_fut_by_look"][:-1]))
    exp_m += look_months[-1] * p_fin
    return {
        "prom": res["prom"],
        "fut": res["fut"],
        "expected_months": exp_m,
        "prom_by_12": sum(p for m, p in zip(look_months, res["prob_prom_by_look"]) if m <= 12),
        "prom_by_24": sum(p for m, p in zip(look_months, res["prob_prom_by_look"]) if m <= 24),
    }


def main() -> None:
    tpm = O.eff_trades_per_month(8, 0.10, 18.9)
    c36 = O.find_wt_constant(36, 0.025, 0.0, n_nodes=6)
    c12 = O.find_wt_constant(12, 0.025, 0.0, n_nodes=6)
    c6 = O.find_wt_constant(6, 0.025, 0.0, n_nodes=6)
    c36_half = O.find_wt_constant(36, 0.0125, 0.0, n_nodes=6)
    c6_half = O.find_wt_constant(6, 0.0125, 0.0, n_nodes=6)

    out = {}

    # A1. Disallineamento sigma_plan vs sigma_true su M36
    out["A1_sigma_mismatch_M36"] = {
        "true_125_plan_125": eval_mismatched_futility(36, tpm, 1.25, 1.25, 0.25, c36),
        "true_125_plan_100": eval_mismatched_futility(36, tpm, 1.25, 1.00, 0.25, c36),
        "true_100_plan_100": eval_mismatched_futility(36, tpm, 1.00, 1.00, 0.25, c36),
        "true_100_plan_125": eval_mismatched_futility(36, tpm, 1.00, 1.25, 0.25, c36),
        "true_125_plan_100_mu0": eval_mismatched_futility(36, tpm, 1.25, 1.00, 0.00, c36),
    }

    # A2. Confronto disegni a 36 mesi (M36, Q36, S36 semestrale, G36_q futilita' trimestrale + finale 1.96, F36)
    designs_36 = {}
    for name, step, c_val, early in [
        ("M36_OBF_36looks", 1, c36, True),
        ("Q36_OBF_12looks", 3, c12, True),
        ("S36_OBF_6looks", 6, c6, True),
        ("G36_fut_trim_fin196", 3, O.phi_inv(0.975), False),
        ("G36_fut_mens_fin196", 1, O.phi_inv(0.975), False),
    ]:
        designs_36[name] = {
            "c_final": c_val,
            "prom_025_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.25, c_val, step_months=step, early_efficacy=early)["prom"],
            "prom_025_s125": eval_mismatched_futility(36, tpm, 1.25, 1.25, 0.25, c_val, step_months=step, early_efficacy=early)["prom"],
            "months_000_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.00, c_val, step_months=step, early_efficacy=early)["expected_months"],
            "months_025_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.25, c_val, step_months=step, early_efficacy=early)["expected_months"],
            "months_030_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.30, c_val, step_months=step, early_efficacy=early)["expected_months"],
            "fp_020_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.20, c_val, step_months=step, early_efficacy=early)["prom"],
        }
    # Aggiungi S36 con quota divisa 1.25%
    designs_36["S36_OBF_6looks_alpha0125"] = {
        "c_final": c6_half,
        "prom_025_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.25, c6_half, step_months=6, early_efficacy=True)["prom"],
        "prom_025_s125": eval_mismatched_futility(36, tpm, 1.25, 1.25, 0.25, c6_half, step_months=6, early_efficacy=True)["prom"],
    }
    designs_36["M36_OBF_36looks_alpha0125"] = {
        "c_final": c36_half,
        "prom_025_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.25, c36_half, step_months=1, early_efficacy=True)["prom"],
        "prom_025_s125": eval_mismatched_futility(36, tpm, 1.25, 1.25, 0.25, c36_half, step_months=1, early_efficacy=True)["prom"],
    }
    # Aggiungi G36 con quota divisa 1.25%
    z_half = O.phi_inv(1.0 - 0.0125)
    designs_36["G36_fut_trim_fin224_alpha0125"] = {
        "c_final": z_half,
        "prom_025_s1": eval_mismatched_futility(36, tpm, 1.0, 1.0, 0.25, z_half, step_months=3, early_efficacy=False)["prom"],
        "prom_025_s125": eval_mismatched_futility(36, tpm, 1.25, 1.25, 0.25, z_half, step_months=3, early_efficacy=False)["prom"],
    }
    out["A2_confronto_disegni_36m"] = designs_36

    # B1. Probabilita' che 3 stimatori indipendenti N(0, (ln 2)^2) attivino disaccordo fattore 4 (range > ln 4 = 2*ln 2)
    rng = random.Random(20261218)
    n_mc = 200000
    hits_3 = 0
    hits_5 = 0
    for _ in range(n_mc):
        xs3 = [rng.gauss(0.0, 1.0) for _ in range(3)]
        if max(xs3) - min(xs3) > 2.0:  # ln(4) / ln(2) = 2.0
            hits_3 += 1
        xs5 = [rng.gauss(0.0, 1.0) for _ in range(5)]
        if max(xs5) - min(xs5) > 2.0:
            hits_5 += 1
    out["B1_disaccordo_fattore_4_per_rumore"] = {
        "n_mc": n_mc,
        "p_trigger_k3_sd_ln2": hits_3 / n_mc,
        "p_trigger_k5_sd_ln2": hits_5 / n_mc,
    }

    # C1. Verifica statica AST dei valori sfuggiti a scansione.py sui sorgenti 273eab5
    root = Path(__file__).resolve().parents[3]
    missed = {}
    # 1) timedelta con keyword args in orb_londra.py e dukascopy.py
    for rel in ["brain/laboratorio/simulatori/orb_londra.py", "brain/dati/pipeline/dukascopy.py"]:
        src = (root / rel).read_text(encoding="utf-8")
        tree = ast.parse(src)
        kw_td = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func.id if isinstance(node.func, ast.Name) else node.func.attr if isinstance(node.func, ast.Attribute) else ""
                if fn in ("timedelta", "time", "date") and not node.args and node.keywords:
                    kw_td.append({"lineno": node.lineno, "expr": ast.get_source_segment(src, node)})
        missed[f"keyword_only_datetime_calls_in_{Path(rel).name}"] = sorted(kw_td, key=lambda x: x["lineno"])

    # 2) argparse add_argument default="XAUUSD" in dukascopy.py
    src_dk = (root / "brain/dati/pipeline/dukascopy.py").read_text(encoding="utf-8")
    tree_dk = ast.parse(src_dk)
    arg_defs = []
    for node in ast.walk(tree_dk):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "add_argument":
            seg = ast.get_source_segment(src_dk, node) or ""
            if "XAUUSD" in seg or "default=" in seg:
                arg_defs.append({"lineno": node.lineno, "expr": " ".join(seg.split())})
    missed["dukascopy_argparse_defaults"] = sorted(arg_defs, key=lambda x: x["lineno"])

    # 3) momento_intraday.py import da orb_londra
    src_mi = (root / "brain/laboratorio/simulatori/momento_intraday.py").read_text(encoding="utf-8")
    tree_mi = ast.parse(src_mi)
    mi_imp = []
    for node in ast.walk(tree_mi):
        if isinstance(node, ast.ImportFrom) and "orb_londra" in (node.module or ""):
            mi_imp.append({"lineno": node.lineno, "module": node.module, "names": [a.name for a in node.names]})
    missed["momento_intraday_orb_imports"] = mi_imp

    # 4) cause di lacuna in esegui_verifica.py (lacune_nei_dati)
    src_ev = (root / "brain/laboratorio/esecuzione/esegui_verifica.py").read_text(encoding="utf-8")
    tree_ev = ast.parse(src_ev)
    lacune_causes = []
    for node in ast.walk(tree_ev):
        if isinstance(node, ast.FunctionDef) and node.name == "lacune_nei_dati":
            for sub in ast.walk(node):
                if isinstance(sub, ast.Constant) and isinstance(sub.value, str) and sub.value in (
                    "vuoto", "record mancante", "senza scambi su un solo lato",
                    "spread indisponibile", "minuto contraddittorio", "prima_delle_0845"
                ):
                    lacune_causes.append({"lineno": sub.lineno, "value": sub.value})
    missed["esegui_verifica_lacune_literals"] = sorted(lacune_causes, key=lambda x: x["lineno"])

    # 5) avvio.py import di esegui_h002
    src_av = (root / "brain/laboratorio/esecuzione/avvio.py").read_text(encoding="utf-8")
    tree_av = ast.parse(src_av)
    av_imp = []
    for node in ast.walk(tree_av):
        if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("brain"):
            av_imp.append({"lineno": node.lineno, "module": node.module, "names": [a.name for a in node.names]})
    missed["avvio_brain_imports"] = sorted(av_imp, key=lambda x: x["lineno"])

    out["C1_missed_by_scansione"] = missed

    dest = Path(__file__).resolve().parent / "rev_metodo_controlli_extra_py39.json"
    dest.write_text(json.dumps(out, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"Scritto {dest.name}")
    print("A1 mismatch:", {k: round(v["prom"]*100, 2) for k, v in out["A1_sigma_mismatch_M36"].items()})
    print("A2 designs 36m (s1 / s125):", {k: (round(v["prom_025_s1"]*100, 2), round(v["prom_025_s125"]*100, 2)) for k, v in designs_36.items()})
    print("B1 disaccordo >4x:", out["B1_disaccordo_fattore_4_per_rumore"])
    print("C1 missed keys:", {k: len(v) for k, v in missed.items()})


if __name__ == "__main__":
    main()
