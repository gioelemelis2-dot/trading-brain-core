"""Mutanti della misura delle lacune sullo sviluppo (strumento di contorno, 02/12/2026, D-62). Ogni mutante deve far
fallire test_misura_lacune. Lavora su una COPIA del repository fatta UNA volta all'inizio (argomento), mai sui file
originali.
Uso: python3 -s -B brain/laboratorio/tests/mutazioni_misura_lacune.py <cartella vuota>
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[3]
FILE = "brain/laboratorio/studi/misura_lacune.py"
MUTANTI = [
    ("ML01 riserva non rifiutata", "    if inizio < INIZIO_SVILUPPO:", "    if False:"),
    ("ML02 confine spostato", "CONFINE = time(8, 45)", "CONFINE = time(8, 46)"),
    ("ML03 storia più corta", "STORIA = 20 ", "STORIA = 19 "),
    ("ML04 minuti fermi non visti", "not rec[s] > 0]", "rec[s] < 0]"),
    ("ML05 regola S senza i fermi", "sorted(assenti + fermi)", "sorted(assenti)"),
    ("ML06 propagazione oltre la finestra", "min(i + STORIA, len(calendario) - 1)", "i + STORIA"),
    ("ML07 entrambi i lati mai riconosciuti", 'len(lati) == 2 else', 'len(lati) >= 3 else'),
    ("ML08 08:45 contata come prima", "s < confine for", "s <= confine for"),
    ("ML09 un minuto atteso in più", "range(a, b, 60)", "range(a, b + 60, 60)"),
    ("ML10 file mancanti non contati", 'm["file"][lato]["mancanti"] += 1', 'pass'),
    ("ML11 fasce a destra aperte", "lo <= n <= hi", "lo <= n < hi"),
    ("ML12 propagate con le dirette", "len(colpite) - len(elenco)", "len(colpite)"),
    ("ML13 file vuoti non contati", 'm["file"][lato]["vuoti"] += 1', 'pass'),
]


def main() -> int:
    copia = Path(sys.argv[1]) / "repo"
    shutil.copytree(RADICE / "brain", copia / "brain", ignore=shutil.ignore_patterns("__pycache__"))
    originale = (copia / FILE).read_text(encoding="utf-8")
    senza_rete = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9")
    vivi = 0
    for nome, prima, dopo in MUTANTI:
        if originale.count(prima) != 1:
            print(f"NON VALIDO {nome} ({originale.count(prima)} occorrenze)", flush=True)
            vivi += 1
            continue
        (copia / FILE).write_text(originale.replace(prima, dopo), encoding="utf-8")
        r = subprocess.run([sys.executable, "-s", "-B", "-m", "unittest", "brain.laboratorio.tests.test_misura_lacune"],
                           cwd=copia, capture_output=True, env=senza_rete)
        print(f"{'UCCISO' if r.returncode else 'SOPRAVVISSUTO'} {nome}", flush=True)
        vivi += r.returncode == 0
    (copia / FILE).write_text(originale, encoding="utf-8")
    print(f"uccisi {len(MUTANTI) - vivi}/{len(MUTANTI)} ({sys.version.split()[0]})")
    return 1 if vivi else 0


if __name__ == "__main__":
    sys.exit(main())
