"""Elenca gli identificativi dei mutanti di ogni corridore al commit dato, leggendo
il dizionario M (o la lista) senza eseguire i corridori: si usa ast sul sorgente."""
import ast, re, sys, json
from pathlib import Path

radice = Path(sys.argv[1]) / "brain/laboratorio/tests"
corridori = ["mutazioni_misura_lacune", "mutazioni_diagnosi_manifesto", "mutazioni_orb",
             "mutazioni_verdetto", "mutazioni_esecuzione", "mutazioni_percorso"]
uscita = {}
for c in corridori:
    sorgente = (radice / f"{c}.py").read_text(encoding="utf-8")
    albero = ast.parse(sorgente)
    nomi = []
    for nodo in ast.walk(albero):
        # dizionari letterali con chiavi stringa che iniziano con un identificativo
        if isinstance(nodo, ast.Dict):
            for k in nodo.keys:
                if isinstance(k, ast.Constant) and isinstance(k.value, str):
                    m = re.match(r"([A-Z][A-Z0-9]*\d+[a-z]?)\s", k.value)
                    if m:
                        nomi.append(m.group(1))
        # tuple/liste con primo elemento stringa identificativo (altri formati)
        if isinstance(nodo, ast.Tuple) and nodo.elts and isinstance(nodo.elts[0], ast.Constant) \
                and isinstance(nodo.elts[0].value, str):
            m = re.match(r"([A-Z][A-Z0-9]*\d+[a-z]?)(\s|$)", nodo.elts[0].value)
            if m:
                nomi.append(m.group(1))
    uscita[c] = nomi
    doppi = sorted({n for n in nomi if nomi.count(n) > 1})
    print(f"{c}: {len(nomi)} identificativi, {len(set(nomi))} distinti, doppi={doppi}")
json.dump(uscita, open(sys.argv[2], "w"), indent=0)
