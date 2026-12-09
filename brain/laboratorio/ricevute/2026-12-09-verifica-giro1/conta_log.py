"""Riconta i mutanti dei log di Gemini (Giro 1) contro gli identificativi attesi dei corridori a f72acf6.
Ogni identificativo è contato una volta per corridore; i doppioni (frammenti interrotti e ripetizioni)
sono confrontati fra loro: un esito diverso è una divergenza."""
import json, re, sys
from collections import defaultdict
from pathlib import Path

cartella = Path(sys.argv[1])
attesi = json.load(open(sys.argv[2]))
riga_re = re.compile(r"^(UCCISO|VIVO|SOPRAVVISSUTO|NON VALIDO)\s+([A-Z][A-Z0-9]*\d+[a-z]?)\b")

def righe(nome):
    return (cartella / nome).read_text(encoding="utf-8").splitlines()

# sorgenti: (file, corridore, intervallo di righe opzionale tramite marcatori)
sorgenti = []
b1 = righe("mutazioni_blocco1_misura_diagnosi_orb_py39.log")
tratto, corrente = defaultdict(list), None
for r in b1:
    m = re.match(r"=== \d\. (mutazioni_\w+) ===", r)
    if m:
        corrente = m.group(1); continue
    tratto[corrente].append(r)
for c in ("mutazioni_misura_lacune", "mutazioni_diagnosi_manifesto", "mutazioni_orb"):
    sorgenti.append((f"blocco1[{c}]", c, tratto[c]))
sorgenti.append(("blocco2", "mutazioni_verdetto", righe("mutazioni_blocco2_verdetto_py39.log")))
for b in ("3a", "3b", "3c", "3d"):
    sorgenti.append((f"blocco{b}", "mutazioni_esecuzione", righe(f"mutazioni_blocco{b}_esecuzione_py39.log")))
for b in ("4a", "4b", "4c"):
    sorgenti.append((f"blocco{b}", "mutazioni_percorso", righe(f"mutazioni_blocco{b}_percorso_py39.log")))
# uscite di console: blocchi_residui.out contiene 3b,3c,3d,4a e il frammento di 4b; blocchi_4bc.out 4b e 4c
console = {"blocchi_residui.out": righe("blocchi_residui.out"), "blocchi_4bc.out": righe("blocchi_4bc.out")}

esiti = defaultdict(lambda: defaultdict(list))   # corridore -> id -> [(fonte, esito)]
for fonte, corridore, rr in sorgenti:
    for r in rr:
        m = riga_re.match(r)
        if m:
            esiti[corridore][m.group(2)].append((fonte, m.group(1)))

print("Corridore | attesi | conclusi (distinti) | uccisi | vivi | mancanti | extra | divergenze fra doppioni")
tot = defaultdict(int)
for c, ids in attesi.items():
    visti = esiti[c]
    conclusi = [i for i in ids if i in visti]
    mancanti = [i for i in ids if i not in visti]
    extra = sorted(set(visti) - set(ids))
    vivi, uccisi, divergenze = [], 0, []
    for i in conclusi:
        tipi = {e for _, e in visti[i]}
        if len(tipi) > 1:
            divergenze.append((i, visti[i]))
        if tipi == {"UCCISO"}:
            uccisi += 1
        else:
            vivi.append(i)
    doppioni = {i: v for i, v in visti.items() if len(v) > 1}
    print(f"{c} | {len(ids)} | {len(conclusi)} | {uccisi} | {vivi} | {mancanti} | {extra} | {divergenze}")
    if doppioni:
        print(f"   doppioni ({len(doppioni)}): " + ", ".join(f"{i}:{'+'.join(f for f, _ in v)}" for i, v in sorted(doppioni.items())))
    tot["attesi"] += len(ids); tot["conclusi"] += len(conclusi); tot["uccisi"] += uccisi; tot["vivi"] += len(vivi)
print("TOTALE", dict(tot))

# coerenza fra log e uscite di console (stessi esiti per gli stessi identificativi)
print()
for nome, rr in console.items():
    da_console = defaultdict(list)
    for r in rr:
        m = riga_re.match(r)
        if m:
            da_console[m.group(2)].append(m.group(1))
    tutte = {i: {e for _, e in v} for c in esiti for i, v in esiti[c].items()}
    diverse = [i for i, e in da_console.items() if set(e) - tutte.get(i, set())]
    doppi = {i: e for i, e in da_console.items() if len(e) > 1}
    print(f"{nome}: {sum(len(v) for v in da_console.values())} righe di esito, {len(da_console)} identificativi; "
          f"esiti assenti dai log: {diverse}; ripetuti nella console: {doppi}")
