"""Code binomiali esatte per il protocollo di taratura (09/12/2026). Aritmetica razionale, nessun dato.
Controlla le cifre di DGS-29 bis e aggiunge la potenza del controllo di eccesso. Uso: python3 -I -B taratura_binomiale.py
"""
from fractions import Fraction as F
from math import comb
def coda_sup(n, k, p):  # P(X >= k)
    p = F(p)
    return sum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
def cdf(n, k, p):       # P(X <= k)
    return 1 - coda_sup(n, k+1, p)
n = 1000
print("controllo 1: coda al confine 2,5%: P(X>=34) =", f"{float(coda_sup(n,34,F(1,40))):.4%}", " P(X>=33) =", f"{float(coda_sup(n,33,F(1,40))):.4%}")
print("controllo 2: P(X<=16 | 2,5%) =", f"{float(cdf(n,16,F(1,40))):.4%}")
print("Potenza del controllo di eccesso (segnala da 34 su 1.000) se il tasso vero e':")
for r in ("0.03","0.035","0.04","0.05"):
    print(f"  {float(r):.1%}: P(X>=34) = {float(coda_sup(n,34,F(r))):.2%}")
print("Probabilita' di attestare il tetto (<=16 su 1.000) se il tasso vero e':")
for r in ("0","0.005","0.01","0.015","0.02"):
    print(f"  {float(r):.1%}: P(X<=16) = {float(cdf(n,16,F(r))):.2%}")
