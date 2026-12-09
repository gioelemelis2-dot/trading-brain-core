"""Che cosa si può decidere in 6 mesi (richiesta del titolare del 09/12/2026). Solo aritmetica, nessun dato.

Metro: promozione se L > +0,20 R con quota 2,5% (D-31), cioè z = (media − 0,20)·√n/σ ≥ 1,96 con trade indipendenti
e approssimazione normale. Ogni cifra calcolata con la formula è ricontrollata in fondo con una simulazione trade per
trade (generatore con seme fisso), che non usa le formule.

A · Trade necessari: scartare contro promuovere.
B · Probabilità di promozione entro 6 mesi, con una sola lettura a 6 mesi, per media vera e trade al mese.
C · Due letture (3 e 6 mesi): a 3 mesi si promuove solo con una soglia severa; la quota totale resta 2,5%
    (spesa d'errore di Lan-DeMets di tipo O'Brien-Fleming).
D · Scarto a 3 mesi: «scarta se la media osservata è sotto +0,125 R».
E · Disegno completo in 6 mesi: a 3 mesi scarto (D) o promozione anticipata (C), a 6 mesi verdetto (C).
Uso: python3 -I -B sei_mesi.py   (dalla cartella del file)
"""
import random
from math import ceil, sqrt
from statistics import NormalDist

Z = NormalDist()
ALFA, CONFINE = 0.025, 0.20
Z_ALFA = Z.inv_cdf(1 - ALFA)
MEDIE = (0.25, 0.30, 0.35, 0.40, 0.50)
FREQUENZE = (18.9, 50, 100, 250, 500)          # trade al mese; 18,9 = I-03 oggi sul solo oro
TAGLIO = 0.125                                  # metà strada fra 0 e +0,25 R


def simpson(f, a, b, passi=4000):
    h = (b - a) / passi
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, passi)))


def potenza_fissa(mu, n, sigma):
    return 1 - Z.cdf(Z_ALFA - (mu - CONFINE) * sqrt(n) / sigma)


def soglie_sequenziali(t):
    """Soglie z alle due letture: spesa O'Brien-Fleming alla frazione d'informazione t, resto alla fine."""
    a1 = 2 * (1 - Z.cdf(Z.inv_cdf(1 - ALFA / 2) / sqrt(t)))
    c1 = Z.inv_cdf(1 - a1)
    lo, hi = 1.5, 3.0
    for _ in range(60):                         # bisezione: P0(Z1 < c1, Z2 ≥ c2) = ALFA − a1
        c2 = (lo + hi) / 2
        if _seconda(0.0, 1.0, t, c1, c2) > ALFA - a1:
            lo = c2
        else:
            hi = c2
    return a1, c1, (lo + hi) / 2


def _seconda(d, n, t, c1, c2, z_scarto=None):
    """P(z_scarto ≤ Z1 < c1, Z2 ≥ c2) con deriva d = (media − confine)/σ, n trade in tutto, frazione t alla prima
    lettura. Senza z_scarto il limite basso è la coda della distribuzione (nessuno scarto)."""
    n1, n2 = t * n, (1 - t) * n
    basso = d * sqrt(n1) - 10
    if z_scarto is not None:
        basso = max(basso, z_scarto)
    if basso >= c1:
        return 0.0
    return simpson(lambda z1: Z.pdf(z1 - d * sqrt(n1)) *
                   (1 - Z.cdf((c2 * sqrt(n) - z1 * sqrt(n1)) / sqrt(n2) - d * sqrt(n2))), basso, c1)


def sequenziale(mu, n3, n6, sigma, c1, c2):
    d = (mu - CONFINE) / sigma
    prima = 1 - Z.cdf(c1 - d * sqrt(n3))
    return prima, prima + _seconda(d, n6, n3 / n6, c1, c2)


def completo(mu, n3, n6, sigma, c1, c2):
    """Disegno E: (scartata a 3 mesi, promossa a 3 mesi, promossa entro 6 mesi)."""
    d = (mu - CONFINE) / sigma
    z_scarto = (TAGLIO - CONFINE) * sqrt(n3) / sigma
    scartata = Z.cdf(z_scarto - d * sqrt(n3))
    prima = 1 - Z.cdf(c1 - d * sqrt(n3))
    return scartata, prima, prima + _seconda(d, n6, n3 / n6, c1, c2, z_scarto)


def simula(mu, sigma, n3, n6, regola, ripetizioni, seme):
    """Riferimento indipendente: genera i trade uno per uno e applica la regola alle medie osservate."""
    r, conta = random.Random(seme), 0
    for _ in range(ripetizioni):
        s3 = sum(r.gauss(mu, sigma) for _ in range(n3))
        s6 = s3 + sum(r.gauss(mu, sigma) for _ in range(n6 - n3))
        conta += regola(s3 / n3, s6 / n6)
    return conta / ripetizioni


def main():
    print("=== A · Trade necessari ===")
    for sigma in (1.0, 1.25):
        n_scarto = ceil((Z.inv_cdf(0.90) * sigma / TAGLIO) ** 2)
        print(f"sigma {sigma} R · scarto «media < +0,125 R» che scarta il 90% delle nulle (media 0) e perde il 10% "
              f"delle buone a +0,25 R: {n_scarto} trade")
        for mu in MEDIE:
            n80 = ((Z_ALFA + Z.inv_cdf(0.80)) * sigma / (mu - CONFINE)) ** 2
            n50 = (Z_ALFA * sigma / (mu - CONFINE)) ** 2
            print(f"  promozione di una candidata a {mu:+.2f} R: 50% con {ceil(n50):5d} trade, 80% con {ceil(n80):5d}"
                  f" trade · in 6 mesi servono {ceil(n80) / 6:7.1f} trade al mese per l'80%")
    print()
    print("=== B · Probabilità di promozione entro 6 mesi, lettura unica a 6 mesi ===")
    for sigma in (1.0, 1.25):
        print(f"sigma {sigma} R · colonne: trade al mese " + " ".join(f"{f:>8}" for f in FREQUENZE))
        for mu in (0.0, 0.20) + MEDIE:
            riga = " ".join(f"{potenza_fissa(mu, round(6 * f), sigma):8.2%}" for f in FREQUENZE)
            print(f"  media {mu:+.2f} R                        {riga}")
    print()
    a1, c1, c2 = soglie_sequenziali(0.5)
    print("=== C · Due letture, a 3 e a 6 mesi (stessa quota totale 2,5%) ===")
    print(f"soglie z: a 3 mesi {c1:.4f} (quota spesa {a1:.4%}), a 6 mesi {c2:.4f} (con una sola lettura: {Z_ALFA:.4f})")
    for sigma in (1.0,):
        print(f"sigma {sigma} R · per ogni frequenza: promossa già a 3 mesi / promossa entro 6 mesi")
        for mu in (0.20,) + MEDIE:
            celle = []
            for f in FREQUENZE:
                p3, p6 = sequenziale(mu, round(3 * f), round(6 * f), sigma, c1, c2)
                celle.append(f"{p3:6.2%}/{p6:6.2%}")
            print(f"  media {mu:+.2f} R  " + "  ".join(f"{f:>5}/mese {c}" for f, c in zip(FREQUENZE, celle)))
    print()
    print("=== D · Scarto a 3 mesi: «scarta se la media osservata è sotto +0,125 R» ===")
    for sigma in (1.0, 1.25):
        print(f"sigma {sigma} R")
        for f in FREQUENZE:
            n3 = round(3 * f)
            nulle = Z.cdf((TAGLIO - 0.0) * sqrt(n3) / sigma)
            buone = Z.cdf((TAGLIO - 0.25) * sqrt(n3) / sigma)
            forti = Z.cdf((TAGLIO - 0.40) * sqrt(n3) / sigma)
            print(f"  {f:>5} trade al mese ({n3:4d} trade a 3 mesi): scartate {nulle:7.2%} delle nulle, "
                  f"{buone:6.2%} delle buone a +0,25 R, {forti:6.2%} delle forti a +0,40 R")
    print()
    print("=== E · Disegno completo in 6 mesi (scarto a 3 mesi sotto +0,125 R, promozione anticipata a 3 mesi, "
          "verdetto a 6 mesi) ===")
    for sigma in (1.0, 1.25):
        print(f"sigma {sigma} R · per ogni frequenza: scartata a 3 mesi / promossa a 3 mesi / promossa entro 6 mesi")
        for mu in (0.0, 0.20) + MEDIE:
            celle = []
            for f in FREQUENZE:
                sc, p3, p6 = completo(mu, round(3 * f), round(6 * f), sigma, c1, c2)
                celle.append(f"{sc:6.2%}/{p3:6.2%}/{p6:6.2%}")
            print(f"  media {mu:+.2f} R  " + "  ".join(f"{f:>5}/mese {c}" for f, c in zip(FREQUENZE, celle)))
    print()
    print("=== Controllo con simulazione trade per trade (seme fisso) ===")
    n_scarto = ceil((Z.inv_cdf(0.90) / TAGLIO) ** 2)
    for mu, atteso in ((0.0, 0.90), (0.25, 0.10)):
        p = simula(mu, 1.0, n_scarto, n_scarto + 1, lambda m3, m6: m3 < TAGLIO, 20000, 11)
        print(f"  A · scarto con {n_scarto} trade, media {mu:+.2f}: simulato {p:.2%}, formula ≈ {atteso:.0%}")
    for mu, f in ((0.35, 50), (0.40, 18.9)):
        n6 = round(6 * f)
        p = simula(mu, 1.0, 1, n6, lambda m3, m6, n=n6: (m6 - CONFINE) * sqrt(n) >= Z_ALFA, 20000, 12)
        print(f"  B · media {mu:+.2f}, {f}/mese: simulato {p:.2%}, formula {potenza_fissa(mu, n6, 1.0):.2%}")
    for mu, f in ((0.20, 100), (0.35, 50), (0.40, 50)):
        n3, n6 = round(3 * f), round(6 * f)

        def regola(m3, m6, n3=n3, n6=n6):
            return (m3 - CONFINE) * sqrt(n3) >= c1 or (m6 - CONFINE) * sqrt(n6) >= c2
        p = simula(mu, 1.0, n3, n6, regola, 20000, 13)
        print(f"  C · media {mu:+.2f}, {f}/mese: promossa entro 6 mesi simulato {p:.2%}, "
              f"formula {sequenziale(mu, n3, n6, 1.0, c1, c2)[1]:.2%}")
    for mu, f in ((0.0, 100), (0.25, 50), (0.35, 100)):
        n3, n6 = round(3 * f), round(6 * f)

        def regola_e(m3, m6, n3=n3, n6=n6):
            if (m3 - CONFINE) * sqrt(n3) >= c1:
                return True
            return m3 >= TAGLIO and (m6 - CONFINE) * sqrt(n6) >= c2
        p = simula(mu, 1.0, n3, n6, regola_e, 20000, 14)
        print(f"  E · media {mu:+.2f}, {f}/mese: promossa entro 6 mesi simulato {p:.2%}, "
              f"formula {completo(mu, n3, n6, 1.0, c1, c2)[2]:.2%}")


if __name__ == "__main__":
    main()
