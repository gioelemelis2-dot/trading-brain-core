"""Esecutore ORDINARIO della verifica sulla riserva (#127; DGS-14; DGS-15 punti 2–4), 22/11/2026.

Sostituisce, per la verifica, il percorso di `esegui_h002` (che non usa né il registro della riserva né il metro
D-31). La scheda deve essere conforme al modello H-003: un blocco ```json contratto-h003``` con il disegno
dichiarato prima del sigillo. La vecchia scheda di H-002 non ce l'ha ed è rifiutata prima di ogni autorizzazione.

Ordine, con i rifiuti PRIMA di ogni lettura dei dati:
 1. contratto della scheda (SchedaNonConforme);
 2. prenotazione: stessa ipotesi, stessa impronta della scheda. Se l'esito è già registrato, è una RIPRESA: si
    controlla che scheda, codice, variante, seme e finestra siano identici e si rigenera il rapporto dal record,
    senza leggere nulla;
 3. sigillo della scheda e del codice (impronte di tutti i file eseguibili);
 4. finestra: la prenotazione è la finestra di LETTURA; le prime `date_accessorie` sono storia (mediane), la
    verifica è il resto e deve contenere esattamente `sedute` sedute (D-37). Le date accessorie devono dare almeno 20
    sedute di storia del calendario, nella lettura e nello sviluppo (#163, D-71): altrimenti la richiesta è
    strutturalmente insufficiente e si ferma qui, senza scritture né letture;
 5. quota: j e α_j previsti dal registro; diversa da 2,5% (la sola collaudata) → rifiuto durevole (D-50);
 6. screening sullo sviluppo (D-36, D-47), registrato nel registro delle prove;
 7. manifesto della finestra (insieme atteso contro registro dello scaricamento): anomalie → nessuna autorizzazione;
 8. autorizzazione con l'impegno (scheda, codice, metro, finestra, registri, elenco con impronte, N, quota,
    variante, seme) e il ricontrollo della quota sotto il blocco: se un'altra apertura è arrivata prima, rifiuto;
 9. lettura con i byte verificati file per file; un file difforme dà un esito tecnico registrato, e il consumo resta;
10. coppie giornaliere (S, K) per seduta, veto per blocchi, verdetto D-31 con N dal registro canonico; una seduta
    non valutabile (lacuna, o minuto contraddittorio prima dell'ingresso), senza 20 sedute ammesse prima nei dati letti
    (#163, riga 13) o con un trade a esito indeterminato (minuto contraddittorio a posizione aperta, #162) resta fra le
    impegnate con somma e numero ignoti;
11. esito e record nel registro della riserva, esito nel registro delle prove, rapporto tipizzato dal record.
I criteri di H-002 compaiono solo come descrizione: il verdetto è D-31.

Un fermo (codice 2) rilegge lo stato durevole della prenotazione, senza scrivere, e il lanciatore dice soltanto ciò che
è provato: rifiuto prima dell'autorizzazione, ripresa interrotta, stato non verificabile, verifica interrotta dopo
l'autorizzazione (testo di DGS-28) o esito registrato (#160, #161, D-71, DGS-36 §2). Vale anche per un guasto del
sistema operativo, che prima usciva con codice 1.
"""
import argparse
import bisect
import contextlib
import fcntl
import hashlib
import json
import math
import os
import re
import stat
import sys
import tempfile
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional

from ..simulatori import orb_londra as O
from ..verdetto import verdetto_d31 as V
from . import caricatore as C
from . import manifesto as MF
from . import riserva as RV
from . import sigillo as S
from .esegui_h002 import AVVIO, RADICE, VARIANTI, controlla_ambiente, controlla_fuso, moduli_brain

PARTENZA = "brain.laboratorio.esecuzione.esegui_verifica"
ALFA_TOTALE = 0.05                                                     # D-38; #145: un registro con un altro α si rifiuta
# D-62, D-63 (#109): la regola di valutabilità di una seduta che questo codice applica; la scheda la dichiara uguale.
# D-72: versione 2 delle regole (`piano/REGOLE-V2-GIRO1.md` §1-§3): lo storico è esaurito da 20 osservazioni successive
# certamente ammesse; lo spread si cerca solo in [08:30, 16:45). Una scheda della versione 1 si rifiuta
DATI_INDISPENSABILI = {"versione_regole": 2, "fuso": "Europe/London", "sessione": ["08:00", "16:45"],
                       "lati": ["BID", "ASK"], "barre": "un record per minuto, orario all'inizio del minuto",
                       "regola": "R+", "tolleranza_minuti": 0,
                       "storia": {"lacune_prima_delle": "08:45", "fino_al_minuto_dello_spread": True,
                                  "finestra_dello_spread": ["08:30", "16:45"], "osservazioni_certe": 20}}
BLOCCO = re.compile(r"```json contratto-h003\n(.*?)\n```", re.S)
DESTINAZIONI = ("test", "verifica")
ESITI_TECNICI = ("completata", "rapporto rigenerato", "rifiutata per quota", "file difforme")
CONFINE_STORIA = time(8, 45)                                         # D-62: prima, la lacuna tocca lo storico
ORA_REGISTRO = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")   # #146 (c): solo cifre ASCII
REL_REGISTRO_PROVE = "brain/laboratorio/registro_prove.json"     # i soli registri validi (#86)
REL_RISERVA = "brain/laboratorio/registro_riserva.json"
CONTROLLO_AMBIENTE = True      # PIANO-D51 §3.3 (#61, #95): solo dal lanciatore, ambiente ricontrollato prima di leggere
ANCORA_GIT = True              # PIANO-D51 §3.1: registri canonici, ancorati a GitHub, con la storia completa; i test con
                               # registri temporanei la spengono. Cambiarla nel codice vero cambia le impronte sigillate.


class SchedaNonConforme(ValueError):
    """La scheda non ha un contratto H-003 valido: nessuna prenotazione può essere autorizzata con essa."""


class RapportoNonConsegnato(Exception):
    """#152: la consegna del rapporto è fallita DOPO che record ed esito sono durevoli. Non è un rifiuto: l'esito
    resta; riparata la destinazione, la ripresa rigenera il rapporto dal record."""


# #160, #161 (D-71, DGS-36 §2, DGS-28 Q2): i testi del fermo, scelti da `stato_al_fermo`; segue la causa. Il testo
# «autorizzata, non letta» è composto da frasi di DGS-28 e DGS-36 (proposta, da confermare): lì la finestra non è
# stata letta, quindi la frase di DGS-28 «potrebbe essere già stata letta» non è provata
TESTI_DEL_FERMO = {
    "rifiuto": "RIFIUTATA prima dell'autorizzazione o della lettura",
    "non verificabile": "Stato dell'autorizzazione non verificabile. Verifica sospesa. Riconciliare i registri prima "
                        "di riprendere.",
    "ripresa interrotta": "Ripresa interrotta. La prenotazione era già autorizzata. Questa esecuzione si è fermata "
                          "prima della lettura. Una lettura precedente resta possibile. Conservare la ricevuta e "
                          "verificare lo stato prima di riprendere.",
    "dopo l'autorizzazione": "Verifica interrotta dopo l'autorizzazione. La finestra potrebbe essere già stata letta. "
                             "Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa "
                             "prima di rilanciare.",
    "autorizzata, non letta": "Verifica interrotta dopo l'autorizzazione. Questa esecuzione si è fermata prima della "
                              "lettura. Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare "
                              "la causa prima di rilanciare.",
    "esito registrato": "ESITO REGISTRATO, rapporto non consegnato",
}


def stato_al_fermo(riserva: Path, id_: str, traccia: dict) -> str:
    """#160, #161: quale testo del fermo è provato. Rilegge, senza scrivere, lo stato durevole della prenotazione e lo
    confronta con lo stato visto all'inizio (`stato`), con ciò che questa esecuzione ha fatto (`autorizzata`, `letture`
    della finestra) e con ciò che non ha potuto accertare (`esclusiva` non presa, `ancora_fallita`). Un'autorizzazione
    non torna indietro: se c'è, resta detta; uno stato non autorizzato vale solo con l'esclusiva e i registri canonici.
    Con l'esclusiva presa si rilegge PRIMA di rilasciarla: dopo, un altro processo può già cambiare la prenotazione.
    Con l'ancoraggio acceso un file che non è il registro canonico non prova nulla, anche prima dell'ancoraggio."""
    try:
        if ANCORA_GIT and Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():
            return "non verificabile"               # #161: --riserva non canonico, la prenotazione vera non è letta
        q = RV._ricostruisci(RV._leggi(riserva)).prenotazioni.get(id_) if os.path.lexists(riserva) else None
        stato, esito = (q["stato"], q["esito"]) if q is not None else (None, None)
    except Exception:                                          # registro illeggibile o incoerente: nulla di provato
        return "non verificabile"
    iniziale = traccia.get("stato")
    if stato != "autorizzato":
        if iniziale == "autorizzato" or traccia.get("autorizzata") or traccia.get("ancora_fallita"):
            return "non verificabile"               # il registro smentisce l'esecuzione, o non è quello canonico
        if stato == "prenotato" and not traccia.get("esclusiva"):
            return "non verificabile"               # senza l'esclusiva un altro processo può autorizzarla
        return "rifiuto"
    if esito is not None and traccia.get("letture"):
        return "esito registrato"                   # l'esito di questa esecuzione è durevole
    if traccia.get("letture"):
        return "dopo l'autorizzazione"              # la lettura della finestra è cominciata
    if iniziale == "prenotato":
        return "autorizzata, non letta"             # autorizzata durante questa esecuzione, nessuna lettura
    return "ripresa interrotta"                     # già autorizzata prima, nessuna lettura in questa esecuzione


def testo_del_fermo(chiave: str, causa) -> str:
    if chiave == "rifiuto":
        return f"{TESTI_DEL_FERMO[chiave]}: {causa}"
    if chiave == "esito registrato":
        return (f"{TESTI_DEL_FERMO[chiave]}: {causa}. Riparare la causa e rilanciare lo stesso comando: i registri si "
                f"riconciliano e il rapporto si rigenera dal record, senza leggere i dati")
    return f"{TESTI_DEL_FERMO[chiave]} Causa: {causa}"


def _intero(x, minimo=0) -> bool:
    return type(x) is int and x >= minimo


def leggi_contratto(scheda: Path) -> dict:
    trovati = BLOCCO.findall(Path(scheda).read_text(encoding="utf-8"))
    if len(trovati) != 1:
        raise SchedaNonConforme(f"{Path(scheda).name}: serve un solo blocco «json contratto-h003» (modello H-003)")
    try:
        c = json.loads(trovati[0])
    except ValueError as e:
        raise SchedaNonConforme(f"contratto H-003 illeggibile: {e}") from None
    attese = {"modello", "ipotesi", "destinazione", "simulatore", "variante", "m", "mercato", "metro", "seme",
              "screening_seme", "potenza_stimata", "date_accessorie", "sedute", "veto_blocchi", "sviluppo",
              "dati_indispensabili"}
    if not isinstance(c, dict) or set(c) != attese:
        raise SchedaNonConforme(f"contratto H-003 con campi diversi da quelli del modello: {sorted(c) if isinstance(c, dict) else c!r}")
    problemi = []
    ip = c["ipotesi"]
    if type(ip) is not str or not ip or ip != ip.strip() or not ip.isprintable():     # #146 (e)
        problemi.append("ipotesi vuota o non valida")
    if c["modello"] != "H-003":
        problemi.append("modello diverso da H-003")
    if c["dati_indispensabili"] != DATI_INDISPENSABILI:                                 # D-63, DGS-26 Q4
        problemi.append("dati indispensabili diversi dalla regola applicata dal codice (D-63)")
    elif c["variante"] in VARIANTI:          # la regola dichiarata copre gli ingressi del simulatore (DGS-26 Q4): la
        di, par = DATI_INDISPENSABILI, VARIANTI[c["variante"]]           # sessione contiene ultimo segnale e uscita;
        # il fuso effettivo lo controlla `controlla_fuso` (#146 a) sulla regola dell'ora legale, non sul nome
        if [x.strftime("%H:%M") for x in C.SESSIONE] != di["sessione"] \
                or not C.SESSIONE[0] <= par.fine_sessione < C.SESSIONE[1] \
                or not C.SESSIONE[0] <= par.ultimo_segnale < C.SESSIONE[1] \
                or par.sessioni_rif != di["storia"]["osservazioni_certe"] \
                or [x.strftime("%H:%M") for x in (O.INIZIO_SPREAD, O.FINE_SPREAD)] \
                != di["storia"]["finestra_dello_spread"] \
                or CONFINE_STORIA.strftime("%H:%M") != di["storia"]["lacune_prima_delle"]:
            problemi.append("dati indispensabili incoerenti con il simulatore o con il caricatore")
    if c["destinazione"] not in DESTINAZIONI:
        problemi.append("destinazione")
    if c["simulatore"] != "orb_londra" or c["variante"] not in VARIANTI:
        problemi.append("simulatore o variante")
    if c["metro"] != "D-31":
        problemi.append("metro diverso da D-31")
    if c["mercato"] != "XAUUSD":
        problemi.append("mercato")
    if not _intero(c["m"], 1) or not _intero(c["seme"]) or not _intero(c["screening_seme"]):
        problemi.append("m o semi")
    if type(c["potenza_stimata"]) not in (int, float) or not 0 <= c["potenza_stimata"] <= 1:
        problemi.append("potenza stimata")
    if not _intero(c["date_accessorie"]) or c["sedute"] != V.D_COLLAUDATO or type(c["sedute"]) is not int:
        problemi.append("date accessorie o sedute (D-37: 1.000)")
    vb = c["veto_blocchi"]
    if not isinstance(vb, dict) or set(vb) != {"soglia", "minimo_trade"} or type(vb["soglia"]) not in (int, float) \
            or not (type(vb["soglia"]) is int or math.isfinite(vb["soglia"])) \
            or not _intero(vb["minimo_trade"], 1):                                       # #146 (d): ±∞ e NaN no
        problemi.append("veto per blocchi")
    try:
        sv = [date.fromisoformat(x) for x in c["sviluppo"]]
        if len(sv) != 2 or sv[1] < sv[0] or sv[0] < C.INIZIO_SVILUPPO:
            problemi.append("periodo di sviluppo")
    except (TypeError, ValueError):
        problemi.append("periodo di sviluppo")
    if problemi:
        raise SchedaNonConforme(f"contratto H-003 non valido: {', '.join(problemi)}")
    return c


def impronte_codice(radice: Path = RADICE) -> Dict[str, str]:
    radice = Path(radice)
    file = list(moduli_brain(radice, PARTENZA)) + [AVVIO]                       # #142 (come #95): anche il lanciatore
    return {f: hashlib.sha256((radice / f).read_bytes()).hexdigest() for f in file}


def sedute(inizio: date, fine: date) -> List[date]:
    out, g = [], inizio
    while g <= fine:
        if g.weekday() < 5 and g not in O.esclusi(g.year):
            out.append(g)
        g += timedelta(days=1)
    return out


def storia_impegnata(inizio: date, primo: date, storia: int, dove: str) -> int:
    """#163, D-71 (`piano/REGOLE-V2-GIRO1.md` §4): le sedute del calendario impegnato in [`inizio`, `primo`), prima
    della prima seduta valutata, sono lo storico delle mediane; meno di `storia` sedute è una richiesta strutturalmente
    insufficiente, da fermare in F prima di ogni scrittura e di ogni lettura. Ordine e unicità vengono da `sedute`; la
    precedenza (`inizio` ≤ `primo`) dalle date accessorie non negative; il confine destro dal conteggio delle sedute
    valutate. Lo storico mancante non si cerca prima di `inizio`: niente estensioni a ritroso senza impegno."""
    n = len(sedute(inizio, primo - timedelta(days=1)))
    if n < storia:
        raise ValueError(f"storia impegnata insufficiente (#163): {dove} dà {n} sedute prima della prima seduta "
                         f"valutata ({inizio.isoformat()} incluso, {primo.isoformat()} escluso), ne servono {storia}: "
                         "richiesta strutturalmente insufficiente, nessuna scrittura né lettura")
    return n


def senza_storia_nei_dati(ammesse: set, giorni_verifica: List[date], storia: int) -> List[date]:
    """#163, riga 13 (DGS-22): le sedute della verifica che nei dati letti hanno meno di `storia` sedute ammesse allo
    storico prima di sé (`ammesse_allo_storico`, la stessa regola di `orb_londra.prepara`): il calendario impegnato
    basta, i dati no. Somma e numero ignoti, consumo conservato. Conta ogni seduta della verifica, anche una che i dati
    non ammettono, come le dipendenze di #158."""
    ordinate = sorted(ammesse)
    return [g for g in giorni_verifica if bisect.bisect_left(ordinate, g) < storia]


def coppie(trade: List[dict], giorni: List[date]) -> List[tuple]:
    """(S, K) per seduta di `giorni`. #162, D-71 (3): una seduta con un trade a esito indeterminato non ha coppia, e si
    ferma con un errore esplicito invece di sommare i soli esiti noti; il chiamante la mette fra le ignote."""
    per_giorno: Dict[date, list] = {}
    chieste = set(giorni)
    for x in trade:
        if x["data"] in chieste and x["r"] is None:
            raise ValueError(f"seduta {x['data'].isoformat()}: {x['motivo']}")
        per_giorno.setdefault(x["data"], []).append(x["r"])
    return [(sum(per_giorno.get(g, [])), len(per_giorno.get(g, []))) for g in giorni]


def _secondi(g: date, ora) -> int:
    return int((O._utc(g, ora) - datetime(g.year, g.month, g.day, tzinfo=timezone.utc)).total_seconds())


def _ora_di_londra(t: datetime) -> str:
    return t.astimezone(O.LONDRA).strftime("%H:%M")


def contraddittori_prima_dell_ingresso(giorni: List[O.Giorno]) -> Dict[date, List[datetime]]:
    """#162, D-71 (3): per ogni seduta di `orb_londra.prepara`, i minuti contraddittori che servono al range, allo
    spread dello storico, al segnale o all'ingresso (funzioni date da `prepara`). Solo le sedute che ne hanno."""
    out: Dict[date, List[datetime]] = {}
    for g in giorni:
        minuti = [c["minuto"] for c in g.contraddittori if c["funzioni"]]
        if minuti:
            out[g.data] = minuti
    return out


def minuti_contraddittori(bid: dict, ask: dict, tutte: List[date], giorni: List[O.Giorno],
                          indeterminati: List[dict]) -> List[dict]:
    """#162, D-71 (3): ogni minuto contraddittorio (BID e ASK, l'ASK sotto il BID su almeno una componente) delle sedute
    del calendario `tutte` nella sessione 08:00–16:45 di Londra, una volta sola, con le componenti e le funzioni:
    quelle prima dell'ingresso da `orb_londra.prepara`, più «posizione» per il minuto che rende indeterminato un trade.
    Anche nelle sedute non ammesse allo storico, che non usano nessun minuto. Nessun prezzo (spirito di #73)."""
    funzioni = {(x.data, c["minuto"]): c["funzioni"] for x in giorni for c in x.contraddittori}
    posizione = {(x["data"], x["minuto_contraddittorio"]) for x in indeterminati}
    per_data: Dict[date, List[datetime]] = {}
    for t in sorted(bid):
        if t in ask and not O.quote_eseguibili(bid[t], ask[t]):
            per_data.setdefault(t.astimezone(O.LONDRA).date(), []).append(t)
    out = []
    for g in tutte:
        inizio, fine = O._utc(g, C.SESSIONE[0]), O._utc(g, C.SESSIONE[1])
        for t in per_data.get(g, []):
            if inizio <= t < fine:
                out.append({"giorno": g.isoformat(), "minuto": _ora_di_londra(t),
                            "componenti": O.componenti_contraddittorie(bid[t], ask[t]),
                            "funzioni": funzioni.get((g, t), []) + (["posizione"] if (g, t) in posizione else [])})
    return out


def lacune_nei_dati(bid: dict, ask: dict, giorni: List[date], registrati: dict,
                    contraddittori: Optional[Dict[date, List[datetime]]] = None) -> List[dict]:
    """#144, #109 (regola R+ di D-63): per ogni seduta attesa e per ogni lato, nella sessione 08:00–16:45 di Londra,
    - «vuoto»: nessun record nella sessione;
    - «record mancante»: manca il record di almeno un minuto;
    - «senza scambi su un solo lato»: un minuto ha il record ma nessuno scambio su questo lato, e scambi sull'altro.
    Un minuto senza scambi su entrambi i lati non è una lacuna. `prima_delle_0845`: un minuto toccato prima delle 08:45.
    `tocca_lo_storico` (#156, D-64): un minuto toccato prima delle 08:45, oppure fino al minuto da cui viene lo spread
    dello storico (il primo eseguibile dalle 08:30, che può essere dopo le 08:45), oppure qualunque minuto se la seduta
    non ha minuti eseguibili dalle 08:30. Scoperte solo leggendo i dati: il catalogo le dava come «dati».
    #159, D-71 (2): una seduta senza minuto dello spread in [08:30, 16:45) e senza altre lacune ha la voce
    «spread indisponibile» (lato «BID e ASK»): non è valutabile e tocca lo storico, anche senza record R+ mancanti.
    #162, D-71 (3): una seduta con minuti contraddittori prima dell'ingresso (`contraddittori`, da
    `contraddittori_prima_dell_ingresso`) ha la voce «minuto contraddittorio» (lato «BID e ASK»), con lo stesso criterio
    sul primo di quei minuti: tocca lo storico se è prima delle 08:45, o fino al minuto dello spread, o senza spread."""
    scambi = {"BID": set(), "ASK": set()}
    for lato, minuti in (("BID", bid), ("ASK", ask)):
        for t in minuti:
            scambi[lato].add(t)
    minuti_bid: Dict[date, List[datetime]] = {}                    # come `orb_londra.prepara`: per data di Londra
    for t in sorted(bid):
        minuti_bid.setdefault(t.astimezone(O.LONDRA).date(), []).append(t)
    out = []
    for g in giorni:
        mezzanotte = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
        a, b = _secondi(g, C.SESSIONE[0]), _secondi(g, C.SESSIONE[1])
        confine = _secondi(g, CONFINE_STORIA)
        attesi = range(a, b, 60)
        t_spread = O.minuto_dello_spread(g, minuti_bid.get(g, []), bid, ask)
        spread = None if t_spread is None else int((t_spread - mezzanotte).total_seconds())
        prima = len(out)
        for lato, altro in (("BID", "ASK"), ("ASK", "BID")):
            reg = registrati[lato].get(g, frozenset())
            mancanti = [s for s in attesi if s not in reg]
            soli = [s for s in attesi if s in reg and mezzanotte + timedelta(seconds=s) not in scambi[lato]
                    and mezzanotte + timedelta(seconds=s) in scambi[altro]]
            if len(mancanti) == len(attesi):
                causa, toccati = "vuoto", mancanti
            elif mancanti:
                causa, toccati = "record mancante", mancanti + soli
            elif soli:
                causa, toccati = "senza scambi su un solo lato", soli
            else:
                continue
            out.append({"giorno": g.isoformat(), "lato": lato, "causa": causa,
                        "prima_delle_0845": min(toccati) < confine,
                        "tocca_lo_storico": min(toccati) < confine or spread is None or min(toccati) <= spread})
        if spread is None and len(out) == prima:
            out.append({"giorno": g.isoformat(), "lato": "BID e ASK", "causa": "spread indisponibile",
                        "prima_delle_0845": False, "tocca_lo_storico": True})
        if contraddittori and g in contraddittori:                                       # #162, D-71 (3)
            s0 = int((min(contraddittori[g]) - mezzanotte).total_seconds())
            out.append({"giorno": g.isoformat(), "lato": "BID e ASK", "causa": "minuto contraddittorio",
                        "prima_delle_0845": s0 < confine,
                        "tocca_lo_storico": s0 < confine or spread is None or s0 <= spread})
    return out


def ammesse_allo_storico(bid: dict, tutte: List[date], par: O.Parametri) -> set:
    """#158, D-71 (1): le sedute di `tutte` che i dati letti ammettono allo storico, con la regola di `orb_londra.prepara`
    (`ammessa_allo_storico`: feriale, non esclusa, almeno 24 dei 30 minuti BID del range), minuti per data di Londra."""
    minuti_bid: Dict[date, List[datetime]] = {}
    for t in sorted(bid):
        minuti_bid.setdefault(t.astimezone(O.LONDRA).date(), []).append(t)
    return {g for g in tutte if O.ammessa_allo_storico(g, minuti_bid.get(g, []), par)}


def non_valutabili(lacune: List[dict], tutte: List[date], giorni_verifica: List[date], storia: int,
                   ammesse: Optional[set] = None) -> List[date]:
    """#144 (DGS-22), D-64 (#156) e D-71 (1) (#158, regole versione 2): una lacuna che tocca lo storico (prima delle
    08:45, o fino al minuto dello spread, o spread indisponibile) rende non valutabili la sua seduta e le successive
    finché, prima della seduta da valutare, non ci sono `storia` osservazioni successive certamente ammesse e integre:
    nelle `ammesse` dai dati letti (None: tutte) e senza una lacuna che tocca lo storico. Una seduta esclusa con
    certezza, o con ammissione o valori incerti, non conta. Le dipendenze si contano sui dati propri di ogni seduta: una
    seduta colpita solo per lo storico ricevuto conta come osservazione certa (niente catena). Ogni altra lacuna tocca
    solo la sua seduta. Si restituiscono quelle della finestra di verifica."""
    indice = {g: i for i, g in enumerate(tutte)}
    incerte = {date.fromisoformat(x["giorno"]) for x in lacune if x["tocca_lo_storico"]}
    colpite = set()
    for x in lacune:
        i = indice[date.fromisoformat(x["giorno"])]
        colpite.add(tutte[i])
        certe = 0
        for g in tutte[i + 1:] if x["tocca_lo_storico"] else []:
            if certe == storia:
                break
            colpite.add(g)
            certe += (ammesse is None or g in ammesse) and g not in incerte
    return [g for g in giorni_verifica if g in colpite]


def _json(x):
    return json.loads(json.dumps(x, default=str, allow_nan=False))


def _scrivi_rapporto(percorso: Path, testo: str) -> None:
    percorso = Path(percorso)
    nuove = []                                     # #164a: le cartelle che crea la consegna, da togliere se fallisce
    cartella = percorso.parent
    while not os.path.lexists(cartella) and cartella != cartella.parent:
        nuove.append(cartella)
        cartella = cartella.parent

    def senza_residui():
        for c in nuove:                                          # dalla più interna; solo se vuote
            try:
                os.rmdir(c)
            except OSError:
                pass
    try:                                                         # #164a: creazione e file temporaneo
        percorso.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=percorso.parent, prefix=f".{percorso.name}.")
    except OSError as e:
        senza_residui()
        raise RapportoNonConsegnato(f"{percorso}: {e}") from None
    try:                                                         # #152: nessun file temporaneo orfano
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(testo)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, percorso)
    except OSError as e:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        senza_residui()
        raise RapportoNonConsegnato(f"{percorso}: {e}") from None


def rapporto_da_record(rec: dict) -> str:
    """Il rapporto finale, SOLO dal record scritto nel registro della riserva: rigenerabile senza rileggere i dati."""
    idn = rec["identita"]
    righe = [f"RAPPORTO DI VERIFICA · {idn['ipotesi']} {idn['variante']} · esito {rec['esito']}",
             f"- prenotazione {rec['prenotazione']} · j = {rec['j']} · quota {rec['quota']} [REGOLA] · N globale "
             f"{rec['n_globale']} [MISURA] dal registro canonico",
             f"- impronta dell'impegno: {rec['impronta_impegno']} [MISURA] · scheda {idn['scheda_sha256'][:16]}… · "
             f"seme {idn['seme']}",
             f"- finestra di lettura {idn['finestra']['lettura'][0]} → {idn['finestra']['lettura'][1]}, verifica "
             f"{idn['finestra']['verifica'][0]} → {idn['finestra']['verifica'][1]} [REGOLA]",
             f"- chiamate al caricatore: sviluppo {rec['chiamate_caricatore']['sviluppo']}, verifica "
             f"{rec['chiamate_caricatore']['verifica']} [MISURA]"]
    if rec.get("lacune"):                                                                  # #144
        righe.append(f"- lacune nei dati: {len(rec['lacune'])} (prima: {rec['lacune'][0]['giorno']} "
                     f"{rec['lacune'][0]['lato']} {rec['lacune'][0]['causa']}); sedute non valutabili: "
                     f"{len(rec.get('sedute_non_valutabili') or [])} [MISURA]")
    if rec.get("sedute_senza_storia"):                                                    # #163, riga 13
        righe.append(f"- sedute senza la storia nei dati: {len(rec['sedute_senza_storia'])} (prima "
                     f"{rec['sedute_senza_storia'][0]}), somma e numero ignoti [MISURA]")
    if rec.get("trade_indeterminati"):                                                    # #162, D-71 (3)
        x = rec["trade_indeterminati"][0]
        righe.append(f"- trade con esito indeterminato: {len(rec['trade_indeterminati'])} (primo {x['data']} "
                     f"{x['minuto_contraddittorio']}, {x['lato']}: {x['stato']}); somma e numero della seduta ignoti "
                     "[MISURA]")
    if rec.get("minuti_contraddittori"):
        x = rec["minuti_contraddittori"][0]
        righe.append(f"- minuti contraddittori: {len(rec['minuti_contraddittori'])} (primo {x['giorno']} {x['minuto']}, "
                     f"componenti {', '.join(x['componenti'])}, funzioni {', '.join(x['funzioni']) or 'nessuna'}) "
                     "[MISURA]")
    if rec.get("verdetto") is not None:
        righe.append(V.rapporto(rec["verdetto"]))
    else:
        righe.append(f"ESITO TECNICO · {rec['esito_tecnico']} · {rec['esito']} · causa: {rec['causa']} [MISURA]")
    righe.append(V.rapporto_screening(rec["screening"]))
    d = rec.get("descrizione_h002")
    if d is not None:
        righe.append("- criteri di H-002 (solo descrizione, non cambiano l'esito D-31): "
                     + json.dumps(d, ensure_ascii=False, sort_keys=True) + " [DERIVATO]")             # #141 (b)
    elif rec.get("trade_indeterminati"):                                                    # #162, D-71 (3)
        righe.append("- criteri di H-002: non calcolati, un trade ha l'esito indeterminato (nessuna misura sui soli "
                     "esiti noti) [REGOLA]")
    return "\n".join(righe) + "\n"


def _registra_una_volta(registro: Path, ipotesi: str, voce: dict, ora: str) -> None:
    gia = [e for e in S.leggi(registro)["esecuzioni"] if e["ipotesi"] == ipotesi and e["ruolo"] == voce["ruolo"]
           and e.get("variante") == voce["variante"]]
    if gia:
        for chiave in ("impronta_impegno", "impronta_sviluppo"):             # PIANO-D51 §3.2: stessi dati
            if any(e.get(chiave) != voce.get(chiave) for e in gia):
                raise ValueError(f"{voce['ruolo']} di {ipotesi} già registrata con un altro {chiave.split('_')[1]}")
        return
    S.registra_esecuzioni(registro, ipotesi, [voce], ora)


def n_globale(registro: Path, radice: Path) -> dict:
    """N dal registro canonico (D-34 punto 2) e, con l'ancora, il massimo su tutte le sue versioni nella storia git
    (#86: N non scende su un ramo più vecchio)."""
    ctx = V.contesto_prove(registro)
    if ANCORA_GIT:
        storia = S.versioni_nella_storia(radice, REL_REGISTRO_PROVE)
        ctx = dict(ctx, n_prove=max([ctx["n_prove"]] + [S.n_prove(d) for d in storia]))
    return ctx


def _ancora(registro: Path, riserva: Path):
    """PIANO-D51 §3.1: i due registri sono quelli canonici, identici alla versione spinta su GitHub, in una copia
    completa del repository; restituisce (versioni del registro delle prove, versioni del registro della riserva) in
    tutta la storia (#145: prima le versioni del registro delle prove si calcolavano e si scartavano)."""
    for f, rel in ((registro, REL_REGISTRO_PROVE), (riserva, REL_RISERVA)):
        if Path(f).resolve() != (Path(RADICE) / rel).resolve():
            raise ValueError(f"il registro deve essere quello canonico del repository ({rel}), non {f}")
    S.controlla_ancora(registro, RADICE)
    RV.controlla_ancora(riserva, RADICE)
    return S.versioni_nella_storia(RADICE, REL_REGISTRO_PROVE), S.versioni_nella_storia(RADICE, REL_RISERVA)


def _gia_consumata(versioni: List[dict], id_: str, stato_attuale: str, j_attuale: int, testa: Optional[dict] = None,
                   finestra: Optional[tuple] = None) -> None:
    """Una prenotazione autorizzata in un'altra versione del registro (altro ramo, reflog) non si riusa; e il
    registro attuale non può avere meno aperture di un'altra versione (j non scende). #145 (R19-04): la testa del
    registro (confini, α totale, data di creazione) è la stessa in tutte le versioni, e le date consumate da un'ALTRA
    prenotazione in un'altra versione non si leggono di nuovo."""
    for dati in versioni:
        if testa is not None and dati.get("riserva") != testa:
            raise ValueError("la testa del registro della riserva (confini, α totale, creazione) è diversa in un'altra "
                             "versione della storia: registro ricreato o riscritto")
        s = RV._ricostruisci(dati)
        if finestra is not None:
            for i, q in s.prenotazioni.items():
                if i != id_ and q["stato"] == "autorizzato" and \
                        date.fromisoformat(q["evento"]["inizio"]) <= finestra[1] and \
                        date.fromisoformat(q["evento"]["fine"]) >= finestra[0]:
                    raise ValueError(f"le date di {id_!r} sono già consumate in un'altra versione del registro della "
                                     f"riserva (prenotazione {i!r})")
        q = s.prenotazioni.get(id_)
        if q is not None and q["stato"] == "autorizzato" and stato_attuale != "autorizzato":
            raise ValueError(f"la prenotazione {id_!r} è già consumata in un'altra versione del registro della riserva")
        if s.j > j_attuale:
            raise ValueError(f"il registro della riserva ha {j_attuale} aperture, un'altra versione {s.j}: j non scende")


@contextlib.contextmanager
def _esclusiva(riserva: Path):
    """#154, residuo (DGS-26 Q2, D-62): un solo lavoratore alla volta sulla riserva. Blocco del sistema operativo sul
    file `<registro>.lettura`, preso SENZA attesa prima di leggere lo stato della prenotazione e tenuto fino al ritorno
    (esito durevole e rapporto); se il processo muore, il sistema lo rilascia e la ripresa può partire. Vale fra i
    processi della stessa macchina e della stessa copia del progetto, il perimetro supportato (D-62). È un file
    diverso dal blocco delle singole scritture (`sigillo._bloccato`), che resta preso e rilasciato a ogni scrittura."""
    riserva = Path(riserva)
    if not riserva.is_file():                       # nessun registro: il passo 2 rifiuta come prima
        yield
        return
    lettura = riserva.with_name(riserva.name + ".lettura")
    if os.path.lexists(lettura) and not stat.S_ISREG(os.lstat(lettura).st_mode):   # #164b, D-71: cartella, coda,
        raise ValueError(f"esclusiva di lettura non utilizzabile: {lettura} non è un file regolare: nessuna lettura "
                         f"né scrittura, nessuna cancellazione. Verificare che nessun'altra verifica sia in corso, "
                         f"ripristinare il file e rilanciare")   # collegamento: non si apre, non si toglie, non si aggira
    with open(lettura, "a") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("verifica in corso in un altro processo sulla stessa riserva: nessuna lettura né "
                             "scrittura; riprovare quando è finita (se quel processo è morto, il blocco è già "
                             "libero)") from None
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def esegui(scheda: Path, registro: Path, riserva: Path, id_: str, cache: Path, cache_sviluppo: Path,
           rapporto: Path, ora: str) -> dict:
    traccia = {"stato": None, "autorizzata": False, "letture": 0, "esclusiva": False, "ancora_fallita": False}
    try:
        with _esclusiva(riserva):                                                        # #154, prima del passo 2
            traccia["esclusiva"] = True
            try:
                return _esegui(scheda, registro, riserva, id_, cache, cache_sviluppo, rapporto, ora, traccia)
            except (ValueError, OSError, S.NonSigillata) as e:          # #160, #161: riletto prima del rilascio
                e.stato_al_fermo = stato_al_fermo(riserva, id_, traccia)
                raise
    except (ValueError, OSError, S.NonSigillata) as e:                                    # #160, #161
        if not hasattr(e, "stato_al_fermo"):                            # fermo all'ingresso dell'esclusiva
            e.stato_al_fermo = stato_al_fermo(riserva, id_, traccia)
        raise


def _esegui(scheda: Path, registro: Path, riserva: Path, id_: str, cache: Path, cache_sviluppo: Path,
            rapporto: Path, ora: str, traccia: Optional[dict] = None) -> dict:
    traccia = {} if traccia is None else traccia
    chiamate = {"sviluppo": 0, "verifica": 0}

    def leggi(cartella, inizio, fine, modalita, attese=None):
        chiamate[modalita] += 1
        traccia["letture"] = chiamate["verifica"]                       # #160: la lettura della finestra è cominciata
        return C.carica(Path(cartella) / c["mercato"], Path(cartella) / f"{c['mercato']}_ASK", inizio, fine, modalita,
                        registro, c["ipotesi"], scheda, attese=attese)

    def risultato(esito_tecnico, esito, h=None, percorso=None, motivo=""):
        return {"esito_tecnico": esito_tecnico, "esito": esito, "chiamate_caricatore": dict(chiamate),
                "prenotazione": id_, "impronta_impegno": h, "rapporto": str(percorso) if percorso else None,
                "motivo": motivo}

    if type(ora) is not str or not ORA_REGISTRO.fullmatch(ora):                         # #146 (c), come #51
        raise ValueError(f"--ora {ora!r} non è nel formato AAAA-MM-GGThh:mm:ssZ")
    try:
        datetime.strptime(ora, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        raise ValueError(f"--ora {ora!r} non è una data e un'ora valide") from None
    c = leggi_contratto(scheda)                                                          # 1
    rapporto = Path(rapporto)                                          # #148 (R11-S4): prima di ogni lettura e scrittura
    if rapporto.is_dir() or (rapporto.exists() and not rapporto.is_file()):
        raise ValueError(f"--rapporto {rapporto} è una cartella o non è un file regolare")
    if rapporto.parent.exists() and not rapporto.parent.is_dir():
        raise ValueError(f"la cartella del rapporto {rapporto.parent} è un file")
    antenato = rapporto.parent                         # #164a, D-71: l'antenato esistente più vicino, già qui (F)
    while not os.path.lexists(antenato) and antenato != antenato.parent:
        antenato = antenato.parent
    dove = f"la cartella del rapporto {rapporto.parent}" + ("" if antenato == rapporto.parent else
                                                             f" non si può creare: {antenato}")
    if not antenato.is_dir():
        raise ValueError(f"{dove} è un file, non una cartella")
    if not os.access(antenato, os.W_OK | os.X_OK):
        raise ValueError(f"{dove} non è scrivibile")
    sha_scheda = S.impronta(scheda)
    try:
        versioni_prove, versioni_riserva = _ancora(registro, riserva) if ANCORA_GIT else ([], [])   # PIANO-D51 §3.1
    except (ValueError, OSError):
        traccia["ancora_fallita"] = True                     # #161: i registri sul disco non sono quelli canonici
        raise
    p = RV.prenotazione(riserva, id_)                                                    # 2
    traccia["stato"] = p["stato"]                                                        # #161: lo stato iniziale
    testa = json.loads(Path(riserva).read_text(encoding="utf-8"))["riserva"]
    if testa.get("alfa_tot") != ALFA_TOTALE:                                             # #145: α fissato da D-38
        raise ValueError(f"α totale del registro della riserva {testa.get('alfa_tot')!r} diverso da D-38 ({ALFA_TOTALE})")
    _gia_consumata(versioni_riserva, id_, p["stato"], RV.quota_prevista(riserva, 1)[0] - 1, testa,
                   (date.fromisoformat(p["evento"]["inizio"]), date.fromisoformat(p["evento"]["fine"])))
    if p["evento"]["ipotesi"] != c["ipotesi"] or p["evento"]["hash_domanda"] != sha_scheda:
        raise ValueError(f"la prenotazione {id_!r} è di un'altra ipotesi o di un'altra scheda")
    if p["stato"] == "rifiutato":
        raise ValueError(f"la prenotazione {id_!r} è stata rifiutata ({p['rifiuto']['motivo']}): serve una richiesta nuova")
    if p["stato"] not in ("prenotato", "autorizzato"):
        raise ValueError(f"la prenotazione {id_!r} è {p['stato']}")
    lettura = (date.fromisoformat(p["evento"]["inizio"]), date.fromisoformat(p["evento"]["fine"]))
    verifica = (lettura[0] + timedelta(days=c["date_accessorie"]), lettura[1])
    identita = {"ipotesi": c["ipotesi"], "variante": c["variante"], "seme": c["seme"], "scheda_sha256": sha_scheda,
                "codice": impronte_codice(),
                "finestra": {"lettura": [x.isoformat() for x in lettura], "verifica": [x.isoformat() for x in verifica]}}
    if p["record"] is not None:                                                          # ripresa dopo il verdetto
        if p["record"]["identita"] != _json(identita):
            raise ValueError("ripresa non identica: scheda, codice, variante, seme o finestra diversi dal record")
        if CONTROLLO_AMBIENTE:                                                           # #146 (b): anche alla ripresa
            controlla_ambiente(identita["codice"])
        rec = p["record"]                                                                # #140: riconcilia i registri
        for voce in ({"ruolo": "verifica", "variante": c["variante"], "impronta_impegno": rec["impronta_impegno"],
                      "prenotazione": id_},
                     {"ruolo": "esito", "variante": c["variante"], "esito": rec["esito"],
                      "impronta_impegno": rec["impronta_impegno"]}):
            _registra_una_volta(registro, c["ipotesi"], voce, ora)
        _scrivi_rapporto(rapporto, rapporto_da_record(p["record"]))
        return risultato("rapporto rigenerato", p["record"]["esito"], p["record"]["impronta_impegno"], rapporto)
    sigillo = S.controlla_sigillo(registro, c["ipotesi"], scheda, codice=identita["codice"])   # 3
    if c["variante"] not in sigillo["varianti"]:                                         # #137: prima di leggere
        raise ValueError(f"variante {c['variante']!r} non dichiarata nel sigillo di {c['ipotesi']}: {sigillo['varianti']}")
    altre = [e.get("prenotazione") for d in [S.leggi(registro)] + versioni_prove for e in d["esecuzioni"]   # #145
             if e["ipotesi"] == c["ipotesi"] and e["ruolo"] == "verifica" and e.get("variante") == c["variante"]
             and e.get("prenotazione") != id_]
    if CONTROLLO_AMBIENTE:                                                               # PIANO-D51 §3.3
        controlla_ambiente(sigillo["codice"])
    if altre:                                                                            # PIANO-D51 §3.4
        raise ValueError(f"verifica di {c['ipotesi']} {c['variante']} già eseguita (prenotazione {altre[0]!r}): "
                         f"si fa una volta sola")
    sv = [date.fromisoformat(x) for x in c["sviluppo"]]
    controlla_fuso([lettura, (sv[0], sv[1])])                                            # #146 (a), #94 (d)
    giorni_verifica = sedute(*verifica)                                                  # 4
    if len(giorni_verifica) != c["sedute"]:
        raise ValueError(f"la finestra di verifica ha {len(giorni_verifica)} sedute, la scheda ne dichiara {c['sedute']}")
    par = VARIANTI[c["variante"]]
    storia_impegnata(lettura[0], verifica[0], par.sessioni_rif, "la finestra di lettura")                # #163, D-71
    storia_impegnata(sv[0], sv[0] + timedelta(days=c["date_accessorie"]), par.sessioni_rif, "il periodo di sviluppo")
    autorizzata = p["stato"] == "autorizzato"
    if not autorizzata:                                                                   # 5
        j, q = RV.quota_prevista(riserva, c["m"])
        if q != V.QUOTA:
            RV.rifiuta(riserva, id_, c["m"], V.QUOTA, f"quota {q!r} non collaudata (D-31: solo {V.QUOTA})",
                       "prima dell'autorizzazione", sha_scheda, ora)
            return risultato("rifiutata per quota", None, motivo=f"quota {q!r}")
    else:
        j, q = p["autorizzazione"]["j"], p["autorizzazione"]["alfa_j"]
    man_sv = MF.manifesto(cache_sviluppo, c["mercato"], sv[0], sv[1])                  # 6; PIANO-D51 §3.2
    if man_sv["anomalie"]:
        raise ValueError(f"manifesto dello sviluppo con anomalie: {'; '.join(man_sv['anomalie'][:10])}")
    bid, ask, _ = leggi(cache_sviluppo, sv[0], sv[1], "sviluppo", MF.attese(man_sv))   # byte verificati
    giorni_sv = sedute(sv[0] + timedelta(days=c["date_accessorie"]), sv[1])
    try:
        cp_sv = coppie(O.trade(O.prepara(bid, ask, par), par), giorni_sv)
    except ValueError as e:                    # #162: lo screening non accetta coppie ignote (`V.screening`)
        raise ValueError(f"screening non calcolabile: {e}") from None
    scr = V.screening(cp_sv, c["screening_seme"], c["potenza_stimata"])
    if not scr["ammessa"]:
        raise ValueError(f"screening non superato: {'; '.join(scr['cause'])}")
    _registra_una_volta(registro, c["ipotesi"], {"ruolo": "sviluppo", "variante": c["variante"],
                                                "screening": _json(scr),
                                                "impronta_sviluppo": man_sv["impronta_elenco"]}, ora)
    man = MF.manifesto(cache, c["mercato"], lettura[0], lettura[1])                       # 7
    stati = {(x[1], x[2]): x[3] for x in man["elenco"]}
    tutte = sedute(*lettura)                                   # #144: calendario della strategia, date accessorie comprese
    anomalie = man["anomalie"] + [f"seduta attesa senza dati: {c['mercato']} {lato} {g.isoformat()}"
                                  for g in tutte for lato in ("BID", "ASK")
                                  if stati.get((lato, g.isoformat())) == "nessun dato"]
    if anomalie:
        if not autorizzata:                                    # DGS-18 Q3: traccia del tentativo, senza consumo
            RV.tentativo(riserva, id_, "manifesto", "; ".join(anomalie[:10]), man["registri"], ora)
        raise ValueError(f"manifesto con anomalie: {'; '.join(anomalie[:10])}")
    ctx = n_globale(registro, RADICE)                                                     # #86: N non scende
    impegno = {"scheda_sha256": sha_scheda, "codice": identita["codice"],                    # 8
               "metro": {"modulo": "D-31", "pilota": V.IMPRONTA_PILOTA, "quota": V.QUOTA},
               "finestra": identita["finestra"], "registri": man["registri"], "elenco": man["elenco"],
               "impronta_elenco": man["impronta_elenco"], "doppioni": man["doppioni"],          # D-59: traccia
               "n_globale": ctx["n_prove"], "quota": q, "j": j,
               "variante": c["variante"], "seme": c["seme"], "contratto": c,
               "sedute": [g.isoformat() for g in giorni_verifica],             # DGS-16: fissate prima di aprire
               "sviluppo": {"finestra": c["sviluppo"], "registri": man_sv["registri"],
                            "impronta_elenco": man_sv["impronta_elenco"], "doppioni": man_sv["doppioni"]},
               "tentativi_precedenti": p["tentativi"]}                             # DGS-18 Q3: collegati
    h = RV.impronta_impegno(impegno)
    try:
        RV.autorizza(riserva, id_, ctx["n_prove"], h, ora, c["m"], impegno=impegno, quota_attesa=q,
                     gia_autorizzata=autorizzata)                       # #154: ripresa o secondo lavoratore
    except ValueError as e:
        if not str(e).startswith("quota cambiata"):
            raise
        j2, q2 = RV.quota_prevista(riserva, c["m"])
        RV.rifiuta(riserva, id_, c["m"], V.QUOTA, f"quota {q2!r} non collaudata: {e}", "ricontrollo all'autorizzazione",
                   sha_scheda, ora)
        return risultato("rifiutata per quota", None, motivo=str(e))
    traccia["autorizzata"] = True                                        # #155: da qui un errore è dopo l'autorizzazione
    _registra_una_volta(registro, c["ipotesi"], {"ruolo": "verifica", "variante": c["variante"],
                                                "impronta_impegno": h, "prenotazione": id_}, ora)
    rec = {"prenotazione": id_, "j": j, "quota": q, "n_globale": ctx["n_prove"], "impronta_impegno": h,
           "identita": identita, "screening": scr, "chiamate_caricatore": None}
    try:                                                                                   # 9
        bid, ask, info = leggi(cache, lettura[0], lettura[1], "verifica", MF.attese(man))
    except C.FileDifforme as e:
        rec.update(esito="non decidibile", esito_tecnico="file difforme", causa=f"file difforme: {e}", verdetto=None,
                   descrizione_h002=None)
    else:
        giorni_sim = O.prepara(bid, ask, par)                                              # 10
        tr = O.trade(giorni_sim, par)
        dentro = [x for x in tr if verifica[0] <= x["data"] <= verifica[1]]
        indeterminati = [x for x in dentro if x["r"] is None]                             # #162, D-71 (3)
        lacune = lacune_nei_dati(bid, ask, tutte, info["registrati"],
                                 contraddittori_prima_dell_ingresso(giorni_sim))        # #144, #109, #162
        ammesse = ammesse_allo_storico(bid, tutte, par)
        nv = set(non_valutabili(lacune, tutte, giorni_verifica, par.sessioni_rif, ammesse))          # #158, D-71 (1)
        senza_storia = senza_storia_nei_dati(ammesse, giorni_verifica, par.sessioni_rif)             # #163, riga 13
        ignote = nv | set(senza_storia) | {x["data"] for x in indeterminati}     # #162, #163: somma e numero ignoti
        noti = [x for x in dentro if x["r"] is not None]
        cp = [(None, None) if g in ignote else x for g, x in zip(giorni_verifica, coppie(noti, giorni_verifica))]
        veto = V.veto_blocchi(cp, c["veto_blocchi"]["soglia"], c["veto_blocchi"]["minimo_trade"])
        v = V.verdetto(cp, c["seme"], [veto], contesto=ctx)
        causa = v["causa"]
        if ignote and v["esito"] != "bocciata":                 # DGS-22: senza veto accertato, non decidibile
            parti = []
            if nv:
                parti.append(f"dati mancanti o incompleti: {len(nv)} sedute non valutabili, {len(lacune)} lacune "
                             f"(prima {lacune[0]['giorno']} {lacune[0]['lato']} {lacune[0]['causa']})")
            if senza_storia:
                parti.append(f"storia insufficiente nei dati: {len(senza_storia)} sedute della verifica con meno di "
                             f"{par.sessioni_rif} sedute ammesse prima (prima {senza_storia[0].isoformat()})")
            if indeterminati:
                x = indeterminati[0]
                parti.append(f"esito indeterminato: {len(indeterminati)} trade a posizione aperta con un minuto "
                             f"contraddittorio (primo {x['data'].isoformat()} "
                             f"{_ora_di_londra(x['minuto_contraddittorio'])})")
            causa = "; ".join(parti)
        rec.update(esito=v["esito"], esito_tecnico="completata", causa=causa, verdetto=v,
                   lacune=lacune, sedute_non_valutabili=[g.isoformat() for g in giorni_verifica if g in nv],
                   sedute_senza_storia=[g.isoformat() for g in senza_storia],                    # #163, riga 13
                   trade_indeterminati=[{"data": x["data"].isoformat(), "lato": x["lato"],
                                         "minuto_contraddittorio": _ora_di_londra(x["minuto_contraddittorio"]),
                                         "stato": "posizione aperta, esito indeterminato"} for x in indeterminati],
                   minuti_contraddittori=minuti_contraddittori(bid, ask, tutte, giorni_sim,
                                                               [x for x in tr if x["r"] is None]),
                   descrizione_h002=None if indeterminati else O.metriche(dentro),   # #162: non sui soli noti
                   coppie=[[g.isoformat(), s, k] for g, (s, k) in zip(giorni_verifica, cp)],   # DGS-16: in ordine
                   feriali_esclusi=[g.isoformat() for g in (verifica[0] + timedelta(days=i)
                                                            for i in range((verifica[1] - verifica[0]).days + 1))
                                    if g.weekday() < 5 and g not in set(giorni_verifica)])
    if CONTROLLO_AMBIENTE:                                                   # #146 (b), #61, #91: prima dell'esito
        controlla_ambiente(sigillo["codice"])
    rec["chiamate_caricatore"] = dict(chiamate)
    rec = _json(rec)
    RV.rendiconta(riserva, id_, rec["esito"], ora, record=rec)                            # 11
    _registra_una_volta(registro, c["ipotesi"], {"ruolo": "esito", "variante": c["variante"], "esito": rec["esito"],
                                                "impronta_impegno": h}, ora)
    _scrivi_rapporto(rapporto, rapporto_da_record(rec))
    return risultato(rec["esito_tecnico"], rec["esito"], h, rapporto)


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)      # #143
    for nome in ("--scheda", "--registro", "--riserva", "--cache", "--cache-sviluppo", "--rapporto"):
        a.add_argument(nome, required=True, type=Path)
    a.add_argument("--prenotazione", required=True)
    a.add_argument("--ora", required=True)
    argv = sys.argv[1:] if argv is None else list(argv)
    nomi = [s.split("=", 1)[0] for s in argv if s.startswith("--")]                       # #153
    ripetute = sorted({n for n in nomi if nomi.count(n) > 1})
    if ripetute:
        print(f"RIFIUTATA: opzione ripetuta {', '.join(ripetute)}: ne serve una sola", file=sys.stderr)
        return 2
    x = a.parse_args(argv)
    if CONTROLLO_AMBIENTE and not getattr(sys, "_tb_avvio_controllato", False):        # PIANO-D51 §3.3
        print("RIFIUTATA: lanciare con python3 -I -S -B brain/laboratorio/esecuzione/avvio.py verifica …: i controlli "
              "vanno fatti prima di importare il codice", file=sys.stderr)
        return 2
    if CONTROLLO_AMBIENTE and getattr(sys, "_tb_scheda_controllata", None) != os.path.realpath(x.scheda):   # #143
        print("RIFIUTATA: scheda diversa da quella controllata dal lanciatore prima degli import", file=sys.stderr)
        return 2
    try:
        r = esegui(x.scheda, x.registro, x.riserva, x.prenotazione, x.cache, x.cache_sviluppo, x.rapporto, x.ora)
    except (ValueError, OSError, S.NonSigillata) as e:                                      # #155, #160, #161
        print(testo_del_fermo(getattr(e, "stato_al_fermo", "non verificabile"), e), file=sys.stderr)
        return 2
    except RapportoNonConsegnato as e:                                                      # #152
        print(f"ESITO REGISTRATO, rapporto non consegnato: {e}. Riparare la destinazione e rilanciare lo stesso "
              f"comando: il rapporto si rigenera dal record, senza leggere i dati", file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False))
    return 0 if r["esito_tecnico"] in ("completata", "rapporto rigenerato") else 3


if __name__ == "__main__":
    sys.exit(main())
