"""Copertura di una fase del percorso: gli esiti dei log sono proprio i mutanti scelti dai prefissi?

Uso: python3 -I -B copertura_fase.py <corridore.py> <prefissi,separati,da,virgola> <log> [<log> ...]
Legge le chiavi del dizionario M dal corridore con ast, sceglie quelle che cominciano con uno dei prefissi
(come fa il corridore) e, per ogni versione di Python (py313 o py39 nel nome del log), unisce gli esiti
dei log dati: nessun mutante doppio, nessuno in più, nessuno mancante. Confronta poi gli esiti fra le versioni.
Esce con 1 se qualcosa non torna.
"""
import ast
import re
import sys
from pathlib import Path

corridore, prefissi, logs = sys.argv[1], tuple(sys.argv[2].split(",")), sys.argv[3:]
M = None
for nodo in ast.parse(Path(corridore).read_text(encoding="utf-8")).body:
    if isinstance(nodo, ast.Assign) and any(getattr(t, "id", None) == "M" for t in nodo.targets):
        M = [k.value for k in nodo.value.keys]
attesi = sorted(k.split()[0] for k in M if k.startswith(prefissi))
esiti, problemi = {}, []
for f in logs:
    v = "3.13" if "py313" in f else "3.9" if "py39" in f else None
    if v is None:
        problemi.append(f"{f}: versione non riconosciuta dal nome")
        continue
    for r in Path(f).read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(UCCISO|VIVO)\s+(\S+)", r)
        if m:
            if m.group(2) in esiti.setdefault(v, {}):
                problemi.append(f"{v}: {m.group(2)} compare due volte")
            esiti[v][m.group(2)] = m.group(1)
print(f"attesi dai prefissi {','.join(prefissi)}: {len(attesi)}")
for v in ("3.13", "3.9"):
    e = esiti.get(v, {})
    mancanti, in_piu = sorted(set(attesi) - set(e)), sorted(set(e) - set(attesi))
    vivi = sorted(k for k, x in e.items() if x == "VIVO")
    print(f"{v}: {len(e)} esiti; mancanti {mancanti or 'nessuno'}; in più {in_piu or 'nessuno'}; vivi {vivi or 'nessuno'}")
    if mancanti or in_piu:
        problemi.append(f"{v}: copertura diversa dagli attesi")
if esiti.get("3.13") != esiti.get("3.9"):
    problemi.append("esiti diversi fra 3.13 e 3.9")
print("stessi esiti sulle due versioni:", esiti.get("3.13") == esiti.get("3.9"))
for p in problemi:
    print("PROBLEMA:", p)
sys.exit(1 if problemi else 0)
