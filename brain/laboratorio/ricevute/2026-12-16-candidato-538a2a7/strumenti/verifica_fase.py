"""Controllo dei log della campagna sul candidato 538a2a7 (copia fissa camp538).

Uso: python3 -I -B verifica_fase.py <log> [<log> ...]
Per ogni log: albero della copia, versione di Python, copia non mutata (M00), esiti, riepilogo, codice di uscita.
Poi, per ogni corridore, unisce gli esiti per versione (una fase e il suo supplemento) e confronta 3.13 con 3.9:
stessi mutanti, stessi esiti. Esce con 1 se qualcosa non torna, con 0 se tutto torna.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ALBERO = "538a2a7a6e82cc753200816de3617428faf698f6 38415a9061ae41ee9aa4c4f2d0633141b76d401f"
RIGA_ESITO = re.compile(r"^(UCCISO|VIVO|SOPRAVVISSUTO)\s+(\S+)(?:\s|$)")   # SOPRAVVISSUTO: misura e diagnosi
RIGA_ALTRO = re.compile(r"^(ERRORE|NON VALIDO|ATTENZIONE)")
RIEPILOGO = re.compile(r"^(?:uccisi )?(\d+)/(\d+)(?: mutanti uccisi)?(?: \(([\d.]+)\))?(?:;|$)")
# corridori che non stampano la riga M00 (difetto #165): il controllo si fa a parte
SENZA_M00 = ("mutazioni_misura_lacune.py", "mutazioni_diagnosi_manifesto.py")


def leggi(percorso):
    righe = Path(percorso).read_text(encoding="utf-8").splitlines()
    problemi, esiti, altri = [], {}, []
    testa = righe[0] if righe else ""
    m = re.match(r"^albero (\S+ \S+), Python (\S+), (\S+) (.*)$", testa)
    if not m:
        problemi.append("prima riga senza albero, versione e corridore")
        albero = versione = corridore = argomenti = "?"
    else:
        albero, versione, corridore, argomenti = m.groups()
        if albero != ALBERO:
            problemi.append(f"albero diverso da quello del candidato: {albero}")
    if "M00 copia non mutata: suite verde" not in righe and not corridore.endswith(SENZA_M00):
        problemi.append("manca la riga della copia non mutata (M00)")
    for r in righe:
        e = RIGA_ESITO.match(r)
        if e:
            esito, ident = e.groups()
            if ident in esiti:
                problemi.append(f"{ident} compare due volte")
            esiti[ident] = "VIVO" if esito == "SOPRAVVISSUTO" else esito
        elif RIGA_ALTRO.match(r):
            altri.append(r)
    riep = [RIEPILOGO.match(r) for r in righe if RIEPILOGO.match(r)]
    rc = [r for r in righe if r.startswith("rc=")]
    if altri:
        problemi.append(f"{len(altri)} righe di errore, non validità o tempo scaduto")
    if len(riep) == 1:
        uccisi, totale, ver = riep[0].groups()
        if ver is not None and ver != versione:
            problemi.append(f"versione del riepilogo {ver} diversa da quella della testa {versione}")
        if int(totale) != len(esiti) or int(uccisi) != sum(1 for v in esiti.values() if v == "UCCISO"):
            problemi.append(f"riepilogo {uccisi}/{totale} diverso dal conteggio delle righe")
        riepilogo = f"{uccisi}/{totale}"
    else:
        riepilogo = "assente"
    codice = rc[-1] if rc else "assente"
    return dict(nome=Path(percorso).name, versione=versione, corridore=corridore, argomenti=argomenti,
                esiti=esiti, altri=altri, riepilogo=riepilogo, rc=codice, problemi=problemi)


def main(percorsi):
    tutto_bene = True
    gruppi = defaultdict(lambda: defaultdict(dict))        # corridore -> versione (3.13/3.9) -> {id: esito}
    for p in percorsi:
        d = leggi(p)
        vivi = sorted(i for i, e in d["esiti"].items() if e == "VIVO")
        print(f"{d['nome']}: Python {d['versione']}, {len(d['esiti'])} esiti, vivi {vivi or 'nessuno'}, "
              f"riepilogo {d['riepilogo']}, {d['rc']}")
        for pr in d["problemi"]:
            print(f"   PROBLEMA: {pr}")
        for a in d["altri"]:
            print(f"   riga: {a}")
        if d["rc"] != "rc=0":
            print("   ATTENZIONE: codice di uscita diverso da 0 (124 = fermato dal timeout)")
        tutto_bene &= not d["problemi"]
        ver = ".".join(d["versione"].split(".")[:2])
        for i, e in d["esiti"].items():
            prima = gruppi[d["corridore"]][ver].get(i)
            if prima is not None and prima != e:
                print(f"   PROBLEMA: {i} ha esiti diversi nei log della stessa versione ({prima}, {e})")
                tutto_bene = False
            gruppi[d["corridore"]][ver][i] = e
    for corr, per_ver in gruppi.items():
        a, b = per_ver.get("3.13", {}), per_ver.get("3.9", {})
        solo_a, solo_b = sorted(set(a) - set(b)), sorted(set(b) - set(a))
        diversi = sorted(i for i in set(a) & set(b) if a[i] != b[i])
        print(f"{corr}: 3.13 {len(a)} esiti, 3.9 {len(b)} esiti, in comune {len(set(a) & set(b))}; "
              f"solo su 3.13 {solo_a or 'nessuno'}; solo su 3.9 {solo_b or 'nessuno'}; esiti diversi {diversi or 'nessuno'}")
        tutto_bene &= not diversi
    return 0 if tutto_bene else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
