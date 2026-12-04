"""Mutanti del simulatore di I-03, momento intraday (04/12/2026, D-68). Ogni mutante deve far fallire
test_momento_intraday. Lavora su una COPIA del repository fatta UNA volta all'inizio (argomento), mai sui file originali.
Prima dei mutanti la copia non mutata (M00) deve passare; un mutante che non compila non conta come ucciso.
Uso: python3 -s -B brain/laboratorio/tests/mutazioni_momento_intraday.py <cartella vuota>
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parents[3]
FILE = "brain/laboratorio/simulatori/momento_intraday.py"
SUITE = "brain.laboratorio.tests.test_momento_intraday"
MUTANTI = [
    ("MI01 predittore sul solo BID", "return (bid[3] + ask[3]) / 2", "return bid[3]"),
    ("MI02 prezzo del minuto che inizia nell'istante (futuro)", "rec = dati.get(istante - UN_MINUTO)", "rec = dati.get(istante)"),
    ("MI03 riferimento di due sedute prima", "istante_di_riferimento(sedute[i - 1], p)", "istante_di_riferimento(sedute[i - 2], p)"),
    ("MI04 trade anche a predittore zero", "        if predittore == 0:\n", "        if False:\n"),
    ("MI05 direzione invertita", "direzione = 1 if predittore > 0 else -1", "direzione = -1 if predittore > 0 else 1"),
    ("MI06 ingresso sul lato sbagliato", "prezzo_ingresso = ask[0] if direzione == 1 else bid[0]", "prezzo_ingresso = bid[0] if direzione == 1 else ask[0]"),
    ("MI07 uscita sul lato sbagliato", "prezzo_uscita = bid[0] if direzione == 1 else ask[0]", "prezzo_uscita = ask[0] if direzione == 1 else bid[0]"),
    ("MI08 attesa di un minuto in più", "for k in range(p.attesa_massima)", "for k in range(p.attesa_massima + 1)"),
    ("MI09 uscita cercata all'indietro", "(t_fine + k * UN_MINUTO for k in range(p.attesa_massima)\n                       if _eseguibile(t_fine + k * UN_MINUTO, dati))",
     "(t_fine - k * UN_MINUTO for k in range(p.attesa_massima)\n                       if _eseguibile(t_fine - k * UN_MINUTO, dati))"),
    ("MI10 uscita su minuto non eseguibile", "if _eseguibile(t_fine + k * UN_MINUTO, dati)), None)", "if (t_fine + k * UN_MINUTO) in dati), None)"),
    ("MI11 ingresso su minuto non eseguibile", "if not _eseguibile(t_ingresso, dati):", "if t_ingresso not in dati:"),
    ("MI12 risultato senza il segno della direzione", "risultato = (prezzo_uscita - prezzo_ingresso) * direzione", "risultato = prezzo_uscita - prezzo_ingresso"),
    ("MI13 ingresso un minuto prima", "t_fine - timedelta(minutes=p.finale_minuti)", "t_fine - timedelta(minutes=p.finale_minuti + 1)"),
    ("MI14 orario di riferimento in UTC", "tzinfo=ZoneInfo(p.fuso))", "tzinfo=timezone.utc)"),
    ("MI15 minuti ripetuti accettati", "if any(b <= a for a, b", "if any(b < a for a, b"),
    ("MI16 sedute per data UTC", "sedute = sorted({t.astimezone(fuso).date() for t in tempi})", "sedute = sorted({t.date() for t in tempi})"),
    ("MI17 prima seduta con riferimento", "        if i == 0:\n", "        if False:\n"),
    ("MI18 riferimento mancante non controllato", "        if riferimento is None:\n", "        if False:\n"),
    ("MI19 ingresso alla chiusura del minuto", "prezzo_ingresso = ask[0] if direzione == 1 else bid[0]", "prezzo_ingresso = ask[3] if direzione == 1 else bid[3]"),
    ("MI20 uscita alla chiusura del minuto", "prezzo_uscita = bid[0] if direzione == 1 else ask[0]", "prezzo_uscita = bid[3] if direzione == 1 else ask[3]"),
    ("MI21 prezzo a E mancante non controllato", "        if medio is None:\n", "        if False:\n"),
    ("MI22 senza uscita con un'uscita inventata a prezzo d'ingresso", 'out.append(Esito(g, "senza_uscita", direzione, predittore, t_ingresso, prezzo_ingresso))',
     'out.append(Esito(g, "senza_uscita", direzione, predittore, t_ingresso, prezzo_ingresso, t_ingresso, prezzo_ingresso, 0.0))'),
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
