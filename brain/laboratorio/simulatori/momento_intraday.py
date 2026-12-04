"""Simulatore di I-03, momento intraday sull'oro · 04/12/2026 · D-68.

Dalla bozza della scheda `laboratorio/ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md` (§3–§4), variante base. Le scelte
ancora aperte (fuso e chiusura di riferimento) sono parametri. Restituisce i risultati in unità di prezzo: l'unità R
senza stop non è ancora decisa (§5).

Regole:
- il prezzo «a un istante» è la chiusura del minuto che finisce in quell'istante (record con orario d'inizio un minuto
  prima): è il prezzo già noto in quell'istante;
- predittore = punto medio a E (E = T − `finale_minuti`) meno punto medio a T della seduta precedente con dati;
- predittore > 0: acquisto all'apertura ASK del minuto E; < 0: vendita all'apertura BID; = 0: nessun trade;
- uscita all'apertura del minuto T (acquisto al BID, vendita all'ASK); se manca o non è eseguibile, il primo minuto
  successivo eseguibile entro `attesa_massima` minuti, mai uno precedente; altrimenti «senza uscita», senza prezzo;
- un minuto è eseguibile se l'ASK non è sotto il BID su apertura, massimo, minimo e chiusura (#108, D-64).
Le sedute sono le date locali (nel fuso dei parametri) che hanno almeno un minuto nei dati.
"""
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from typing import Dict, List, Optional, Sequence, Tuple
from zoneinfo import ZoneInfo

from brain.laboratorio.simulatori.orb_londra import quote_eseguibili

Quota = Tuple[float, float, float, float]          # apertura, massimo, minimo, chiusura
Minuto = Tuple[datetime, Quota, Quota]             # (inizio del minuto in UTC, BID, ASK)
UN_MINUTO = timedelta(minutes=1)


@dataclass(frozen=True)
class Parametri:
    fuso: str = "America/New_York"
    chiusura: time = time(13, 30)
    finale_minuti: int = 30
    attesa_massima: int = 5


@dataclass(frozen=True)
class Esito:
    data: date
    esito: str             # chiuso, senza_uscita, nessun_ingresso, predittore_zero, senza_predittore, senza_riferimento
    direzione: Optional[int] = None
    predittore: Optional[float] = None
    ingresso: Optional[datetime] = None
    prezzo_ingresso: Optional[float] = None
    uscita: Optional[datetime] = None
    prezzo_uscita: Optional[float] = None
    risultato: Optional[float] = None


def istante_di_riferimento(g: date, p: Parametri) -> datetime:
    """T della seduta g, in UTC."""
    locale = datetime(g.year, g.month, g.day, p.chiusura.hour, p.chiusura.minute, tzinfo=ZoneInfo(p.fuso))
    return locale.astimezone(timezone.utc)


def _medio_a(istante: datetime, dati: Dict[datetime, Tuple[Quota, Quota]]) -> Optional[float]:
    rec = dati.get(istante - UN_MINUTO)
    if rec is None:
        return None
    bid, ask = rec
    return (bid[3] + ask[3]) / 2


def _eseguibile(t: datetime, dati) -> bool:
    rec = dati.get(t)
    return rec is not None and quote_eseguibili(rec[0], rec[1])


def simula(minuti: Sequence[Minuto], p: Parametri) -> List[Esito]:
    tempi = [m[0] for m in minuti]
    if any(b <= a for a, b in zip(tempi, tempi[1:])):
        raise ValueError("minuti non in ordine crescente o ripetuti")
    dati = {t: (bid, ask) for t, bid, ask in minuti}
    fuso = ZoneInfo(p.fuso)
    sedute = sorted({t.astimezone(fuso).date() for t in tempi})
    out = []
    for i, g in enumerate(sedute):
        if i == 0:
            out.append(Esito(g, "senza_riferimento"))
            continue
        riferimento = _medio_a(istante_di_riferimento(sedute[i - 1], p), dati)
        if riferimento is None:
            out.append(Esito(g, "senza_riferimento"))
            continue
        t_fine = istante_di_riferimento(g, p)
        t_ingresso = t_fine - timedelta(minutes=p.finale_minuti)
        medio = _medio_a(t_ingresso, dati)
        if medio is None:
            out.append(Esito(g, "senza_predittore"))
            continue
        predittore = medio - riferimento
        if predittore == 0:
            out.append(Esito(g, "predittore_zero", predittore=predittore))
            continue
        direzione = 1 if predittore > 0 else -1
        if not _eseguibile(t_ingresso, dati):
            out.append(Esito(g, "nessun_ingresso", direzione, predittore))
            continue
        bid, ask = dati[t_ingresso]
        prezzo_ingresso = ask[0] if direzione == 1 else bid[0]
        uscita = next((t_fine + k * UN_MINUTO for k in range(p.attesa_massima)
                       if _eseguibile(t_fine + k * UN_MINUTO, dati)), None)
        if uscita is None:
            out.append(Esito(g, "senza_uscita", direzione, predittore, t_ingresso, prezzo_ingresso))
            continue
        bid, ask = dati[uscita]
        prezzo_uscita = bid[0] if direzione == 1 else ask[0]
        risultato = (prezzo_uscita - prezzo_ingresso) * direzione
        out.append(Esito(g, "chiuso", direzione, predittore, t_ingresso, prezzo_ingresso, uscita, prezzo_uscita,
                         risultato))
    return out
