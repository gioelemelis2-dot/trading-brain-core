"""Fattibilità di I-03 alla scadenza (DGS-32 §a, D-69). Solo aritmetica: nessun dato di mercato.

Schema: lettura normale singola alla scadenza, trade indipendenti, dispersione nota.
Promozione: L = media - z·σ/√n > +0,20 R. Bocciatura: U = media + z·σ/√n < +0,10 R (D-31).
Uso: python3 -I -B fattibilita_i03.py
"""
from math import log, sqrt
from statistics import NormalDist

Z = NormalDist()
SEDUTE_ANNO = 252          # convenzione illustrativa (DGS-31 §2)
CONFINE, BOCCIA = 0.20, 0.10


def esiti(mu, sigma, n, alfa=0.025):
    z = Z.inv_cdf(1 - alfa)
    es = sigma / sqrt(n)
    p_prom = 1 - Z.cdf((CONFINE + z * es - mu) / es)
    p_bocc = Z.cdf((BOCCIA - z * es - mu) / es)
    return p_prom, p_bocc, 1 - p_prom - p_bocc


def n_effettivo(m, rho):
    """Mercati equicorrelati: numero effettivo di mercati indipendenti."""
    return m / (1 + (m - 1) * rho)


def main():
    print("A. Solo oro (XAUUSD). Trade per seduta: 0,9 (catalogo) e 0,7 (prudente).")
    print("   mu vera | sigma | trade/seduta | anni | trade | P(promossa) | P(bocciata) | P(inconclusiva)")
    for mu in (0.25, 0.30):
        for sigma in (1.0, 1.25):
            for f in (0.9, 0.7):
                for anni in (1, 2, 3, 5):
                    n = round(f * SEDUTE_ANNO * anni)
                    p, b, i = esiti(mu, sigma, n)
                    print(f"   {mu:+.2f} | {sigma:.2f} | {f:.1f} | {anni} | {n} | {p:.1%} | {b:.2%} | {i:.1%}")
    print()
    print("B. Strategia senza vantaggio (media vera netta = 0): quanto presto si boccia.")
    for sigma in (1.0, 1.25):
        for anni in (1, 2, 3):
            n = round(0.9 * SEDUTE_ANNO * anni)
            p, b, i = esiti(0.0, sigma, n)
            print(f"   sigma {sigma:.2f} | {anni} anni | {n} trade | P(bocciata) {b:.1%} | P(promossa) {p:.4%}")
    print()
    print("C. Portafoglio: stessa regola su m mercati con correlazione rho fra i risultati.")
    print("   m | rho | mercati effettivi | anni | trade effettivi | P(promossa) a +0,25 R, sigma 1,0 e 1,25")
    for m in (4, 8):
        for rho in (0.0, 0.2, 0.4):
            me = n_effettivo(m, rho)
            for anni in (1, 2, 3):
                n = round(0.9 * SEDUTE_ANNO * anni * me)
                p1 = esiti(0.25, 1.0, n)[0]
                p2 = esiti(0.25, 1.25, n)[0]
                print(f"   {m} | {rho:.1f} | {me:.2f} | {anni} | {n} | {p1:.1%} | {p2:.1%}")
    print()
    print("D. Lettura progressiva di Wald (approssimazioni classiche, sigma nota), alfa 2,5%, beta 20%.")
    a, b = 0.025, 0.20
    k = (Z.inv_cdf(1 - a) + Z.inv_cdf(1 - b)) ** 2
    asn1 = 2 * ((1 - b) * log((1 - b) / a) + b * log(b / (1 - a)))
    asn0 = 2 * ((1 - a) * log((1 - a) / b) + a * log(a / (1 - b)))
    print(f"   numero medio di trade / trade della lettura fissa: {asn1 / k:.3f} se vera a +0,25 R; {asn0 / k:.3f} se la media vera è al confine +0,20 R")
    print()
    print("E. Portafoglio dell'articolo (tabella 6 pannello C, DGS-31): Sharpe annuo 1,42, contro zero; trattamento dei costi non verificato da Claude.")
    zz = Z.inv_cdf(0.975) + Z.inv_cdf(0.8)
    for s in (1.42, 1.0, 0.71):
        print(f"   Sharpe {s:.2f}: anni per l'80% contro zero = {(zz / s) ** 2:.1f}")


if __name__ == "__main__":
    main()
