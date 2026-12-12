"""Coppie di mercati correlati (idea del titolare, 08/12/2026). Solo aritmetica: nessun dato di mercato.

Modello: si compra un mercato e si vende un mercato correlato con rapporto di copertura ottimale e
noto. Il rumore che resta e' sigma * sqrt(1 - rho^2). Vantaggio vero +0,25 R invariato, una sola
lettura, promozione se L > +0,20 R, quantile esatto (convenzione di DGS-33). Piu' coppie: mercati
effettivi = k / (1 + (k-1) rho_coppie); 226,8 trade per coppia in 12 mesi, arrotondati una volta.
Le correlazioni sono IPOTESI, non misure. Uso: python3 -I -B coppie_correlate.py
Rettifica DGS-35 §A (12/12/2026): il numero minimo di trade per l'80% si arrotonda PER ECCESSO (1602, 1131, 168);
l'intero piu' vicino (1601, 1130, 167) restava sotto l'80%. Le 12 potenze della parte B non cambiano.
"""
from math import ceil, sqrt
from statistics import NormalDist

Z = NormalDist()
ZA = Z.inv_cdf(0.975)
Z80 = Z.inv_cdf(0.80)
CONFINE = 0.20
MU = 0.25
TRADE_ANNO = 226.8  # 252 sedute x 0,9


def potenza(n, mu, sigma, confine=CONFINE):
    return Z.cdf((mu - confine) * sqrt(n) / sigma - ZA)


def trade_80(mu, sigma, confine=CONFINE):
    return ((ZA + Z80) * sigma / (mu - confine)) ** 2


def trade_minimi(mu, sigma, confine=CONFINE):
    """Minimo intero di trade con potenza almeno dell'80%: l'n continuo arrotondato PER ECCESSO."""
    return ceil(trade_80(mu, sigma, confine))


def main():
    print("A. Rumore residuo e trade per l'80% (mu +0,25 R, unita' R invariata)")
    print(f"  una gamba sola: sigma 1,000  trade80 {trade_minimi(MU, 1.0)}  (continuo {trade_80(MU, 1.0):.3f})")
    for rho in (0.7, 0.8, 0.9):
        s = sqrt(1 - rho * rho)
        print(f"  rho {rho}: sigma residua {s:.3f}  trade80 {trade_minimi(MU, s)}  (continuo {trade_80(MU, s):.3f})")

    print("B. 12 mesi, piu' coppie correlate fra loro (rho_coppie)")
    for s in (0.6, sqrt(1 - 0.7 ** 2)):
        for k in (4, 8):
            for rc in (0.0, 0.1, 0.2):
                eff = k / (1 + (k - 1) * rc)
                n = round(TRADE_ANNO * eff)
                print(f"  sigma {s:.3f} coppie {k} rho_coppie {rc}: effettive {eff:.2f} "
                      f"n {n} potenza {potenza(n, MU, s):.1%}")

    print("C. Unita' R della coppia (rho 0,8, sigma residua 0,6)")
    s = 0.6
    print(f"  R invariata: mu 0,25  sigma 0,6  trade80 {trade_minimi(MU, s)}")
    mu_r = MU / s
    print(f"  R riscalata (sigma 1), confine +0,20 R: mu {mu_r:.4f}  trade80 {trade_minimi(mu_r, 1.0)}"
          f"  (confine in denaro = {CONFINE * s / CONFINE:.0%} di quello originale)")
    print(f"  R riscalata, confine convertito in denaro {CONFINE / s:.4f} R: "
          f"trade80 {trade_minimi(mu_r, 1.0, CONFINE / s)}")


if __name__ == "__main__":
    main()
