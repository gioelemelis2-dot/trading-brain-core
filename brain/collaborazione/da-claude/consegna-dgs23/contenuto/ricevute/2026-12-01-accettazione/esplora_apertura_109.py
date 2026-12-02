"""Esplorazione: lacuna SOLO nell'intervallo d'apertura (08:00-08:30 di Londra) di una seduta di verifica."""
import unittest
from datetime import datetime, time, timezone
from brain.laboratorio.simulatori import orb_londra as O
from brain.laboratorio.tests.test_esegui_verifica import (TestLacuneNeiDati, RV, M,  # noqa
                                                          setUpModule, tearDownModule)


class Esplora(TestLacuneNeiDati):
    def test_apertura(self):
        g = self.verifica[300]
        mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
        taglio = int((O._utc(g, time(8, 30)) - mezzanotte).total_seconds())
        for lato in ("BID", "ASK"):
            with self.subTest(lato=lato):
                self.ricomincia()
                minuti = M._minuti(g, True)
                tagliati = [m for m in minuti if m[0] >= taglio]
                print(f"\n{g} {lato}: minuti {len(minuti)} -> {len(tagliati)} (tolti {len(minuti) - len(tagliati)})")
                self.sostituisci(lato, g, M._bi5(tagliati, 0 if lato == "BID" else M.SPREAD), "dati")
                r = self.esegui(self.prepara())
                rec = RV.record_esito(self.riserva, "P1")
                coppia = [c for c in rec["coppie"] if c[0] == g.isoformat()]
                print(f"{lato}: esito {r['esito']}, lacune {rec['lacune']}, coppia della seduta {coppia}")


if __name__ == "__main__":
    unittest.main()
