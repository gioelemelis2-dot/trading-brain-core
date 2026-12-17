"""Copertura finale della campagna CT-11 sul candidato 538a2a7: gli esiti di tutti i log sono proprio i 777 mutanti
dei sei corridori, ognuno una volta sola per versione, con gli stessi esiti su 3.13 e 3.9?

Uso: python3 -I -B copertura_campagna.py <cartella dei corridori> <log> [<log> ...]
Legge l'elenco dei mutanti da ogni corridore con ast: il dizionario M (simulatore, verdetto, esecuzione, percorso)
o la lista MUTANTI (misura e diagnosi); identificativo = prima parola del nome, come nelle righe d'esito dei log.
Riconosce corridore e versione dal nome del log (mutazioni_<corridore>_py313.txt o _py39.txt, anche .interrotto).
Controlla per ogni corridore e versione: nessun esito doppio, nessuno mancante, nessuno in più; poi gli esiti uguali
fra le versioni, la prima riga di ogni log (albero della copia fissa) e l'assenza di righe ERRORE, NON VALIDO e
ATTENZIONE. Esce con 1 se qualcosa non torna, con 0 se tutto torna.
"""
import ast
import re
import sys
from pathlib import Path

ALBERO = "538a2a7a6e82cc753200816de3617428faf698f6 38415a9061ae41ee9aa4c4f2d0633141b76d401f"
CORRIDORI = ("misura_lacune", "diagnosi_manifesto", "orb", "verdetto", "esecuzione", "percorso")
ESITO = re.compile(r"^(UCCISO|VIVO|SOPRAVVISSUTO)\s+(\S+)(?:\s+(.*))?$")
ALTRO = re.compile(r"^(ERRORE|NON VALIDO|ATTENZIONE)")
NOME_LOG = re.compile(r"mutazioni_([a-z_]+)_py(313|39)\.txt(\.interrotto)?$")


def attesi(percorso):
    for nodo in ast.parse(Path(percorso).read_text(encoding="utf-8")).body:
        if not (isinstance(nodo, ast.Assign) and len(nodo.targets) == 1 and isinstance(nodo.targets[0], ast.Name)):
            continue
        if nodo.targets[0].id == "M" and isinstance(nodo.value, ast.Dict):
            return [k.value.split()[0] for k in nodo.value.keys]
        if nodo.targets[0].id == "MUTANTI" and isinstance(nodo.value, ast.List):
            return [t.elts[0].value.split()[0] for t in nodo.value.elts]
    sys.exit(f"{percorso}: né M né MUTANTI")


def main():
    cartella, logs = Path(sys.argv[1]), sys.argv[2:]
    problemi = []
    elenco = {}
    for c in CORRIDORI:
        ids = attesi(cartella / f"mutazioni_{c}.py")
        if len(ids) != len(set(ids)):
            problemi.append(f"{c}: identificativi doppi nel corridore")
        elenco[c] = set(ids)
    esiti = {(c, v): {} for c in CORRIDORI for v in ("3.13", "3.9")}
    nomi = {}
    for f in logs:
        m = NOME_LOG.search(f)
        if not m or m.group(1) not in CORRIDORI:
            problemi.append(f"{f}: corridore o versione non riconosciuti dal nome")
            continue
        c, v = m.group(1), ("3.13" if m.group(2) == "313" else "3.9")
        righe = Path(f).read_text(encoding="utf-8").splitlines()
        if not righe or not righe[0].startswith(f"albero {ALBERO}, Python {v}."):
            problemi.append(f"{Path(f).name}: prima riga senza l'albero della copia fissa o con un'altra versione")
        for r in righe:
            if ALTRO.match(r):
                problemi.append(f"{Path(f).name}: riga {r!r}")
            e = ESITO.match(r)
            if e:
                if e.group(2) in esiti[(c, v)]:
                    problemi.append(f"{c} {v}: {e.group(2)} compare due volte")
                esiti[(c, v)][e.group(2)] = "VIVO" if e.group(1) == "SOPRAVVISSUTO" else e.group(1)
                nomi[(c, e.group(2))] = e.group(3) or ""
    tot = {"3.13": [0, 0, [], []], "3.9": [0, 0, [], []]}   # provati, uccisi, equivalenti dichiarati, sopravvissuti
    for c in CORRIDORI:
        for v in ("3.13", "3.9"):
            e = esiti[(c, v)]
            mancanti, in_piu = sorted(elenco[c] - set(e)), sorted(set(e) - elenco[c])
            vivi = sorted(k for k, x in e.items() if x == "VIVO")
            print(f"{c} {v}: attesi {len(elenco[c])}, esiti {len(e)}; mancanti {mancanti or 'nessuno'}; "
                  f"in più {in_piu or 'nessuno'}; vivi {vivi or 'nessuno'}")
            if mancanti or in_piu:
                problemi.append(f"{c} {v}: copertura diversa dall'elenco del corridore")
            t = tot[v]
            t[0] += len(e)
            t[1] += sum(1 for x in e.values() if x == "UCCISO")
            for k in vivi:
                (t[2] if "atteso EQUIVALENTE" in nomi.get((c, k), "") else t[3]).append(f"{c}:{k}")
        if esiti[(c, "3.13")] != esiti[(c, "3.9")]:
            problemi.append(f"{c}: esiti diversi fra 3.13 e 3.9")
    n = sum(len(x) for x in elenco.values())
    for v, (provati, uccisi, eq, sopr) in tot.items():
        print(f"Python {v}: mutanti nei corridori {n}, con esito {provati}, uccisi {uccisi}, "
              f"equivalenti dichiarati {sorted(eq)}, sopravvissuti {sorted(sopr)}")
    print("stessi esiti sulle due versioni:", all(esiti[(c, "3.13")] == esiti[(c, "3.9")] for c in CORRIDORI))
    for p in problemi:
        print("PROBLEMA:", p)
    return 1 if problemi else 0


if __name__ == "__main__":
    sys.exit(main())
