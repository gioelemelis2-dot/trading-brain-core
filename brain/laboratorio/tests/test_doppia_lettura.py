"""Test della doppia lettura indipendente (laboratorio/studi/doppia_lettura.py), 04/12/2026, D-67 e proposta di
aggiunte al modello H-003 (§C). Scritti PRIMA del codice. Solo dati inventati, nessuna rete.

Che cosa fa lo strumento: due «letture» della stessa fonte, scritte da due lettori diversi come funzioni che da una
giornata inventata ricavano le azioni (ingressi, uscite), girano sullo stesso banco di giornate limite. Ogni giornata in
cui fanno cose diverse è un'ambiguità trovata, con il suo esempio già pronto.
Uso: python3 -s -B -W error -m unittest brain.laboratorio.tests.test_doppia_lettura
"""
import sys
import unittest
from datetime import timedelta
from pathlib import Path

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.laboratorio.studi import doppia_lettura as DL     # noqa: E402

LIVELLO = 100.0


def ingresso_sul_massimo(g):
    """Lettura A di «si entra quando il prezzo supera 100»: basta che il massimo BID del minuto lo superi."""
    for t, bid, _ask in g.minuti:
        if bid[1] > LIVELLO:
            return [("ingresso", t.strftime("%H:%M"))]
    return []


def ingresso_sulla_chiusura(g):
    """Lettura B della stessa frase: serve una chiusura BID sopra 100."""
    for t, bid, _ask in g.minuti:
        if bid[3] > LIVELLO:
            return [("ingresso", t.strftime("%H:%M"))]
    return []


def uscita(prima_lo_stop):
    """Dopo l'ingresso al primo minuto, stop a 99 e target a 102. Se nello stesso minuto si toccano entrambi, una lettura
    sceglie lo stop e l'altra il target: la barra al minuto non dice quale è venuto prima (#108)."""
    def lettura(g):
        for t, bid, _ask in g.minuti[1:]:
            tocca_stop, tocca_target = bid[2] <= 99.0, bid[1] >= 102.0
            if tocca_stop and tocca_target:
                return [("uscita", t.strftime("%H:%M"), "stop" if prima_lo_stop else "target")]
            if tocca_stop:
                return [("uscita", t.strftime("%H:%M"), "stop")]
            if tocca_target:
                return [("uscita", t.strftime("%H:%M"), "target")]
        return []
    return lettura


class TestGiornateLimite(unittest.TestCase):
    def test_il_banco_contiene_i_casi_limite_tipici(self):
        nomi = set(DL.giornate_limite())
        for atteso in ("rottura_e_rientro", "chiusura_sopra", "stop_e_target_stesso_minuto", "salto_in_apertura",
                       "minuto_senza_scambi", "ask_sotto_bid", "mezza_giornata", "cambio_ora_legale"):
            self.assertIn(atteso, nomi)

    def test_giornate_ben_formate(self):
        for nome, g in DL.giornate_limite().items():
            with self.subTest(giornata=nome):
                self.assertTrue(g.descrizione)
                tempi = [t for t, _b, _a in g.minuti]
                self.assertEqual(tempi, sorted(tempi))
                self.assertEqual(len(tempi), len(set(tempi)))
                self.assertTrue(all(t.utcoffset() == timedelta(0) for t in tempi))      # orari in UTC
                for _t, bid, ask in g.minuti:
                    o, h, l, c = bid
                    self.assertTrue(l <= min(o, c) and h >= max(o, c))
                    if nome != "ask_sotto_bid":
                        self.assertTrue(all(a >= b for a, b in zip(ask, bid)))

    def test_ask_sotto_bid_solo_nella_sua_giornata(self):
        g = DL.giornate_limite()["ask_sotto_bid"]
        self.assertTrue(any(any(a < b for a, b in zip(ask, bid)) for _t, bid, ask in g.minuti))

    def test_minuto_senza_scambi_ha_un_buco(self):
        g = DL.giornate_limite()["minuto_senza_scambi"]
        passi = {(b[0] - a[0]) for a, b in zip(g.minuti, g.minuti[1:])}
        self.assertIn(timedelta(minutes=2), passi)

    def test_cambio_ora_legale_cade_in_un_giorno_di_cambio(self):
        g = DL.giornate_limite()["cambio_ora_legale"]
        self.assertIn(g.data.isoformat(), ("2026-03-29", "2026-03-30", "2026-10-25", "2026-10-26"))


class TestConfronto(unittest.TestCase):
    def test_esempio_supera_100(self):
        """L'esempio della valutazione del 03/12: il prezzo arriva a 101 e chiude a 99. Una lettura entra, l'altra no."""
        diff = DL.confronta(ingresso_sul_massimo, ingresso_sulla_chiusura, DL.giornate_limite())
        nomi = [d["giornata"] for d in diff]
        self.assertIn("rottura_e_rientro", nomi)
        self.assertNotIn("chiusura_sopra", nomi)                   # lì le due letture fanno la stessa cosa
        d = next(x for x in diff if x["giornata"] == "rottura_e_rientro")
        self.assertNotEqual(d["a"], d["b"])
        self.assertTrue(d["descrizione"])

    def test_letture_uguali_nessuna_ambiguita(self):
        self.assertEqual(DL.confronta(ingresso_sul_massimo, ingresso_sul_massimo, DL.giornate_limite()), [])

    def test_stop_e_target_nello_stesso_minuto(self):
        diff = DL.confronta(uscita(True), uscita(False), DL.giornate_limite())
        self.assertEqual([d["giornata"] for d in diff], ["stop_e_target_stesso_minuto"])

    def test_ordine_del_banco_e_simmetria(self):
        g = DL.giornate_limite()
        ab = DL.confronta(ingresso_sul_massimo, ingresso_sulla_chiusura, g)
        ba = DL.confronta(ingresso_sulla_chiusura, ingresso_sul_massimo, g)
        self.assertEqual([d["giornata"] for d in ab], [d["giornata"] for d in ba])
        ordine = list(g)
        self.assertEqual([d["giornata"] for d in ab], [n for n in ordine if n in {d["giornata"] for d in ab}])

    def test_una_lettura_che_si_rompe_e_segnalata(self):
        def rotta(g):
            if g.descrizione and "salto" in g.descrizione:
                raise ValueError("lettura incompleta")
            return ingresso_sul_massimo(g)
        diff = DL.confronta(ingresso_sul_massimo, rotta, DL.giornate_limite())
        d = next(x for x in diff if x["giornata"] == "salto_in_apertura")
        self.assertTrue(str(d["b"]).startswith("errore:"))


if __name__ == "__main__":
    unittest.main()
