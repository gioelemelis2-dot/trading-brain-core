"""Sonda (DGS-28, nota 3 della revisione interna): `misura_lacune._eseguibile` (contorno) concorda con
`orb_londra.quote_eseguibili` (simulatore) su tutti i casi? Per ognuno dei 4 prezzi l'ASK è sotto, uguale o sopra il
BID (3^4 = 81 casi), con i volumi positivi o uno dei due a zero. Ordine dei campi: grezzo del file (o, c, lo, hi, vol),
quote del simulatore (o, h, l, c). Atteso: con entrambi i volumi positivi le due regole coincidono; con un volume a zero
la misura dice «non eseguibile», come il simulatore, dove quel minuto non c'è (la decodifica scarta i record a volume
zero). Dati inventati; uscita: una riga JSON."""
import itertools
import json
import sys

sys.path.insert(0, ".")
from brain.laboratorio.simulatori import orb_londra as O     # noqa: E402
from brain.laboratorio.studi import misura_lacune as ML       # noqa: E402

casi = diversi = 0
volumi_zero_eseguibili = 0
for rel in itertools.product((-1, 0, 1), repeat=4):            # ASK − BID per (o, h, l, c)
    bid = (100, 104, 96, 101)                                  # o, h, l, c
    ask = tuple(b + 2 * d for b, d in zip(bid, rel))
    for vb, va in ((1.0, 1.0), (0.0, 1.0), (1.0, 0.0), (0.0, 0.0)):
        grezzo_b = (bid[0], bid[3], bid[2], bid[1], vb)        # o, c, lo, hi, vol
        grezzo_a = (ask[0], ask[3], ask[2], ask[1], va)
        m = ML._eseguibile(grezzo_b, grezzo_a)
        s = O.quote_eseguibili(bid, ask) if vb > 0 and va > 0 else False
        casi += 1
        diversi += m != s
        volumi_zero_eseguibili += m and not (vb > 0 and va > 0)
print(json.dumps({"casi": casi, "discordanze": diversi, "eseguibili_con_un_volume_zero": volumi_zero_eseguibili}))
