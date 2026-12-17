"""Indice del candidato (DGS-36 §5.3): impronte e permessi dei file Python e del workflow, differenze dal candidato
precedente. Uso, dalla radice del repository: python3 -I -B indice_candidato.py <commit> <commit precedente>"""
import hashlib
import subprocess
import sys


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def codice(nome):
    return nome.endswith(".py") or nome.startswith(".github/")


def main():
    nuovo, vecchio = sys.argv[1], sys.argv[2]
    nuovo_l, vecchio_l = git("rev-parse", nuovo).strip(), git("rev-parse", vecchio).strip()
    print(f"# Indice del candidato `{nuovo_l}`\n")
    print(f"- albero: `{git('rev-parse', nuovo_l + '^{tree}').strip()}`")
    print(f"- candidato precedente: `{vecchio_l}`\n")
    print("## Differenze dal candidato precedente\n")
    stato = git("diff", "--name-status", vecchio_l, nuovo_l).splitlines()
    cod = [r for r in stato if codice(r.split("\t")[-1])]
    print(f"File cambiati: {len(stato)}; codice e workflow: {len(cod)}; "
          f"altri (documenti, registri, ricevute): {len(stato) - len(cod)}.\n")
    print("| Stato | File |\n|---|---|")
    for r in cod:
        s, *f = r.split("\t")
        print(f"| {s} | `{' → '.join(f)}` |")
    print("\n## Impronte e permessi (codice e workflow del candidato)\n")
    print("| Permessi | SHA-256 | File |\n|---|---|---|")
    for riga in git("ls-tree", "-r", nuovo_l).splitlines():
        meta, nome = riga.split("\t", 1)
        modo, tipo, ogg = meta.split()
        if tipo != "blob" or not codice(nome):
            continue
        dati = subprocess.run(["git", "cat-file", "blob", ogg], capture_output=True, check=True).stdout
        print(f"| {modo} | `{hashlib.sha256(dati).hexdigest()}` | `{nome}` |")


if __name__ == "__main__":
    main()
