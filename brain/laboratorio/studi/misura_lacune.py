"""Misura delle lacune nei minuti, SOLO sullo sviluppo (D-62, DGS-26 Q1 strada c), 02/12/2026.

Strumento di CONTORNO: non fa parte del candidato sigillato e non decide nulla. Serve a sapere, prima di congelare la
regola di #109, quante sedute di H-002 diventerebbero non valutabili.

Per ogni seduta di Londra della finestra (calendario della strategia, `esegui_verifica.sedute`) e per ogni lato, conta
i minuti della sessione 08:00–16:45 di Londra:
- «scambi»: c'è il record e il volume è positivo;
- «fermi»: c'è il record ma il volume è zero (il decodificatore li scarta: minuto senza scambi, prezzo fermo);
- «assenti»: nessun record (file mancante o vuoto compreso).
Due letture della regola di D-62 (tolleranza zero, entrambi i lati):
- **R**: lacuna = almeno un minuto «assente»;
- **S**: lacuna = almeno un minuto senza scambi («assente» o «fermo»).
Propagazione di D-62: una lacuna prima delle 08:45 rende non valutabili la seduta e le 20 successive della finestra
(lo storico di H-002 usa il range 08:00–08:30 e lo spread dalle 08:30); dalle 08:45 solo la seduta.

Integrazione di D-64 (3), DGS-27, 03/12/2026, sullo stesso sviluppo:
- **R+** (D-63) minuto per minuto: lacuna = record mancante su un lato, o minuto senza scambi su un lato solo mentre
  l'altro ha scambi; un minuto senza scambi su entrambi i lati non è lacuna (contato a parte). Propagazione di D-64
  (1): la lacuna tocca lo storico se è prima delle 08:45, o fino al minuto da cui viene lo spread (il primo eseguibile
  dalle 08:30), o se la seduta non ha minuti eseguibili dalle 08:30;
- **minuti contraddittori**: con scambi su entrambi i lati e l'ASK sotto il BID su apertura, massimo, minimo o
  chiusura; «solo_estremi» quelli con apertura e chiusura in regola (diventati non eseguibili con #108, D-64 (2)).

Legge orari e volumi dei record; i prezzi interi grezzi servono SOLO a confrontare ASK e BID dello stesso minuto
(D-64): non si convertono e non si stampano. Uscita: SOLO conteggi (mai date,
tranne quelle della finestra chiesta). Rifiuta, prima di aprire qualunque file, ogni data prima del 15/11/2023: la
riserva non si legge. Codici d'uscita: 0 misura fatta, 2 argomenti non validi.
Uso (dalla radice del repository; --cache = cartella con XAUUSD e XAUUSD_ASK):
  python3 -s -B -m brain.laboratorio.studi.misura_lacune --cache brain/dati/reali/cache_dukascopy \\
      --inizio 2023-11-15 --fine 2026-11-12 --json misura_lacune.json
"""
import argparse
import json
import lzma
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

from ...dati.pipeline import dukascopy as DK
from ..esecuzione.caricatore import INIZIO_SVILUPPO
from ..esecuzione.esegui_verifica import sedute
from ..simulatori.orb_londra import _utc

SESSIONE = (time(8, 0), time(16, 45))
CONFINE = time(8, 45)                         # D-62: prima di qui la lacuna tocca lo storico del segnale
STORIA = 20                                   # sessioni_rif di H-002
CARTELLE = {"BID": "{simbolo}", "ASK": "{simbolo}_ASK"}
FASCE = (("1", 1, 1), ("2-5", 2, 5), ("6-30", 6, 30), ("31+", 31, 10 ** 9))


def _secondi(g: date, ora: time) -> int:
    return int((_utc(g, ora) - datetime(g.year, g.month, g.day, tzinfo=timezone.utc)).total_seconds())


def _record(f: Path, giorno: date) -> dict:
    """secondo del giorno UTC → (apertura, chiusura, minimo, massimo, volume) grezzi. File assente o vuoto: nessun
    record. I prezzi servono solo al confronto fra i lati (D-64)."""
    if not f.is_file():
        return {}
    dati = f.read_bytes()
    if not dati:
        return {}
    try:
        grezzo = DK._decomprimi(dati, DK.MAX_MINUTI * DK.RECORD.size)
    except (lzma.LZMAError, EOFError, OverflowError) as e:
        raise ValueError(f"{f.parent.name} {giorno}: file non leggibile ({type(e).__name__})") from None
    if len(grezzo) % DK.RECORD.size:
        raise ValueError(f"{f.parent.name} {giorno}: file troncato")
    return {r[0]: r[1:] for r in DK.RECORD.iter_unpack(grezzo)}


def _eseguibile(b: tuple, a: tuple) -> bool:
    """Come `orb_londra.quote_eseguibili` (#108, D-64): scambi su entrambi i lati e l'ASK non sotto il BID su apertura,
    chiusura, minimo e massimo."""
    return b[4] > 0 and a[4] > 0 and all(x >= y for x, y in zip(a[:4], b[:4]))


def misura(cache: Path, simbolo: str, inizio: date, fine: date) -> dict:
    if inizio < INIZIO_SVILUPPO:
        raise ValueError(f"solo sviluppo: dal 15/11/2023 in poi ({inizio} è nel periodo sigillato o nell'embargo)")
    if fine < inizio:
        raise ValueError(f"periodo vuoto: {inizio} → {fine}")
    cache = Path(cache)
    calendario = sedute(inizio, fine)
    feriali = sum(1 for k in range((fine - inizio).days + 1) if (inizio + timedelta(days=k)).weekday() < 5)
    m = {"simbolo": simbolo, "inizio": inizio.isoformat(), "fine": fine.isoformat(), "sedute": len(calendario),
         "feriali_esclusi": feriali - len(calendario), "minuti_attesi_per_lato": 0,
         "minuti": {lato: {"scambi": 0, "fermi": 0, "assenti": 0} for lato in ("BID", "ASK")},
         "senza_scambi_su_un_lato_solo": {"BID": 0, "ASK": 0},
         "file": {lato: {"mancanti": 0, "vuoti": 0} for lato in ("BID", "ASK")},
         "fermi_su_entrambi_i_lati": 0, "contraddittori": {"minuti": 0, "sedute": 0, "solo_estremi": 0}}
    lacune = {"R": [], "S": [], "Rpiu": []}  # per seduta: (indice, lati, prima delle 08:45, minuti per lato, storico)
    for i, g in enumerate(calendario):
        a, b, confine = _secondi(g, SESSIONE[0]), _secondi(g, SESSIONE[1]), _secondi(g, CONFINE)
        attesi = range(a, b, 60)
        m["minuti_attesi_per_lato"] += len(attesi)
        per_regola = {"R": {}, "S": {}, "Rpiu": {}}
        recs = {}
        for lato in ("BID", "ASK"):
            f = cache / CARTELLE[lato].format(simbolo=simbolo) / f"{g.isoformat()}.bi5"
            if not f.is_file():
                m["file"][lato]["mancanti"] += 1
            elif f.stat().st_size == 0:
                m["file"][lato]["vuoti"] += 1
            rec = recs[lato] = _record(f, g)
            assenti = [s for s in attesi if s not in rec]
            fermi = [s for s in attesi if s in rec and not rec[s][4] > 0]
            m["minuti"][lato]["assenti"] += len(assenti)
            m["minuti"][lato]["fermi"] += len(fermi)
            m["minuti"][lato]["scambi"] += len(attesi) - len(assenti) - len(fermi)
            for regola, buchi in (("R", assenti), ("S", sorted(assenti + fermi))):
                if buchi:
                    per_regola[regola][lato] = buchi
        rb, ra = recs["BID"], recs["ASK"]
        for lato, mio, altro in (("BID", rb, ra), ("ASK", ra, rb)):
            soli = [s for s in attesi if s in mio and not mio[s][4] > 0 and s in altro and altro[s][4] > 0]
            m["senza_scambi_su_un_lato_solo"][lato] += len(soli)
            buchi = sorted([s for s in attesi if s not in mio] + soli)
            if buchi:
                per_regola["Rpiu"][lato] = buchi
        m["fermi_su_entrambi_i_lati"] += sum(1 for s in attesi if s in rb and s in ra
                                             and not rb[s][4] > 0 and not ra[s][4] > 0)
        contraddittori = [s for s in attesi if s in rb and s in ra and rb[s][4] > 0 and ra[s][4] > 0
                          and not all(x >= y for x, y in zip(ra[s][:4], rb[s][:4]))]
        m["contraddittori"]["minuti"] += len(contraddittori)
        m["contraddittori"]["sedute"] += 1 if contraddittori else 0
        m["contraddittori"]["solo_estremi"] += sum(1 for s in contraddittori
                                                   if ra[s][0] >= rb[s][0] and ra[s][1] >= rb[s][1])
        dalle = _secondi(g, time(8, 30))
        spread = next((s for s in sorted(rb) if s >= dalle and s in ra and _eseguibile(rb[s], ra[s])), None)
        for regola, lati in per_regola.items():
            if lati:
                primo = min(s for buchi in lati.values() for s in buchi)
                presto = primo < confine
                storico = presto or (regola == "Rpiu" and (spread is None or primo <= spread))
                lacune[regola].append((i, sorted(lati), presto, [len(x) for x in lati.values()], storico))
    for regola, elenco in lacune.items():
        colpite = set()
        dirette = {"solo_BID": 0, "solo_ASK": 0, "entrambi": 0}
        fasce = {nome: 0 for nome, _, _ in FASCE}
        per_anno = {}
        for i, lati, presto, quanti, storico in elenco:
            dirette["entrambi" if len(lati) == 2 else f"solo_{lati[0]}"] += 1
            colpite.update(range(i, min(i + STORIA, len(calendario) - 1) + 1) if storico else [i])
            for n in quanti:
                fasce[next(nome for nome, lo, hi in FASCE if lo <= n <= hi)] += 1
            anno = str(calendario[i].year)
            per_anno[anno] = per_anno.get(anno, 0) + 1
        m[regola] = {"dirette": dirette, "prima_delle_0845": sum(1 for x in elenco if x[2]),
                     "tocca_lo_storico": sum(1 for x in elenco if x[4]),
                     "propagate": len(colpite) - len(elenco), "totale_non_valutabili": len(colpite),
                     "percentuale_non_valutabili": (f"{100 * len(colpite) / len(calendario):.1f}%".replace(".", ",")
                                                    if calendario else None),
                     "fasce_minuti_per_lato": fasce, "dirette_per_anno": per_anno}
    return m


def tabella(m: dict) -> str:
    righe = [f"Misura delle lacune {m['simbolo']} {m['inizio']} → {m['fine']} (solo sviluppo, D-62)",
             f"sedute misurate: {m['sedute']}; feriali esclusi dal calendario (non misurati): {m['feriali_esclusi']}; "
             f"minuti attesi per lato: {m['minuti_attesi_per_lato']}",
             f"file mancanti/vuoti: BID {m['file']['BID']['mancanti']}/{m['file']['BID']['vuoti']}, "
             f"ASK {m['file']['ASK']['mancanti']}/{m['file']['ASK']['vuoti']}"]
    for lato in ("BID", "ASK"):
        x = m["minuti"][lato]
        righe.append(f"minuti {lato}: con scambi {x['scambi']}, senza scambi {x['fermi']}, senza record {x['assenti']}")
    for lato in ("BID", "ASK"):
        righe.append(f"minuti {lato} senza scambi su un lato solo (l'altro ha scambi): "
                     f"{m['senza_scambi_su_un_lato_solo'][lato]}")
    righe.append(f"minuti senza scambi su entrambi i lati (non lacune per R+): {m['fermi_su_entrambi_i_lati']}")
    x = m["contraddittori"]
    righe.append(f"minuti contraddittori (ASK sotto BID): {x['minuti']} in {x['sedute']} sedute; "
                 f"di cui solo sugli estremi: {x['solo_estremi']}")
    for regola, nome in (("R", "R (lacuna = record mancante)"), ("S", "S (lacuna = minuto senza scambi)"),
                         ("Rpiu", "R+ (D-63, propagazione di D-64)")):
        x = m[regola]
        righe.append(f"regola {nome}: dirette {x['dirette']}, di cui prima delle 08:45 {x['prima_delle_0845']}, "
                     f"che toccano lo storico {x['tocca_lo_storico']}; "
                     f"propagate {x['propagate']}; NON VALUTABILI {x['totale_non_valutabili']} su {m['sedute']} "
                     f"({x['percentuale_non_valutabili']}); minuti mancanti per lato e seduta {x['fasce_minuti_per_lato']}; "
                     f"dirette per anno {x['dirette_per_anno']}")
    return "\n".join(righe)


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], allow_abbrev=False)
    a.add_argument("--cache", required=True, type=Path)
    a.add_argument("--simbolo", default="XAUUSD")
    a.add_argument("--inizio", required=True, type=date.fromisoformat)
    a.add_argument("--fine", required=True, type=date.fromisoformat)
    a.add_argument("--json", type=Path)
    x = a.parse_args(argv)
    if not x.cache.is_dir():
        print(f"ERRORE: cartella {x.cache} inesistente", file=sys.stderr)
        return 2
    try:
        m = misura(x.cache, x.simbolo, x.inizio, x.fine)
    except ValueError as e:
        print(f"ERRORE: {e}", file=sys.stderr)
        return 2
    print(tabella(m))
    if x.json:
        x.json.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
