"""Mutanti del calcolo delle caratteristiche della prova sul futuro (strumento di contorno, 09/12/2026, D-69). Ogni
mutante deve far fallire test_disegno_prova_futuro. Lavora su una COPIA del repository fatta UNA volta all'inizio
(argomento), mai sui file originali. Prima dei mutanti la copia non mutata (M00) deve passare; un mutante che non
compila non conta come ucciso.
Uso: python3 -s -B brain/laboratorio/tests/mutazioni_disegno_prova_futuro.py <cartella vuota>
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[3]
FILE = "brain/laboratorio/prova_futuro/disegno.py"
SUITE = "brain.laboratorio.tests.test_disegno_prova_futuro"
MUTANTI = [
    ("PF01 quantile bilaterale", "return _Z.inv_cdf(1 - alfa)", "return _Z.inv_cdf(1 - 2 * alfa)"),
    ("PF02 soglia di promozione col segno sbagliato", "return confine + _z(alfa) * sigma / sqrt(n)",
     "return confine - _z(alfa) * sigma / sqrt(n)"),
    ("PF03 soglia di bocciatura col segno sbagliato", "return confine_bocciatura - _z(alfa) * sigma / sqrt(n)",
     "return confine_bocciatura + _z(alfa) * sigma / sqrt(n)"),
    ("PF04 potenza condizionale senza media di riferimento", "n2 * media_riferimento - n * c",
     "n2 * media_intermedia - n * c"),
    ("PF05 potenza condizionale con la dispersione di tutti i trade", "/ (sigma * sqrt(n2)))", "/ (sigma * sqrt(n)))"),
    ("PF06 potenza condizionale rovesciata", "return _Z.cdf((n1 * media_intermedia",
     "return 1 - _Z.cdf((n1 * media_intermedia"),
    ("PF07 minimo d'informazione stretto", "n1 >= p.trade_minimi_intermedia", "n1 > p.trade_minimi_intermedia"),
    ("PF08 futilità anche con soglia zero", "p.potenza_condizionale_minima > 0 and",
     "p.potenza_condizionale_minima >= 0 and"),
    ("PF09 soglia di futilità alla media vera", "n * c - n2 * p.media_riferimento", "n * c - n2 * media_vera"),
    ("PF10 futilità dal lato sbagliato", "futilita = _Z.cdf(u_stella)", "futilita = 1 - _Z.cdf(u_stella)"),
    ("PF11 promozione con il divisore sbagliato", "(1 - _Z.cdf(((n * c - n1 * m1) / n2 - media_vera) / s2))",
     "(1 - _Z.cdf(((n * c - n1 * m1) / n - media_vera) / s2))"),
    ("PF12 bocciatura con la soglia di promozione", "_Z.cdf(((n * b - n1 * m1)", "_Z.cdf(((n * c - n1 * m1)"),
    ("PF13 integrale anche sulle corse fermate", "da = max(u_stella, -_ESTREMO)", "da = -_ESTREMO"),
    ("PF14 durata con i mesi scambiati", "p.mese_intermedio * futilita + p.mesi * (1 - futilita)",
     "p.mesi * futilita + p.mese_intermedio * (1 - futilita)"),
    ("PF15 trade troncati invece che arrotondati",
     "n1, n = round(p.trade_al_mese * p.mese_intermedio), round(p.trade_al_mese * p.mesi)",
     "n1, n = int(p.trade_al_mese * p.mese_intermedio), int(p.trade_al_mese * p.mesi)"),
    ("PF16 pesi di Simpson scambiati", "(4 if i % 2 else 2)", "(2 if i % 2 else 4)"),
    ("PF17 nessun trade dopo la lettura intermedia accettato", "if n1 < 1 or n - n1 < 1:", "if n1 < 1:"),
    ("PF18 soglia di futilità negativa accettata", "if not 0 <= p.potenza_condizionale_minima < 1:",
     "if not -1 <= p.potenza_condizionale_minima < 1:"),
    ("PF19 dispersione nulla accettata", "if p.sigma <= 0 or p.trade_al_mese <= 0:",
     "if p.sigma < 0 or p.trade_al_mese <= 0:"),
    ("PF20 minimo negativo accettato", "if p.trade_minimi_intermedia < 0:", "if p.trade_minimi_intermedia < -1:"),
    ("PF21 inconclusive senza togliere la futilità", "inconclusiva = (1 - futilita) - promossa - bocciata",
     "inconclusiva = 1 - promossa - bocciata"),
    ("PF22 confine di bocciatura al posto del confine", "c = soglia_promozione(n, p.sigma, p.alfa, p.confine)",
     "c = soglia_promozione(n, p.sigma, p.alfa, p.confine_bocciatura)"),
    ("PF23 integrazione troppo corta", "_ESTREMO = 10.0", "_ESTREMO = 2.0"),
    ("PF24 integrazione grossolana", "_PASSI = 4000", "_PASSI = 10"),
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
