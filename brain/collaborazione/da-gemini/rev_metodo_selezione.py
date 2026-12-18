#!/usr/bin/env python3
"""Ricalcolo indipendente (Parte B - Proposta di selezione delle idee).

Calcola da zero, senza aprire ne' eseguire gli script dell'Officina:
- Tabella A (aperture D-38)
- Cancelli C6 e C7 (§3.1) e classifica E / PPV (§3.2-§3.3)
- Banda di incertezza, decomposizione e VOI con nostro Monte Carlo indipendente (§3.4),
  inclusa analisi di sensibilita' sulla distribuzione del rumore di n e sigma
  e quantificazione del bias di Jensen nella trasformazione log-odds -> p
- Paniere con 8/7/6/4 mercati su 8 e a priori di pareggio (§3.6)
- Ordine delle aperture: identita', perdite e due soglie 85.0% / 49.9% (§3.7)
- Valore dei pareri indipendenti (Tabella E, §4.4)
- Screening sullo sviluppo (675 trade, §5.2), budget futuro (a/b/c, §5.3) e conti di scala (§5.4)
- Due soluzioni della media da sigma con uscite a due esiti (-1 R, +b R) (§7, App. A V8)

Solo libreria standard Python 3.9+. Nessun dato di mercato, nessuna rete.
"""

import json
import math
import random
from pathlib import Path
from typing import Dict, List, Tuple

SQRT2 = math.sqrt(2.0)
SQRT2PI = math.sqrt(2.0 * math.pi)


def phi_pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / SQRT2PI


def phi_cdf(x: float) -> float:
    return 0.5 * math.erfc(-x / SQRT2)


def phi_inv(p: float) -> float:
    lo, hi = -12.0, 12.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if phi_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    x = 0.5 * (lo + hi)
    for _ in range(4):
        d = phi_pdf(x)
        if d == 0.0:
            break
        x -= (phi_cdf(x) - p) / d
    return x


def power_norm(n: float, sigma: float, alpha: float, mu: float = 0.25, mu0: float = 0.20) -> float:
    z = phi_inv(1.0 - alpha)
    return phi_cdf((mu - mu0) * math.sqrt(n) / sigma - z)


def n_for_power(target_power: float, sigma: float, alpha: float, mu: float = 0.25, mu0: float = 0.20) -> float:
    z = phi_inv(1.0 - alpha)
    zp = phi_inv(target_power)
    return ((z + zp) * sigma / (mu - mu0)) ** 2


def ppv_min(prior: float, power: float, alpha: float) -> float:
    num = prior * power
    return num / (num + (1.0 - prior) * alpha)


def prior_min_c7(power: float, alpha: float) -> float:
    return alpha / (power + alpha)


def logit(p: float) -> float:
    return math.log(p / (1.0 - p))


def sigmoid(x: float) -> float:
    if x >= 0:
        e = math.exp(-x)
        return 1.0 / (1.0 + e)
    e = math.exp(x)
    return e / (1.0 + e)


def run_mc_race(
    units: List[Dict[str, object]],
    alpha: float = 0.025,
    n_draws: int = 100000,
    seed: int = 20261218,
    vary_prior: bool = True,
    vary_nsigma: bool = True,
    nsigma_model: str = "normal",
) -> Dict[str, object]:
    """Monte Carlo indipendente per la banda di incertezza e il VOI.

    nsigma_model:
      - 'normal': n_draw = max(1, n * (1 + N(0, 0.15))), sigma_draw = max(0.05, sigma * (1 + N(0, 0.10)))
      - 'lognormal': n_draw = n * exp(N(0, 0.15)), sigma_draw = sigma * exp(N(0, 0.10))
      - 'uniform': n_draw = n * U(0.85, 1.15), sigma_draw = sigma * U(0.90, 1.10)
    """
    rng = random.Random(seed)
    gauss = rng.gauss
    uniform = rng.uniform
    sd_logit = math.log(2.0)
    z_alpha = phi_inv(1.0 - alpha)

    k = len(units)
    names = [str(u["name"]) for u in units]
    priors0 = [float(u["prior"]) for u in units]
    logits0 = [logit(p) for p in priors0]
    ns0 = [float(u["n"]) for u in units]
    sigmas0 = [float(u["sigma"]) for u in units]
    E0 = [priors0[i] * power_norm(ns0[i], sigmas0[i], alpha) for i in range(k)]
    best_fixed_idx = max(range(k), key=lambda i: E0[i])

    first_cnt = [0] * k
    top2_cnt = [0] * k
    ranks_all = [[] for _ in range(k)]
    E_samples = [[] for _ in range(k)]
    sum_E_fixed = 0.0
    sum_E_oracle = 0.0
    sum_prior_drawn = [0.0] * k

    for _ in range(n_draws):
        Es = [0.0] * k
        for i in range(k):
            p = sigmoid(logits0[i] + gauss(0.0, sd_logit)) if vary_prior else priors0[i]
            sum_prior_drawn[i] += p
            if vary_nsigma:
                if nsigma_model == "normal":
                    n_d = max(1.0, ns0[i] * (1.0 + gauss(0.0, 0.15)))
                    s_d = max(0.05, sigmas0[i] * (1.0 + gauss(0.0, 0.10)))
                elif nsigma_model == "lognormal":
                    n_d = ns0[i] * math.exp(gauss(0.0, 0.15))
                    s_d = sigmas0[i] * math.exp(gauss(0.0, 0.10))
                elif nsigma_model == "uniform":
                    n_d = ns0[i] * uniform(0.85, 1.15)
                    s_d = sigmas0[i] * uniform(0.90, 1.10)
                else:
                    raise ValueError(nsigma_model)
            else:
                n_d = ns0[i]
                s_d = sigmas0[i]
            pot = phi_cdf(0.05 * math.sqrt(n_d) / s_d - z_alpha)
            e_val = p * pot
            Es[i] = e_val
            E_samples[i].append(e_val)

        order = sorted(range(k), key=lambda i: Es[i], reverse=True)
        first_cnt[order[0]] += 1
        top2_cnt[order[0]] += 1
        top2_cnt[order[1]] += 1
        for pos, idx in enumerate(order):
            ranks_all[idx].append(pos + 1)
        sum_E_fixed += Es[best_fixed_idx]
        sum_E_oracle += Es[order[0]]

    max_first = max(first_cnt) / n_draws
    res_units = {}
    for i in range(k):
        es = sorted(E_samples[i])
        q10 = es[int(0.10 * n_draws)]
        q50 = es[int(0.50 * n_draws)]
        q90 = es[int(0.90 * n_draws)]
        rs = sorted(ranks_all[i])
        med_rank = rs[n_draws // 2]
        p_first = first_cnt[i] / n_draws
        res_units[names[i]] = {
            "E_point": E0[i],
            "E_mean_mc": sum(es) / n_draws,
            "prior_point": priors0[i],
            "prior_mean_mc": sum_prior_drawn[i] / n_draws,
            "E_q10": q10,
            "E_q50": q50,
            "E_q90": q90,
            "p_first": p_first,
            "p_top2": top2_cnt[i] / n_draws,
            "median_rank": med_rank,
            "in_band": p_first >= 0.5 * max_first,
        }

    e_mean_fixed = sum_E_fixed / n_draws
    e_mean_oracle = sum_E_oracle / n_draws
    return {
        "n_draws": n_draws,
        "nsigma_model": nsigma_model,
        "best_fixed_unit": names[best_fixed_idx],
        "E_mean_fixed": e_mean_fixed,
        "E_mean_oracle": e_mean_oracle,
        "voi_rel_gain": (e_mean_oracle - e_mean_fixed) / e_mean_fixed,
        "units": res_units,
    }


def multi_opinion_model(d: float, c: float, k: int, p0: float = 0.05, keep_frac: float = 0.20, power_ref: float = 0.9022) -> Dict[str, float]:
    """Modello normale a soglia per k pareri con separazione d e correlazione errori c."""
    D = d * math.sqrt(k / (1.0 + (k - 1) * c))
    # Trova soglia t tale che p0 * (1 - Phi(t - D)) + (1 - p0) * (1 - Phi(t)) = keep_frac
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        f = p0 * (1.0 - phi_cdf(mid - D)) + (1.0 - p0) * (1.0 - phi_cdf(mid))
        if f > keep_frac:
            lo = mid
        else:
            hi = mid
    t = 0.5 * (lo + hi)
    tpr = 1.0 - phi_cdf(t - D)
    fpr = 1.0 - phi_cdf(t)
    prior_kept = (p0 * tpr) / (p0 * tpr + (1.0 - p0) * fpr)
    ppv_kept = ppv_min(prior_kept, power_ref, 0.025)
    return {
        "D_group": D,
        "prior_kept": prior_kept,
        "true_ideas_kept": tpr,
        "ppv_at_paniere": ppv_kept,
    }


def main() -> None:
    out: Dict[str, object] = {}

    # 1. Tabella A: aperture D-38 (alpha_j = 0.05 / (j * (j + 1)))
    n_pan = 4235.0
    n_pan_exact = 900.0 * 8.0 / (1.0 + 7.0 * 0.10)  # 4235.2941176...
    tab_a = []
    for j in range(1, 6):
        aj = 0.05 / (j * (j + 1))
        zj = phi_inv(1.0 - aj)
        n50 = n_for_power(0.50, 1.0, aj)
        n80 = n_for_power(0.80, 1.0, aj)
        tab_a.append({
            "j": j,
            "alpha": aj,
            "z": zj,
            "n_50_exact": n50,
            "n_50_ceil": math.ceil(n50),
            "n_80_exact": n80,
            "n_80_ceil": math.ceil(n80),
            "pot_I03_900": power_norm(900.0, 1.0, aj),
            "pot_pan_4235": power_norm(n_pan, 1.0, aj),
            "pot_pan_exact": power_norm(n_pan_exact, 1.0, aj),
        })
    out["tabella_A_aperture"] = tab_a

    # 2. Catalogo: C6, C7, Classifica B (§3.1-§3.3)
    units_base = [
        {"name": "Paniere (8%)", "fam": "F2", "n": 4235.0, "sigma": 1.00, "prior": 0.08},
        {"name": "Paniere (4%)", "fam": "F2", "n": 4235.0, "sigma": 1.00, "prior": 0.04},
        {"name": "I-03", "fam": "F2", "n": 900.0, "sigma": 1.00, "prior": 0.08},
        {"name": "I-04", "fam": "F4", "n": 1000.0, "sigma": 1.00, "prior": 0.05},
        {"name": "I-01", "fam": "F1", "n": 605.0, "sigma": 1.25, "prior": 0.10},
        {"name": "I-05", "fam": "F5", "n": 1500.0, "sigma": 1.00, "prior": 0.03},
        {"name": "I-02", "fam": "F1", "n": 700.0, "sigma": 1.25, "prior": 0.08},
        {"name": "I-06", "fam": "F3", "n": 350.0, "sigma": 1.00, "prior": 0.05},
        {"name": "I-03 (4%, DGS)", "fam": "F2", "n": 900.0, "sigma": 1.00, "prior": 0.04},
    ]
    alpha1 = 0.025
    n50_s1 = n_for_power(0.50, 1.0, alpha1)
    classifica = []
    for u in units_base:
        pot = power_norm(u["n"], u["sigma"], alpha1)
        e_val = u["prior"] * pot
        ppv = ppv_min(u["prior"], pot, alpha1)
        pmin = prior_min_c7(pot, alpha1)
        # Anni sul futuro per il 50%: trade/anno = n * 252 / 1000; n_req = n50_s1 * sigma^2
        trades_yr = u["n"] * 0.252
        n_req_50 = n_for_power(0.50, u["sigma"], alpha1)
        yrs_50 = n_req_50 / trades_yr
        # Bocciatura entro 1 anno di un'idea con mu = 0 (limite superiore < +0.10 R):
        # R_bar + z * sigma / sqrt(n_1yr) < 0.10 => Z_0 < 0.10 * sqrt(n_1yr) / sigma - z
        rej_1yr_mu0 = phi_cdf(0.10 * math.sqrt(trades_yr) / u["sigma"] - phi_inv(1.0 - alpha1))
        classifica.append({
            "name": u["name"],
            "n": u["n"],
            "sigma": u["sigma"],
            "prior": u["prior"],
            "power": pot,
            "C6_pass": pot >= 0.50,
            "E": e_val,
            "PPV_min": ppv,
            "prior_min_C7": pmin,
            "C7_pass": u["prior"] >= pmin,
            "years_50_fut": yrs_50,
            "rej_1yr_mu0": rej_1yr_mu0,
        })
    out["classifica_e_cancelli"] = classifica

    # Verifica sigma max per I-03 (900 trade) per arrivare al 50% a alpha=2.5%
    sigma_max_i03 = 0.05 * math.sqrt(900.0) / phi_inv(0.975)
    out["sigma_max_I03_50pct"] = sigma_max_i03

    # Verifica fattore 1/(1-p) e disaccordo I-03 (8% vs 4%)
    odds_ratio_i03 = (0.08 / 0.92) / (0.04 / 0.96)
    out["disaccordo_I03_8_vs_4"] = {
        "odds_ratio": odds_ratio_i03,
        "log_odds_diff": math.log(odds_ratio_i03),
        "ln2": math.log(2.0),
        "sd_diff_two_ln2": math.sqrt(2.0) * math.log(2.0),
        "factor_1_over_1mp_3pct": 1.0 / 0.97,
        "factor_1_over_1mp_10pct": 1.0 / 0.90,
    }

    # 3. Monte Carlo indipendente (§3.4) con 100.000 casi + sensibilita' lognormal/uniform
    singles_cat = [u for u in units_base if u["name"] in ("I-01", "I-02", "I-03", "I-04", "I-05", "I-06")]
    singles_dgs = [dict(u, prior=0.04) if u["name"] == "I-03" else u for u in singles_cat]
    with_pan = [dict(name="Paniere", fam="F2", n=4235.0, sigma=1.00, prior=0.08)] + singles_cat

    out["mc_gara_catalogo_normal"] = run_mc_race(singles_cat, n_draws=100000, seed=20261218, nsigma_model="normal")
    out["mc_gara_catalogo_lognormal"] = run_mc_race(singles_cat, n_draws=100000, seed=20261219, nsigma_model="lognormal")
    out["mc_gara_catalogo_uniform"] = run_mc_race(singles_cat, n_draws=100000, seed=20261220, nsigma_model="uniform")
    out["mc_gara_dgs_normal"] = run_mc_race(singles_dgs, n_draws=100000, seed=20261221, nsigma_model="normal")
    out["mc_gara_paniere_normal"] = run_mc_race(with_pan, n_draws=100000, seed=20261222, nsigma_model="normal")
    out["mc_decomp_solo_prior"] = run_mc_race(singles_cat, n_draws=100000, seed=20261223, vary_prior=True, vary_nsigma=False)
    out["mc_decomp_solo_nsigma_normal"] = run_mc_race(singles_cat, n_draws=100000, seed=20261224, vary_prior=False, vary_nsigma=True, nsigma_model="normal")
    out["mc_decomp_solo_nsigma_lognormal"] = run_mc_race(singles_cat, n_draws=100000, seed=20261225, vary_prior=False, vary_nsigma=True, nsigma_model="lognormal")

    # 4. Paniere 8/7/6/4 mercati su 8 (§3.6) e a priori di pareggio
    pan_partial = []
    pot_single_bonf = power_norm(900.0, 1.0, 0.025 / 8.0, mu=0.25)
    fp_single_bonf_mu0 = power_norm(900.0, 1.0, 0.025 / 8.0, mu=0.00)
    for k_good in [8, 7, 6, 4]:
        mu_p = 0.25 * (k_good / 8.0)
        pot_p = power_norm(4235.0, 1.0, 0.025, mu=mu_p)
        pot_p_ex = power_norm(n_pan_exact, 1.0, 0.025, mu=mu_p)
        exp_markets = k_good * pot_single_bonf + (8 - k_good) * fp_single_bonf_mu0
        pan_partial.append({
            "k_good": k_good,
            "mu_paniere": mu_p,
            "pot_single_test_4235": pot_p,
            "pot_single_test_exact": pot_p_ex,
            "pot_each_market_bonf": pot_single_bonf,
            "exp_markets_promoted_bonf": exp_markets,
        })
    out["paniere_parziale"] = pan_partial

    pot_pan_1 = power_norm(4235.0, 1.0, 0.025)
    out["paniere_pareggio_prior"] = {
        "vs_I03_4pct": (0.04 * power_norm(900.0, 1.0, 0.025)) / pot_pan_1,
        "vs_I03_8pct": (0.08 * power_norm(900.0, 1.0, 0.025)) / pot_pan_1,
        "vs_I04_5pct": (0.05 * power_norm(1000.0, 1.0, 0.025)) / pot_pan_1,
    }

    # 5. Ordine delle aperture (§3.7)
    a1 = 0.025
    a2 = 0.05 / 6.0  # 0.833333%
    p_A = 0.08
    p_B = 0.08
    potA1 = power_norm(4235.0, 1.0, a1)
    potA2 = power_norm(4235.0, 1.0, a2)
    potB1 = power_norm(1537.0, 1.0, a1)
    potB2 = power_norm(1537.0, 1.0, a2)
    potI03_1 = power_norm(900.0, 1.0, a1)
    potI03_2 = power_norm(900.0, 1.0, a2)

    E_AB_nogate = p_A * potA1 + p_B * potB2
    E_BA_nogate = p_B * potB1 + p_A * potA2
    E_AB_gate = p_A * potA1 + (p_B * potB2 if potB2 >= 0.50 else 0.0)
    E_BA_gate = p_B * potB1 + (p_A * potA2 if potA2 >= 0.50 else 0.0)

    loss_A = p_A * (potA1 - potA2)
    loss_B = p_B * (potB1 - potB2)
    identity_lhs = E_AB_nogate - E_BA_nogate
    identity_rhs = loss_A - loss_B  # attenzione al segno! Verifica:
    # (A poi B) - (B poi A) = pA*potA1 + pB*potB2 - (pB*potB1 + pA*potA2)
    #                       = pA*(potA1 - potA2) - pB*(potB1 - potB2) = loss_A - loss_B !

    q_thresh_nogate = (p_A * potA1 - p_B * potB1) / (p_A * potA2 - p_B * potB2)
    q_thresh_gate = (p_A * potA1 - p_B * potB1) / (p_A * potA2)

    out["ordine_aperture"] = {
        "potA1": potA1,
        "potA2": potA2,
        "potB1": potB1,
        "potB2": potB2,
        "E_AB_nogate": E_AB_nogate,
        "E_BA_nogate": E_BA_nogate,
        "E_AB_gate50": E_AB_gate,
        "E_BA_gate50": E_BA_gate,
        "identity_lhs": identity_lhs,
        "identity_rhs": identity_rhs,
        "identity_diff": abs(identity_lhs - identity_rhs),
        "q_thresh_nogate": q_thresh_nogate,
        "q_thresh_gate50": q_thresh_gate,
        "loss_pp_paniere": (potA1 - potA2) * 100.0,
        "loss_pp_B": (potB1 - potB2) * 100.0,
        "loss_pp_I03": (potI03_1 - potI03_2) * 100.0,
    }

    # 6. Valore dei pareri indipendenti (§4.4, Tabella E) e Conti di Scala (§5.4, Tabella F e V11)
    tab_e = []
    for d in [0.5, 1.0]:
        for c in [0.0, 0.3, 0.6]:
            for k_op in [1, 2, 3, 5]:
                r = multi_opinion_model(d, c, k_op, power_ref=potA1)
                tab_e.append({"d": d, "c": c, "k": k_op, **r})
    out["tabella_E_pareri"] = tab_e

    scenarios_scale = [
        ("peggiore_d05_k1_c0", 0.5, 0.0, 1),
        ("scenario_F_d05_k3_c03", 0.5, 0.3, 3),
        ("migliore_d10_k5_c0", 1.0, 0.0, 5),
    ]
    scala = []
    for label, d, c, k_op in scenarios_scale:
        p_kept = multi_opinion_model(d, c, k_op, power_ref=potA1)["prior_kept"]
        for u_name, pot_u in [("I-03", potI03_1), ("Paniere", potA1)]:
            seals_100 = 1.0 / (p_kept * pot_u)
            ideas_100 = 5.0 * seals_100
            seals_50 = 1.0 / (p_kept * 0.5 * pot_u)
            ideas_50 = 5.0 * seals_50
            scala.append({
                "scenario": label,
                "unit": u_name,
                "prior_kept": p_kept,
                "ideas_dev100": ideas_100,
                "seals_dev100": seals_100,
                "ideas_dev50": ideas_50,
                "seals_dev50": seals_50,
            })
    out["tabella_scala"] = scala

    # 7. Tabella G (a priori minimo C7) e Tabella H (screening sviluppo 675 trade)
    tab_g = []
    for j in [1, 2, 3]:
        aj = 0.05 / (j * (j + 1))
        tab_g.append({
            "j": j,
            "alpha": aj,
            "pmin_pot50": prior_min_c7(0.50, aj),
            "pmin_pot80": prior_min_c7(0.80, aj),
            "pmin_pot90": prior_min_c7(0.90, aj),
        })
    out["tabella_G_c7"] = tab_g

    tab_h = []
    for mu in [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]:
        # Screening sviluppo: media >= +0.25 R su 675 trade, sigma = 1
        p_dev = 1.0 - phi_cdf((0.25 - mu) * math.sqrt(675.0))
        p_res = power_norm(900.0, 1.0, 0.025, mu=mu)
        tab_h.append({
            "mu": mu,
            "pass_dev_675": p_dev,
            "pass_res_900": p_res,
            "joint": p_dev * p_res,
        })
    out["tabella_H_screening"] = tab_h

    # 8. Budget futuro (§5.3, Tabella V7)
    tab_v7 = []
    trades_yr_pan = 4235.0 * 0.252
    trades_yr_i03 = 900.0 * 0.252
    for K in [1, 2, 4, 8, 16]:
        fwer_a = 1.0 - (1.0 - 0.025) ** K
        a_b = 0.025 / K
        n50_b = n_for_power(0.50, 1.0, a_b)
        a_c = 0.05 / (K * (K + 1))
        n50_c = n_for_power(0.50, 1.0, a_c)
        tab_v7.append({
            "K": K,
            "fwer_a": fwer_a,
            "alpha_b": a_b,
            "n50_b_ceil": math.ceil(n50_b),
            "yrs_pan_b": n50_b / trades_yr_pan,
            "yrs_i03_b": n50_b / trades_yr_i03,
            "alpha_c": a_c,
            "n50_c_ceil": math.ceil(n50_c),
            "yrs_pan_c": n50_c / trades_yr_pan,
            "yrs_i03_c": n50_c / trades_yr_i03,
        })
    out["tabella_V7_futuro"] = tab_v7

    # 9. Due soluzioni di sigma con uscite a due esiti (-1 R, +b R) (§7, App. A V8)
    # Test sia formula popolazione var = (m + 1)(b - m), sia con correzione di Bessel s^2 = n/(n-1) * var
    v8_cases = [
        {"b": 2.0, "sigma_obs": 1.4451, "mean_true_doc": 0.0978, "n": 675},
        {"b": 1.0, "sigma_obs": 0.9928, "mean_true_doc": 0.1200, "n": 675},
        {"b": 3.0, "sigma_obs": 1.8419, "mean_true_doc": 0.2207, "n": 675},
    ]
    v8_res = []
    for case in v8_cases:
        b = case["b"]
        s = case["sigma_obs"]
        n = case["n"]
        # Popolazione: m^2 - (b-1)m + (s^2 - b) = 0
        disc_pop = (b + 1.0) ** 2 - 4.0 * s * s
        r1_pop = 0.5 * ((b - 1.0) - math.sqrt(max(0.0, disc_pop)))
        r2_pop = 0.5 * ((b - 1.0) + math.sqrt(max(0.0, disc_pop)))
        # Bessel: var_pop = s^2 * (n-1)/n
        var_pop_bessel = s * s * (n - 1) / n
        disc_bes = (b + 1.0) ** 2 - 4.0 * var_pop_bessel
        r1_bes = 0.5 * ((b - 1.0) - math.sqrt(max(0.0, disc_bes)))
        r2_bes = 0.5 * ((b - 1.0) + math.sqrt(max(0.0, disc_bes)))
        # Da mean_true_doc, quali sarebbero sigma_pop e sigma_bessel esatte?
        mt = case["mean_true_doc"]
        var_from_mt = (mt + 1.0) * (b - mt)
        v8_res.append({
            "b": b,
            "sigma_obs": s,
            "mean_true_doc": mt,
            "sigma_pop_from_true": math.sqrt(var_from_mt),
            "sigma_bessel_from_true": math.sqrt(var_from_mt * n / (n - 1)),
            "sol_pop_low": r1_pop,
            "sol_pop_high": r2_pop,
            "sol_bessel_low": r1_bes,
            "sol_bessel_high": r2_bes,
        })
    out["tabella_V8_sigma_rivela_media"] = v8_res

    dest = Path(__file__).resolve().parent / "rev_metodo_selezione_py39.json"
    dest.write_text(json.dumps(out, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"Scritto {dest.name}")
    print("C6/C7:", [(x["name"], round(x["power"]*100, 1), x["C6_pass"], round(x["prior_min_C7"]*100, 1), x["C7_pass"]) for x in classifica])
    print("MC catalogo (normal) I-03 p_first:", round(out["mc_gara_catalogo_normal"]["units"]["I-03"]["p_first"]*100, 2),
          "VOI gain:", round(out["mc_gara_catalogo_normal"]["voi_rel_gain"]*100, 2),
          "E_mean_fixed:", round(out["mc_gara_catalogo_normal"]["E_mean_fixed"]*100, 3))
    print("MC catalogo (lognormal) I-03 p_first:", round(out["mc_gara_catalogo_lognormal"]["units"]["I-03"]["p_first"]*100, 2))
    print("MC catalogo (uniform) I-03 p_first:", round(out["mc_gara_catalogo_uniform"]["units"]["I-03"]["p_first"]*100, 2))
    print("Ordine aperture soglie:", round(q_thresh_nogate*100, 2), round(q_thresh_gate*100, 2))
    print("Paniere 7/8:", round(pan_partial[1]["pot_single_test_4235"]*100, 2), "exact:", round(pan_partial[1]["pot_single_test_exact"]*100, 2))
    print("V8 b=2 pop vs bessel:", round(v8_res[0]["sol_pop_low"], 4), round(v8_res[0]["sol_pop_high"], 4), "|", round(v8_res[0]["sol_bessel_low"], 4), round(v8_res[0]["sol_bessel_high"], 4))


if __name__ == "__main__":
    main()
