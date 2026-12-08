"""Caratteristiche del disegno della prova sul futuro · 09/12/2026 · D-69 punto 2, proposta di DGS-33 (non decisa).

Strumento di CONTORNO: non fa parte del candidato congelato, non legge dati e non decide nulla. Serve a mostrare, prima
di fissarle, che cosa fanno le regole di lettura proposte:
- una lettura intermedia di SOLA futilità: ci si ferma se la potenza condizionale (probabilità di promuovere alla fine,
  dati i trade già visti e supponendo i restanti alla media di riferimento) è sotto una soglia fissata prima. Se alla
  lettura intermedia i trade sono meno del minimo fissato, non ci si ferma;
- una lettura finale: promossa se L > confine (+0,20 R), bocciata se U < confine di bocciatura (+0,10 R), altrimenti
  inconclusiva. L e U = media ± z·σ/√n (approssimazione normale, quota unilaterale alfa).

Modello: trade indipendenti con media vera e dispersione σ note; numero di trade = arrotondamento di trade al mese per
mesi. Le probabilità si calcolano integrando sulla media alla lettura intermedia (regola di Simpson).
Un test indipendente (simulazione trade per trade) è in `laboratorio/tests/test_disegno_prova_futuro.py`.
"""
from dataclasses import dataclass
from math import sqrt
from statistics import NormalDist

_Z = NormalDist()
_PASSI = 4000          # intervalli di Simpson (pari)
_ESTREMO = 10.0        # integrazione su ±10 deviazioni standard


@dataclass(frozen=True)
class Parametri:
    trade_al_mese: float
    sigma: float
    mesi: int
    mese_intermedio: int
    potenza_condizionale_minima: float
    media_riferimento: float
    trade_minimi_intermedia: int
    confine: float = 0.20
    confine_bocciatura: float = 0.10
    alfa: float = 0.025


def _z(alfa: float) -> float:
    return _Z.inv_cdf(1 - alfa)


def soglia_promozione(n: int, sigma: float, alfa: float = 0.025, confine: float = 0.20) -> float:
    """Media finale oltre la quale L > confine."""
    return confine + _z(alfa) * sigma / sqrt(n)


def soglia_bocciatura(n: int, sigma: float, alfa: float = 0.025, confine_bocciatura: float = 0.10) -> float:
    """Media finale sotto la quale U < confine di bocciatura."""
    return confine_bocciatura - _z(alfa) * sigma / sqrt(n)


def potenza_condizionale(media_intermedia: float, n1: int, n: int, sigma: float, media_riferimento: float,
                         alfa: float = 0.025, confine: float = 0.20) -> float:
    """P(media finale > soglia di promozione | media dei primi n1 trade), con i restanti n − n1 alla media di
    riferimento."""
    n2 = n - n1
    c = soglia_promozione(n, sigma, alfa, confine)
    return _Z.cdf((n1 * media_intermedia + n2 * media_riferimento - n * c) / (sigma * sqrt(n2)))


def _controlla(p: Parametri) -> tuple:
    if p.sigma <= 0 or p.trade_al_mese <= 0:
        raise ValueError("sigma e trade al mese devono essere positivi")
    if not 0 < p.mese_intermedio < p.mesi:
        raise ValueError("la lettura intermedia deve cadere fra l'inizio e la fine")
    if not 0 <= p.potenza_condizionale_minima < 1:
        raise ValueError("la soglia di potenza condizionale deve stare in [0, 1)")
    if p.trade_minimi_intermedia < 0:
        raise ValueError("il minimo di trade alla lettura intermedia non può essere negativo")
    n1, n = round(p.trade_al_mese * p.mese_intermedio), round(p.trade_al_mese * p.mesi)
    if n1 < 1 or n - n1 < 1:
        raise ValueError("servono trade prima e dopo la lettura intermedia")
    return n1, n


def _simpson(f, a: float, b: float) -> float:
    if b <= a:
        return 0.0
    h = (b - a) / _PASSI
    s = f(a) + f(b)
    for i in range(1, _PASSI):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3


def caratteristiche(p: Parametri, media_vera: float) -> dict:
    """Probabilità di futilità, promozione, bocciatura e inconclusivo, e durata attesa in mesi."""
    n1, n = _controlla(p)
    n2 = n - n1
    s1, s2 = p.sigma / sqrt(n1), p.sigma / sqrt(n2)
    c = soglia_promozione(n, p.sigma, p.alfa, p.confine)
    b = soglia_bocciatura(n, p.sigma, p.alfa, p.confine_bocciatura)

    futilita_attiva = p.potenza_condizionale_minima > 0 and n1 >= p.trade_minimi_intermedia
    if futilita_attiva:
        # potenza condizionale crescente nella media intermedia: ci si ferma sotto m1*
        m1_stella = (n * c - n2 * p.media_riferimento
                     + p.sigma * sqrt(n2) * _Z.inv_cdf(p.potenza_condizionale_minima)) / n1
        u_stella = (m1_stella - media_vera) / s1
        futilita = _Z.cdf(u_stella)
    else:
        u_stella, futilita = -_ESTREMO, 0.0

    def densita(u):
        return _Z.pdf(u)

    def promossa_dato(u):
        m1 = media_vera + s1 * u
        return densita(u) * (1 - _Z.cdf(((n * c - n1 * m1) / n2 - media_vera) / s2))

    def bocciata_dato(u):
        m1 = media_vera + s1 * u
        return densita(u) * _Z.cdf(((n * b - n1 * m1) / n2 - media_vera) / s2)

    da = max(u_stella, -_ESTREMO)
    promossa = _simpson(promossa_dato, da, _ESTREMO)
    bocciata = _simpson(bocciata_dato, da, _ESTREMO)
    inconclusiva = (1 - futilita) - promossa - bocciata
    return {"trade_intermedia": n1, "trade_finali": n, "futilita": futilita, "promossa": promossa,
            "bocciata": bocciata, "inconclusiva": inconclusiva,
            "durata_attesa_mesi": p.mese_intermedio * futilita + p.mesi * (1 - futilita)}
