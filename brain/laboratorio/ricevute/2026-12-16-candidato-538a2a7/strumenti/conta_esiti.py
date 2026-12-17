"""Conta gli esiti della campagna CT-11 per versione, con chiave (corridore, mutante).
Uso: python3 -I -B conta_esiti.py <file di log>...   (anche i .interrotto: un esito c'è solo a suite finita)"""
import re, sys
from collections import defaultdict
riga = re.compile(r'^(UCCISO|VIVO)\s+(\S+)(?:\s+(.*))?$')
nome = re.compile(r'mutazioni_([a-z_]+)_py(313|39)\.txt')
esiti = {"3.13": {}, "3.9": {}}
contrasti = []
for p in sys.argv[1:]:
    m = nome.search(p)
    if not m:
        continue
    corr, ver = m.group(1), ("3.13" if m.group(2) == "313" else "3.9")
    for r in open(p, encoding="utf-8"):
        x = riga.match(r.rstrip("\n"))
        if not x:
            continue
        chiave = (corr, x.group(2))
        e = (x.group(1), "atteso EQUIVALENTE" in (x.group(3) or ""))
        prima = esiti[ver].get(chiave)
        if prima is not None and prima != e:
            contrasti.append((ver, chiave, prima, e, p))
        esiti[ver][chiave] = e
for ver in ("3.13", "3.9"):
    d = esiti[ver]
    per = defaultdict(int)
    for (c, _i) in d:
        per[c] += 1
    uccisi = sum(1 for e in d.values() if e[0] == "UCCISO")
    eq = sorted(f"{c}:{i}" for (c, i), e in d.items() if e[0] == "VIVO" and e[1])
    vivi = sorted(f"{c}:{i}" for (c, i), e in d.items() if e[0] == "VIVO" and not e[1])
    print(f"Python {ver}: provati {len(d)} su 777, uccisi {uccisi}, equivalenti dichiarati {len(eq)} {eq}, "
          f"sopravvissuti {len(vivi)} {vivi}; per corridore {dict(sorted(per.items()))}")
print("stessi mutanti e stessi esiti sulle due versioni:", esiti["3.13"] == esiti["3.9"])
print("esiti in contrasto fra log della stessa versione:", contrasti or "nessuno")
