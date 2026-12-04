"""Doppia lettura indipendente di una fonte, su un banco di giornate limite inventate · 04/12/2026 · D-67.

Strumento di CONTORNO (proposta di aggiunte al modello H-003, §C): non fa parte del candidato sigillato e non decide
nulla. Due lettori diversi traducono la stessa fonte in una «lettura»: una funzione che, data una giornata, restituisce
le azioni che la regola farebbe (per esempio [("ingresso", "09:00")]). `confronta` le fa girare sullo stesso banco di
giornate limite e restituisce le giornate in cui agiscono diversamente: ognuna è un'ambiguità trovata, con il suo
esempio minimo già pronto da mostrare al titolare. Una lettura che si rompe su una giornata conta come diversa.

Limite: due letture che sbagliano nello stesso modo non si accorgono dell'errore; per questo i due lettori devono
essere modelli diversi. Le giornate sono inventate, prezzi intorno a 100, BID e ASK al minuto, orari in UTC.
"""
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from typing import Callable, Dict, List, Tuple

Quota = Tuple[float, float, float, float]                  # apertura, massimo, minimo, chiusura
SPREAD = 0.1


@dataclass
class Giornata:
    data: date
    descrizione: str
    minuti: List[Tuple[datetime, Quota, Quota]] = field(default_factory=list)   # (orario UTC, BID, ASK)


def _con_ask(bid: Quota, spread: float = SPREAD) -> Quota:
    return tuple(round(x + spread, 6) for x in bid)


def _giornata(d: date, descrizione: str, dalle: Tuple[int, int], alle: Tuple[int, int], base: Quota,
              speciali: Dict[Tuple[int, int], Quota] = None, togli=(), ask_speciali=None) -> Giornata:
    """Minuti da `dalle` ad `alle` compresi, tutti uguali a `base` tranne gli `speciali`; `togli` sono minuti senza record."""
    speciali, ask_speciali = speciali or {}, ask_speciali or {}
    t = datetime(d.year, d.month, d.day, *dalle, tzinfo=timezone.utc)
    fine = datetime(d.year, d.month, d.day, *alle, tzinfo=timezone.utc)
    minuti = []
    while t <= fine:
        chiave = (t.hour, t.minute)
        if chiave not in togli:
            bid = speciali.get(chiave, base)
            minuti.append((t, bid, ask_speciali.get(chiave, _con_ask(bid))))
        t += timedelta(minutes=1)
    return Giornata(d, descrizione, minuti)


def giornate_limite() -> Dict[str, Giornata]:
    """Il banco: una giornata per ogni caso limite tipico. Prezzo di riferimento 100 (i livelli delle fonti di prova)."""
    inverno = date(2026, 1, 7)                       # a gennaio Londra = UTC
    calmo = (99.5, 99.8, 99.3, 99.5)
    return {
        "rottura_e_rientro": _giornata(
            inverno, "il massimo supera 100 alle 09:00 ma il minuto chiude a 99: toccato, non chiuso sopra",
            (8, 0), (10, 0), calmo, {(9, 0): (99.5, 101.0, 98.9, 99.0)}),
        "chiusura_sopra": _giornata(
            inverno, "alle 09:00 il minuto chiude a 100,5, sopra 100: toccato e chiuso sopra",
            (8, 0), (10, 0), calmo, {(9, 0): (99.5, 100.8, 99.4, 100.5)}),
        "stop_e_target_stesso_minuto": _giornata(
            inverno, "dopo l'ingresso, alle 09:00 il minuto tocca sia 102 sia 98,5: la barra non dice quale prima",
            (8, 0), (10, 0), (100.2, 100.4, 100.0, 100.2), {(9, 0): (100.2, 102.5, 98.5, 100.2)}),
        "salto_in_apertura": _giornata(
            inverno, "salto: alle 09:00 il prezzo apre già a 101,5, oltre il livello, senza toccarlo prima",
            (8, 0), (10, 0), calmo, {(t // 60, t % 60): (101.5, 101.8, 101.4, 101.6) for t in range(540, 601)}),
        "minuto_senza_scambi": _giornata(
            inverno, "il minuto delle 09:00 non ha record (nessuno scambio)",
            (8, 0), (10, 0), calmo, togli={(9, 0)}),
        "ask_sotto_bid": _giornata(
            inverno, "alle 09:00 l'ASK è sotto il BID su tutti i prezzi: dato contraddittorio (#108)",
            (8, 0), (10, 0), calmo, ask_speciali={(9, 0): tuple(x - 0.2 for x in calmo)}),
        "mezza_giornata": _giornata(
            date(2026, 12, 24), "vigilia: la sessione finisce presto, ultimo minuto alle 09:00 UTC",
            (8, 0), (9, 0), calmo),
        "cambio_ora_legale": _giornata(
            date(2026, 3, 30), "primo giorno dopo il passaggio all'ora legale: le 08:00 di Londra sono le 07:00 UTC",
            (6, 30), (9, 0), calmo),
    }


def confronta(lettura_a: Callable[[Giornata], list], lettura_b: Callable[[Giornata], list],
              giornate: Dict[str, Giornata]) -> List[dict]:
    """Le giornate in cui le due letture fanno cose diverse, nell'ordine del banco. Una lettura che solleva un'eccezione
    vale «errore: …» e quindi differisce da una lettura che non si rompe."""
    def esegui(lettura, g):
        try:
            return lettura(g)
        except Exception as e:                      # noqa: BLE001 — un errore di lettura è un'ambiguità da mostrare
            return f"errore: {type(e).__name__}: {e}"
    out = []
    for nome, g in giornate.items():
        a, b = esegui(lettura_a, g), esegui(lettura_b, g)
        if a != b:
            out.append({"giornata": nome, "descrizione": g.descrizione, "a": a, "b": b})
    return out
