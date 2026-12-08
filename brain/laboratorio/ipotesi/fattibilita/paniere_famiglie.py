"""Paniere di I-03 per famiglie di mercati (08/12/2026). Solo aritmetica: nessun dato di mercato.

Modello: pesi uguali, stessa dispersione per mercato, correlazione rho_dentro fra mercati della
stessa famiglia e rho_fra fra famiglie diverse. Mercati effettivi = m^2 / somma delle correlazioni
(diagonale compresa). Trade equivalenti = 252 x 0,9 x mercati effettivi, arrotondati una volta alla
fine (convenzione di DGS-33). Promozione a 12 mesi con una sola lettura: L > +0,20 R, quantile esatto.
Le correlazioni sono IPOTESI, non misure. Uso: python3 -I -B paniere_famiglie.py
"""
from math import sqrt
from statistics import NormalDist

Z = NormalDist()
ZA = Z.inv_cdf(0.975)

MATERIE_PRIME = {"preziosi (oro, argento, platino)": 3, "greggio (WTI, Brent)": 2,
                 "gas naturale": 1, "metalli industriali (rame, alluminio, nichel, piombo, zinco)": 5}
INDICI = {"USA (US500, US100, US30)": 3, "Europa (GER40, FRA40, EURO50, UK100, SPA35)": 5,
          "Asia-Pacifico (JP225, AUS200, HK50, CHINA50, SING30)": 5}
SCENARI = ((0.3, 0.0), (0.5, 0.1), (0.7, 0.1), (0.7, 0.2))


def mercati_effettivi(famiglie, r_dentro, r_fra):
    m = sum(famiglie)
    dentro = sum(k * (k - 1) for k in famiglie)
    fra = m * (m - 1) - dentro
    return m * m / (m + dentro * r_dentro + fra * r_fra)


def promozione(n, sigma, mu=0.25):
    es = sigma / sqrt(n)
    return 1 - Z.cdf((0.20 + ZA * es - mu) / es)


def main():
    for nome, fam in (("Solo materie prime", MATERIE_PRIME),
                      ("Materie prime + indici", {**MATERIE_PRIME, **INDICI})):
        k = list(fam.values())
        print(f"{nome}: {sum(k)} mercati in {len(k)} famiglie")
        for rd, rf in SCENARI:
            me = mercati_effettivi(k, rd, rf)
            n = round(252 * 0.9 * me)
            print(f"  rho dentro {rd:.1f} / fra {rf:.1f}: mercati effettivi {me:.2f}, trade equivalenti {n}, "
                  f"promozione a 12 mesi {promozione(n, 1.0):.1%} (sigma 1,00) / {promozione(n, 1.25):.1%} (sigma 1,25)")
        print(f"  tetto con rho fra 0,1: al massimo 1/0,1 = 10 mercati effettivi, comunque si aggiungano mercati")
    print()
    print("Controlli: 4 famiglie indipendenti di materie prime =",
          f"{promozione(round(252 * 0.9 * 4), 1.0):.1%}",
          "| 10 mercati effettivi =", f"{promozione(round(252 * 0.9 * 10), 1.0):.1%}")


if __name__ == "__main__":
    main()
