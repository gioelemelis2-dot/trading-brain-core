"""Casi d'accettazione del §5 (piano/ACCETTAZIONE-ULTIMO-LOTTO.md) sul candidato: le prove nominate nel §5 e quelle
che portano nel nome i difetti del lotto (#158–#164) esistono, girano e passano?

Uso, dalla radice di una copia del candidato con la storia git (worktree):
    python -s -B accettazione_s5.py
Usa l'interprete con cui è lanciato. Legge il §5, raccoglie i nomi fra apici inversi che cominciano con test_ o Test,
aggiunge le classi e le prove con 158–164 nel nome, trova il modulo di ognuno, le fa girare con unittest -v -k (rete
bloccata, -W error) e controlla che ogni nome abbia almeno una prova eseguita e nessuna fallita o saltata.
Esce con 1 se qualcosa non torna.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

RADICE = Path.cwd()
DOC = RADICE / "brain/piano/ACCETTAZIONE-ULTIMO-LOTTO.md"
SENZA_RETE = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9",
                  https_proxy="http://127.0.0.1:9", http_proxy="http://127.0.0.1:9", NO_PROXY="", no_proxy="")
# riga di unittest -v: «nome (modulo.Classe) ... ok» su 3.9, «nome (modulo.Classe.nome) ... ok» su 3.13
RIGA = re.compile(r"^(\w+) \(([\w.]+)\)(?:\n.*?)? \.\.\. (ok|FAIL|ERROR|skipped.*|expected failure|unexpected success)$",
                  re.M)


def main():
    testo = DOC.read_text(encoding="utf-8")
    s5 = testo[testo.index("## 5. "):]
    nomi_s5 = sorted(set(re.findall(r"`((?:test_|Test)\w+)`", s5)))
    file_test = sorted(f for f in RADICE.glob("brain/**/test_*.py") if not f.as_posix().count("/collaborazione/"))
    definiti = {}
    for f in file_test:
        modulo = f.relative_to(RADICE).as_posix()[:-3].replace("/", ".")
        for m in re.finditer(r"^\s*(?:def|class) ((?:test_|Test)\w+)", f.read_text(encoding="utf-8"), re.M):
            definiti.setdefault(m.group(1), set()).add(modulo)
    nomi_difetti = sorted(n for n in definiti if re.search(r"15[89]|16[0-4]", n))
    problemi = []
    nomi = sorted(set(nomi_s5) | set(nomi_difetti))
    mancanti = [n for n in nomi if n not in definiti]
    for n in mancanti:
        problemi.append(f"{n}: nominato nel §5 ma non definito in nessun file di prova")
    moduli = sorted({m for n in nomi if n in definiti for m in definiti[n]})
    print(f"Python {sys.version.split()[0]}; nomi dal §5: {len(nomi_s5)}; nomi con i difetti 158–164: {len(nomi_difetti)}; "
          f"insieme: {len(nomi)}; moduli: {', '.join(moduli)}")
    cmd = [sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", "-v"]
    for n in nomi:
        if n in definiti:
            cmd += ["-k", n]
    r = subprocess.run(cmd + moduli, cwd=RADICE, capture_output=True, text=True, env=SENZA_RETE, timeout=3600)
    uscita = r.stdout + r.stderr
    righe = RIGA.findall(uscita)
    print(f"unittest: codice {r.returncode}; righe d'esito {len(righe)}; ultima riga: "
          f"{(uscita.strip().splitlines() or [''])[-1]!r}")
    if r.returncode != 0:
        problemi.append(f"unittest ha restituito {r.returncode}")
    for n in nomi:
        if n not in definiti:
            continue
        sue = [(p, e) for (p, dove, e) in righe if p == n or f".{n}." in f".{dove}." or dove.endswith(f".{n}")]
        ok = sum(1 for _, e in sue if e == "ok")
        altri = [f"{p}: {e}" for p, e in sue if e != "ok"]
        print(f"  {n}: {ok} ok" + (f"; NON OK: {altri}" if altri else ""))
        if ok == 0:
            problemi.append(f"{n}: nessuna prova eseguita con esito ok")
        if altri:
            problemi.append(f"{n}: {altri}")
    for p in problemi:
        print("PROBLEMA:", p)
    return 1 if problemi else 0


if __name__ == "__main__":
    sys.exit(main())
