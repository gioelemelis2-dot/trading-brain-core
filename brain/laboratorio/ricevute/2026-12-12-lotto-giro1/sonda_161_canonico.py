"""Sonda (fuori dal repository): fermo PRIMA dell'ancoraggio con --riserva non canonica, mentre la prenotazione P1 del
registro canonico (RADICE/REL_RISERVA) è già autorizzata. Che cosa dice il classificatore #161?"""
import contextlib
import io
import shutil
import unittest
from unittest import mock

import brain.laboratorio.tests.test_esegui_verifica as TV

EV, RV, S, ORA = TV.EV, TV.RV, TV.S, TV.ORA
setUpModule, tearDownModule = TV.setUpModule, TV.tearDownModule


class Sonda(TV.Percorso):
    def scenario(self, quale):
        scheda = self.prepara()
        prima = self.d / "copia_prenotata.json"
        shutil.copyfile(self.riserva, prima)                         # P1 ancora «prenotato» (copia non canonica)
        RV.autorizza(self.riserva, "P1", 1, "h" * 64, ORA)            # P1 autorizzata nel registro che sarà canonico
        radice = self.d / "radice"
        canonica = radice / EV.REL_RISERVA
        canonica.parent.mkdir(parents=True)
        shutil.copyfile(self.riserva, canonica)
        riserva = {"canonica": canonica, "inesistente": self.d / "x", "copia prenotata": prima}[quale]
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(self.d / "r.txt"), "--ora", "ora-errata"]
        errore = io.StringIO()
        with mock.patch.object(EV, "ANCORA_GIT", True), mock.patch.object(EV, "RADICE", radice), \
                contextlib.redirect_stderr(errore), contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main(argomenti)
        stato = RV.prenotazione(canonica, "P1")["stato"]
        print(f"\n[{quale}] rc={rc} stato canonico di P1={stato} chiamate={self.chiamate}\n  {errore.getvalue().strip()}")

    def test_1_riserva_canonica(self):
        self.scenario("canonica")

    def test_2_riserva_inesistente(self):
        self.scenario("inesistente")

    def test_3_copia_non_canonica_prenotata(self):
        self.scenario("copia prenotata")


if __name__ == "__main__":
    unittest.main(verbosity=2)
