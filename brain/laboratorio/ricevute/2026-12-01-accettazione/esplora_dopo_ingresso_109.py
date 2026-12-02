"""Esplorazione: un solo minuto mancante DOPO l'ingresso (quello in cui il prezzo tocca il target)."""
import unittest
from datetime import datetime, time, timezone
from brain.laboratorio.simulatori import orb_londra as O
from brain.laboratorio.tests.test_esegui_verifica import (TestLacuneNeiDati, RV, M,  # noqa
                                                          setUpModule, tearDownModule)
P = M.P


def giornata(g, togli_10=False):
    """Range e segnale come il mercato sintetico; poi fermo a P+3; alle 10:00 un picco a P+20 (target); dalle 10:01
    a P-3 (stop)."""
    mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
    out = []
    for sec, o, c, lo, hi, v in M._minuti(g, True):
        locale = datetime.fromtimestamp(mezzanotte.timestamp() + sec, timezone.utc).astimezone(O.LONDRA).time()
        if locale >= time(8, 46):
            if locale < time(10, 0):
                o = c = P + 3_000; lo, hi = o - 100, o + 100
            elif locale == time(10, 0):
                if togli_10:
                    continue
                o = c = P + 3_000; lo, hi = o - 100, P + 20_000
            else:
                o = c = P - 3_000; lo, hi = o - 100, o + 100
        out.append((sec, o, c, lo, hi, v))
    return out


class Esplora(TestLacuneNeiDati):
    def test_dopo_ingresso(self):
        g = self.verifica[300]
        for nome, togli in (("tutti i minuti", None), ("ASK senza il minuto delle 10:00", "ASK"),
                            ("BID senza il minuto delle 10:00", "BID")):
            with self.subTest(caso=nome):
                self.ricomincia()
                for lato in ("BID", "ASK"):
                    minuti = giornata(g, togli_10=(lato == togli))
                    self.sostituisci(lato, g, M._bi5(minuti, 0 if lato == "BID" else M.SPREAD), "dati")
                r = self.esegui(self.prepara())
                rec = RV.record_esito(self.riserva, "P1")
                coppia = [c for c in rec["coppie"] if c[0] == g.isoformat()]
                print(f"\n{g} {nome}: esito {r['esito']}, lacune {rec['lacune']}, coppia {coppia}")


if __name__ == "__main__":
    unittest.main()
