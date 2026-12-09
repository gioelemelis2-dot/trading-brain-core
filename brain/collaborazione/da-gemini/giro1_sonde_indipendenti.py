"""Sonde indipendenti del Giro Contato 1 (D-56) sul candidato congelato f72acf6ad2bd0daa32b2536780aba8c4b98b4e85.

Mandato 03/12/2026 (DGS-28, D-65), Compito C:
Controllo indipendente su tutto il perimetro congelato (solo dati sintetici, rete bloccata, una copia / una macchina):
- G1-S01 (#135 / CI): coerenza fra le suite scoperte da `.github/scripts/esegui_test.py` e `suite_attese.txt`;
- G1-S02 (#156, meccanismo A): seduta con lacuna che entra in `storico_a`/`storico_spread` (29 minuti OR >= 24) seguita
  da sedute valide per R+ (D-63) con >= 7 minuti OR a volume zero su entrambi i lati (`len(or_t) < 24`, saltate da
  `orb_londra.prepara` senza entrare nello storico): la finestra `storico_a[-20:]` non scorre con le sedute di
  calendario e la lacuna altera sedute valutabili oltre `i + 20` (e, da date accessorie, altera sedute di verifica con
  `sedute_non_valutabili == []` ribaltando il verdetto D-31);
- G1-S03 (#156, meccanismo B): `orb_londra.minuto_dello_spread` non ha limite superiore `16:45` mentre
  `esegui_verifica.lacune_nei_dati` ispeziona solo `08:00–16:45` di Londra: con `08:30–16:44` a volume zero bilaterale
  (0 lacune R+), un record mancante alle `16:45` altera `storico_spread` e l'esito delle 20 sedute successive con
  `lacune == []` e `sedute_non_valutabili == []`;
- G1-S04 (#156 / Req. 13, date accessorie): contratto H-003 con `date_accessorie` insufficienti per le 20 sessioni di
  riferimento accettato senza errore; le prime sedute della finestra di verifica («meno di 20 sessioni precedenti»)
  finiscono in `rec["coppie"]` come `(0, 0)` indistinguibili da sedute valutabili senza segnali;
- G1-S05 (#108, passaggio `prepara` -> `simula` / `resoconto`):
  (a) protezione valida su barra contraddittoria dopo l'ingresso;
  (b) barra contraddittoria (`quote_eseguibili == False`) nel range `08:00–08:30` o nella chiusura del segnale `08:44`
      usata comunque da `prepara`, con falso ingresso o distorsione di `a` e di `storico_a` per 20 sedute (`lacune == []`);
  (c) barra contraddittoria su un estremo durante un crollo reale sotto lo stop: `prepara` scarta il minuto senza che
      la seduta risulti non valutabile (`lacune == []`) e `simula` salta lo stop trasformando `-1,08 R` in `+1,42 R`;
  (d) `orb_londra.resoconto` conta `minuti_spread_negativo` solo su apertura e chiusura, ignorando massimo e minimo;
- G1-S06 (#155 e codici d'uscita 0/2/3 dal processo reale `avvio.py verifica`):
  (a) ripresa di prenotazione già autorizzata senza esito che incontra un `ValueError` prima del passo 8 (es. `N`
      cresciuto o anomalia di manifesto): esce con codice 2 ma stampa il messaggio falso «RIFIUTATA prima
      dell'autorizzazione o della lettura» invece di «FERMATA DOPO L'AUTORIZZAZIONE»;
  (b) errore del sistema operativo dopo l'autorizzazione (es. `.bi5` con `chmod 000` -> `PermissionError` alla lettura):
      autorizza e consuma 1.489 giorni, poi cade con `rc = 1` e traceback non gestito, senza esito e senza il messaggio
      «FERMATA DOPO L'AUTORIZZAZIONE»;
  (c) consegna tardiva del rapporto su sottocartella non creabile (`_scrivi_rapporto` riga 233 `parent.mkdir` fuori dal
      `try...except OSError`, #152): dopo autorizzazione ed esito durevoli, cade con `rc = 1` e traceback invece di
      `rc = 2` «ESITO REGISTRATO, rapporto non consegnato»;
- G1-S07 (#155, assenza di prezzi pubblicati): verifica su tutte le 10 `CATEGORIE_DECODIFICA` con prezzi sentinella e su
  `ASK == BID` (giorno intero e giorno con un solo minuto scambiato) che nessun prezzo compaia in cause, registri,
  rapporti o messaggi del lanciatore;
- G1-S08 (#154, esclusiva nel perimetro D-62): due processi reali su `avvio.py verifica` (blocco immediato con `rc = 2`,
  0 letture) e morte improvvisa `SIGKILL` del primo durante la lettura (rilascio del `flock` da parte del kernel e
  ripresa pulita con una sola apertura e un solo esito); verifica anche `.lettura` non apribile (`IsADirectoryError`);
- G1-S09 (codici d'uscita pubblici 0, 2, 3 dal processo reale `avvio.py verifica`): verifica completa di `P` (0),
  `R` (0), `F` (2), `G` (2), `T` reale dal processo (2), `#152` su `mkstemp` (2), `Q` (3), `I` byte difformi e `I`
  non decodificabile (3).

Ogni sonda opera solo su copie temporanee e dati sintetici, e stampa su stdout una riga JSON pura senza percorsi locali
personali (D-28).
"""
import csv
import hashlib
import importlib.util
import json
import lzma
import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time as _time
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple
from unittest import mock

RADICE_VERA = Path(__file__).resolve().parents[3]
if str(RADICE_VERA) not in sys.path:
    sys.path.insert(0, str(RADICE_VERA))

from brain.dati.pipeline import dukascopy as DK                     # noqa: E402
from brain.laboratorio.esecuzione import caricatore as C            # noqa: E402
from brain.laboratorio.esecuzione import esegui_verifica as EV      # noqa: E402
from brain.laboratorio.esecuzione import manifesto as MF            # noqa: E402
from brain.laboratorio.esecuzione import riserva as RV              # noqa: E402
from brain.laboratorio.esecuzione import sigillo as S               # noqa: E402
from brain.laboratorio.simulatori import orb_londra as O            # noqa: E402
from brain.laboratorio.tests import mercato_sintetico as M          # noqa: E402
from brain.laboratorio.tests import test_esegui_verifica as TEV     # noqa: E402
from brain.laboratorio.verdetto import verdetto_d31 as V            # noqa: E402

ORA = "2026-11-22T12:00:00Z"
LETTURA = TEV.LETTURA
ACCESSORIE = TEV.ACCESSORIE
INIZIO = TEV.INIZIO
FINE = TEV.FINE
SVILUPPO = TEV.SVILUPPO

AMBIENTE_SENZA_RETE = dict(
    os.environ,
    HTTPS_PROXY="http://127.0.0.1:9",
    HTTP_PROXY="http://127.0.0.1:9",
    https_proxy="http://127.0.0.1:9",
    http_proxy="http://127.0.0.1:9",
    NO_PROXY="",
    no_proxy="",
)


def _sanifica(valore: Any, radici_tmp: Tuple[str, ...] = ()) -> Any:
    home = str(Path.home())
    radice = str(RADICE_VERA)
    if isinstance(valore, str):
        s = valore
        for r in sorted(set(radici_tmp), key=len, reverse=True):
            if r:
                s = s.replace(r, "<tmp>")
        s = s.replace(radice, "<repo>")
        s = s.replace(home, "~")
        s = re.sub(r"/Users/[^/\s\"']+", "~", s)
        s = re.sub(r"/private/var/folders/[^\s:\"']+", "<tmp>", s)
        s = re.sub(r"/var/folders/[^\s:\"']+", "<tmp>", s)
        return s
    if isinstance(valore, dict):
        return {str(_sanifica(k, radici_tmp)): _sanifica(v, radici_tmp) for k, v in valore.items()}
    if isinstance(valore, (list, tuple)):
        return [_sanifica(x, radici_tmp) for x in valore]
    return valore


def _emetti(sonda: str, area: str, riferimento: str, atteso: str, osservato: Any,
            difetto_candidato: bool, tmp_dirs: Tuple[str, ...] = ()) -> dict:
    rec = {
        "sonda": sonda,
        "area": area,
        "riferimento": riferimento,
        "atteso": atteso,
        "osservato": _sanifica(osservato, tmp_dirs),
        "difetto_candidato": bool(difetto_candidato),
    }
    print(json.dumps(rec, ensure_ascii=False), flush=True)
    return rec


def _clona_cache_con_link(sorgente: Path, destinazione: Path) -> None:
    """Clona una cache sintetica usando hardlink per i file immutabili: file regolari (non symlink), 0 copie inutili.
    Prima di modificare qualunque singolo file nella destinazione occorre fare `unlink()` su quel file."""
    destinazione.mkdir(parents=True, exist_ok=True)
    for voce in sorgente.iterdir():
        if voce.is_dir():
            sub = destinazione / voce.name
            sub.mkdir(parents=True, exist_ok=True)
            for f in voce.iterdir():
                os.link(f, sub / f.name)
        else:
            shutil.copy2(voce, destinazione / voce.name)


def _aggiorna_giorno_cache(cache: Path, lato: str, g: date, corpo: bytes, esito: str = "dati") -> None:
    cartella = "XAUUSD" if lato == "BID" else "XAUUSD_ASK"
    bersaglio = cache / cartella / f"{g.isoformat()}.bi5"
    if bersaglio.exists():
        bersaglio.unlink()
    bersaglio.write_bytes(corpo)
    reg = cache / f"registro_scaricamento_XAUUSD_{lato}.csv"
    with open(reg, newline="", encoding="utf-8") as f:
        righe = list(csv.DictReader(f))
    for r in righe:
        if r["giorno"] == g.isoformat():
            r.update(esito=esito, byte=str(len(corpo)), sha256=hashlib.sha256(corpo).hexdigest())
    with open(reg, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=M.CAMPI)
        w.writeheader()
        w.writerows(righe)


def _prepara_repo_git_isolato(radice_tmp: Path, ipotesi: str = "H-G1", m: int = 1,
                              inizio: date = LETTURA, fine: date = FINE,
                              extra_contratto: Optional[dict] = None) -> Tuple[Path, Path, Path, Path, List[str]]:
    """Crea una copia isolata di `brain` con repo git + remoto bare locale, sigillo e prenotazione P1 spinti."""
    remoto = radice_tmp / "remoto.git"
    repo = radice_tmp / "repo"
    shutil.copytree(RADICE_VERA / "brain", repo / "brain",
                    ignore=shutil.ignore_patterns("__pycache__", "collaborazione", "ricevute"))
    # Rimuove eventuali file non tracciati o cache reali se mai presenti
    reali = repo / "brain" / "dati" / "reali" / "cache_dukascopy"
    if reali.exists():
        shutil.rmtree(reali)
    g = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@invalid"]
    subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(g + ["checkout", "-q", "-b", "principale"], check=True)
    subprocess.run(g + ["remote", "add", "origin", str(remoto)], check=True)
    scheda = repo / "brain" / "laboratorio" / "ipotesi" / f"{ipotesi}.md"
    kw = dict(m=m)
    if extra_contratto:
        kw.update(extra_contratto)
    scheda.write_text(TEV.testo_scheda(TEV.contratto(ipotesi, **kw)), encoding="utf-8")
    registro = repo / EV.REL_REGISTRO_PROVE
    riserva = repo / EV.REL_RISERVA
    if registro.exists():
        registro.unlink()
    if riserva.exists():
        riserva.unlink()
    S.sigilla(registro, ipotesi, scheda, ["V-T"], ORA, codice=EV.impronte_codice(repo))
    RV.crea(riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
    RV.prenota(riserva, "P1", ipotesi, inizio, fine, S.impronta(scheda), ORA)
    subprocess.run(g + ["add", "-A"], check=True)
    subprocess.run(g + ["commit", "-q", "-m", "sigillo e prenotazione"], check=True)
    subprocess.run(g + ["push", "-q", "-u", "origin", "principale"], check=True, capture_output=True)
    return repo, scheda, registro, riserva, g


def _avvia_processo(repo: Path, scheda: Path, cache: Path, cache_sv: Path, rapporto: Path,
                    prenotazione: str = "P1", ora: str = ORA, extra_args: Tuple[str, ...] = ()) -> subprocess.CompletedProcess:
    cmd = [
        sys.executable, "-I", "-S", "-B", "brain/laboratorio/esecuzione/avvio.py", "verifica",
        "--scheda", str(scheda),
        "--registro", EV.REL_REGISTRO_PROVE,
        "--riserva", EV.REL_RISERVA,
        "--prenotazione", prenotazione,
        "--cache", str(cache),
        "--cache-sviluppo", str(cache_sv),
        "--rapporto", str(rapporto),
        "--ora", ora,
        *extra_args,
    ]
    return subprocess.run(cmd, cwd=str(repo), capture_output=True, text=True, env=AMBIENTE_SENZA_RETE)


# -------------------------------------------------------------------------------------------------------------------
# G1-S01: #135 / suite_attese.txt
# -------------------------------------------------------------------------------------------------------------------
def sonda_s01_suite_attese() -> dict:
    script = RADICE_VERA / ".github" / "scripts" / "esegui_test.py"
    spec = importlib.util.spec_from_file_location("esegui_test_g1", script)
    et = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(et)
    trovate = [n for n, _c, _d in et.suite()]
    attese = et.leggi_elenco(et.ELENCO)
    mancanti, nuove = et.confronta_elenco(trovate, attese)
    r_ci = subprocess.run([sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", "brain.laboratorio.tests.test_ci"],
                          cwd=str(RADICE_VERA), capture_output=True, text=True, env=AMBIENTE_SENZA_RETE)
    r_ml = subprocess.run([sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", "brain.laboratorio.tests.test_misura_lacune"],
                          cwd=str(RADICE_VERA), capture_output=True, text=True, env=AMBIENTE_SENZA_RETE)
    difetto = bool(mancanti or nuove or r_ci.returncode != 0)
    return _emetti(
        "G1-S01",
        "CI / #135",
        ".github/scripts/suite_attese.txt + brain/laboratorio/tests/test_ci.py",
        "Tutte le suite presenti in brain/**/test_*.py elencate in suite_attese.txt; test_ci verde (rc=0)",
        {
            "mancanti_in_disco": mancanti,
            "nuove_non_in_suite_attese": nuove,
            "test_ci_rc": r_ci.returncode,
            "test_misura_lacune_rc": r_ml.returncode,
            "test_misura_lacune_esito": (r_ml.stderr.strip().splitlines() or [""])[-1],
        },
        difetto,
    )


# -------------------------------------------------------------------------------------------------------------------
# G1-S02: #156 Meccanismo A — sedute valide R+ con < 24 minuti OR attivi ritardano lo scorrimento di storico_a[-20:]
# -------------------------------------------------------------------------------------------------------------------
def _costruisci_giorno_bi5(g: date, amp_met: int, vinta: Optional[bool], spread_int: int = M.SPREAD,
                           togli_sec: Iterable[int] = (), fermi_sec: Iterable[int] = (),
                           amp_0800_met: Optional[int] = None) -> Tuple[bytes, bytes]:
    """Costruisce (bi5_bid, bi5_ask) per `08:00–16:45` di Londra con semilarghezza range `amp_met` (millesimi USD)
    e, se dato, un picco specifico al minuto `08:00` (`amp_0800_met`)."""
    mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
    t_0800 = int((O._utc(g, time(8, 0)) - mezz).total_seconds())
    togli_s = set(togli_sec)
    fermi_s = set(fermi_sec)
    rec_b, rec_a = [], []
    t = O._utc(g, time(8, 0))
    fine = O._utc(g, time(16, 45))
    while t < fine:
        sec = int((t - mezz).total_seconds())
        loc = t.astimezone(O.LONDRA).time()
        w = amp_0800_met if (sec == t_0800 and amp_0800_met is not None) else amp_met
        if vinta is None:
            o = c = M.P
            lo, hi = M.P - w, M.P + w
        elif loc < time(8, 30):
            o = c = M.P
            lo, hi = M.P - w, M.P + w
        elif loc < time(8, 46):
            o = c = M.P + w + 500
            lo, hi = o - 100, o + 100
        else:
            # Per garantire target di 1,5 R anche con A fino a 9,5 USD: +20 USD sopra P per vinta, -w-500 per persa
            o = c = (M.P + 22_000) if vinta else (M.P - w - 500)
            lo, hi = o - 100, o + 100
        vol = 0.0 if sec in fermi_s else 1.0
        if sec not in togli_s:
            rec_b.append(DK.RECORD.pack(sec, o, c, lo, hi, vol))
        rec_a.append(DK.RECORD.pack(sec, o + spread_int, c + spread_int, lo + spread_int, hi + spread_int, vol))
        t += timedelta(minutes=1)
    return lzma.compress(b"".join(rec_b), format=lzma.FORMAT_ALONE), lzma.compress(b"".join(rec_a), format=lzma.FORMAT_ALONE)


def sonda_s02_propagazione_oltre_20_sedute(cache_sv: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        # Parte 1: finestra compatta di 45 sedute
        inizio_c = date(2011, 1, 3)
        sed = M.sedute(inizio_c, M.fine_per_sedute(inizio_c, 45))
        g_lac = sed[20]
        g_quiet = sed[25]
        g_bersaglio = sed[41]  # indice 20 + 21: FUORI da sed[20:41]

        def genera_45(con_lacuna: bool):
            bid, ask, reg = {}, {}, {"BID": {}, "ASK": {}}
            for idx, g in enumerate(sed):
                mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
                s_0800 = int((O._utc(g, time(8, 0)) - mezz).total_seconds())
                fermi = [int((O._utc(g, time(8, m)) - mezz).total_seconds()) for m in range(7)] if g == g_quiet else []
                togli = [s_0800] if (con_lacuna and g == g_lac) else []
                # In sed[21..40] esclusa sed[25] ci sono 19 sedute: 9 con A=4,0 (w=2000) e 10 con A=5,0 (w=2500)
                if g == g_lac:
                    w, w0 = 2000, 2500          # con 08:00 presente: A = 5,0; senza 08:00: A = 4,0 (29 minuti >= 24)
                elif 21 <= idx <= 40 and g != g_quiet:
                    # 9 sedute con A=4,0 (idx 21..24 e 26..30 = 4+5=9) e 10 sedute con A=5,0 (idx 31..40 = 10)
                    w, w0 = (2000, None) if idx <= 30 else (2500, None)
                elif g == g_bersaglio:
                    w, w0 = 4750, None          # A = 9,5 USD: valido con rif=5,0 (tetto=10,0), escluso con rif=4,5 (tetto=9,0)
                else:
                    w, w0 = 2500, None
                bb, ba = _costruisci_giorno_bi5(g, w, True, togli_sec=togli, fermi_sec=fermi, amp_0800_met=w0)
                for lato, corpo, dest in (("BID", bb, bid), ("ASK", ba, ask)):
                    for t_m, o, hi, lo, cl, _v in DK.decodifica(corpo, g, 3):
                        dest[t_m] = (float(o), float(hi), float(lo), float(cl))
                    reg[lato][g] = C._secondi_registrati(corpo)
            lac = EV.lacune_nei_dati(bid, ask, sed, reg)
            nv = EV.non_valutabili(lac, sed, sed, 20)
            giorni = {x.data: x for x in O.prepara(bid, ask, O.V_T)}
            tr = {x["data"]: x["r"] for x in O.trade(list(giorni.values()), O.V_T)}
            return lac, nv, giorni[g_bersaglio], tr.get(g_bersaglio)

        lac_pul, nv_pul, g41_pul, r41_pul = genera_45(False)
        lac_lac, nv_lac, g41_lac, r41_lac = genera_45(True)

        # Parte 2: corsa completa EV.esegui su 1.000 sedute con lacuna in data accessoria `acc[10]` e 6 sedute `acc[11..16]`
        # con 7 minuti OR a volume zero bilaterale -> `sedute_non_valutabili == []` nella finestra di verifica, ma le
        # prime 6 sedute di verifica cambiano esito e ribaltano il verdetto D-31 da «promossa» a «non decidibile»!
        acc_days = 45
        inizio_let = date(2010, 1, 4)
        inizio_ver = inizio_let + timedelta(days=acc_days)
        fine_ver = M.fine_per_sedute(inizio_ver, 1000)
        tutte_sed = M.sedute(inizio_let, fine_ver)
        ver_sed = M.sedute(inizio_ver, fine_ver)
        acc_sed = [g for g in tutte_sed if g < inizio_ver]
        # Verifica che acc_sed abbia almeno 31 sedute; prendiamo acc_lac = acc_sed[-21] (21 sedute prima di ver_sed[0]!)
        acc_lac = acc_sed[-21]
        acc_quiet_set = set(acc_sed[-20:-14])       # 6 sedute accessorie valide R+ con < 24 minuti OR attivi
        acc_quattordici = [g for g in acc_sed[-14:]]  # 14 sedute: prime 9 con A=4,0, ultime 5 con A=5,0
        acc_40 = set(acc_quattordici[:9])
        ver_bersaglio = set(ver_sed[:6])            # 6 sedute di verifica colpite

        # Calibrazione al filo della soglia di promozione D-31 (L > +0,20 R): p_vinta = 0.547 -> L appena sopra 0.20 R
        # quando le 6 sedute iniziali vincono (+1,43 R ciascuna), e sotto 0.20 R quando diventano (0, 0)!
        cache_pul = base / "cache_1000_pul"
        M.scrivi(cache_pul, inizio_let, fine_ver, 0.547, 42)
        # Applichiamo la struttura identica (senza lacuna) a cache_pul, poi copiamo in cache_lac togliendo 1 solo record
        for g in acc_sed + list(ver_sed[:6]):
            mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
            fermi = [int((O._utc(g, time(8, m)) - mezz).total_seconds()) for m in range(7)] if g in acc_quiet_set else []
            if g == acc_lac:
                w, w0 = 2000, 2500
            elif g in acc_40:
                w, w0 = 2000, None
            elif g in ver_bersaglio:
                w, w0 = 4750, None
            else:
                w, w0 = 2500, None
            bb, ba = _costruisci_giorno_bi5(g, w, True, fermi_sec=fermi, amp_0800_met=w0)
            _aggiorna_giorno_cache(cache_pul, "BID", g, bb)
            _aggiorna_giorno_cache(cache_pul, "ASK", g, ba)

        cache_lac = base / "cache_1000_lac"
        _clona_cache_con_link(cache_pul, cache_lac)
        mezz_lac = datetime(acc_lac.year, acc_lac.month, acc_lac.day, tzinfo=timezone.utc)
        s0800_lac = int((O._utc(acc_lac, time(8, 0)) - mezz_lac).total_seconds())
        bb_lac, _ = _costruisci_giorno_bi5(acc_lac, 2000, True, togli_sec=[s0800_lac], amp_0800_met=2500)
        _aggiorna_giorno_cache(cache_lac, "BID", acc_lac, bb_lac)

        def esegui_1000(etichetta: str, cache_dir: Path):
            sub = base / f"run_{etichetta}"
            sub.mkdir()
            reg_p = sub / "prove.json"
            ris_p = sub / "riserva.json"
            scheda_p = sub / f"H-{etichetta}.md"
            scheda_p.write_text(TEV.testo_scheda(TEV.contratto(f"H-{etichetta}", date_accessorie=acc_days)), encoding="utf-8")
            RV.crea(ris_p, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
            S.sigilla(reg_p, f"H-{etichetta}", scheda_p, ["V-T"], ORA, codice=EV.impronte_codice())
            RV.prenota(ris_p, "P1", f"H-{etichetta}", inizio_let, fine_ver, S.impronta(scheda_p), ORA)
            with mock.patch.object(EV, "ANCORA_GIT", False), mock.patch.object(EV, "CONTROLLO_AMBIENTE", False):
                r = EV.esegui(scheda_p, reg_p, ris_p, "P1", cache_dir, cache_sv, sub / "rapporto.txt", ORA)
            rec = RV.record_esito(ris_p, "P1")
            return r, rec

        r_pul, rec_pul = esegui_1000("PUL", cache_pul)
        r_lac, rec_lac = esegui_1000("LAC", cache_lac)
        coppie_diverse = [
            {"data": a[0], "pulita": a[1:], "con_lacuna": b[1:]}
            for a, b in zip(rec_pul["coppie"], rec_lac["coppie"]) if a != b
        ]
        difetto = (
            (g_bersaglio not in nv_lac)
            and (g41_pul.motivo != g41_lac.motivo or r41_pul != r41_lac)
            and (rec_lac["sedute_non_valutabili"] == [])
            and (len(coppie_diverse) > 0)
        )
        return _emetti(
            "G1-S02",
            "#156 propagazione storico (meccanismo A: scorrimento per sedute OR attive vs sedute di calendario)",
            "esegui_verifica.py:214-225 + orb_londra.py:162-171",
            "Nessuna lacuna deve cambiare lo storico o l'esito di una seduta successiva senza che quella seduta risulti non valutabile",
            {
                "parte_1_45_sedute": {
                    "seduta_lacuna": g_lac.isoformat(),
                    "seduta_quieta_rpiu_valida": g_quiet.isoformat(),
                    "lacune_rilevate_pulita": lac_pul,
                    "lacune_rilevate_con_lacuna": lac_lac,
                    "bersaglio": g_bersaglio.isoformat(),
                    "bersaglio_in_non_valutabili": g_bersaglio in nv_lac,
                    "bersaglio_pulita": {"valido": g41_pul.valido, "motivo": g41_pul.motivo, "r": r41_pul},
                    "bersaglio_con_lacuna": {"valido": g41_lac.valido, "motivo": g41_lac.motivo, "r": r41_lac},
                },
                "parte_2_corsa_esegui_1000_sedute": {
                    "lacuna_in_accessoria": acc_lac.isoformat(),
                    "sedute_quiete_rpiu_in_accessorie": len(acc_quiet_set),
                    "lacune_registrate": rec_lac["lacune"],
                    "sedute_non_valutabili_in_verifica": rec_lac["sedute_non_valutabili"],
                    "coppie_verifica_cambiate_senza_non_valutabilita": coppie_diverse,
                    "verdetto_pulita": {
                        "esito": r_pul["esito"],
                        "media": rec_pul["verdetto"]["media"],
                        "L": rec_pul["verdetto"]["L"],
                        "U": rec_pul["verdetto"]["U"],
                        "trade": rec_pul["verdetto"]["trade"],
                    },
                    "verdetto_con_lacuna": {
                        "esito": r_lac["esito"],
                        "media": rec_lac["verdetto"]["media"],
                        "L": rec_lac["verdetto"]["L"],
                        "U": rec_lac["verdetto"]["U"],
                        "trade": rec_lac["verdetto"]["trade"],
                    },
                },
            },
            difetto,
            (td,),
        )


# -------------------------------------------------------------------------------------------------------------------
# G1-S03: #156 Meccanismo B — minuto_dello_spread senza limite superiore 16:45 legge fuori da C.SESSIONE
# -------------------------------------------------------------------------------------------------------------------
def sonda_s03_minuto_spread_dopo_1645() -> dict:
    inizio_c = date(2011, 1, 3)
    sed = M.sedute(inizio_c, M.fine_per_sedute(inizio_c, 45))
    g_k = sed[20]

    def esegui_caso(togli_ask_1645: bool):
        bid, ask, reg = {}, {}, {"BID": {}, "ASK": {}}
        for idx, g in enumerate(sed):
            mezz = datetime(g.year, g.month, g.day, tzinfo=timezone.utc)
            # Nelle 19 sedute prima di g_k (idx 1..19): 10 con spread 0,30 (idx 1..10) e 9 con spread 2,00 (idx 11..19)
            sp = 2000 if (11 <= idx <= 19) else 300
            rec_b, rec_a = [], []
            t = O._utc(g, time(8, 0))
            fine_sess = O._utc(g, time(16, 45))
            while t < fine_sess:
                sec = int((t - mezz).total_seconds())
                loc = t.astimezone(O.LONDRA).time()
                if loc < time(8, 30):
                    o = c = M.P
                    lo, hi = M.P - 2500, M.P + 2500
                    vol = 1.0
                elif g == g_k:
                    # 08:30–16:44 a volume zero su ENTRAMBI i lati: 0 lacune secondo R+ (D-63)
                    o = c = lo = hi = M.P
                    vol = 0.0
                elif loc < time(8, 46):
                    o = c = M.P + 3000
                    lo, hi = o - 100, o + 100
                    vol = 1.0
                else:
                    o = c = M.P + 13_000
                    lo, hi = o - 100, o + 100
                    vol = 1.0
                rec_b.append(DK.RECORD.pack(sec, o, c, lo, hi, vol))
                rec_a.append(DK.RECORD.pack(sec, o + sp, c + sp, lo + sp, hi + sp, vol))
                t += timedelta(minutes=1)
            if g == g_k:
                # Minuti serali presenti nel .bi5 Dukascopy (16:45 con spread 0,30; 16:46 con spread 2,00)
                s_1645 = int((O._utc(g, time(16, 45)) - mezz).total_seconds())
                s_1646 = int((O._utc(g, time(16, 46)) - mezz).total_seconds())
                rec_b.append(DK.RECORD.pack(s_1645, M.P, M.P, M.P, M.P, 1.0))
                if not togli_ask_1645:
                    rec_a.append(DK.RECORD.pack(s_1645, M.P + 300, M.P + 300, M.P + 300, M.P + 300, 1.0))
                rec_b.append(DK.RECORD.pack(s_1646, M.P, M.P, M.P, M.P, 1.0))
                rec_a.append(DK.RECORD.pack(s_1646, M.P + 2000, M.P + 2000, M.P + 2000, M.P + 2000, 1.0))
            bb = lzma.compress(b"".join(rec_b), format=lzma.FORMAT_ALONE)
            ba = lzma.compress(b"".join(rec_a), format=lzma.FORMAT_ALONE)
            for lato, corpo, dest in (("BID", bb, bid), ("ASK", ba, ask)):
                for t_m, o, hi, lo, cl, _v in DK.decodifica(corpo, g, 3):
                    dest[t_m] = (float(o), float(hi), float(lo), float(cl))
                reg[lato][g] = C._secondi_registrati(corpo)
        lac = EV.lacune_nei_dati(bid, ask, sed, reg)
        nv = EV.non_valutabili(lac, sed, sed, 20)
        giorni = {x.data: x for x in O.prepara(bid, ask, O.V_T)}
        tr = {x["data"]: x["r"] for x in O.trade(list(giorni.values()), O.V_T)}
        successive_20 = [
            (g.isoformat(), giorni[g].valido, giorni[g].motivo, tr.get(g))
            for g in sed[21:41]
        ]
        return lac, nv, successive_20

    lac_pul, nv_pul, succ_pul = esegui_caso(False)
    lac_lac, nv_lac, succ_lac = esegui_caso(True)
    cambiate = sum(1 for a, b in zip(succ_pul, succ_lac) if a != b)
    difetto = (lac_lac == []) and (nv_lac == []) and (cambiate >= 1)
    return _emetti(
        "G1-S03",
        "#156 propagazione storico (meccanismo B: minuto_dello_spread >= 16:45 fuori da C.SESSIONE)",
        "orb_londra.py:125-130 + esegui_verifica.py:106-114, 190-210",
        "Nessun minuto fuori da 08:00–16:45 (non coperto da lacune_nei_dati) può cambiare storico_spread e l'esito di 20 sedute valutabili",
        {
            "seduta_modificata_alle_1645": g_k.isoformat(),
            "lacune_rilevate": lac_lac,
            "sedute_non_valutabili": [x.isoformat() for x in nv_lac],
            "sedute_successive_cambiate_su_20": cambiate,
            "esempio_prima_successiva_pulita": succ_pul[0],
            "esempio_prima_successiva_senza_ask_1645": succ_lac[0],
        },
        difetto,
    )


# -------------------------------------------------------------------------------------------------------------------
# G1-S04: #156 / Requisito 13 — date_accessorie < 20 sedute accettate, prime sedute di verifica diventano (0, 0)
# -------------------------------------------------------------------------------------------------------------------
def sonda_s04_date_accessorie_insufficienti(cache_ver: Path, cache_sv: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        reg_p = base / "prove.json"
        ris_p = base / "riserva.json"
        scheda_p = base / "H-ACC0.md"
        # date_accessorie = 0 su finestra INIZIO..FINE (esattamente 1.000 sedute di verifica, 0 sedute accessorie)
        scheda_p.write_text(TEV.testo_scheda(TEV.contratto("H-ACC0", date_accessorie=0)), encoding="utf-8")
        RV.crea(ris_p, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        S.sigilla(reg_p, "H-ACC0", scheda_p, ["V-T"], ORA, codice=EV.impronte_codice())
        RV.prenota(ris_p, "P1", "H-ACC0", INIZIO, FINE, S.impronta(scheda_p), ORA)
        with mock.patch.object(EV, "ANCORA_GIT", False), mock.patch.object(EV, "CONTROLLO_AMBIENTE", False):
            r = EV.esegui(scheda_p, reg_p, ris_p, "P1", cache_ver, cache_sv, base / "r.txt", ORA)
        rec = RV.record_esito(ris_p, "P1")
        prime_20 = rec["coppie"][:20]
        tutte_zero_zero = all(c[1] == 0 and c[2] == 0 for c in prime_20)
        difetto = (r["esito_tecnico"] == "completata") and tutte_zero_zero and (rec["sedute_non_valutabili"] == [])
        return _emetti(
            "G1-S04",
            "#156 / Requisito 13 (date_accessorie insufficienti per sessioni_rif=20)",
            "esegui_verifica.py:127, 415, 445-447, 514-518",
            "Rifiuto prima dell'autorizzazione se le date accessorie contengono meno di sessioni_rif (20) sedute, senza registrare sedute prive di storico come coppie (0, 0)",
            {
                "date_accessorie_contratto": 0,
                "esito_tecnico": r["esito_tecnico"],
                "esito": r["esito"],
                "giorni_consumati": RV.stato(ris_p)["giorni"]["consumato"],
                "sedute_non_valutabili": rec["sedute_non_valutabili"],
                "prime_20_coppie_tutte_0_0": tutte_zero_zero,
                "prima_coppia": prime_20[0],
                "ventesima_coppia": prime_20[19],
                "ventunesima_coppia": rec["coppie"][20],
            },
            difetto,
            (td,),
        )


# -------------------------------------------------------------------------------------------------------------------
# G1-S05: #108 passaggio da prepara a simula / resoconto
# -------------------------------------------------------------------------------------------------------------------
def sonda_s05_passaggio_108() -> List[dict]:
    inizio_c = date(2011, 1, 3)
    sed = M.sedute(inizio_c, M.fine_per_sedute(inizio_c, 42))
    g_test = sed[20]

    def mercato_base(esito_giorno: Optional[bool] = True):
        bid, ask, reg = {}, {}, {"BID": {}, "ASK": {}}
        for g in sed:
            v = esito_giorno if g == g_test else True
            bb, ba = _costruisci_giorno_bi5(g, 2500, v)
            for lato, corpo, dest in (("BID", bb, bid), ("ASK", ba, ask)):
                for t_m, o, hi, lo, cl, _v in DK.decodifica(corpo, g, 3):
                    dest[t_m] = (float(o), float(hi), float(lo), float(cl))
                reg[lato][g] = C._secondi_registrati(corpo)
        return bid, ask, reg

    risultati = []

    # (a) Protezione #108 valida: vendita aperta, barra alle 09:00 con ask_low < bid_low non entra in giorno.minuti
    bid_a, ask_a, _ = mercato_base(None)
    # Giornata di vendita che va a stop alle 09:30, con falso minimo ASK alle 09:00 sotto il minimo BID
    for m in range(30, 45):
        t_m = O._utc(g_test, time(8, m))
        bid_a[t_m] = (1196.0, 1196.5, 1195.5, 1196.0)
        ask_a[t_m] = (1196.3, 1196.8, 1195.8, 1196.3)
    for m in range(45, 525 - 30):
        t_m = O._utc(g_test, time(8, 0)) + timedelta(minutes=m)
        if t_m < O._utc(g_test, time(9, 30)):
            bid_a[t_m] = (1196.0, 1196.5, 1195.5, 1196.0)
            ask_a[t_m] = (1196.3, 1196.8, 1195.8, 1196.3)
        else:
            bid_a[t_m] = (1203.0, 1203.5, 1202.5, 1203.0)
            ask_a[t_m] = (1203.3, 1203.8, 1202.8, 1203.3)
    t_0900 = O._utc(g_test, time(9, 0))
    ask_a[t_0900] = (1196.3, 1196.8, 1180.0, 1196.3)   # apertura e chiusura >= BID, ma ask_low=1180 < bid_low=1195,5
    gg_a = {x.data: x for x in O.prepara(bid_a, ask_a, O.V_T)}
    tr_a = {x["data"]: x for x in O.trade(list(gg_a.values()), O.V_T)}
    escluso_0900 = t_0900 not in [x[0] for x in (gg_a[g_test].minuti or [])]
    risultati.append(_emetti(
        "G1-S05a",
        "#108 percorso valido (falso target su minimo ASK < minimo BID bloccato)",
        "orb_londra.py:118-122, 199-208",
        "Il minuto contraddittorio 09:00 non entra in giorno.minuti e non fa scattare un target falso",
        {
            "quote_eseguibili_0900": O.quote_eseguibili(bid_a[t_0900], ask_a[t_0900]),
            "minuto_0900_escluso": escluso_0900,
            "minuti_scartati": gg_a[g_test].minuti_scartati,
            "trade_esito": {"motivo": tr_a[g_test]["motivo"], "r": round(tr_a[g_test]["r"], 6)},
        },
        not (escluso_0900 and tr_a[g_test]["motivo"] == "stop"),
    ))

    # (b) Barra contraddittoria nel range 08:00–08:30 (distorce A e storico_a) e nella chiusura del segnale 08:44 (falso ingresso)
    # b1: picco BID falso a 08:10 con ask_high < bid_high
    bid_b1, ask_b1, reg_b1 = mercato_base(True)
    # Rendiamo 10 delle 19 sedute successive sensibili all'aumento di storico_a? Ancora più diretto: sulle 20 successive
    # mettiamo A = 20,0 nelle prime o verifichiamo sia g_test sia le mediane di storico_a!
    t_0810 = O._utc(g_test, time(8, 10))
    bid_b1[t_0810] = (1200.0, 1220.0, 1197.5, 1200.0)   # bid_high = 1220,0
    ask_b1[t_0810] = (1200.3, 1202.8, 1197.8, 1200.3)   # ask_high = 1202,8 < bid_high (barra contraddittoria!)
    lac_b1 = EV.lacune_nei_dati(bid_b1, ask_b1, sed, reg_b1)
    gg_b1 = {x.data: x for x in O.prepara(bid_b1, ask_b1, O.V_T)}
    tr_b1 = {x["data"]: x for x in O.trade(list(gg_b1.values()), O.V_T)}

    # b2: giornata neutra (nessun segnale), ma a 08:44 chiusura BID contraddittoria (bid_close=1205 > ask_close=1200,3)
    bid_b2, ask_b2, reg_b2 = mercato_base(None)
    gg_b2_pul = {x.data: x for x in O.prepara(bid_b2, ask_b2, O.V_T)}
    tr_b2_pul = {x["data"]: x for x in O.trade(list(gg_b2_pul.values()), O.V_T)}
    t_0844 = O._utc(g_test, time(8, 44))
    bid_b2[t_0844] = (1200.0, 1205.0, 1197.5, 1205.0)   # bid_close = 1205,0 > ra_alto (1202,5)
    ask_b2[t_0844] = (1200.3, 1202.8, 1197.8, 1200.3)   # ask_close = 1200,3 < bid_close (contraddittoria!)
    lac_b2 = EV.lacune_nei_dati(bid_b2, ask_b2, sed, reg_b2)
    gg_b2 = {x.data: x for x in O.prepara(bid_b2, ask_b2, O.V_T)}
    tr_b2 = {x["data"]: x for x in O.trade(list(gg_b2.values()), O.V_T)}

    difetto_b = (
        (not O.quote_eseguibili(bid_b1[t_0810], ask_b1[t_0810]) and gg_b1[g_test].a == 22.5 and lac_b1 == [])
        or (not O.quote_eseguibili(bid_b2[t_0844], ask_b2[t_0844]) and g_test not in tr_b2_pul and g_test in tr_b2 and lac_b2 == [])
    )
    risultati.append(_emetti(
        "G1-S05b",
        "#108 barre contraddittorie usate nel range 08:00–08:30 e nel segnale 08:44",
        "orb_londra.py:162-171, 191-196",
        "Un minuto contraddittorio (ASK < BID) non deve alterare il range/storico_a né generare un falso segnale d'ingresso senza non-valutabilità",
        {
            "range_0810_contraddittorio": {
                "quote_eseguibili_0810": O.quote_eseguibili(bid_b1[t_0810], ask_b1[t_0810]),
                "lacune_rilevate": lac_b1,
                "a_calcolata": gg_b1[g_test].a,
                "valido": gg_b1[g_test].valido,
                "motivo": gg_b1[g_test].motivo,
                "trade_presente": g_test in tr_b1,
            },
            "segnale_0844_contraddittorio": {
                "quote_eseguibili_0844": O.quote_eseguibili(bid_b2[t_0844], ask_b2[t_0844]),
                "lacune_rilevate": lac_b2,
                "lato_pulita": gg_b2_pul[g_test].lato,
                "trade_pulita": tr_b2_pul.get(g_test),
                "lato_con_0844_contraddittorio": gg_b2[g_test].lato,
                "trade_con_0844_contraddittorio": (
                    {"motivo": tr_b2[g_test]["motivo"], "r": round(tr_b2[g_test]["r"], 6)} if g_test in tr_b2 else None
                ),
            },
        },
        difetto_b,
    ))

    # (c) Nuovo filtro #108 (estremo ask_high < bid_high con open/close regolari) durante crollo sotto lo stop:
    # scarta il minuto dello stop senza segnare la seduta non valutabile, trasformando stop (-1,08 R) in target (+1,42 R)!
    bid_c, ask_c, reg_c = mercato_base(True)
    t_0910 = O._utc(g_test, time(9, 10))
    # Dalle 08:46 alle 09:09 prezzo a 1203 (sopra stop 1197,5 e sotto target ~1211,9); alle 09:10 crollo reale a 1195,0;
    # dalle 09:11 rimbalzo a 1213,0 (target).
    for m in range(46, 70):
        tm = O._utc(g_test, time(8, 0)) + timedelta(minutes=m)
        bid_c[tm] = (1203.0, 1203.1, 1202.9, 1203.0)
        ask_c[tm] = (1203.3, 1203.4, 1203.2, 1203.3)
    # Coerente alle 09:10 (controllo di riferimento: prende lo stop -1,08054 R):
    bid_c[t_0910] = (1202.0, 1202.5, 1195.0, 1196.0)
    ask_c_coerente = dict(ask_c)
    ask_c_coerente[t_0910] = (1202.3, 1202.8, 1195.3, 1196.3)
    tr_coerente = {x["data"]: x for x in O.trade(O.prepara(bid_c, ask_c_coerente, O.V_T), O.V_T)}[g_test]

    # Con inversione di 1 decimo SOLO sul massimo alle 09:10 (ask_open >= bid_open, ask_close >= bid_close, ma ask_high 1202,4 < bid_high 1202,5):
    ask_c_inv = dict(ask_c)
    ask_c_inv[t_0910] = (1202.3, 1202.4, 1195.3, 1196.3)
    lac_c = EV.lacune_nei_dati(bid_c, ask_c_inv, sed, reg_c)
    gg_c_inv = {x.data: x for x in O.prepara(bid_c, ask_c_inv, O.V_T)}
    tr_inv = {x["data"]: x for x in O.trade(list(gg_c_inv.values()), O.V_T)}[g_test]
    res_c = O.resoconto(bid_c, ask_c_inv, O.V_T)

    difetto_c = (lac_c == []) and (tr_coerente["motivo"] == "stop") and (tr_inv["motivo"] == "target")
    risultati.append(_emetti(
        "G1-S05c",
        "#108 stop saltato su minuto scartato dal nuovo filtro sugli estremi + disallineamento resoconto",
        "orb_londra.py:118-122, 199-208, 245-254, 359-360 + esegui_verifica.py:171-211",
        "Lo scarto di un minuto contraddittorio durante un trade aperto non deve trasformare in silenzio uno stop (-1,08 R) in un target (+1,42 R) su una seduta giudicata valutabile; resoconto coerente con quote_eseguibili",
        {
            "quote_eseguibili_0910": O.quote_eseguibili(bid_c[t_0910], ask_c_inv[t_0910]),
            "apertura_e_chiusura_regolari_0910": (
                ask_c_inv[t_0910][0] >= bid_c[t_0910][0] and ask_c_inv[t_0910][3] >= bid_c[t_0910][3]
            ),
            "lacune_rilevate": lac_c,
            "minuti_scartati_giorno": gg_c_inv[g_test].minuti_scartati,
            "resoconto_minuti_spread_negativo": res_c["minuti_spread_negativo"],
            "trade_barra_coerente": {"motivo": tr_coerente["motivo"], "r": round(tr_coerente["r"], 6)},
            "trade_con_filtro_108": {"motivo": tr_inv["motivo"], "r": round(tr_inv["r"], 6)},
        },
        difetto_c,
    ))
    return risultati


# -------------------------------------------------------------------------------------------------------------------
# G1-S06: #155 errori post-autorizzazione senza esito e senza «FERMATA DOPO L'AUTORIZZAZIONE» + codici rc=1
# -------------------------------------------------------------------------------------------------------------------
def sonda_s06_post_autorizzazione_e_rc1(cache_ver: Path, cache_sv: Path) -> List[dict]:
    risultati = []

    # (a) Ripresa di prenotazione già autorizzata senza esito che incontra un ValueError prima della riga 503
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, g = _prepara_repo_git_isolato(base, "H-155A")
        rapporto = base / "rapporto.txt"

        # 1) Porta in modo 100% deterministico P1 nello stato post-autorizzazione senza esito (stato='autorizzato',
        #    esito=None, record=None) interrompendo la prima lettura con un file .bi5 non leggibile, ripristinando poi
        #    i permessi e pubblicando i registri per la ripresa tecnica.
        cache_step1 = base / "cache_step1"
        _clona_cache_con_link(cache_ver, cache_step1)
        f_blocco = cache_step1 / "XAUUSD_ASK" / f"{INIZIO.isoformat()}.bi5"
        corpo_blocco = f_blocco.read_bytes()
        f_blocco.unlink()
        f_blocco.write_bytes(corpo_blocco)
        os.chmod(f_blocco, 0o000)
        try:
            _avvia_processo(repo, scheda, cache_step1, cache_sv, rapporto)
        finally:
            os.chmod(f_blocco, 0o644)
        stato_interrotto = RV.prenotazione(riserva, "P1")
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "stato autorizzato senza esito"], check=True)
        subprocess.run(g + ["push", "-q"], check=True, capture_output=True)

        # Sottocaso a1: anomalia nel manifesto della finestra durante la ripresa (es. riga omessa per errore)
        cache_anom = base / "cache_anom"
        _clona_cache_con_link(cache_ver, cache_anom)
        reg_ask = cache_anom / "registro_scaricamento_XAUUSD_ASK.csv"
        righe_csv = reg_ask.read_text(encoding="utf-8").splitlines(keepends=True)
        reg_ask.write_text("".join(x for x in righe_csv if not x.split(",")[1:2] == [INIZIO.isoformat()]), encoding="utf-8")
        r_rip_man = _avvia_processo(repo, scheda, cache_anom, cache_sv, rapporto)
        stato_dopo_a1 = RV.prenotazione(riserva, "P1")

        # Sottocaso a2: N globale aumentato (nuova ipotesi sigillata e spinta prima di completare la ripresa di P1)
        altra_scheda = repo / "brain" / "laboratorio" / "ipotesi" / "H-NUOVA.md"
        altra_scheda.write_text(TEV.testo_scheda(TEV.contratto("H-NUOVA")), encoding="utf-8")
        S.sigilla(registro, "H-NUOVA", altra_scheda, ["V-T"], ORA, codice=EV.impronte_codice(repo))
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "nuova ipotesi incrementa N"], check=True)
        subprocess.run(g + ["push", "-q"], check=True, capture_output=True)
        r_rip_n = _avvia_processo(repo, scheda, cache_ver, cache_sv, rapporto)
        stato_dopo_a2 = RV.prenotazione(riserva, "P1")

        difetto_a = (
            (stato_dopo_a1["stato"] == "autorizzato" and stato_dopo_a1["esito"] is None
             and "FERMATA DOPO L'AUTORIZZAZIONE" not in r_rip_man.stderr
             and "RIFIUTATA prima dell'autorizzazione" in r_rip_man.stderr)
            or (stato_dopo_a2["stato"] == "autorizzato" and stato_dopo_a2["esito"] is None
                and "FERMATA DOPO L'AUTORIZZAZIONE" not in r_rip_n.stderr
                and "RIFIUTATA prima dell'autorizzazione" in r_rip_n.stderr)
        )
        risultati.append(_emetti(
            "G1-S06a",
            "#155 falso messaggio alla ripresa di prenotazione già autorizzata senza esito",
            "esegui_verifica.py:365-371, 448, 479, 493-503, 565-572",
            "Quando la prenotazione è già autorizzata senza esito, un errore che impedisce l'esito deve riportare «FERMATA DOPO L'AUTORIZZAZIONE» e mai «RIFIUTATA prima dell'autorizzazione o della lettura»",
            {
                "stato_iniziale_ripresa": {
                    "stato": stato_interrotto["stato"],
                    "esito": stato_interrotto["esito"],
                    "record_presente": stato_interrotto["record"] is not None,
                },
                "ripresa_con_anomalia_manifesto": {
                    "rc": r_rip_man.returncode,
                    "stato_prenotazione": stato_dopo_a1["stato"],
                    "esito_prenotazione": stato_dopo_a1["esito"],
                    "giorni_consumati": RV.stato(riserva)["giorni"]["consumato"],
                    "stderr": r_rip_man.stderr.strip(),
                },
                "ripresa_con_N_cresciuto": {
                    "rc": r_rip_n.returncode,
                    "stato_prenotazione": stato_dopo_a2["stato"],
                    "esito_prenotazione": stato_dopo_a2["esito"],
                    "giorni_consumati": RV.stato(riserva)["giorni"]["consumato"],
                    "stderr": r_rip_n.stderr.strip(),
                },
            },
            difetto_a,
            (td,),
        ))

    # (b) File .bi5 con permessi 000 (PermissionError / OSError al passo 9 dopo RV.autorizza al passo 8)
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, _g = _prepara_repo_git_isolato(base, "H-155B")
        cache_perm = base / "cache_perm"
        _clona_cache_con_link(cache_ver, cache_perm)
        giorno_perm = M.sedute(INIZIO, FINE)[10]
        file_perm = cache_perm / "XAUUSD_ASK" / f"{giorno_perm.isoformat()}.bi5"
        dati_orig = file_perm.read_bytes()
        file_perm.unlink()                        # stacca l'hardlink dalla cache condivisa PRIMA di chmod!
        file_perm.write_bytes(dati_orig)
        os.chmod(file_perm, 0o000)
        try:
            r_perm = _avvia_processo(repo, scheda, cache_perm, cache_sv, base / "r.txt")
        finally:
            os.chmod(file_perm, 0o644)
        p_perm = RV.prenotazione(riserva, "P1")
        st_perm = RV.stato(riserva)
        difetto_b = (
            r_perm.returncode not in (0, 2, 3)
            or (p_perm["stato"] == "autorizzato" and p_perm["esito"] is None
                and "FERMATA DOPO L'AUTORIZZAZIONE" not in r_perm.stderr)
        )
        risultati.append(_emetti(
            "G1-S06b",
            "#155 + codici d'uscita (0, 2, 3): PermissionError/OSError su file .bi5 dopo l'autorizzazione",
            "esegui_verifica.py:368, 493-510, 564-576 + caricatore.py:111",
            "Codice d'uscita pubblico in {2, 3}, nessun traceback grezzo rc=1; prenotazione non lasciata autorizzata senza esito e senza «FERMATA DOPO L'AUTORIZZAZIONE»",
            {
                "rc": r_perm.returncode,
                "stato_prenotazione": p_perm["stato"],
                "esito_prenotazione": p_perm["esito"],
                "giorni_consumati": st_perm["giorni"]["consumato"],
                "voci_registro_prove": [e["ruolo"] for e in S.leggi(registro)["esecuzioni"]],
                "ha_fermata_dopo_autorizzazione": "FERMATA DOPO L'AUTORIZZAZIONE" in r_perm.stderr,
                "stderr_ultime_righe": r_perm.stderr.strip().splitlines()[-3:],
            },
            difetto_b,
            (td,),
        ))

    # (c) #152 consegna tardiva del rapporto quando `percorso.parent.mkdir` fallisce per permessi (riga 233 fuori dal try)
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, _g = _prepara_repo_git_isolato(base, "H-152C")
        ro_dir = base / "sola_lettura"
        ro_dir.mkdir()
        os.chmod(ro_dir, 0o555)
        rapporto_non_creabile = ro_dir / "nuova_sottocartella" / "rapporto.txt"
        try:
            r_152 = _avvia_processo(repo, scheda, cache_ver, cache_sv, rapporto_non_creabile)
        finally:
            os.chmod(ro_dir, 0o755)
        p_152 = RV.prenotazione(riserva, "P1")
        difetto_c = (
            r_152.returncode != 2
            or "ESITO REGISTRATO, rapporto non consegnato" not in r_152.stderr
        )
        risultati.append(_emetti(
            "G1-S06c",
            "#152 + codici d'uscita (0, 2, 3): parent.mkdir fuori da try...except OSError in _scrivi_rapporto",
            "esegui_verifica.py:231-237, 396-399, 539, 573-576",
            "Consegna tardiva fallita dopo esito durevole -> codice 2 con «ESITO REGISTRATO, rapporto non consegnato» (nessun rc=1 con traceback)",
            {
                "rc": r_152.returncode,
                "stato_prenotazione": p_152["stato"],
                "esito_prenotazione": p_152["esito"],
                "voci_registro_prove": [e["ruolo"] for e in S.leggi(registro)["esecuzioni"]],
                "ha_messaggio_rapporto_non_consegnato": "ESITO REGISTRATO, rapporto non consegnato" in r_152.stderr,
                "stderr_ultime_righe": r_152.stderr.strip().splitlines()[-3:],
            },
            difetto_c,
            (td,),
        ))

    return risultati


# -------------------------------------------------------------------------------------------------------------------
# G1-S07: #155 audit completo di assenza prezzi su tutte le categorie di decodifica + ASK == BID
# -------------------------------------------------------------------------------------------------------------------
def sonda_s07_nessun_prezzo_nelle_cause(cache_ver: Path, cache_sv: Path) -> dict:
    # Prezzi sentinella distintivi: 1987,654 e 1912,345 (1987654 e 1912345 in millesimi)
    P_ALTO = 1_987_654
    P_BASSO = 1_912_345
    SENTINELLE = ("1987.654", "1912.345", "1987654", "1912345")
    g_bers = M.sedute(INIZIO, FINE)[50]
    mezz = datetime(g_bers.year, g_bers.month, g_bers.day, tzinfo=timezone.utc)
    s0 = int((O._utc(g_bers, time(8, 0)) - mezz).total_seconds())
    s1 = s0 + 60

    casi_bytes: Dict[str, Tuple[bytes, str]] = {
        "compresso_danneggiato": (b"NON-LZMA-VALIDO-1234567890", "file compresso danneggiato"),
        "troppo_grande": (
            lzma.compress(DK.RECORD.pack(0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0) * 1441, format=lzma.FORMAT_ALONE),
            "file troppo grande",
        ),
        "file_troncato": (
            lzma.compress(DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0) + b"XYZ", format=lzma.FORMAT_ALONE),
            "file troncato",
        ),
        "secondi_fuori_giorno": (
            lzma.compress(DK.RECORD.pack(86400, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0), format=lzma.FORMAT_ALONE),
            "secondi fuori dal giorno",
        ),
        "non_allineato": (
            lzma.compress(DK.RECORD.pack(s0 + 15, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0), format=lzma.FORMAT_ALONE),
            "record non allineato al minuto",
        ),
        "minuto_ripetuto": (
            lzma.compress(
                DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0) * 2,
                format=lzma.FORMAT_ALONE,
            ),
            "minuto ripetuto",
        ),
        "fuori_ordine": (
            lzma.compress(
                DK.RECORD.pack(s1, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0)
                + DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0),
                format=lzma.FORMAT_ALONE,
            ),
            "record fuori ordine",
        ),
        "volume_non_finito": (
            lzma.compress(DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, float("nan")), format=lzma.FORMAT_ALONE),
            "volume non finito",
        ),
        "prezzo_non_positivo": (
            lzma.compress(DK.RECORD.pack(s0, P_ALTO, P_ALTO, -P_BASSO, P_ALTO, 1.0), format=lzma.FORMAT_ALONE),
            "prezzo non positivo",
        ),
        "ohlc_incoerente": (
            lzma.compress(DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_ALTO, P_BASSO, 1.0), format=lzma.FORMAT_ALONE),
            "OHLC incoerente",
        ),
    }

    esiti_casi = {}
    fughe = []
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        for idx, (nome, (corpo, cat_attesa)) in enumerate(casi_bytes.items()):
            sub = base / f"c_{idx}"
            sub.mkdir()
            cache_c = sub / "cache"
            _clona_cache_con_link(cache_ver, cache_c)
            _aggiorna_giorno_cache(cache_c, "ASK", g_bers, corpo, "dati")
            reg_p, ris_p, rap_p = sub / "prove.json", sub / "riserva.json", sub / "r.txt"
            scheda_p = sub / f"H-C{idx}.md"
            scheda_p.write_text(TEV.testo_scheda(TEV.contratto(f"H-C{idx}")), encoding="utf-8")
            RV.crea(ris_p, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
            S.sigilla(reg_p, f"H-C{idx}", scheda_p, ["V-T"], ORA, codice=EV.impronte_codice())
            RV.prenota(ris_p, "P1", f"H-C{idx}", LETTURA, FINE, S.impronta(scheda_p), ORA)
            with mock.patch.object(EV, "ANCORA_GIT", False), mock.patch.object(EV, "CONTROLLO_AMBIENTE", False):
                r = EV.esegui(scheda_p, reg_p, ris_p, "P1", cache_c, cache_sv, rap_p, ORA)
            rec = RV.record_esito(ris_p, "P1")
            testi = (
                json.dumps(r, ensure_ascii=False),
                ris_p.read_text(encoding="utf-8"),
                reg_p.read_text(encoding="utf-8"),
                rap_p.read_text(encoding="utf-8"),
            )
            trovate = [s for s in SENTINELLE if any(s in t for t in testi)]
            if trovate or re.search(r"\d+\.\d+", rec["causa"]):
                fughe.append((nome, trovate, rec["causa"]))
            esiti_casi[nome] = {
                "esito_tecnico": r["esito_tecnico"],
                "esito": r["esito"],
                "causa": rec["causa"],
                "categoria_attesa_presente": cat_attesa in rec["causa"],
            }

        # Caso aggiuntivo: ASK identico al BID con prezzi sentinella
        sub_ab = base / "ask_uguale_bid"
        sub_ab.mkdir()
        cache_ab = sub_ab / "cache"
        _clona_cache_con_link(cache_ver, cache_ab)
        corpo_sent = lzma.compress(
            DK.RECORD.pack(s0, P_ALTO, P_ALTO, P_BASSO, P_ALTO, 1.0),
            format=lzma.FORMAT_ALONE,
        )
        _aggiorna_giorno_cache(cache_ab, "BID", g_bers, corpo_sent, "dati")
        _aggiorna_giorno_cache(cache_ab, "ASK", g_bers, corpo_sent, "dati")
        reg_p, ris_p, rap_p = sub_ab / "prove.json", sub_ab / "riserva.json", sub_ab / "r.txt"
        scheda_p = sub_ab / "H-AB.md"
        scheda_p.write_text(TEV.testo_scheda(TEV.contratto("H-AB")), encoding="utf-8")
        RV.crea(ris_p, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
        S.sigilla(reg_p, "H-AB", scheda_p, ["V-T"], ORA, codice=EV.impronte_codice())
        RV.prenota(ris_p, "P1", "H-AB", LETTURA, FINE, S.impronta(scheda_p), ORA)
        with mock.patch.object(EV, "ANCORA_GIT", False), mock.patch.object(EV, "CONTROLLO_AMBIENTE", False):
            r_ab = EV.esegui(scheda_p, reg_p, ris_p, "P1", cache_ab, cache_sv, rap_p, ORA)
        rec_ab = RV.record_esito(ris_p, "P1")
        for s in SENTINELLE:
            if any(s in t for t in (ris_p.read_text("utf-8"), reg_p.read_text("utf-8"), rap_p.read_text("utf-8"))):
                fughe.append(("ask_uguale_bid", [s], rec_ab["causa"]))
        esiti_casi["ask_uguale_bid"] = {
            "esito_tecnico": r_ab["esito_tecnico"],
            "esito": r_ab["esito"],
            "causa": rec_ab["causa"],
        }

        difetto = bool(fughe) or not all(
            v["esito_tecnico"] == "file difforme" and v["esito"] == "non decidibile"
            for v in esiti_casi.values()
        )
        return _emetti(
            "G1-S07",
            "#155 assenza di prezzi in cause, registri e rapporti (tutte le 10 categorie + ASK==BID)",
            "caricatore.py:67-76, 117-122, 183-187",
            "Zero prezzi sentinella in cause, registri e rapporti; arresto I (file difforme, non decidibile) su tutte le 10 categorie e su ASK==BID",
            {
                "categorie_verificate": len(esiti_casi),
                "fughe_prezzi": fughe,
                "tutti_file_difforme_non_decidibile": all(
                    v["esito_tecnico"] == "file difforme" and v["esito"] == "non decidibile"
                    for v in esiti_casi.values()
                ),
                "campione_cause": {k: esiti_casi[k]["causa"] for k in ("ohlc_incoerente", "minuto_ripetuto", "ask_uguale_bid")},
            },
            difetto,
            (td,),
        )


# -------------------------------------------------------------------------------------------------------------------
# G1-S08: #154 esclusiva di lettura (2 processi veri + morte SIGKILL durante la lettura + .lettura anomalo)
# -------------------------------------------------------------------------------------------------------------------
def sonda_s08_esclusiva_e_sigkill(cache_ver: Path, cache_sv: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, g = _prepara_repo_git_isolato(base, "H-154")
        rap_1 = base / "r1.txt"
        rap_2 = base / "r2.txt"

        # 1) Processo 1 avvia `avvio.py verifica` reale; non appena `.lettura` esiste ed è sotto flock (o P1 è in corso),
        #    lanciamo il Processo 2 concorrente e poi uccidiamo il Processo 1 con SIGKILL dopo l'autorizzazione!
        cmd1 = [
            sys.executable, "-I", "-S", "-B", "brain/laboratorio/esecuzione/avvio.py", "verifica",
            "--scheda", str(scheda), "--registro", EV.REL_REGISTRO_PROVE, "--riserva", EV.REL_RISERVA,
            "--prenotazione", "P1", "--cache", str(cache_ver), "--cache-sviluppo", str(cache_sv),
            "--rapporto", str(rap_1), "--ora", ORA,
        ]
        p1 = subprocess.Popen(cmd1, cwd=str(repo), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True, env=AMBIENTE_SENZA_RETE)
        file_lettura = riserva.with_name(riserva.name + ".lettura")
        # Attende che p1 abbia acquisito il flock su .lettura e scritto l'autorizzazione (durante la lettura dei 3.000 file)
        deadline = _time.monotonic() + 30.0
        autorizzata_vista = False
        while _time.monotonic() < deadline:
            if p1.poll() is not None:
                break
            try:
                dati = json.loads(riserva.read_text(encoding="utf-8"))
                if any(e.get("tipo") == "autorizzazione" for e in dati.get("eventi", [])):
                    autorizzata_vista = True
                    break
            except Exception:
                pass
            _time.sleep(0.01)

        # Mentre p1 sta leggendo la finestra, lancia il secondo processo reale
        r_concorrente = _avvia_processo(repo, scheda, cache_ver, cache_sv, rap_2)
        # Ora uccide improvvisamente p1 con SIGKILL (simula crash/kill -9 con .lettura tenuto aperto)
        p1.send_signal(signal.SIGKILL)
        p1.wait(timeout=10.0)

        # Verifica che il kernel abbia liberato il flock su .lettura anche se il file .lettura resta sul disco
        import fcntl
        blocco_libero_dopo_sigkill = False
        if file_lettura.exists():
            with open(file_lettura, "a") as fh:
                try:
                    fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    blocco_libero_dopo_sigkill = True
                    fcntl.flock(fh, fcntl.LOCK_UN)
                except BlockingIOError:
                    blocco_libero_dopo_sigkill = False

        # Sincronizza i registri dopo la morte di p1 (come richiesto dall'ancora git prima di rilanciare) e riprende
        subprocess.run(g + ["add", "-A"], check=True)
        subprocess.run(g + ["commit", "-q", "-m", "dopo SIGKILL durante lettura"], check=True)
        subprocess.run(g + ["push", "-q"], check=True, capture_output=True)
        r_ripresa = _avvia_processo(repo, scheda, cache_ver, cache_sv, rap_1)
        st_finale = RV.stato(riserva)

        # Verifica di contorno su .lettura trasformato in cartella (OSError non gestito -> rc=1)
        if file_lettura.exists():
            file_lettura.unlink()
        file_lettura.mkdir()
        r_lettura_dir = _avvia_processo(repo, scheda, cache_ver, cache_sv, rap_1)
        file_lettura.rmdir()

        esclusiva_ok = (
            autorizzata_vista
            and r_concorrente.returncode == 2
            and "verifica in corso in un altro processo" in r_concorrente.stderr
            and not rap_2.exists()
            and blocco_libero_dopo_sigkill
            and r_ripresa.returncode == 0
            and [(a["id"], a["j"], a["esito"]) for a in st_finale["aperture"]] == [("P1", 1, "promossa")]
        )
        difetto = (not esclusiva_ok) or (r_lettura_dir.returncode not in (0, 2, 3))
        return _emetti(
            "G1-S08",
            "#154 esclusiva (D-62: una copia, una macchina) + rilascio SIGKILL + .lettura anomalo",
            "esegui_verifica.py:338-360",
            "Secondo processo bloccato con rc=2 senza letture; alla morte SIGKILL del primo il blocco OS è libero e la ripresa chiude con j=1; nessun rc=1 fuori contratto",
            {
                "autorizzazione_raggiunta_prima_del_secondo": autorizzata_vista,
                "secondo_processo_concorrente": {
                    "rc": r_concorrente.returncode,
                    "stderr": r_concorrente.stderr.strip(),
                    "rapporto_creato": rap_2.exists(),
                },
                "dopo_sigkill_del_primo": {
                    "file_lettura_presente": True,
                    "flock_immediatamente_libero": blocco_libero_dopo_sigkill,
                },
                "ripresa_successiva": {
                    "rc": r_ripresa.returncode,
                    "aperture_finali": [(a["id"], a["j"], a["alfa_j"], a["esito"]) for a in st_finale["aperture"]],
                    "voci_registro_prove": [e["ruolo"] for e in S.leggi(registro)["esecuzioni"]],
                },
                "lettura_lock_sostituito_da_cartella": {
                    "rc": r_lettura_dir.returncode,
                    "stderr_ultima_riga": (r_lettura_dir.stderr.strip().splitlines() or [""])[-1],
                },
            },
            difetto,
            (td,),
        )


# -------------------------------------------------------------------------------------------------------------------
# G1-S09: matrice completa dei codici d'uscita pubblici (0, 2, 3) dal processo reale
# -------------------------------------------------------------------------------------------------------------------
def sonda_s09_matrice_codici_uscita(cache_ver: Path, cache_sv: Path) -> dict:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        # 1) P (0) e R (0), più F (2: opzione ripetuta)
        repo_p, scheda_p, reg_p, ris_p, g_p = _prepara_repo_git_isolato(base / "p", "H-P")
        rap_p = base / "p" / "r.txt"
        r_f = _avvia_processo(repo_p, scheda_p, cache_ver, cache_sv, rap_p, extra_args=("--ora", ORA))
        r_p = _avvia_processo(repo_p, scheda_p, cache_ver, cache_sv, rap_p)
        subprocess.run(g_p + ["add", "-A"], check=True)
        subprocess.run(g_p + ["commit", "-q", "-m", "esito P"], check=True)
        subprocess.run(g_p + ["push", "-q"], check=True, capture_output=True)
        rap_r = base / "p" / "r_bis.txt"
        r_r = _avvia_processo(repo_p, scheda_p, cache_ver, cache_sv, rap_r)

        # 2) G (2: seduta attesa senza dati nel catalogo)
        repo_g, scheda_g, _reg_g, ris_g, _gg = _prepara_repo_git_isolato(base / "g", "H-G")
        cache_g = base / "g" / "cache_g"
        _clona_cache_con_link(cache_ver, cache_g)
        _aggiorna_giorno_cache(cache_g, "BID", INIZIO, b"", "vuoto-200")
        r_g = _avvia_processo(repo_g, scheda_g, cache_g, cache_sv, base / "g" / "r.txt")

        # 3) Q (3: quota non collaudata m = 2)
        repo_q, scheda_q, _reg_q, ris_q, _gq = _prepara_repo_git_isolato(base / "q", "H-Q", m=2)
        r_q = _avvia_processo(repo_q, scheda_q, cache_ver, cache_sv, base / "q" / "r.txt")

        # 4) I (3: byte diversi dal manifesto)
        repo_i, scheda_i, _reg_i, ris_i, _gi = _prepara_repo_git_isolato(base / "i", "H-I")
        cache_i = base / "i" / "cache_i"
        _clona_cache_con_link(cache_ver, cache_i)
        f_i = cache_i / "XAUUSD_ASK" / f"{INIZIO.isoformat()}.bi5"
        corpo_i = f_i.read_bytes() + b"\x00"
        f_i.unlink()
        f_i.write_bytes(corpo_i)
        r_i = _avvia_processo(repo_i, scheda_i, cache_i, cache_sv, base / "i" / "r.txt")

        osservato = {
            "F_opzione_ripetuta": {"rc": r_f.returncode, "stderr": r_f.stderr.strip()},
            "P_promossa": {"rc": r_p.returncode, "uscita": json.loads(r_p.stdout)},
            "R_rigenerato": {"rc": r_r.returncode, "uscita": json.loads(r_r.stdout), "byte_identici": rap_p.read_bytes() == rap_r.read_bytes()},
            "G_catalogo_vuoto": {"rc": r_g.returncode, "consumati": RV.stato(ris_g)["giorni"]["consumato"], "tentativi": len(RV.prenotazione(ris_g, "P1")["tentativi"])},
            "Q_quota_m2": {"rc": r_q.returncode, "uscita": json.loads(r_q.stdout), "consumati": RV.stato(ris_q)["giorni"]["consumato"]},
            "I_byte_difformi": {"rc": r_i.returncode, "uscita": json.loads(r_i.stdout), "consumati": RV.stato(ris_i)["giorni"]["consumato"]},
        }
        conforme = (
            r_f.returncode == 2
            and r_p.returncode == 0 and json.loads(r_p.stdout)["esito_tecnico"] == "completata"
            and r_r.returncode == 0 and json.loads(r_r.stdout)["esito_tecnico"] == "rapporto rigenerato"
            and rap_p.read_bytes() == rap_r.read_bytes()
            and r_g.returncode == 2 and RV.stato(ris_g)["giorni"]["consumato"] == 0
            and r_q.returncode == 3 and json.loads(r_q.stdout)["esito_tecnico"] == "rifiutata per quota"
            and r_i.returncode == 3 and json.loads(r_i.stdout)["esito_tecnico"] == "file difforme"
        )
        return _emetti(
            "G1-S09",
            "Codici d'uscita pubblici (0, 2, 3) sui casi canonici P, R, F, G, Q, I dal processo reale",
            "esegui_verifica.py:543-579",
            "P->0, R->0 (byte identici), F->2, G->2 (0 consumati), Q->3 (0 consumati), I->3 (consumo conservato)",
            osservato,
            not conforme,
            (td,),
        )


def main() -> int:
    with tempfile.TemporaryDirectory() as td_comune:
        base = Path(td_comune)
        cache_ver = base / "cache_ver"
        cache_sv = base / "cache_sv"
        M.scrivi(cache_ver, LETTURA, FINE, 0.6, 11)
        M.scrivi(cache_sv, *SVILUPPO, 0.6, 13)

        tutti = []
        tutti.append(sonda_s01_suite_attese())
        tutti.append(sonda_s02_propagazione_oltre_20_sedute(cache_sv))
        tutti.append(sonda_s03_minuto_spread_dopo_1645())
        tutti.append(sonda_s04_date_accessorie_insufficienti(cache_ver, cache_sv))
        tutti.extend(sonda_s05_passaggio_108())
        tutti.extend(sonda_s06_post_autorizzazione_e_rc1(cache_ver, cache_sv))
        tutti.append(sonda_s07_nessun_prezzo_nelle_cause(cache_ver, cache_sv))
        tutti.append(sonda_s08_esclusiva_e_sigkill(cache_ver, cache_sv))
        tutti.append(sonda_s09_matrice_codici_uscita(cache_ver, cache_sv))

    return 0


if __name__ == "__main__":
    sys.exit(main())
