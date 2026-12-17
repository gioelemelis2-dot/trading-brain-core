"""Controllo delle righe stampate nel log di una fase interrotta (corridore del percorso o simili).

Uso: python3 -I -B righe_integre.py <corridore.py> <prefissi separati da virgola> <log>
Il corridore stampa un esito alla volta, in ordine di partenza (ex.map), nel formato f"{esito:6} {nome}".
Quindi le righe di esito di un log interrotto devono essere, nell'ordine, i primi n mutanti scelti dai prefissi,
ognuna intera. Stampa quanti esiti tornano, gli identificativi mancanti (pronti come prefissi del supplemento)
e ogni riga che non torna. Esce con 1 se qualcosa non torna.
"""
import ast
import sys
from pathlib import Path


def chiavi(corridore):
    albero = ast.parse(Path(corridore).read_text(encoding="utf-8"))
    for nodo in albero.body:
        if (isinstance(nodo, ast.Assign) and len(nodo.targets) == 1 and isinstance(nodo.targets[0], ast.Name)
                and nodo.targets[0].id == "M" and isinstance(nodo.value, ast.Dict)):
            if not all(isinstance(k, ast.Constant) and isinstance(k.value, str) for k in nodo.value.keys):
                sys.exit("chiavi di M non tutte testo")
            return [k.value for k in nodo.value.keys]
    sys.exit("dizionario M non trovato")


def main(corridore, prefissi, log):
    tutte = chiavi(corridore)
    attesi = [k for k in tutte if k.startswith(tuple(prefissi.split(",")))]
    dati = Path(log).read_bytes()
    problemi = []
    if b"\0" in dati:
        problemi.append("byte NUL nel log")
    if not dati.endswith(b"\n"):
        problemi.append("il log non finisce con un a capo: l'ultima riga può essere tronca")
    righe = dati.decode("utf-8").splitlines()
    if not righe or not righe[0].startswith("albero "):
        problemi.append("prima riga senza albero")
    if righe[1:2] != ["M00 copia non mutata: suite verde"]:
        problemi.append("la seconda riga non è quella della copia non mutata (M00)")
    n, vivi = 0, []
    for r in righe[2:]:
        if n < len(attesi) and r in (f"{'UCCISO':6} {attesi[n]}", f"{'VIVO':6} {attesi[n]}"):
            if r.startswith("VIVO"):
                vivi.append(attesi[n].split()[0])
            n += 1
        else:
            problemi.append(f"riga che non torna: {r!r}")
    mancanti = [k.split()[0] for k in attesi[n:]]
    for ident in mancanti:   # ogni identificativo deve scegliere un solo mutante, se usato come prefisso
        quanti = sum(1 for k in tutte if k.startswith(ident))
        if quanti != 1:
            problemi.append(f"{ident} come prefisso sceglie {quanti} mutanti")
    print(f"{Path(log).name}: {n}/{len(attesi)} esiti nell'ordine atteso, vivi {vivi or 'nessuno'}")
    print(f"mancanti ({len(mancanti)}): {','.join(mancanti) or 'nessuno'}")
    for p in problemi:
        print(f"   PROBLEMA: {p}")
    return 1 if problemi else 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
