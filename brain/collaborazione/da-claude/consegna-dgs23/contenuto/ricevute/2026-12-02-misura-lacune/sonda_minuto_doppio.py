"""Sonda (DGS-26 Q4): un minuto DOPPIO al posto di un minuto mancante non deve compensarlo.
Giornata vinta del mercato sintetico; sul lato L si toglie il record delle 08:10 e si ripete quello delle 08:09
(stesso numero di record della giornata completa). Registro aggiornato in modo coerente. Si osserva l'esito."""
import json, lzma, sys, unittest
from datetime import datetime, time as ora_, timezone
sys.path.insert(0, ".")
from brain.laboratorio.tests import test_esegui_verifica as T
M, RV = T.M, T.RV

def setUpModule():
    T.setUpModule()

def tearDownModule():
    if hasattr(T, 'tearDownModule'):
        T.tearDownModule()

class Sonda(T.TestLacuneNeiDati):
    def doppio(self, lato, g):
        mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
        sec = lambda h, m: int((M.O._utc(g, ora_(h, m)) - mezz).total_seconds())
        s09, s10 = sec(8, 9), sec(8, 10)
        sp = 0 if lato == "BID" else M.SPREAD
        rec = []
        for s, o, c, lo, hi, v in M._minuti(g, True):
            if s == s10:
                continue
            rec.append(M.DK.RECORD.pack(s, o + sp, c + sp, lo + sp, hi + sp, v))
            if s == s09:
                rec.append(rec[-1])
        assert len(rec) == len(M._minuti(g, True))
        return lzma.compress(b"".join(rec), format=lzma.FORMAT_ALONE)

    def test_sonda(self):
        g = self.verifica[300]
        for lato in ("BID", "ASK"):
            self.ricomincia()
            self.sostituisci(lato, g, self.doppio(lato, g), "dati")
            try:
                r = self.esegui(self.prepara()); fuori = {"esito_tecnico": r.get("esito_tecnico"), "esito": r.get("esito")}
            except BaseException as e:
                fuori = {"eccezione": type(e).__name__, "messaggio": str(e)[:200]}
            rec = RV.record_esito(self.riserva, "P1")
            out = {"lato": lato, "giorno": g.isoformat(), "uscita": fuori, "chiamate": list(self.chiamate),
                   "eventi": self.eventi(),
                   "aperture": [(a["id"], a["esito"]) for a in RV.stato(self.riserva)["aperture"]],
                   "record": None if rec is None else {k: rec.get(k) for k in ("esito", "esito_tecnico", "causa", "lacune")},
                   # il record dell'arresto I non ha le coppie (correzione della sonda, 02/12: prima cadeva qui)
                   "coppia_del_giorno": None if rec is None else [c for c in rec.get("coppie", []) if c[0] == g.isoformat()]}
            print(json.dumps(out, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    unittest.main(argv=["x", "Sonda.test_sonda"], verbosity=1)
