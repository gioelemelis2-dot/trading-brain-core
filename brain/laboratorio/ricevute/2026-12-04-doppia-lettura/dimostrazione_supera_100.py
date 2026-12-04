"""Dimostrazione della doppia lettura sull'esempio della valutazione del 03/12: «si entra quando il prezzo supera 100».
Lettura A: basta che il massimo del minuto superi 100. Lettura B: serve una chiusura sopra 100. Dati inventati."""
import json
import sys

sys.path.insert(0, ".")
from brain.laboratorio.studi import doppia_lettura as DL     # noqa: E402


def lettura(campo):
    def f(g):
        for t, bid, _ask in g.minuti:
            if bid[campo] > 100.0:
                return [("ingresso", t.strftime("%H:%M"))]
        return []
    return f


for d in DL.confronta(lettura(1), lettura(3), DL.giornate_limite()):
    print(json.dumps(d, ensure_ascii=False))
