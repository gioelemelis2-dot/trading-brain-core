"""Sonda (DGS-27 Q3, #108): un minuto con apertura e chiusura ASK ≥ BID (quindi «eseguibile» per il codice) ma con il
MINIMO ASK sotto il MINIMO BID: incompatibile con ASK ≥ BID istante per istante. Si confronta l'esito di una vendita
con il minuto coerente e con quello contraddittorio. Dati sintetici; uscita: una riga JSON."""
import json
import sys
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, ".")
from brain.laboratorio.simulatori import orb_londra as O   # noqa: E402

par = O.V_T
g = date(2011, 4, 18)
t0 = datetime(2011, 4, 18, 9, 0, tzinfo=timezone.utc)
SP = 0.3


def minuti(contraddittorio):
    out = []
    for k in range(10):
        b = (1400.0, 1400.5, 1399.5, 1400.0)                          # BID: o, h, l, c
        a = tuple(x + SP for x in b)                                 # ASK coerente: ogni prezzo + spread
        if contraddittorio and k == 3:
            a = (a[0], a[1], 1390.0, a[3])                           # minimo ASK 9,8 sotto il minimo BID
        out.append((t0 + timedelta(minutes=k), b, a))
    return out


righe = {}
for nome in ("coerente", "contraddittorio"):
    giorno = O.Giorno(g, 8.0, 1404.0, 1396.0, True, "valido", "vendita", minuti(nome == "contraddittorio"))
    m = giorno.minuti[3]
    r = O.simula(giorno, "vendita", par)
    righe[nome] = {"minuto_3_eseguibile_per_il_codice": m[2][0] >= m[1][0] and m[2][3] >= m[1][3],
                   "ask_min_sotto_bid_min": m[2][2] < m[1][2],
                   "esito": None if r is None else {k: r[k] for k in ("motivo", "r") if k in r}}
print(json.dumps(righe, ensure_ascii=False))
