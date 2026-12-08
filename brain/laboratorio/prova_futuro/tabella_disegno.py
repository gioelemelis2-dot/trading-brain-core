"""Tabella delle caratteristiche del disegno proposto da DGS-33 (09/12/2026). Solo aritmetica, nessun dato.
Frequenza del catalogo: 0,9 trade per seduta × 21 sedute = 18,9 trade al mese. Media di riferimento +0,25 R.
Lettura intermedia a 6 mesi (sola futilità), finale a 12 mesi. Minimo di 100 trade per la lettura intermedia (esempio).
Secondo blocco: disegno «ammissibile» secondo la proposta DGS-33 (50% di promozione a +0,25 R in 12 mesi con σ = 1 R):
1.537 trade in 12 mesi, cioè 1.537/12 trade al mese (per esempio un paniere con circa 6,8 mercati effettivi).
Uso: python3 -I -B tabella_disegno.py   (dalla cartella del file)
"""
import sys
from math import ceil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from brain.laboratorio.prova_futuro import disegno as D   # noqa: E402

MEDIE = (0.0, 0.10, 0.20, 0.25, 0.30, 0.35, 0.40)


def riga(p, mu):
    c = D.caratteristiche(p, mu)
    return (f"  mu {mu:+.2f}: futilità {c['futilita']:7.2%}  promossa {c['promossa']:7.2%}  "
            f"bocciata {c['bocciata']:7.2%}  inconclusiva {c['inconclusiva']:7.2%}  "
            f"durata attesa {c['durata_attesa_mesi']:5.2f} mesi")


def blocco(trade_al_mese, sigmi):
    for sigma in sigmi:
        for cp in (0.0, 0.05, 0.10, 0.20):
            p = D.Parametri(trade_al_mese=trade_al_mese, sigma=sigma, mesi=12, mese_intermedio=6,
                            potenza_condizionale_minima=cp, media_riferimento=0.25, trade_minimi_intermedia=100)
            nome = "senza lettura intermedia" if cp == 0 else f"futilità se potenza condizionale < {cp:.0%}"
            c = D.caratteristiche(p, 0.25)
            print(f"sigma {sigma} R · {nome} · trade {c['trade_intermedia']} a 6 mesi, {c['trade_finali']} a 12 mesi")
            for mu in MEDIE:
                print(riga(p, mu))
            print()


def main():
    print("=== Frequenza del catalogo: 18,9 trade al mese ===")
    blocco(18.9, (1.0, 1.25))
    print("=== Disegno ammissibile: 1.537 trade in 12 mesi ===")
    blocco(1537 / 12, (1.0,))
    print("=== Quote d'errore per candidata (disegno ammissibile, sigma 1 R, senza lettura intermedia) ===")
    za80 = D._Z.inv_cdf(0.80)
    for nome, alfa in (("2,5% (prima candidata, D-38 j=1)", 0.025), ("0,833% (D-38 j=2: 5%/6)", 0.05 / 6),
                       ("0,417% (D-38 j=3: 5%/12)", 0.05 / 12), ("0,25% (2,5% diviso fra 10 candidate)", 0.0025)):
        p = D.Parametri(trade_al_mese=1537 / 12, sigma=1.0, mesi=12, mese_intermedio=6,
                        potenza_condizionale_minima=0.0, media_riferimento=0.25, trade_minimi_intermedia=100, alfa=alfa)
        c = D.caratteristiche(p, 0.25)
        z = D._z(alfa)
        n50, n80 = (z / 0.05) ** 2, ((z + za80) / 0.05) ** 2
        # trade minimi per raggiungere la potenza: arrotondamento per eccesso (il valore esatto è tra parentesi)
        print(f"  quota {nome}: promossa a +0,25 R {c['promossa']:6.2%} · trade per il 50%: {ceil(n50):5d} ({n50:.2f})"
              f" · trade per l'80%: {ceil(n80):5d} ({n80:.2f})")


if __name__ == "__main__":
    main()
