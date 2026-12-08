"""Riconciliazione di #157 (DGS-30 §6): per il commit dato, suite ATTESE (suite_attese.txt), TROVATE (stesse regole di
.github/scripts/esegui_test.py, lette dall'albero git del commit), AVVIATE e CONCLUSE (righe OK/KO dei log).
Uso: python3 -I -B riconcilia_suite.py <repo> <commit> <log> [<log> ...]
Legge solo git e i log: non esegue test."""
import re
import subprocess
import sys

RIGA = re.compile(r"^(OK |KO )\s+([0-9.]+)s\s+(\S+(?: \(discover\))?)\s+·\s+(.*)$")
NON_ELENCATA = re.compile(r"^KO\s+suite nuova non elencata in suite_attese\.txt: (\S+)$")
MANCANTE = re.compile(r"^KO\s+suite attesa ma non trovata .*: (\S+)$")


def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True, text=True).stdout


def attese(repo, c):
    righe = (r.strip() for r in git(repo, "show", f"{c}:.github/scripts/suite_attese.txt").splitlines())
    return [r for r in righe if r and not r.startswith("#")]


def trovate(repo, c):
    out = []
    for rel in sorted(git(repo, "ls-tree", "-r", "--name-only", c).splitlines()):
        nome = rel.rsplit("/", 1)[-1]
        if not (rel.startswith("brain/") and nome.startswith("test_") and nome.endswith(".py")):
            continue
        if rel.startswith("brain/collaborazione/") or rel.startswith("brain/guardian/"):
            continue
        out.append(rel[:-3].replace("/", "."))
    return out + ["brain/guardian (discover)"]


def leggi_log(p):
    eseguite, extra = {}, []
    for r in open(p, encoding="utf-8"):
        r = re.sub(r"^\S+Z ", "", r.rstrip("\n"))          # toglie l'orario dei log di GitHub
        m = RIGA.match(r)
        if m:
            eseguite[m.group(3)] = (m.group(1).strip(), m.group(4))
        for rx, k in ((NON_ELENCATA, "non elencata"), (MANCANTE, "attesa ma non trovata")):
            n = rx.match(r)
            if n:
                extra.append((k, n.group(1)))
        if r.startswith(("TUTTO VERDE", "FALLITI")):
            eseguite["__fine__"] = r
    return eseguite, extra


def main():
    repo, c, logs = sys.argv[1], sys.argv[2], sys.argv[3:]
    a, t = attese(repo, c), trovate(repo, c)
    print(f"commit {git(repo, 'rev-parse', c).strip()}")
    print(f"attese {len(a)} · trovate {len(t)}")
    print(f"trovate ma non attese: {[x for x in t if x not in a]}")
    print(f"attese ma non trovate: {[x for x in a if x not in t]}")
    for p in logs:
        e, extra = leggi_log(p)
        fine = e.pop("__fine__", "(riga finale assente)")
        print(f"\n== {p.rsplit('/', 1)[-1]}")
        print(f"avviate e concluse {len(e)} · OK {sum(v[0] == 'OK' for v in e.values())} · "
              f"KO {sum(v[0] == 'KO' for v in e.values())} · prove nelle OK "
              f"{sum(int(re.match(r'(\d+) test', v[1]).group(1)) for v in e.values() if v[0] == 'OK')}")
        print(f"trovate ma non avviate: {[x for x in t if x not in e]}")
        print(f"avviate ma non trovate: {[x for x in e if x not in t]}")
        for k, n in extra:
            print(f"segnalata dal controllo dell'elenco ({k}): {n}")
        for n, (esito, motivo) in sorted(e.items()):
            if esito != "OK" or n.endswith(("test_misura_lacune", "test_ci")):
                print(f"  {esito} {n} · {motivo}")
        print(f"riga finale: {fine}")


if __name__ == "__main__":
    main()
