"""Test del calcolo delle caratteristiche del disegno della prova sul futuro (laboratorio/prova_futuro/disegno.py),
09/12/2026, D-69 punto 2 e proposta di DGS-33 (non ancora decisa). Scritti PRIMA del codice. Solo numeri inventati,
nessun dato di mercato, nessuna rete.

Che cosa fa lo strumento: per un disegno con una lettura intermedia di sola futilità (potenza condizionale sotto una
soglia, all'alternativa di riferimento) e una lettura finale (promossa se L > +0,20 R, bocciata se U < +0,10 R,
altrimenti inconclusiva), calcola le probabilità di ogni esito e la durata attesa, per una media vera data.
Modello: trade indipendenti con media e dispersione note, limiti L e U = media ± z·σ/√n (approssimazione normale).
Il riferimento indipendente è una simulazione trade per trade scritta qui, non nel modulo.
Uso: python3 -s -B -W error -m unittest brain.laboratorio.tests.test_disegno_prova_futuro
"""
import random
import sys
import unittest
from math import sqrt
from pathlib import Path
from statistics import NormalDist

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.laboratorio.prova_futuro import disegno as D      # noqa: E402

Z = NormalDist()
ZA = Z.inv_cdf(0.975)


def base(**k):
    """Disegno di esempio: 12 mesi, lettura a 6, 18,9 trade al mese (226,8 l'anno), σ = 1 R, soglia di futilità 10%
    alla media di riferimento +0,25 R, almeno 50 trade per la lettura intermedia."""
    p = dict(trade_al_mese=18.9, sigma=1.0, mesi=12, mese_intermedio=6, potenza_condizionale_minima=0.10,
             media_riferimento=0.25, trade_minimi_intermedia=50)
    p.update(k)
    return D.Parametri(**p)


def simula(p, media_vera, repliche, seme):
    """Riferimento indipendente: trade per trade, con le regole scritte di nuovo qui."""
    rnd = random.Random(seme)
    n1, n = round(p.trade_al_mese * p.mese_intermedio), round(p.trade_al_mese * p.mesi)
    n2 = n - n1
    soglia = 0.20 + ZA * p.sigma / sqrt(n)
    conti = {"futilita": 0, "promossa": 0, "bocciata": 0, "inconclusiva": 0}
    for _ in range(repliche):
        s1 = sum(rnd.gauss(media_vera, p.sigma) for _ in range(n1))
        if n1 >= p.trade_minimi_intermedia and p.potenza_condizionale_minima > 0:
            # potenza condizionale: P(somma finale > n·soglia | s1), con i trade restanti alla media di riferimento
            cp = 1 - Z.cdf((n * soglia - s1 - n2 * p.media_riferimento) / (p.sigma * sqrt(n2)))
            if cp < p.potenza_condizionale_minima:
                conti["futilita"] += 1
                continue
        m = (s1 + sum(rnd.gauss(media_vera, p.sigma) for _ in range(n2))) / n
        lo, hi = m - ZA * p.sigma / sqrt(n), m + ZA * p.sigma / sqrt(n)
        conti["promossa" if lo > 0.20 else "bocciata" if hi < 0.10 else "inconclusiva"] += 1
    return {k: v / repliche for k, v in conti.items()}


class TestFormuleChiuse(unittest.TestCase):
    def test_soglia_di_promozione(self):
        self.assertAlmostEqual(D.soglia_promozione(227, 1.0), 0.20 + ZA / sqrt(227), places=12)
        self.assertAlmostEqual(D.soglia_promozione(100, 2.0, alfa=0.05), 0.20 + Z.inv_cdf(0.95) * 0.2, places=12)

    def test_soglia_di_bocciatura(self):
        self.assertAlmostEqual(D.soglia_bocciatura(227, 1.0), 0.10 - ZA / sqrt(227), places=12)

    def test_senza_lettura_intermedia_la_promozione_e_la_potenza_classica(self):
        for mu in (0.0, 0.10, 0.20, 0.25, 0.30):
            c = D.caratteristiche(base(potenza_condizionale_minima=0.0), mu)
            attesa = Z.cdf((mu - 0.20) * sqrt(227) / 1.0 - ZA)
            self.assertAlmostEqual(c["promossa"], attesa, places=7, msg=f"mu={mu}")
            self.assertEqual(c["futilita"], 0.0)

    def test_senza_lettura_intermedia_la_bocciatura_e_chiusa(self):
        for mu in (0.0, 0.10, 0.20):
            c = D.caratteristiche(base(potenza_condizionale_minima=0.0), mu)
            attesa = Z.cdf((0.10 - ZA / sqrt(227) - mu) * sqrt(227))
            self.assertAlmostEqual(c["bocciata"], attesa, places=7, msg=f"mu={mu}")

    def test_al_confine_si_promuove_al_massimo_il_2_5_per_cento(self):
        self.assertAlmostEqual(D.caratteristiche(base(potenza_condizionale_minima=0.0), 0.20)["promossa"], 0.025,
                               places=9)
        self.assertLessEqual(D.caratteristiche(base(), 0.20)["promossa"], 0.025 + 1e-12)

    def test_probabilita_di_futilita_in_forma_chiusa(self):
        p = base()
        n1, n = 113, 227
        n2 = n - n1
        soglia = 0.20 + ZA / sqrt(n)
        m1_stella = (n * soglia - n2 * 0.25 + sqrt(n2) * Z.inv_cdf(0.10)) / n1
        for mu in (0.0, 0.25):
            attesa = Z.cdf((m1_stella - mu) * sqrt(n1))
            self.assertAlmostEqual(D.caratteristiche(p, mu)["futilita"], attesa, places=9, msg=f"mu={mu}")

    def test_numeri_di_trade(self):
        c = D.caratteristiche(base(), 0.25)
        self.assertEqual((c["trade_intermedia"], c["trade_finali"]), (113, 227))


class TestIntegratore(unittest.TestCase):
    def test_simpson_esatto_sui_polinomi_cubici(self):
        """Aggiunto dopo il mutante PF16 sopravvissuto: sulle code gaussiane, che si annullano agli estremi, anche
        pesi sbagliati danno il risultato giusto. Su un polinomio di terzo grado la regola di Simpson è esatta."""
        self.assertAlmostEqual(D._simpson(lambda x: x ** 3 + x * x, 0.0, 1.0), 0.25 + 1 / 3, places=12)
        self.assertEqual(D._simpson(lambda x: 1.0, 1.0, 1.0), 0.0)


class TestPotenzaCondizionale(unittest.TestCase):
    def test_valore_a_mano(self):
        # n1 = 100, n = 200, σ = 1: soglia = 0,20 + 1,959964/√200 = 0,338590; media a metà 0,30, riferimento 0,25.
        # P(100·0,30 + somma di 100 trade a 0,25 > 200·0,338590) = Φ((30 + 25 − 67,7180)/10) = Φ(−1,27180)
        soglia = 0.20 + ZA / sqrt(200)
        attesa = Z.cdf((30 + 25 - 200 * soglia) / 10)
        self.assertAlmostEqual(D.potenza_condizionale(0.30, 100, 200, 1.0, 0.25), attesa, places=12)
        self.assertAlmostEqual(attesa, 0.10172, places=4)

    def test_cresce_con_la_media_osservata(self):
        # a 0,6 la potenza condizionale è circa 0,977 (113·0,6 + 114·0,25 − 227·0,33009 = 21,37; /√114 = 2,00):
        # per l'estremo alto serve 1,0 (errore nell'attesa del test, corretto il 09/12 prima del commit)
        valori = [D.potenza_condizionale(m, 113, 227, 1.0, 0.25) for m in (-0.5, 0.0, 0.2, 0.3, 0.6, 1.0)]
        self.assertEqual(valori, sorted(valori))
        self.assertAlmostEqual(valori[4], Z.cdf((113 * 0.6 + 114 * 0.25 - 227 * (0.20 + ZA / sqrt(227))) / sqrt(114)),
                               places=12)
        self.assertLess(valori[0], 1e-6)
        self.assertGreater(valori[-1], 0.999)

    def test_usa_la_media_di_riferimento(self):
        bassa = D.potenza_condizionale(0.25, 113, 227, 1.0, 0.0)
        alta = D.potenza_condizionale(0.25, 113, 227, 1.0, 0.5)
        self.assertLess(bassa, alta)


class TestCoerenza(unittest.TestCase):
    def test_gli_esiti_sommano_a_uno(self):
        for mu in (-0.2, 0.0, 0.10, 0.20, 0.25, 0.40):
            c = D.caratteristiche(base(), mu)
            totale = c["futilita"] + c["promossa"] + c["bocciata"] + c["inconclusiva"]
            self.assertAlmostEqual(totale, 1.0, places=9, msg=f"mu={mu}")
            for k in ("futilita", "promossa", "bocciata", "inconclusiva"):
                self.assertGreaterEqual(c[k], -1e-12)

    def test_la_futilita_non_aumenta_mai_le_promozioni(self):
        for mu in (0.0, 0.20, 0.25, 0.30):
            senza = D.caratteristiche(base(potenza_condizionale_minima=0.0), mu)["promossa"]
            con = D.caratteristiche(base(), mu)["promossa"]
            self.assertLessEqual(con, senza + 1e-12, msg=f"mu={mu}")

    def test_soglia_piu_alta_ferma_di_piu(self):
        a = D.caratteristiche(base(potenza_condizionale_minima=0.05), 0.0)["futilita"]
        b = D.caratteristiche(base(potenza_condizionale_minima=0.20), 0.0)["futilita"]
        self.assertLess(a, b)

    def test_durata_attesa(self):
        c = D.caratteristiche(base(), 0.0)
        self.assertAlmostEqual(c["durata_attesa_mesi"], 6 * c["futilita"] + 12 * (1 - c["futilita"]), places=12)
        self.assertEqual(D.caratteristiche(base(potenza_condizionale_minima=0.0), 0.0)["durata_attesa_mesi"], 12)

    def test_informazione_minima_alla_lettura_intermedia(self):
        """Se alla lettura intermedia ci sono meno trade del minimo, non si ferma per futilità: si va alla fine."""
        c = D.caratteristiche(base(trade_minimi_intermedia=114), 0.0)
        self.assertEqual(c["futilita"], 0.0)
        c = D.caratteristiche(base(trade_minimi_intermedia=113), 0.0)
        self.assertGreater(c["futilita"], 0.0)


class TestRiferimentoIndipendente(unittest.TestCase):
    def test_accordo_con_la_simulazione_trade_per_trade(self):
        repliche = 3000
        for mu, seme in ((0.0, 11), (0.25, 12), (0.20, 13)):
            atteso = D.caratteristiche(base(), mu)
            visto = simula(base(), mu, repliche, seme)
            for k in ("futilita", "promossa", "bocciata", "inconclusiva"):
                es = sqrt(max(atteso[k] * (1 - atteso[k]), 1e-4) / repliche)
                self.assertLess(abs(visto[k] - atteso[k]), 4.5 * es, msg=f"mu={mu} {k}: {visto[k]} vs {atteso[k]}")


class TestIngressiNonValidi(unittest.TestCase):
    def test_rifiuta(self):
        for k in (dict(mese_intermedio=12), dict(mese_intermedio=0), dict(mese_intermedio=13),
                  dict(potenza_condizionale_minima=1.0), dict(potenza_condizionale_minima=-0.1),
                  dict(sigma=0.0), dict(sigma=-1.0), dict(trade_al_mese=0.0), dict(trade_minimi_intermedia=-1),
                  dict(trade_al_mese=0.1)):
            with self.assertRaises(ValueError, msg=str(k)):
                D.caratteristiche(base(**k), 0.25)


if __name__ == "__main__":
    unittest.main()
