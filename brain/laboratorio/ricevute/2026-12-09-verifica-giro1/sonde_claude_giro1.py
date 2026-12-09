"""Sonde di Claude per verificare i rilievi G1-01 … G1-07 di Gemini (Giro 1, D-56) sul candidato congelato f72acf6.

Costruzione indipendente da `giro1_sonde_indipendenti.py` di Gemini: i mercati sono scritti direttamente come
dizionari di minuti (non come file .bi5), con indici, ampiezze e direzioni diversi; gli errori del sistema operativo
si ottengono con mezzi che funzionano anche da amministratore (una cartella al posto di un file), non con i permessi.
Solo dati inventati, rete bloccata dal chiamante, nessun file del progetto modificato: tutto avviene in cartelle
temporanee. Uscita: una riga JSON per sonda, senza percorsi locali.

Uso: python3 -I -B sonde_claude_giro1.py <radice del candidato>   (con HTTPS_PROXY/HTTP_PROXY=http://127.0.0.1:9)
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from unittest import mock

RADICE = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RADICE))

from brain.laboratorio.esecuzione import esegui_verifica as EV            # noqa: E402
from brain.laboratorio.esecuzione import riserva as RV                    # noqa: E402
from brain.laboratorio.esecuzione import sigillo as S                     # noqa: E402
from brain.laboratorio.simulatori import orb_londra as O                  # noqa: E402
from brain.laboratorio.tests import mercato_sintetico as M                # noqa: E402
from brain.laboratorio.tests import test_esegui_verifica as TEV           # noqa: E402

ORA = "2026-11-22T12:00:00Z"
SENZA_RETE = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9",
                  https_proxy="http://127.0.0.1:9", http_proxy="http://127.0.0.1:9", NO_PROXY="", no_proxy="")
MEZZO = 1200.0
SPREAD = 0.3


def emetti(sonda, rilievo, osservato, conferma):
    print(json.dumps({"sonda": sonda, "rilievo": rilievo, "conferma_il_rilievo": bool(conferma),
                      "osservato": osservato}, ensure_ascii=False, default=str), flush=True)


# ---------------------------------------------------------------------------------------------------------------
# Mercato a dizionari: una seduta = minuti 08:00–16:44 di Londra; BID e ASK = BID + spread; `registrati` = secondi
# con un record nel file (anche a volume zero), come li dà il caricatore. Un minuto «fermo su entrambi i lati» ha il
# record su tutti e due i lati ma non compare fra i minuti (decodifica scarta il volume zero).
# ---------------------------------------------------------------------------------------------------------------
class Mercato:
    def __init__(self):
        self.bid, self.ask, self.reg = {}, {}, {"BID": {}, "ASK": {}}

    def minuto(self, g, hh, mm, b, spread=SPREAD, fermo=False, senza_bid=False, senza_ask=False, ask=None):
        t = O._utc(g, time(hh, mm))
        s = int((t - datetime(g.year, g.month, g.day, tzinfo=timezone.utc)).total_seconds())
        a = ask if ask is not None else tuple(x + spread for x in b)
        if not senza_bid:
            self.reg["BID"].setdefault(g, set()).add(s)
            if not fermo:
                self.bid[t] = b
        if not senza_ask:
            self.reg["ASK"].setdefault(g, set()).add(s)
            if not fermo:
                self.ask[t] = a
        return t

    def seduta_neutra(self, g, ampiezza, spread=SPREAD, picco_0800=None, fermi_or=0, salta=()):
        """Range 08:00–08:30 di ampiezza `ampiezza` (o `picco_0800` se il minuto delle 08:00 ha l'estremo), poi
        prezzo fermo a metà: nessun segnale. `fermi_or`: primi minuti dalle 08:00 a volume zero su entrambi i lati."""
        for k in range(0, 525):                                   # 08:00 … 16:44
            hh, mm = 8 + k // 60, k % 60
            if (hh, mm) in salta:
                continue
            w = ampiezza / 2
            if k == 0 and picco_0800 is not None:
                w = picco_0800 / 2
            if k < 30:
                b = (MEZZO, MEZZO + w, MEZZO - w, MEZZO)
            else:
                b = (MEZZO, MEZZO + 0.05, MEZZO - 0.05, MEZZO)
            self.minuto(g, hh, mm, b, spread=spread, fermo=k < fermi_or)

    def seduta_acquisto(self, g, ampiezza, percorso, spread=SPREAD):
        """Range simmetrico attorno a MEZZO; candela 08:30–08:44 chiusa sopra il massimo (acquisto all'ASK delle
        08:45); `percorso(k)` dà il BID (o, h, l, c) dal minuto k = 45 … 524 (k minuti dopo le 08:00)."""
        w = ampiezza / 2
        for k in range(0, 525):
            hh, mm = 8 + k // 60, k % 60
            if k < 30:
                b = (MEZZO, MEZZO + w, MEZZO - w, MEZZO)
            elif k < 45:
                p = MEZZO + w + 0.75
                b = (p, p + 0.05, p - 0.05, p)
            else:
                b = percorso(k)
            self.minuto(g, hh, mm, b, spread=spread)


def esito(mercato, giorni, g):
    gg = {x.data: x for x in O.prepara(mercato.bid, mercato.ask, O.V_T)}
    tr = {x["data"]: x for x in O.trade(list(gg.values()), O.V_T)}
    x = gg.get(g)
    return {"in_prepara": x is not None, "valido": x.valido if x else None, "motivo": x.motivo if x else None,
            "a": round(x.a, 6) if x else None, "trade": ({"motivo": tr[g]["motivo"], "r": round(tr[g]["r"], 5)}
                                                        if g in tr else None),
            "coppia": list(EV.coppie(list(tr.values()), [g])[0])}


def calendario(n, inizio=date(2011, 2, 1)):
    tutte = EV.sedute(inizio, inizio + timedelta(days=3 * n))[:n]
    assert len(tutte) == n
    return tutte


# ---------------------------------------------------------------------------------------------------------------
# C-01 (G1-01): la propagazione conta 20 sedute di calendario, lo storico di prepara conta solo le sedute con almeno
# 24 minuti del range. Lacuna in 10, seduta ferma (7 minuti del range a volume zero) in 15, bersaglio in 31 = 10 + 21.
# Il bersaglio PERDE se valido: con la lacuna esce come «range oltre il tetto», cioè la strategia sembra migliore.
# ---------------------------------------------------------------------------------------------------------------
def c01():
    tutte = calendario(32)
    lac_i, fermo_i, bers_i = 10, 15, 31
    quattro = set(range(11, 31)) - {fermo_i}
    quattro = set(sorted(quattro)[:10])                      # 10 sedute con ampiezza 4,0, le altre 9 con 5,0

    def costruisci(con_lacuna, con_fermo):
        m = Mercato()
        for i, g in enumerate(tutte):
            if i == bers_i:
                def percorso(k):                              # alle 09:00 il BID scende sotto lo stop: perdita
                    if k < 60:
                        p = MEZZO + 4.25 + 0.75
                        return (p, p + 0.05, p - 0.05, p)
                    return (MEZZO - 6.0, MEZZO - 5.95, MEZZO - 6.05, MEZZO - 6.0)
                m.seduta_acquisto(g, 8.5, percorso)
            elif i == lac_i:
                m.seduta_neutra(g, 4.0, picco_0800=5.0)       # con le 08:00 l'ampiezza è 5,0, senza è 4,0
                if con_lacuna:                                # manca il record BID delle 08:00 (lacuna R+)
                    t = O._utc(g, time(8, 0))
                    del m.bid[t]
                    m.reg["BID"][g].discard(int((t - datetime(g.year, g.month, g.day, tzinfo=timezone.utc))
                                                .total_seconds()))
            elif i == fermo_i:
                m.seduta_neutra(g, 5.0, fermi_or=7 if con_fermo else 0)
            else:
                m.seduta_neutra(g, 4.0 if i in quattro else 5.0)
        return m

    righe = {}
    for nome, lacuna, fermo in (("pulita", False, True), ("con_lacuna", True, True),
                                ("con_lacuna_senza_seduta_ferma", True, False)):
        m = costruisci(lacuna, fermo)
        lac = EV.lacune_nei_dati(m.bid, m.ask, tutte, m.reg)
        nv = EV.non_valutabili(lac, tutte, tutte, O.V_T.sessioni_rif)
        righe[nome] = {"lacune": [(x["giorno"], x["lato"], x["causa"], x["tocca_lo_storico"]) for x in lac],
                       "non_valutabili": [tutte.index(g) for g in nv],
                       "seduta_ferma_in_prepara": esito(m, tutte, tutte[fermo_i])["in_prepara"],
                       "bersaglio": esito(m, tutte, tutte[bers_i]),
                       "bersaglio_non_valutabile": tutte[bers_i] in nv}
    conferma = (righe["con_lacuna"]["bersaglio"]["coppia"] != righe["pulita"]["bersaglio"]["coppia"]
                and not righe["con_lacuna"]["bersaglio_non_valutabile"]
                and righe["con_lacuna_senza_seduta_ferma"]["bersaglio"]["coppia"] == righe["pulita"]["bersaglio"]["coppia"])
    emetti("C-01", "G1-01", {"indici": {"lacuna": lac_i, "seduta_ferma": fermo_i, "bersaglio": bers_i},
                             **righe}, conferma)


# ---------------------------------------------------------------------------------------------------------------
# C-02 (G1-02): seduta 25 con 08:30–16:44 ferme su entrambi i lati e minuti serali (16:45 spread 0,30; 16:46 spread
# 2,00). Togliere l'ASK delle 16:45 non è una lacuna (fuori da 08:00–16:45) ma sposta lo spread dello storico.
# ---------------------------------------------------------------------------------------------------------------
def c02():
    tutte = calendario(27)
    k_i, bers_i = 25, 26

    def costruisci(togli_ask_1645):
        m = Mercato()
        for i, g in enumerate(tutte):
            if i == k_i:
                m.seduta_neutra(g, 5.0)
                for k in range(30, 525):                      # 08:30 … 16:44 ferme su entrambi i lati
                    t = O._utc(g, time(8 + k // 60, k % 60))
                    del m.bid[t], m.ask[t]
                m.minuto(g, 16, 45, (MEZZO,) * 4, spread=0.30, senza_ask=togli_ask_1645)
                m.minuto(g, 16, 46, (MEZZO,) * 4, spread=2.00)
            elif i == bers_i:
                def percorso(k):                              # perdita, come in C-01
                    if k < 60:
                        p = MEZZO + 2.5 + 0.75
                        return (p, p + 0.05, p - 0.05, p)
                    return (MEZZO - 4.0, MEZZO - 3.95, MEZZO - 4.05, MEZZO - 4.0)
                m.seduta_acquisto(g, 5.0, percorso)
            else:                                             # spread: 6…15 → 0,30; 16…24 → 2,00
                m.seduta_neutra(g, 5.0, spread=2.00 if 16 <= i <= 24 else 0.30)
        return m

    righe = {}
    for nome, togli in (("pulita", False), ("senza_ask_1645", True)):
        m = costruisci(togli)
        lac = EV.lacune_nei_dati(m.bid, m.ask, tutte, m.reg)
        nv = EV.non_valutabili(lac, tutte, tutte, O.V_T.sessioni_rif)
        g = tutte[k_i]
        t_sp = O.minuto_dello_spread(g, sorted(t for t in m.bid if t.astimezone(O.LONDRA).date() == g), m.bid, m.ask)
        righe[nome] = {"lacune": lac, "non_valutabili": [tutte.index(x) for x in nv],
                       "minuto_dello_spread_seduta_25": t_sp.astimezone(O.LONDRA).strftime("%H:%M"),
                       "bersaglio": esito(m, tutte, tutte[bers_i])}
    conferma = (righe["senza_ask_1645"]["lacune"] == [] and righe["senza_ask_1645"]["non_valutabili"] == []
                and righe["senza_ask_1645"]["bersaglio"]["coppia"] != righe["pulita"]["bersaglio"]["coppia"])
    emetti("C-02", "G1-02", righe, conferma)


# ---------------------------------------------------------------------------------------------------------------
# C-05 (G1-05, punti 3 e 4): acquisto aperto; alle 09:10 il BID scende sotto lo stop e la barra ha UN estremo ASK
# sotto quello BID; poi il prezzo sale al target. Due varianti dell'estremo (massimo, minimo), più il confronto con
# la regola di prima di #108 (solo apertura e chiusura). Seduta preceduta da 20 sedute neutre.
# ---------------------------------------------------------------------------------------------------------------
def c05():
    tutte = calendario(21)
    g = tutte[20]

    def costruisci(barra_0910_ask):
        m = Mercato()
        for i, x in enumerate(tutte[:20]):
            m.seduta_neutra(x, 5.0)

        def percorso(k):
            if k < 70:                                        # 08:45–09:09: sopra lo stop, sotto il target
                return (1203.0, 1203.1, 1202.9, 1203.0)
            if k == 70:                                       # 09:10: crollo sotto lo stop (1197,5)
                return (1202.0, 1202.5, 1195.0, 1196.0)
            return (1213.0, 1213.1, 1212.9, 1213.0)           # dalle 09:11: oltre il target
        m.seduta_acquisto(g, 5.0, percorso)
        t = O._utc(g, time(9, 10))
        m.ask[t] = barra_0910_ask
        return m, t

    varianti = {"coerente": (1202.3, 1202.8, 1195.3, 1196.3),
                "massimo_ask_sotto_bid": (1202.3, 1202.4, 1195.3, 1196.3),
                "minimo_ask_sotto_bid": (1202.3, 1202.8, 1194.9, 1196.3)}
    righe = {}
    for nome, barra in varianti.items():
        m, t = costruisci(barra)
        lac = EV.lacune_nei_dati(m.bid, m.ask, tutte, m.reg)
        gg = {x.data: x for x in O.prepara(m.bid, m.ask, O.V_T)}
        righe[nome] = {"eseguibile_0910": O.quote_eseguibili(m.bid[t], m.ask[t]), "lacune": lac,
                       "minuti_scartati": gg[g].minuti_scartati,
                       "resoconto_minuti_spread_negativo": O.resoconto(m.bid, m.ask, O.V_T)["minuti_spread_negativo"],
                       "esito": esito(m, tutte, g)}
        if nome != "coerente":                                # la stessa barra con la regola di prima di #108
            vecchia = lambda b, a: a[0] >= b[0] and a[3] >= b[3]       # noqa: E731
            with mock.patch.object(O, "quote_eseguibili", vecchia):
                righe[nome]["esito_con_la_regola_prima_di_108"] = esito(m, tutte, g)
    conferma = (righe["coerente"]["esito"]["trade"]["motivo"] == "stop"
                and all(righe[k]["esito"]["trade"]["motivo"] == "target" and righe[k]["lacune"] == []
                        for k in ("massimo_ask_sotto_bid", "minimo_ask_sotto_bid"))
                and righe["massimo_ask_sotto_bid"]["resoconto_minuti_spread_negativo"]
                != righe["massimo_ask_sotto_bid"]["minuti_scartati"])
    emetti("C-05", "G1-05 (punti 3 e 4)", righe, conferma)


# ---------------------------------------------------------------------------------------------------------------
# C-06 (G1-06): il contratto accetta date accessorie troppo poche per 20 sedute di storia; le prime sedute escono
# «meno di 20 sessioni precedenti», fuori da ogni segnalazione, e valgono (0, 0).
# ---------------------------------------------------------------------------------------------------------------
def c06():
    out = {}
    with tempfile.TemporaryDirectory() as td:
        for giorni in (0, 10, 20, 27):
            p = Path(td) / f"H-ACC{giorni}.md"
            p.write_text(TEV.testo_scheda(TEV.contratto(f"H-ACC{giorni}", date_accessorie=giorni)), encoding="utf-8")
            try:
                EV.leggi_contratto(p)
                out[f"date_accessorie_{giorni}"] = "accettato"
            except ValueError as e:
                out[f"date_accessorie_{giorni}"] = f"rifiutato: {e}"
    # quante sedute di storia danno quei giorni di calendario dal lunedì 4 gennaio 2010 (inizio della lettura dei test)
    lettura = date(2010, 1, 4)
    out["sedute_di_storia_per_date_accessorie"] = {d: len(EV.sedute(lettura, lettura + timedelta(days=d - 1))) if d else 0
                                                   for d in (0, 10, 20, 27)}
    tutte = calendario(22)
    m = Mercato()
    for x in tutte:
        m.seduta_neutra(x, 5.0)
    gg = {x.data: x for x in O.prepara(m.bid, m.ask, O.V_T)}
    lac = EV.lacune_nei_dati(m.bid, m.ask, tutte, m.reg)
    out["prima_seduta_senza_storia"] = {"motivo": gg[tutte[0]].motivo, "lacune": lac,
                                        "coppia": list(EV.coppie([], [tutte[0]])[0])}
    conferma = out["date_accessorie_0"] == "accettato" and out["prima_seduta_senza_storia"]["lacune"] == []
    emetti("C-06", "G1-06", out, conferma)


# ---------------------------------------------------------------------------------------------------------------
# Percorso vero dal lanciatore, in un repository git di prova con remoto locale (ancora accesa).
# ---------------------------------------------------------------------------------------------------------------
def repo_di_prova(base: Path, ipotesi: str):
    remoto, repo = base / "remoto.git", base / "repo"
    shutil.copytree(RADICE / "brain", repo / "brain", ignore=shutil.ignore_patterns("__pycache__", "collaborazione",
                                                                                     "ricevute"))
    g = ["git", "-C", str(repo), "-c", "user.name=c", "-c", "user.email=c@invalid"]
    subprocess.run(["git", "init", "-q", "--bare", str(remoto)], check=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(g + ["checkout", "-q", "-b", "principale"], check=True)
    subprocess.run(g + ["remote", "add", "origin", str(remoto)], check=True)
    scheda = repo / "brain" / "laboratorio" / "ipotesi" / f"{ipotesi}.md"
    scheda.write_text(TEV.testo_scheda(TEV.contratto(ipotesi)), encoding="utf-8")
    registro, riserva = repo / EV.REL_REGISTRO_PROVE, repo / EV.REL_RISERVA
    for f in (registro, riserva):
        if f.exists():
            f.unlink()
    S.sigilla(registro, ipotesi, scheda, ["V-T"], ORA, codice=EV.impronte_codice(repo))
    RV.crea(riserva, date(2005, 1, 1), date(2023, 10, 31), 0.05, ORA)
    RV.prenota(riserva, "P1", ipotesi, TEV.LETTURA, TEV.FINE, S.impronta(scheda), ORA)
    pubblica(g, "sigillo e prenotazione")
    return repo, scheda, registro, riserva, g


def pubblica(g, messaggio):
    subprocess.run(g + ["add", "-A"], check=True)
    subprocess.run(g + ["commit", "-q", "-m", messaggio], check=True)
    subprocess.run(g + ["push", "-q", "-u", "origin", "principale"], check=True, capture_output=True)


def lancia(repo, scheda, cache, cache_sv, rapporto):
    r = subprocess.run([sys.executable, "-I", "-S", "-B", "brain/laboratorio/esecuzione/avvio.py", "verifica",
                        "--scheda", str(scheda), "--registro", EV.REL_REGISTRO_PROVE, "--riserva", EV.REL_RISERVA,
                        "--prenotazione", "P1", "--cache", str(cache), "--cache-sviluppo", str(cache_sv),
                        "--rapporto", str(rapporto), "--ora", ORA], cwd=str(repo), capture_output=True, text=True,
                       env=SENZA_RETE)
    righe = r.stderr.strip().splitlines()
    return {"rc": r.returncode, "traceback": "Traceback (most recent call last):" in r.stderr,
            "eccezione_finale": righe[-1].split(":")[0] if righe and r.returncode == 1 else None,
            "fermata_dopo_autorizzazione": "FERMATA DOPO L'AUTORIZZAZIONE" in r.stderr,
            "rifiutata_prima": "RIFIUTATA prima dell'autorizzazione o della lettura" in r.stderr,
            "esito_registrato_rapporto_non_consegnato": "ESITO REGISTRATO, rapporto non consegnato" in r.stderr,
            "uscita": json.loads(r.stdout) if r.returncode in (0, 3) and r.stdout.strip() else None}


def stato(riserva, registro):
    p = RV.prenotazione(riserva, "P1")
    st = RV.stato(riserva)
    return {"stato": p["stato"], "esito": p["esito"], "record": p["record"] is not None,
            "giorni_consumati": st["giorni"]["consumato"], "aperture": [(a["id"], a["j"], a["esito"])
                                                                        for a in st["aperture"]],
            "voci_registro_prove": [e["ruolo"] for e in S.leggi(registro)["esecuzioni"]]}


def clona_cache(da: Path, a: Path):
    shutil.copytree(da, a, copy_function=os.link)


def c03_c04_c07(cache, cache_sv):
    giorno = M.sedute(TEV.INIZIO, TEV.FINE)[10]
    # C-03 (G1-03) e C-04 (G1-04): una cartella al posto di un file .bi5 della finestra (IsADirectoryError al passo 9)
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, g = repo_di_prova(base, "H-C03")
        c_dir = base / "cache_cartella"
        clona_cache(cache, c_dir)
        f = c_dir / "XAUUSD_ASK" / f"{giorno.isoformat()}.bi5"
        f.unlink()
        f.mkdir()
        r1 = lancia(repo, scheda, c_dir, cache_sv, base / "r.txt")
        s1 = stato(riserva, registro)
        pubblica(g, "stato dopo la caduta")
        # ripresa con un'anomalia nel manifesto (riga ASK di quel giorno tolta dal registro dello scaricamento)
        c_anom = base / "cache_anomalia"
        clona_cache(cache, c_anom)
        reg = c_anom / "registro_scaricamento_XAUUSD_ASK.csv"
        testo = reg.read_text(encoding="utf-8").splitlines(keepends=True)
        reg.unlink()
        reg.write_text("".join(x for x in testo if f",{giorno.isoformat()}," not in x), encoding="utf-8")
        r2 = lancia(repo, scheda, c_anom, cache_sv, base / "r.txt")
        s2 = stato(riserva, registro)
        # ripresa con la cache pulita: deve completare dalla stessa autorizzazione (recupero)
        r3 = lancia(repo, scheda, cache, cache_sv, base / "r.txt")
        s3 = stato(riserva, registro)
        emetti("C-03", "G1-03", {"giorno_sostituito_da_una_cartella": giorno.isoformat(), "corsa": r1,
                                 "stato_dopo": s1},
               r1["rc"] == 1 and r1["traceback"] and not r1["fermata_dopo_autorizzazione"]
               and s1["stato"] == "autorizzato" and s1["esito"] is None)
        emetti("C-04", "G1-04", {"ripresa_con_anomalia_del_manifesto": r2, "stato_dopo": s2,
                                 "ripresa_con_cache_pulita": r3, "stato_finale": s3},
               r2["rc"] == 2 and r2["rifiutata_prima"] and not r2["fermata_dopo_autorizzazione"]
               and s2["stato"] == "autorizzato" and s2["giorni_consumati"] > 0)
    # C-07 a (G1-07): --rapporto dentro una «cartella» che è un file: il controllo del passo 1 guarda solo la madre
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        repo, scheda, registro, riserva, g = repo_di_prova(base, "H-C07")
        un_file = base / "un_file"
        un_file.write_text("x", encoding="utf-8")
        r1 = lancia(repo, scheda, cache, cache_sv, un_file / "sotto" / "rapporto.txt")
        s1 = stato(riserva, registro)
        pubblica(g, "esito senza rapporto")
        r2 = lancia(repo, scheda, cache, cache_sv, base / "rapporto.txt")
        s2 = stato(riserva, registro)
        # C-07 b: <riserva>.lettura sostituito da una cartella
        lettura = riserva.with_name(riserva.name + ".lettura")
        if lettura.exists():
            lettura.unlink()
        lettura.mkdir()
        r3 = lancia(repo, scheda, cache, cache_sv, base / "rapporto3.txt")
        s3 = stato(riserva, registro)
        lettura.rmdir()
        # ripresa dopo aver tolto la cartella: stesso comando, deve chiudere con rc 0 senza nuove letture
        r4 = lancia(repo, scheda, cache, cache_sv, base / "rapporto4.txt")
        s4 = stato(riserva, registro)
        emetti("C-07", "G1-07", {"rapporto_sotto_un_file": r1, "stato_dopo": s1, "ripresa_con_rapporto_valido": r2,
                                 "stato_dopo_la_ripresa": s2, "lettura_cartella": r3, "stato_dopo_lettura": s3,
                                 "ripresa_dopo_aver_tolto_la_cartella": r4, "stato_finale": s4},
               r1["rc"] == 1 and not r1["esito_registrato_rapporto_non_consegnato"] and s1["esito"] is not None
               and r3["rc"] == 1)


def main():
    c01()
    c02()
    c05()
    c06()
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        cache, cache_sv = base / "cache", base / "cache_sv"
        M.scrivi(cache, TEV.LETTURA, TEV.FINE, 0.6, 5)
        M.scrivi(cache_sv, *TEV.SVILUPPO, 0.6, 7)
        c03_c04_c07(cache, cache_sv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
