"""Conta le suite e le prove nelle uscite di `.github/scripts/esegui_test.py`.

Uso: python3 -I -B conta_suite.py <file> [<file> ...]

Ogni file è l'uscita dello script delle suite: il log di un lavoro dei controlli
di GitHub (righe con l'orario davanti) oppure l'uscita di una corsa in locale.
Per ogni file scrive quante suite e quante prove ci sono, quali suite non sono
«OK», se c'è `test_ci` e la riga «TUTTO VERDE». Poi controlla che tutti i file
abbiano le stesse suite con lo stesso numero di prove.

Esce con 1 se un file ha una suite non «OK», una suite doppia, nessuna riga
«TUTTO VERDE» o nessuna `test_ci`, oppure se i file non hanno le stesse suite
con le stesse prove. Altrimenti esce con 0.
"""
import os
import re
import sys

RIGA = re.compile(r"^(OK|KO)\s+[\d.]+s\s+(.+?)\s+·\s+(.*)$")
PROVE = re.compile(r"^(\d+) test")
ORARIO = re.compile(r"^\d{4}-\d\d-\d\dT[\d:.]+Z ")


def leggi(percorso):
    suite, problemi, verde = {}, [], []
    with open(percorso, encoding="utf-8", errors="replace") as f:
        for riga in f.read().splitlines():
            riga = ORARIO.sub("", riga)
            if "TUTTO VERDE" in riga:
                verde.append(riga.strip())
            if riga.startswith("FALLITI"):
                problemi.append(riga.strip())
            m = RIGA.match(riga)
            if not m:
                if riga.startswith("KO"):
                    problemi.append(riga.strip())
                continue
            esito, nome, motivo = m.group(1), m.group(2), m.group(3)
            n = PROVE.match(motivo)
            prove = int(n.group(1)) if n else None
            if nome in suite:
                problemi.append(f"suite doppia: {nome}")
            suite[nome] = (esito, prove)
            if esito != "OK":
                problemi.append(f"suite {esito}: {nome} ({motivo})")
    if not verde:
        problemi.append("nessuna riga «TUTTO VERDE»")
    if "brain.laboratorio.tests.test_ci" not in suite:
        problemi.append("manca test_ci")
    return suite, problemi, verde


def main(percorsi):
    if not percorsi:
        print(__doc__)
        return 2
    errori = 0
    letti = []
    for p in percorsi:
        nome = os.path.basename(p)
        suite, problemi, verde = leggi(p)
        prove = sum(n or 0 for _, n in suite.values())
        print(f"{nome}: {len(suite)} suite, {prove} prove, {verde[-1] if verde else '—'}")
        for problema in problemi:
            print(f"  PROBLEMA: {problema}")
        errori += len(problemi)
        letti.append((nome, {k: v[1] for k, v in suite.items()}))
    riferimento_nome, riferimento = letti[0]
    differenze = 0
    for nome, suite in letti[1:]:
        for k in sorted(set(riferimento) | set(suite)):
            if riferimento.get(k) != suite.get(k):
                print(f"  PROBLEMA: {k}: {riferimento.get(k)} prove in {riferimento_nome}, {suite.get(k)} in {nome}")
                differenze += 1
    if len(letti) > 1:
        print("stesse suite e stesse prove in tutti i file:", "sì" if differenze == 0 else "NO, vedi sopra")
    return 1 if errori or differenze else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
