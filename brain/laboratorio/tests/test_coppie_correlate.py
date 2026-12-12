"""Test di ipotesi/fattibilita/coppie_correlate.py, scritti PRIMA della correzione (rettifica DGS-35 §A, 12/12/2026).
Il numero minimo di trade per una potenza dell'80% si arrotonda PER ECCESSO: con l'intero piu' vicino 1601 e 1130
danno 79,9958% e 79,9917%, cioe' meno dell'80%. Solo aritmetica, nessun dato. Uso (dalla radice del repository):
  python3 -s -B -W error -m unittest brain.laboratorio.tests.test_coppie_correlate
"""
import importlib.util
import io
import unittest
from contextlib import redirect_stdout
from math import sqrt
from pathlib import Path

_FILE = Path(__file__).resolve().parents[1] / "ipotesi" / "fattibilita" / "coppie_correlate.py"
_spec = importlib.util.spec_from_file_location("coppie_correlate", _FILE)
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)


class TestMinimoIntero(unittest.TestCase):
    CASI = (  # (descrizione, mu, sigma, confine, minimo atteso secondo DGS-35 §A)
        ("gamba singola", 0.25, 1.0, 0.20, 3140),
        ("rho 0,7", 0.25, sqrt(1 - 0.49), 0.20, 1602),
        ("rho 0,8", 0.25, 0.6, 0.20, 1131),
        ("rho 0,9", 0.25, sqrt(1 - 0.81), 0.20, 597),
        ("R al 60%, confine fermo a 0,20", 0.25 / 0.6, 1.0, 0.20, 168),
        ("R al 60%, confine economico invariato", 0.25 / 0.6, 1.0, 0.20 / 0.6, 1131),
    )

    def test_valori_di_dgs35(self):
        for nome, mu, s, c, atteso in self.CASI:
            with self.subTest(nome):
                self.assertEqual(C.trade_minimi(mu, s, c), atteso)

    def test_e_davvero_il_minimo(self):
        """Proprieta' che non dipende dai numeri di DGS-35: con n si arriva all'80%, con n-1 no."""
        for nome, mu, s, c, _ in self.CASI:
            with self.subTest(nome):
                n = C.trade_minimi(mu, s, c)
                self.assertGreaterEqual(C.potenza(n, mu, s, c), 0.80)
                self.assertLess(C.potenza(n - 1, mu, s, c), 0.80)

    def test_intero_piu_vicino_non_basta(self):
        """I due casi rettificati: l'arrotondamento al piu' vicino resta sotto l'80%."""
        self.assertLess(C.potenza(1601, 0.25, sqrt(1 - 0.49)), 0.80)
        self.assertLess(C.potenza(1130, 0.25, 0.6), 0.80)
        self.assertAlmostEqual(C.potenza(1601, 0.25, sqrt(1 - 0.49)), 0.799958, places=6)
        self.assertAlmostEqual(C.potenza(1130, 0.25, 0.6), 0.799917, places=6)

    def test_uscita_stampa_i_minimi_corretti(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            C.main()
        testo = buf.getvalue()
        for n in ("trade80 3140", "trade80 1602", "trade80 1131", "trade80 597", "trade80 168"):
            self.assertIn(n, testo)
        for sbagliato in ("trade80 1601", "trade80 1130", "trade80 167"):
            self.assertNotIn(sbagliato, testo)

    def test_le_dodici_potenze_restano_quelle_del_messaggio_31(self):
        """DGS-35: le 12 percentuali tornano (n equivalente arrotondato al piu' vicino una sola volta)."""
        buf = io.StringIO()
        with redirect_stdout(buf):
            C.main()
        testo = buf.getvalue()
        for p in ("70.9%", "59.5%", "51.0%", "94.4%", "77.7%", "63.0%",
                  "55.9%", "45.6%", "38.5%", "84.7%", "62.8%", "48.6%"):
            self.assertIn(f"potenza {p}", testo)


if __name__ == "__main__":
    unittest.main()
