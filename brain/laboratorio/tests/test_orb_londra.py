"""Test del simulatore di H-002 v2 (laboratorio/simulatori/orb_londra.py), scritti DALLA SCHEDA
(brain/laboratorio/ipotesi/H-002-ORB-v2.md) con numeri calcolati a mano. Dati inventati.
Nota: il simulatore è stato scritto prima di questi test (deroga dichiarata alla regola TDD).
Uso (dalla radice del repository): python3 -s -B -W error -m unittest brain.laboratorio.tests.test_orb_londra
"""
import sys
import unittest
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.laboratorio.simulatori import orb_londra as O       # noqa: E402

UTC = timezone.utc
SPREAD = 0.3


def giorni_lavorativi_prima(g, n):
    out, d = [], g
    while len(out) < n:
        d -= timedelta(days=1)
        if d.weekday() < 5 and d not in O.esclusi(d.year):
            out.append(d)
    return sorted(out)


class Mercato:
    """Minuti BID (e ASK = BID + spread) dalle 07:00 alle 17:00 UTC; a gennaio Londra = UTC."""

    def __init__(self):
        self.bid, self.ask = {}, {}

    def minuto(self, t, o, h, l, c, spread=SPREAD, spread_alto=None):
        self.bid[t] = (o, h, l, c)
        sa = spread if spread_alto is None else spread_alto
        self.ask[t] = (o + spread, h + sa, l + spread, c + spread)

    def giornata(self, g, prezzo_fn, spread=SPREAD):
        t = datetime(g.year, g.month, g.day, 7, 0, tzinfo=UTC)
        while t < datetime(g.year, g.month, g.day, 17, 0, tzinfo=UTC):
            o, h, l, c = prezzo_fn(t)
            self.minuto(t, o, h, l, c, spread=spread)
            t += timedelta(minutes=1)

    def storia(self, g, a=5.0, spread=0.1):
        """20 sessioni precedenti con range di apertura largo `a` (mediana = a) e spread `spread`: il costo di
        riferimento è spread + 0,07 + 0,10 + 0,20 (con 0,1: 0,47, minimo dell'ampiezza 6 × 0,47 = 2,82 USD)."""
        for d in giorni_lavorativi_prima(g, 20):
            def f(t, d=d):
                if time(8, 0) <= t.time() < time(8, 30):
                    return 2000.0, 2000.0 + a / 2, 2000.0 - a / 2, 2000.0
                return 2000.0, 2000.0, 2000.0, 2000.0
            self.giornata(d, f, spread)


G = date(2026, 1, 7)    # mercoledì


def rialzo(t):
    """Range 1998–2002 (A = 4); la candela 08:30–08:45 chiude a 2003 (segnale di acquisto); dalle 08:45 sale di
    0,1 al minuto fino a 2012 e lì resta."""
    hm = t.time()
    if hm < time(8, 0):
        return 2000.0, 2000.0, 2000.0, 2000.0
    if hm < time(8, 30):
        return 2000.0, 2002.0, 1998.0, 2000.0
    if hm < time(8, 45):
        return 2003.0, 2003.0, 2003.0, 2003.0
    minuti = (t - datetime(G.year, G.month, G.day, 8, 45, tzinfo=UTC)).seconds // 60
    p = min(2012.0, 2003.0 + 0.1 * minuti)
    return p, p, p, p


class TestCalendario(unittest.TestCase):
    def test_pasqua_e_giorni_esclusi(self):
        self.assertEqual(O.pasqua(2024), date(2024, 3, 31))
        self.assertEqual(O.pasqua(2025), date(2025, 4, 20))
        self.assertEqual(O.pasqua(2026), date(2026, 4, 5))
        e = O.esclusi(2026)
        for d in (date(2026, 4, 3), date(2026, 4, 6), date(2026, 12, 24), date(2026, 12, 31), date(2026, 1, 1)):
            self.assertIn(d, e)
        self.assertNotIn(date(2026, 4, 7), e)


class TestAcquistoConTarget(unittest.TestCase):
    """Calcolo a mano (V-T): ingresso = ASK 2003,3 + 0,10 = 2003,4; stop 1998; rischio 5,4 (≥ 0,25 × 4);
    target 2003,4 + 1,5 × 5,4 = 2011,5. Perdita allo stop per oncia = 2003,4 − (1998 − 0,2) = 5,6;
    once = floor(500 / (5,6 + 0,07)) = 88. Vince al target: 88 × (8,1 − 0,07) = 706,64 USD = 1,41328 R.
    V-S: uscita alle 16:30 al BID 2012 − 0,2 = 2011,8: 88 × (8,4 − 0,07) = 733,04 USD = 1,46608 R."""

    def setUp(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        self.bid, self.ask = m.bid, m.ask

    def test_giorno_valido_con_segnale_di_acquisto(self):
        g = [x for x in O.prepara(self.bid, self.ask) if x.data == G][0]
        self.assertTrue(g.valido, g.motivo)
        self.assertEqual((g.ra_alto, g.ra_basso, g.a), (2002.0, 1998.0, 4.0))
        self.assertEqual(g.lato, "acquisto")
        self.assertEqual(g.minuti[0][0], datetime(2026, 1, 7, 8, 45, tzinfo=UTC))

    def test_v_t(self):
        tr = O.trade(O.prepara(self.bid, self.ask), O.V_T)
        self.assertEqual(len(tr), 1)
        x = tr[0]
        self.assertEqual((x["motivo"], x["once"]), ("target", 88))
        self.assertAlmostEqual(x["entrata"], 2003.4)
        self.assertAlmostEqual(x["uscita"], 2011.5)
        self.assertAlmostEqual(x["r"], 1.41328, places=6)

    def test_v_s(self):
        x = O.trade(O.prepara(self.bid, self.ask, O.V_S), O.V_S)[0]
        self.assertEqual(x["motivo"], "fine sessione")
        self.assertAlmostEqual(x["uscita"], 2011.8)
        self.assertAlmostEqual(x["r"], 1.46608, places=6)

    def test_stress_peggiora(self):
        stress = O.Parametri(stress=0.2)
        self.assertLess(O.trade(O.prepara(self.bid, self.ask, stress), stress)[0]["r"],
                        O.trade(O.prepara(self.bid, self.ask), O.V_T)[0]["r"])


class TestVenditaStopSullAsk(unittest.TestCase):
    """Rilievo di Gemini: lo stop di una vendita scatta quando l'ASK tocca RA alto, anche se il BID non lo tocca.
    Range 1998–2002, candela 08:30–08:45 chiude a 1997 (vendita); ingresso BID 1997 − 0,1 = 1996,9. Alle 09:30 il BID
    sale a massimo 2001,8 ma l'ASK (spread 0,3 sul massimo) arriva a 2002,1: stop a 2002 + 0,2 = 2002,2."""

    def test_stop_sull_ask(self):
        m = Mercato()
        m.storia(G)

        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if time(8, 30) <= hm < time(9, 30):
                return 1997.0, 1997.0, 1997.0, 1997.0
            if hm == time(9, 30):
                return 1997.0, 2001.8, 1997.0, 1999.0
            return 1999.0, 1999.0, 1999.0, 1999.0
        m.giornata(G, f)
        x = O.trade(O.prepara(m.bid, m.ask), O.V_T)[0]
        self.assertEqual((x["lato"], x["motivo"]), ("vendita", "stop"))
        self.assertAlmostEqual(x["entrata"], 1996.9)
        self.assertAlmostEqual(x["uscita"], 2002.2)
        self.assertLess(x["r"], -0.99)
        self.assertGreater(x["r"], -1.0001)
        self.assertEqual(x["once"], 93)                                 # floor(500 / (5,3 + 0,07))
        self.assertAlmostEqual(x["r"], -0.99882, places=9)              # 93 × (−5,3 − 0,07) / 500 (caso d'oro 3)


class TestFiltriEGiorni(unittest.TestCase):
    def costruisci(self, a_giorno, storia_a=5.0, giorno=G):
        m = Mercato()
        m.storia(giorno, storia_a)

        def f(t):
            if time(8, 0) <= t.time() < time(8, 30):
                return 2000.0, 2000.0 + a_giorno / 2, 2000.0 - a_giorno / 2, 2000.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        m.giornata(giorno, f)
        return [x for x in O.prepara(m.bid, m.ask) if x.data == giorno]

    def test_tetto_e_minimo(self):
        self.assertEqual(self.costruisci(10.0)[0].motivo, "valido")                 # 10 = 2 × 5: ammesso
        self.assertEqual(self.costruisci(10.2)[0].motivo, "range oltre il tetto")
        self.assertEqual(self.costruisci(2.7, storia_a=3.0)[0].motivo, "range sotto il minimo dei costi")
        self.assertEqual(self.costruisci(2.9, storia_a=3.0)[0].motivo, "valido")               # 2,9 ≥ 2,82

    def test_servono_20_sessioni_precedenti(self):
        m = Mercato()
        m.giornata(G, rialzo)
        self.assertEqual(O.prepara(m.bid, m.ask)[0].motivo, "meno di 20 sessioni precedenti")

    def test_festivi_e_fine_settimana_esclusi(self):
        venerdi_santo = date(2026, 4, 3)
        self.assertEqual(self.costruisci(4.0, giorno=venerdi_santo), [])
        self.assertEqual(self.costruisci(4.0, giorno=date(2026, 1, 10)), [])          # sabato

    def test_minuti_del_range_insufficienti(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        for k in range(7):                                                            # restano 23 minuti su 30
            t = datetime(2026, 1, 7, 8, k, tzinfo=UTC)
            del m.bid[t], m.ask[t]
        self.assertEqual([x for x in O.prepara(m.bid, m.ask) if x.data == G], [])

    def test_nessun_segnale_se_resta_dentro(self):
        g = self.costruisci(4.0)[0]
        self.assertTrue(g.valido)
        self.assertIsNone(g.lato)


class TestCasiLimite(unittest.TestCase):
    def test_prezzo_gia_oltre_lo_stop_e_target_nel_minuto_d_ingresso(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        g = [x for x in O.prepara(m.bid, m.ask) if x.data == G][0]
        t0, b0, a0 = g.minuti[0]
        g.minuti[0] = (t0, (1997.0, 1997.0, 1997.0, 1997.0), a0)                    # BID di apertura sotto lo stop
        self.assertIsNone(O.simula(g, "acquisto", O.V_T))
        g = [x for x in O.prepara(m.bid, m.ask) if x.data == G][0]
        t0, b0, a0 = g.minuti[0]
        b = (2003.0, 2020.0, 2003.0, 2003.0)                                        # target toccato nel 1° minuto
        g.minuti[0] = (t0, b, tuple(x + 0.3 for x in b))     # #162: ASK coerente (prima: massimo ASK sotto il BID)
        self.assertNotEqual(O.simula(g, "acquisto", O.V_T)["uscita"], 2011.5 - 100)  # non conta lì
        self.assertEqual(O.simula(g, "acquisto", O.V_T)["motivo"], "target")
        self.assertGreater(O.simula(g, "acquisto", O.V_T)["entrata"], 2003.0)

    def test_stop_e_target_nello_stesso_minuto_conta_lo_stop(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        g = [x for x in O.prepara(m.bid, m.ask) if x.data == G][0]
        t1, b1, a1 = g.minuti[1]
        b = (2003.0, 2020.0, 1990.0, 2003.0)
        g.minuti[1] = (t1, b, tuple(x + 0.3 for x in b))     # #162: ASK coerente (prima: massimo ASK sotto il BID)
        self.assertEqual(O.simula(g, "acquisto", O.V_T)["motivo"], "stop")


class TestDopoLaMutazione(unittest.TestCase):
    """Test aggiunti dopo il primo giro di mutation testing (14/20): i test scritti dopo il codice lasciavano passare
    6 difetti, fra cui uno sguardo al futuro."""

    def test_mediana_solo_delle_sessioni_precedenti(self):
        """O01. Sessioni precedenti: 10 con A = 5 (le più vecchie) e 10 con A = 6, quindi mediana 5,5 e tetto 11.
        Oggi A = 11,5: escluso. Se la mediana includesse oggi (e perdesse la più vecchia) sarebbe 6, tetto 12: ammesso."""
        m = Mercato()
        for k, d in enumerate(giorni_lavorativi_prima(G, 20)):
            a = 5.0 if k < 10 else 6.0

            def f(t, a=a):
                if time(8, 0) <= t.time() < time(8, 30):
                    return 2000.0, 2000.0 + a / 2, 2000.0 - a / 2, 2000.0
                return 2000.0, 2000.0, 2000.0, 2000.0
            m.giornata(d, f)

        def oggi(t):
            if time(8, 0) <= t.time() < time(8, 30):
                return 2000.0, 2005.75, 1994.25, 2000.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        m.giornata(G, oggi)
        g = [x for x in O.prepara(m.bid, m.ask) if x.data == G][0]
        self.assertEqual(g.motivo, "range oltre il tetto")

    def mercato_con(self, prezzo_fn):
        m = Mercato()
        m.storia(G)
        m.giornata(G, prezzo_fn)
        return O.prepara(m.bid, m.ask)

    def test_chiusura_della_candela_dall_ultimo_minuto(self):
        """O06. Nella candela 08:30–08:45 il primo minuto chiude dentro (2000), l'ultimo sopra (2003): segnale."""
        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm == time(8, 30):
                return 2000.0, 2000.0, 2000.0, 2000.0
            if time(8, 31) <= hm:
                return 2003.0, 2003.0, 2003.0, 2003.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        g = [x for x in self.mercato_con(f) if x.data == G][0]
        self.assertEqual((g.lato, g.minuti[0][0].time()), ("acquisto", time(8, 45)))

    def test_ultima_candela_di_segnale_alle_15_15(self):
        """O07. La rottura arriva solo nella candela che apre alle 15:15: il trade si fa, ingresso alle 15:30."""
        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm >= time(15, 15):
                return 2003.0, 2003.0, 2003.0, 2003.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        g = [x for x in self.mercato_con(f) if x.data == G][0]
        self.assertEqual((g.lato, g.minuti[0][0].time()), ("acquisto", time(15, 30)))
        def tardi(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm >= time(15, 30):
                return 2003.0, 2003.0, 2003.0, 2003.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        self.assertIsNone([x for x in self.mercato_con(tardi) if x.data == G][0].lato)

    def test_target_nel_minuto_d_ingresso_non_conta(self):
        """O10. Nel minuto d'ingresso il BID tocca 2020 (oltre il target 2011,5), poi scende sotto 1998: stop."""
        giorni = self.mercato_con(rialzo)
        g = [x for x in giorni if x.data == G][0]
        t0, b0, a0 = g.minuti[0]
        b = (2003.0, 2020.0, 2003.0, 2003.0)
        g.minuti[0] = (t0, b, tuple(x + 0.3 for x in b))     # #162: ASK coerente (prima: massimo ASK sotto il BID)
        t1, b1, a1 = g.minuti[1]
        g.minuti[1] = (t1, (2003.0, 2003.0, 1997.0, 1997.0), a1)
        self.assertEqual(O.simula(g, "acquisto", O.V_T)["motivo"], "stop")

    def test_rischio_troppo_piccolo_niente_trade(self):
        """O16. Range 1998–2002 (A = 4, minimo 1). Dopo il segnale il prezzo d'ingresso è 1998,5 BID (ASK 1998,8
        + 0,1 = 1998,9): rischio 0,9 < 1, il trade non si fa."""
        giorni = self.mercato_con(rialzo)
        g = [x for x in giorni if x.data == G][0]
        t0, b0, a0 = g.minuti[0]
        g.minuti[0] = (t0, (1998.5, 1998.5, 1998.5, 1998.5), (1998.8, 1998.8, 1998.8, 1998.8))
        self.assertIsNone(O.simula(g, "acquisto", O.V_T))

    def test_stress_valori_esatti(self):
        """O18. Stress 0,2: ingresso 2003,3 + 0,1 + 0,2 = 2003,6; rischio 5,6; target 2012,0 (raggiunto).
        Perdita allo stop = 2003,6 − (1998 − 0,2 − 0,2) = 6,0; once = floor(500 / 6,07) = 82;
        82 × (8,4 − 0,07) = 683,06 USD = 1,36612 R."""
        stress = O.Parametri(stress=0.2)
        x = O.trade(self.mercato_con(rialzo), stress)[0]
        self.assertAlmostEqual(x["entrata"], 2003.6)
        self.assertEqual((x["motivo"], x["once"]), ("target", 82))
        self.assertAlmostEqual(x["r"], 1.36612, places=6)


class TestRiletturaGemini(unittest.TestCase):
    """Rilievi di Gemini G-20261114-03 sulla v2, verificati da Claude: test scritti PRIMA delle correzioni."""

    def prepara(self, prezzo_fn, togli=(), modifica=None, storia_spread=0.1):
        m = Mercato()
        m.storia(G, spread=storia_spread)
        m.giornata(G, prezzo_fn)
        for t in togli:
            m.bid.pop(t, None)
            m.ask.pop(t, None)
        if modifica:
            modifica(m)
        return [x for x in O.prepara(m.bid, m.ask) if x.data == G]

    def test_stop_in_salto_eseguito_all_apertura(self):
        """Il minuto dopo l'ingresso apre a 1996, già sotto lo stop 1998: si esce a 1996 − 0,2 = 1995,8, non a
        1998 − 0,2 (sarebbe un vantaggio irreale)."""
        g = self.prepara(rialzo)[0]
        t1, b1, a1 = g.minuti[1]
        g.minuti[1] = (t1, (1996.0, 1996.0, 1995.0, 1995.5), (1996.3, 1996.3, 1995.3, 1995.8))
        x = O.simula(g, "acquisto", O.V_T)
        self.assertEqual(x["motivo"], "stop")
        self.assertAlmostEqual(x["uscita"], 1995.8)

    def test_stop_in_salto_della_vendita(self):
        """Vendita: l'ASK apre a 2003, sopra RA alto 2002: uscita 2003 + 0,2 = 2003,2."""
        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm < time(9, 30):
                return 1997.0, 1997.0, 1997.0, 1997.0
            return 2002.7, 2002.7, 2002.7, 2002.7
        x = O.trade(self.prepara(f), O.V_T)[0]
        self.assertEqual((x["lato"], x["motivo"]), ("vendita", "stop"))
        self.assertAlmostEqual(x["uscita"], 2003.2)

    def test_fine_sessione_senza_quotazioni_vicine(self):
        """Mancano i minuti dalle 16:30 alle 16:50: il primo dopo è alle 16:51, oltre le 16:45. Si esce alla chiusura
        dell'ultimo minuto prima delle 16:30 (BID 2012) − 0,2 = 2011,8, mai più tardi."""
        togli = [datetime(2026, 1, 7, 16, k, tzinfo=UTC) for k in range(30, 51)]
        x = O.trade(self.prepara(rialzo, togli), O.V_S)[0]
        self.assertEqual(x["motivo"], "fine sessione senza quotazioni")
        self.assertAlmostEqual(x["uscita"], 2011.8)

    def test_ingresso_solo_dentro_la_candela_successiva(self):
        """Il segnale finisce alle 08:45; se mancano tutti i minuti dalle 08:45 alle 08:59, l'ingresso alle 09:00 è
        oltre la candela successiva: niente trade."""
        togli = [datetime(2026, 1, 7, 8, k, tzinfo=UTC) for k in range(45, 60)]
        g = self.prepara(rialzo, togli)[0]
        self.assertIsNone(g.minuti)
        self.assertEqual(g.motivo, "ingresso oltre la candela successiva")
        self.assertEqual(O.trade([g], O.V_T), [])

    def test_spread_negativo_minuto_non_eseguibile(self):
        """Un minuto con ASK sotto il BID è un dato contraddittorio. Escludere il GIORNO sarebbe uno sguardo al futuro:
        alle 08:45, quando si entra, il minuto delle 09:00 non si conosce ancora (errore di Claude nella prima stesura
        di questo test). Rivista per #162, D-71 (3): prima il minuto «non si usava per eseguire, come se mancasse» e si
        contava fra gli scartati (D-64 punto 2), così uno stop su quel minuto spariva (C-05). Ora, a posizione aperta,
        il minuto resta fra i minuti del giorno e l'esito del trade è indeterminato; il trade non si cancella."""
        t9 = datetime(2026, 1, 7, 9, 0, tzinfo=UTC)

        def rompi(m):
            b = m.bid[t9]
            m.ask[t9] = (b[0] - 0.5, b[1], b[2] - 0.5, b[3])
        g = self.prepara(rialzo, modifica=rompi)[0]
        self.assertTrue(g.valido)
        self.assertIn(t9, [x[0] for x in g.minuti])
        x = O.simula(g, "acquisto", O.V_T)
        self.assertEqual((x["motivo"], x["r"], x["uscita"], x["minuto_contraddittorio"]),
                         (O.INDETERMINATO, None, None, t9))

    def test_108_estremi_ask_sotto_bid_minuto_non_eseguibile(self):
        """#108, D-64 (2): con apertura e chiusura in regola, un minimo o un massimo ASK sotto quelli BID è comunque
        incompatibile con ASK ≥ BID istante per istante: il minuto è contraddittorio. Prima di #108 lo si usava (con il
        minimo ASK sotto il minimo BID una vendita prendeva un target falso, sonda del 02/12); con #108 lo si scartava,
        e uno stop su quel minuto spariva (C-05). Rivista per #162, D-71 (3): a posizione aperta l'esito è
        indeterminato, il trade resta registrato."""
        t9 = datetime(2026, 1, 7, 9, 0, tzinfo=UTC)
        for indice, nome in ((2, "minimo"), (1, "massimo")):
            with self.subTest(estremo=nome):
                def rompi(m, i=indice):
                    a = list(m.ask[t9])
                    a[i] = m.bid[t9][i] - 0.5
                    m.ask[t9] = tuple(a)
                g = self.prepara(rialzo, modifica=rompi)[0]
                self.assertTrue(g.valido)
                self.assertIn(t9, [x[0] for x in g.minuti])
                self.assertEqual([(x["motivo"], x["r"]) for x in O.trade([g], O.V_T)], [(O.INDETERMINATO, None)])

    def test_spread_dello_storico_dal_minuto_delle_0830_compreso(self):
        """§3, #156 (03/12, scritta DOPO il codice per il mutante O44 sopravvissuto: dichiarato): lo spread dello storico
        viene dal minuto delle 08:30 compreso, non dal successivo. Nelle 20 sedute precedenti lo spread vale 2,0 solo
        alle 08:30: costo 2,0 + 0,37, minimo dell'ampiezza 14,22 > A = 4, giorno escluso. Controllo: lo stesso spread
        alle 08:29 non conta (lo storico usa 0,1) e il giorno resta valido."""
        for ora, atteso in ((time(8, 30), "range sotto il minimo dei costi"), (time(8, 29), "valido")):
            with self.subTest(ora=ora):
                def largo(m, ora=ora):
                    for d in giorni_lavorativi_prima(G, 20):
                        t = datetime(d.year, d.month, d.day, ora.hour, ora.minute, tzinfo=UTC)
                        b = m.bid[t]
                        m.ask[t] = tuple(x + 2.0 for x in b)
                self.assertEqual(self.prepara(rialzo, modifica=largo)[0].motivo, atteso)

    def test_minimo_dell_ampiezza_dai_costi_veri(self):
        """Storia con spread 0,3: costo di riferimento 0,3 + 0,07 + 0,1 + 0,2 = 0,67, minimo 4,02 USD; oggi A = 4:
        escluso. Con spread 0,1 (minimo 2,82) lo stesso giorno è valido."""
        self.assertEqual(self.prepara(rialzo, storia_spread=0.3)[0].motivo, "range sotto il minimo dei costi")
        self.assertEqual(self.prepara(rialzo, storia_spread=0.1)[0].motivo, "valido")

    def test_festivi_inglesi(self):
        e = O.esclusi
        for d in (date(2026, 5, 4), date(2026, 5, 25), date(2026, 8, 31), date(2020, 5, 8), date(2022, 6, 2),
                  date(2022, 6, 3), date(2022, 9, 19), date(2023, 5, 8), date(2012, 6, 4), date(2012, 6, 5),
                  date(2011, 4, 29), date(2021, 12, 27), date(2021, 12, 28), date(2022, 1, 3), date(2022, 12, 27)):
            self.assertIn(d, e(d.year), d)
        for d in (date(2020, 5, 4), date(2012, 5, 28), date(2022, 5, 30), date(2026, 5, 5)):
            self.assertNotIn(d, e(d.year), d)


class TestRevisioneDeepSeek(unittest.TestCase):
    """Rilievi della revisione esterna di DeepSeek sulla v3 (14/11/2026), verificati da Claude; test scritti PRIMA
    delle correzioni, più i casi della sua sezione C che i test non coprivano."""

    def mercato(self, prezzo_fn, storia_spread=0.1, togli_ask_storia=0):
        m = Mercato()
        m.storia(G, spread=storia_spread)
        if togli_ask_storia:                     # nelle prime sessioni della storia manca l'ASK dalle 08:30 in poi
            for d in giorni_lavorativi_prima(G, 20)[:togli_ask_storia]:
                for t in [t for t in m.ask if t.date() == d and t.time() >= time(8, 30)]:
                    del m.ask[t]
        m.giornata(G, prezzo_fn)
        return m

    def test_spread_richiesto_in_almeno_15_sessioni_su_20(self):
        """B1.8/B1.9. Con 6 sessioni precedenti senza ASK restano 14 spread: giorno non valido. Con 5: valido."""
        g = [x for x in O.prepara(*self.bidask(self.mercato(rialzo, togli_ask_storia=6))) if x.data == G][0]
        self.assertEqual(g.motivo, "manca lo spread delle sessioni precedenti")
        g = [x for x in O.prepara(*self.bidask(self.mercato(rialzo, togli_ask_storia=5))) if x.data == G][0]
        self.assertEqual(g.motivo, "valido")

    def bidask(self, m):
        return m.bid, m.ask

    def test_sharpe_con_deviazione_campionaria(self):
        """B1.7. r = 1, −1, 1, −1, 2: media 0,4; scarti al quadrato 0,36 + 1,96 + 0,36 + 1,96 + 2,56 = 7,2; deviazione
        campionaria sqrt(7,2 / 4) = 1,34164 → Sharpe 0,29814 (con la deviazione di popolazione sarebbe 0,33333).
        Prima stesura del test con la somma sbagliata (4,6): errore aritmetico di Claude, corretto."""
        tr = [{"data": date(2025, 1, k + 2), "lato": "acquisto", "r": r} for k, r in enumerate((1, -1, 1, -1, 2))]
        self.assertAlmostEqual(O.metriche(tr)["sharpe"], 0.4 / (7.2 / 4) ** 0.5, places=6)

    def test_somme_per_anno_e_ultimi_anni(self):
        """B1.6. per_anno riporta (trade, media, somma); somma degli ultimi 2 anni = 0 + 1 = 1."""
        tr = [{"data": date(2024, 3, 1), "lato": "acquisto", "r": -3.0},
              {"data": date(2025, 3, 1), "lato": "vendita", "r": 1.0}, {"data": date(2025, 3, 2), "lato": "vendita", "r": -1.0},
              {"data": date(2026, 3, 1), "lato": "acquisto", "r": 1.0}]
        x = O.metriche(tr)
        self.assertEqual(x["per_anno"][2025], (2, 0.0, 0.0))
        self.assertEqual(O.somma_ultimi_anni(tr, 2), 1.0)

    def test_specchio_richiede_la_direzione(self):
        """B1.14. Senza direzione fissa né direzioni per giorno: errore esplicito, non KeyError."""
        with self.assertRaises(ValueError):
            O.specchio(O.prepara(*self.bidask(self.mercato(rialzo))), O.V_T)

    def test_resoconto_dei_giorni(self):
        """B1.5/B1.11. Il resoconto conta i giorni esclusi per motivo (anche fine settimana e festivi) e i minuti con
        spread negativo di TUTTE le sessioni di base, non solo dei giorni con segnale."""
        m = self.mercato(rialzo)
        m.giornata(date(2026, 1, 3), lambda t: (2000.0, 2000.0, 2000.0, 2000.0))   # un sabato con dati
        t = datetime(2026, 1, 6, 10, 0, tzinfo=UTC)                 # sessione della storia, senza segnale
        b = m.bid[t]
        m.ask[t] = (b[0] - 0.5, b[1], b[2] - 0.5, b[3])
        r = O.resoconto(m.bid, m.ask)
        self.assertEqual(r["minuti_spread_negativo"], 1)
        self.assertEqual(r["giorni_per_motivo"]["valido"], 1)
        self.assertEqual(r["giorni_per_motivo"]["meno di 20 sessioni precedenti"], 20)
        self.assertEqual(r["giorni_per_motivo"]["fine settimana o festivo"], 1)

    def test_ora_legale_range_di_trenta_minuti(self):
        """C1. Lunedì 30/3/2026, primo giorno feriale con l'ora legale inglese: il range va dalle 07:00 alle 07:30 UTC."""
        g = date(2026, 3, 30)
        m = Mercato()
        m.storia(g)

        def f(t):
            if datetime(2026, 3, 30, 7, 0, tzinfo=UTC) <= t < datetime(2026, 3, 30, 7, 30, tzinfo=UTC):
                return 2000.0, 2002.0, 1998.0, 2000.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        m.giornata(g, f)
        x = [x for x in O.prepara(m.bid, m.ask) if x.data == g][0]
        self.assertEqual((x.ra_alto, x.ra_basso, x.motivo), (2002.0, 1998.0, "valido"))

    def test_target_della_vendita_sull_ask(self):
        """C1. Vendita a 1996,9 (BID 1997 − 0,1), stop 2002, rischio 5,1, target 1996,9 − 7,65 = 1989,25. Il BID scende a
        1989,1 ma l'ASK (spread 0,3) solo a 1989,4: niente target. Quando l'ASK arriva a 1989,2: target a 1989,25."""
        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm < time(9, 30):
                return 1997.0, 1997.0, 1997.0, 1997.0
            if hm < time(10, 0):
                return 1990.0, 1990.0, 1989.1, 1990.0
            return 1989.0, 1989.0, 1988.9, 1989.0
        m = self.mercato(f)
        x = O.trade(O.prepara(m.bid, m.ask), O.V_T)[0]
        self.assertEqual((x["lato"], x["motivo"]), ("vendita", "target"))
        self.assertAlmostEqual(x["uscita"], 1989.25)

    def test_minuto_delle_16_30_esce_all_apertura(self):
        """C1. Nel minuto delle 16:30 il BID tocca sia lo stop sia il target: si esce all'apertura (2012 − 0,2)."""
        m = self.mercato(rialzo)
        t = datetime(2026, 1, 7, 16, 30, tzinfo=UTC)
        m.bid[t] = (2005.0, 2030.0, 1990.0, 2005.0)
        m.ask[t] = (2005.3, 2030.3, 1990.3, 2005.3)
        x = O.trade(O.prepara(m.bid, m.ask, O.V_S), O.V_S)[0]
        self.assertEqual(x["motivo"], "fine sessione")
        self.assertAlmostEqual(x["uscita"], 2004.8)

    def test_due_rotture_un_solo_trade(self):
        """C1. Rottura sopra alle 08:45, poi il prezzo rompe sotto: un solo trade, il primo."""
        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm < time(8, 45):
                return 2003.0, 2003.0, 2003.0, 2003.0
            if hm < time(9, 0):
                return 2001.0, 2001.0, 2001.0, 2001.0
            return 1996.0, 1996.0, 1996.0, 1996.0
        m = self.mercato(f)
        tr = O.trade(O.prepara(m.bid, m.ask), O.V_T)
        self.assertEqual([x["lato"] for x in tr], ["acquisto"])

    def test_once_meno_di_uno_niente_trade(self):
        """C1. Perdita allo stop 5,6 + 0,07 USD per oncia: con un rischio di 5 USD le once sono 0, quindi niente trade."""
        m = self.mercato(rialzo)
        par = O.Parametri(rischio_usd=5.0)                          # 5 / (5,6 + 0,07) < 1
        self.assertEqual(O.trade(O.prepara(m.bid, m.ask, par), par), [])

    def test_rischio_al_limite_del_quarto_di_a(self):
        """C1. A = 4, minimo 1: rischio 1,0 → trade; 0,9 → niente (già coperto). Ingresso ASK 1998,7 + 0,1 = 1998,8,
        stop 1998, rischio 0,8: niente; ingresso 1998,9 + 0,1 = 1999,0, rischio 1,0: trade."""
        m = self.mercato(rialzo)
        g = [x for x in O.prepara(m.bid, m.ask) if x.data == G][0]
        t0, b0, a0 = g.minuti[0]
        g.minuti[0] = (t0, (1998.6, 1998.6, 1998.6, 1998.6), (1998.9, 1998.9, 1998.9, 1998.9))
        self.assertIsNotNone(O.simula(g, "acquisto", O.V_T))
        g.minuti[0] = (t0, (1998.4, 1998.4, 1998.4, 1998.4), (1998.7, 1998.7, 1998.7, 1998.7))
        self.assertIsNone(O.simula(g, "acquisto", O.V_T))


class TestSecondoGiroDeepSeek(unittest.TestCase):
    """Casi della lista di DeepSeek (secondo giro) che non avevano ancora un test."""

    def test_lo_stress_non_cambia_i_giorni_ammessi(self):
        """Il costo di riferimento non contiene lo stress: un giorno con A = 2,9 (minimo 2,82 con spread 0,1) resta
        valido anche con stress 0,2, così lo scenario di stress si misura sugli stessi giorni."""
        def f(t):
            if time(8, 0) <= t.time() < time(8, 30):
                return 2000.0, 2001.45, 1998.55, 2000.0
            return 2000.0, 2000.0, 2000.0, 2000.0
        m = Mercato()
        m.storia(G, a=3.0)
        m.giornata(G, f)
        for par in (O.V_T, O.Parametri(stress=0.2)):
            g = [x for x in O.prepara(m.bid, m.ask, par) if x.data == G][0]
            self.assertEqual(g.motivo, "valido", par.stress)

    def test_fine_sessione_al_primo_minuto_disponibile(self):
        """Manca il minuto delle 16:30; quello delle 16:31 apre a 2010: uscita a 2010 − 0,2 = 2009,8."""
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        t30, t31 = datetime(2026, 1, 7, 16, 30, tzinfo=UTC), datetime(2026, 1, 7, 16, 31, tzinfo=UTC)
        del m.bid[t30], m.ask[t30]
        m.bid[t31] = (2010.0, 2010.0, 2010.0, 2010.0)
        m.ask[t31] = (2010.3, 2010.3, 2010.3, 2010.3)
        x = O.trade(O.prepara(m.bid, m.ask, O.V_S), O.V_S)[0]
        self.assertEqual(x["motivo"], "fine sessione")
        self.assertAlmostEqual(x["uscita"], 2009.8)

    def test_minuto_senza_ask_non_conta_come_spread_negativo(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        del m.ask[datetime(2026, 1, 6, 10, 0, tzinfo=UTC)]
        self.assertEqual(O.resoconto(m.bid, m.ask)["minuti_spread_negativo"], 0)


class TestFestiviUfficiali(unittest.TestCase):
    """I festivi del codice coincidono con il file ufficiale gov.uk (dati/riferimenti/uk_bank_holidays.json, commit
    ac17502), che copre dal 2019 al 2028. Per il 2005–2018 il file non c'è: le date straordinarie del 2011 e del 2012
    restano dalla conoscenza di Claude (dichiarato nella scheda)."""

    def test_coincidono_con_gov_uk(self):
        import json
        f = repo_root / "brain" / "dati" / "riferimenti" / "uk_bank_holidays.json"
        eventi = json.loads(f.read_text(encoding="utf-8"))["england-and-wales"]["events"]
        ufficiali = {}
        for e in eventi:
            d = date.fromisoformat(e["date"])
            ufficiali.setdefault(d.year, set()).add(d)
        self.assertEqual(min(ufficiali), 2019)
        for anno, giorni in ufficiali.items():
            self.assertEqual(O.festivi_inglesi(anno), giorni, anno)


class TestBenchmarkEMetriche(unittest.TestCase):
    def test_specchio_stessa_distanza_dalla_parte_giusta(self):
        m = Mercato()
        m.storia(G)
        m.giornata(G, rialzo)
        giorni = O.prepara(m.bid, m.ask)
        base = O.trade(giorni, O.V_T)
        self.assertEqual(O.specchio(giorni, O.V_T, "acquisto"), base)
        vendita = O.specchio(giorni, O.V_T, "vendita")[0]
        self.assertEqual(vendita["lato"], "vendita")
        # vende a 2003 − 0,1 = 2002,9 con stop alla stessa distanza (5,4) → 2008,3; il prezzo sale: stop
        self.assertAlmostEqual(vendita["entrata"], 2002.9)
        self.assertEqual(vendita["motivo"], "stop")
        self.assertAlmostEqual(vendita["uscita"], 2002.9 + 5.4 + 0.2)

    def test_metriche(self):
        tr = [{"data": date(2025, 1, 2), "lato": "acquisto", "r": 1.0},
              {"data": date(2025, 1, 3), "lato": "vendita", "r": -1.0},
              {"data": date(2026, 1, 2), "lato": "vendita", "r": -1.0},
              {"data": date(2026, 1, 5), "lato": "acquisto", "r": 2.0}]
        x = O.metriche(tr)
        self.assertEqual((x["n"], x["vinti"], x["r_medio"]), (4, 0.5, 0.25))
        self.assertEqual((x["dd_max"], x["serie_perdite"]), (2.0, 2))
        self.assertEqual((x["r_vendite"], x["n_vendite"], x["r_acquisti"]), (-1.0, 2, 1.5))
        self.assertEqual(x["per_anno"], {2025: (2, 0.0, 0.0), 2026: (2, 0.5, 1.0)})


class TestReplicaGemini(unittest.TestCase):
    """Rilievi D1 e D2 della replica indipendente di Gemini (G-20261115-01, ramo rev/gemini-replica-h002),
    riprodotti da Claude con prove proprie prima della correzione."""

    def storia_con_ask(self, o_min, ask_da, ask_a):
        """20 sessioni precedenti con range di `o_min` minuti largo 5 e ASK (spread 0,1) solo in [ask_da, ask_a)."""
        m = Mercato()
        for d in giorni_lavorativi_prima(G, 20):
            t = datetime(d.year, d.month, d.day, 7, 0, tzinfo=UTC)
            while t < datetime(d.year, d.month, d.day, 17, 0, tzinfo=UTC):
                dentro = time(8, 0) <= t.time() < (datetime(2026, 1, 1, 8, 0) + timedelta(minutes=o_min)).time()
                a = 5.0 if dentro else 0.0
                m.bid[t] = (2000.0, 2000.0 + a / 2, 2000.0 - a / 2, 2000.0)
                if ask_da <= t.time() < ask_a:
                    m.ask[t] = (2000.1, 2000.1 + a / 2, 2000.1 - a / 2, 2000.1)
                t += timedelta(minutes=1)
        return m

    def giorno(self, m, par):
        m.giornata(G, lambda t: (2000.0, 2002.5, 1997.5, 2000.0) if time(8, 0) <= t.time() < time(8, 20)
                   else (2000.0,) * 4)
        return [x for x in O.prepara(m.bid, m.ask, par) if x.data == G][0]

    def test_d1_spread_dalle_0830_anche_con_il_range_di_20_minuti(self):
        """§3: spread del primo minuto eseguibile DALLE 08:30, qualunque sia la durata del range."""
        m = self.storia_con_ask(20, time(8, 20), time(8, 30))       # ASK solo prima delle 08:30
        self.assertEqual(self.giorno(m, O.Parametri(or_minuti=20)).motivo, "manca lo spread delle sessioni precedenti")

    def test_d1_spread_dalle_0830_anche_con_il_range_di_45_minuti(self):
        m = self.storia_con_ask(45, time(8, 30), time(8, 45))       # ASK solo fra le 08:30 e le 08:45
        self.assertNotEqual(self.giorno(m, O.Parametri(or_minuti=45)).motivo,
                            "manca lo spread delle sessioni precedenti")

    def minuti(self, b0, a0):
        t0 = datetime(G.year, G.month, G.day, 9, 0, tzinfo=UTC)
        fine = datetime(G.year, G.month, G.day, 16, 30, tzinfo=UTC)
        return [(t0, (b0,) * 4, (a0,) * 4), (fine, (b0,) * 4, (a0,) * 4)]

    def test_d2_once_esatte_ai_bordi_interi(self):
        """§5: once = floor(500 / (perdita allo stop + commissione)) in aritmetica esatta. In float il
        denominatore 10,00 diventa 10,000000000000064 e le once 49 invece di 50."""
        par = O.Parametri(stress=0.20)
        # vendita: entrata 2000,7 − 0,10 − 0,20 = 2000,40; uscita allo stop 2009,93 + 0,20 + 0,20 = 2010,33;
        # perdita 9,93 + commissione 0,07 = 10,00 → 50 once
        g = O.Giorno(G, 5.0, 2009.93, 2004.93, True, "valido", "vendita", self.minuti(2000.7, 2000.8))
        self.assertEqual(O.simula(g, "vendita", par)["once"], 50)
        # acquisto: entrata 2009,23 + 0,30 = 2009,53; uscita allo stop 1990,00 − 0,40 = 1989,60;
        # perdita 19,93 + 0,07 = 20,00 → 25 once
        g = O.Giorno(G, 20.0, 2010.0, 1990.0, True, "valido", "acquisto", self.minuti(2009.13, 2009.23))
        self.assertEqual(O.simula(g, "acquisto", par)["once"], 25)


def mercato_casuale(seme, giorni=90, spread=(0.2, 0.5), inizio=date(2026, 1, 5), centro=None):
    """Passeggiata casuale a seme fisso, prezzi interi in millesimi (07:00–17:00 UTC dei giorni feriali).
    `spread` = intervallo dello spread casuale per minuto; (0, 0) = ASK uguale al BID.
    Con `centro` restituisce anche il mercato SPECCHIO: prezzo' = 2 × centro − prezzo, alto e basso scambiati."""
    import random
    rng = random.Random(seme)
    bid, ask, sbid, sask = {}, {}, {}, {}
    p = 2_000_000
    for k in range(giorni):
        g = inizio + timedelta(days=k)
        if g.weekday() >= 5:
            continue
        p += round(rng.gauss(0, 3000))
        t = datetime(g.year, g.month, g.day, 7, 0, tzinfo=UTC)
        while t < datetime(g.year, g.month, g.day, 17, 0, tzinfo=UTC):
            percorso = [p]
            for _ in range(3):
                percorso.append(percorso[-1] + round(rng.gauss(0, 400)))
            o, c, h, l = percorso[0], percorso[-1], max(percorso), min(percorso)
            sp = round(rng.uniform(*spread) * 1000)
            bid[t] = (o / 1000, h / 1000, l / 1000, c / 1000)
            ask[t] = ((o + sp) / 1000, (h + sp) / 1000, (l + sp) / 1000, (c + sp) / 1000)
            if centro is not None:
                z = 2 * centro * 1000
                sbid[t] = ((z - o) / 1000, (z - l) / 1000, (z - h) / 1000, (z - c) / 1000)
                sask[t] = sbid[t]
            p = c
            t += timedelta(minutes=1)
    return (bid, ask) if centro is None else (bid, ask, sbid, sask)


class TestStrutturali(unittest.TestCase):
    """Controlli di intere famiglie di errori, non di un caso alla volta (proposta del 15/11/2026)."""

    def test_nessuno_sguardo_al_futuro(self):
        """Si tagliano i dati in un istante T. I giorni prima di T devono restare identici in tutto (giorni, minuti,
        trade); nel giorno di T, range, validità e (se l'ingresso è prima di T) direzione e minuto d'ingresso."""
        bid, ask = mercato_casuale(11)
        pieno = {g.data: g for g in O.prepara(bid, ask)}
        tr_pieno = {x["data"]: x for x in O.trade(list(pieno.values()), O.V_T)}
        provati = 0
        for d in sorted(pieno)[24::6]:
            for ora in (time(9, 30), time(12, 0), time(23, 59)):
                taglio = datetime.combine(d, ora, tzinfo=O.LONDRA).astimezone(UTC)
                b = {t: v for t, v in bid.items() if t < taglio}
                a = {t: v for t, v in ask.items() if t < taglio}
                parte = {g.data: g for g in O.prepara(b, a)}
                for g, x in parte.items():
                    if g < d:
                        self.assertEqual(x, pieno[g], (d, ora, g))
                        provati += 1
                y, x = pieno[d], parte[d]
                self.assertEqual((x.a, x.ra_alto, x.ra_basso, x.valido), (y.a, y.ra_alto, y.ra_basso, y.valido))
                if y.minuti and y.minuti[0][0] < taglio:
                    self.assertEqual((x.lato, x.minuti[0][0] if x.minuti else None), (y.lato, y.minuti[0][0]),
                                     (d, ora))
                for g, t in {t["data"]: t for t in O.trade(list(parte.values()), O.V_T)}.items():
                    if g < d:
                        self.assertEqual(t, tr_pieno[g])
        self.assertGreater(provati, 500)
        self.assertGreater(len(tr_pieno), 20)

    def test_simmetria_acquisti_e_vendite(self):
        """Con spread zero, nel mercato specchio ogni acquisto diventa una vendita con lo stesso risultato e le
        stesse once, e viceversa (le regole sono simmetriche; con lo spread non lo sono, per scelta della scheda)."""
        bid, ask, sbid, sask = mercato_casuale(12, spread=(0.0, 0.0), centro=2000)
        for par in (O.V_T, O.V_S, O.Parametri(stress=0.2)):
            a = {x["data"]: x for x in O.trade(O.prepara(bid, ask, par), par)}
            b = {x["data"]: x for x in O.trade(O.prepara(sbid, sask, par), par)}
            self.assertEqual(sorted(a), sorted(b))
            self.assertGreater(len(a), 20)
            lati = set()
            for d in a:
                self.assertNotEqual(a[d]["lato"], b[d]["lato"])
                self.assertEqual((a[d]["once"], a[d]["motivo"]), (b[d]["once"], b[d]["motivo"]), d)
                self.assertAlmostEqual(a[d]["r"], b[d]["r"], places=9)
                lati.add(a[d]["lato"])
            self.assertEqual(lati, {"acquisto", "vendita"})


class TestCasiScopertiGemini(unittest.TestCase):
    """Casi che la replica di Gemini (G-20261115-01, §5) copriva e i test no. Numeri calcolati a mano."""

    def prepara(self, prezzo_fn, togli=(), togli_ask=(), par=O.V_T):
        m = Mercato()
        m.storia(G)
        m.giornata(G, prezzo_fn)
        for t in togli:
            m.bid.pop(t, None)
            m.ask.pop(t, None)
        for t in togli_ask:
            m.ask.pop(t, None)
        return [x for x in O.prepara(m.bid, m.ask, par) if x.data == G]

    def test_24_minuti_su_30_bastano(self):
        """Il limite è 0,8 × 30 = 24: tolti 6 minuti il giorno è valido (con 7 no, già provato)."""
        togli = [datetime(2026, 1, 7, 8, k, tzinfo=UTC) for k in range(6)]
        g = self.prepara(rialzo, togli)
        self.assertEqual(len(g), 1)
        self.assertEqual((g[0].motivo, g[0].ra_alto, g[0].ra_basso), ("valido", 2002.0, 1998.0))

    def test_ingresso_ritardato_dentro_i_15_minuti(self):
        """Mancano i minuti 08:45–08:58: si entra alle 08:59, BID 2003 + 14 × 0,1 = 2004,4, ASK 2004,7 + 0,10 = 2004,8."""
        togli = [datetime(2026, 1, 7, 8, k, tzinfo=UTC) for k in range(45, 59)]
        g = self.prepara(rialzo, togli)[0]
        self.assertEqual(g.minuti[0][0], datetime(2026, 1, 7, 8, 59, tzinfo=UTC))
        self.assertAlmostEqual(O.simula(g, "acquisto", O.V_T)["entrata"], 2004.8)

    def test_nessun_minuto_eseguibile_dopo_il_segnale(self):
        """Dopo le 08:45 non c'è più l'ASK: il segnale c'è ma non si può entrare."""
        togli = [datetime(2026, 1, 7, 8, 45, tzinfo=UTC) + timedelta(minutes=k) for k in range(8 * 60 + 15)]
        g = self.prepara(rialzo, togli_ask=togli)[0]
        self.assertEqual((g.lato, g.motivo, g.minuti), ("acquisto", "nessun minuto eseguibile dopo il segnale", None))

    @staticmethod
    def discesa(t):
        """Range 1998–2002 (A = 4); candela 08:30–08:45 a 1997 (vendita); dalle 09:00 piatto a 1993."""
        hm = t.time()
        if time(8, 0) <= hm < time(8, 30):
            return 2000.0, 2002.0, 1998.0, 2000.0
        if hm < time(9, 0):
            return 1997.0, 1997.0, 1997.0, 1997.0
        return 1993.0, 1993.0, 1993.0, 1993.0

    def test_vendita_senza_quotazioni_alle_16_30(self):
        """V-S. Entrata BID 1997 − 0,10 = 1996,9. Mancano 16:30–16:50: uscita alla chiusura ASK dell'ultimo minuto prima
        delle 16:30, 1993,3 + 0,20 = 1993,5. Perdita allo stop (2002 + 0,2) − 1996,9 = 5,3; once floor(500 / 5,37) = 93;
        R = 93 × (3,4 − 0,07) / 500 = 0,61938."""
        togli = [datetime(2026, 1, 7, 16, k, tzinfo=UTC) for k in range(30, 51)]
        x = O.trade(self.prepara(self.discesa, togli, par=O.V_S), O.V_S)[0]
        self.assertEqual((x["lato"], x["motivo"], x["once"]), ("vendita", "fine sessione senza quotazioni", 93))
        self.assertAlmostEqual(x["entrata"], 1996.9)
        self.assertAlmostEqual(x["uscita"], 1993.5)
        self.assertAlmostEqual(x["r"], 0.61938, places=9)

    def test_vendita_con_prezzo_gia_oltre_lo_stop(self):
        """Vendita con spread largo all'ingresso (BID 2000): ASK di apertura 2002,0 = RA alto, già allo stop: niente
        trade, anche se il rischio (2002 − 1999,9 = 2,1) supera 0,25 × A = 1. Con ASK 2001,9 il trade si fa."""
        g = self.prepara(self.discesa)[0]
        t0, b0, a0 = g.minuti[0]
        g.minuti[0] = (t0, (2000.0,) * 4, (2002.0,) * 4)
        self.assertIsNone(O.simula(g, "vendita", O.V_T))
        g.minuti[0] = (t0, (2000.0,) * 4, (2001.9,) * 4)
        self.assertAlmostEqual(O.simula(g, "vendita", O.V_T)["entrata"], 1999.9)

    def test_stop_e_target_nel_minuto_d_ingresso(self):
        """Acquisto: nel minuto d'ingresso il BID apre a 2003, scende a 1997,9 (sotto lo stop 1998) e sale a 2020 (oltre
        il target): conta lo stop, all'uscita 1998 − 0,20 = 1997,8."""
        g = self.prepara(rialzo)[0]
        t0, b0, a0 = g.minuti[0]
        b = (2003.0, 2020.0, 1997.9, 2003.0)
        g.minuti[0] = (t0, b, tuple(x + 0.3 for x in b))     # #162: ASK coerente (prima: massimo ASK sotto il BID)
        x = O.simula(g, "acquisto", O.V_T)
        self.assertEqual(x["motivo"], "stop")
        self.assertAlmostEqual(x["uscita"], 1997.8)

    def test_ora_legale_di_ottobre(self):
        """Domenica 25/10/2026 finisce l'ora legale inglese. Venerdì 23/10 il range è 07:00–07:30 UTC, lunedì 26/10
        08:00–08:30 UTC. Le 21 sessioni precedenti hanno il range alle 08:00 di Londra (A = 5); i due giorni provati
        A = 4 (spread 0,1: minimo 2,82) e un'ora prima un range più largo che non deve entrare."""
        m = Mercato()
        lunedi = date(2026, 10, 26)
        for d in giorni_lavorativi_prima(lunedi, 21) + [lunedi]:
            inizio = datetime.combine(d, time(8, 0), tzinfo=O.LONDRA).astimezone(UTC)

            def f(t, inizio=inizio, d=d):
                if inizio <= t < inizio + timedelta(minutes=30):
                    return (2000.0, 2002.0, 1998.0, 2000.0) if d in (date(2026, 10, 23), lunedi) else \
                        (2000.0, 2002.5, 1997.5, 2000.0)
                if d in (date(2026, 10, 23), lunedi) and inizio - timedelta(hours=1) <= t < inizio:
                    return 2000.0, 2004.0, 1996.0, 2000.0         # l'ora prima: non deve entrare nel range
                return 2000.0, 2000.0, 2000.0, 2000.0
            m.giornata(d, f, spread=0.1)
        giorni = {x.data: x for x in O.prepara(m.bid, m.ask)}
        for d in (date(2026, 10, 23), lunedi):
            self.assertEqual((giorni[d].ra_alto, giorni[d].ra_basso, giorni[d].motivo), (2002.0, 1998.0, "valido"), d)


class TestMinutoContraddittorio162(unittest.TestCase):
    """#162 (G1-05: sonde S05a/b/c di Gemini, C-05 di Claude), D-71 (3), `piano/REGOLE-V2-GIRO1.md` §3. Un minuto con
    BID e ASK e l'ASK sotto il BID su almeno una componente (apertura, massimo, minimo, chiusura) è contraddittorio:
    - prima dell'ingresso, se serve al range, allo spread dello storico, al segnale o all'ingresso: disciplina della
      lacuna, cioè nessun ordine dalla barra, ingresso non spostato, seduta non valutabile;
    - a posizione aperta: il trade resta registrato con ingresso, once e stop, l'esito è indeterminato (nessun prezzo
      d'uscita, nessuno stop imputato, nessuna sopravvivenza presunta);
    - dopo un'uscita accertata: nessun effetto; ogni minuto si conta una volta sola.
    Prima (D-64 punto 2) il minuto si saltava sempre, anche quello dello stop. Numeri a mano: acquisto con ingresso
    ASK 2003,3 + 0,10 = 2003,4, stop 1998, target 2003,4 + 1,5 × 5,4 = 2011,5, once floor(500 / 5,67) = 88; vendita con
    ingresso BID 1997 − 0,10 = 1996,9, stop 2002, target 1996,9 − 1,5 × 5,1 = 1989,25, once floor(500 / 5,37) = 93."""

    T910 = datetime(2026, 1, 7, 9, 10, tzinfo=UTC)

    @staticmethod
    def ferma(t):
        """Range 1998–2002 (A = 4), poi fermo a 2000: nessun segnale."""
        if time(8, 0) <= t.time() < time(8, 30):
            return 2000.0, 2002.0, 1998.0, 2000.0
        return 2000.0, 2000.0, 2000.0, 2000.0

    @staticmethod
    def discesa(t):
        """Range 1998–2002; candela 08:30–08:45 a 1997 (vendita all'apertura BID delle 08:45); poi fermo a 1997."""
        if time(8, 0) <= t.time() < time(8, 30):
            return 2000.0, 2002.0, 1998.0, 2000.0
        return 1997.0, 1997.0, 1997.0, 1997.0

    @staticmethod
    def rompi(hh, mm, indici=(2,), giorno=G):
        """Le componenti `indici` dell'ASK del minuto hh:mm (UTC = Londra a gennaio) 0,1 sotto quelle BID."""
        def f(m):
            t = datetime(giorno.year, giorno.month, giorno.day, hh, mm, tzinfo=UTC)
            a = list(m.ask[t])
            for i in indici:
                a[i] = m.bid[t][i] - 0.1
            m.ask[t] = tuple(a)
        return f

    def prima(self, modifica, prezzo_fn=rialzo, par=O.V_T):
        """(Giorno di G, trade di G) con la `modifica` dei minuti; senza modifica, `rialzo` vince al target alle 10:10."""
        m = Mercato()
        m.storia(G)
        m.giornata(G, prezzo_fn)
        modifica(m)
        giorni = O.prepara(m.bid, m.ask, par)
        return [x for x in giorni if x.data == G][0], [x for x in O.trade(giorni, par) if x["data"] == G]

    @staticmethod
    def percorso(lato, barra, dopo):
        """Range 1998–2002; candela 08:30–08:45 a 2003 (acquisto) o 1997 (vendita), fermo lì fino alle 09:09; alle 09:10
        la barra BID `barra`; dalle 09:11 fermo a `dopo`."""
        fermo = 2003.0 if lato == "acquisto" else 1997.0

        def f(t):
            hm = t.time()
            if time(8, 0) <= hm < time(8, 30):
                return 2000.0, 2002.0, 1998.0, 2000.0
            if hm < time(8, 0):
                return 2000.0, 2000.0, 2000.0, 2000.0
            if hm < time(9, 10):
                return fermo, fermo, fermo, fermo
            if hm == time(9, 10):
                return barra
            return dopo, dopo, dopo, dopo
        return f

    def esito(self, lato, barra, dopo, rotte=(), par=O.V_T):
        """Il trade di G; `rotte`: indici delle componenti ASK delle 09:10 portate 0,1 sotto quelle BID."""
        g, tr = self.prima(self.rompi(9, 10, rotte), self.percorso(lato, barra, dopo), par)
        self.assertEqual(len(tr), 1)                                   # il trade non si cancella
        return tr[0]

    # barra BID delle 09:10 (ASK = BID + 0,3) e motivo dell'uscita con dati integri
    ACQUISTO = {"solo stop": ((2002.0, 2002.5, 1995.0, 1996.0), "stop"),
                "solo target": ((2004.0, 2012.0, 2003.5, 2011.0), "target"),
                "stop e target": ((2004.0, 2012.0, 1995.0, 2000.0), "stop"),
                "nessuno dei due": ((2003.0, 2004.0, 2002.0, 2003.5), "fine sessione"),
                "apertura oltre lo stop": ((1996.0, 1996.5, 1995.0, 1996.0), "stop")}
    VENDITA = {"solo stop": ((1998.0, 2005.0, 1997.5, 2004.0), "stop"),
               "solo target": ((1996.0, 1996.5, 1988.0, 1989.0), "target"),
               "stop e target": ((1996.0, 2005.0, 1988.0, 1995.0), "stop"),
               "nessuno dei due": ((1997.0, 1998.0, 1996.0, 1997.0), "fine sessione"),
               "apertura oltre lo stop": ((2003.0, 2003.5, 2002.5, 2003.0), "stop")}
    ROTTURE = (((0,), "apertura"), ((1,), "massimo"), ((2,), "minimo"), ((3,), "chiusura"),
               ((1, 2), "massimo e minimo"))

    def test_a_posizione_aperta_esito_indeterminato_nelle_due_direzioni(self):
        """Con dati integri l'uscita è accertata (stop, target, stop prima del target nello stesso minuto, nessuna delle
        due fino alle 16:30, stop in salto). Con la barra delle 09:10 contraddittoria su qualunque componente, o su due
        insieme: trade registrato con lo stesso ingresso, le stesse once e lo stesso stop, esito ignoto."""
        for lato, casi, dopo, stop in (("acquisto", self.ACQUISTO, 2003.0, 1998.0),
                                       ("vendita", self.VENDITA, 1997.0, 2002.0)):
            for caso, (barra, motivo) in casi.items():
                integro = self.esito(lato, barra, dopo)
                with self.subTest(lato=lato, caso=caso, dati="integri"):
                    self.assertEqual((integro["lato"], integro["motivo"]), (lato, motivo))
                    self.assertIsNotNone(integro["r"])
                for indici, nome in self.ROTTURE:
                    with self.subTest(lato=lato, caso=caso, ask_sotto_il_bid=nome):
                        x = self.esito(lato, barra, dopo, indici)
                        self.assertEqual((x["motivo"], x["r"], x["uscita"], x["minuto_contraddittorio"]),
                                         (O.INDETERMINATO, None, None, self.T910))
                        self.assertEqual((x["lato"], x["entrata"], x["once"], x["stop"]),
                                         (lato, integro["entrata"], integro["once"], stop))

    def test_c05_lo_stop_non_diventa_target_e_non_si_imputa(self):
        """C-05 con i numeri di questo mercato: alle 09:10 il BID scende a 1995, sotto lo stop (uscita 1998 − 0,2 =
        1997,8: 88 × (−5,6 − 0,07) / 500 = −0,99792 R); dalle 09:11 il prezzo è a 2013, oltre il target. Con un solo
        estremo ASK sotto quello BID il minuto si saltava e il trade chiudeva al target alle 09:11 (88 × (8,1 − 0,07) /
        500 = +1,41328 R). Il costruttore conosce l'esito vero (lo stop), il simulatore vede solo la barra
        contraddittoria: esito ignoto, né +1,41328 né −0,99792."""
        barra = (2002.0, 2002.5, 1995.0, 1996.0)
        integro = self.esito("acquisto", barra, 2013.0)
        self.assertEqual(integro["motivo"], "stop")
        self.assertAlmostEqual(integro["r"], -0.99792, places=9)
        for indici, nome in (((1,), "massimo"), ((2,), "minimo")):
            with self.subTest(estremo=nome):
                x = self.esito("acquisto", barra, 2013.0, indici)
                self.assertEqual((x["motivo"], x["r"], x["uscita"]), (O.INDETERMINATO, None, None))

    def test_prima_dell_ingresso_seduta_non_valutabile_senza_ordine(self):
        """S05b e varianti: un minuto contraddittorio del range (08:10), dello spread dello storico (08:30, il primo
        dalle 08:30), della chiusura della candela del segnale (08:44) o dell'ingresso (08:45): seduta non valutabile,
        nessun trade. Prima il trade si faceva comunque (+1,41328 R), e con l'ingresso contraddittorio si entrava
        alle 08:46: un ingresso spostato. Lo stesso per la vendita."""
        casi = (("acquisto, range 08:10", self.rompi(8, 10), rialzo),
                ("acquisto, spread 08:30", self.rompi(8, 30), rialzo),
                ("acquisto, chiusura del segnale 08:44", self.rompi(8, 44, (3,)), rialzo),
                ("acquisto, ingresso 08:45", self.rompi(8, 45, (0,)), rialzo),
                ("vendita, chiusura del segnale 08:44", self.rompi(8, 44, (3,)), self.discesa),
                ("vendita, ingresso 08:45", self.rompi(8, 45, (1,)), self.discesa))
        for nome, modifica, prezzo_fn in casi:
            with self.subTest(caso=nome):
                g, tr = self.prima(modifica, prezzo_fn)
                self.assertEqual((g.motivo, g.minuti, tr), (O.PRIMA_DELL_INGRESSO, None, []))

    def test_s05b_picco_falso_nel_range_e_falso_segnale(self):
        """G1-S05b: (1) un massimo BID falso alle 08:10 (2020, con il massimo ASK 2002,3 sotto) allargava il range
        (A = 22: «range oltre il tetto»); (2) in una giornata senza segnale una chiusura BID contraddittoria alle 08:44
        (2003, sopra il massimo del range, con la chiusura ASK 2002,5 sotto) dava un acquisto. Ora: non valutabile."""
        def picco(m):
            t = datetime(2026, 1, 7, 8, 10, tzinfo=UTC)
            m.bid[t] = (2000.0, 2020.0, 1998.0, 2000.0)
            m.ask[t] = (2000.3, 2002.3, 1998.3, 2000.3)

        def chiusura(m):
            t = datetime(2026, 1, 7, 8, 44, tzinfo=UTC)
            m.bid[t] = (2000.0, 2003.0, 2000.0, 2003.0)
            m.ask[t] = (2000.3, 2003.3, 2000.3, 2002.5)
        for nome, modifica, prezzo_fn in (("picco nel range", picco, rialzo), ("falso segnale", chiusura, self.ferma)):
            with self.subTest(caso=nome):
                g, tr = self.prima(modifica, prezzo_fn)
                self.assertEqual((g.motivo, tr), (O.PRIMA_DELL_INGRESSO, []))

    def test_giornata_senza_segnale_con_chiusura_contraddittoria(self):
        """Giorno valido senza segnale: la chiusura della candela 10:00–10:15 (minuto delle 10:14) è contraddittoria.
        Se il BID vero avesse chiuso fuori dal range ci sarebbe stato un trade: non valutabile (prima: «valido», 0)."""
        g, tr = self.prima(self.rompi(10, 14, (3,)), self.ferma)
        self.assertEqual((g.motivo, tr), (O.PRIMA_DELL_INGRESSO, []))

    def test_seduta_non_valida_con_minuto_contraddittorio_prima_dell_ingresso(self):
        """Anche in una seduta non valida per una condizione del §3 un minuto contraddittorio del range (08:10) o dello
        spread dello storico (08:30) rende la seduta non valutabile ed è elencato con la sua funzione: il range e lo
        spread della seduta entrano nello storico delle successive. Senza quel minuto resta il motivo certo."""
        def senza_storia(m):
            for t in [t for t in m.bid if t.date() != G]:
                del m.bid[t], m.ask[t]

        def storia_senza_ask(m):
            for t in [t for t in m.ask if t.date() != G]:
                del m.ask[t]

        def solo_range(basso, alto):
            def f(t):
                if time(8, 0) <= t.time() < time(8, 30):
                    return 2000.0, alto, basso, 2000.0
                return 2000.0, 2000.0, 2000.0, 2000.0
            return f
        casi = (("meno di 20 sessioni precedenti", senza_storia, rialzo, (8, 10), "range"),
                ("range oltre il tetto", lambda m: None, solo_range(1994.0, 2006.0), (8, 30), "spread"),  # 12 > 2 × 5
                ("manca lo spread delle sessioni precedenti", storia_senza_ask, rialzo, (8, 30), "spread"),
                ("range sotto il minimo dei costi", lambda m: None, solo_range(1999.0, 2001.0), (8, 10), "range"))  # 2 < 2,82
        for motivo, modifica, prezzo_fn, (hh, mm), funzione in casi:
            with self.subTest(motivo=motivo):
                g, tr = self.prima(modifica, prezzo_fn)
                self.assertEqual((g.motivo, g.contraddittori, tr), (motivo, [], []))

                def rotta(m, modifica=modifica, hh=hh, mm=mm):
                    modifica(m)
                    self.rompi(hh, mm)(m)
                g, tr = self.prima(rotta, prezzo_fn)
                self.assertEqual((g.motivo, [(c["minuto"].strftime("%H:%M"), c["funzioni"]) for c in g.contraddittori],
                                  tr), (O.PRIMA_DELL_INGRESSO, [(f"{hh:02d}:{mm:02d}", [funzione])], []))

    def test_controllo_minuti_non_usati_prima_dell_ingresso(self):
        """Controllo (verde anche prima): alle 08:40 il minuto non è del range, viene dopo quello dello spread (08:30),
        non chiude la candela (08:44) e non è l'ingresso: il trade resta al target, +1,41328 R. In una giornata senza
        segnale un minuto delle 10:05 non chiude la candela 10:00–10:15: «valido», nessun trade."""
        g, tr = self.prima(self.rompi(8, 40))
        self.assertEqual((g.motivo, [x["motivo"] for x in tr]), ("valido", ["target"]))
        self.assertAlmostEqual(tr[0]["r"], 1.41328, places=6)
        g, tr = self.prima(self.rompi(10, 5), self.ferma)
        self.assertEqual((g.motivo, g.lato, tr), ("valido", None, []))

    def test_controllo_dopo_l_uscita_nessun_effetto(self):
        """Controllo (verde anche prima): V-T esce al target alle 10:10, un minuto contraddittorio alle 10:30 non cambia
        nulla; V-S esce all'apertura delle 16:30, uno alle 16:31 nemmeno (88 × (8,4 − 0,07) / 500 = 1,46608 R)."""
        g, tr = self.prima(self.rompi(10, 30, (0,)))
        self.assertEqual([(x["motivo"], round(x["r"], 5)) for x in tr], [("target", 1.41328)])
        g, tr = self.prima(self.rompi(16, 31, (0,)), par=O.V_S)
        self.assertEqual([(x["motivo"], round(x["r"], 5)) for x in tr], [("fine sessione", 1.46608)])

    def test_minuto_dell_uscita_contraddittorio(self):
        """Il minuto in cui l'uscita si accerta è contraddittorio: esito indeterminato. V-T: il target si tocca alle 10:10
        (prima: minuto saltato, uscita al target alle 10:11). V-S: l'uscita è all'apertura delle 16:30 (prima: si usava
        quella delle 16:31)."""
        for par, nome, (hh, mm) in ((O.V_T, "V-T", (10, 10)), (O.V_S, "V-S", (16, 30))):
            with self.subTest(variante=nome):
                g, tr = self.prima(self.rompi(hh, mm, (0,)), par=par)
                self.assertEqual([(x["motivo"], x["r"], x["uscita"]) for x in tr], [(O.INDETERMINATO, None, None)])

    def test_simula_primo_minuto_contraddittorio_nessun_ordine(self):
        """Difesa di `simula`: dalla barra contraddittoria non si genera un ordine, anche se un chiamante la mette per
        prima fra i minuti (prima: trade dal prezzo di quella barra)."""
        g, _ = self.prima(lambda m: None)
        t0, b0, a0 = g.minuti[0]
        g.minuti[0] = (t0, b0, (a0[0], a0[1], b0[2] - 0.1, a0[3]))
        self.assertIsNone(O.simula(g, "acquisto", O.V_T))

    def test_ogni_minuto_una_volta_con_componenti_e_funzioni(self):
        """Il Giorno elenca ogni minuto contraddittorio della sessione 08:00–16:45, una volta sola, con le componenti
        con l'ASK sotto il BID e le funzioni che lo usano prima dell'ingresso (nessuna per quelli non usati)."""
        def tre(m):
            for f in (self.rompi(8, 10, (1, 2)), self.rompi(8, 40), self.rompi(10, 30, (3,))):
                f(m)
        g, tr = self.prima(tre)
        self.assertEqual([(c["minuto"].strftime("%H:%M"), c["componenti"], c["funzioni"]) for c in g.contraddittori],
                         [("08:10", ["massimo", "minimo"], ["range"]), ("08:40", ["minimo"], []),
                          ("10:30", ["chiusura"], [])])
        self.assertEqual((g.motivo, tr), (O.PRIMA_DELL_INGRESSO, []))

    def test_senza_spread_in_sessione_ogni_minuto_dalle_0830_serve_allo_spread(self):
        """Tutti i minuti dalle 08:30 alle 16:44 contraddittori: nessuno spread in sessione (#159), quindi ognuno poteva
        dare lo spread; 08:44 chiude anche la candela del segnale, 08:45 è anche l'ingresso. 495 minuti."""
        def tutti(m):
            for t in [t for t in m.ask if t.date() == G and time(8, 30) <= t.time() < time(16, 45)]:
                m.ask[t] = tuple(x - 0.5 for x in m.bid[t])
        g, tr = self.prima(tutti)
        funzioni = {c["minuto"].strftime("%H:%M"): c["funzioni"] for c in g.contraddittori}
        self.assertEqual(len(funzioni), 495)
        self.assertEqual((funzioni["08:30"], funzioni["08:44"], funzioni["08:45"], funzioni["16:44"]),
                         (["spread"], ["spread", "segnale"], ["spread", "ingresso"], ["spread"]))
        self.assertEqual((g.motivo, tr), (O.PRIMA_DELL_INGRESSO, []))

    def test_resoconto_conta_ogni_minuto_contraddittorio_una_volta(self):
        """#162.4: il resoconto contava solo apertura e chiusura (0 con un solo estremo ASK sotto quello BID). Ora la
        regola è quella di `quote_eseguibili`, una volta per minuto anche con due componenti; il conteggio è lo stesso
        dei minuti elencati da `prepara` (qui in una seduta della storia, alle 08:10)."""
        storia = giorni_lavorativi_prima(G, 1)[0]
        for indici in ((2,), (1,), (1, 2)):
            with self.subTest(componenti=indici):
                m = Mercato()
                m.storia(G)
                m.giornata(G, rialzo)
                self.rompi(8, 10, indici, giorno=storia)(m)
                self.assertEqual(O.resoconto(m.bid, m.ask)["minuti_spread_negativo"], 1)
                self.assertEqual(sum(len(x.contraddittori) for x in O.prepara(m.bid, m.ask)), 1)

    def test_componenti_e_regola_di_quote_eseguibili(self):
        """Le 16 combinazioni: le componenti elencate sono quelle con l'ASK sotto il BID, e il minuto è contraddittorio
        esattamente quando `quote_eseguibili` è falso. ASK uguale al BID: non contraddittorio."""
        import itertools
        b = (10.0, 12.0, 9.0, 11.0)
        for sotto in itertools.product((False, True), repeat=4):
            a = tuple(x - 0.5 if s else x + 0.5 for x, s in zip(b, sotto))
            with self.subTest(sotto=sotto):
                attese = [n for n, s in zip(("apertura", "massimo", "minimo", "chiusura"), sotto) if s]
                self.assertEqual(O.componenti_contraddittorie(b, a), attese)
                self.assertEqual(O.quote_eseguibili(b, a), not attese)
        self.assertEqual(O.componenti_contraddittorie(b, b), [])

    def test_specchio_rifiuta_un_esito_indeterminato(self):
        """Benchmark dello sviluppo (`specchio`): la strategia compra ed esce allo stop alle 09:10; la vendita speculare
        (ingresso 2002,9, stop 2008,3, target 1994,8) resta aperta fino alle 16:30. Con un minuto contraddittorio alle
        10:00 il suo esito è indeterminato: nessun benchmark sui soli esiti noti, errore esplicito (prima: il minuto si
        saltava). Il lato della strategia, uscito prima del minuto, resta."""
        barra = self.ACQUISTO["solo stop"][0]
        for rotto in (False, True):
            m = Mercato()
            m.storia(G)
            m.giornata(G, self.percorso("acquisto", barra, 1996.0))
            if rotto:
                self.rompi(10, 0)(m)
            giorni = O.prepara(m.bid, m.ask, O.V_T)
            with self.subTest(minuto_contraddittorio_alle_1000=rotto):
                compro = O.specchio(giorni, O.V_T, lato_fisso="acquisto")
                self.assertEqual([(x["data"], x["motivo"]) for x in compro], [(G, "stop")])
                if rotto:
                    with self.assertRaisesRegex(ValueError, "benchmark non calcolabile"):
                        O.specchio(giorni, O.V_T, lato_fisso="vendita")
                else:
                    vendo = O.specchio(giorni, O.V_T, lato_fisso="vendita")
                    self.assertEqual([(x["data"], x["lato"], x["motivo"]) for x in vendo],
                                     [(G, "vendita", "fine sessione")])

    def test_metriche_rifiutano_un_esito_indeterminato(self):
        """Nessuna misura sui soli casi superstiti: con un trade a esito indeterminato le metriche si fermano con un
        errore esplicito (prima: TypeError), invece di una media sui soli esiti noti."""
        tr = [{"data": G, "lato": "acquisto", "r": 1.0},
              {"data": date(2026, 1, 8), "lato": "vendita", "r": None, "motivo": "esito indeterminato"}]
        with self.assertRaisesRegex(ValueError, "indeterminato"):
            O.metriche(tr)


if __name__ == "__main__":
    unittest.main()
