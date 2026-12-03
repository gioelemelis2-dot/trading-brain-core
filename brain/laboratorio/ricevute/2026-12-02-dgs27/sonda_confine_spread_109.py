"""Sonda (DGS-27, confine di #109): lo spread dello storico viene dal PRIMO minuto eseguibile dalle 08:30, senza limite
superiore (`orb_londra.prepara`). Se nella seduta k i minuti 08:30–08:44 sono senza scambi su ENTRAMBI i lati (R+ non
li considera lacune), il primo eseguibile è alle 08:45 o dopo. Una lacuna alle 08:45 (record ASK mancante) è «dalle
08:45»: per D-62 rende non valutabile solo la seduta k. Si osserva se lo storico delle sedute successive cambia.
Dati sintetici; nessun dato vero. Uscita: una riga JSON."""
import json
import statistics
import sys
import unittest
from datetime import date, datetime, time as ora_, timedelta, timezone
from unittest import mock

sys.path.insert(0, ".")
from brain.laboratorio.tests import test_esegui_verifica as T   # noqa: E402
EV, M = T.EV, T.M


def dati(sedute, k, togli_ask_0845):
    bid, ask, registrati = {}, {}, {"BID": {}, "ASK": {}}
    for i, g in enumerate(sedute):
        mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
        fermi = {M.O._utc(g, ora_(8, m)) for m in range(30, 45)} if g == k else set()
        t45 = M.O._utc(g, ora_(8, 45))
        w = 2_000 + 15 * i
        regs = {"BID": set(), "ASK": set()}
        for s, o, c, lo, hi, _v in M._minuti(g, i % 3 != 0):
            if lo == M.P - 2_500:
                lo, hi = M.P - w, M.P + w
            t = mezz + timedelta(seconds=s)
            for lato, d, sp in (("BID", bid, 0), ("ASK", ask, M.SPREAD)):
                if g == k and lato == "ASK" and t == t45:
                    if togli_ask_0845:
                        continue                                  # record ASK mancante: lacuna «dalle 08:45»
                    sp = M.SPREAD + 400                           # spread proprio di quel minuto, per vederlo
                regs[lato].add(s)                                 # anche i minuti fermi hanno il record
                if t in fermi:
                    continue                                      # volume zero su entrambi i lati: la decodifica li scarta
                d[t] = tuple((x + sp) / 1000 for x in (o, hi, lo, c))
        for lato in regs:
            registrati[lato][g] = frozenset(regs[lato])
    return bid, ask, registrati


def calcolo(bid, ask):
    par = EV.VARIANTI["V-T"]
    with mock.patch.object(EV.O, "median", wraps=statistics.median) as med:
        giorni = EV.O.prepara(bid, ask, par)
    return giorni, [tuple(c.args[0]) for c in med.call_args_list], EV.O.trade(giorni, par)


class Sonda(unittest.TestCase):
    def test_sonda(self):
        sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        k = sedute[30]
        par = EV.VARIANTI["V-T"]
        g0, m0, t0 = calcolo(*dati(sedute, k, False)[:2])
        b1, a1, reg1 = dati(sedute, k, True)
        g1, m1, t1 = calcolo(b1, a1)
        lac = EV.lacune_nei_dati(b1, a1, sedute, reg1)
        nv = EV.non_valutabili(lac, sedute, sedute, par.sessioni_rif)
        dopo = [g for g in sedute if g > k]
        cambiate = sorted({x.data.isoformat() for x, y in zip(g0, g1) if x.data > k and
                           (x.valido, x.motivo, x.lato) != (y.valido, y.motivo, y.lato)})
        print(json.dumps({
            "seduta_k": k.isoformat(),
            "lacune_registrate": lac,
            "sedute_non_valutabili": [g.isoformat() for g in nv],
            "mediane_uguali": m0 == m1,
            "mediane_diverse": sum(1 for x, y in zip(m0, m1) if x != y),
            "sedute_successive_con_validita_o_motivo_diversi": cambiate,
            "trade_successivi_diversi": [x for x in t1 if x["data"] > k] != [x for x in t0 if x["data"] > k],
            "sedute_successive": len(dopo)}, ensure_ascii=False, default=str), flush=True)


if __name__ == "__main__":
    unittest.main(argv=["x"], verbosity=1)
