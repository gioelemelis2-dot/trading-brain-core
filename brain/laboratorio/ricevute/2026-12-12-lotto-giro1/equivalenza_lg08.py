"""#158 (D-71 (1)): prova esaustiva che il mutante LG08 è EQUIVALENTE.

LG08 conta fra le osservazioni che esauriscono l'effetto di una lacuna anche le sedute con un'altra lacuna che tocca lo
storico. Tesi: l'insieme delle sedute non valutabili non cambia, perché la catena della seduta incerta più tarda, che
conta solo sedute certe dopo di lei, arriva almeno altrettanto lontano.

Dimostrazione (induzione dall'ultima seduta incerta all'indietro):
- per l'ultima seduta incerta d* le due regole contano le stesse sedute, quindi le catene coincidono;
- per una seduta incerta d, se la catena di LG08 finisce prima di quella corretta, fra d e la sua fine c'è una seduta
  incerta e > d contata da LG08; la catena corretta di e finisce alla `storia`-esima seduta certa dopo e, che non viene
  prima della `storia`-esima seduta certa dopo d (le certe dopo e sono un sottoinsieme delle certe dopo d); quindi
  catena corretta di d ⊆ [d, e] ∪ catena corretta di e ⊆ catena LG08 di d ∪ (unione, per ipotesi d'induzione).

Qui lo si controlla su TUTTI i casi di un calendario di 8 sedute con storia 3: per ogni seduta, nessuna lacuna, una
lacuna che tocca lo storico o una che non lo tocca; ammessa o no (6^8 = 1.679.616 casi); poi su 20.000 casi casuali più
grandi (storia 20, fino a 80 sedute, più lacune per seduta). Funzione vera: `esegui_verifica.non_valutabili`.
Controllo positivo: sullo stesso spazio esaustivo il mutante LG07 (non equivalente) deve dare differenze.
Uso (dalla radice del repository): python -s -B brain/laboratorio/ricevute/2026-12-12-lotto-giro1/equivalenza_lg08.py
"""
import itertools
import random
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from brain.laboratorio.esecuzione import esegui_verifica as EV      # noqa: E402


def lg08(lacune, tutte, giorni_verifica, storia, ammesse=None, lg07=False):
    """Copia di `non_valutabili` con la sola sostituzione del mutante LG08 (o, con `lg07`, di LG07: controllo)."""
    incerte = {date.fromisoformat(x["giorno"]) for x in lacune if x["tocca_lo_storico"]}
    indice = {g: i for i, g in enumerate(tutte)}
    colpite = set()
    for x in lacune:
        i = indice[date.fromisoformat(x["giorno"])]
        colpite.add(tutte[i])
        certe = 0
        for g in tutte[i + 1:] if x["tocca_lo_storico"] else []:
            if certe == storia:
                break
            colpite.add(g)
            certe += (g not in incerte) if lg07 else (ammesse is None or g in ammesse)
    return [g for g in giorni_verifica if g in colpite]


def lacuna(g, tocca):
    return {"giorno": g.isoformat(), "lato": "BID", "causa": "record mancante", "prima_delle_0845": tocca,
            "tocca_lo_storico": tocca}


def main():
    tutte = EV.sedute(date(2011, 1, 4), date(2011, 1, 13))
    assert len(tutte) == 8, tutte
    casi = diversi = diversi_lg07 = 0
    for stati in itertools.product(range(6), repeat=8):
        lac = [lacuna(g, s % 3 == 1) for g, s in zip(tutte, stati) if s % 3]
        ammesse = {g for g, s in zip(tutte, stati) if s < 3}
        casi += 1
        if EV.non_valutabili(lac, tutte, tutte, 3, ammesse) != lg08(lac, tutte, tutte, 3, ammesse):
            diversi += 1
        if EV.non_valutabili(lac, tutte, tutte, 3, ammesse) != lg08(lac, tutte, tutte, 3, ammesse, lg07=True):
            diversi_lg07 += 1
    print(f"esaustivo: {casi} casi (8 sedute, storia 3), diversi {diversi}")
    print(f"controllo positivo sullo stesso spazio: LG07 (esclusioni certe contate) diverso in {diversi_lg07} casi")
    r = random.Random(158)
    lunghe = EV.sedute(date(2011, 1, 3), date(2011, 6, 30))
    casuali = diversi_c = 0
    for _ in range(20_000):
        n = r.randint(1, 80)
        tutte_c = lunghe[:n]
        lac = [lacuna(r.choice(tutte_c), r.random() < 0.7) for _ in range(r.randint(0, 6))]
        ammesse = {g for g in tutte_c if r.random() < 0.85}
        verifica = tutte_c[r.randint(0, n - 1):]
        casuali += 1
        if EV.non_valutabili(lac, tutte_c, verifica, 20, ammesse) != lg08(lac, tutte_c, verifica, 20, ammesse):
            diversi_c += 1
    print(f"casuali: {casuali} casi (fino a 80 sedute, storia 20), diversi {diversi_c}")
    return 0 if diversi == diversi_c == 0 and diversi_lg07 > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
