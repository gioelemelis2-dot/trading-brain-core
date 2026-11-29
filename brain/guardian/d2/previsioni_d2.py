"""Previsioni della prova D2 (D-57), calcolate con la funzione del Guardian PRIMA delle operazioni (27/11/2026).
Uso (da brain/guardian): python3 -s -B d2/previsioni_d2.py
La perdita lorda allo stop è quella di g0.strumenti.perdita_allo_stop SENZA commissioni (si confronta con il profitto
lordo del broker, che le esclude). Commissione e margine NON sono calcoli del Guardian: sono ipotesi del profilo demo,
dichiarate qui prima di operare."""
import sys
from decimal import Decimal as D
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from g0.strumenti import Strumento, perdita_allo_stop          # noqa: E402
from g0.valori import Valore                                    # noqa: E402

CONTRATTO = D("100")          # once per lotto: specifica MT5 del 18/11, DA CONFERMARE sulla specifica MT4 della demo
LOTTI = D("0.01")
STRUMENTO = Strumento("XAUUSD", "cfd", "USD", CONTRATTO,
                      "FP Markets, specifica MT5 del 18/11 (da confermare su MT4 demo)", stato_verifica="C")
ORDINI = [("O1", "acquisto", D("2.00")), ("O2", "vendita", D("3.00")), ("O3", "acquisto", D("5.00"))]
PREZZO_RIF = D("3770.00")     # solo per il margine illustrativo; la perdita allo stop non dipende dal livello del prezzo


def v(x, u):
    return Valore(D(x), u, "MISURA", "osservazione", "piano D2")


def stampa_previsioni():
  for nome, lato, dist in ORDINI:
    stop = PREZZO_RIF - dist if lato == "acquisto" else PREZZO_RIF + dist
    p = perdita_allo_stop(STRUMENTO, v(PREZZO_RIF, "USD/oz"), v(stop, "USD/oz"), v(LOTTI, "lotti"), "USD")
    print(f"{nome} {lato} {LOTTI} lotti, stop a {dist} USD: perdita lorda allo stop (Guardian) = {p.valore} {p.unita}"
          f" [{p.tipo}]")


def pnl_lordo(lato: str, apertura: D, chiusura: D, lotti: D = LOTTI, contratto: D = CONTRATTO) -> D:
    """P&L lordo con il segno, nella valuta del profitto (USD). Rettifica del 29/11 (DGS-25): la frase «con il segno
    dato dal lato» era ambigua. Acquisto: (chiusura − apertura) × contratto × lotti; vendita: (apertura − chiusura) ×
    contratto × lotti. Non è una funzione del Guardian, che dà solo il valore assoluto (perdita allo stop)."""
    if lato == "acquisto":
        return (chiusura - apertura) * contratto * lotti
    if lato == "vendita":
        return (apertura - chiusura) * contratto * lotti
    raise ValueError(f"lato sconosciuto: {lato!r}")


if __name__ == "__main__":
    stampa_previsioni()
    print("P&L lordo al prezzo eseguito: acquisto (chiusura - apertura) x", CONTRATTO, "x", LOTTI,
          "; vendita (apertura - chiusura) x", CONTRATTO, "x", LOTTI, "(funzione pnl_lordo; non del Guardian)")
