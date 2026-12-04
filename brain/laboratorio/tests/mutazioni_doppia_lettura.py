"""Mutanti della doppia lettura indipendente (strumento di contorno, 04/12/2026, D-67). Ogni mutante deve far fallire
test_doppia_lettura. Lavora su una COPIA del repository fatta UNA volta all'inizio (argomento), mai sui file originali.
Prima dei mutanti la copia non mutata (M00) deve passare; un mutante che non compila non conta come ucciso.
Uso: python3 -s -B brain/laboratorio/tests/mutazioni_doppia_lettura.py <cartella vuota>
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[3]
FILE = "brain/laboratorio/studi/doppia_lettura.py"
SUITE = "brain.laboratorio.tests.test_doppia_lettura"
MUTANTI = [
    ("DL01 differenze non registrate", "        if a != b:\n", "        if False:\n"),
    ("DL02 lettura rotta non segnalata come errore", 'return f"errore: {type(e).__name__}: {e}"', "return []"),
    ("DL04 rottura che chiude sopra il livello", "(99.5, 101.0, 98.9, 99.0)", "(99.5, 101.0, 98.9, 100.2)"),
    ("DL05 stop e target non entrambi nello stesso minuto", "(100.2, 102.5, 98.5, 100.2)", "(100.2, 102.5, 100.0, 100.2)"),
    ("DL06 minuto senza scambi senza buco", "togli={(9, 0)}", "togli=set()"),
    ("DL07 ASK sopra il BID nella giornata contraddittoria", "x - 0.2 for x in calmo", "x + 0.2 for x in calmo"),
    ("DL08 ora legale in un giorno qualunque", "date(2026, 3, 30)", "date(2026, 3, 31)"),
    ("DL09 orari non in UTC", "t = datetime(d.year, d.month, d.day, *dalle, tzinfo=timezone.utc)",
     "t = datetime(d.year, d.month, d.day, *dalle, tzinfo=timezone(timedelta(hours=1)))"),
    ("DL10 ASK sotto il BID ovunque", "SPREAD = 0.1", "SPREAD = -0.1"),
]


def main() -> int:
    copia = Path(sys.argv[1]) / "repo"
    shutil.copytree(RADICE / "brain", copia / "brain", ignore=shutil.ignore_patterns("__pycache__"))
    originale = (copia / FILE).read_text(encoding="utf-8")
    senza_rete = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9")

    def suite():
        return subprocess.run([sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", SUITE], cwd=copia,
                              capture_output=True, env=senza_rete, timeout=600).returncode == 0
    if not suite():
        print("M00 NON supera la suite: fermo", flush=True)
        return 2
    print("M00 copia non mutata: suite verde", flush=True)
    vivi = 0
    for nome, prima, dopo in MUTANTI:
        if originale.count(prima) != 1:
            print(f"NON VALIDO {nome} ({originale.count(prima)} occorrenze)", flush=True)
            vivi += 1
            continue
        testo = originale.replace(prima, dopo)
        try:
            compile(testo, FILE, "exec")
        except SyntaxError:
            print(f"NON VALIDO {nome} (sintassi rotta)", flush=True)
            vivi += 1
            continue
        (copia / FILE).write_text(testo, encoding="utf-8")
        ucciso = not suite()
        print(f"{'UCCISO' if ucciso else 'SOPRAVVISSUTO'} {nome}", flush=True)
        vivi += not ucciso
    (copia / FILE).write_text(originale, encoding="utf-8")
    print(f"uccisi {len(MUTANTI) - vivi}/{len(MUTANTI)} ({sys.version.split()[0]})")
    return 1 if vivi else 0


if __name__ == "__main__":
    sys.exit(main())
