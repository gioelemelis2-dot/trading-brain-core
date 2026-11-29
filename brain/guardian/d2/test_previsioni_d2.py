"""Controllo sintetico del segno del P&L lordo (DGS-25): un guadagno e una perdita per ciascun lato, più i valori
trascritti di S1, senza chiedere altre operazioni al titolare. Uso (da brain/guardian): python3 -s -B -m unittest d2.test_previsioni_d2"""
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from d2.previsioni_d2 import pnl_lordo  # noqa: E402


class TestSegnoDelPnL(unittest.TestCase):
    def test_quattro_casi(self):
        self.assertEqual(pnl_lordo("acquisto", D("3600.00"), D("3602.00")), D("2.00"))    # acquisto in guadagno
        self.assertEqual(pnl_lordo("acquisto", D("3600.00"), D("3598.00")), D("-2.00"))   # acquisto in perdita
        self.assertEqual(pnl_lordo("vendita", D("3600.00"), D("3597.00")), D("3.00"))     # vendita in guadagno
        self.assertEqual(pnl_lordo("vendita", D("3600.00"), D("3603.00")), D("-3.00"))    # vendita in perdita

    def test_valori_trascritti_di_s1(self):
        self.assertEqual(pnl_lordo("vendita", D("3621.35"), D("3622.19")), D("-0.84"))    # a posizione aperta
        self.assertEqual(pnl_lordo("vendita", D("3621.35"), D("3625.00")), D("-3.65"))    # alla chiusura

    def test_lato_sconosciuto(self):
        with self.assertRaises(ValueError):
            pnl_lordo("buy", D("1"), D("2"))


if __name__ == "__main__":
    unittest.main()
