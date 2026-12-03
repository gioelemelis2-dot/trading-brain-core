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
    # «per il codice»: la regola di `orb_londra` se c'è `quote_eseguibili` (#108 corretto), altrimenti quella di prima.
    # La sonda chiama `simula` su minuti dati a mano: la correzione agisce prima, in `prepara`, che toglie dal giorno i
    # minuti non eseguibili (test_108_estremi_ask_sotto_bid_minuto_non_eseguibile). Correzione della sonda del 03/12.
    regola = getattr(O, "quote_eseguibili", lambda b, a: a[0] >= b[0] and a[3] >= b[3])
    righe[nome] = {"minuto_3_eseguibile_per_il_codice": regola(m[1], m[2]),
                   "ask_min_sotto_bid_min": m[2][2] < m[1][2],
                   "esito": None if r is None else {k: r[k] for k in ("motivo", "r") if k in r}}
print(json.dumps(righe, ensure_ascii=False))
