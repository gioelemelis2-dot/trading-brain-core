"""Test della misura delle lacune sullo SVILUPPO (laboratorio/studi/misura_lacune.py), 02/12/2026, D-62 e DGS-26 Q1.
Scritti PRIMA del codice. Solo dati inventati (mercato sintetico), nessuna rete.

Che cosa misura: per ogni seduta di Londra della finestra (calendario della strategia) e per ogni lato, i minuti della
sessione 08:00–16:45 con scambi, con il record ma senza scambi (volume zero) e senza record. Due letture della regola
di D-62: «R» (lacuna = record mancante) e «S» (lacuna = minuto senza scambi, record mancante o volume zero).
Propagazione di D-62: una lacuna prima delle 08:45 rende non valutabili la seduta e le 20 successive; dalle 08:45 solo
la seduta. I feriali esclusi dal calendario della strategia (festività, vigilie: `orb_londra.esclusi`) si contano a parte e non
si misurano. Uscita: SOLO conteggi; mai prezzi, mai date. Rifiuta ogni data
prima del 15/11/2023 (la riserva non si legge).
Uso: python3 -s -B -W error -m unittest brain.laboratorio.tests.test_misura_lacune
"""
import io
import json
import lzma
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date, datetime, time, timezone
from pathlib import Path
from unittest import mock

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.dati.pipeline import dukascopy as DK                     # noqa: E402
from brain.laboratorio.simulatori import orb_londra as O            # noqa: E402
from brain.laboratorio.studi import misura_lacune as ML             # noqa: E402
from brain.laboratorio.tests import mercato_sintetico as MS         # noqa: E402

INIZIO = date(2024, 1, 8)
FINE = MS.fine_per_sedute(INIZIO, 60)


def locale(g, hh, mm):
    """Secondi dalla mezzanotte UTC del minuto hh:mm di Londra del giorno g."""
    return int((O._utc(g, time(hh, mm)) - datetime(g.year, g.month, g.day, tzinfo=timezone.utc)).total_seconds())


class TestMisura(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.cache = Path(self._t.name) / "cache"
        MS.scrivi(self.cache, INIZIO, FINE, 0.5, 3)
        self.sedute = MS.sedute(INIZIO, FINE)

    def tearDown(self):
        self._t.cleanup()

    def riscrivi(self, lato, g, togli=(), fermi=()):
        """Il file del giorno g con i minuti `togli` senza record e i minuti `fermi` con volume zero."""
        spread = 0 if lato == "BID" else MS.SPREAD
        grezzo = b""
        for s, o, c, lo, hi, v in MS._minuti(g, True):
            if s in togli:
                continue
            grezzo += DK.RECORD.pack(s, o + spread, c + spread, lo + spread, hi + spread, 0.0 if s in fermi else v)
        cartella = "XAUUSD" if lato == "BID" else "XAUUSD_ASK"
        (self.cache / cartella / f"{g.isoformat()}.bi5").write_bytes(lzma.compress(grezzo, format=lzma.FORMAT_ALONE))

    def misura(self, inizio=INIZIO, fine=FINE):
        return ML.misura(self.cache, "XAUUSD", inizio, fine)

    def test_dati_completi_nessuna_lacuna(self):
        m = self.misura()
        self.assertEqual(m["sedute"], 60)
        feriali = sum(1 for k in range((FINE - INIZIO).days + 1) if date.fromordinal(INIZIO.toordinal() + k).weekday() < 5)
        self.assertEqual(m["feriali_esclusi"], feriali - 60)
        self.assertEqual(m["minuti_attesi_per_lato"], 60 * 525)
        for regola in ("R", "S"):
            self.assertEqual(m[regola]["totale_non_valutabili"], 0)
            self.assertEqual(m[regola]["dirette"], {"solo_BID": 0, "solo_ASK": 0, "entrambi": 0})
        self.assertEqual(m["minuti"], {"BID": {"scambi": 31500, "fermi": 0, "assenti": 0},
                                       "ASK": {"scambi": 31500, "fermi": 0, "assenti": 0}})

    def test_record_mancante_dopo_l_ingresso_solo_quella_seduta(self):
        g = self.sedute[10]
        self.riscrivi("ASK", g, togli={locale(g, 10, 0)})
        m = self.misura()
        for regola in ("R", "S"):
            self.assertEqual(m[regola]["dirette"], {"solo_BID": 0, "solo_ASK": 1, "entrambi": 0})
            self.assertEqual((m[regola]["prima_delle_0845"], m[regola]["propagate"], m[regola]["totale_non_valutabili"]),
                             (0, 0, 1))
        self.assertEqual(m["minuti"]["ASK"]["assenti"], 1)

    def test_minuto_senza_scambi_conta_solo_nella_regola_S(self):
        g = self.sedute[10]
        self.riscrivi("BID", g, fermi={locale(g, 8, 10)})
        m = self.misura()
        self.assertEqual(m["R"]["totale_non_valutabili"], 0)                   # il record c'è
        self.assertEqual(m["S"]["dirette"], {"solo_BID": 1, "solo_ASK": 0, "entrambi": 0})
        self.assertEqual((m["S"]["prima_delle_0845"], m["S"]["propagate"], m["S"]["totale_non_valutabili"]), (1, 20, 21))
        self.assertEqual(m["minuti"]["BID"], {"scambi": 31499, "fermi": 1, "assenti": 0})

    def test_confine_delle_0845(self):
        g, h = self.sedute[5], self.sedute[40]
        self.riscrivi("BID", g, togli={locale(g, 8, 44)})                     # ultimo minuto prima: propaga
        self.riscrivi("BID", h, togli={locale(h, 8, 45)})                     # primo minuto dopo: no
        m = self.misura()
        self.assertEqual((m["R"]["prima_delle_0845"], m["R"]["propagate"], m["R"]["totale_non_valutabili"]), (1, 20, 22))

    def test_due_lati_e_lacune_sovrapposte_senza_doppio_conteggio(self):
        g, h = self.sedute[10], self.sedute[15]
        self.riscrivi("BID", g, togli={locale(g, 8, 10)})
        self.riscrivi("ASK", g, togli={locale(g, 9, 0)})
        self.riscrivi("BID", h, togli={locale(h, 8, 5)})
        m = self.misura()
        self.assertEqual(m["R"]["dirette"], {"solo_BID": 1, "solo_ASK": 0, "entrambi": 1})
        self.assertEqual(m["R"]["prima_delle_0845"], 2)
        self.assertEqual(m["R"]["totale_non_valutabili"], 26)                 # sedute 10…35 distinte
        self.assertEqual(m["R"]["propagate"], 24)                             # 26 meno le 2 dirette

    def test_propagazione_troncata_al_bordo_della_finestra(self):
        g = self.sedute[-3]
        self.riscrivi("ASK", g, togli={locale(g, 8, 0)})
        m = self.misura()
        self.assertEqual((m["R"]["propagate"], m["R"]["totale_non_valutabili"]), (2, 3))

    def test_file_mancante_e_file_vuoto(self):
        g, h = self.sedute[20], self.sedute[50]
        (self.cache / "XAUUSD_ASK" / f"{g.isoformat()}.bi5").unlink()
        (self.cache / "XAUUSD" / f"{h.isoformat()}.bi5").write_bytes(b"")
        m = self.misura()
        self.assertEqual(m["R"]["dirette"], {"solo_BID": 1, "solo_ASK": 1, "entrambi": 0})
        self.assertEqual(m["file"], {"BID": {"mancanti": 0, "vuoti": 1}, "ASK": {"mancanti": 1, "vuoti": 0}})
        self.assertEqual(m["minuti"]["ASK"]["assenti"], 525)

    def test_minuti_assenti_per_seduta_a_fasce(self):
        g, h = self.sedute[10], self.sedute[30]
        self.riscrivi("BID", g, togli={locale(g, 10, 0)})
        self.riscrivi("ASK", h, togli={locale(h, 11, k) for k in range(10)})
        m = self.misura()
        self.assertEqual(m["R"]["fasce_minuti_per_lato"], {"1": 1, "2-5": 0, "6-30": 1, "31+": 0})

    def test_feriali_esclusi_dal_calendario_contati_a_parte_e_non_misurati(self):
        a, b = date(2024, 12, 16), date(2025, 1, 10)
        MS.scrivi(self.cache, a, b, 0.5, 4)
        g = date(2024, 12, 24)                                                # vigilia: esclusa da orb_londra
        self.riscrivi("BID", g, togli={locale(g, 8, 10)})
        m = self.misura(a, b)
        self.assertEqual((m["sedute"], m["feriali_esclusi"]), (15, 5))       # 24, 25, 26, 31/12 e 1/01
        self.assertEqual(m["R"]["totale_non_valutabili"], 0)

    def test_per_anno(self):
        g = self.sedute[10]
        self.riscrivi("ASK", g, togli={locale(g, 10, 0)})
        self.assertEqual(self.misura()["R"]["dirette_per_anno"], {"2024": 1})

    def test_riserva_rifiutata_senza_leggere_nulla(self):
        with mock.patch.object(DK, "_decomprimi") as letto, mock.patch.object(Path, "read_bytes") as aperto:
            with self.assertRaisesRegex(ValueError, "15/11/2023"):
                ML.misura(self.cache, "XAUUSD", date(2023, 11, 14), FINE)
            with self.assertRaisesRegex(ValueError, "15/11/2023"):
                ML.misura(self.cache, "XAUUSD", date(2005, 1, 3), date(2005, 2, 1))
        letto.assert_not_called()
        aperto.assert_not_called()

    def test_mai_prezzi_ne_date_nell_uscita(self):
        g = self.sedute[10]
        self.riscrivi("ASK", g, togli={locale(g, 10, 0)})
        out, j = io.StringIO(), Path(self._t.name) / "m.json"
        with redirect_stdout(out):
            codice = ML.main(["--cache", str(self.cache), "--inizio", INIZIO.isoformat(), "--fine", FINE.isoformat(),
                              "--json", str(j)])
        self.assertEqual(codice, 0)
        for testo in (out.getvalue(), j.read_text(encoding="utf-8")):
            self.assertIsNone(re.search(r"\d+\.\d{2,}", testo))               # nessun prezzo
            self.assertIsNone(re.search(r"\d{4}-\d{2}-\d{2}", testo.replace(INIZIO.isoformat(), "")
                                        .replace(FINE.isoformat(), "")))      # solo le date della finestra chiesta
        self.assertEqual(json.loads(j.read_text(encoding="utf-8"))["R"]["totale_non_valutabili"], 1)

    def test_riga_di_comando(self):
        with redirect_stdout(io.StringIO()):
            self.assertEqual(ML.main(["--cache", str(self.cache), "--inizio", "2024-02-01", "--fine", "2024-01-08"]), 2)
            self.assertEqual(ML.main(["--cache", str(self.cache), "--inizio", "2023-01-02", "--fine", "2024-01-08"]), 2)
            self.assertEqual(ML.main(["--cache", str(self.cache / "niente"), "--inizio", "2024-01-08",
                                      "--fine", "2024-01-31"]), 2)


if __name__ == "__main__":
    unittest.main()
