"""Mutanti della correzione di coppie_correlate.py (rettifica DGS-35 §A). Ogni mutante va UCCISO dai test.
Copia script e test in una cartella temporanea con la stessa struttura, applica una modifica alla volta, lancia i test.
Uso (dalla radice del repository): python3 -s -B brain/laboratorio/ricevute/2026-12-12-dgs35-36/mutanti_coppie.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RADICE = Path(__file__).resolve().parents[4]
SCRIPT = "brain/laboratorio/ipotesi/fattibilita/coppie_correlate.py"
TEST = "brain/laboratorio/tests/test_coppie_correlate.py"
MUTANTI = {
    "K01 per eccesso -> al piu' vicino": ("return ceil(trade_80(mu, sigma, confine))",
                                          "return round(trade_80(mu, sigma, confine))"),
    "K02 per eccesso -> per difetto": ("return ceil(trade_80(mu, sigma, confine))",
                                       "return int(trade_80(mu, sigma, confine))"),
    "K03 confine ignorato nel minimo": ("return ceil(trade_80(mu, sigma, confine))",
                                        "return ceil(trade_80(mu, sigma))"),
    "K04 confine ignorato nella potenza": ("return Z.cdf((mu - confine) * sqrt(n)",
                                           "return Z.cdf((mu - CONFINE) * sqrt(n)"),
    "K05 stampa col vecchio arrotondamento (rho)": (
        "trade80 {trade_minimi(MU, s)}  (continuo", "trade80 {round(trade_80(MU, s))}  (continuo"),
    "K06 stampa col vecchio arrotondamento (R riscalata)": (
        "trade80 {trade_minimi(mu_r, 1.0)}\"", "trade80 {trade_80(mu_r, 1.0):.0f}\""),
    "K07 n equivalente per eccesso nella parte B": ("n = round(TRADE_ANNO * eff)", "n = int(TRADE_ANNO * eff) + 1"),
}
SENZA_RETE = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9")


def corri(cartella: Path) -> int:
    cmd = [sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", TEST[:-3].replace("/", ".")]
    return subprocess.run(cmd, cwd=cartella, env=SENZA_RETE, capture_output=True, text=True).returncode


def main():
    originale = (RADICE / SCRIPT).read_text(encoding="utf-8")
    vivi = 0
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        for rel in (SCRIPT, TEST):
            (base / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(RADICE / rel, base / rel)
        print(f"Python {sys.version.split()[0]}")
        print("M00 copia non mutata:", "suite verde" if corri(base) == 0 else "SUITE ROSSA")
        for nome, (da, a) in MUTANTI.items():
            if originale.count(da) != 1:
                print(f"NON APPLICABILE {nome}: il testo cercato compare {originale.count(da)} volte")
                vivi += 1
                continue
            (base / SCRIPT).write_text(originale.replace(da, a), encoding="utf-8")
            esito = corri(base)
            print(("UCCISO " if esito != 0 else "VIVO   ") + nome)
            vivi += esito == 0
        (base / SCRIPT).write_text(originale, encoding="utf-8")
    print(f"Totale: {len(MUTANTI)} mutanti, {len(MUTANTI) - vivi} uccisi, {vivi} vivi o non applicabili")
    return 1 if vivi else 0


if __name__ == "__main__":
    sys.exit(main())
