"""Confronta, sonda per sonda, l'uscita JSONL delle sonde di Gemini (Mac, 3.9.6) con una corsa rifatta qui.
Stampa per ogni sonda: l'esito di Gemini e il nostro (campo `difetto_candidato` delle sonde del giro 1, o
`difetto_presente` delle sonde r20) e le chiavi di `osservato` che differiscono.
Uso: python3 -I -B confronta_sonde.py <jsonl di Gemini> <jsonl rifatto qui>"""
import json, sys

def carica(p):
    return {d["sonda"]: d for d in (json.loads(r) for r in open(p, encoding="utf-8") if r.strip())}

def esito(d):
    return d["difetto_candidato"] if "difetto_candidato" in d else d["difetto_presente"]

def piatto(x, pref=""):
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            out.update(piatto(v, f"{pref}.{k}" if pref else str(k)))
        return out
    return {pref: x}

g, n = carica(sys.argv[1]), carica(sys.argv[2])
uguali = 0
for s in g:
    if s not in n:
        print(f"{s}: assente nella corsa rifatta"); continue
    a, b = piatto(g[s]["osservato"]), piatto(n[s]["osservato"])
    diverse = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    stato = "IDENTICA" if not diverse and esito(g[s]) == esito(n[s]) else "DIVERSA"
    uguali += stato == "IDENTICA"
    print(f"{s}: Gemini difetto={esito(g[s])} · qui difetto={esito(n[s])} · osservato {stato}")
    for k in diverse:
        print(f"    {k}:\n      Gemini: {json.dumps(a.get(k), ensure_ascii=False)[:300]}\n      qui:    {json.dumps(b.get(k), ensure_ascii=False)[:300]}")
print(f"sonde identiche: {uguali}/{len(g)} (corsa rifatta: {len(n)} righe)")
