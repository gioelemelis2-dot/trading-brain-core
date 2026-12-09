"""Leve per accorciare il tempo di decisione (richiesta del titolare del 09/12/2026). Solo aritmetica, nessun dato.

Tempo = trade necessari / trade al mese. Trade necessari per l'80% di promozione (L > +0,20 R, quota 2,5%):
n = ((z_0,975 + z_0,80) · σ / (μ − 0,20))², trade indipendenti, approssimazione normale.
Le leve: (1) più trade al mese (paniere di mercati), (2) meno rumore σ (variabile di controllo), (3) candidate con
vantaggio più grande, (4) usare la riserva (storico non visto, zero mesi di calendario), (5) combinare riserva e futuro.
I conti di formula sono ricontrollati in fondo con simulazioni a seme fisso, che non usano le formule.
Frequenza di riferimento: I-03 sul solo oro, 0,9 trade a seduta, 18,9 al mese. Verifica sulla riserva: 1.000 sedute (D-36).
Uso: python3 -I -B leve_tempo.py   (dalla cartella del file)
"""
import random
from math import ceil, sqrt
from statistics import NormalDist, pvariance

Z = NormalDist()
Z_A, Z_B = Z.inv_cdf(0.975), Z.inv_cdf(0.80)
CONFINE, AL_MESE, A_SEDUTA, SEDUTE_RISERVA = 0.20, 18.9, 0.9, 1000


def n80(mu, sigma=1.0):
    return ((Z_A + Z_B) * sigma / (mu - CONFINE)) ** 2


def potenza(mu, n, sigma=1.0):
    return 1 - Z.cdf(Z_A - (mu - CONFINE) * sqrt(n) / sigma)


def mercati_effettivi(k, rho):
    return k / (1 + (k - 1) * rho)


def mercati_necessari(k_eff, rho):
    """Mercati reali per avere k_eff mercati effettivi; None se impossibile (k_eff ≥ 1/ρ)."""
    if rho > 0 and k_eff >= 1 / rho:
        return None
    return ceil(k_eff * (1 - rho) / (1 - k_eff * rho)) if rho > 0 else ceil(k_eff)


def main():
    print("=== 1 · Paniere di mercati: quanti ne servono per decidere in 6 mesi (80% di promozione, sigma 1 R) ===")
    for mu in (0.25, 0.30, 0.35):
        k_eff = n80(mu) / 6 / AL_MESE
        celle = []
        for rho in (0.0, 0.05, 0.10, 0.20):
            k = mercati_necessari(k_eff, rho)
            celle.append(f"rho {rho:.2f}: " + ("impossibile" if k is None else f"{k:3d} mercati"))
        print(f"  media {mu:+.2f} R: servono {k_eff:5.1f} mercati effettivi · " + " · ".join(celle))
    print("  tetto: con correlazione rho fra i mercati, i mercati effettivi non superano mai 1/rho "
          f"(rho 0,10 → 10; rho 0,20 → 5). Esempio: 30 mercati a rho 0,10 valgono {mercati_effettivi(30, 0.1):.2f}")
    print()
    print("=== 2 · Meno rumore: variabile di controllo con correlazione rho e media nota ===")
    for rho in (0.3, 0.5, 0.7):
        print(f"  rho {rho}: rumore × {sqrt(1 - rho ** 2):.3f}, trade necessari × {1 - rho ** 2:.2f} "
              f"(a +0,30 R: {ceil(n80(0.30) * (1 - rho ** 2))} invece di {ceil(n80(0.30))})")
    print()
    print("=== 3 · Vantaggio più grande: trade e mesi per l'80% con 18,9 trade al mese (un mercato) ===")
    for mu in (0.25, 0.30, 0.35, 0.40, 0.50):
        print(f"  media {mu:+.2f} R: {ceil(n80(mu)):5d} trade, {n80(mu) / AL_MESE:6.1f} mesi")
    print()
    print("=== 4 · Verifica sulla riserva: 1.000 sedute, zero mesi di calendario (prima apertura, quota 2,5%) ===")
    for k_eff in (1, 3, 5):
        n = SEDUTE_RISERVA * A_SEDUTA * k_eff
        print(f"  {k_eff} mercati effettivi ({n:.0f} trade): promozione a +0,25 R {potenza(0.25, n):6.2%} · "
              f"+0,30 R {potenza(0.30, n):6.2%} · +0,35 R {potenza(0.35, n):6.2%}")
    print()
    print("=== 5 · Riserva più futuro in un'unica prova fissata prima (stessa media vera nelle due parti) ===")
    n_ris = SEDUTE_RISERVA * A_SEDUTA
    for mu in (0.25, 0.30):
        resto = max(0.0, n80(mu) - n_ris)
        print(f"  media {mu:+.2f} R: dopo {n_ris:.0f} trade della riserva ne servono altri {ceil(resto)} in avanti "
              f"per l'80% ({resto / AL_MESE:.1f} mesi con un mercato, {resto / AL_MESE / 5:.1f} con 5 effettivi)")
    print()
    print("=== Controlli con simulazione (seme fisso) ===")
    r = random.Random(21)
    k, rho, giorni, prove = 10, 0.2, 50, 4000
    medie = []
    for _ in range(prove):
        tot = 0.0
        for _ in range(giorni):
            comune = r.gauss(0, 1)
            tot += sum(sqrt(rho) * comune + sqrt(1 - rho) * r.gauss(0, 1) for _ in range(k))
        medie.append(tot / (k * giorni))
    k_sim = 1 / (pvariance(medie) * giorni)
    print(f"  1 · 10 mercati con rho 0,20: mercati effettivi simulati {k_sim:.2f}, formula {mercati_effettivi(k, rho):.2f}")
    r = random.Random(22)
    xs, cs = [], []
    for _ in range(200000):
        c = r.gauss(0, 1)
        xs.append(0.3 + 0.5 * c + sqrt(1 - 0.25) * r.gauss(0, 1))
        cs.append(c)
    beta = 0.5
    rapporto = pvariance([x - beta * c for x, c in zip(xs, cs)]) / pvariance(xs)
    print(f"  2 · variabile di controllo con rho 0,5: varianza × {rapporto:.3f} simulato, formula {1 - 0.25:.3f}")
    r = random.Random(23)
    n = 900
    promosse = sum((sum(r.gauss(0.30, 1) for _ in range(n)) / n - CONFINE) * sqrt(n) >= Z_A for _ in range(10000))
    print(f"  4 · riserva, 900 trade a +0,30 R: promozione simulata {promosse / 10000:.2%}, formula {potenza(0.30, n):.2%}")


if __name__ == "__main__":
    main()
