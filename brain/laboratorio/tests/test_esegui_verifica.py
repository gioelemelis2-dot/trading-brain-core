"""Test dell'esecutore ordinario di verifica (laboratorio/esecuzione/esegui_verifica.py): #127, DGS-14, DGS-15 punti 2–4.
Scritti PRIMA del codice, 22/11/2026. Solo dati e registri SINTETICI (mercato_sintetico), nessuna rete.

Le regole di H-002 sono l'oggetto sintetico dentro una scheda di test conforme al modello H-003 (contratto JSON),
sigillata e presentata all'ingresso ordinario. Il percorso: controllo della scheda e del sigillo, prenotazione,
controllo della quota PRIMA di ogni lettura, screening sullo sviluppo, manifesto dei dati, autorizzazione con
l'impegno, lettura con i byte verificati, coppie, verdetto D-31, registrazione con il record, rapporto tipizzato.
Uso: python3 -s -B -W error -m unittest brain.laboratorio.tests.test_esegui_verifica
"""
import json
import shutil
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

repo_root = Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from brain.laboratorio.esecuzione import caricatore as C            # noqa: E402
from brain.laboratorio.esecuzione import esegui_verifica as EV      # noqa: E402
from brain.laboratorio.esecuzione import manifesto as MF            # noqa: E402
from brain.laboratorio.esecuzione import riserva as RV              # noqa: E402
from brain.laboratorio.esecuzione import sigillo as S               # noqa: E402
from brain.laboratorio.tests import mercato_sintetico as M           # noqa: E402
from brain.laboratorio.verdetto import verdetto_d31 as V            # noqa: E402

ORA = "2026-11-22T12:00:00Z"
LETTURA = date(2010, 1, 4)                     # inizio della lettura (date accessorie comprese)
ACCESSORIE = 35                                 # giorni di storia per le mediane di H-002 (20 sedute)
INIZIO = LETTURA + timedelta(days=ACCESSORIE)
FINE = M.fine_per_sedute(INIZIO, 1000)
B_INIZIO = date(2015, 1, 5)                                      # seconda richiesta (concorrenza): anche 1.000 sedute
B_FINE = M.fine_per_sedute(B_INIZIO + timedelta(days=ACCESSORIE), 1000)
SVILUPPO = (date(2024, 1, 1), date(2024, 12, 31))


# D-62, D-63 (#109): la regola di valutabilità di una seduta, dichiarata nella scheda sigillata. Scritta qui per esteso,
# non presa dal codice: un codice che applicasse un'altra regola deve far fallire i test.
# D-72 (14/12/2026): versione 2 delle regole (`piano/REGOLE-V2-GIRO1.md`): storico esaurito da 20 osservazioni
# successive certamente ammesse (§1), spread solo in [08:30, 16:45) (§2), minuto contraddittorio (§3)
DATI_INDISPENSABILI = {"versione_regole": 2, "fuso": "Europe/London", "sessione": ["08:00", "16:45"],
                       "lati": ["BID", "ASK"], "barre": "un record per minuto, orario all'inizio del minuto",
                       "regola": "R+", "tolleranza_minuti": 0,
                       "storia": {"lacune_prima_delle": "08:45", "fino_al_minuto_dello_spread": True,
                                  "finestra_dello_spread": ["08:30", "16:45"], "osservazioni_certe": 20}}
# La versione 1 (D-62, D-64; candidato `f72acf6`, giro 1): una scheda che la dichiara va rifiutata (D-72)
DATI_INDISPENSABILI_V1 = {"fuso": "Europe/London", "sessione": ["08:00", "16:45"], "lati": ["BID", "ASK"],
                          "barre": "un record per minuto, orario all'inizio del minuto", "regola": "R+",
                          "tolleranza_minuti": 0, "storia": {"lacune_prima_delle": "08:45", "sedute": 20,
                                                             "fino_al_minuto_dello_spread": True}}


def contratto(ipotesi, **k):
    c = {"modello": "H-003", "ipotesi": ipotesi, "destinazione": "test", "simulatore": "orb_londra",
         "variante": "V-T", "m": 1, "mercato": "XAUUSD", "metro": "D-31", "seme": 20261122, "screening_seme": 9,
         "potenza_stimata": 0.6, "date_accessorie": ACCESSORIE, "sedute": 1000,
         "veto_blocchi": {"soglia": -0.25, "minimo_trade": 50},
         "sviluppo": [SVILUPPO[0].isoformat(), SVILUPPO[1].isoformat()],
         "dati_indispensabili": DATI_INDISPENSABILI}
    c.update(k)
    return c


def testo_scheda(c):
    return (f"# {c['ipotesi']} — scheda di TEST (oggetto sintetico: regole di H-002)\n\n"
            "Destinazione: prova sintetica del percorso ordinario (#127). Nessun dato vero.\n\n"
            f"```json contratto-h003\n{json.dumps(c, indent=2, ensure_ascii=False)}\n```\n")


CACHE = {}


def setUpModule():
    """Le cache sintetiche si scrivono UNA volta per tutto il modulo (sono solo lette dalle prove)."""
    CACHE["tmp"] = tempfile.TemporaryDirectory()
    base = Path(CACHE["tmp"].name)
    CACHE["cache"], CACHE["sviluppo"] = base / "cache", base / "cache_sviluppo"
    CACHE["vere"] = M.scrivi(CACHE["cache"], LETTURA, FINE, 0.6, 11)
    M.scrivi(CACHE["cache"], B_INIZIO, B_FINE, 0.6, 12)
    M.scrivi(CACHE["sviluppo"], *SVILUPPO, 0.6, 13)


def tearDownModule():
    CACHE["tmp"].cleanup()


def tieni_esclusiva(riserva):
    """#154 (DGS-26 Q2): un ALTRO processo che tiene l'esclusiva di lettura della riserva, come un primo lavoratore
    fermo nella lettura. Restituisce il processo, già in possesso del blocco; si termina con kill()."""
    import subprocess
    codice = ("import fcntl, sys, time\n"
              "f = open(sys.argv[1], 'a')\n"
              "fcntl.flock(f, fcntl.LOCK_EX)\n"
              "print('preso', flush=True)\n"
              "time.sleep(600)\n")
    pr = subprocess.Popen([sys.executable, "-s", "-B", "-c", codice, str(riserva) + ".lettura"],
                          stdout=subprocess.PIPE, text=True)
    assert pr.stdout.readline().strip() == "preso"
    pr.stdout.close()                                 # non serve più: niente file lasciato aperto (ResourceWarning)
    return pr


# #160, #161 (D-71, DGS-36 §2, DGS-28 Q2): i testi del fermo copiati dai pareri, con l'apostrofo semplice degli altri
# messaggi del lanciatore; segue la causa. Il testo per l'autorizzazione di questa esecuzione fermata prima della
# lettura è composto da frasi di DGS-28 e DGS-36 (proposta di Claude, da confermare)
RIFIUTO = "RIFIUTATA prima dell'autorizzazione o della lettura: "
NON_VERIFICABILE = ("Stato dell'autorizzazione non verificabile. Verifica sospesa. Riconciliare i registri prima di "
                    "riprendere. Causa: ")
RIPRESA = ("Ripresa interrotta. La prenotazione era già autorizzata. Questa esecuzione si è fermata prima della "
           "lettura. Una lettura precedente resta possibile. Conservare la ricevuta e verificare lo stato prima di "
           "riprendere. Causa: ")
DGS28 = ("Verifica interrotta dopo l'autorizzazione. La finestra potrebbe essere già stata letta. Nessun nuovo "
         "tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare. Causa: ")
NON_LETTA = ("Verifica interrotta dopo l'autorizzazione. Questa esecuzione si è fermata prima della lettura. Nessun "
             "nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare. "
             "Causa: ")
ESITO = "ESITO REGISTRATO, rapporto non consegnato: "
SEGUITO_ESITO = (". Riparare la causa e rilanciare lo stesso comando: i registri si riconciliano e il rapporto si "
                 "rigenera dal record, senza leggere i dati")


def collega_o_copia(a, b):
    """Copia veloce di una cache sintetica: collegamento fisico, o copia se il collegamento non si può fare."""
    import os
    try:
        os.link(a, b)
    except OSError:
        shutil.copy2(a, b)


class Percorso(unittest.TestCase):
    """Cache sintetiche comuni; registri nuovi per ogni prova."""

    @classmethod
    def setUpClass(cls):
        cls.cache, cls.cache_sv, cls.vere = CACHE["cache"], CACHE["sviluppo"], CACHE["vere"]

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        self.d = Path(self._d.name)
        self.registro = self.d / "registro_prove.json"
        self.riserva = self.d / "riserva.json"
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        self.chiamate = []
        self.letture = []                                     # #163: (modalità, inizio, fine) chiesti al caricatore
        vero = C.carica

        def conta(*a, **k):
            self.chiamate.append(a[4])                                   # modalità: sviluppo o verifica
            self.letture.append((a[4], a[2], a[3]))
            return vero(*a, **k)
        p = mock.patch.object(C, "carica", side_effect=conta)
        p.start()
        self.addCleanup(p.stop)
        for nome in ("ANCORA_GIT", "CONTROLLO_AMBIENTE"):                  # registri temporanei, stesso processo
            q = mock.patch.object(EV, nome, False)
            q.start()
            self.addCleanup(q.stop)

    def tearDown(self):
        self._d.cleanup()

    def prepara(self, ipotesi="H-T127", inizio=LETTURA, fine=FINE, id_="P1", sigilla=True, **k):
        scheda = self.d / f"{ipotesi}.md"
        scheda.write_text(testo_scheda(contratto(ipotesi, **k)), encoding="utf-8")
        if sigilla:
            S.sigilla(self.registro, ipotesi, scheda, ["V-T"], ORA, codice=EV.impronte_codice())
        RV.prenota(self.riserva, id_, ipotesi, inizio, fine, S.impronta(scheda), ORA)
        return scheda

    def senza_esclusiva(self):
        """Le difese nel registro (#154 `gia_autorizzata`, ricontrollo della quota) si provano da sole, come se
        l'esclusiva di lettura non fosse condivisa: con l'esclusiva questi turni non si producono più."""
        import contextlib
        q = mock.patch.object(EV, "_esclusiva", lambda riserva: contextlib.nullcontext())
        q.start()
        self.addCleanup(q.stop)

    def esegui(self, scheda, id_="P1", rapporto=None):
        return EV.esegui(scheda, self.registro, self.riserva, id_, self.cache, self.cache_sv,
                         rapporto or (self.d / f"rapporto_{id_}.txt"), ORA)


class TestCorsaCompleta(Percorso):
    def test_percorso_ordinario_promossa(self):
        scheda = self.prepara()
        n_prima = V.contesto_prove(self.registro)["n_prove"]
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        self.assertEqual(self.chiamate, ["sviluppo", "verifica"])
        self.assertEqual(r["chiamate_caricatore"], {"sviluppo": 1, "verifica": 1})
        # registro della riserva: una apertura, j = 1, quota 2,5%, date consumate = tutta la prenotazione
        s = RV.stato(self.riserva)
        self.assertEqual([(a["id"], a["j"], a["alfa_j"], a["esito"]) for a in s["aperture"]], [("P1", 1, 0.025, "promossa")])
        self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)
        self.assertEqual(s["aperture"][0]["n_globale"], n_prima)
        # impegno: scheda, codice, metro, finestra, registri, elenco con impronte, N, quota, variante, seme
        imp = RV._ricostruisci(RV._leggi(self.riserva)).prenotazioni["P1"]["autorizzazione"]["impegno"]
        self.assertEqual(imp["scheda_sha256"], S.impronta(scheda))
        self.assertEqual(imp["codice"], EV.impronte_codice())
        self.assertEqual(imp["metro"], {"modulo": "D-31", "pilota": V.IMPRONTA_PILOTA, "quota": 0.025})
        self.assertEqual(imp["finestra"], {"lettura": [LETTURA.isoformat(), FINE.isoformat()],
                                           "verifica": [INIZIO.isoformat(), FINE.isoformat()]})
        self.assertEqual((imp["variante"], imp["seme"], imp["n_globale"], imp["quota"], imp["j"]),
                         ("V-T", 20261122, n_prima, 0.025, 1))
        self.assertEqual(len(imp["registri"]), 2)
        self.assertEqual(len(imp["elenco"]), 2 * ((FINE - LETTURA).days + 1))
        self.assertEqual(imp["impronta_elenco"], MF.impronta_elenco(imp["elenco"]))
        # coppie: 1000 sedute, una operazione per seduta, media uguale al «vero» del mercato sintetico
        rec = RV.record_esito(self.riserva, "P1")
        v = rec["verdetto"]
        self.assertEqual((v["sedute"], v["trade"], v["sedute_attive"]), (1000, 1000, 1000))
        vinte = sum(1 for g, x in self.vere.items() if INIZIO <= g <= FINE and x)
        self.assertAlmostEqual(v["media"], (vinte * M.R_VINTA + (1000 - vinte) * M.R_PERSA) / 1000, places=6)
        self.assertEqual(rec["impronta_impegno"], RV.impronta_impegno(imp))
        # DGS-16: l'elenco delle sedute è fissato nell'impegno PRIMA dell'autorizzazione (calendario di H-002: feriali
        # senza le chiusure inglesi), e le coppie del record sono proprio quelle sedute, in ordine, comprese le
        # sedute senza operazioni
        attese = [g.isoformat() for g in M.sedute(INIZIO, FINE)]
        self.assertEqual(imp["sedute"], attese)
        sv = MF.manifesto(self.cache_sv, "XAUUSD", *SVILUPPO)                # PIANO-D51 §3.2
        self.assertEqual(imp["sviluppo"], {"finestra": [SVILUPPO[0].isoformat(), SVILUPPO[1].isoformat()],
                                           "registri": sv["registri"], "impronta_elenco": sv["impronta_elenco"],
                                           "doppioni": []})                     # D-59: la traccia c'è anche vuota
        self.assertEqual(imp["doppioni"], [])
        self.assertEqual(S.leggi(self.registro)["esecuzioni"][0]["impronta_sviluppo"], sv["impronta_elenco"])
        self.assertEqual(len(attese), 1000)
        self.assertEqual([x[0] for x in rec["coppie"]], attese)
        self.assertEqual(sum(x[2] for x in rec["coppie"]), 1000)
        esclusi = [g.isoformat() for g in (INIZIO + timedelta(days=i) for i in range((FINE - INIZIO).days + 1))
                   if g.weekday() < 5 and g.isoformat() not in attese]
        self.assertEqual(len(esclusi), 40)                              # le chiusure del calendario (DGS-16)
        self.assertEqual(rec["feriali_esclusi"], esclusi)
        self.assertTrue(rec["screening"]["ammessa"])
        self.assertEqual(rec["descrizione_h002"]["n"], 1000)          # le date accessorie sono solo storia
        # registro delle prove: screening, verifica ed esito, una volta sola
        ruoli = [e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]]
        self.assertEqual(ruoli, ["sviluppo", "verifica", "esito"])
        # rapporto tipizzato, rigenerabile dal record
        testo = Path(r["rapporto"]).read_text(encoding="utf-8")
        self.assertEqual(testo, EV.rapporto_da_record(rec))
        for frammento in ("VERDETTO D-31 · promossa", "[MISURA]", "[STIMA]", "[REGOLA]", "impronta dell'impegno",
                          "chiamate al caricatore", "criteri di H-002 (solo descrizione", "j = 1", "quota 0.025",
                          "requisito blocchi [veto]: superato"):
            self.assertIn(frammento, testo)
        riga = [x for x in testo.splitlines() if x.startswith("- criteri di H-002")][0]
        self.assertTrue(riga.endswith("[DERIVATO]"), riga[-40:])          # #141 (b): Sharpe, media, drawdown
        self.assertNotIn("procedura congelata", testo)                     # #141 (a)

    def test_seconda_verifica_della_stessa_variante_rifiutata_prima_di_consumare(self):
        # PIANO-D51 §3.4: una verifica per ipotesi e variante (come nella vecchia verifica). Una seconda prenotazione
        # della stessa ipotesi si ferma PRIMA di ogni lettura e senza consumare la riserva
        scheda = self.prepara()
        self.assertEqual(self.esegui(scheda)["esito"], "promossa")
        RV.prenota(self.riserva, "P2", "H-T127", B_INIZIO, B_FINE, S.impronta(scheda), ORA)
        self.chiamate.clear()
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "verifica di H-T127 V-T già eseguita"):
            self.esegui(scheda, "P2")
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))
        self.assertEqual(RV.prenotazione(self.riserva, "P2")["stato"], "prenotato")
        voci = [e for e in S.leggi(self.registro)["esecuzioni"] if e["ruolo"] == "verifica"]
        self.assertEqual([e["prenotazione"] for e in voci], ["P1"])

    def test_caduta_dopo_l_esito_nella_riserva_prima_del_registro_delle_prove(self):
        # #140 (DGS-17 Q8): la ripresa riconcilia i due registri: l'esito entra UNA volta nel registro delle prove
        scheda = self.prepara()
        vero = EV._registra_una_volta

        def cade_sull_esito(registro, ipotesi, voce, ora):
            if voce["ruolo"] == "esito":
                raise RuntimeError("caduta fra i due registri")
            return vero(registro, ipotesi, voce, ora)
        with mock.patch.object(EV, "_registra_una_volta", side_effect=cade_sull_esito):
            with self.assertRaisesRegex(RuntimeError, "fra i due registri"):
                self.esegui(scheda)
        self.assertEqual(RV.record_esito(self.riserva, "P1")["esito"], "promossa")
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica"])
        self.chiamate.clear()
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], self.chiamate), ("rapporto rigenerato", []))
        esiti = [e for e in S.leggi(self.registro)["esecuzioni"] if e["ruolo"] == "esito"]
        self.assertEqual([(e["esito"], e["impronta_impegno"]) for e in esiti],
                         [("promossa", RV.record_esito(self.riserva, "P1")["impronta_impegno"])])
        self.esegui(scheda)                                              # una seconda ripresa non duplica
        self.assertEqual(len([e for e in S.leggi(self.registro)["esecuzioni"] if e["ruolo"] == "esito"]), 1)

    def test_caduta_durante_la_lettura_ripresa_tecnica_identica(self):
        # DGS-17 Q8, revisione critica del 23/11: dopo l'autorizzazione e la voce «verifica», la lettura cade. La
        # ripresa con la stessa scheda è una RIPETIZIONE TECNICA: stessa autorizzazione (stessi j, quota e impegno),
        # nessuna seconda apertura, una sola voce «verifica», un solo esito
        scheda = self.prepara()
        vero = C.carica.side_effect

        def cade(*a, **k):
            if a[4] == "verifica":
                raise RuntimeError("caduta durante la lettura")
            return vero(*a, **k)
        with mock.patch.object(C, "carica", side_effect=cade):
            with self.assertRaisesRegex(RuntimeError, "durante la lettura"):
                self.esegui(scheda)
        prima = RV.prenotazione(self.riserva, "P1")
        self.assertEqual((prima["stato"], prima["esito"]), ("autorizzato", None))
        eventi = len(json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"])
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        dopo = RV.prenotazione(self.riserva, "P1")
        self.assertEqual(dopo["autorizzazione"], prima["autorizzazione"])
        self.assertEqual(len(json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]), eventi + 1)  # solo l'esito
        self.assertEqual([(x["id"], x["j"]) for x in RV.stato(self.riserva)["aperture"]], [("P1", 1)])
        ruoli = [e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]]
        self.assertEqual(ruoli, ["sviluppo", "verifica", "esito"])

    def test_ripresa_dopo_il_verdetto_senza_rileggere(self):
        scheda = self.prepara()
        rapporto = self.d / "rapporto.txt"
        vero = EV._scrivi_rapporto
        with mock.patch.object(EV, "_scrivi_rapporto", side_effect=RuntimeError("caduta prima del rapporto")):
            with self.assertRaisesRegex(RuntimeError, "caduta"):
                self.esegui(scheda, rapporto=rapporto)
        self.assertFalse(rapporto.exists())
        rec = RV.record_esito(self.riserva, "P1")
        self.assertEqual(rec["esito"], "promossa")                     # il verdetto era già registrato
        self.chiamate.clear()
        prima = self.riserva.read_bytes()
        with mock.patch.object(EV, "_scrivi_rapporto", side_effect=vero):
            r = self.esegui(scheda, rapporto=rapporto)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("rapporto rigenerato", "promossa"))
        self.assertEqual(self.chiamate, [])                             # nessuna lettura, né sviluppo né finestra
        self.assertEqual(self.riserva.read_bytes(), prima)              # nessun nuovo evento
        self.assertEqual(rapporto.read_text(encoding="utf-8"), EV.rapporto_da_record(rec))
        with mock.patch.object(EV, "impronte_codice", return_value={"x.py": "0" * 64}):
            with self.assertRaisesRegex(ValueError, "ripresa non identica"):
                self.esegui(scheda, rapporto=rapporto)


class TestRifiutiPrimaDellaLettura(Percorso):
    def test_rapporto_cartella_rifiutato_prima_di_ogni_lettura(self):
        # #148 (R19-08, regressione di R11-S4): una destinazione del rapporto invalida si rifiuta PRIMA
        # dell'autorizzazione, senza consumo; nessuna voce nel registro delle prove
        scheda = self.prepara()
        cartella = self.d / "rapporto_e_cartella"
        cartella.mkdir()
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "rapporto.*cartella"):
            self.esegui(scheda, rapporto=cartella)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))
        self.assertEqual(S.leggi(self.registro)["esecuzioni"], [])
        un_file = self.d / "un_file"
        un_file.write_text("x", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "cartella del rapporto .* è un file"):
            self.esegui(scheda, rapporto=un_file / "r.txt")
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_vecchia_scheda_h002_rifiutata(self):
        vecchia = self.d / "H-002-ORB-v3.md"
        shutil.copy(repo_root / "brain" / "laboratorio" / "ipotesi" / "H-002-ORB-v3.md", vecchia)
        RV.prenota(self.riserva, "P1", "H-002", LETTURA, FINE, S.impronta(vecchia), ORA)
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(EV.SchedaNonConforme, "H-003"):
            self.esegui(vecchia)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_contratto_incompleto_o_non_di_test(self):
        for difetto in ({"metro": "HAC"}, {"m": True}, {"sedute": 999}, {"variante": "V-X"}, {"modello": "H-002"}):
            with self.subTest(difetto=difetto):
                scheda = self.d / "x.md"
                scheda.write_text(testo_scheda(contratto("H-X", **difetto)), encoding="utf-8")
                with self.assertRaises(EV.SchedaNonConforme):
                    EV.leggi_contratto(scheda)

    def test_prenotazione_di_un_altra_scheda_o_non_sigillata(self):
        scheda = self.prepara()
        scheda.write_text(scheda.read_text(encoding="utf-8") + "\nmodifica dopo il sigillo\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])
        altra = self.prepara("H-T128", B_INIZIO, B_FINE, "P2", sigilla=False)
        with self.assertRaises(S.NonSigillata):
            self.esegui(altra, "P2")
        self.assertEqual(self.chiamate, [])

    def test_variante_non_dichiarata_nel_sigillo_prima_dell_autorizzazione(self):
        # #137 (seconda revisione di Claude): il rifiuto arrivava solo alla registrazione dello screening, dopo una
        # lettura dello sviluppo; ora arriva subito dopo il sigillo, prima di ogni lettura
        scheda = self.prepara(variante="V-S")                          # sigillo con le sole ["V-T"]
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "non dichiarata nel sigillo"):
            self.esegui(scheda)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_prenotazione_con_l_impronta_di_un_altra_scheda(self):
        scheda = self.prepara()                                         # sigillata e prenotata come P1
        RV.prenota(self.riserva, "P9", "H-T127", B_INIZIO, B_FINE, "0" * 64, ORA)   # stessa ipotesi, altra domanda
        with self.assertRaisesRegex(ValueError, "un'altra scheda"):
            self.esegui(scheda, "P9")
        self.assertEqual(self.chiamate, [])

    def test_giorno_omesso_nel_registro_dello_scaricamento(self):
        scheda = self.prepara()
        reg = self.cache / "registro_scaricamento_XAUUSD_ASK.csv"
        originale = reg.read_bytes()
        righe = originale.decode("utf-8").splitlines(keepends=True)
        reg.write_text("".join(x for x in righe if not x.split(",")[1:2] == [INIZIO.isoformat()]), encoding="utf-8")
        prima = self.riserva.read_bytes()
        try:
            with self.assertRaisesRegex(ValueError, f"manifesto con anomalie: omesso: XAUUSD ASK {INIZIO.isoformat()}"):
                self.esegui(scheda)
        finally:
            reg.write_bytes(originale)
        self.assertEqual(self.chiamate, ["sviluppo"])                                         # nessuna lettura
        prima_ev = json.loads(prima.decode("utf-8"))["eventi"]
        dopo_ev = json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]
        # DGS-18 Q3: l'unico evento nuovo è il tentativo rifiutato, senza consumo né autorizzazione
        self.assertEqual(dopo_ev[:len(prima_ev)], prima_ev)
        self.assertEqual([e["tipo"] for e in dopo_ev[len(prima_ev):]], ["tentativo"])
        self.assertEqual(RV.stato(self.riserva)["aperture"], [])

    def test_doppione_identico_unificato_con_traccia_nell_impegno(self):
        # D-59 (A1): un doppione identico non blocca; la corsa completa e il doppione resta nell'impegno
        scheda = self.prepara()
        reg = self.cache / "registro_scaricamento_XAUUSD_BID.csv"
        originale = reg.read_bytes()
        righe = originale.decode("utf-8").splitlines(keepends=True)
        riga = next(x for x in righe if x.split(",")[1:2] == [INIZIO.isoformat()])
        copia = "2026-11-16T03:00:00Z," + riga.split(",", 1)[1]
        try:
            reg.write_text("".join(righe) + copia, encoding="utf-8")
            r = self.esegui(scheda)
        finally:
            reg.write_bytes(originale)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        imp = RV._ricostruisci(RV._leggi(self.riserva)).prenotazioni["P1"]["autorizzazione"]["impegno"]
        self.assertEqual([{k: x[k] for k in x if k != "osservazioni"} for x in imp["doppioni"]],
                         [{"lato": "BID", "giorno": INIZIO.isoformat(), "righe": 2,
                           "sha256": riga.split(",")[7], "esiti": ["dati"]}])
        self.assertEqual([o["ora_utc"] for o in imp["doppioni"][0]["osservazioni"]],
                         [riga.split(",")[0], "2026-11-16T03:00:00Z"])                # DGS-25: ogni osservazione
        self.assertEqual(imp["sviluppo"]["doppioni"], [])

    def test_dopo_l_anomalia_corretta_la_stessa_prenotazione_riprende(self):
        # DGS-16 Q3: G lascia la prenotazione aperta (nessuna autorizzazione); corretto il registro dello scaricamento,
        # la STESSA richiesta, con scheda e identità invariate, si esegue
        scheda = self.prepara()
        reg = self.cache / "registro_scaricamento_XAUUSD_ASK.csv"
        originale = reg.read_bytes()
        righe = originale.decode("utf-8").splitlines(keepends=True)
        reg.write_text("".join(x for x in righe if not x.split(",")[1:2] == [INIZIO.isoformat()]), encoding="utf-8")
        try:
            with self.assertRaisesRegex(ValueError, "manifesto con anomalie"):
                self.esegui(scheda)
            prima = self.riserva.read_bytes()
            with self.assertRaisesRegex(ValueError, "manifesto con anomalie"):   # ritentativo identico
                self.esegui(scheda)
            self.assertEqual(self.riserva.read_bytes(), prima)                  # non si duplica
        finally:
            reg.write_bytes(originale)
        p = RV.prenotazione(self.riserva, "P1")
        self.assertEqual(p["stato"], "prenotato")
        # DGS-18 Q3: il tentativo rifiutato resta registrato, senza consumo, con lo snapshot dei registri
        self.assertEqual([(t["fase"], "omesso" in t["motivo"]) for t in p["tentativi"]], [("manifesto", True)])
        self.assertEqual(len(p["tentativi"][0]["registri"]), 2)
        self.assertEqual(RV.stato(self.riserva)["aperture"], [])
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        imp = RV.prenotazione(self.riserva, "P1")["autorizzazione"]["impegno"]
        self.assertEqual(imp["tentativi_precedenti"], p["tentativi"])       # il nuovo tentativo è collegato

    def test_prenotazione_abbandonata_si_rilascia(self):
        # DGS-16 Q3, transizione di B: una prenotazione che non si può eseguire (scheda non conforme) si libera
        # con un rilascio registrato, prima di qualunque autorizzazione; le date tornano disponibili
        vecchia = self.d / "H-002-ORB-v3.md"
        shutil.copy(repo_root / "brain" / "laboratorio" / "ipotesi" / "H-002-ORB-v3.md", vecchia)
        RV.prenota(self.riserva, "P1", "H-002", LETTURA, FINE, S.impronta(vecchia), ORA)
        with self.assertRaises(EV.SchedaNonConforme):
            self.esegui(vecchia)
        self.assertEqual(RV.prenotazione(self.riserva, "P1")["stato"], "prenotato")   # DGS-17: il rifiuto NON rilascia
        RV.rilascia(self.riserva, "P1", ORA, "titolare", "scheda non conforme")     # il rilascio è un atto esplicito
        self.assertEqual(RV.prenotazione(self.riserva, "P1")["rilascio"]["chi"], "titolare")   # DGS-19: di chi
        s = RV.stato(self.riserva)
        self.assertEqual((s["giorni"]["prenotato"], s["prenotazioni_attive"]), (0, []))
        self.assertEqual(RV.prenotazione(self.riserva, "P1")["stato"], "rilasciato")

    def test_dati_di_sviluppo_diversi_dal_registro_dello_scaricamento(self):
        # PIANO-D51 §3.2 (protezione R11-S6 e #51 della vecchia verifica): lo screening legge lo sviluppo con i byte
        # verificati contro il registro dello scaricamento; un file cambiato ferma tutto PRIMA dell'autorizzazione
        scheda = self.prepara()
        f = self.cache_sv / "XAUUSD" / "2024-03-05.bi5"
        originale = f.read_bytes()
        prima = self.riserva.read_bytes()
        try:
            f.write_bytes(originale + b"\x00")
            with self.assertRaisesRegex(ValueError, "BID 2024-03-05: byte diversi"):
                self.esegui(scheda)
        finally:
            f.write_bytes(originale)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), (["sviluppo"], prima))
        self.assertEqual(S.leggi(self.registro)["esecuzioni"], [])

    def test_screening_gia_registrato_con_altri_dati_di_sviluppo(self):
        # PIANO-D51 §3.2: uno screening registrato con un'altra impronta dello sviluppo non si sostituisce in silenzio
        scheda = self.prepara()
        S.registra_esecuzioni(self.registro, "H-T127", [{"ruolo": "sviluppo", "variante": "V-T",
                                                         "impronta_sviluppo": "0" * 64}], ORA)
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "già registrata con un altro sviluppo"):
            self.esegui(scheda)
        self.assertEqual(self.riserva.read_bytes(), prima)

    def test_registro_dello_scaricamento_dello_sviluppo_con_anomalie(self):
        scheda = self.prepara()
        reg = self.cache_sv / "registro_scaricamento_XAUUSD_BID.csv"
        originale = reg.read_bytes()
        righe = originale.decode("utf-8").splitlines(keepends=True)
        prima = self.riserva.read_bytes()
        try:
            reg.write_text("".join(x for x in righe if not x.split(",")[1:2] == ["2024-03-05"]), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "manifesto dello sviluppo con anomalie: omesso: XAUUSD BID 2024-03-05"):
                self.esegui(scheda)
        finally:
            reg.write_bytes(originale)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_provenienza_controllata_anche_nel_catalogo_di_sviluppo(self):
        # DGS-22 (#147, tabella d'accettazione): un catalogo di sviluppo con un indirizzo di un altro dominio o
        # un'impronta non valida ferma la corsa PRIMA dello screening S e di ogni lettura. Prova aggiunta il 29/11
        scheda = self.prepara()
        reg = self.cache_sv / "registro_scaricamento_XAUUSD_BID.csv"
        originale = reg.read_bytes()
        righe = originale.decode("utf-8").splitlines(keepends=True)
        prima = self.riserva.read_bytes()

        def cambia(colonna, valore):
            out = []
            for x in righe:
                c = x.rstrip("\n").split(",")
                if c[1:2] == ["2024-03-05"]:
                    c[colonna] = valore
                out.append(",".join(c) + "\n")
            return "".join(out)
        try:
            for nome, testo, attesa in (
                    ("dominio", cambia(3, "https://evil.invalid/XAUUSD/2024/02/05/BID_candles_min_1.bi5"), "indirizzo diverso"),
                    ("impronta", cambia(7, "z" * 64), "impronta non valida")):
                with self.subTest(difetto=nome):
                    reg.write_text(testo, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, f"manifesto dello sviluppo con anomalie: {attesa}"):
                        self.esegui(scheda)
                    self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))
                    self.assertEqual(S.leggi(self.registro)["esecuzioni"], [])        # nessuno screening S
        finally:
            reg.write_bytes(originale)

    def test_finestra_diversa_da_1000_sedute(self):
        scheda = self.prepara(fine=FINE - timedelta(days=1))
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "999 sedute"):
            self.esegui(scheda)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_screening_non_superato_ferma_prima_del_manifesto(self):
        scheda = self.prepara(potenza_stimata=0.4)
        prima = self.riserva.read_bytes()
        with mock.patch.object(MF, "manifesto", wraps=MF.manifesto) as man:
            with self.assertRaisesRegex(ValueError, "screening non superato"):
                self.esegui(scheda)
        self.assertEqual([c.args[2] for c in man.call_args_list], [SVILUPPO[0]])   # solo il manifesto dello sviluppo
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), (["sviluppo"], prima))

    def test_quota_non_collaudata_rifiuto_durevole_e_zero_letture(self):
        scheda = self.prepara(m=2)
        n_prima = V.contesto_prove(self.registro)["n_prove"]
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("rifiutata per quota", None))
        self.assertEqual((self.chiamate, r["chiamate_caricatore"]), ([], {"sviluppo": 0, "verifica": 0}))
        s = RV.stato(self.riserva)                                     # riletto dal file: durevole
        self.assertEqual((s["aperture"], s["alfa_speso"], s["giorni"]["consumato"], s["giorni"]["prenotato"]),
                         ([], 0, 0, 0))
        self.assertEqual([(x["id"], x["j_previsto"], x["m"], x["quota_calcolata"], x["impronta_scheda"])
                          for x in s["rifiuti"]], [("P1", 1, 2, 0.0125, S.impronta(scheda))])
        self.assertEqual(RV.quota_prevista(self.riserva, 1), (1, 0.025))   # l'indice delle aperture non avanza
        self.assertEqual(V.contesto_prove(self.registro)["n_prove"], n_prima)
        self.assertEqual(S.leggi(self.registro)["esecuzioni"], [])
        with self.assertRaisesRegex(ValueError, "rifiutat"):           # la stessa richiesta resta chiusa
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])


class TestConcorrenzaEFileDifforme(Percorso):
    def test_due_richieste_una_sola_apertura_alla_quota(self):
        # Prenotazioni diverse sulla stessa riserva: con l'esclusiva di lettura (#154) la seconda si fermerebbe prima;
        # qui si prova da sola la difesa del ricontrollo della quota sotto il blocco del registro (DGS-15 punto 4)
        self.senza_esclusiva()
        scheda_a = self.prepara("H-TA", LETTURA, FINE, "A")
        scheda_b = self.prepara("H-TB", B_INIZIO, B_FINE, "B")
        vero_manifesto, vero_carica = MF.manifesto, C.carica.side_effect
        stato = {"a_fatta": False}

        def carica_che_cade(*a, **k):
            if a[4] == "verifica":
                raise RuntimeError("caduta di A durante la lettura")
            return vero_carica(*a, **k)

        def manifesto(*a, **k):
            if not stato["a_fatta"] and a[2] == B_INIZIO:               # B ha già controllato la quota: arriva A
                stato["a_fatta"] = True
                with mock.patch.object(C, "carica", side_effect=carica_che_cade):
                    with self.assertRaisesRegex(RuntimeError, "caduta di A"):
                        self.esegui(scheda_a, "A")
            return vero_manifesto(*a, **k)
        with mock.patch.object(MF, "manifesto", side_effect=manifesto):
            r = self.esegui(scheda_b, "B")
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("rifiutata per quota", None))
        self.assertEqual(r["chiamate_caricatore"]["verifica"], 0)
        s = RV.stato(self.riserva)
        self.assertEqual([(x["id"], x["j"], x["alfa_j"]) for x in s["aperture"]], [("A", 1, 0.025)])
        self.assertEqual([(x["id"], x["j_previsto"], x["fase"]) for x in s["rifiuti"]],
                         [("B", 2, "ricontrollo all'autorizzazione")])
        self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)   # solo le date di A

    # #154 (DGS-21 caso 14, turni fissati sulla STESSA chiave): due lavoratori con la stessa prenotazione passano lo
    # screening; la prima ottiene l'autorizzazione, la seconda arriva al ricontrollo dopo il commit della prima.
    # Atteso per la seconda: «verifica già autorizzata» (codice 2), nessuna nuova autorizzazione, nessuna lettura
    def controlla_un_solo_vincitore(self, chiamate_attese):
        self.assertEqual(self.chiamate.count("verifica"), 1)                       # letture della finestra: una
        self.assertEqual(self.chiamate, chiamate_attese)
        s = RV.stato(self.riserva)
        self.assertEqual([(x["id"], x["j"], x["esito"]) for x in s["aperture"]], [("P1", 1, "promossa")])
        eventi = json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]
        self.assertEqual([e["tipo"] for e in eventi], ["prenotazione", "autorizzazione", "esito"])
        self.assertEqual(sorted(e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]),
                         ["esito", "sviluppo", "verifica"])                       # una S, una V, una E

    def test_stessa_chiave_la_seconda_arriva_mentre_la_prima_legge(self):
        # Turni: B passa lo screening e si ferma prima del ricontrollo; A corre fino alla lettura della finestra;
        # mentre A legge, B arriva al ricontrollo (dopo il commit di A); poi A finisce
        self.senza_esclusiva()
        scheda = self.prepara()
        vero_autorizza, vero_carica = RV.autorizza, C.carica.side_effect
        stato = {"b_fermo": None, "errore_b": None}

        def carica_di_a(*a, **k):
            if a[4] == "verifica" and stato["b_fermo"] is not None:    # A sta per leggere: tocca a B
                b_a, b_k = stato["b_fermo"]
                stato["b_fermo"] = None
                try:
                    vero_autorizza(*b_a, **b_k)
                except ValueError as e:
                    stato["errore_b"] = e
            return vero_carica(*a, **k)

        def autorizza(*a, **k):
            if stato["b_fermo"] is None and stato["errore_b"] is None and not stato.get("a_partita"):
                stato["a_partita"] = True                              # è B, al ricontrollo: prima tocca ad A
                stato["b_fermo"] = (a, k)
                with mock.patch.object(C, "carica", side_effect=carica_di_a):
                    ra = self.esegui(scheda, rapporto=self.d / "rA.txt")
                self.assertEqual((ra["esito_tecnico"], ra["esito"]), ("completata", "promossa"))   # A finisce
                raise stato["errore_b"] if stato["errore_b"] else AssertionError("B non è stata fermata")
            return vero_autorizza(*a, **k)
        with mock.patch.object(RV, "autorizza", side_effect=autorizza):
            with self.assertRaisesRegex(ValueError, "verifica già autorizzata"):
                self.esegui(scheda, rapporto=self.d / "rB.txt")
        self.assertFalse((self.d / "rB.txt").exists())
        # B: sviluppo; A: sviluppo (S già registrata, non ripetuta) e la sola lettura della finestra
        self.controlla_un_solo_vincitore(["sviluppo", "sviluppo", "verifica"])

    def test_stessa_chiave_la_seconda_arriva_dopo_l_esito_della_prima(self):
        self.senza_esclusiva()
        scheda = self.prepara()
        vero = RV.autorizza
        stato = {"fatta": False}

        def autorizza(*a, **k):
            if not stato["fatta"]:                                   # B è al ricontrollo: prima A corre per intero
                stato["fatta"] = True
                ra = self.esegui(scheda, rapporto=self.d / "rA.txt")
                self.assertEqual((ra["esito_tecnico"], ra["esito"]), ("completata", "promossa"))
            return vero(*a, **k)
        with mock.patch.object(RV, "autorizza", side_effect=autorizza):
            with self.assertRaisesRegex(ValueError, "verifica già autorizzata"):
                self.esegui(scheda, rapporto=self.d / "rB.txt")
        self.assertFalse((self.d / "rB.txt").exists())
        self.controlla_un_solo_vincitore(["sviluppo", "sviluppo", "verifica"])

    # #154, residuo (DGS-26 Q2, D-62): esclusiva di lettura della riserva, un blocco del sistema operativo tenuto
    # dall'inizio dell'esecuzione fino all'esito durevole e al rapporto; rilasciato dal sistema se il processo muore
    def test_esclusiva_il_secondo_parte_mentre_il_primo_legge(self):
        scheda = self.prepara()
        vero = C.carica.side_effect
        stato = {"fatta": False}

        def carica(*a, **k):
            if a[4] == "verifica" and not stato["fatta"]:          # A è autorizzata e legge: B parte da zero
                stato["fatta"] = True
                prima = (self.riserva.read_bytes(), self.registro.read_bytes(), list(self.chiamate))
                with self.assertRaisesRegex(ValueError, "verifica in corso in un altro processo"):
                    self.esegui(scheda, rapporto=self.d / "rB.txt")
                self.assertEqual((self.riserva.read_bytes(), self.registro.read_bytes(), self.chiamate), prima)
            return vero(*a, **k)
        with mock.patch.object(C, "carica", side_effect=carica):
            r = self.esegui(scheda, rapporto=self.d / "rA.txt")
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        self.assertFalse((self.d / "rB.txt").exists())
        self.assertEqual(self.chiamate, ["sviluppo", "verifica"])           # B: nessuna lettura, nemmeno di sviluppo
        eventi = json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]
        self.assertEqual([e["tipo"] for e in eventi], ["prenotazione", "autorizzazione", "esito"])

    def test_esclusiva_tenuta_da_un_altro_processo_poi_rilasciata_alla_sua_morte(self):
        scheda = self.prepara()
        pr = tieni_esclusiva(self.riserva)
        try:
            prima = self.riserva.read_bytes()
            with self.assertRaisesRegex(ValueError, "verifica in corso in un altro processo"):
                self.esegui(scheda)
            self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))
            self.assertFalse((self.d / "rapporto_P1.txt").exists())
        finally:
            pr.kill()                                                       # morte del titolare, senza rilascio
            pr.wait()
        r = self.esegui(scheda)                                             # il sistema ha liberato l'esclusiva
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))

    def test_ripresa_dopo_la_caduta_del_primo_durante_la_lettura(self):
        scheda = self.prepara()
        vero = C.carica.side_effect
        interrotte = []

        def cade(*a, **k):
            if a[4] == "verifica":
                interrotte.append("verifica")
                raise RuntimeError("caduta durante la lettura")
            return vero(*a, **k)
        with mock.patch.object(C, "carica", side_effect=cade):
            with self.assertRaisesRegex(RuntimeError, "caduta"):
                self.esegui(scheda)
        r = self.esegui(scheda)                                             # successore: stessa autorizzazione
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        # A: sviluppo e una lettura della finestra interrotta; B (ripresa): sviluppo di nuovo e la lettura completa
        self.assertEqual((interrotte, self.chiamate), (["verifica"], ["sviluppo", "sviluppo", "verifica"]))
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])
        eventi = json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]
        self.assertEqual([e["tipo"] for e in eventi], ["prenotazione", "autorizzazione", "esito"])   # uniche

    def test_file_difforme_dopo_l_autorizzazione(self):
        scheda = self.prepara()
        bersaglio = self.cache / "XAUUSD_ASK" / f"{(INIZIO + timedelta(days=10)).isoformat()}.bi5"
        originale = bersaglio.read_bytes()
        vero = C.carica.side_effect

        def sostituisce_poi_carica(*a, **k):
            if a[4] == "verifica":
                bersaglio.write_bytes(originale + b"\x00")
            return vero(*a, **k)
        try:
            with mock.patch.object(C, "carica", side_effect=sostituisce_poi_carica):
                r = self.esegui(scheda)
        finally:
            bersaglio.write_bytes(originale)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("file difforme", "non decidibile"))
        s = RV.stato(self.riserva)
        self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "non decidibile")])
        self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)  # il consumo resta
        rec = RV.record_esito(self.riserva, "P1")
        self.assertIn("byte diversi dal manifesto", rec["causa"])
        self.assertIn("file difforme", Path(r["rapporto"]).read_text(encoding="utf-8"))


class TestDatiIndispensabiliNelContratto(unittest.TestCase):
    """D-62, D-63 (#109): la scheda dichiara la regola dei dati indispensabili; il codice rifiuta una scheda che dichiari
    altro da ciò che applica (DGS-26 Q4)."""

    def scrivi(self, c):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        f = Path(d.name) / "s.md"
        f.write_text(testo_scheda(c), encoding="utf-8")
        return f

    def test_regola_dichiarata_accettata(self):
        self.assertEqual(EV.leggi_contratto(self.scrivi(contratto("H-X")))["dati_indispensabili"], DATI_INDISPENSABILI)

    def test_campo_mancante(self):
        c = contratto("H-X")
        del c["dati_indispensabili"]
        with self.assertRaisesRegex(EV.SchedaNonConforme, "campi diversi"):
            EV.leggi_contratto(self.scrivi(c))

    def test_regola_diversa_da_quella_del_codice(self):
        import copy
        for chiave, valore in (("regola", "S"), ("tolleranza_minuti", 1), ("sessione", ["08:00", "16:30"]),
                               ("lati", ["BID"]), ("fuso", "UTC"), ("storia", {"lacune_prima_delle": "08:45",
                                                                              "sedute": 19}),
                               ("barre", "orario alla fine del minuto"), ("versione_regole", 1),
                               ("storia", DATI_INDISPENSABILI_V1["storia"]),           # D-72: storia della versione 1
                               ("storia", dict(DATI_INDISPENSABILI["storia"], finestra_dello_spread=["08:30", "16:30"])),
                               ("storia", dict(DATI_INDISPENSABILI["storia"], osservazioni_certe=19))):
            with self.subTest(campo=chiave, valore=valore):
                di = copy.deepcopy(DATI_INDISPENSABILI)
                di[chiave] = valore
                with self.assertRaisesRegex(EV.SchedaNonConforme, "dati indispensabili"):
                    EV.leggi_contratto(self.scrivi(contratto("H-X", dati_indispensabili=di)))

    def test_regola_incoerente_con_il_simulatore(self):
        # la scheda dichiara la regola giusta, ma la variante legge altro: storia di 19 sedute, uscita o ultimo segnale
        # fuori dalla sessione dichiarata. Il fuso effettivo non si controlla qui ma con `controlla_fuso` (#146 a):
        # le prove del fuso alterato devono arrivare a quel controllo
        from dataclasses import replace
        from datetime import time
        vt = EV.VARIANTI["V-T"]
        for nome, var in (("storia", replace(vt, sessioni_rif=19)),
                          ("uscita", replace(vt, fine_sessione=time(16, 45))),
                          ("ultimo segnale", replace(vt, ultimo_segnale=time(7, 45)))):
            with self.subTest(caso=nome), mock.patch.dict(EV.VARIANTI, {"V-T": var}):
                with self.assertRaisesRegex(EV.SchedaNonConforme, "incoerenti con il simulatore"):
                    EV.leggi_contratto(self.scrivi(contratto("H-X")))
        with mock.patch.object(EV, "CONFINE_STORIA", time(8, 30)):
            with self.assertRaisesRegex(EV.SchedaNonConforme, "incoerenti con il simulatore"):
                EV.leggi_contratto(self.scrivi(contratto("H-X")))
        # D-72: la finestra dello spread dichiarata è quella che il simulatore usa (inizio e fine)
        for nome, ora in (("INIZIO_SPREAD", time(8, 31)), ("INIZIO_SPREAD", time(8, 0)), ("FINE_SPREAD", time(16, 30))):
            with self.subTest(costante=nome, ora=ora), mock.patch.object(EV.O, nome, ora, create=True):
                with self.assertRaisesRegex(EV.SchedaNonConforme, "incoerenti con il simulatore"):
                    EV.leggi_contratto(self.scrivi(contratto("H-X")))

    def test_scheda_della_versione_1_rifiutata(self):
        # D-72: il codice applica le regole della versione 2; una scheda che dichiara la versione 1 (quella del giro 1,
        # accettata da `f72acf6`) si rifiuta. Prima del 14/12 il codice nuovo la accettava
        with self.assertRaisesRegex(EV.SchedaNonConforme, r"^contratto H-003 non valido: dati indispensabili diversi "
                                                          r"dalla regola applicata dal codice \(D-63\)$"):
            EV.leggi_contratto(self.scrivi(contratto("H-X", dati_indispensabili=DATI_INDISPENSABILI_V1)))

    def test_finestra_dichiarata_uguale_a_quella_del_simulatore(self):
        # D-72: oracolo scritto a mano, non preso dal codice: il simulatore cerca lo spread in [08:30, 16:45)
        from datetime import time
        self.assertEqual((EV.O.INIZIO_SPREAD, EV.O.FINE_SPREAD), (time(8, 30), time(16, 45)))
        self.assertEqual(EV.DATI_INDISPENSABILI, DATI_INDISPENSABILI)


class TestConfineDelloStorico(unittest.TestCase):
    """#156, D-64 (1), DGS-27: lo spread dello storico viene dal primo minuto eseguibile dalle 08:30, senza limite
    superiore. Una lacuna che tocca un minuto fino a quello tocca lo storico, anche se è dalle 08:45: la seduta e le 20
    successive diventano non valutabili. Se la seduta non ha minuti eseguibili dalle 08:30, ogni lacuna tocca lo storico.
    Prima: una lacuna alle 08:45 con 08:30–08:44 fermi su entrambi i lati rendeva non valutabile solo la sua seduta e
    cambiava 20 mediane dello storico delle successive (sonda del 02/12)."""

    def dati(self, sedute, k, fermi_dalle_0830=0, togli=(), tutti_non_eseguibili=False):
        from datetime import datetime, time as ora_, timezone
        bid, ask, registrati = {}, {}, {"BID": {}, "ASK": {}}
        for i, g in enumerate(sedute):
            mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
            fermi = {M.O._utc(g, ora_(8, 30 + m)) for m in range(fermi_dalle_0830)} if g == k else set()
            via = {(lato, M.O._utc(g, ora_(*map(int, hhmm.split(":"))))) for lato, hhmm in togli} if g == k else set()
            dalle_0830 = M.O._utc(g, ora_(8, 30))
            regs = {"BID": set(), "ASK": set()}
            for s, o, c, lo, hi, _v in M._minuti(g, True):
                t = mezz + timedelta(seconds=s)
                for lato, d, sp in (("BID", bid, 0), ("ASK", ask, M.SPREAD)):
                    if (lato, t) in via:
                        continue                                          # record mancante
                    regs[lato].add(s)
                    if t in fermi:
                        continue                                          # senza scambi su entrambi i lati
                    if g == k and tutti_non_eseguibili and lato == "ASK" and t >= dalle_0830:
                        sp = -M.SPREAD                                    # ASK sotto il BID: mai eseguibile
                    d[t] = tuple((x + sp) / 1000 for x in (o, hi, lo, c))
            for lato in regs:
                registrati[lato][g] = frozenset(regs[lato])
        return bid, ask, registrati

    def setUp(self):
        self.sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        self.k = self.sedute[30]

    def esito(self, **kw):
        bid, ask, reg = self.dati(self.sedute, self.k, **kw)
        lac = EV.lacune_nei_dati(bid, ask, self.sedute, reg)
        return lac, EV.non_valutabili(lac, self.sedute, self.sedute, 20)

    def test_156_lacuna_nel_minuto_dello_spread_dopo_le_0845(self):
        lac, nv = self.esito(fermi_dalle_0830=15, togli=[("ASK", "08:45")])
        self.assertEqual(nv, self.sedute[30:51])                                # la seduta e le 20 successive
        self.assertEqual([(x["prima_delle_0845"], x["tocca_lo_storico"]) for x in lac], [(False, True)])

    def test_156_lacuna_dopo_il_minuto_dello_spread_solo_la_seduta(self):
        lac, nv = self.esito(fermi_dalle_0830=15, togli=[("ASK", "08:46")])    # lo spread viene dalle 08:45
        self.assertEqual([(x["prima_delle_0845"], x["tocca_lo_storico"]) for x in lac], [(False, False)])
        self.assertEqual(nv, [self.k])

    def test_156_controllo_seduta_normale_lacuna_alle_0845_solo_la_seduta(self):
        lac, nv = self.esito(togli=[("BID", "08:45")])                          # lo spread viene dalle 08:30
        self.assertEqual([x["tocca_lo_storico"] for x in lac], [False])
        self.assertEqual(nv, [self.k])

    def test_156_nessun_minuto_eseguibile_dalle_0830_ogni_lacuna_tocca_lo_storico(self):
        lac, nv = self.esito(togli=[("BID", "15:00")], tutti_non_eseguibili=True)
        self.assertEqual(nv, self.sedute[30:51])
        self.assertEqual([x["tocca_lo_storico"] for x in lac], [True])


class TestDipendenzaDelloStorico(unittest.TestCase):
    """DGS-26 Q4 e D-62: la propagazione corta (solo la seduta) per le lacune dalle 08:45 in poi richiede la prova che
    il calcolo effettivo delle sedute successive non usa quei minuti. Lo storico di `orb_londra.prepara` è fatto di
    mediane (range BID 08:00–08:30, spread del primo minuto eseguibile dalle 08:30): si registrano gli INGRESSI di ogni
    mediana calcolata. Range diversi per ogni seduta, così che un cambio dello storico si veda nei valori."""

    def dati(self, sedute, togli=()):
        """BID e ASK al minuto, come dal caricatore; `togli`: (lato, seduta, «hh:mm») da non mettere."""
        from datetime import datetime, time as ora_, timezone
        bid, ask = {}, {}
        via = set()
        for lato, g, hhmm in togli:
            h, m = map(int, hhmm.split(":"))
            via.add((lato, M.O._utc(g, ora_(h, m))))
        for i, g in enumerate(sedute):
            mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
            w = 2_000 + 15 * i                                            # range di 4,0 … 5,8 USD
            dieci = M.O._utc(g, ora_(10, 0))
            for s, o, c, lo, hi, _v in M._minuti(g, i % 3 != 0):
                if lo == M.P - 2_500:                                     # minuto del range: ampiezza propria
                    lo, hi = M.P - w, M.P + w
                t = mezzanotte + timedelta(seconds=s)
                if t == dieci:                                            # un valore proprio: se lo storico usasse
                    hi = M.P + 20_000                                     # questo minuto, toglierlo si vedrebbe
                for lato, d, sp in (("BID", bid, 0), ("ASK", ask, M.SPREAD)):
                    if (lato, t) not in via:
                        d[t] = tuple((x + sp) / 1000 for x in (o, hi, lo, c))
        return bid, ask

    def calcolo(self, bid, ask):
        """(giorni, trade, ingressi di ogni mediana dello storico)."""
        import statistics
        par = EV.VARIANTI["V-T"]
        with mock.patch.object(EV.O, "median", wraps=statistics.median) as med:
            giorni = EV.O.prepara(bid, ask, par)
        ingressi = [tuple(c.args[0]) for c in med.call_args_list]
        return ([(x.data, x.a, x.ra_alto, x.ra_basso, x.valido, x.motivo, x.lato) for x in giorni],
                [(x["data"], x["r"]) for x in EV.O.trade(giorni, par)], ingressi)

    def setUp(self):
        self.sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        self.k = self.sedute[30]
        self.base = self.calcolo(*self.dati(self.sedute))
        self.assertTrue(self.base[2])                                     # lo storico è davvero calcolato

    def test_lacuna_dalle_0845_non_tocca_lo_storico_ne_le_sedute_successive(self):
        g0, t0, m0 = self.base
        for lato in ("BID", "ASK"):
            with self.subTest(lato=lato):
                g1, t1, m1 = self.calcolo(*self.dati(self.sedute, [(lato, self.k, "10:00"), (lato, self.k, "08:45")]))
                self.assertEqual(m1, m0)                                  # stesse mediane, con gli stessi ingressi
                self.assertEqual([x for x in g1 if x[0] > self.k], [x for x in g0 if x[0] > self.k])
                self.assertEqual([x for x in t1 if x[0] > self.k], [x for x in t0 if x[0] > self.k])

    def test_lacuna_nel_range_cambia_lo_storico_delle_successive(self):
        g0, _, m0 = self.base
        range_bid = [("BID", self.k, f"08:{m:02d}") for m in range(30)]
        g1, _, m1 = self.calcolo(*self.dati(self.sedute, range_bid))
        self.assertIn(self.k, [x[0] for x in g0])
        self.assertNotIn(self.k, [x[0] for x in g1])                      # la seduta esce dallo storico
        self.assertNotEqual(m1, m0)                                       # e le mediane delle successive cambiano


class TestFinestraDelloSpread159(unittest.TestCase):
    """#159 (G1-02), D-71 (2), `piano/REGOLE-V2-GIRO1.md` §2: lo spread dello storico viene solo da un minuto eseguibile
    in [08:30, 16:45) ora di Londra (minuti etichettati all'inizio: primo 08:30, ultimo 16:44). Senza spread valido in
    sessione la seduta non è valutabile («spread indisponibile») e la dipendenza dello storico è incerta. Prima: il
    minuto non aveva limite superiore (sonda C-02: spread preso alle 16:46, 2,00 invece di 0,30)."""

    @staticmethod
    def quote(g, orari, eseguibili=True):
        """BID e ASK costruiti a mano ai minuti `orari` («hh:mm» di Londra); ASK sotto il BID se non eseguibili."""
        from datetime import time as ora_
        bid, ask = {}, {}
        for hhmm in orari:
            t = M.O._utc(g, ora_(*map(int, hhmm.split(":"))))
            bid[t] = (1.0, 1.0, 1.0, 1.0)
            ask[t] = (1.3, 1.3, 1.3, 1.3) if eseguibili else (0.7, 0.7, 0.7, 0.7)
        return bid, ask

    def minuto(self, g, orari):
        bid, ask = self.quote(g, orari)
        t = M.O.minuto_dello_spread(g, sorted(bid), bid, ask)
        return None if t is None else t.astimezone(M.O.LONDRA).strftime("%H:%M")

    def test_confini_in_inverno_e_in_estate(self):
        for g in (date(2011, 1, 12), date(2011, 7, 13)):                  # Londra = UTC; Londra = UTC+1
            with self.subTest(g=g):
                self.assertEqual(self.minuto(g, ["08:29", "16:45", "16:46"]), None)
                self.assertEqual(self.minuto(g, ["08:29", "16:44", "16:46"]), "16:44")
                self.assertEqual(self.minuto(g, ["08:30", "16:46"]), "08:30")
                self.assertEqual(self.minuto(g, ["08:29"]), None)

    def dati_senza_spread_in_sessione(self, fuori=None):
        """Storico di TestDipendenzaDelloStorico; nella seduta k ogni minuto dalle 08:30 alle 16:44 ha l'ASK sotto il
        BID. `fuori`: spread (in unità della serie) dei minuti eseguibili aggiunti alle 16:45 e 16:46, o None."""
        from datetime import datetime, time as ora_, timezone
        sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        k = sedute[30]
        bid, ask = TestDipendenzaDelloStorico.dati(self, sedute)
        dalle, fino = M.O._utc(k, ora_(8, 30)), M.O._utc(k, ora_(16, 45))
        for t in [t for t in bid if dalle <= t < fino]:
            ask[t] = tuple(x - 0.001 for x in bid[t])
        if fuori is not None:
            for m in (45, 46):
                t = M.O._utc(k, ora_(16, m))
                bid[t] = (M.P / 1000,) * 4
                ask[t] = (M.P / 1000 + fuori,) * 4
        registrati = {"BID": {}, "ASK": {}}
        for lato, d in (("BID", bid), ("ASK", ask)):
            for g in sedute:
                a, b = EV._secondi(g, EV.C.SESSIONE[0]), EV._secondi(g, EV.C.SESSIONE[1])
                mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
                registrati[lato][g] = frozenset(int((t - mezz).total_seconds()) for t in d
                                                if t.date() == g and a <= int((t - mezz).total_seconds()) < b)
        return sedute, k, bid, ask, registrati

    def test_senza_spread_in_sessione_seduta_non_valutabile(self):
        sedute, k, bid, ask, reg = self.dati_senza_spread_in_sessione(fuori=0.002)
        lac = EV.lacune_nei_dati(bid, ask, sedute, reg)
        self.assertEqual([(x["giorno"], x["causa"], x["tocca_lo_storico"]) for x in lac],
                         [(k.isoformat(), "spread indisponibile", True)])
        self.assertEqual(EV.non_valutabili(lac, sedute, sedute, 20), sedute[30:51])

    def test_controllo_seduta_integra_nessuna_lacuna(self):
        sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        bid, ask = TestDipendenzaDelloStorico.dati(self, sedute)
        reg = {lato: {g: frozenset(s for s, *_ in M._minuti(g, True)) for g in sedute} for lato in ("BID", "ASK")}
        self.assertEqual(EV.lacune_nei_dati(bid, ask, sedute, reg), [])

    def test_quotazioni_fuori_sessione_non_cambiano_lo_storico(self):
        base = TestDipendenzaDelloStorico.calcolo(self, *self.dati_senza_spread_in_sessione()[2:4])
        for fuori in (0.0003, 0.002):                                     # 0,30 e 2,00 USD
            with self.subTest(fuori=fuori):
                altro = TestDipendenzaDelloStorico.calcolo(self, *self.dati_senza_spread_in_sessione(fuori)[2:4])
                self.assertEqual(altro[2], base[2])                       # stesse mediane, stessi ingressi
                self.assertEqual(altro[0], base[0])
                self.assertEqual(altro[1], base[1])

    def test_dati_successivi_alla_decisione_non_cambiano_la_decisione(self):
        """Lo spread di una seduta entra solo nello storico delle successive: cambiare i minuti dalle 09:00 della
        seduta k non cambia la decisione di k (controllo positivo: gia' vero prima della correzione)."""
        from datetime import time as ora_
        sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        k = sedute[30]
        bid, ask = TestDipendenzaDelloStorico.dati(self, sedute)
        g0 = TestDipendenzaDelloStorico.calcolo(self, bid, ask)[0]
        dalle = M.O._utc(k, ora_(9, 0))
        for t in [t for t in ask if t.date() == k and t >= dalle]:
            ask[t] = tuple(x + 0.003 for x in ask[t])
        g1 = TestDipendenzaDelloStorico.calcolo(self, bid, ask)[0]
        self.assertEqual([x for x in g1 if x[0] == k][:1], [x for x in g0 if x[0] == k][:1])


class TestStoricoIncerto158(unittest.TestCase):
    """#158 (G1-01), D-71 (1), `piano/REGOLE-V2-GIRO1.md` §1: lo storico di una seduta sono le ultime 20 sedute AMMESSE
    (feriali, non escluse, almeno 24 dei 30 minuti BID del range). Una lacuna che tocca lo storico rende non valutabili
    la sua seduta e le successive finché, prima della seduta da valutare, non ci sono 20 osservazioni successive
    certamente ammesse e integre: una seduta esclusa con certezza non conta, una seduta con un'altra lacuna che tocca lo
    storico (ammissione o valori incerti) non conta. Le dipendenze si contano sui dati propri di ogni seduta: una seduta
    colpita solo per lo storico ricevuto è un'osservazione certa (niente catena). Prima: sempre la seduta e le 20 date
    successive del calendario, anche se fra esse c'erano sedute saltate. Gli indici attesi sono contati a mano."""

    def setUp(self):
        self.tutte = EV.sedute(date(2011, 1, 3), date(2011, 6, 30))
        self.assertGreater(len(self.tutte), 100)

    def lac(self, i, tocca=True):
        return {"giorno": self.tutte[i].isoformat(), "lato": "BID", "causa": "record mancante",
                "prima_delle_0845": tocca, "tocca_lo_storico": tocca}

    def nv(self, lacune, fuori=(), verifica=None):
        """Indici delle non valutabili; `fuori`: indici delle sedute escluse con certezza dallo storico."""
        ammesse = {g for j, g in enumerate(self.tutte) if j not in fuori}
        out = EV.non_valutabili(lacune, self.tutte, self.tutte if verifica is None else verifica, 20, ammesse)
        return [self.tutte.index(g) for g in out]

    def test_19_20_21_osservazioni_intermedie_valide(self):
        # lacuna nella 10, nessuna esclusione: la 30 ne ha 19 (11…29), la 31 ne ha 20 ed è recuperata (niente catena)
        self.assertEqual(self.nv([self.lac(10)]), list(range(10, 31)))
        # la 15 esclusa con certezza: la 31 ha 20 date intermedie ma 19 valide, la 32 ne ha 20, la 33 ne ha 21
        self.assertEqual(self.nv([self.lac(10)], fuori={15}), list(range(10, 32)))
        self.assertEqual(self.nv([self.lac(10)], fuori={15, 16}), list(range(10, 33)))

    def test_esclusione_prima_della_lacuna_o_dopo_il_recupero_non_conta(self):
        self.assertEqual(self.nv([self.lac(10)], fuori={8, 31}), list(range(10, 31)))

    def test_lacune_sovrapposte_seduta_incerta_non_conta(self):
        self.assertEqual(self.nv([self.lac(10), self.lac(12)]), list(range(10, 33)))
        self.assertEqual(self.nv([self.lac(12), self.lac(10)]), list(range(10, 33)))      # l'ordine non conta

    def test_lacuna_che_non_tocca_lo_storico_e_osservazione_certa(self):
        self.assertEqual(self.nv([self.lac(10), self.lac(12, tocca=False)]), list(range(10, 31)))
        self.assertEqual(self.nv([self.lac(50, tocca=False)], fuori={50}), [50])

    def test_data_accessoria_e_bordo_della_finestra(self):
        verifica = self.tutte[25:]
        self.assertEqual(self.nv([self.lac(20)], fuori={22}, verifica=verifica), list(range(25, 42)))
        n = len(self.tutte)
        self.assertEqual(self.nv([self.lac(n - 3)], fuori={n - 1}), [n - 3, n - 2, n - 1])

    def test_senza_elenco_delle_ammesse_tutte_contano(self):
        lac = [self.lac(10)]
        self.assertEqual(EV.non_valutabili(lac, self.tutte, self.tutte, 20), self.tutte[10:31])

    @staticmethod
    def minuti(g, n, extra=("07:59", "08:30", "10:00")):
        """`n` minuti BID del range dalle 08:00, più minuti fuori dal range che non devono contare."""
        from datetime import time as ora_
        inizio = M.O._utc(g, ora_(8, 0))
        return [inizio + timedelta(minutes=m) for m in range(n)] + \
            [M.O._utc(g, ora_(*map(int, x.split(":")))) for x in extra]

    def test_confine_23_24_minuti_del_range(self):
        par, g = EV.VARIANTI["V-T"], self.tutte[10]
        self.assertEqual([M.O.ammessa_allo_storico(g, self.minuti(g, n), par) for n in (23, 24, 30)],
                         [False, True, True])
        self.assertFalse(M.O.ammessa_allo_storico(date(2011, 1, 8), self.minuti(date(2011, 1, 8), 30), par))  # sabato
        self.assertFalse(M.O.ammessa_allo_storico(date(2011, 4, 22), self.minuti(date(2011, 4, 22), 30), par))  # festivo

    def test_ammesse_dell_esecutore_sono_quelle_di_prepara(self):
        from datetime import time as ora_
        par = EV.VARIANTI["V-T"]
        giorni = [date(2011, 1, 6), date(2011, 1, 7), date(2011, 1, 8), date(2011, 1, 10), date(2011, 4, 22)]
        bid, ask = {}, {}
        for g, n in zip(giorni, (23, 24, 30, 30, 30)):
            for t in self.minuti(g, n) + [M.O._utc(g, ora_(23, 30))]:          # 23:30 di Londra: stessa data
                bid[t], ask[t] = (1.0, 1.2, 0.9, 1.0), (1.3, 1.5, 1.2, 1.3)
        ammesse = EV.ammesse_allo_storico(bid, EV.sedute(giorni[0], giorni[-1]), par)
        self.assertEqual(ammesse, {date(2011, 1, 7), date(2011, 1, 10)})
        self.assertEqual({x.data for x in M.O.prepara(bid, ask, par)}, ammesse)

    def storici(self, bid, ask):
        """Per ogni seduta con lo storico pieno, i range che `prepara` mette nella sua mediana; e il range di ognuna."""
        import statistics
        par = EV.VARIANTI["V-T"]
        with mock.patch.object(EV.O, "median", wraps=statistics.median) as med:
            giorni = EV.O.prepara(bid, ask, par)
        range_ = [tuple(c.args[0]) for c in med.call_args_list if min(c.args[0]) > 1]      # gli spread sono 0,3
        con_storia = [x.data for x in giorni if x.motivo != "meno di 20 sessioni precedenti"]
        self.assertEqual(len(range_), len(con_storia))
        return dict(zip(con_storia, range_)), {x.data: x.a for x in giorni}

    def test_storico_effettivo_e_primo_giorno_recuperato(self):
        # riferimento: lo storico che `prepara` usa davvero nei due mondi possibili del dato incerto
        sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        k, x = sedute[25], sedute[30]
        sei = [f"08:{m:02d}" for m in range(1, 7)]

        def fermi(g, minuti):                                  # senza scambi su entrambi i lati: non è una lacuna
            return [(lato, g, m) for m in minuti for lato in ("BID", "ASK")]
        certa = fermi(x, sei + ["08:20"])                                       # 23 minuti: esclusa con certezza
        osservati = TestDipendenzaDelloStorico.dati(self, sedute, certa + fermi(k, sei) + [("BID", k, "08:10")])
        con = TestDipendenzaDelloStorico.dati(self, sedute, certa + fermi(k, sei))             # 24 minuti: ammessa
        senza = TestDipendenzaDelloStorico.dati(self, sedute, certa + fermi(k, sei + ["08:10"]))   # 23: esclusa
        ammesse = EV.ammesse_allo_storico(osservati[0], sedute, EV.VARIANTI["V-T"])
        self.assertEqual(sorted(set(sedute) - ammesse), [k, x])
        lacune = [{"giorno": k.isoformat(), "lato": "BID", "causa": "record mancante", "prima_delle_0845": True,
                   "tocca_lo_storico": True}]
        nv = EV.non_valutabili(lacune, sedute, sedute, 20, ammesse)
        self.assertEqual(nv, sedute[25:47])                   # a mano: 26…29 e 31…46 sono le 20 osservazioni certe
        (st_con, a_con), (st_senza, _), (st_oss, _) = self.storici(*con), self.storici(*senza), self.storici(*osservati)
        ultima, prima = sedute[46], sedute[47]

        def storico(date_):                                    # i range delle sedute, nell'ordine
            return tuple(a_con[g] for g in date_)
        # la 46, contata a mano: con il dato ha ancora k nello storico; senza, lo storico arretra fino alla 24 (22 date
        # prima). Il dato incerto la cambia, quindi va esclusa
        self.assertEqual(st_con[ultima], storico(sedute[25:30] + sedute[31:46]))
        self.assertEqual(st_senza[ultima], storico(sedute[24:25] + sedute[26:30] + sedute[31:46]))
        self.assertEqual(st_oss[ultima], st_senza[ultima])     # i dati letti sono il mondo «senza»
        # la 47 è la prima recuperata: lo stesso storico, contato a mano, nei due mondi
        self.assertEqual(st_con[prima], storico(sedute[26:30] + sedute[31:47]))
        self.assertEqual(st_senza[prima], st_con[prima])
        fuori = [g for g in sedute if g in st_con and g not in nv]
        self.assertEqual(len(fuori), 18)                       # 20…24 e 47…59
        for g in fuori:                                        # fuori dalle non valutabili lo storico è certo
            self.assertEqual((st_con[g], st_senza[g]), (st_oss[g], st_oss[g]))


class TestCostanti(unittest.TestCase):
    def test_ancora_accesa_nel_codice(self):                           # mutante EV23: solo i test la spengono
        self.assertIs(EV.ANCORA_GIT, True)
        self.assertIs(EV.CONTROLLO_AMBIENTE, True)                      # PIANO-D51 §3.3
        self.assertEqual((EV.REL_REGISTRO_PROVE, EV.REL_RISERVA),
                         ("brain/laboratorio/registro_prove.json", "brain/laboratorio/registro_riserva.json"))


class TestAncoraEStoria(Percorso):
    """PIANO-D51 §3.1 (protezioni #86, #125, R14-03 della vecchia verifica, portate nel percorso ordinario): registri
    canonici, ancorati alla versione su GitHub, con la storia completa; una prenotazione consumata in un'altra
    versione del registro della riserva non si riusa; N non scende. Repository git temporaneo con un remoto finto."""

    def setUp(self):
        import subprocess
        super().setUp()
        self.sp = subprocess
        remoto, self.repo = self.d / "remoto.git", self.d / "repo"
        subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True)
        subprocess.run(["git", "clone", "-q", str(remoto), str(self.repo)], check=True, capture_output=True)
        self.g = ["git", "-C", str(self.repo), "-c", "user.name=t", "-c", "user.email=t@invalid"]
        subprocess.run(self.g + ["checkout", "-q", "-b", "principale"], check=True)
        base = self.repo / "brain" / "laboratorio"
        base.mkdir(parents=True)
        self.registro = base / "registro_prove.json"
        self.riserva = base / "registro_riserva.json"
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        for nome, valore in (("RADICE", self.repo), ("ANCORA_GIT", True)):
            c = mock.patch.object(EV, nome, valore)
            c.start()
            self.addCleanup(c.stop)
        self.d_schede = self.repo

    def spingi(self, messaggio, ramo="principale"):
        self.sp.run(self.g + ["add", "-A"], check=True)
        self.sp.run(self.g + ["commit", "-q", "-m", messaggio], check=True)
        self.sp.run(self.g + ["push", "-q", "-u", "origin", ramo], check=True, capture_output=True)
        return self.sp.run(self.g + ["rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()

    def scheda_nel_repo(self, ipotesi="H-T127", id_="P1", inizio=LETTURA, fine=FINE):
        scheda = self.repo / f"{ipotesi}.md"
        scheda.write_text(testo_scheda(contratto(ipotesi)), encoding="utf-8")
        S.sigilla(self.registro, ipotesi, scheda, ["V-T"], ORA, codice=EV.impronte_codice())
        RV.prenota(self.riserva, id_, ipotesi, inizio, fine, S.impronta(scheda), ORA)
        return scheda

    def test_registro_della_riserva_non_canonico(self):
        scheda = self.scheda_nel_repo()
        self.spingi("sigillo e prenotazione")
        altro = self.repo / "riserva_bis.json"
        altro.write_bytes(self.riserva.read_bytes())
        with self.assertRaisesRegex(ValueError, "canonico"):
            EV.esegui(scheda, self.registro, altro, "P1", self.cache, self.cache_sv, self.d / "r.txt", ORA)
        self.assertEqual(self.chiamate, [])

    def test_riserva_non_committata(self):
        scheda = self.scheda_nel_repo()
        self.spingi("sigillo e prenotazione")
        RV.quarantena(self.riserva, date(2005, 1, 3), date(2005, 1, 3), "prova", ORA)   # modifica locale
        with self.assertRaisesRegex(ValueError, "committ"):
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])

    def test_prenotazione_consumata_in_un_altra_versione(self):
        scheda = self.scheda_nel_repo()
        prima = self.spingi("sigillo e prenotazione")
        RV.autorizza(self.riserva, "P1", 1, "h" * 64, ORA)                # consumata su principale
        self.spingi("autorizzata")
        self.sp.run(self.g + ["checkout", "-q", "-b", "rifaccio", prima], check=True)
        self.sp.run(self.g + ["push", "-q", "-u", "origin", "rifaccio"], check=True, capture_output=True)
        self.assertEqual(RV.prenotazione(self.riserva, "P1")["stato"], "prenotato")   # qui sembra libera
        with self.assertRaisesRegex(ValueError, "'P1' è già consumata in un'altra versione"):   # mutante EV26
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])

    def test_aperture_perse_rispetto_a_un_altra_versione(self):
        # un'ALTRA prenotazione consumata altrove: su questo ramo j è più basso, quindi la quota sarebbe sbagliata
        scheda = self.scheda_nel_repo()
        RV.prenota(self.riserva, "P2", "H-ALTRA", date(2015, 1, 5), date(2015, 3, 31), "d" * 64, ORA)
        prima = self.spingi("due prenotazioni")
        RV.autorizza(self.riserva, "P2", 1, "h" * 64, ORA)
        self.spingi("P2 autorizzata")
        self.sp.run(self.g + ["checkout", "-q", "-b", "rifaccio", prima], check=True)
        self.sp.run(self.g + ["push", "-q", "-u", "origin", "rifaccio"], check=True, capture_output=True)
        with self.assertRaisesRegex(ValueError, "j non scende"):
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])

    # #145 (R19-04 di Gemini): la stessa domanda non si verifica due volte usando un ramo divergente
    def test_verifica_registrata_in_un_altra_versione_del_registro_delle_prove(self):
        scheda = self.scheda_nel_repo()
        RV.prenota(self.riserva, "P2", "H-T127", B_INIZIO, B_FINE, S.impronta(scheda), ORA)   # finestra valida
        prima = self.spingi("sigillo e due prenotazioni")
        EV._registra_una_volta(self.registro, "H-T127", {"ruolo": "verifica", "variante": "V-T",
                                                          "impronta_impegno": "h" * 64, "prenotazione": "P1"}, ORA)
        self.spingi("verifica di P1 sul ramo principale")
        self.sp.run(self.g + ["checkout", "-q", "-b", "divergente", prima], check=True)
        self.sp.run(self.g + ["push", "-q", "-u", "origin", "divergente"], check=True, capture_output=True)
        with self.assertRaisesRegex(ValueError, "già eseguita"):
            self.esegui(scheda, "P2")
        self.assertEqual(self.chiamate, [])

    def test_testa_della_riserva_diversa_in_un_altra_versione(self):
        scheda = self.scheda_nel_repo()
        self.spingi("sigillo e prenotazione")
        dati = json.loads(self.riserva.read_text(encoding="utf-8"))
        dati["riserva"]["fine"] = "2023-09-30"                            # confini riscritti su questo ramo
        self.riserva.write_text(json.dumps(dati), encoding="utf-8")
        self.spingi("testa riscritta")
        with self.assertRaisesRegex(ValueError, "testa del registro della riserva"):
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])

    def test_date_consumate_in_un_altra_versione(self):
        scheda = self.scheda_nel_repo()
        RV.prenota(self.riserva, "PX", "H-ALTRA", date(2015, 1, 5), date(2015, 3, 31), "d" * 64, ORA)
        prima = self.spingi("sigillo e prenotazioni")
        RV.autorizza(self.riserva, "P1", 1, "h" * 64, ORA)               # P1 consuma le sue date sul principale
        self.spingi("P1 autorizzata")
        self.sp.run(self.g + ["checkout", "-q", "-b", "divergente", prima], check=True)
        RV.autorizza(self.riserva, "PX", 1, "e" * 64, ORA)               # j = 1 anche qui
        RV.rilascia(self.riserva, "P1", ORA, "prova", "rilascio su un ramo divergente")
        RV.prenota(self.riserva, "P2", "H-T127", LETTURA, FINE, S.impronta(scheda), ORA)   # stesse date di P1
        self.spingi("ramo divergente", ramo="divergente")
        with self.assertRaisesRegex(ValueError, "consumate in un'altra versione"):
            self.esegui(scheda, "P2")
        self.assertEqual(self.chiamate, [])

    def test_una_sola_data_consumata_in_un_altra_versione(self):
        # DGS-22 (#145, tabella d'accettazione): UNA sola data in comune con una prenotazione consumata altrove basta
        # al rifiuto, anche con un'altra prenotazione; con le date adiacenti (nessuna in comune) quella regola non scatta.
        # Prova aggiunta il 29/11 per la tabella: il comportamento c'era già (intersezione inclusiva)
        scheda = self.scheda_nel_repo()
        RV.prenota(self.riserva, "PX", "H-ALTRA", date(2015, 1, 5), date(2015, 3, 31), "d" * 64, ORA)
        prima = self.spingi("sigillo e prenotazioni")
        RV.autorizza(self.riserva, "P1", 1, "h" * 64, ORA)               # P1 consuma LETTURA..FINE sul principale
        self.spingi("P1 autorizzata")
        self.sp.run(self.g + ["checkout", "-q", "-b", "divergente", prima], check=True)
        RV.autorizza(self.riserva, "PX", 1, "e" * 64, ORA)
        RV.rilascia(self.riserva, "P1", ORA, "prova", "rilascio su un ramo divergente")
        RV.prenota(self.riserva, "P2", "H-T127", FINE, FINE, S.impronta(scheda), ORA)       # 1 giorno in comune con P1
        RV.prenota(self.riserva, "P3", "H-T127", FINE + timedelta(days=1), FINE + timedelta(days=41),
                   S.impronta(scheda), ORA)                                                     # adiacente: 0 giorni
        RV.prenota(self.riserva, "P4", "H-T127", LETTURA - timedelta(days=10), LETTURA, S.impronta(scheda), ORA)  # 1 giorno all'inizio
        self.spingi("ramo divergente", ramo="divergente")
        for id_ in ("P2", "P4"):
            with self.subTest(prenotazione=id_), self.assertRaisesRegex(ValueError, "consumate in un'altra versione"):
                self.esegui(scheda, id_)
        with self.assertRaises(ValueError) as altro:                     # controllo: fermato, ma non da quella regola
            self.esegui(scheda, "P3")
        self.assertNotIn("consumate in un'altra versione", str(altro.exception))
        self.assertEqual(self.chiamate, [])

    def test_n_non_scende(self):
        scheda = self.scheda_nel_repo()
        prima = self.spingi("sigillo e prenotazione")                     # N = 1
        S.sigilla(self.registro, "H-ALTRA", scheda, [f"X{k}" for k in range(8)], ORA)
        self.spingi("altre 8 prove")                                       # N = 9
        self.sp.run(self.g + ["checkout", "-q", "-b", "vecchio", prima], check=True)
        self.sp.run(self.g + ["push", "-q", "-u", "origin", "vecchio"], check=True, capture_output=True)
        self.assertEqual(V.contesto_prove(self.registro)["n_prove"], 1)
        self.assertEqual(EV.n_globale(self.registro, EV.RADICE)["n_prove"], 9)


class TestLanciatore(Percorso):
    """PIANO-D51 §3.3 (#61, #95 della vecchia verifica, portati nel percorso ordinario): il solo ingresso è il
    lanciatore `avvio.py verifica`, che controlla l'ambiente e il codice sigillato PRIMA di importare il progetto;
    l'esecutore, chiamato direttamente, si ferma; e ricontrolla l'ambiente prima di leggere i dati."""

    def test_senza_lanciatore_si_ferma(self):
        scheda = self.prepara()
        prima = self.riserva.read_bytes()
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(self.d / "r.txt"), "--ora", ORA]
        import contextlib
        import io
        errore = io.StringIO()
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), contextlib.redirect_stderr(errore), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main(argomenti)
        self.assertEqual(rc, 2)
        self.assertIn("avvio.py verifica", errore.getvalue())
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))

    def test_ambiente_ricontrollato_prima_di_leggere(self):
        scheda = self.prepara()
        visti = []

        def ambiente(codice):
            visti.append(codice)
            raise ValueError("ambiente non pulito (simulato)")
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(EV, "controlla_ambiente", ambiente):
            with self.assertRaisesRegex(ValueError, "ambiente non pulito"):
                self.esegui(scheda)
        self.assertEqual(visti, [EV.impronte_codice()])                  # con il codice sigillato
        self.assertEqual(self.chiamate, [])


class TestAvvioVerifica(unittest.TestCase):
    """Il lanciatore in una COPIA di `brain`, in un processo separato (come TestAvvioControllato di esegui_h002)."""

    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.dir = Path(self._t.name)
        shutil.copytree(repo_root / "brain", self.dir / "brain", ignore=shutil.ignore_patterns("__pycache__"))
        self.scheda = self.dir / "H-T127.md"
        self.scheda.write_text(testo_scheda(contratto("H-T127")), encoding="utf-8")

    def tearDown(self):
        self._t.cleanup()

    def sigilla(self, ipotesi="H-T127", codice=None):
        reg = self.dir / "brain/laboratorio/registro_prove.json"
        reg.write_text(json.dumps({"schema": S.SCHEMA, "prove": [], "esecuzioni": [], "sigilli": [
            {"ipotesi": ipotesi, "codice": EV.impronte_codice(self.dir) if codice is None else codice}]}),
            encoding="utf-8")

    def avvia(self, *argomenti):
        import os
        import subprocess
        return subprocess.run([sys.executable, "-I", "-S", "-B", "brain/laboratorio/esecuzione/avvio.py", "verifica",
                               *argomenti], cwd=str(self.dir), capture_output=True, text=True,
                              env=dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9"))

    def test_scheda_senza_contratto_ferma_prima_degli_import(self):
        self.sigilla()
        vecchia = self.dir / "vecchia.md"
        vecchia.write_text("# H-002\nnessun contratto\n", encoding="utf-8")
        r = self.avvia("--scheda", str(vecchia))
        self.assertEqual(r.returncode, 2)
        self.assertIn("FERMO prima di importare", r.stderr)
        self.assertIn("contratto", r.stderr)

    def test_codice_non_sigillato_per_quell_ipotesi(self):
        self.sigilla(ipotesi="H-ALTRA")
        r = self.avvia("--scheda", str(self.scheda))
        self.assertEqual(r.returncode, 2)
        self.assertIn("FERMO prima di importare", r.stderr)
        self.assertIn("H-T127", r.stderr)

    def test_codice_cambiato_dopo_il_sigillo(self):
        codice = EV.impronte_codice(self.dir)
        primo = sorted(codice)[0]
        self.sigilla(codice=dict(codice, **{primo: "0" * 64}))
        r = self.avvia("--scheda", str(self.scheda))
        self.assertEqual(r.returncode, 2)
        self.assertIn("diverso da quello sigillato", r.stderr)

    def test_il_lanciatore_e_nel_codice_sigillato(self):
        # #142 (prova positiva dal lanciatore, 23/11; protezione #95 non portata nel percorso nuovo): il lanciatore
        # è caricato in ogni verifica, quindi sta nel codice sigillato e si controlla prima degli import
        self.assertIn("brain/laboratorio/esecuzione/avvio.py", EV.impronte_codice(self.dir))

    def test_positivo_completo_dal_lanciatore(self):
        # #142, DGS-18 Q4: la corsa ORDINARIA intera, dal lanciatore isolato ai due registri canonici e al rapporto,
        # in un repository git con un remoto finto, con ancora e controllo dell'ambiente accesi come nel codice
        import os
        import subprocess
        remoto = Path(self._t.name + "-remoto.git")
        self.addCleanup(shutil.rmtree, remoto, True)
        g = ["git", "-C", str(self.dir), "-c", "user.name=t", "-c", "user.email=t@invalid"]
        subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True)
        subprocess.run(["git", "init", "-q", str(self.dir)], check=True)
        subprocess.run(g + ["checkout", "-q", "-b", "principale"], check=True)
        subprocess.run(g + ["remote", "add", "origin", str(remoto)], check=True)
        registro, riserva = self.dir / EV.REL_REGISTRO_PROVE, self.dir / EV.REL_RISERVA
        S.sigilla(registro, "H-T127", self.scheda, ["V-T"], ORA, codice=EV.impronte_codice(self.dir))
        RV.crea(riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        RV.prenota(riserva, "P1", "H-T127", LETTURA, FINE, S.impronta(self.scheda), ORA)
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "sigillo e prenotazione"], check=True)
        subprocess.run(g + ["push", "-q", "-u", "origin", "principale"], check=True, capture_output=True)
        rapporto = Path(self._t.name + "-rapporto.txt")
        self.addCleanup(lambda: rapporto.unlink() if rapporto.exists() else None)
        argomenti = ["--scheda", str(self.scheda), "--registro", EV.REL_REGISTRO_PROVE, "--riserva", EV.REL_RISERVA,
                     "--prenotazione", "P1", "--cache", str(CACHE["cache"]), "--cache-sviluppo", str(CACHE["sviluppo"]),
                     "--rapporto", str(rapporto), "--ora", ORA]
        r = self.avvia(*argomenti)
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        uscita = json.loads(r.stdout)
        self.assertEqual((uscita["esito_tecnico"], uscita["esito"]), ("completata", "promossa"))
        rec = RV.record_esito(riserva, "P1")
        self.assertEqual(rec["impronta_impegno"], uscita["impronta_impegno"])
        self.assertEqual(rapporto.read_bytes(), EV.rapporto_da_record(rec).encode("utf-8"))
        self.assertEqual([e["ruolo"] for e in S.leggi(registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])
        subprocess.run(g + ["add", "-A"], check=True)                      # il titolare pubblica i registri
        subprocess.run(g + ["commit", "-q", "-m", "esito P1"], check=True)
        subprocess.run(g + ["push", "-q"], check=True, capture_output=True)
        prima = riserva.read_bytes()
        r2 = self.avvia(*argomenti)                                       # ripresa identica: nessuna lettura
        self.assertEqual(r2.returncode, 0, r2.stderr[-600:])
        self.assertEqual(json.loads(r2.stdout)["esito_tecnico"], "rapporto rigenerato")
        self.assertEqual(riserva.read_bytes(), prima)

    def repository_git_con_prenotazione(self, fine=FINE):
        """Repository git di prova con remoto finto: sigillo e prenotazione P1 (da LETTURA a `fine`) già spinti."""
        import subprocess
        remoto = Path(self._t.name + "-remoto.git")
        self.addCleanup(shutil.rmtree, remoto, True)
        g = ["git", "-C", str(self.dir), "-c", "user.name=t", "-c", "user.email=t@invalid"]
        subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True)
        subprocess.run(["git", "init", "-q", str(self.dir)], check=True)
        subprocess.run(g + ["checkout", "-q", "-b", "principale"], check=True)
        subprocess.run(g + ["remote", "add", "origin", str(remoto)], check=True)
        registro, riserva = self.dir / EV.REL_REGISTRO_PROVE, self.dir / EV.REL_RISERVA
        S.sigilla(registro, "H-T127", self.scheda, ["V-T"], ORA, codice=EV.impronte_codice(self.dir))
        RV.crea(riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        RV.prenota(riserva, "P1", "H-T127", LETTURA, fine, S.impronta(self.scheda), ORA)
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "sigillo e prenotazione"], check=True)
        subprocess.run(g + ["push", "-q", "-u", "origin", "principale"], check=True, capture_output=True)
        return registro, riserva

    def test_ordine_diverso_e_forme_con_uguale_dal_lanciatore(self):
        # DGS-21, requisito 12 (tabella d'accettazione): stessi argomenti in un altro ordine, con le forme --x=valore
        # mescolate, dal processo vero: P, stesso esito. Prova aggiunta il 01/12 (il comportamento c'era già)
        registro, riserva = self.repository_git_con_prenotazione()
        rapporto = Path(self._t.name + "-rapporto-ordine.txt")
        self.addCleanup(lambda: rapporto.unlink() if rapporto.exists() else None)
        r = self.avvia(f"--ora={ORA}", "--rapporto", str(rapporto), f"--cache-sviluppo={CACHE['sviluppo']}",
                       "--cache", str(CACHE["cache"]), "--prenotazione=P1", "--riserva", EV.REL_RISERVA,
                       f"--registro={EV.REL_REGISTRO_PROVE}", "--scheda", str(self.scheda))
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        uscita = json.loads(r.stdout)
        self.assertEqual((uscita["esito_tecnico"], uscita["esito"]), ("completata", "promossa"))
        self.assertEqual(rapporto.read_bytes(), EV.rapporto_da_record(RV.record_esito(riserva, "P1")).encode("utf-8"))
        # DGS-26: confronto con l'invocazione CANONICA sugli stessi ingressi e sullo STESSO stato iniziale (02/12).
        # Si riporta il repository al commit spinto (registri come prima della corsa), si toglie ciò che la corsa ha
        # creato e si rilancia nell'ordine canonico: stesso record, stessa impronta dell'impegno, stessi byte del rapporto
        import subprocess
        permutato = (json.loads(r.stdout), RV.record_esito(riserva, "P1"), rapporto.read_bytes())
        subprocess.run(["git", "-C", str(self.dir), "reset", "-q", "--hard", "origin/principale"], check=True)
        subprocess.run(["git", "-C", str(self.dir), "clean", "-q", "-fdx"], check=True)
        rapporto.unlink()
        self.assertIsNone(RV.prenotazione(riserva, "P1")["autorizzazione"])       # davvero lo stato iniziale
        r2 = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r2.returncode, 0, r2.stderr[-600:])
        canonico = (json.loads(r2.stdout), RV.record_esito(riserva, "P1"), rapporto.read_bytes())
        self.assertEqual(canonico[0]["impronta_impegno"], permutato[0]["impronta_impegno"])
        self.assertEqual(canonico[1], permutato[1])
        self.assertEqual(canonico[2], permutato[2])

    # Tabella d'accettazione §1: i codici 3 di Q e I, con la ricevuta dal processo vero (prove aggiunte il 01/12)
    def argomenti_validi(self, rapporto, cache=None):
        return ["--scheda", str(self.scheda), "--registro", EV.REL_REGISTRO_PROVE, "--riserva", EV.REL_RISERVA,
                "--prenotazione", "P1", "--cache", str(cache or CACHE["cache"]), "--cache-sviluppo",
                str(CACHE["sviluppo"]), "--rapporto", str(rapporto), "--ora", ORA]

    def test_rifiutata_per_quota_dal_processo_codice_3(self):
        self.scheda.write_text(testo_scheda(contratto("H-T127", m=2)), encoding="utf-8")    # quota 1/80: Q
        registro, riserva = self.repository_git_con_prenotazione()
        r = self.avvia(*self.argomenti_validi(self.dir / "r.txt"))
        self.assertEqual(r.returncode, 3, r.stderr[-600:])
        self.assertEqual(json.loads(r.stdout)["esito_tecnico"], "rifiutata per quota")
        s = RV.stato(riserva)
        self.assertEqual((s["aperture"], s["giorni"]["consumato"]), ([], 0))                  # nessun consumo
        self.assertEqual([(x["id"], x["m"]) for x in s["rifiuti"]], [("P1", 2)])            # rifiuto durevole

    def test_163_storia_impegnata_insufficiente_dal_processo_F(self):
        # #163, D-71: lettera F dal processo vero, con l'ancora e il controllo dell'ambiente accesi. Zero date
        # accessorie: codice 2, causa, registri canonici invariati, nessun rapporto. Prima: «promossa», codice 0
        self.scheda.write_text(testo_scheda(contratto("H-T127", date_accessorie=0)), encoding="utf-8")
        registro, riserva = self.repository_git_con_prenotazione(fine=M.fine_per_sedute(LETTURA, 1000))
        prima = (registro.read_bytes(), riserva.read_bytes())
        rapporto = self.dir / "r.txt"
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r.returncode, 2, r.stderr[-600:])
        self.assertIn("RIFIUTATA prima dell'autorizzazione o della lettura: storia impegnata insufficiente (#163): la "
                      "finestra di lettura dà 0 sedute prima della prima seduta valutata", r.stderr)
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        self.assertEqual((r.stdout, rapporto.exists()), ("", False))

    # #160, #161 (D-71, DGS-36 §2): fermi e riprese dal processo vero, con l'ancora e il controllo dell'ambiente accesi
    def copia_cache(self, nome):
        cache = Path(self._t.name + f"-cache-{nome}")
        self.addCleanup(shutil.rmtree, cache, True)
        shutil.copytree(CACHE["cache"], cache, copy_function=collega_o_copia)
        return cache

    def cache_con_cartella(self, nome, lato, giorno):
        """Una cartella al posto del .bi5 di `giorno` (come C-03): il manifesto passa, perché i registri dello
        scaricamento sono intatti; l'apertura del file, dopo l'autorizzazione, no."""
        cache = self.copia_cache(nome)
        f = cache / lato / f"{giorno.isoformat()}.bi5"
        self.assertTrue(f.is_file())
        f.unlink()                                                        # è un collegamento: l'originale resta
        f.mkdir()
        return cache, f

    def ripristina(self, f):
        f.rmdir()
        collega_o_copia(CACHE["cache"] / f.parent.name / f.name, f)

    def cache_senza_riga(self, nome, giorno):
        """Anomalia del manifesto (come C-04): la riga ASK di `giorno` tolta dal registro dello scaricamento."""
        cache = self.copia_cache(nome)
        reg = cache / "registro_scaricamento_XAUUSD_ASK.csv"
        righe = reg.read_text(encoding="utf-8").splitlines(keepends=True)
        reg.unlink()
        reg.write_text("".join(x for x in righe if f",{giorno.isoformat()}," not in x), encoding="utf-8")
        return cache

    def pubblica(self, messaggio):
        import subprocess
        g = ["git", "-C", str(self.dir), "-c", "user.name=t", "-c", "user.email=t@invalid"]
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", messaggio], check=True)
        subprocess.run(g + ["push", "-q"], check=True, capture_output=True)

    def autorizzata_senza_esito(self, registro, riserva, rapporto):
        """Gli eventi già avvenuti restano, senza esito né nuovo tentativo: una prenotazione, una autorizzazione
        (j = 1), il consumo intero, la voce «verifica» nel registro delle prove, nessun rapporto."""
        p = RV.prenotazione(riserva, "P1")
        self.assertEqual((p["stato"], p["esito"], p["autorizzazione"]["j"]), ("autorizzato", None, 1))
        self.assertEqual([e["tipo"] for e in json.loads(riserva.read_text(encoding="utf-8"))["eventi"]],
                         ["prenotazione", "autorizzazione"])
        self.assertEqual(RV.stato(riserva)["giorni"]["consumato"], (FINE - LETTURA).days + 1)
        self.assertEqual([e["ruolo"] for e in S.leggi(registro)["esecuzioni"]], ["sviluppo", "verifica"])
        self.assertFalse(rapporto.exists())

    def ripresa_completata(self, r, registro, riserva, rapporto):
        """Ripresa dalla stessa autorizzazione: codice 0, «promossa», j = 1, un solo esito, rapporto dal record."""
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        uscita = json.loads(r.stdout)
        self.assertEqual((uscita["esito_tecnico"], uscita["esito"]), ("completata", "promossa"))
        self.assertEqual([(a["id"], a["j"], a["esito"]) for a in RV.stato(riserva)["aperture"]],
                         [("P1", 1, "promossa")])
        self.assertEqual([e["tipo"] for e in json.loads(riserva.read_text(encoding="utf-8"))["eventi"]],
                         ["prenotazione", "autorizzazione", "esito"])
        self.assertEqual([e["ruolo"] for e in S.leggi(registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])
        self.assertEqual(rapporto.read_bytes(), EV.rapporto_da_record(RV.record_esito(riserva, "P1")).encode("utf-8"))

    def test_160_guasto_all_apertura_poi_ripresa_dal_processo(self):
        # #160: guasto dell'ambiente all'apertura del primo file della finestra (BID del primo giorno), dopo
        # l'autorizzazione. Codice 2, testo di DGS-28 e causa, nessun esito, eventi conservati; ripristinato il file,
        # lo stesso comando riprende dalla stessa autorizzazione. Prima: codice 1 con traceback
        registro, riserva = self.repository_git_con_prenotazione()
        primo = M.sedute(LETTURA, FINE)[0]
        self.assertEqual(primo, LETTURA)
        cache, f = self.cache_con_cartella("apertura", "XAUUSD", primo)
        rapporto = self.dir / "r.txt"
        r = self.avvia(*self.argomenti_validi(rapporto, cache))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{DGS28}[Errno 21] Is a directory: '{f}'\n")
        self.autorizzata_senza_esito(registro, riserva, rapporto)
        self.pubblica("stato dopo il guasto")
        self.ripristina(f)
        self.ripresa_completata(self.avvia(*self.argomenti_validi(rapporto, cache)), registro, riserva, rapporto)

    def test_160_guasto_durante_la_lettura_anche_persistente_poi_ripresa_dal_processo(self):
        # #160: guasto a metà lettura (ASK dell'undicesima seduta valutata, come C-03). Con il guasto ancora presente
        # lo stesso comando si ferma di nuovo allo stesso modo, senza seconda autorizzazione (DGS-36 §4: provare anche
        # il guasto persistente); ripristinato il file, completa. Prima: codice 1 con traceback
        registro, riserva = self.repository_git_con_prenotazione()
        cache, f = self.cache_con_cartella("lettura", "XAUUSD_ASK", M.sedute(INIZIO, FINE)[10])
        rapporto = self.dir / "r.txt"
        for volta in ("prima", "guasto persistente"):
            r = self.avvia(*self.argomenti_validi(rapporto, cache))
            self.assertEqual((r.returncode, r.stdout), (2, ""), (volta, r.stderr[-600:]))
            self.assertEqual(r.stderr, f"{DGS28}[Errno 21] Is a directory: '{f}'\n", volta)
            self.autorizzata_senza_esito(registro, riserva, rapporto)
            if volta == "prima":
                self.pubblica("stato dopo il guasto")
        self.ripristina(f)
        self.ripresa_completata(self.avvia(*self.argomenti_validi(rapporto, cache)), registro, riserva, rapporto)

    def test_161_ripresa_autorizzata_fermata_prima_della_lettura_dal_processo(self):
        # #161 (C-04, G1-S06a): ripresa di una prenotazione già autorizzata che si ferma prima della lettura per
        # un'anomalia del manifesto. Testo di DGS-36 per la ripresa interrotta, registri invariati (nessun tentativo
        # dopo l'autorizzazione); con la cache pulita completa. Prima: «RIFIUTATA prima dell'autorizzazione…»
        registro, riserva = self.repository_git_con_prenotazione()
        cache, f = self.cache_con_cartella("apertura", "XAUUSD", LETTURA)
        rapporto = self.dir / "r.txt"
        self.assertEqual(self.avvia(*self.argomenti_validi(rapporto, cache)).returncode, 2)
        self.pubblica("stato dopo il guasto")
        prima = (registro.read_bytes(), riserva.read_bytes())
        anomala = self.cache_senza_riga("anomalia", M.sedute(INIZIO, FINE)[10])
        r = self.avvia(*self.argomenti_validi(rapporto, anomala))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertTrue(r.stderr.startswith(RIPRESA + "manifesto con anomalie: "), r.stderr[-600:])
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        self.autorizzata_senza_esito(registro, riserva, rapporto)
        self.ripresa_completata(self.avvia(*self.argomenti_validi(rapporto)), registro, riserva, rapporto)

    def test_161_arresto_prima_di_acquisire_lo_stato_dal_processo(self):
        # #161: arresti prima di leggere lo stato della prenotazione. Prenotazione ancora da autorizzare: ancora git
        # mancante (ramo senza versione remota), stato non verificabile; --rapporto cartella (#148), rifiuto. Dopo
        # un'autorizzazione: registri non pubblicati (ancora) o --rapporto cartella, ripresa interrotta. Registri
        # invariati in ogni caso; poi la richiesta valida completa. Prima: «RIFIUTATA prima dell'autorizzazione…»
        import subprocess
        registro, riserva = self.repository_git_con_prenotazione()
        rapporto = self.dir / "r.txt"
        cartella = Path(self._t.name + "-rapporto-cartella")       # fuori dalla cartella di lancio (#95)
        self.addCleanup(shutil.rmtree, cartella, True)
        cartella.mkdir()
        g = ["git", "-C", str(self.dir)]
        subprocess.run(g + ["branch", "-q", "--unset-upstream"], check=True)
        prima = (registro.read_bytes(), riserva.read_bytes())
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, NON_VERIFICABILE + "il ramo non ha una versione remota (GitHub): spingerlo prima "
                                                      "con git push -u\n")
        subprocess.run(g + ["branch", "-q", "-u", "origin/principale"], check=True)
        r = self.avvia(*self.argomenti_validi(cartella))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{RIFIUTO}--rapporto {cartella} è una cartella o non è un file regolare\n")
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        cache, f = self.cache_con_cartella("apertura", "XAUUSD", LETTURA)
        self.assertEqual(self.avvia(*self.argomenti_validi(rapporto, cache)).returncode, 2)   # autorizzata, non letta
        prima = (registro.read_bytes(), riserva.read_bytes())
        r = self.avvia(*self.argomenti_validi(rapporto))                          # registri non ancora pubblicati
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{RIPRESA}{EV.REL_REGISTRO_PROVE} ha modifiche non committate: committarlo e "
                                   f"spingerlo prima di eseguire\n")
        self.pubblica("stato dopo il guasto")
        r = self.avvia(*self.argomenti_validi(cartella))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{RIPRESA}--rapporto {cartella} è una cartella o non è un file regolare\n")
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        self.autorizzata_senza_esito(registro, riserva, rapporto)
        self.ripresa_completata(self.avvia(*self.argomenti_validi(rapporto)), registro, riserva, rapporto)

    def test_161_avvio_concorrente_dal_processo(self):
        # #161: un altro processo tiene l'esclusiva. Con la prenotazione ancora da autorizzare l'altro può
        # autorizzarla in ogni momento: stato non verificabile. Con la prenotazione già autorizzata: ripresa
        # interrotta. Registri invariati, nessun rapporto; morto l'altro, la stessa richiesta completa
        registro, riserva = self.repository_git_con_prenotazione()
        rapporto = self.dir / "r.txt"
        occupata = "verifica in corso in un altro processo sulla stessa riserva: nessuna lettura né scrittura; " \
                   "riprovare quando è finita (se quel processo è morto, il blocco è già libero)\n"
        for attesa in (NON_VERIFICABILE, RIPRESA):
            if attesa is RIPRESA:
                cache, f = self.cache_con_cartella("apertura", "XAUUSD", LETTURA)
                self.assertEqual(self.avvia(*self.argomenti_validi(rapporto, cache)).returncode, 2)
                self.pubblica("stato dopo il guasto")
            prima = (registro.read_bytes(), riserva.read_bytes())
            pr = tieni_esclusiva(riserva)
            try:
                r = self.avvia(*self.argomenti_validi(rapporto))
            finally:
                pr.kill()
                pr.wait()
            self.assertEqual((r.returncode, r.stdout, r.stderr), (2, "", attesa + occupata))
            self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
            self.assertFalse(rapporto.exists())
        self.ripresa_completata(self.avvia(*self.argomenti_validi(rapporto)), registro, riserva, rapporto)

    def test_161_registro_della_riserva_illeggibile_dal_processo(self):
        # #161: lo stato non si può accertare (registro della riserva troncato): stato non verificabile, nessuna
        # ripetizione automatica, nessuna scrittura; riparato il registro, la richiesta valida completa
        import subprocess
        registro, riserva = self.repository_git_con_prenotazione()
        rapporto = self.dir / "r.txt"
        buono = riserva.read_bytes()
        riserva.write_bytes(buono[:len(buono) // 2])
        prima = registro.read_bytes()
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertTrue(r.stderr.startswith(NON_VERIFICABILE), r.stderr[-600:])
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), (prima, buono[:len(buono) // 2]))
        self.assertFalse(rapporto.exists())
        subprocess.run(["git", "-C", str(self.dir), "checkout", "-q", "--", EV.REL_RISERVA], check=True)
        self.assertEqual(riserva.read_bytes(), buono)
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        self.assertEqual(json.loads(r.stdout)["esito"], "promossa")

    def test_164a_antenato_del_rapporto_che_e_un_file_F_dal_processo(self):
        # #164a (C-07): --rapporto sotto un FILE che non è la cartella madre. Impedimento già rilevabile: F prima di
        # ogni scrittura e lettura (antenato esistente più vicino), codice 2, registri invariati, nessun rapporto;
        # con un rapporto valido la richiesta completa. Prima: autorizzazione ed esito registrati, poi codice 1
        registro, riserva = self.repository_git_con_prenotazione()
        un_file = Path(self._t.name + "-un-file")                    # fuori dalla cartella di lancio (#95)
        self.addCleanup(lambda: un_file.unlink() if un_file.exists() else None)
        un_file.write_text("x", encoding="utf-8")
        prima = (registro.read_bytes(), riserva.read_bytes())
        r = self.avvia(*self.argomenti_validi(un_file / "sotto" / "r.txt"))
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{RIFIUTO}la cartella del rapporto {un_file / 'sotto'} non si può creare: "
                                   f"{un_file} è un file, non una cartella\n")
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        self.assertEqual(un_file.read_text(encoding="utf-8"), "x")
        rapporto = self.dir / "r.txt"
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        self.assertEqual(rapporto.read_bytes(), EV.rapporto_da_record(RV.record_esito(riserva, "P1")).encode("utf-8"))

    def test_164b_lettura_che_e_una_cartella_dal_processo(self):
        # #164b (C-07 b, G1-S08): <riserva>.lettura sostituito da una cartella mentre un altro processo tiene ancora
        # l'esclusiva sul file di prima. Fermo controllato con codice 2 prima di ogni lettura: niente esclusiva nuova
        # (nessun aggiramento), nessuna cancellazione automatica, registri invariati. Ripristino controllato (morto
        # l'altro, tolta la cartella): la richiesta valida completa. Prima: codice 1 con traceback
        registro, riserva = self.repository_git_con_prenotazione()
        lettura = riserva.with_name(riserva.name + ".lettura")
        rapporto = self.dir / "r.txt"
        pr = tieni_esclusiva(riserva)
        try:
            lettura.unlink()                                        # il concorrente tiene il blocco sul file tolto
            lettura.mkdir()
            prima = (registro.read_bytes(), riserva.read_bytes())
            r = self.avvia(*self.argomenti_validi(rapporto))
        finally:
            pr.kill()
            pr.wait()
        self.assertEqual((r.returncode, r.stdout), (2, ""), r.stderr[-600:])
        self.assertEqual(r.stderr, f"{NON_VERIFICABILE}esclusiva di lettura non utilizzabile: {EV.REL_RISERVA}.lettura "
                                   f"non è un file regolare: nessuna lettura né scrittura, nessuna cancellazione. Verificare che "
                                   f"nessun'altra verifica sia in corso, ripristinare il file e rilanciare\n")
        self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
        self.assertTrue(lettura.is_dir())                                   # nessuna cancellazione automatica
        self.assertFalse(rapporto.exists())
        lettura.rmdir()                                                     # ripristino controllato
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        self.assertEqual(json.loads(r.stdout)["esito"], "promossa")
        self.assertTrue(lettura.is_file())

    def test_file_difforme_dal_processo_codice_3(self):
        registro, riserva = self.repository_git_con_prenotazione()
        cache = Path(self._t.name + "-cache-difforme")
        self.addCleanup(shutil.rmtree, cache, True)
        shutil.copytree(CACHE["cache"], cache)
        giorno = M.sedute(LETTURA, FINE)[-5]                          # una seduta della finestra di verifica
        f = cache / "XAUUSD_ASK" / f"{giorno.isoformat()}.bi5"
        f.write_bytes(f.read_bytes() + b"\x00")                      # byte cambiati, registro dello scaricamento no
        rapporto = self.dir / "r.txt"
        r = self.avvia(*self.argomenti_validi(rapporto, cache))
        self.assertEqual(r.returncode, 3, r.stderr[-600:])
        uscita = json.loads(r.stdout)
        self.assertEqual((uscita["esito_tecnico"], uscita["esito"]), ("file difforme", "non decidibile"))
        s = RV.stato(riserva)
        self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "non decidibile")])
        self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)               # il consumo resta
        self.assertIn(f"ASK {giorno}: byte diversi dal manifesto", RV.record_esito(riserva, "P1")["causa"])
        self.assertIn("file difforme", rapporto.read_text(encoding="utf-8"))

    def test_155_file_non_decodificabile_dal_processo_codice_3(self):
        # #155 (02/12): un minuto ripetuto in un file ASK della finestra, con il registro dello scaricamento COERENTE
        # (byte e impronta aggiornati): il manifesto passa, la decodifica no. Dal lanciatore: codice 3, «non
        # decidibile», consumo conservato. Prima: codice 2, «RIFIUTATA prima dell'autorizzazione o della lettura»
        import csv
        import hashlib
        import lzma
        registro, riserva = self.repository_git_con_prenotazione()
        cache = Path(self._t.name + "-cache-non-decodificabile")
        self.addCleanup(shutil.rmtree, cache, True)
        shutil.copytree(CACHE["cache"], cache)
        giorno = M.sedute(LETTURA, FINE)[-5]
        rec = [M.DK.RECORD.pack(s, o + M.SPREAD, c + M.SPREAD, lo + M.SPREAD, hi + M.SPREAD, v)
               for s, o, c, lo, hi, v in M._minuti(giorno, True)]
        corpo = lzma.compress(b"".join(rec[:200] + [rec[199]] + rec[201:]), format=lzma.FORMAT_ALONE)
        (cache / "XAUUSD_ASK" / f"{giorno.isoformat()}.bi5").write_bytes(corpo)
        reg = cache / "registro_scaricamento_XAUUSD_ASK.csv"
        with open(reg, newline="", encoding="utf-8") as f:
            righe = list(csv.DictReader(f))
        for x in righe:
            if x["giorno"] == giorno.isoformat():
                x.update(byte=len(corpo), sha256=hashlib.sha256(corpo).hexdigest())
        with open(reg, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=M.CAMPI)
            w.writeheader()
            w.writerows(righe)
        rapporto = self.dir / "r.txt"
        r = self.avvia(*self.argomenti_validi(rapporto, cache))
        self.assertEqual(r.returncode, 3, r.stderr[-600:])
        uscita = json.loads(r.stdout)
        self.assertEqual((uscita["esito_tecnico"], uscita["esito"]), ("file difforme", "non decidibile"))
        s = RV.stato(riserva)
        self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "non decidibile")])
        self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)               # il consumo resta
        causa = RV.record_esito(riserva, "P1")["causa"]
        self.assertEqual(causa, f"file difforme: ASK {giorno}: file non decodificabile (minuto ripetuto)")   # DGS-27
        self.assertIn(causa, rapporto.read_text(encoding="utf-8"))

    def test_esclusiva_occupata_dal_processo_codice_2(self):
        # #154, residuo (DGS-26 Q2): un altro processo tiene l'esclusiva; dal lanciatore: codice 2, nessuna scrittura,
        # nessun rapporto. Morto quel processo, la stessa richiesta completa. Prova aggiunta il 02/12
        registro, riserva = self.repository_git_con_prenotazione()
        rapporto = self.dir / "r.txt"
        pr = tieni_esclusiva(riserva)
        try:
            prima = (registro.read_bytes(), riserva.read_bytes())
            r = self.avvia(*self.argomenti_validi(rapporto))
            self.assertEqual(r.returncode, 2, r.stderr[-600:])
            self.assertIn("verifica in corso in un altro processo", r.stderr)
            self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
            self.assertFalse(rapporto.exists())
        finally:
            pr.kill()
            pr.wait()
        r = self.avvia(*self.argomenti_validi(rapporto))
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        self.assertEqual(json.loads(r.stdout)["esito_tecnico"], "completata")

    def test_argomenti_non_validi_dal_processo(self):
        # DGS-21, requisito 12: argomento posizionale inatteso, opzione obbligatoria mancante, opzione sconosciuta:
        # fermo con codice 2 per gli argomenti, nessuna scrittura. Prova aggiunta il 01/12
        self.sigilla()
        reg = self.dir / "brain/laboratorio/registro_prove.json"
        prima = reg.read_bytes()
        base = ["--scheda", str(self.scheda), "--registro", "x", "--riserva", "x", "--prenotazione", "P1",
                "--cache", "x", "--cache-sviluppo", "x", "--rapporto", "r", "--ora", ORA]
        senza_ora = base[:-2]
        for nome, argomenti in (("posizionale inatteso", base + ["intruso"]), ("--ora mancante", senza_ora),
                                ("opzione sconosciuta", base + ["--registro-bis", "y"])):
            with self.subTest(caso=nome):
                r = self.avvia(*argomenti)
                self.assertEqual(r.returncode, 2, r.stderr[-400:])
                self.assertIn("error:", r.stderr)                           # fermato da argparse, non da altro
                self.assertEqual(reg.read_bytes(), prima)
                self.assertFalse((self.dir / "brain/laboratorio/registro_riserva.json").exists())

    def test_valori_vuoti_dal_processo(self):
        # DGS-21, requisito 12: --ora "" e --prenotazione "" passano argparse; li ferma l'esecutore con codice 2 e
        # il motivo giusto, in un repository pronto (sigillo e prenotazione spinti), senza toccare registro e riserva.
        # Prova aggiunta il 01/12
        registro, riserva = self.repository_git_con_prenotazione()
        prima = (registro.read_bytes(), riserva.read_bytes())
        base = ["--scheda", str(self.scheda), "--registro", EV.REL_REGISTRO_PROVE, "--riserva", EV.REL_RISERVA,
                "--prenotazione", "P1", "--cache", str(CACHE["cache"]), "--cache-sviluppo", str(CACHE["sviluppo"]),
                "--rapporto", str(self.dir / "r.txt"), "--ora", ORA]
        for nome, campo, atteso in (("--ora vuota", "--ora", "--ora '' non è nel formato"),
                                    ("--prenotazione vuota", "--prenotazione", "prenotazione '' sconosciuta")):
            with self.subTest(caso=nome):
                argomenti = list(base)
                argomenti[base.index(campo) + 1] = ""
                r = self.avvia(*argomenti)
                uscita = (r.stdout + r.stderr).lower()
                self.assertEqual(r.returncode, 2, r.stderr[-400:])
                self.assertNotIn("error:", r.stderr)                        # non argparse: l'esecutore
                self.assertIn("rifiutata", uscita)
                self.assertIn(atteso, uscita)
                self.assertEqual((registro.read_bytes(), riserva.read_bytes()), prima)
                self.assertFalse((self.dir / "r.txt").exists())

    # #143 (R19-02 di Gemini): una sola identità fra lanciatore ed esecutore, prima di importare il codice
    def esca_e_esecutore_manomesso(self):
        """Un'esca: scheda di un'ipotesi sigillata con un codice che NON contiene esegui_verifica.py; e un
        esegui_verifica.py manomesso che, se importato, scrive una spia."""
        esca = self.dir / "esca.md"
        esca.write_text(testo_scheda(contratto("H-ESCA")), encoding="utf-8")
        vero = EV.impronte_codice(self.dir)
        ridotto = {k: v for k, v in vero.items() if not k.endswith("esegui_verifica.py")}
        reg = self.dir / "brain/laboratorio/registro_prove.json"
        reg.write_text(json.dumps({"schema": S.SCHEMA, "prove": [], "esecuzioni": [], "sigilli": [
            {"ipotesi": "H-ESCA", "codice": ridotto}, {"ipotesi": "H-T127", "codice": vero}]}), encoding="utf-8")
        ev = self.dir / "brain/laboratorio/esecuzione/esegui_verifica.py"
        spia = self.dir / "SPIA-ESEGUITO"
        ev.write_text(f"open({str(spia)!r}, 'w').write('x')\n" + ev.read_text(encoding="utf-8"), encoding="utf-8")
        return esca, spia

    def test_doppia_scheda_rifiutata_prima_degli_import(self):
        esca, spia = self.esca_e_esecutore_manomesso()
        r = self.avvia("--scheda", str(esca), "--scheda", str(self.scheda), "--registro", "x", "--riserva", "x",
                       "--prenotazione", "P1", "--cache", "x", "--cache-sviluppo", "x", "--rapporto", "r", "--ora", ORA)
        self.assertEqual(r.returncode, 2, r.stderr[-400:])
        self.assertIn("FERMO prima di importare", r.stderr)
        self.assertIn("--scheda ripetuta 2 volte", r.stderr)            # fermato dalla regola giusta (mutante AV03)
        self.assertFalse(spia.exists())                                  # il codice manomesso NON è stato eseguito

    def test_sigillo_senza_esegui_verifica_rifiutato_prima_degli_import(self):
        esca, spia = self.esca_e_esecutore_manomesso()
        r = self.avvia("--scheda", str(esca), "--registro", "x", "--riserva", "x", "--prenotazione", "P1",
                       "--cache", "x", "--cache-sviluppo", "x", "--rapporto", "r", "--ora", ORA)
        self.assertEqual(r.returncode, 2, r.stderr[-400:])
        self.assertIn("FERMO prima di importare", r.stderr)
        self.assertIn("esegui_verifica.py", r.stderr)
        self.assertFalse(spia.exists())

    def test_forma_con_uguale_accettata(self):
        self.sigilla()
        r = self.avvia(f"--scheda={self.scheda}", "--registro", "x", "--riserva", "x", "--prenotazione", "P1",
                       "--cache", "x", "--cache-sviluppo", "x", "--rapporto", str(self.dir / "r.txt"), "--ora", ORA)
        self.assertNotIn("FERMO prima di importare", r.stderr)
        # arriva all'esecutore, che si ferma sui registri finti. Dal 12/12 (#161, DGS-36 §2): fuori dai registri
        # canonici lo stato della prenotazione non è verificabile. Prima: «RIFIUTATA»
        self.assertEqual((r.returncode, r.stderr), (2, f"{NON_VERIFICABILE}il registro deve essere quello canonico del "
                                                       f"repository ({EV.REL_REGISTRO_PROVE}), non x\n"))

    def test_abbreviazione_dell_opzione_rifiutata(self):
        self.sigilla()
        r = self.avvia("--sched", str(self.scheda), "--registro", "x", "--riserva", "x", "--prenotazione", "P1",
                       "--cache", "x", "--cache-sviluppo", "x", "--rapporto", "r", "--ora", ORA)
        self.assertEqual(r.returncode, 2)
        self.assertIn("FERMO prima di importare", r.stderr)

    def test_con_i_controlli_superati_passa_all_esecutore(self):
        self.sigilla()
        r = self.avvia("--scheda", str(self.scheda), "--registro", "x", "--riserva", "x", "--prenotazione", "P1",
                       "--cache", "x", "--cache-sviluppo", "x", "--rapporto", str(self.dir / "r.txt"), "--ora", ORA)
        self.assertNotIn("FERMO prima di importare", r.stderr)
        self.assertNotIn("avvio.py verifica", r.stderr)                 # l'esecutore riconosce il lanciatore
        # poi si ferma sui registri finti. Dal 12/12 (#161, DGS-36 §2): fuori dai registri canonici lo stato della
        # prenotazione non è verificabile. Prima: «RIFIUTATA»
        self.assertEqual((r.returncode, r.stderr), (2, f"{NON_VERIFICABILE}il registro deve essere quello canonico del "
                                                       f"repository ({EV.REL_REGISTRO_PROVE}), non x\n"))


class TestAlfaTotale(Percorso):
    def test_alfa_totale_diverso_da_d38_rifiutato(self):
        # #145: con α totale alterato una seconda apertura avrebbe la quota collaudata del 2,5% (R19-04)
        self.riserva.unlink()
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.75, ORA)
        scheda = self.prepara()
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, "α totale"):
            self.esegui(scheda)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), ([], prima))


class TestIdentitaDellaScheda(Percorso):
    def test_esecutore_rifiuta_una_scheda_diversa_da_quella_controllata(self):
        # #143: l'esecutore esegue SOLO la scheda che il lanciatore ha controllato prima degli import
        scheda = self.prepara()
        altra = self.d / "altra.md"
        altra.write_text(scheda.read_text(encoding="utf-8"), encoding="utf-8")
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(self.d / "r.txt"), "--ora", ORA]
        import contextlib
        import io
        errore = io.StringIO()
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(sys, "_tb_avvio_controllato", True, create=True), \
                mock.patch.object(sys, "_tb_scheda_controllata", str(altra.resolve()), create=True), \
                contextlib.redirect_stderr(errore), contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main(argomenti)
        self.assertEqual(rc, 2)
        self.assertIn("scheda diversa da quella controllata", errore.getvalue())
        self.assertEqual(self.chiamate, [])


class TestOpzioniDellEsecutore(unittest.TestCase):
    def test_abbreviazioni_rifiutate(self):
        # #143: con le abbreviazioni, «--sched X» sarebbe una seconda scheda che il lanciatore non vede
        import contextlib
        import io
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as e:
            EV.main(["--sched", "x", "--registro", "x", "--riserva", "x", "--prenotazione", "P1", "--cache", "x",
                     "--cache-sviluppo", "x", "--rapporto", "r", "--ora", ORA])
        self.assertEqual(e.exception.code, 2)


    def test_opzione_ripetuta_rifiutata_prima_di_eseguire(self):
        # #153 (DGS-21, requisito 12): ogni opzione una volta sola, anche con lo stesso valore o nella forma =X;
        # argparse prenderebbe l'ultima in silenzio
        import contextlib
        import io
        base = {"--scheda": "s.md", "--registro": "r.json", "--riserva": "ri.json", "--prenotazione": "P1",
                "--cache": "c", "--cache-sviluppo": "cs", "--rapporto": "x.txt", "--ora": ORA}

        def argomenti(extra):
            a = []
            for k, v in base.items():
                a += [k, v]
            return a + extra
        chiamate = []
        with mock.patch.object(EV, "esegui", side_effect=lambda *a, **k: chiamate.append(a) or {"esito_tecnico": "completata"}), \
                mock.patch.object(EV, "CONTROLLO_AMBIENTE", False):
            for nome in base:
                for extra in ([nome, base[nome]], [f"{nome}={base[nome]}"], [nome, "altro"]):
                    with self.subTest(extra=extra):
                        errore = io.StringIO()
                        with contextlib.redirect_stderr(errore), contextlib.redirect_stdout(io.StringIO()):
                            rc = EV.main(argomenti(extra))
                        self.assertEqual(rc, 2)
                        self.assertIn("ripetuta", errore.getvalue())
            self.assertEqual(chiamate, [])                                 # l'esecutore non è mai partito
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(EV.main(argomenti([])), 0)                # caso valido: ogni opzione una volta
            self.assertEqual(len(chiamate), 1)


class TestConsegnaTardivaDelRapporto(Percorso):
    """#152 (DGS-21, requisito 17): se la consegna del rapporto fallisce DOPO che record ed esito sono durevoli, il
    processo esce con codice 2 «rapporto non consegnato», senza file temporanei orfani; riparata la destinazione, la
    ripresa rigenera il rapporto identico al record (R)."""

    def test_errore_tardivo_codice_2_senza_orfani_poi_ripresa(self):
        import contextlib
        import io
        import os
        import types
        scheda = self.prepara()
        rap = self.d / "uscita" / "r.txt"
        arg = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
               "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
               "--rapporto", str(rap), "--ora", ORA]

        def cade(a, b):
            raise OSError(28, "No space left on device (simulato)")
        finto = types.SimpleNamespace(**{k: getattr(os, k) for k in dir(os) if not k.startswith("__")})
        finto.replace = cade                                                # cade SOLO la consegna del rapporto
        errore = io.StringIO()
        with mock.patch.object(EV, "os", finto), contextlib.redirect_stderr(errore), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main(arg)
        self.assertEqual(rc, 2)
        self.assertIn("rapporto non consegnato", errore.getvalue())
        self.assertEqual(RV.record_esito(self.riserva, "P1")["esito"], "promossa")       # esito durevole
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])
        self.assertFalse(rap.parent.exists())        # niente orfani né parziali, né la cartella creata (#164a, D-71)
        with self.assertRaises(EV.RapportoNonConsegnato):                                 # anche chiamando esegui
            with mock.patch.object(EV, "os", finto):
                self.esegui(scheda, rapporto=rap)
        self.assertFalse(rap.parent.exists())
        self.chiamate.clear()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(EV.main(arg), 0)                                # destinazione riparata: R
        self.assertEqual(self.chiamate, [])
        self.assertEqual(rap.read_text(encoding="utf-8"), EV.rapporto_da_record(RV.record_esito(self.riserva, "P1")))

class TestSeduteSenzaOperazioni(Percorso):
    """DGS-17: una seduta con i dati completi ma senza operazioni è una coppia (0, 0) nel record, distinta da una seduta
    con dati mancanti (che il manifesto ferma prima dell'autorizzazione). Il 25% delle giornate è neutro (nessun
    segnale). Si ricontrolla anche la media come somma degli S diviso somma dei K, dal solo record."""

    @classmethod
    def setUpClass(cls):
        cls._t = tempfile.TemporaryDirectory()
        base = Path(cls._t.name)
        cls.cache, cls.cache_sv = base / "cache", CACHE["sviluppo"]
        cls.vere = M.scrivi(cls.cache, LETTURA, FINE, 0.6, 21, p_neutra=0.25)

    @classmethod
    def tearDownClass(cls):
        cls._t.cleanup()

    def test_coppie_zero_e_riconciliazione_dal_record(self):
        from fractions import Fraction
        scheda = self.prepara()
        r = self.esegui(scheda)
        rec = RV.record_esito(self.riserva, "P1")
        coppie = rec["coppie"]
        neutre = sorted(g.isoformat() for g, x in self.vere.items() if x is None and INIZIO <= g <= FINE)
        self.assertGreater(len(neutre), 150)
        self.assertEqual([c[0] for c in coppie if c[2] == 0], neutre)          # K = 0 proprio nelle neutre
        self.assertTrue(all(c[1] == 0 for c in coppie if c[2] == 0))
        self.assertEqual(len({c[0] for c in coppie}), 1000)                    # date uniche
        v = rec["verdetto"]
        self.assertEqual((v["sedute"], v["sedute_attive"], v["trade"]), (1000, 1000 - len(neutre), 1000 - len(neutre)))
        esatta = sum(Fraction(c[1]) for c in coppie) / sum(c[2] for c in coppie)
        self.assertEqual(v["media"], float(esatta))                           # somma degli S / somma dei K
        self.assertEqual(r["esito"], v["esito"])



def _ultima_domenica(anno, mese):
    g = date(anno, mese, 31)
    return g - timedelta(days=(g.weekday() - 6) % 7)


class LondraSpostata(__import__("datetime").tzinfo):
    """Un tzdata ALTERATO (#94 d, #146 a): Londra, ma l'ora legale comincia una settimana dopo l'ultima domenica di
    marzo. Fuori da quelle settimane è identica a Europe/London."""
    from zoneinfo import ZoneInfo as _Z
    _L = _Z("Europe/London")

    @staticmethod
    def in_ritardo(g):
        a = _ultima_domenica(g.year, 3)
        return a <= g < a + timedelta(days=7)

    def utcoffset(self, dt):
        return timedelta(0) if self.in_ritardo(dt.date()) else self._L.utcoffset(dt.replace(tzinfo=None))

    def dst(self, dt):
        return self.utcoffset(dt)

    def tzname(self, dt):
        return "LONDRA-SPOSTATA"

    def fromutc(self, dt):
        from datetime import timezone
        u = dt.replace(tzinfo=timezone.utc)
        loc = u.astimezone(self._L).replace(tzinfo=None)
        if self.in_ritardo(loc.date()) or self.in_ritardo(u.date()):
            loc = u.replace(tzinfo=None)
        return loc.replace(tzinfo=self)


class TestRegressioniR1906(Percorso):
    """#146 (R19-06): protezioni di esegui_h002 perse nel percorso ordinario. Ogni prova legge lo stato effettivo
    (registro della riserva, registro delle prove, chiamate al caricatore, rapporto) e ha il suo caso valido (D-56)."""

    def fotografia(self, rapporto=None):
        return (list(self.chiamate), self.riserva.read_bytes(),
                self.registro.read_bytes() if self.registro.exists() else None,
                rapporto.exists() if rapporto else None)

    # (a) fuso orario (#94 d)
    def test_fuso_alterato_rifiutato_prima_di_ogni_lettura(self):
        from zoneinfo import ZoneInfo
        scheda = self.prepara()
        rapporto = self.d / "r.txt"
        prima = self.fotografia(rapporto)
        for zona in (LondraSpostata(), ZoneInfo("Atlantic/Reykjavik"), ZoneInfo("America/New_York"), ZoneInfo("UTC")):
            with self.subTest(zona=str(zona)), mock.patch.object(EV.O, "LONDRA", zona):
                with self.assertRaisesRegex(ValueError, "fuso"):
                    self.esegui(scheda, rapporto=rapporto)
                self.assertEqual(self.fotografia(rapporto), prima)          # niente letto, scritto né consumato
        with mock.patch.object(EV.O, "LONDRA", ZoneInfo("Europe/Lisbon")):  # stessa regola: percorso valido
            r = self.esegui(scheda, rapporto=rapporto)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))

    def test_fuso_alterato_solo_negli_anni_dello_sviluppo(self):
        # scritto DOPO il codice, per i mutanti (periodi ignorati, solo la finestra di lettura): il controllo copre
        # anche gli anni dello sviluppo dichiarato nella scheda, fuori dai periodi di H-002 (2005–2026)
        class Spostata2027(LondraSpostata):
            @staticmethod
            def in_ritardo(g):
                return g.year == 2027 and LondraSpostata.in_ritardo(g)
        scheda = self.prepara(sviluppo=["2027-01-01", "2027-12-31"])
        prima = self.fotografia()
        with mock.patch.object(EV.O, "LONDRA", Spostata2027()):
            with self.assertRaisesRegex(ValueError, "fuso"):
                self.esegui(scheda)
        self.assertEqual(self.fotografia(), prima)
        with self.assertRaises(ValueError) as fuso_vero:                    # fuso vero: si va oltre (mancano i dati)
            self.esegui(scheda)
        self.assertNotIn("fuso", str(fuso_vero.exception))

    def test_oracolo_indipendente_del_fuso_ai_confini_dell_ora_legale(self):
        # DGS-21/22 (requisito 15): istanti UTC calcolati dal DGS, indipendenti dal codice. Con Europe/London il
        # 27/03/2026 alle 08:00 UTC e il 30/03 alle 07:00 UTC sono entrambi le 08:00 locali; il 29/03 alle 23:30 UTC
        # è già il 30/03 locale. Il controllo del fuso li accetta. Prova aggiunta il 01/12
        from datetime import datetime, time, timezone
        self.assertEqual(EV.O._utc(date(2026, 3, 27), time(8, 0)), datetime(2026, 3, 27, 8, 0, tzinfo=timezone.utc))
        self.assertEqual(EV.O._utc(date(2026, 3, 30), time(8, 0)), datetime(2026, 3, 30, 7, 0, tzinfo=timezone.utc))
        self.assertEqual(datetime(2026, 3, 29, 23, 30, tzinfo=timezone.utc).astimezone(EV.O.LONDRA).date(),
                         date(2026, 3, 30))
        # 25/10/2026: 00:30 e 01:30 UTC sono ENTRAMBE le 01:30 locali, la prima in UTC+1 e la seconda in UTC+0 (DGS-26:
        # il test deve distinguere le due occorrenze dell'ora ripetuta)
        estate = datetime(2026, 10, 25, 0, 30, tzinfo=timezone.utc).astimezone(EV.O.LONDRA)
        inverno = datetime(2026, 10, 25, 1, 30, tzinfo=timezone.utc).astimezone(EV.O.LONDRA)
        self.assertEqual((estate.hour, estate.minute, estate.utcoffset(), estate.fold), (1, 30, timedelta(hours=1), 0))
        self.assertEqual((inverno.hour, inverno.minute, inverno.utcoffset(), inverno.fold), (1, 30, timedelta(0), 1))
        EV.controlla_fuso([(date(2026, 1, 1), date(2026, 12, 31))])          # il profilo ammesso passa

    def test_il_fuso_alterato_cambia_le_coppie_con_lo_stesso_impegno(self):
        # DGS-20 (requisito 15): stesso caso sintetico, fuso vero contro fuso alterato al confine dell'ora legale.
        # L'impegno (e la sua impronta) non contiene il fuso: senza il controllo cambierebbero le coppie in silenzio
        scheda = self.prepara()
        a = self.esegui(scheda)
        rec_a = RV.record_esito(self.riserva, "P1")
        self.riserva.unlink()
        self.registro.unlink()
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        S.sigilla(self.registro, "H-T127", scheda, ["V-T"], ORA, codice=EV.impronte_codice())
        RV.prenota(self.riserva, "P1", "H-T127", LETTURA, FINE, S.impronta(scheda), ORA)
        with mock.patch.object(EV.O, "LONDRA", LondraSpostata()), mock.patch.object(EV, "controlla_fuso", lambda *x: None):
            b = self.esegui(scheda)
        rec_b = RV.record_esito(self.riserva, "P1")
        self.assertEqual(a["impronta_impegno"], b["impronta_impegno"])
        self.assertEqual([c[0] for c in rec_a["coppie"]], [c[0] for c in rec_b["coppie"]])   # stesse sedute
        diverse = {x[0] for x, y in zip(rec_a["coppie"], rec_b["coppie"]) if x != y}
        attese = {c[0] for c in rec_a["coppie"] if LondraSpostata.in_ritardo(date.fromisoformat(c[0])) and c[2] > 0}
        self.assertTrue(attese)
        self.assertEqual(diverse, attese)                                  # proprio le sedute della settimana spostata

    # (b) ambiente ricontrollato prima dell'esito e alla ripresa (#61, #91)
    def test_ambiente_ricontrollato_prima_dell_esito(self):
        scheda = self.prepara()
        rapporto = self.d / "r.txt"
        visti = []

        def ambiente(codice):
            visti.append(codice)
            if len(visti) >= 2:
                raise ValueError("ambiente non pulito dopo la lettura (simulato)")
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(EV, "controlla_ambiente", ambiente):
            with self.assertRaisesRegex(ValueError, "ambiente non pulito"):
                self.esegui(scheda, rapporto=rapporto)
        self.assertEqual(visti, [EV.impronte_codice()] * 2)
        self.assertEqual(self.chiamate, ["sviluppo", "verifica"])
        p = RV.prenotazione(self.riserva, "P1")
        self.assertEqual((p["stato"], p["esito"], p["record"]), ("autorizzato", None, None))     # nessun esito
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica"])
        self.assertFalse(rapporto.exists())
        r = self.esegui(scheda, rapporto=rapporto)                          # ripresa in un ambiente pulito
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        self.assertEqual([(x["id"], x["j"]) for x in RV.stato(self.riserva)["aperture"]], [("P1", 1)])

    def test_155_fermo_dopo_l_autorizzazione_detto_dal_main(self):
        # #155 (02/12): il fermo per ambiente dopo la lettura (T) lascia la prenotazione autorizzata senza esito; il
        # lanciatore lo deve dire, non «RIFIUTATA prima dell'autorizzazione o della lettura». Codice 2, come prima.
        # Dal 12/12 (#160, DGS-36 §2) con il testo di DGS-28 al posto di «FERMATA DOPO L'AUTORIZZAZIONE…»
        import contextlib
        import io
        scheda = self.prepara()
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(self.d / "r.txt"), "--ora", ORA]
        visti = []

        def ambiente(codice):
            visti.append(codice)
            if len(visti) >= 2:
                raise ValueError("ambiente non pulito dopo la lettura (simulato)")
        errore = io.StringIO()
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(EV, "controlla_ambiente", ambiente), \
                mock.patch.object(sys, "_tb_avvio_controllato", True, create=True), \
                mock.patch.object(sys, "_tb_scheda_controllata", str(scheda.resolve()), create=True), \
                contextlib.redirect_stderr(errore), contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main(argomenti)
        self.assertEqual(rc, 2)
        self.assertEqual(errore.getvalue(), DGS28 + "ambiente non pulito dopo la lettura (simulato)\n")   # #160: DGS-28
        self.assertNotIn("prima dell'autorizzazione", errore.getvalue())
        p = RV.prenotazione(self.riserva, "P1")
        self.assertEqual((p["stato"], p["esito"]), ("autorizzato", None))
        # prima dell'autorizzazione il messaggio resta quello di sempre
        errore = io.StringIO()
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(EV, "controlla_ambiente", lambda c: None), \
                mock.patch.object(sys, "_tb_avvio_controllato", True, create=True), \
                mock.patch.object(sys, "_tb_scheda_controllata", str(scheda.resolve()), create=True), \
                contextlib.redirect_stderr(errore), contextlib.redirect_stdout(io.StringIO()):
            rc = EV.main([x if x != "P1" else "P9" for x in argomenti])                 # prenotazione inesistente
        self.assertEqual(rc, 2)
        self.assertIn("RIFIUTATA prima dell'autorizzazione o della lettura", errore.getvalue())

    def test_ambiente_ricontrollato_alla_ripresa(self):
        scheda = self.prepara()
        rapporto = self.d / "r.txt"
        vero = EV._registra_una_volta

        def cade_sull_esito(registro, ipotesi, voce, ora):
            if voce["ruolo"] == "esito":
                raise RuntimeError("caduta fra i due registri")
            return vero(registro, ipotesi, voce, ora)
        with mock.patch.object(EV, "_registra_una_volta", side_effect=cade_sull_esito):
            with self.assertRaisesRegex(RuntimeError, "fra i due registri"):
                self.esegui(scheda, rapporto=rapporto)
        self.chiamate.clear()
        prima = self.fotografia(rapporto)
        visti = []

        def ambiente(codice):
            visti.append(codice)
            raise ValueError("ambiente non pulito alla ripresa (simulato)")
        with mock.patch.object(EV, "CONTROLLO_AMBIENTE", True), mock.patch.object(EV, "controlla_ambiente", ambiente):
            with self.assertRaisesRegex(ValueError, "ambiente non pulito"):
                self.esegui(scheda, rapporto=rapporto)
        self.assertEqual(visti, [EV.impronte_codice()])
        self.assertEqual(self.fotografia(rapporto), prima)                 # niente riconciliato, niente rapporto
        r = self.esegui(scheda, rapporto=rapporto)                          # ripresa in un ambiente pulito
        self.assertEqual((r["esito_tecnico"], self.chiamate), ("rapporto rigenerato", []))
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])

    # (c) --ora validato (#51)
    def test_ora_non_valida_rifiutata_prima_di_ogni_scrittura(self):
        scheda = self.prepara()
        rapporto = self.d / "r.txt"
        prima = self.fotografia(rapporto)
        for ora in ("NON-UNA-DATA", "", "2026-11-22 12:00:00Z", "2026-11-22T12:00:00", "2026-11-22T12:00:00+00:00",
                    "2026-13-01T00:00:00Z", "2026-02-30T00:00:00Z", "2026-11-22T25:00:00Z", " 2026-11-22T12:00:00Z",
                    None, 20261122, "\uff12\uff10\uff12\uff16-11-22T12:00:00Z"):    # cifre a larghezza piena: \\d e strptime le accettano
            with self.subTest(ora=ora):
                with self.assertRaisesRegex(ValueError, "ora"):
                    EV.esegui(scheda, self.registro, self.riserva, "P1", self.cache, self.cache_sv, rapporto, ora)
                self.assertEqual(self.fotografia(rapporto), prima)
        valida = "2026-11-26T10:20:00Z"
        r = EV.esegui(scheda, self.registro, self.riserva, "P1", self.cache, self.cache_sv, rapporto, valida)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        voci = [e for e in S.leggi(self.registro)["esecuzioni"]]
        self.assertEqual({e["ora"] for e in voci}, {valida})

    # (d) contratto con soglie finite, rifiutato al passo 1
    def test_soglia_del_veto_non_finita_rifiutata_al_passo_1(self):
        casi = {"piu_inf": float("inf"), "meno_inf": float("-inf"), "nan": float("nan"), "1e999": -1e300}
        for i, (nome, soglia) in enumerate(casi.items()):
            with self.subTest(soglia=nome):
                ip = f"H-SOGLIA-{i}"
                scheda = self.d / f"{ip}.md"
                testo = testo_scheda(contratto(ip, veto_blocchi={"soglia": soglia, "minimo_trade": 50}))
                if nome == "1e999":                                       # letterale che json legge come -inf
                    testo = testo.replace("-1e+300", "-1e999")
                    self.assertIn("-1e999", testo)
                scheda.write_text(testo, encoding="utf-8")
                S.sigilla(self.registro, ip, scheda, ["V-T"], ORA, codice=EV.impronte_codice())
                RV.prenota(self.riserva, nome, ip, date(2006 + i, 1, 2), date(2006 + i, 1, 20), S.impronta(scheda), ORA)
                prima = self.fotografia()
                with self.assertRaisesRegex(EV.SchedaNonConforme, "veto"):
                    self.esegui(scheda, nome)
                self.assertEqual(self.fotografia(), prima)
                with self.assertRaisesRegex(EV.SchedaNonConforme, "veto"):
                    EV.leggi_contratto(scheda)
        valida = self.d / "valida.md"
        valida.write_text(testo_scheda(contratto("H-V", veto_blocchi={"soglia": -1e300, "minimo_trade": 50})),
                          encoding="utf-8")
        self.assertEqual(EV.leggi_contratto(valida)["veto_blocchi"]["soglia"], -1e300)

    # (e) ipotesi non vuota
    def test_ipotesi_vuota_o_non_testo_rifiutata_al_passo_1(self):
        scheda = self.d / "x.md"
        for ip in ("", " ", " H-X", "H-X ", "H-\nX", "H-\tX", 7, None, ["H-X"], True):
            with self.subTest(ipotesi=ip):
                scheda.write_text(testo_scheda(contratto(ip)), encoding="utf-8")
                with self.assertRaisesRegex(EV.SchedaNonConforme, "ipotesi"):
                    EV.leggi_contratto(scheda)
        scheda.write_text(testo_scheda(contratto("H-X")), encoding="utf-8")
        self.assertEqual(EV.leggi_contratto(scheda)["ipotesi"], "H-X")
        scheda.write_text(testo_scheda(contratto("")), encoding="utf-8")         # anche dall'ingresso completo
        with self.assertRaisesRegex(ValueError, "ipotesi"):                  # #150: la riserva non la accetta più
            RV.prenota(self.riserva, "PV", "", LETTURA, FINE, S.impronta(scheda), ORA)
        RV.prenota(self.riserva, "PV", "H-VUOTA", LETTURA, FINE, S.impronta(scheda), ORA)   # il passo 1 viene prima
        prima = self.fotografia()
        with self.assertRaisesRegex(EV.SchedaNonConforme, "ipotesi"):
            self.esegui(scheda, "PV")
        self.assertEqual(self.fotografia(), prima)



class TestLacuneNeiDati(Percorso):
    """#144 (R19-03), con la regola di DGS-21 (righe del requisito 13) e la rettifica di DGS-22:
    - una seduta ATTESA (calendario della strategia) che il catalogo dà «senza dati» su BID o ASK, anche fra le date
      accessorie, è un'anomalia visibile prima dell'autorizzazione: G, tentativo registrato, nessun consumo;
    - una lacuna scoperta solo leggendo i dati (file vuoto o incompleto ma coerente col catalogo) si registra con data,
      lato e causa; la seduta e le `sessioni_rif` sedute successive (lo storico del segnale) diventano non valutabili;
      il consumo resta; senza un veto accertato su blocchi completi il verdetto è «non decidibile»; con un veto
      accertato e indipendente dalla lacuna è «bocciata» per veto; se la lacuna tocca ogni blocco il veto non è
      accertato;
    - solo una seduta valutabile senza segnali è una coppia (0, 0)."""

    def setUp(self):
        super().setUp()
        self.cache = self.d / "cache_copia"
        shutil.copytree(CACHE["cache"], self.cache)
        self.verifica = EV.sedute(INIZIO, FINE)
        self.accessorie = EV.sedute(LETTURA, INIZIO - timedelta(days=1))

    def ricomincia(self):
        """Registri e cache nuovi per un sotto-caso, SENZA ripetere setUp (che aggiungerebbe un altro intercettatore del
        caricatore e conterebbe le chiamate più volte: errore di Claude nella prima stesura di questi test)."""
        self._n = getattr(self, "_n", 0) + 1
        base = self.d / f"caso_{self._n}"
        base.mkdir()
        self.registro, self.riserva = base / "registro_prove.json", base / "riserva.json"
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        self.cache = base / "cache_copia"
        shutil.copytree(CACHE["cache"], self.cache)
        self.chiamate.clear()
        self.letture.clear()

    def sostituisci(self, lato, g, corpo, esito):
        """Scrive un file diverso per il giorno `g` e aggiorna in modo COERENTE la sua riga nel registro."""
        import csv
        import hashlib
        cartella = "XAUUSD" if lato == "BID" else "XAUUSD_ASK"
        (self.cache / cartella / f"{g.isoformat()}.bi5").write_bytes(corpo)
        reg = self.cache / f"registro_scaricamento_XAUUSD_{lato}.csv"
        with open(reg, newline="", encoding="utf-8") as f:
            righe = list(csv.DictReader(f))
        for r in righe:
            if r["giorno"] == g.isoformat():
                r.update(esito=esito, byte=len(corpo), sha256=hashlib.sha256(corpo).hexdigest())
        with open(reg, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=M.CAMPI)
            w.writeheader()
            w.writerows(righe)

    def un_minuto(self, lato, g):
        return M._bi5(M._minuti(g, True)[:1], 0 if lato == "BID" else M.SPREAD)

    def giornata(self, lato, g, togli=(), fermi=()):
        """#109 (D-63): la giornata vinta del mercato sintetico con i minuti `togli` senza record e i minuti `fermi`
        con il record ma senza scambi (volume zero). Minuti come «hh:mm» di Londra."""
        import lzma
        from datetime import datetime, time as ora_, timezone
        mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)

        def sec(hhmm):
            h, m = map(int, hhmm.split(":"))
            return int((M.O._utc(g, ora_(h, m)) - mezzanotte).total_seconds())
        togli, fermi = {sec(x) for x in togli}, {sec(x) for x in fermi}
        spread = 0 if lato == "BID" else M.SPREAD
        grezzo = b"".join(M.DK.RECORD.pack(s, o + spread, c + spread, lo + spread, hi + spread, 0.0 if s in fermi else v)
                          for s, o, c, lo, hi, v in M._minuti(g, True) if s not in togli)
        return lzma.compress(grezzo, format=lzma.FORMAT_ALONE)

    def eventi(self):
        return [e["tipo"] for e in json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]]

    def test_seduta_attesa_senza_dati_nel_catalogo_e_G(self):
        casi = (("una seduta di verifica, BID", [("BID", self.verifica[300])]),
                ("venti sedute di verifica, ASK", [("ASK", g) for g in self.verifica[500:520]]),
                ("una data accessoria", [("BID", self.accessorie[5])]))
        for nome, vuote in casi:
            with self.subTest(caso=nome):
                self.ricomincia()
                for lato, g in vuote:
                    self.sostituisci(lato, g, b"", "vuoto-200")
                scheda = self.prepara()
                with self.assertRaisesRegex(ValueError, f"seduta attesa senza dati: XAUUSD {vuote[0][0]} {vuote[0][1]}"):
                    self.esegui(scheda)
                self.assertEqual(self.chiamate, ["sviluppo"])                      # nessuna lettura di verifica
                self.assertEqual(self.eventi(), ["prenotazione", "tentativo"])     # G: nessun consumo
                self.assertEqual(RV.stato(self.riserva)["aperture"], [])

    def test_lacuna_scoperta_nei_dati_non_decidibile_con_traccia(self):
        g = self.verifica[300]
        for lato, corpo, causa in (("BID", "un_minuto", "record mancante"), ("ASK", b"", "vuoto")):
            with self.subTest(lato=lato):
                self.ricomincia()
                self.sostituisci(lato, g, self.un_minuto(lato, g) if corpo == "un_minuto" else corpo, "dati")
                scheda = self.prepara()
                r = self.esegui(scheda)
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "non decidibile"))
                rec = RV.record_esito(self.riserva, "P1")
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": lato, "causa": causa,
                                                  "prima_delle_0845": True, "tocca_lo_storico": True}])
                attese = [x.isoformat() for x in self.verifica[300:321]]          # la seduta e le 20 successive
                self.assertEqual(rec["sedute_non_valutabili"], attese)
                self.assertEqual([c for c in rec["coppie"] if c[0] in attese], [[x, None, None] for x in attese])
                self.assertIn("non valutabili", rec["causa"])
                self.assertEqual(self.chiamate, ["sviluppo", "verifica"])
                self.assertEqual([(a["id"], a["esito"]) for a in RV.stato(self.riserva)["aperture"]],
                                 [("P1", "non decidibile")])                       # consumo conservato
                self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]],
                                 ["sviluppo", "verifica", "esito"])

    def test_lacuna_in_data_accessoria_rende_non_valutabili_le_sedute_successive(self):
        g = self.accessorie[-1]                                              # l'ultima seduta prima della verifica
        self.sostituisci("BID", g, self.un_minuto("BID", g), "dati")
        scheda = self.prepara()
        r = self.esegui(scheda)
        self.assertEqual(r["esito"], "non decidibile")
        rec = RV.record_esito(self.riserva, "P1")
        self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": "BID", "causa": "record mancante",
                                          "prima_delle_0845": True, "tocca_lo_storico": True}])
        self.assertEqual(rec["sedute_non_valutabili"], [x.isoformat() for x in self.verifica[:20]])

    def test_veto_accertato_su_blocchi_completi_prevale_sulla_lacuna(self):
        g = self.verifica[900]                                                # nell'ultimo blocco
        self.sostituisci("BID", g, self.un_minuto("BID", g), "dati")
        scheda = self.prepara(veto_blocchi={"soglia": 5.0, "minimo_trade": 50})   # ogni blocco completo fallisce
        r = self.esegui(scheda)
        self.assertEqual(r["esito"], "bocciata")
        rec = RV.record_esito(self.riserva, "P1")
        self.assertEqual(rec["causa"], "veto: blocchi")
        self.assertEqual(len(rec["lacune"]), 1)

    def test_lacune_in_ogni_blocco_veto_non_accertato(self):
        for i in (100, 350, 600, 850):                                       # una lacuna in ciascuno dei 4 blocchi
            g = self.verifica[i]
            self.sostituisci("BID", g, self.un_minuto("BID", g), "dati")
        scheda = self.prepara(veto_blocchi={"soglia": 5.0, "minimo_trade": 50})
        r = self.esegui(scheda)
        self.assertEqual(r["esito"], "non decidibile")
        self.assertEqual(len(RV.record_esito(self.riserva, "P1")["lacune"]), 4)

    # #109, regola R+ (D-63): lacuna = record mancante su un lato, o minuto senza scambi su un lato solo; tolleranza
    # zero nella sessione 08:00–16:45; propagazione di D-62 (prima delle 08:45: la seduta e le 20 successive)
    def esito_con(self, modifiche):
        self.ricomincia()
        for lato, g, togli, fermi in modifiche:
            self.sostituisci(lato, g, self.giornata(lato, g, togli, fermi), "dati")
        r = self.esegui(self.prepara())
        return r, RV.record_esito(self.riserva, "P1")

    def test_109_apertura_senza_record_su_un_lato_vista(self):
        g = self.verifica[300]
        apertura = [f"08:{m:02d}" for m in range(30)]
        for lato in ("BID", "ASK"):
            with self.subTest(lato=lato):
                r, rec = self.esito_con([(lato, g, apertura, ())])
                self.assertEqual(r["esito"], "non decidibile")
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": lato, "causa": "record mancante",
                                                  "prima_delle_0845": True, "tocca_lo_storico": True}])
                self.assertEqual(rec["sedute_non_valutabili"], [x.isoformat() for x in self.verifica[300:321]])

    def test_109_un_minuto_dopo_l_ingresso_solo_quella_seduta(self):
        g = self.verifica[300]
        for lato in ("BID", "ASK"):
            with self.subTest(lato=lato):
                r, rec = self.esito_con([(lato, g, ["10:00"], ())])
                self.assertEqual(r["esito"], "non decidibile")
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": lato, "causa": "record mancante",
                                                  "prima_delle_0845": False, "tocca_lo_storico": False}])
                self.assertEqual(rec["sedute_non_valutabili"], [g.isoformat()])
                self.assertIn([g.isoformat(), None, None], rec["coppie"])

    def test_109_confine_delle_0845(self):
        g, h = self.verifica[300], self.verifica[500]
        r, rec = self.esito_con([("BID", g, ["08:44"], ()), ("ASK", h, ["08:45"], ())])
        self.assertEqual([x["prima_delle_0845"] for x in rec["lacune"]], [True, False])
        attese = [x.isoformat() for x in self.verifica[300:321]] + [h.isoformat()]
        self.assertEqual(rec["sedute_non_valutabili"], attese)            # 21 + 1, senza doppi

    def test_109_lacune_sovrapposte_e_bordo_della_finestra(self):
        g, h, u = self.verifica[300], self.verifica[305], self.verifica[-2]
        r, rec = self.esito_con([("BID", g, ["08:10"], ()), ("ASK", h, ["08:20"], ()), ("BID", u, ["08:00"], ())])
        attese = [x.isoformat() for x in self.verifica[300:326]] + [x.isoformat() for x in self.verifica[-2:]]
        self.assertEqual(rec["sedute_non_valutabili"], attese)            # 300…325 senza doppi; il bordo tronca

    # #158 (G1-01), D-71 (1): una seduta esclusa con certezza (meno di 24 minuti BID del range per minuti senza scambi
    # su entrambi i lati, che non sono lacune) non conta fra le 20 osservazioni che esauriscono l'effetto di una lacuna
    # che tocca lo storico. Casi A, B e C di `piano/REGOLE-V2-GIRO1.md` §1, con la lacuna nella 300 e la 305 saltata
    def test_158_seduta_saltata_e_ammissione_incerta(self):
        g, h = self.verifica[300], self.verifica[305]
        sette = [f"08:{m:02d}" for m in range(1, 8)]
        saltata = [("BID", h, (), sette), ("ASK", h, (), sette)]                       # 23 minuti, nessuna lacuna
        incerta = [("BID", g, ["08:10"], sette[:6]), ("ASK", g, (), sette[:6])]      # 23 osservati, 24 se c'era
        casi = (("A: lacuna e seduta saltata", [("BID", g, ["08:10"], ())] + saltata, 322),
                ("B: ammissione incerta 23/24 (controllo)", incerta, 321),
                ("C: ammissione incerta e seduta saltata", incerta + saltata, 322))
        for nome, modifiche, fino in casi:
            with self.subTest(caso=nome):
                r, rec = self.esito_con(modifiche)
                self.assertEqual(r["esito"], "non decidibile")
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": "BID", "causa": "record mancante",
                                                  "prima_delle_0845": True, "tocca_lo_storico": True}])
                self.assertEqual(rec["sedute_non_valutabili"], [x.isoformat() for x in self.verifica[300:fino]])

    # #163 (G1-06), D-71, `piano/REGOLE-V2-GIRO1.md` §4: l'insufficienza della storia scoperta solo nei dati è la riga 13,
    # con il consumo conservato. Le 25 sedute accessorie ci sono, ma i dati ne ammettono meno di 20: sedute con 23 minuti
    # BID del range per sette minuti senza scambi su entrambi i lati, che non sono lacune. Una seduta della verifica con
    # meno di 20 sedute ammesse prima ha somma e numero ignoti: «non decidibile» senza un veto accertato, «bocciata» con
    # un veto accertato e indipendente, con la traccia nel record e nel rapporto. Nessuna lettura prima della finestra
    # impegnata (vietato estendere a ritroso). Oracolo: 25 − 5 = 20 sedute ammesse prima della prima seduta della
    # verifica, 25 − 6 = 19; la seconda ne ha 19 + 1 = 20. Prima: la prima seduta valeva (0, 0) e l'esito era «promossa»
    def test_163_storia_insufficiente_scoperta_nei_dati(self):
        sette = [f"08:{m:02d}" for m in range(1, 8)]
        self.assertEqual(len(self.accessorie), 25)

        def saltate(n):                                  # n sedute accessorie con 23 minuti BID del range, una ogni 4
            return [(lato, g, (), sette) for g in self.accessorie[2:2 + 4 * n:4] for lato in ("BID", "ASK")]
        v1, v2 = self.verifica[0].isoformat(), self.verifica[1].isoformat()
        veto = {"soglia": 5.0, "minimo_trade": 50}                      # ogni blocco completo fallisce
        casi = (("20 sedute ammesse prima: controllo", 5, {}, "promossa", []),
                ("19 sedute ammesse prima", 6, {}, "non decidibile", [v1]),
                ("19 sedute ammesse prima e veto accertato", 6, {"veto_blocchi": veto}, "bocciata", [v1]))
        for nome, n, k, esito, senza in casi:
            with self.subTest(caso=nome):
                self.ricomincia()
                modifiche = saltate(n)
                self.assertEqual(len(modifiche), 2 * n)
                for lato, g, togli, fermi in modifiche:
                    self.sostituisci(lato, g, self.giornata(lato, g, togli, fermi), "dati")
                r = self.esegui(self.prepara(**k))
                rec = RV.record_esito(self.riserva, "P1")
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", esito))
                self.assertEqual((rec["lacune"], rec["sedute_non_valutabili"]), ([], []))     # nessuna lacuna
                self.assertEqual(rec["sedute_senza_storia"], senza)
                self.assertEqual(rec["coppie"][0][1:], [None, None] if senza else [rec["coppie"][0][1], 1])
                self.assertEqual(rec["coppie"][1][0], v2)
                self.assertEqual(rec["coppie"][1][2], 1)                  # 20 sedute ammesse prima: opera
                self.assertEqual(self.letture, [("sviluppo", *SVILUPPO), ("verifica", LETTURA, FINE)])
                s = RV.stato(self.riserva)
                self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", esito)])
                self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)   # il consumo resta
                testo = Path(r["rapporto"]).read_text(encoding="utf-8")
                riga = f"- sedute senza la storia nei dati: 1 (prima {v1}), somma e numero ignoti [MISURA]"
                if esito == "non decidibile":
                    self.assertEqual(rec["causa"], f"storia insufficiente nei dati: 1 sedute della verifica con meno "
                                                   f"di 20 sedute ammesse prima (prima {v1})")
                if esito == "bocciata":
                    self.assertEqual(rec["causa"], "veto: blocchi")
                self.assertEqual(riga in testo.splitlines(), bool(senza))
                self.assertEqual(testo, EV.rapporto_da_record(rec))

    def test_109_minuto_senza_scambi_su_un_lato_solo_e_lacuna(self):
        g = self.verifica[300]
        for lato in ("BID", "ASK"):
            with self.subTest(lato=lato):
                r, rec = self.esito_con([(lato, g, (), ["10:00"])])
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": lato,
                                                  "causa": "senza scambi su un solo lato", "prima_delle_0845": False, "tocca_lo_storico": False}])
                self.assertEqual(r["esito"], "non decidibile")

    def test_109_minuto_senza_scambi_su_entrambi_i_lati_non_e_lacuna(self):
        g = self.verifica[300]
        r, rec = self.esito_con([("BID", g, (), ["08:10", "10:00"]), ("ASK", g, (), ["08:10", "10:00"])])
        self.assertEqual((rec["lacune"], rec["sedute_non_valutabili"]), ([], []))
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))

    # #155 (02/12, sonda di Claude per DGS-26 Q4 «una barra duplicata non compensa un minuto mancante»): un file della
    # finestra con i byte del manifesto ma NON decodificabile (minuto ripetuto, OHLC incoerente, flusso troncato) si
    # scopre solo alla lettura, dopo l'autorizzazione. DGS-26 Q3: un errore d'integrità mantiene l'arresto I:
    # «non decidibile», consumo conservato, causa con lato e giorno, SENZA prezzi nel record e nel rapporto (#73).
    # Prima: ErroreDati usciva come «RIFIUTATA prima dell'autorizzazione o della lettura», codice 2, autorizzazione
    # senza esito, e ogni nuovo tentativo rileggeva la finestra
    def non_decodificabile(self, lato, g, come):
        import lzma
        from datetime import datetime, time as ora_, timezone
        mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)

        def sec(h, m):
            return int((M.O._utc(g, ora_(h, m)) - mezzanotte).total_seconds())
        spread = 0 if lato == "BID" else M.SPREAD
        rec = []
        for s, o, c, lo, hi, v in M._minuti(g, True):
            if come == "ripetuto" and s == sec(8, 10):
                continue                                   # manca il minuto delle 08:10 ...
            if come == "ohlc" and s == sec(10, 0):
                lo, hi = hi + 50, lo - 50                  # minimo sopra il massimo
            rec.append(M.DK.RECORD.pack(s, o + spread, c + spread, lo + spread, hi + spread, v))
            if come == "ripetuto" and s == sec(8, 9):
                rec.append(rec[-1])                        # ... e quello delle 08:09 compare due volte
        corpo = lzma.compress(b"".join(rec), format=lzma.FORMAT_ALONE)
        return corpo[:-7] if come == "troncato" else corpo

    def test_155_file_non_decodificabile_dopo_l_autorizzazione_e_I(self):
        g = self.verifica[300]
        for lato, come, parola in (("ASK", "ripetuto", "minuto ripetuto"), ("BID", "ohlc", "OHLC incoerente"),
                                   ("ASK", "troncato", "file compresso danneggiato")):
            with self.subTest(come=come):
                self.ricomincia()
                self.sostituisci(lato, g, self.non_decodificabile(lato, g, come), "dati")   # registro coerente
                r = self.esegui(self.prepara())
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("file difforme", "non decidibile"))
                s = RV.stato(self.riserva)
                self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "non decidibile")])
                self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)   # il consumo resta
                self.assertEqual(self.chiamate, ["sviluppo", "verifica"])
                self.assertEqual(self.eventi(), ["prenotazione", "autorizzazione", "esito"])
                causa = RV.record_esito(self.riserva, "P1")["causa"]
                # DGS-27 Q1: causa a categoria fissa, lato e data; nessun testo libero dell'eccezione (03/12)
                self.assertEqual(causa, f"file difforme: {lato} {g.isoformat()}: file non decodificabile ({parola})")
                self.assertNotRegex(causa, r"\d+\.\d+")                    # nessun prezzo (#73)
                self.assertIn(causa, Path(r["rapporto"]).read_text(encoding="utf-8"))   # la stessa causa, ripulita

    def test_155_ask_identico_al_bid_dopo_l_autorizzazione_e_I(self):
        # #155 (02/12): un giorno della finestra con l'ASK identico al BID (#126), registro coerente: con gli stessi
        # byte autorizzati non si rimedia, quindi arresto I e non un fermo senza esito
        g = self.verifica[300]
        corpo = (self.cache / "XAUUSD" / f"{g.isoformat()}.bi5").read_bytes()
        self.sostituisci("ASK", g, corpo, "dati")
        r = self.esegui(self.prepara())
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("file difforme", "non decidibile"))
        self.assertEqual([(a["id"], a["esito"]) for a in RV.stato(self.riserva)["aperture"]], [("P1", "non decidibile")])
        causa = RV.record_esito(self.riserva, "P1")["causa"]
        self.assertIn(f"ASK identico al BID in 1 giorni ({g.isoformat()})", causa)
        self.assertEqual(self.chiamate, ["sviluppo", "verifica"])

    def test_senza_lacune_traccia_vuota_e_promossa(self):
        scheda = self.prepara()
        r = self.esegui(scheda)
        self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
        rec = RV.record_esito(self.riserva, "P1")
        self.assertEqual((rec["lacune"], rec["sedute_non_valutabili"]), ([], []))



class TestContraddittorio162(Percorso):
    """#162 (G1-05), D-71 (3), `piano/REGOLE-V2-GIRO1.md` §3, dal processo intero. Un minuto con BID e ASK e l'ASK sotto
    il BID su almeno una componente è contraddittorio:
    - prima dell'ingresso, se serve al range, allo spread dello storico, al segnale o all'ingresso, è una voce delle
      lacune («minuto contraddittorio», lato «BID e ASK»): la seduta non è valutabile e lo storico segue #158;
    - a posizione aperta il trade resta registrato con esito indeterminato: la seduta resta fra le impegnate con somma e
      numero ignoti, il verdetto è «non decidibile» salvo un veto già accertato su blocchi completi, il consumo resta;
    - il record e il rapporto elencano i trade indeterminati e i minuti contraddittori, senza prezzi (spirito di #73).
    C-05 nel mercato sintetico (prezzi in millesimi nelle barre): ingresso ASK 1.203,3 + 0,10 = 1.203,4, stop 1.197,5,
    floor(500 / (1.203,4 − 1.197,3 + 0,07)) = 81 once; dalle 08:46 alle 09:09 il prezzo resta a 1.203; alle 09:10 il BID
    scende a 1.195 (uscita 1.197,5 − 0,2 = 1.197,3: 81 × (−6,1 − 0,07) / 500 = −0,99954 R); dalle 09:11 il prezzo è a
    1.213, oltre il target 1.212,25. Prima: con un estremo ASK sotto quello BID alle 09:10 il minuto si saltava e il
    trade chiudeva al target alle 09:11 (+1,42236 R): la verifica restava «promossa». Il costruttore conosce il prezzo
    vero (lo stop); l'esecutore vede solo la barra contraddittoria."""

    FERMO = {f"{h:02d}:{m:02d}": (M.P + 3_000, M.P + 3_000, M.P + 2_900, M.P + 3_100)
             for h, m in [(8, x) for x in range(46, 60)] + [(9, x) for x in range(10)]}
    C05 = {**FERMO, "09:10": (1_202_000, 1_196_000, 1_195_000, 1_202_500)}       # apertura, chiusura, minimo, massimo
    ROTTURE = {"massimo": {"09:10": (1_202_300, 1_196_300, 1_195_300, 1_202_400)},
               "minimo": {"09:10": (1_202_300, 1_196_300, 1_194_900, 1_202_800)}}
    DOPO_L_USCITA = {"10:00": (M.P + 13_300, M.P + 13_300, M.P + 12_800, M.P + 13_400)}   # minimo ASK sotto il BID

    def setUp(self):
        super().setUp()
        self.verifica = EV.sedute(INIZIO, FINE)

    def ricomincia(self):
        """Registri e cache nuovi per un sotto-caso (come in TestLacuneNeiDati, senza ripetere setUp)."""
        self._n = getattr(self, "_n", 0) + 1
        base = self.d / f"caso_{self._n}"
        base.mkdir()
        self.registro, self.riserva = base / "registro_prove.json", base / "riserva.json"
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        self.cache = base / "cache_copia"
        shutil.copytree(CACHE["cache"], self.cache)
        self.chiamate.clear()

    @staticmethod
    def sostituisci(cache, lato, g, corpo):
        """Scrive un file diverso per il giorno `g` e aggiorna in modo COERENTE la sua riga nel registro."""
        import csv
        import hashlib
        cartella = "XAUUSD" if lato == "BID" else "XAUUSD_ASK"
        (cache / cartella / f"{g.isoformat()}.bi5").write_bytes(corpo)
        reg = cache / f"registro_scaricamento_XAUUSD_{lato}.csv"
        with open(reg, newline="", encoding="utf-8") as f:
            righe = list(csv.DictReader(f))
        for r in righe:
            if r["giorno"] == g.isoformat():
                r.update(esito="dati", byte=len(corpo), sha256=hashlib.sha256(corpo).hexdigest())
        with open(reg, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=M.CAMPI)
            w.writeheader()
            w.writerows(righe)

    def giornata(self, cache, g, bid=None, ask=None):
        """La giornata vinta del mercato sintetico con le barre BID `bid` e ASK `ask` cambiate: {«hh:mm» di Londra:
        (apertura, chiusura, minimo, massimo)} in millesimi; l'ASK di un minuto non dato è il BID + 0,300. Ogni barra
        resta coerente sul proprio lato (il decodificatore rifiuta un OHLC incoerente)."""
        from datetime import datetime, timezone
        bid, ask = bid or {}, ask or {}
        mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
        rb, ra = [], []
        for s, o, c, lo, hi, v in M._minuti(g, True):
            hhmm = (mezzanotte + timedelta(seconds=s)).astimezone(M.O.LONDRA).strftime("%H:%M")
            b = bid.get(hhmm, (o, c, lo, hi))
            rb.append((s, *b, v))
            ra.append((s, *ask.get(hhmm, tuple(x + M.SPREAD for x in b)), v))
        for lato, record in (("BID", rb), ("ASK", ra)):
            self.sostituisci(cache, lato, g, M._bi5(record))

    def esito_con(self, modifiche, **k):
        """`modifiche`: (seduta, barre BID, barre ASK); registri e cache nuovi. (risultato, record)."""
        self.ricomincia()
        for g, bid, ask in modifiche:
            self.giornata(self.cache, g, bid, ask)
        r = self.esegui(self.prepara(**k))
        return r, RV.record_esito(self.riserva, "P1")

    def eventi(self):
        return [e["tipo"] for e in json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]]

    @staticmethod
    def righe_162(testo):
        return [x for x in testo.splitlines() if "indeterminato" in x or "contraddittori" in x]

    def test_c05_controllo_dati_integri_e_minuto_dopo_l_uscita(self):
        """Controllo: con dati integri lo stop delle 09:10 è accertato (−0,99954 R) e la verifica resta promossa; un minuto
        contraddittorio alle 10:00, dopo l'uscita, non cambia nulla, ma si censisce senza funzioni. Le voci già esistenti
        erano giuste anche prima; quelle nuove del record mancavano."""
        g = self.verifica[300]
        r, rec = self.esito_con([(g, self.C05, self.DOPO_L_USCITA)])
        with self.subTest(voci="esistenti"):
            self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
            coppia = [c for c in rec["coppie"] if c[0] == g.isoformat()][0]
            self.assertAlmostEqual(coppia[1], -0.99954, places=9)
            self.assertEqual(coppia[2], 1)
            self.assertEqual((rec["lacune"], rec["sedute_non_valutabili"]), ([], []))
        with self.subTest(voci="nuove"):
            self.assertEqual(rec["trade_indeterminati"], [])
            self.assertEqual(rec["minuti_contraddittori"], [{"giorno": g.isoformat(), "minuto": "10:00",
                                                             "componenti": ["minimo"], "funzioni": []}])

    def test_c05_a_posizione_aperta_esito_indeterminato_non_decidibile(self):
        g = self.verifica[300]
        for nome, ask in self.ROTTURE.items():
            with self.subTest(estremo_ask_sotto_il_bid=nome):
                r, rec = self.esito_con([(g, self.C05, ask)])
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "non decidibile"))
                self.assertIn([g.isoformat(), None, None], rec["coppie"])          # né +1,42236 né −0,99954
                self.assertEqual(sum(1 for c in rec["coppie"] if c[1] is None), 1)
                self.assertEqual((rec["lacune"], rec["sedute_non_valutabili"]), ([], []))
                self.assertEqual(rec["trade_indeterminati"],
                                 [{"data": g.isoformat(), "lato": "acquisto", "minuto_contraddittorio": "09:10",
                                   "stato": "posizione aperta, esito indeterminato"}])
                self.assertEqual(rec["minuti_contraddittori"], [{"giorno": g.isoformat(), "minuto": "09:10",
                                                                 "componenti": [nome], "funzioni": ["posizione"]}])
                self.assertIn("esito indeterminato", rec["causa"])
                self.assertIsNone(rec["descrizione_h002"])                 # nessuna misura sui soli esiti noti
                self.assertEqual(self.chiamate, ["sviluppo", "verifica"])
                self.assertEqual(self.eventi(), ["prenotazione", "autorizzazione", "esito"])
                s = RV.stato(self.riserva)
                self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "non decidibile")])
                self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)        # il consumo resta
                righe = self.righe_162(Path(r["rapporto"]).read_text(encoding="utf-8"))
                attese = (f"- trade con esito indeterminato: 1 (primo {g.isoformat()} 09:10",
                          f"- minuti contraddittori: 1 (primo {g.isoformat()} 09:10",
                          "- criteri di H-002: non calcolati, un trade ha l'esito indeterminato")
                self.assertEqual(len(righe), 3, righe)
                for x, inizio in zip(righe, attese):
                    self.assertTrue(x.startswith(inizio), x)
                    self.assertNotRegex(x, r"\d+\.\d+")                                # nessun prezzo (#73)

    def test_prima_dell_ingresso_disciplina_della_lacuna(self):
        """Minuto contraddittorio del range (08:10, prima delle 08:45: la seduta e le 20 successive) o dell'ingresso
        (08:45, dopo il minuto dello spread delle 08:30: solo la seduta). Prima: nessuna lacuna, il trade si faceva."""
        g = self.verifica[300]
        casi = (("08:10", (M.P + 300, M.P + 300, M.P - 2_600, M.P + 2_800), "range", True, 321),
                ("08:45", (M.P + 3_300, M.P + 3_300, M.P + 2_800, M.P + 3_400), "ingresso", False, 301))
        for hhmm, barra, funzione, prima, fino in casi:
            with self.subTest(minuto=hhmm):
                r, rec = self.esito_con([(g, None, {hhmm: barra})])
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "non decidibile"))
                self.assertEqual(rec["lacune"], [{"giorno": g.isoformat(), "lato": "BID e ASK",
                                                  "causa": "minuto contraddittorio", "prima_delle_0845": prima,
                                                  "tocca_lo_storico": prima}])
                attese = [x.isoformat() for x in self.verifica[300:fino]]
                self.assertEqual(rec["sedute_non_valutabili"], attese)
                self.assertEqual([c for c in rec["coppie"] if c[1] is None], [[x, None, None] for x in attese])
                self.assertEqual(rec["trade_indeterminati"], [])
                self.assertEqual(rec["minuti_contraddittori"], [{"giorno": g.isoformat(), "minuto": hhmm,
                                                                 "componenti": ["minimo"], "funzioni": [funzione]}])
                self.assertIn("minuto contraddittorio", rec["causa"])

    def test_veto_accertato_o_no_con_esiti_indeterminati(self):
        """Un veto accertato su blocchi completi indipendenti dall'anomalia prevale (bocciata); con un esito
        indeterminato in ogni blocco il veto non è accertato (non decidibile). Prima: 4 blocchi completi, bocciata."""
        veto = {"soglia": 5.0, "minimo_trade": 50}
        rotta = self.ROTTURE["minimo"]
        r, rec = self.esito_con([(self.verifica[900], self.C05, rotta)], veto_blocchi=veto)
        self.assertEqual((r["esito"], rec["causa"]), ("bocciata", "veto: blocchi"))
        self.assertEqual([x["data"] for x in rec["trade_indeterminati"]], [self.verifica[900].isoformat()])
        idx = (100, 350, 600, 850)
        r, rec = self.esito_con([(self.verifica[i], self.C05, rotta) for i in idx], veto_blocchi=veto)
        self.assertEqual(r["esito"], "non decidibile")
        self.assertEqual([x["data"] for x in rec["trade_indeterminati"]], [self.verifica[i].isoformat() for i in idx])

    def test_screening_fermo_su_un_esito_indeterminato_nello_sviluppo(self):
        """Lo screening non accetta coppie ignote (`V.screening`): un trade a esito indeterminato nei dati di sviluppo
        ferma prima del manifesto della finestra e dell'autorizzazione, senza consumo e senza tentativo. Prima: il
        minuto si saltava e lo screening contava +1,42236 R."""
        self.ricomincia()
        self.cache_sv = self.d / "sviluppo_copia"
        shutil.copytree(CACHE["sviluppo"], self.cache_sv)
        g = EV.sedute(date(2024, 3, 1), date(2024, 3, 31))[5]
        self.giornata(self.cache_sv, g, self.C05, self.ROTTURE["massimo"])
        scheda = self.prepara()
        prima = self.riserva.read_bytes()
        with self.assertRaisesRegex(ValueError, f"screening non calcolabile: seduta {g.isoformat()}: esito indeterminato"):
            self.esegui(scheda)
        self.assertEqual((self.chiamate, self.riserva.read_bytes()), (["sviluppo"], prima))


class TestCriterioContraddittorio162(unittest.TestCase):
    """#162, D-71 (3): le voci «minuto contraddittorio» di `lacune_nei_dati` per i minuti contraddittori prima
    dell'ingresso (funzioni da `orb_londra.prepara`), con il criterio delle lacune: prima delle 08:45 oppure fino al
    minuto dello spread, o spread indisponibile, tocca lo storico. Il censimento del record e le coppie."""

    def setUp(self):
        self.sedute = M.sedute(date(2011, 1, 3), M.fine_per_sedute(date(2011, 1, 3), 60))
        self.k = self.sedute[30]
        self.par = EV.VARIANTI["V-T"]

    @staticmethod
    def rompi(ask, bid, g, hhmm, indice=2):
        """La componente `indice` dell'ASK del minuto «hh:mm» di Londra sotto quella BID."""
        from datetime import time as ora_
        t = M.O._utc(g, ora_(*map(int, hhmm.split(":"))))
        a = list(ask[t])
        a[indice] = bid[t][indice] - 0.0001
        ask[t] = tuple(a)
        return t

    def esito(self, rotti, fermi_dalle_0830=0, tutti_non_eseguibili=False):
        bid, ask, reg = TestConfineDelloStorico.dati(self, self.sedute, self.k, fermi_dalle_0830, (),
                                                     tutti_non_eseguibili)
        for hhmm in rotti:
            self.rompi(ask, bid, self.k, hhmm)
        contr = EV.contraddittori_prima_dell_ingresso(EV.O.prepara(bid, ask, self.par))
        lac = EV.lacune_nei_dati(bid, ask, self.sedute, reg, contr)
        return lac, EV.non_valutabili(lac, self.sedute, self.sedute, 20)

    def test_criterio_prima_delle_0845_o_fino_al_minuto_dello_spread(self):
        k, s = self.k, self.sedute
        casi = (("range 08:10", ["08:10"], 0, (True, True), s[30:51]),
                ("chiusura della candela del segnale 08:44", ["08:44"], 0, (True, True), s[30:51]),
                ("ingresso 08:45, spread delle 08:30", ["08:45"], 0, (False, False), [k]),
                ("spread 08:45, con 08:30–08:44 senza scambi", ["08:45"], 15, (False, True), s[30:51]),
                ("due minuti: conta il primo", ["08:45", "08:44"], 0, (True, True), s[30:51]))
        for nome, rotti, fermi, (prima, tocca), nv in casi:
            with self.subTest(caso=nome):
                lac, out = self.esito(rotti, fermi)
                self.assertEqual(lac, [{"giorno": k.isoformat(), "lato": "BID e ASK", "causa": "minuto contraddittorio",
                                        "prima_delle_0845": prima, "tocca_lo_storico": tocca}])
                self.assertEqual(out, nv)

    def test_controllo_minuti_non_usati_prima_dell_ingresso(self):
        """Controllo: 08:40 (dopo il minuto dello spread, fuori dal range, non chiude una candela, non è l'ingresso) e
        10:00 (dopo l'uscita al target delle 08:46): nessuna voce."""
        for rotti in (["08:40"], ["10:00"]):
            with self.subTest(minuti=rotti):
                self.assertEqual(self.esito(rotti), ([], []))

    def test_senza_spread_in_sessione_due_voci(self):
        """Ogni minuto dalle 08:30 alle 16:44 contraddittorio: «spread indisponibile» (#159) e «minuto contraddittorio»
        (dalle 08:30 ognuno poteva dare lo spread; il primo, alle 08:30, è prima delle 08:45); la seduta e le 20
        successive. Errore di Claude nella prima stesura: attendevo «prima_delle_0845» falso. Con 08:30–08:44 senza
        scambi su entrambi i lati il primo è alle 08:45: tocca lo storico perché lo spread manca."""
        for fermi, prima in ((0, True), (15, False)):
            with self.subTest(fermi_dalle_0830=fermi):
                lac, nv = self.esito([], fermi, tutti_non_eseguibili=True)
                self.assertEqual([(x["causa"], x["prima_delle_0845"], x["tocca_lo_storico"]) for x in lac],
                                 [("spread indisponibile", False, True), ("minuto contraddittorio", prima, True)])
                self.assertEqual(nv, self.sedute[30:51])

    def test_censimento_nelle_sedute_del_calendario(self):
        """Ogni minuto contraddittorio delle sedute del calendario nella sessione 08:00–16:45, una volta, con componenti e
        funzioni: anche in una seduta non ammessa allo storico (23 minuti del range) e nel minuto che rende indeterminato
        un trade («posizione»); non alle 07:59 né alle 16:45."""
        from datetime import time as ora_
        k, j, m = self.k, self.sedute[40], self.sedute[35]
        bid, ask, _ = TestConfineDelloStorico.dati(self, self.sedute, k)
        for minuto in range(1, 8):                                        # j: 23 minuti del range, non ammessa
            t = M.O._utc(j, ora_(8, minuto))
            del bid[t], ask[t]
        for hhmm in ("07:59", "16:45"):                                    # fuori dalla sessione
            t = M.O._utc(k, ora_(*map(int, hhmm.split(":"))))
            bid[t], ask[t] = (1201.0, 1201.0, 1201.0, 1201.0), (1200.9, 1200.9, 1200.9, 1200.9)
        self.rompi(ask, bid, k, "08:10")
        self.rompi(ask, bid, k, "10:00", 1)
        self.rompi(ask, bid, j, "09:00", 0)
        t_m = self.rompi(ask, bid, m, "08:46")                             # la posizione è aperta: target alle 08:46
        giorni = EV.O.prepara(bid, ask, self.par)
        tr = EV.O.trade(giorni, self.par)
        indeterminati = [x for x in tr if x["r"] is None]
        self.assertEqual([(x["data"], x["minuto_contraddittorio"]) for x in indeterminati], [(m, t_m)])
        self.assertEqual(EV.minuti_contraddittori(bid, ask, self.sedute, giorni, indeterminati),
                         [{"giorno": k.isoformat(), "minuto": "08:10", "componenti": ["minimo"], "funzioni": ["range"]},
                          {"giorno": k.isoformat(), "minuto": "10:00", "componenti": ["massimo"], "funzioni": []},
                          {"giorno": m.isoformat(), "minuto": "08:46", "componenti": ["minimo"],
                           "funzioni": ["posizione"]},
                          {"giorno": j.isoformat(), "minuto": "09:00", "componenti": ["apertura"], "funzioni": []}])

    def test_coppie_rifiutano_un_esito_indeterminato(self):
        """Nessuna somma sui soli esiti noti: una seduta con un trade a esito indeterminato non ha coppia (prima:
        TypeError); un trade fuori dalle sedute chieste non conta."""
        g = date(2011, 1, 4)
        tr = [{"data": g, "lato": "acquisto", "r": None, "motivo": EV.O.INDETERMINATO}]
        with self.assertRaisesRegex(ValueError, f"seduta {g.isoformat()}: esito indeterminato"):
            EV.coppie(tr, [g])
        self.assertEqual(EV.coppie(tr, [date(2011, 1, 5)]), [(0, 0)])


class TestStoriaImpegnata163(Percorso):
    """#163 (G1-06, sonda C-06), D-71, `piano/REGOLE-V2-GIRO1.md` §4: una richiesta strutturalmente insufficiente si
    ferma in F, prima di ogni scrittura e di ogni lettura. Le sedute del calendario impegnato prima della prima seduta
    valutata sono lo storico delle mediane di H-002 e devono essere almeno 20, nella finestra di lettura e nel periodo di
    sviluppo. Oracolo indipendente, contato a mano sul calendario: dal 04/01/2010 (lunedì; in gennaio nessuna chiusura
    dopo il 1°) 0 date accessorie danno 0 sedute, 10 ne danno 8 (4–8 e 11–13), 20 ne danno 15, 25 ne danno 19 (fino a
    venerdì 28), 26 e 27 ne danno 20 (fino a venerdì 29; il 30 è sabato). Nello sviluppo dal 01/01/2024 (lunedì,
    chiuso) 26 date danno 19 sedute (2–5, 8–12, 15–19, 22–26); dall'08/01/2024 ne danno 20."""

    CONTATE_A_MANO = {0: 0, 10: 8, 20: 15, 25: 19, 26: 20, 27: 20}
    SVILUPPO_DA_LUNEDI = ("2024-01-08", "2024-12-31")

    def nuovi_registri(self, nome):
        base = self.d / nome
        base.mkdir()
        self.registro, self.riserva = base / "registro_prove.json", base / "riserva.json"
        RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        self.chiamate.clear()
        self.letture.clear()

    def test_oracolo_contato_senza_il_codice(self):
        """L'oracolo, ricontato senza il calendario del codice: i feriali dal 04/01/2010, che in quel gennaio sono tutti
        sedute, e quelli dello sviluppo senza il 01/01/2024."""
        for k, n in self.CONTATE_A_MANO.items():
            self.assertEqual(sum(1 for i in range(k) if (LETTURA + timedelta(days=i)).weekday() < 5), n)
        self.assertEqual(sum(1 for i in range(1, 26) if (date(2024, 1, 1) + timedelta(days=i)).weekday() < 5), 19)
        self.assertEqual(sum(1 for i in range(26) if (date(2024, 1, 8) + timedelta(days=i)).weekday() < 5), 20)

    def test_c06_storia_impegnata_insufficiente_e_F(self):
        for k in (0, 10, 20, 25):
            n = self.CONTATE_A_MANO[k]
            with self.subTest(date_accessorie=k, sedute=n):
                self.nuovi_registri(f"insufficiente_{k}")
                scheda = self.prepara(fine=M.fine_per_sedute(LETTURA + timedelta(days=k), 1000), date_accessorie=k)
                prima = (self.registro.read_bytes(), self.riserva.read_bytes())
                with self.assertRaisesRegex(ValueError, rf"^storia impegnata insufficiente \(#163\): la finestra di "
                                            rf"lettura dà {n} sedute prima della prima seduta valutata "
                                            rf"\({LETTURA.isoformat()} incluso, "
                                            rf"{(LETTURA + timedelta(days=k)).isoformat()} escluso\), ne servono 20: "
                                            rf"richiesta strutturalmente insufficiente, nessuna scrittura né lettura$"):
                    self.esegui(scheda)
                self.assertEqual(self.chiamate, [])                                      # nessuna lettura
                self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes()), prima)   # niente scritto
                self.assertFalse((self.d / "rapporto_P1.txt").exists())

    def test_c06_storia_impegnata_di_20_sedute_accettata(self):
        for k in (26, 27):
            with self.subTest(date_accessorie=k):
                self.nuovi_registri(f"accettata_{k}")
                fine = M.fine_per_sedute(LETTURA + timedelta(days=k), 1000)
                r = self.esegui(self.prepara(fine=fine, date_accessorie=k, sviluppo=list(self.SVILUPPO_DA_LUNEDI)))
                self.assertEqual((r["esito_tecnico"], r["esito"]), ("completata", "promossa"))
                rec = RV.record_esito(self.riserva, "P1")
                self.assertEqual(rec["sedute_senza_storia"], [])
                self.assertEqual(rec["coppie"][0][0], M.sedute(LETTURA + timedelta(days=k), fine)[0].isoformat())
                self.assertEqual(rec["coppie"][0][2], 1)                  # la prima seduta della verifica opera
                self.assertEqual(self.letture, [("sviluppo", date(2024, 1, 8), date(2024, 12, 31)),
                                                ("verifica", LETTURA, fine)])         # nessuna lettura a ritroso

    def test_sviluppo_con_storia_insufficiente_e_F(self):
        k = 26                                                  # 20 sedute nella lettura, 19 nello sviluppo
        scheda = self.prepara(fine=M.fine_per_sedute(LETTURA + timedelta(days=k), 1000), date_accessorie=k)
        prima = (self.registro.read_bytes(), self.riserva.read_bytes())
        with self.assertRaisesRegex(ValueError, r"^storia impegnata insufficiente \(#163\): il periodo di sviluppo dà "
                                                r"19 sedute prima della prima seduta valutata \(2024-01-01 incluso, "
                                                r"2024-01-27 escluso\), ne servono 20"):
            self.esegui(scheda)
        self.assertEqual(self.chiamate, [])
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes()), prima)


class TestFermi160e161(Percorso):
    """#160 e #161 (D-71, DGS-36 §2, DGS-28 Q2): al fermo il lanciatore dice soltanto ciò che è provato sullo stato
    durevole della prenotazione e su ciò che questa esecuzione ha fatto. Codice 2; nessun esito creato dal fermo; un
    arresto prima della lettura non cancella un'autorizzazione precedente; la ripresa usa la stessa autorizzazione."""

    def main(self, scheda, id_="P1", rapporto=None):
        import contextlib
        import io
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", id_, "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(rapporto or self.d / "r.txt"), "--ora", ORA]
        errore, uscita = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(errore), contextlib.redirect_stdout(uscita):
            rc = EV.main(argomenti)
        return rc, errore.getvalue(), uscita.getvalue()

    def guasto_nella_lettura(self, dopo):
        """Alla lettura della finestra (non dello sviluppo) il file .bi5 numero `dopo` + 1 non si apre, come con
        `chmod 000` da utente senza privilegi (G1-S06b)."""
        conta = C.carica.side_effect
        vera = Path.read_bytes
        letti = []

        def legge(percorso):
            if percorso.suffix == ".bi5":
                if len(letti) == dopo:
                    raise PermissionError(13, "Permission denied (simulato)")
                letti.append(percorso.name)
            return vera(percorso)

        def carica(*a, **k):
            if a[4] != "verifica":
                return conta(*a, **k)
            with mock.patch.object(Path, "read_bytes", legge):
                return conta(*a, **k)
        return mock.patch.object(C, "carica", side_effect=carica), letti

    def voce_che_cade(self, ruolo):
        """La scrittura della voce `ruolo` nel registro delle prove non riesce (disco pieno)."""
        vera = S.registra_esecuzioni

        def registra(registro, ipotesi, voci, ora):
            if any(v["ruolo"] == ruolo for v in voci):
                raise OSError(28, "No space left on device (simulato)")
            return vera(registro, ipotesi, voci, ora)
        return mock.patch.object(S, "registra_esecuzioni", side_effect=registra)

    def autorizzata_senza_esito(self, ruoli=("sviluppo", "verifica")):
        p = RV.prenotazione(self.riserva, "P1")
        self.assertEqual((p["stato"], p["esito"], p["autorizzazione"]["j"]), ("autorizzato", None, 1))
        self.assertEqual([e["tipo"] for e in json.loads(self.riserva.read_text(encoding="utf-8"))["eventi"]],
                         ["prenotazione", "autorizzazione"])
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], list(ruoli))
        self.assertFalse((self.d / "r.txt").exists())

    def ripresa(self, scheda, letture_prima):
        rc, err, out = self.main(scheda)
        self.assertEqual((rc, err), (0, ""))
        self.assertEqual((json.loads(out)["esito_tecnico"], json.loads(out)["esito"]), ("completata", "promossa"))
        self.assertEqual(self.chiamate, letture_prima + ["sviluppo", "verifica"])
        self.assertEqual([(a["id"], a["j"]) for a in RV.stato(self.riserva)["aperture"]], [("P1", 1)])
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])

    def guasto_poi_ripresa(self, dopo):
        scheda = self.prepara()
        guasto, letti = self.guasto_nella_lettura(dopo)
        with guasto:
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out, len(letti)), (2, "", dopo))
        self.assertEqual(err, DGS28 + "[Errno 13] Permission denied (simulato)\n")
        self.assertEqual(self.chiamate, ["sviluppo", "verifica"])          # una sola lettura: nessun nuovo tentativo
        self.autorizzata_senza_esito()
        self.ripresa(scheda, ["sviluppo", "verifica"])

    def test_160_guasto_all_apertura_dal_main(self):
        # #160: dopo l'autorizzazione il primo file della finestra non si apre. Codice 2, testo di DGS-28 e causa;
        # una sola lettura della finestra; eventi conservati, nessun esito; la ripresa completa dalla stessa
        # autorizzazione. Prima: PermissionError fuori dal main (codice 1)
        self.guasto_poi_ripresa(0)

    def test_160_guasto_durante_la_lettura_dal_main(self):
        # #160: come sopra, ma il guasto arriva all'undicesimo file, a lettura avviata
        self.guasto_poi_ripresa(10)

    def test_160_guasto_dopo_l_autorizzazione_prima_della_lettura_dal_main(self):
        # #160: la voce «verifica» non si scrive subito dopo l'autorizzazione di questa esecuzione: la finestra non
        # è stata letta, quindi il testo di DGS-28 («potrebbe essere già stata letta») non è provato. Testo composto
        # da frasi di DGS-28 e DGS-36; codice 2; nessuna lettura; la ripresa completa. Prima: OSError fuori dal main
        scheda = self.prepara()
        with self.voce_che_cade("verifica"):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out), (2, ""))
        self.assertEqual(err, NON_LETTA + "[Errno 28] No space left on device (simulato)\n")
        self.assertEqual(self.chiamate, ["sviluppo"])
        self.autorizzata_senza_esito(ruoli=("sviluppo",))
        self.ripresa(scheda, ["sviluppo"])

    def test_161_ripresa_autorizzata_fermata_prima_della_lettura_dal_main(self):
        # #161 (G1-S06a): dopo un fermo, la ripresa si ferma prima della lettura per N cresciuto o per un'anomalia
        # del manifesto della finestra: testo di DGS-36 per la ripresa interrotta, registri invariati, nessuna
        # lettura della finestra; poi la ripresa pulita completa. Prima: «RIFIUTATA prima dell'autorizzazione…»
        scheda = self.prepara()
        guasto, _ = self.guasto_nella_lettura(0)
        with guasto:
            self.assertEqual(self.main(scheda)[0], 2)
        prima = (self.registro.read_bytes(), self.riserva.read_bytes())
        vero_n = EV.n_globale
        with mock.patch.object(EV, "n_globale", lambda r, d: dict(vero_n(r, d), n_prove=vero_n(r, d)["n_prove"] + 1)):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out), (2, ""))
        self.assertEqual(err, RIPRESA + "'P1' già autorizzata con dati, N, m o impegno diversi: non è una ripetizione "
                                        "tecnica\n")
        vero_m = MF.manifesto

        def manifesto(cartella, mercato, a, b):
            m = vero_m(cartella, mercato, a, b)
            return dict(m, anomalie=m["anomalie"] + ["riga tolta (simulata)"]) if a == LETTURA else m
        with mock.patch.object(MF, "manifesto", manifesto):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out), (2, ""))
        self.assertEqual(err, RIPRESA + "manifesto con anomalie: riga tolta (simulata)\n")
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes()), prima)
        self.assertEqual(self.chiamate, ["sviluppo", "verifica", "sviluppo", "sviluppo"])
        self.autorizzata_senza_esito()
        self.ripresa(scheda, ["sviluppo", "verifica", "sviluppo", "sviluppo"])

    def test_161_esito_registrato_poi_rigenerazione_senza_letture_dal_main(self):
        # #161: l'esito di questa esecuzione è durevole, poi la voce «esito» non si scrive nel registro delle prove.
        # Il fermo lo dice («ESITO REGISTRATO»), non «nessun nuovo esito»; lo stesso comando riconcilia il registro
        # e rigenera il rapporto senza leggere i dati. Prima: OSError fuori dal main
        scheda = self.prepara()
        with self.voce_che_cade("esito"):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out), (2, ""))
        self.assertEqual(err, ESITO + "[Errno 28] No space left on device (simulato)" + SEGUITO_ESITO + "\n")
        self.assertEqual(RV.record_esito(self.riserva, "P1")["esito"], "promossa")
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica"])
        self.assertFalse((self.d / "r.txt").exists())
        self.chiamate.clear()
        rc, err, out = self.main(scheda)
        self.assertEqual((rc, err, json.loads(out)["esito_tecnico"]), (0, "", "rapporto rigenerato"))
        self.assertEqual(self.chiamate, [])
        self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]], ["sviluppo", "verifica", "esito"])
        self.assertEqual((self.d / "r.txt").read_text(encoding="utf-8"),
                         EV.rapporto_da_record(RV.record_esito(self.riserva, "P1")))

    def test_161_rifiuto_preliminare_resta_rifiuto_dal_main(self):
        # Il rifiuto prima dell'autorizzazione resta tale, anche per un guasto dell'ambiente (lo sviluppo non si
        # legge): codice 2, nessuna autorizzazione né lettura della finestra. Prima: OSError fuori dal main
        scheda = self.prepara()
        conta = C.carica.side_effect

        def carica(*a, **k):
            if a[4] == "sviluppo":
                raise PermissionError(13, "Permission denied (simulato)")
            return conta(*a, **k)
        prima = self.riserva.read_bytes()
        with mock.patch.object(C, "carica", side_effect=carica):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out, err), (2, "", RIFIUTO + "[Errno 13] Permission denied (simulato)\n"))
        self.assertEqual(self.riserva.read_bytes(), prima)
        altra = self.d / "altra.md"
        altra.write_text(testo_scheda(contratto("H-T127", seme=99)), encoding="utf-8")
        rc, err, out = self.main(altra)
        self.assertEqual((rc, out, err), (2, "", RIFIUTO + "la prenotazione 'P1' è di un'altra ipotesi o di un'altra "
                                                           "scheda\n"))
        self.assertEqual(self.riserva.read_bytes(), prima)

    def test_161_stato_riletto_prima_di_rilasciare_l_esclusiva(self):
        # Lo stato al fermo si rilegge con l'esclusiva ancora presa: dopo il rilascio un altro processo può già cambiare
        # la prenotazione. Qui il registro della riserva diventa illeggibile proprio al rilascio (un altro attore): il
        # fermo dice ciò che valeva con l'esclusiva (rifiuto preliminare), non «non verificabile». Prima della
        # correzione dell'ordine lo stato si rileggeva dopo il rilascio
        scheda = self.prepara()
        conta = C.carica.side_effect
        vero_flock = EV.fcntl.flock
        integro = self.riserva.read_bytes()

        def carica(*a, **k):
            if a[4] == "sviluppo":
                raise PermissionError(13, "Permission denied (simulato)")
            return conta(*a, **k)

        def flock(f, op):
            if op == EV.fcntl.LOCK_UN and str(getattr(f, "name", "")).endswith(".lettura"):
                self.riserva.write_bytes(b'{"rotto')                              # un altro attore, al rilascio
            return vero_flock(f, op)
        with mock.patch.object(C, "carica", side_effect=carica), mock.patch.object(EV.fcntl, "flock", flock):
            rc, err, out = self.main(scheda)
        self.assertEqual(self.riserva.read_bytes(), b'{"rotto')                   # il rilascio è avvenuto
        self.riserva.write_bytes(integro)
        self.assertEqual((rc, out, err), (2, "", RIFIUTO + "[Errno 13] Permission denied (simulato)\n"))
        rc, err, out = self.main(scheda)                                          # registro ripristinato: completa
        self.assertEqual((rc, err, json.loads(out)["esito"]), (0, "", "promossa"))

    def test_161_registro_della_riserva_sostituito_durante_la_lettura(self):
        # Gli eventi durevoli del lancio corrente contano: se durante la lettura il registro della riserva torna alla
        # versione di prima dell'autorizzazione di questa esecuzione, lo stato durevole smentisce ciò che l'esecuzione
        # ha fatto e non si può dire «rifiuto»: stato non verificabile
        scheda = self.prepara()
        vecchia = self.riserva.read_bytes()
        conta = C.carica.side_effect

        def carica(*a, **k):
            if a[4] == "verifica":
                self.riserva.write_bytes(vecchia)
                raise OSError(5, "Input/output error (simulato)")
            return conta(*a, **k)
        with mock.patch.object(C, "carica", side_effect=carica):
            rc, err, out = self.main(scheda)
        self.assertEqual((rc, out, err), (2, "", NON_VERIFICABILE + "[Errno 5] Input/output error (simulato)\n"))

    def test_161_classificazione_contata_a_mano(self):
        # Oracolo scritto a mano dalla regola (DGS-36 §2, DGS-28 Q2), senza il codice: stato durevole riletto e
        # traccia dell'esecuzione (stato visto all'inizio, autorizzazione, letture della finestra, esclusiva, ancora)
        base = {"stato": None, "autorizzata": False, "letture": 0, "esclusiva": True, "ancora_fallita": False}
        casi = [
            ("illeggibile", {}, "non verificabile"),
            ("illeggibile", {"stato": "autorizzato", "autorizzata": True, "letture": 1}, "non verificabile"),
            ("assente", {}, "rifiuto"),
            ("sconosciuta", {}, "rifiuto"),
            ("prenotato", {}, "rifiuto"),
            ("prenotato", {"stato": "prenotato"}, "rifiuto"),
            ("prenotato", {"esclusiva": False}, "non verificabile"),
            ("prenotato", {"ancora_fallita": True}, "non verificabile"),
            ("prenotato", {"stato": "autorizzato"}, "non verificabile"),
            ("prenotato", {"stato": "prenotato", "autorizzata": True, "letture": 1}, "non verificabile"),
            ("rifiutato", {"esclusiva": False}, "rifiuto"),
            ("rifiutato", {"ancora_fallita": True}, "non verificabile"),
            ("rilasciato", {}, "rifiuto"),
            ("autorizzato", {}, "ripresa interrotta"),
            ("autorizzato", {"esclusiva": False}, "ripresa interrotta"),
            ("autorizzato", {"ancora_fallita": True}, "ripresa interrotta"),
            ("autorizzato", {"stato": "autorizzato"}, "ripresa interrotta"),
            ("autorizzato", {"stato": "autorizzato", "autorizzata": True}, "ripresa interrotta"),
            ("autorizzato", {"stato": "autorizzato", "autorizzata": True, "letture": 1}, "dopo l'autorizzazione"),
            ("autorizzato", {"stato": "prenotato", "autorizzata": True}, "autorizzata, non letta"),
            ("autorizzato", {"stato": "prenotato"}, "autorizzata, non letta"),
            ("autorizzato", {"stato": "prenotato", "autorizzata": True, "letture": 1}, "dopo l'autorizzazione"),
            ("con esito", {}, "ripresa interrotta"),
            ("con esito", {"stato": "autorizzato"}, "ripresa interrotta"),
            ("con esito", {"stato": "prenotato"}, "autorizzata, non letta"),
            ("con esito", {"stato": "prenotato", "autorizzata": True, "letture": 1}, "esito registrato"),
            ("con esito", {"stato": "autorizzato", "autorizzata": True, "letture": 1}, "esito registrato"),
        ]
        for i, (durevole, traccia, atteso) in enumerate(casi):
            with self.subTest(i=i, durevole=durevole, traccia=traccia):
                r = self.d / f"riserva_{i}.json"
                if durevole != "assente":
                    RV.crea(r, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
                if durevole not in ("assente", "sconosciuta", "illeggibile"):
                    RV.prenota(r, "P1", "H-T127", LETTURA, FINE, "0" * 64, ORA)
                if durevole == "rifiutato":
                    RV.rifiuta(r, "P1", 1, 0.025, "quota non collaudata", "prima dell'autorizzazione", "0" * 64, ORA)
                if durevole == "rilasciato":
                    RV.rilascia(r, "P1", ORA, "titolare", "prova")
                if durevole in ("autorizzato", "con esito"):
                    RV.autorizza(r, "P1", 1, "a" * 64, ORA)
                if durevole == "con esito":
                    RV.rendiconta(r, "P1", "promossa", ORA)
                if durevole == "illeggibile":
                    r.write_text("{", encoding="utf-8")
                self.assertEqual(EV.stato_al_fermo(r, "P1", dict(base, **traccia)), atteso)

    def test_161_riserva_non_canonica_non_prova_il_rifiuto(self):
        # Trovato da Claude il 12/12, dopo la CI rossa di de46999: con l'ancoraggio acceso (come dal lanciatore) un
        # fermo che arriva PRIMA dell'ancoraggio, qui --ora errata, con un --riserva che non è il registro canonico
        # non prova nulla sulla prenotazione vera. P1 è autorizzata nel registro canonico; il file indicato è assente,
        # o è una copia vecchia in cui P1 è ancora «prenotata». Prima: «RIFIUTATA prima dell'autorizzazione o della
        # lettura», che nasconde l'autorizzazione precedente (il difetto di #161). Con il registro canonico: «Ripresa
        # interrotta…». In nessun caso si scrive o si legge la finestra
        import contextlib
        import io
        import os
        scheda = self.prepara()
        vecchia = self.d / "copia_vecchia.json"
        shutil.copyfile(self.riserva, vecchia)                                    # P1 ancora «prenotato»
        RV.autorizza(self.riserva, "P1", 1, "h" * 64, ORA)
        radice = self.d / "radice"
        canonica = radice / EV.REL_RISERVA
        canonica.parent.mkdir(parents=True)
        shutil.copyfile(self.riserva, canonica)                                   # P1 autorizzata nel canonico
        assente = self.d / "assente.json"
        causa = "--ora 'ora-errata' non è nel formato AAAA-MM-GGThh:mm:ssZ\n"
        for riserva, attesa in ((assente, NON_VERIFICABILE), (vecchia, NON_VERIFICABILE), (canonica, RIPRESA)):
            with self.subTest(riserva=riserva.name):
                prima = [p.read_bytes() for p in (vecchia, canonica)]
                argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(riserva),
                             "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                             "--rapporto", str(self.d / "r.txt"), "--ora", "ora-errata"]
                errore, uscita = io.StringIO(), io.StringIO()
                with mock.patch.object(EV, "ANCORA_GIT", True), mock.patch.object(EV, "RADICE", radice), \
                        contextlib.redirect_stderr(errore), contextlib.redirect_stdout(uscita):
                    rc = EV.main(argomenti)
                self.assertEqual((rc, uscita.getvalue(), errore.getvalue()), (2, "", attesa + causa))
                self.assertEqual([p.read_bytes() for p in (vecchia, canonica)], prima)
                self.assertFalse(assente.exists())
        self.assertEqual(self.chiamate, [])
        # lo stesso dal classificatore: fuori dal registro canonico nulla è provato, qualunque cosa dica il file (anche
        # una copia autorizzata); il percorso relativo del registro canonico è il registro canonico
        traccia = {"stato": None, "autorizzata": False, "letture": 0, "esclusiva": True, "ancora_fallita": False}
        with mock.patch.object(EV, "ANCORA_GIT", True), mock.patch.object(EV, "RADICE", radice):
            self.assertEqual([EV.stato_al_fermo(Path(r), "P1", traccia) for r in
                              (assente, vecchia, self.riserva, canonica, os.path.relpath(canonica))],
                             ["non verificabile"] * 3 + ["ripresa interrotta"] * 2)


class TestConsegnaDelRapporto164(Percorso):
    """#164 a e b (D-71, DGS-36 §2): impedimento della destinazione già rilevabile → F, prima di ogni scrittura e
    lettura, guardando l'antenato esistente più vicino; impedimento sopravvenuto dopo l'esito durevole → codice 2
    «rapporto non consegnato» in creazione, scrittura temporanea e sostituzione finale, con esito e consumo intatti,
    nessun residuo e rigenerazione R identica senza letture. `.lettura` cartella: fermo controllato prima di leggere."""

    def main(self, scheda, rapporto, os_finto=None):
        import contextlib
        import io
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(rapporto), "--ora", ORA]
        errore, uscita = io.StringIO(), io.StringIO()
        with contextlib.ExitStack() as pila:
            if os_finto is not None:
                pila.enter_context(mock.patch.object(EV, "os", os_finto))
            pila.enter_context(contextlib.redirect_stderr(errore))
            pila.enter_context(contextlib.redirect_stdout(uscita))
            rc = EV.main(argomenti)
        return rc, errore.getvalue(), uscita.getvalue()

    def os_che_cade(self, **cadute):
        import os
        import types
        finto = types.SimpleNamespace(**{k: getattr(os, k) for k in dir(os) if not k.startswith("__")})
        for nome, errore in cadute.items():
            setattr(finto, nome, lambda *a, _e=errore, **k: (_ for _ in ()).throw(_e))
        return finto

    def test_164a_cartella_in_sola_lettura_F(self):
        # #164a (G1-S06c, da utente senza privilegi): l'antenato esistente più vicino non è scrivibile. F prima di
        # ogni scrittura e lettura; registri invariati. Il test simula `os.access` (da root ogni cartella è scrivibile)
        import os
        scheda = self.prepara()
        chiusa = self.d / "chiusa"
        chiusa.mkdir()
        vera = os.access
        finto = self.os_che_cade()
        finto.access = lambda p, modo, *a, **k: False if Path(p) == chiusa else vera(p, modo, *a, **k)
        prima = (self.registro.read_bytes(), self.riserva.read_bytes())
        rc, err, out = self.main(scheda, chiusa / "sotto" / "r.txt", finto)
        self.assertEqual((rc, out), (2, ""))
        self.assertEqual(err, f"{RIFIUTO}la cartella del rapporto {chiusa / 'sotto'} non si può creare: {chiusa} non "
                              f"è scrivibile\n")
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes(), self.chiamate), prima + ([],))
        rc, err, out = self.main(scheda, chiusa / "r.txt", finto)                  # la madre esiste, chiusa
        self.assertEqual((rc, out, err), (2, "", f"{RIFIUTO}la cartella del rapporto {chiusa} non è scrivibile\n"))
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes(), self.chiamate), prima + ([],))

    def test_164a_consegna_che_cade_dopo_l_esito_poi_R(self):
        # #164a: l'impedimento arriva dopo l'esito durevole, nella creazione della cartella (un file comparso al suo
        # posto durante la lettura), nella creazione del file temporaneo, nella scrittura temporanea o nella
        # sostituzione finale. Codice 2 «rapporto non consegnato», esito e consumo intatti, nessun residuo (né file
        # temporanei né le due cartelle create per la consegna); riparata la destinazione, R identica senza letture.
        # Prima, per la creazione: codice 1
        import tempfile
        vero_mkstemp = tempfile.mkstemp
        for fase in ("creazione", "file temporaneo", "scrittura temporanea", "sostituzione finale"):
            with self.subTest(fase=fase):
                self.registro.unlink(missing_ok=True)
                self.riserva.unlink()
                RV.crea(self.riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
                scheda = self.prepara()
                base = self.d / fase.replace(" ", "_")
                base.mkdir()
                rapporto = base / "uscita" / "sotto" / "r.txt"
                finto = None
                conta = C.carica.side_effect

                def mkstemp(*a, **k):
                    if fase == "file temporaneo" and k.get("dir") is not None and Path(k["dir"]) == rapporto.parent:
                        raise OSError(28, "No space left on device (simulato)")
                    return vero_mkstemp(*a, **k)

                def carica(*a, **k):
                    if a[4] == "verifica" and fase == "creazione":
                        (base / "uscita").write_text("comparso durante la lettura", encoding="utf-8")
                    return conta(*a, **k)
                if fase == "scrittura temporanea":
                    finto = self.os_che_cade(fsync=OSError(5, "Input/output error (simulato)"))
                if fase == "sostituzione finale":
                    finto = self.os_che_cade(replace=OSError(28, "No space left on device (simulato)"))
                self.chiamate.clear()
                with mock.patch.object(C, "carica", side_effect=carica), \
                        mock.patch.object(EV.tempfile, "mkstemp", side_effect=mkstemp):
                    rc, err, out = self.main(scheda, rapporto, finto)
                self.assertEqual((rc, out), (2, ""))
                self.assertTrue(err.startswith(f"ESITO REGISTRATO, rapporto non consegnato: {rapporto}: "), err)
                self.assertTrue(err.endswith(". Riparare la destinazione e rilanciare lo stesso comando: il rapporto "
                                             "si rigenera dal record, senza leggere i dati\n"), err)
                s = RV.stato(self.riserva)
                self.assertEqual([(a["id"], a["esito"]) for a in s["aperture"]], [("P1", "promossa")])
                self.assertEqual(s["giorni"]["consumato"], (FINE - LETTURA).days + 1)
                self.assertEqual([e["ruolo"] for e in S.leggi(self.registro)["esecuzioni"]],
                                 ["sviluppo", "verifica", "esito"])
                if fase == "creazione":
                    self.assertEqual(sorted(x.name for x in base.iterdir()), ["uscita"])
                    self.assertTrue((base / "uscita").is_file())
                    (base / "uscita").unlink()                            # riparazione della destinazione
                else:
                    self.assertEqual(sorted(x.name for x in base.iterdir()), [])   # nemmeno le cartelle create
                self.chiamate.clear()
                rc, err, out = self.main(scheda, rapporto)
                self.assertEqual((rc, err, json.loads(out)["esito_tecnico"]), (0, "", "rapporto rigenerato"))
                self.assertEqual(self.chiamate, [])
                self.assertEqual(rapporto.read_text(encoding="utf-8"),
                                 EV.rapporto_da_record(RV.record_esito(self.riserva, "P1")))
                self.assertEqual(sorted(x.name for x in rapporto.parent.iterdir()), ["r.txt"])

    def test_164b_lettura_che_e_una_cartella(self):
        # #164b: `.lettura` è una cartella. Fermo controllato con codice 2 prima di ogni lettura, registri invariati,
        # nessuna cancellazione; con la prenotazione già autorizzata, ripresa interrotta. Tolta la cartella, completa.
        # Anche una coda (FIFO) al posto del file si ferma subito, senza aprirla: la prova tiene aperto un lettore, così
        # un'apertura (se ci fosse) non resterebbe appesa e si vedrebbe nell'esito
        import os
        scheda = self.prepara()
        lettura = self.riserva.with_name(self.riserva.name + ".lettura")
        causa = (f"esclusiva di lettura non utilizzabile: {lettura} non è un file regolare: nessuna lettura né "
                 f"scrittura, nessuna cancellazione. Verificare che nessun'altra verifica sia in corso, ripristinare il "
                 f"file e rilanciare\n")
        lettura.mkdir()
        prima = (self.registro.read_bytes(), self.riserva.read_bytes())
        rc, err, out = self.main(scheda, self.d / "r.txt")
        self.assertEqual((rc, out, err), (2, "", NON_VERIFICABILE + causa))
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes(), self.chiamate), prima + ([],))
        self.assertTrue(lettura.is_dir())
        lettura.rmdir()
        os.mkfifo(lettura)
        lettore = os.open(lettura, os.O_RDONLY | os.O_NONBLOCK)
        try:
            rc, err, out = self.main(scheda, self.d / "r.txt")
        finally:
            os.close(lettore)
        self.assertEqual((rc, out, err), (2, "", NON_VERIFICABILE + causa))
        lettura.unlink()
        conta = C.carica.side_effect

        def carica(*a, **k):
            if a[4] == "verifica":
                raise OSError(5, "Input/output error (simulato)")
            return conta(*a, **k)
        with mock.patch.object(C, "carica", side_effect=carica):
            self.assertEqual(self.main(scheda, self.d / "r.txt")[0], 2)        # autorizzata, senza esito
        lettura.unlink()
        lettura.mkdir()
        prima = (self.registro.read_bytes(), self.riserva.read_bytes())
        rc, err, out = self.main(scheda, self.d / "r.txt")
        self.assertEqual((rc, out, err), (2, "", RIPRESA + causa))
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes()), prima)
        lettura.rmdir()
        self.chiamate.clear()
        with mock.patch.object(EV, "open", create=True, side_effect=OSError(13, "Permission denied (simulato)")):
            rc, err, out = self.main(scheda, self.d / "r.txt")      # l'esclusiva non si apre: stesso fermo, nessuna
        self.assertEqual((rc, out, err), (2, "", RIPRESA + "[Errno 13] Permission denied (simulato)\n"))  # lettura
        self.assertEqual((self.registro.read_bytes(), self.riserva.read_bytes(), self.chiamate), prima + ([],))
        rc, err, out = self.main(scheda, self.d / "r.txt")
        self.assertEqual((rc, err, json.loads(out)["esito"]), (0, "", "promossa"))


class TestContrattoVersione2(Percorso):
    """D-72: dal processo, una scheda sigillata e prenotata che dichiara le regole della versione 1 si rifiuta prima
    dell'autorizzazione e di ogni lettura: codice 2, registri invariati. Prima del 14/12 il codice la accettava."""

    def main(self, scheda):
        import contextlib
        import io
        argomenti = ["--scheda", str(scheda), "--registro", str(self.registro), "--riserva", str(self.riserva),
                     "--prenotazione", "P1", "--cache", str(self.cache), "--cache-sviluppo", str(self.cache_sv),
                     "--rapporto", str(self.d / "r.txt"), "--ora", ORA]
        errore, uscita = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(errore), contextlib.redirect_stdout(uscita):
            rc = EV.main(argomenti)
        return rc, errore.getvalue(), uscita.getvalue()

    def test_scheda_della_versione_1_rifiutata_dal_main(self):
        scheda = self.prepara(dati_indispensabili=DATI_INDISPENSABILI_V1)
        prima = (self.riserva.read_bytes(), self.registro.read_bytes())
        rc, err, out = self.main(scheda)
        self.assertEqual((rc, out, err), (2, "", RIFIUTO + "contratto H-003 non valido: dati indispensabili diversi "
                                                           "dalla regola applicata dal codice (D-63)\n"))
        self.assertEqual((self.riserva.read_bytes(), self.registro.read_bytes()), prima)
        self.assertEqual(self.chiamate, [])
        self.assertFalse((self.d / "r.txt").exists())

    def test_scheda_della_versione_2_completa_dal_main(self):
        rc, err, out = self.main(self.prepara())
        self.assertEqual((rc, err, json.loads(out)["esito"]), (0, "", "promossa"))


if __name__ == "__main__":
    unittest.main()
