#!/usr/bin/env python3
"""Ricalcolo indipendente (Parte C - Nota sulle fondamenta della macchina v2).

Analisi PURAMENTE STATICA (solo ast.parse e lettura file di testo).
NON importa alcun modulo del progetto `brain` e NON esegue alcun codice del progetto.

Verifica in modo indipendente sul worktree corrente (commit 273eab5):
1. Perimetro sigillato della verifica (chiusura import da `esegui_verifica` + `avvio.py`),
   conteggio file e conteggio righe (splitlines).
2. Controllo statico se `avvio.py` importa altri moduli `brain.*` non coperti dalla chiusura.
3. Suddivisione nei 5 gruppi del §2.
4. Accoppiamento nascosto tramite `esegui_h002`: chiusura senza `esegui_h002`, diff dei file e
   righe, e grafo statico degli usi dei 6 nomi importati da `esegui_h002`.
5. Rilevazione statica dei 2 rifiuti espliciti e dei 24 nomi usati da `esegui_verifica.py`
   presi dai 3 moduli (`orb_londra`, `caricatore`, `esegui_h002`).

Solo libreria standard Python 3.9+. Nessuna rete, nessun dato di mercato.
"""

import ast
import hashlib
import json
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


def resolve_module_file(root: Path, mod: str) -> Optional[Path]:
    base = root / mod.replace(".", "/")
    py_file = base.with_suffix(".py")
    if py_file.is_file():
        return py_file
    init_file = base / "__init__.py"
    if init_file.is_file():
        return init_file
    return None


def static_brain_closure(
    root: Path,
    start_modules: List[str],
    skip_edge_from_to: Optional[Tuple[str, str]] = None,
) -> List[str]:
    """Chiusura statica degli import `brain.*` (inclusi __init__.py dei pacchetti attraversati).
    skip_edge_from_to: opzionale (modulo_sorgente, modulo_bersaglio_da_ignorare).
    """
    visited: Set[str] = set()
    queue: List[str] = list(start_modules)
    files: Set[Path] = set()

    while queue:
        mod = queue.pop()
        if mod in visited:
            continue
        visited.add(mod)

        parts = mod.split(".")
        for k in range(1, len(parts)):
            pkg_mod = ".".join(parts[:k])
            init_f = root.joinpath(*parts[:k]) / "__init__.py"
            if init_f.is_file():
                files.add(init_f)
                if pkg_mod not in visited:
                    queue.append(pkg_mod)

        f = resolve_module_file(root, mod)
        if f is None:
            continue
        files.add(f)

        pkg = mod if f.name == "__init__.py" else ".".join(parts[:-1])
        tree = ast.parse(f.read_text(encoding="utf-8"), filename=str(f))

        for node in ast.walk(tree):
            candidates: List[str] = []
            if isinstance(node, ast.Import):
                candidates = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                if node.level:
                    pkg_parts = pkg.split(".")
                    base_parts = pkg_parts[: len(pkg_parts) - (node.level - 1)]
                    target = ".".join(base_parts + ([node.module] if node.module else []))
                else:
                    target = node.module or ""
                if target:
                    candidates.append(target)
                    for alias in node.names:
                        if alias.name != "*":
                            candidates.append(f"{target}.{alias.name}")
            for cand in candidates:
                if not (cand == "brain" or cand.startswith("brain.")):
                    continue
                if skip_edge_from_to is not None:
                    src_skip, dst_skip = skip_edge_from_to
                    if mod == src_skip and (cand == dst_skip or cand.startswith(dst_skip + ".")):
                        continue
                if cand not in visited:
                    queue.append(cand)

    return sorted(f.relative_to(root).as_posix() for f in files)


def count_lines(path: Path) -> int:
    return len(path.read_text(encoding="utf-8").splitlines())


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def analyze_esegui_verifica_imports_and_uses(ev_path: Path) -> Dict[str, object]:
    """Analizza staticamente tutti gli import di `brain.*` in `esegui_verifica.py` e i nomi usati."""
    src = ev_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(ev_path))

    # Mappa alias locale -> (modulo_target, nome_originale_o_None_se_modulo)
    alias_module: Dict[str, str] = {}
    direct_from: Dict[str, List[Tuple[str, int]]] = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.startswith("brain."):
                    local = a.asname or a.name
                    alias_module[local] = a.name
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if node.level:
                base = ["brain", "laboratorio", "esecuzione"][: 3 - (node.level - 1)]
                mod = ".".join(base + ([mod] if mod else []))
            if not mod.startswith("brain"):
                continue
            for a in node.names:
                local = a.asname or a.name
                # Controlla se importa un sottomodulo (es. from ... import orb_londra as O)
                full_sub = f"{mod}.{a.name}"
                if a.name in ("orb_londra", "caricatore", "esegui_h002", "manifesto", "riserva", "sigillo", "verdetto_d31", "partizione_date", "valori"):
                    alias_module[local] = full_sub
                else:
                    direct_from.setdefault(mod, []).append((a.name, node.lineno))

    # Trova tutti gli accessi `alias.attr`
    attr_uses: Dict[str, Set[str]] = {mod: set() for mod in alias_module.values()}
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            if node.value.id in alias_module:
                attr_uses[alias_module[node.value.id]].add(node.attr)

    # Combina nomi usati per modulo (sia direct_from che attr_uses)
    combined: Dict[str, List[str]] = {}
    all_mods = sorted(set(list(attr_uses.keys()) + list(direct_from.keys())))
    for m in all_mods:
        names = set(attr_uses.get(m, set()))
        for nm, _ln in direct_from.get(m, []):
            names.add(nm)
        combined[m] = sorted(names)

    # Cerca i 2 rifiuti espliciti (confronti con "orb_londra" e "XAUUSD")
    explicit_refusals = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Compare):
            seg = ast.get_source_segment(src, node) or ""
            if "orb_londra" in seg or "XAUUSD" in seg:
                explicit_refusals.append({"lineno": node.lineno, "expr": seg})
    explicit_refusals.sort(key=lambda x: x["lineno"])

    return {
        "alias_to_module": alias_module,
        "direct_from_imports": {k: sorted(set(nm for nm, _ in v)) for k, v in direct_from.items()},
        "used_names_by_module": combined,
        "explicit_refusals": explicit_refusals,
    }


def analyze_esegui_h002_internal_reach(eh_path: Path, entry_names: List[str]) -> Dict[str, object]:
    """Analizza staticamente quali simboli top-level e moduli esterni sono raggiunti
    in `esegui_h002.py` a partire dai soli `entry_names` importati da `esegui_verifica.py`."""
    src = eh_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(eh_path))

    defs: Dict[str, ast.AST] = {}
    imports_alias: Dict[str, str] = {}

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            defs[node.name] = node
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    defs[t.id] = node
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            defs[node.target.id] = node
        elif isinstance(node, ast.Import):
            for a in node.names:
                imports_alias[a.asname or a.name] = a.name
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            if node.level:
                base = ["brain", "laboratorio", "esecuzione"][: 3 - (node.level - 1)]
                mod = ".".join(base + ([mod] if mod else []))
            for a in node.names:
                imports_alias[a.asname or a.name] = f"{mod}.{a.name}"

    visited_defs: Set[str] = set()
    queue = list(entry_names)
    external_refs: Set[str] = set()

    while queue:
        nm = queue.pop()
        if nm in visited_defs:
            continue
        if nm not in defs:
            continue
        visited_defs.add(nm)
        node = defs[nm]
        for sub in ast.walk(node):
            if isinstance(sub, ast.Attribute) and isinstance(sub.value, ast.Name):
                if sub.value.id in imports_alias:
                    external_refs.add(f"{imports_alias[sub.value.id]}.{sub.attr}")
            elif isinstance(sub, ast.Name):
                if sub.id in defs and sub.id not in visited_defs:
                    queue.append(sub.id)
                elif sub.id in imports_alias:
                    external_refs.add(imports_alias[sub.id])

    # Verifica anche dove e' usato `criteri` (alias K o simili) in tutto esegui_h002.py
    criteri_aliases = [k for k, v in imports_alias.items() if "criteri" in v]
    criteri_uses = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in criteri_aliases:
            criteri_uses.append(node.lineno)

    return {
        "entry_names": entry_names,
        "reachable_top_level_defs": sorted(visited_defs),
        "external_refs_from_reachable": sorted(external_refs),
        "criteri_aliases": criteri_aliases,
        "criteri_use_lines": sorted(set(criteri_uses)),
    }


def main() -> None:
    # Radice del repository ricavata da __file__ (brain/collaborazione/da-gemini/rev_metodo_fondamenta.py)
    root = Path(__file__).resolve().parents[3]
    out: Dict[str, object] = {}

    # 1. Perimetro sigillato (come impronte_codice: moduli_brain(esegui_verifica) + avvio.py)
    ev_mod = "brain.laboratorio.esecuzione.esegui_verifica"
    avvio_rel = "brain/laboratorio/esecuzione/avvio.py"

    closure_ev = static_brain_closure(root, [ev_mod])
    perimeter = sorted(set(closure_ev + [avvio_rel]))

    # Controllo: avvio.py ha import brain.* non presenti in closure_ev?
    closure_with_avvio = static_brain_closure(root, [ev_mod, "brain.laboratorio.esecuzione.avvio"])
    extra_from_avvio = sorted(set(closure_with_avvio) - set(perimeter))

    file_details = []
    total_lines = 0
    for rel in perimeter:
        p = root / rel
        n_ln = count_lines(p)
        total_lines += n_ln
        file_details.append({"file": rel, "lines": n_ln, "sha256": sha256_file(p)})

    out["perimetro"] = {
        "n_files_closure_ev": len(closure_ev),
        "n_files_perimeter_with_avvio": len(perimeter),
        "total_lines": total_lines,
        "extra_files_if_avvio_closure_followed": extra_from_avvio,
        "files": file_details,
    }

    # 2. Suddivisione nei 5 gruppi del §2 (assegnazione come descritta nella nota §2)
    groups_map = {
        "Generale": [
            "brain/laboratorio/esecuzione/riserva.py",
            "brain/laboratorio/esecuzione/sigillo.py",
            "brain/dati/pipeline/partizione_date.py",
            "brain/guardian/g0/valori.py",
            "brain/laboratorio/verdetto/verdetto_d31.py",
            "brain/laboratorio/studi/pilota_ia02.py",
            "brain/laboratorio/studi/collaudo_ia02.py",
            "brain/laboratorio/esecuzione/avvio.py",
            "brain/laboratorio/esecuzione/manifesto.py",
        ],
        "Misti": [
            "brain/laboratorio/esecuzione/esegui_verifica.py",
            "brain/laboratorio/esecuzione/caricatore.py",
            "brain/dati/pipeline/dukascopy.py",
            "brain/laboratorio/esecuzione/esegui_h002.py",
        ],
        "Eredita": [
            "brain/laboratorio/esecuzione/criteri.py",
            "brain/laboratorio/backtester/dsr.py",
            "brain/laboratorio/backtester/engine.py",
            "brain/laboratorio/backtester/events.py",
            "brain/laboratorio/backtester/portfolio.py",
            "brain/guardian/g0/strumenti.py",
            "brain/dati/pipeline/partitioning.py",
            "brain/laboratorio/backtester/__init__.py",
        ],
        "Contorno": [
            "brain/dati/pipeline/models.py",
            "brain/dati/pipeline/ingestion.py",
            "brain/guardian/g0/_toml.py",
            "brain/__init__.py",
            "brain/dati/__init__.py",
            "brain/dati/pipeline/__init__.py",
            "brain/guardian/__init__.py",
            "brain/guardian/g0/__init__.py",
            "brain/laboratorio/__init__.py",
            "brain/laboratorio/esecuzione/__init__.py",
            "brain/laboratorio/simulatori/__init__.py",
            "brain/laboratorio/studi/__init__.py",
            "brain/laboratorio/verdetto/__init__.py",
        ],
        "Adattatore_puro": [
            "brain/laboratorio/simulatori/orb_londra.py",
            "brain/dati/pipeline/calendario.py",
        ],
    }
    # Filtra ai soli file effettivamente presenti nel perimetro (es. controlla quali __init__.py esistono!)
    perim_set = set(perimeter)
    groups_checked = {}
    assigned: List[str] = []
    for gname, flist in groups_map.items():
        present = [f for f in flist if f in perim_set]
        lines_g = sum(count_lines(root / f) for f in present)
        groups_checked[gname] = {
            "n_files": len(present),
            "lines": lines_g,
            "share_pct": 100.0 * lines_g / total_lines if total_lines else 0.0,
            "files": present,
        }
        assigned.extend(present)

    missing_in_groups = sorted(perim_set - set(assigned))
    dup_in_groups = sorted(f for f in set(assigned) if assigned.count(f) > 1)
    out["gruppi_par2"] = {
        "groups": groups_checked,
        "missing_from_groups": missing_in_groups,
        "duplicated_in_groups": dup_in_groups,
    }

    # 3. Accoppiamento nascosto via esegui_h002
    closure_no_h002 = static_brain_closure(
        root,
        [ev_mod],
        skip_edge_from_to=(ev_mod, "brain.laboratorio.esecuzione.esegui_h002"),
    )
    perim_no_h002 = sorted(set(closure_no_h002 + [avvio_rel]))
    only_via_h002 = sorted(set(perimeter) - set(perim_no_h002))
    only_via_h002_details = [
        {"file": f, "lines": count_lines(root / f)} for f in only_via_h002
    ]
    out["porta_laterale_h002"] = {
        "n_files_removed": len(only_via_h002),
        "lines_removed": sum(x["lines"] for x in only_via_h002_details),
        "files_removed": only_via_h002_details,
    }

    # 4. Nomi usati da esegui_verifica.py (24 nomi da 3 moduli) e 2 rifiuti espliciti
    ev_path = root / "brain/laboratorio/esecuzione/esegui_verifica.py"
    ev_analysis = analyze_esegui_verifica_imports_and_uses(ev_path)
    out["esegui_verifica_porte"] = ev_analysis

    eh_names_used = ev_analysis["used_names_by_module"].get(
        "brain.laboratorio.esecuzione.esegui_h002", []
    )
    eh_path = root / "brain/laboratorio/esecuzione/esegui_h002.py"
    out["esegui_h002_reach"] = analyze_esegui_h002_internal_reach(eh_path, eh_names_used)

    # Conteggio rapido dei 3 moduli chiave del §0 pt 3
    key3 = [
        "brain.laboratorio.simulatori.orb_londra",
        "brain.laboratorio.esecuzione.caricatore",
        "brain.laboratorio.esecuzione.esegui_h002",
    ]
    out["conteggio_3_moduli"] = {
        m: {
            "count": len(ev_analysis["used_names_by_module"].get(m, [])),
            "names": ev_analysis["used_names_by_module"].get(m, []),
        }
        for m in key3
    }

    dest = Path(__file__).resolve().parent / "rev_metodo_fondamenta_py39.json"
    dest.write_text(json.dumps(out, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"Scritto {dest.name}")
    print(f"Perimetro: {len(perimeter)} file, {total_lines} righe (closure ev={len(closure_ev)}, extra_avvio={extra_from_avvio})")
    print("Gruppi:", {k: (v["n_files"], v["lines"]) for k, v in groups_checked.items()})
    print(f"Porta laterale h002: {len(only_via_h002)} file, {out['porta_laterale_h002']['lines_removed']} righe")
    print("3 moduli counts:", {k.split('.')[-1]: v["count"] for k, v in out["conteggio_3_moduli"].items()})
    print("Rifiuti espliciti:", ev_analysis["explicit_refusals"])


if __name__ == "__main__":
    main()
