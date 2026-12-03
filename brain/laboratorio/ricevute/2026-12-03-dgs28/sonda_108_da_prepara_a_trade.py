"""Sonda (DGS-28, §4): #108 seguito da `prepara` fino all'esito del trade, senza giornate costruite a mano.
Giornata di acquisto del mercato di prova: come `test_orb_londra.rialzo` fino al segnale delle 08:45, poi il prezzo resta
a 2003, quindi senza il minuto contraddittorio il target non arriva. Alle 09:10 il MASSIMO BID
sale a 2050 (sopra il target) mentre l'ASK di quel minuto resta com'era: massimo ASK sotto il massimo BID, minuto
contraddittorio, con apertura e chiusura in regola. Un acquisto esce al target se il massimo BID lo tocca. Si confronta
con la stessa giornata senza il minuto contraddittorio. Dati inventati; uscita: una riga JSON."""
import json
import sys
from datetime import datetime, timezone

sys.path.insert(0, ".")
from brain.laboratorio.simulatori import orb_londra as O              # noqa: E402
from brain.laboratorio.tests import test_orb_londra as T              # noqa: E402

UTC = timezone.utc


def piatto(t):
    from datetime import time
    return T.rialzo(t) if t.time() < time(8, 45) else (2003.0, 2003.0, 2003.0, 2003.0)


def esito(contraddittorio):
    m = T.Mercato()
    m.storia(T.G)
    m.giornata(T.G, piatto)
    t = datetime(T.G.year, T.G.month, T.G.day, 9, 10, tzinfo=UTC)
    if contraddittorio:
        o, h, l, c = m.bid[t]
        m.bid[t] = (o, 2050.0, l, c)                                  # massimo BID oltre il target; ASK invariato
    g = [x for x in O.prepara(m.bid, m.ask) if x.data == T.G][0]
    tr = O.trade([g], O.V_T)
    return {"minuto_0910_usato": t in [x[0] for x in (g.minuti or [])], "minuti_scartati": g.minuti_scartati,
            "trade": [{k: x[k] for k in ("motivo", "r") if k in x} for x in tr]}


print(json.dumps({"normale": esito(False), "contraddittorio": esito(True)}, ensure_ascii=False))
