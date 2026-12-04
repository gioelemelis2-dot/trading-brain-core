"""Test del simulatore di I-03, momento intraday (laboratorio/simulatori/momento_intraday.py), 04/12/2026, D-68.
Scritti PRIMA del codice, dalla bozza della scheda (laboratorio/ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md, §3–§4).
Numeri calcolati a mano. Solo dati inventati, nessuna rete.

Regole provate (variante base; orario di riferimento T e fuso sono parametri, perché la scelta è ancora aperta):
- il prezzo «a un istante» è la chiusura del minuto che finisce in quell'istante (record con orario d'inizio t − 1 minuto);
- predittore = punto medio a E (E = T − 30 minuti) meno punto medio a T della seduta precedente con dati;
- predittore > 0: acquisto all'apertura ASK del minuto E; < 0: vendita all'apertura BID; = 0: nessun trade;
- uscita all'apertura del minuto T (acquisto al BID, vendita all'ASK); se manca o non è eseguibile, il primo minuto
  successivo eseguibile entro `attesa_massima` minuti, mai uno precedente; altrimenti «senza uscita», senza prezzo;
- un minuto è eseguibile se l'ASK non è sotto il BID su apertura, massimo, minimo e chiusura (#108, D-64).
Uso: python3 -s -B -W error -m unittest brain.laboratorio.tests.test_momento_intraday
"""
import sys
import unittest
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.laboratorio.simulatori import momento_intraday as M     # noqa: E402

UTC = timezone.utc
SPREAD = 0.2
P = M.Parametri()          # predefiniti: America/New_York, chiusura 13:30, 30 minuti, attesa massima 5 minuti


def q(x):
    """Minuto piatto al prezzo x."""
    return (x, x, x, x)


def mercato(giorni, prezzi=None, togli=(), ask_speciali=None, dalle=(17, 0), alle=(18, 45)):
    """Minuti UTC per ogni giorno da `dalle` ad `alle` compresi, piatti a 100 salvo `prezzi` {(giorno, h, m): quota BID};
    l'ASK è il BID + SPREAD salvo `ask_speciali`. `togli`: minuti {(giorno, h, m)} senza record."""
    prezzi, ask_speciali = prezzi or {}, ask_speciali or {}
    out = []
    for g in giorni:
        t = datetime(g.year, g.month, g.day, *dalle, tzinfo=UTC)
        fine = datetime(g.year, g.month, g.day, *alle, tzinfo=UTC)
        while t <= fine:
            k = (g, t.hour, t.minute)
            if k not in togli:
                b = prezzi.get(k, q(100.0))
                a = ask_speciali.get(k, tuple(round(x + SPREAD, 6) for x in b))
                out.append((t, b, a))
            t += timedelta(minutes=1)
    return out


# Gennaio: New York = UTC − 5, quindi T = 13:30 NY = 18:30 UTC, E = 18:00 UTC.
G1, G2 = date(2026, 1, 6), date(2026, 1, 7)


def un_trade(minuti, giorno=G2, p=P):
    esiti = [x for x in M.simula(minuti, p) if x.data == giorno]
    assert len(esiti) == 1, esiti
    return esiti[0]


class TestOrari(unittest.TestCase):
    def test_orari_utc_inverno_e_ora_legale_americana(self):
        # 13:30 di New York: 18:30 UTC in inverno, 17:30 UTC con l'ora legale americana (dall'8/3/2026).
        self.assertEqual(M.istante_di_riferimento(date(2026, 1, 7), P), datetime(2026, 1, 7, 18, 30, tzinfo=UTC))
        self.assertEqual(M.istante_di_riferimento(date(2026, 3, 10), P), datetime(2026, 3, 10, 17, 30, tzinfo=UTC))
        # settimane in cui l'America ha già cambiato ora e l'Europa no (Londra cambia il 29/3/2026)
        self.assertEqual(M.istante_di_riferimento(date(2026, 3, 20), P), datetime(2026, 3, 20, 17, 30, tzinfo=UTC))

    def test_parametri_cambiano_gli_orari(self):
        p = M.Parametri(fuso="Europe/London", chiusura=time(16, 30))
        self.assertEqual(M.istante_di_riferimento(date(2026, 1, 7), p), datetime(2026, 1, 7, 16, 30, tzinfo=UTC))
        self.assertEqual(M.istante_di_riferimento(date(2026, 7, 7), p), datetime(2026, 7, 7, 15, 30, tzinfo=UTC))


class TestSegnale(unittest.TestCase):
    def test_predittore_positivo_acquisto_e_uscita_al_bid(self):
        # Ieri a T (chiusura del minuto 18:29) punto medio 100,1; oggi a E (chiusura del minuto 17:59) BID 101 → medio 101,1.
        prezzi = {(G2, 17, 59): (100.5, 101.0, 100.4, 101.0),
                  (G2, 18, 0): (101.2, 101.3, 101.1, 101.2),        # ingresso: apertura ASK 101,4
                  (G2, 18, 30): (102.0, 102.1, 101.9, 102.0)}       # uscita: apertura BID 102,0
        t = un_trade(mercato([G1, G2], prezzi))
        self.assertEqual(t.esito, "chiuso")
        self.assertEqual(t.direzione, 1)
        self.assertAlmostEqual(t.predittore, 1.0, places=9)
        self.assertEqual(t.ingresso, datetime(2026, 1, 7, 18, 0, tzinfo=UTC))
        self.assertAlmostEqual(t.prezzo_ingresso, 101.4, places=9)
        self.assertEqual(t.uscita, datetime(2026, 1, 7, 18, 30, tzinfo=UTC))
        self.assertAlmostEqual(t.prezzo_uscita, 102.0, places=9)
        self.assertAlmostEqual(t.risultato, 0.6, places=9)            # 102,0 − 101,4

    def test_predittore_negativo_vendita_e_uscita_all_ask(self):
        prezzi = {(G2, 17, 59): (99.5, 99.6, 99.0, 99.0),               # medio 99,1: −1,0 rispetto a 100,1
                  (G2, 18, 0): (98.8, 98.9, 98.7, 98.8),               # ingresso: apertura BID 98,8
                  (G2, 18, 30): (98.0, 98.1, 97.9, 98.0)}              # uscita: apertura ASK 98,2
        t = un_trade(mercato([G1, G2], prezzi))
        self.assertEqual((t.esito, t.direzione), ("chiuso", -1))
        self.assertAlmostEqual(t.predittore, -1.0, places=9)
        self.assertAlmostEqual(t.prezzo_ingresso, 98.8, places=9)
        self.assertAlmostEqual(t.prezzo_uscita, 98.2, places=9)
        self.assertAlmostEqual(t.risultato, 0.6, places=9)            # 98,8 − 98,2

    def test_predittore_zero_nessun_trade(self):
        t = un_trade(mercato([G1, G2]))
        self.assertEqual(t.esito, "predittore_zero")
        self.assertIsNone(t.direzione)
        self.assertIsNone(t.risultato)

    def test_il_predittore_usa_il_punto_medio_non_il_solo_bid(self):
        # Il BID sale di 0,1 ma l'ASK scende di 0,3: il punto medio scende di 0,1 → vendita.
        prezzi = {(G2, 17, 59): q(100.1)}
        ask = {(G2, 17, 59): q(99.9)}                                   # medio 100,0 contro 100,1 di ieri
        t = un_trade(mercato([G1, G2], prezzi, ask_speciali=ask))
        self.assertEqual(t.direzione, -1)
        self.assertAlmostEqual(t.predittore, -0.1, places=9)

    def test_il_riferimento_e_la_seduta_precedente_con_dati(self):
        # Lunedì 12/1 si confronta con venerdì 9/1 (il fine settimana non ha dati).
        ven, lun = date(2026, 1, 9), date(2026, 1, 12)
        prezzi = {(ven, 18, 29): q(99.0), (lun, 17, 59): q(100.0)}
        t = un_trade(mercato([ven, lun], prezzi), giorno=lun)
        self.assertEqual(t.direzione, 1)
        self.assertAlmostEqual(t.predittore, 1.0, places=9)

    def test_prima_seduta_senza_riferimento(self):
        t = un_trade(mercato([G1]), giorno=G1)
        self.assertEqual(t.esito, "senza_riferimento")
        self.assertIsNone(t.direzione)

    def test_riferimento_mancante_non_si_cerca_un_altro_minuto(self):
        # Manca il minuto 18:29 di ieri: niente segnale, non si usa il 18:28 né un altro giorno.
        t = un_trade(mercato([G1, G2], {(G2, 17, 59): q(101.0)}, togli={(G1, 18, 29)}))
        self.assertEqual(t.esito, "senza_riferimento")

    def test_prezzo_a_e_mancante(self):
        t = un_trade(mercato([G1, G2], togli={(G2, 17, 59)}))
        self.assertEqual(t.esito, "senza_predittore")


class TestIngresso(unittest.TestCase):
    def test_minuto_d_ingresso_mancante_nessun_ingresso_dopo(self):
        prezzi = {(G2, 17, 59): q(101.0)}
        t = un_trade(mercato([G1, G2], prezzi, togli={(G2, 18, 0)}))
        self.assertEqual(t.esito, "nessun_ingresso")
        self.assertIsNone(t.ingresso)

    def test_ask_sotto_bid_all_ingresso_nessun_ingresso(self):
        prezzi = {(G2, 17, 59): q(101.0), (G2, 18, 0): q(101.0)}
        ask = {(G2, 18, 0): (101.2, 101.2, 100.9, 101.2)}              # minimo ASK sotto il minimo BID (#108)
        t = un_trade(mercato([G1, G2], prezzi, ask_speciali=ask))
        self.assertEqual(t.esito, "nessun_ingresso")


class TestUscita(unittest.TestCase):
    def test_uscita_mancante_prima_successiva(self):
        prezzi = {(G2, 17, 59): q(101.0), (G2, 18, 31): (103.0, 103.0, 103.0, 103.0),
                  (G2, 18, 29): q(110.0)}                              # il minuto PRIMA di T non si usa mai
        t = un_trade(mercato([G1, G2], prezzi, togli={(G2, 18, 30)}))
        self.assertEqual(t.esito, "chiuso")
        self.assertEqual(t.uscita, datetime(2026, 1, 7, 18, 31, tzinfo=UTC))
        self.assertAlmostEqual(t.prezzo_uscita, 103.0, places=9)

    def test_uscita_su_minuto_non_eseguibile_si_salta(self):
        prezzi = {(G2, 17, 59): q(101.0), (G2, 18, 31): q(104.0)}
        ask = {(G2, 18, 30): (100.0, 100.3, 99.5, 100.0)}             # ASK sotto il BID (100): non eseguibile
        t = un_trade(mercato([G1, G2], prezzi, ask_speciali=ask))
        self.assertEqual(t.uscita, datetime(2026, 1, 7, 18, 31, tzinfo=UTC))
        self.assertAlmostEqual(t.prezzo_uscita, 104.0, places=9)

    def test_senza_uscita_entro_l_attesa_massima(self):
        # Attesa 5: valgono 18:30…18:34. Mancano tutti: nessun prezzo inventato, anche se 18:35 c'è.
        togli = {(G2, 18, m) for m in range(30, 35)}
        prezzi = {(G2, 17, 59): q(101.0), (G2, 18, 35): q(105.0)}
        t = un_trade(mercato([G1, G2], prezzi, togli=togli))
        self.assertEqual(t.esito, "senza_uscita")
        self.assertIsNotNone(t.ingresso)
        self.assertIsNone(t.uscita)
        self.assertIsNone(t.prezzo_uscita)
        self.assertIsNone(t.risultato)

    def test_ultimo_minuto_dell_attesa_vale(self):
        togli = {(G2, 18, m) for m in range(30, 34)}
        prezzi = {(G2, 17, 59): q(101.0), (G2, 18, 34): q(105.0)}
        t = un_trade(mercato([G1, G2], prezzi, togli=togli))
        self.assertEqual(t.uscita, datetime(2026, 1, 7, 18, 34, tzinfo=UTC))


class TestSoloInformazioniDisponibili(unittest.TestCase):
    def test_i_prezzi_dopo_e_non_cambiano_la_direzione(self):
        base = {(G2, 17, 59): q(101.0)}
        a = un_trade(mercato([G1, G2], base))
        dopo = dict(base)
        dopo.update({(G2, 18, m): q(90.0) for m in range(1, 46)})
        b = un_trade(mercato([G1, G2], dopo))
        self.assertEqual((a.direzione, a.predittore, a.ingresso), (b.direzione, b.predittore, b.ingresso))

    def test_i_prezzi_dopo_l_uscita_non_cambiano_il_trade(self):
        base = {(G2, 17, 59): q(101.0), (G2, 18, 30): q(102.0)}
        a = un_trade(mercato([G1, G2], base))
        dopo = dict(base)
        dopo.update({(G2, 18, m): q(50.0) for m in range(31, 46)})
        b = un_trade(mercato([G1, G2], dopo))
        self.assertEqual(a, b)

    def test_un_esito_per_seduta_in_ordine(self):
        giorni = [date(2026, 1, d) for d in (5, 6, 7, 8, 9)]
        esiti = M.simula(mercato(giorni), P)
        self.assertEqual([x.data for x in esiti], giorni)

    def test_minuti_non_in_ordine_rifiutati(self):
        m = mercato([G1, G2])
        m[3], m[4] = m[4], m[3]
        with self.assertRaises(ValueError):
            M.simula(m, P)



class TestAggiunteDopoIlCodice(unittest.TestCase):
    """Scritte DOPO il codice (dichiarato), per mutanti che le prove precedenti non distinguevano."""

    def test_si_usa_l_apertura_non_la_chiusura(self):
        prezzi = {(G2, 17, 59): q(101.0),
                  (G2, 18, 0): (101.2, 101.6, 101.0, 101.5),          # apertura ASK 101,4; chiusura ASK 101,7
                  (G2, 18, 30): (102.0, 102.4, 101.8, 102.3)}         # apertura BID 102,0; chiusura BID 102,3
        t = un_trade(mercato([G1, G2], prezzi))
        self.assertAlmostEqual(t.prezzo_ingresso, 101.4, places=9)
        self.assertAlmostEqual(t.prezzo_uscita, 102.0, places=9)

    def test_minuto_ripetuto_rifiutato(self):
        m = mercato([G1, G2])
        m.insert(4, m[3])
        with self.assertRaises(ValueError):
            M.simula(m, P)

    def test_le_sedute_sono_date_locali_del_fuso(self):
        # 00:30 UTC dell'8/1 sono le 19:30 di New York del 7/1: nessuna seduta dell'8/1.
        m = mercato([G1, G2]) + [(datetime(2026, 1, 8, 0, 30, tzinfo=UTC), q(100.0), q(100.2))]
        self.assertEqual([x.data for x in M.simula(m, P)], [G1, G2])


if __name__ == "__main__":
    unittest.main()
