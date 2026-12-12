"""Ricalcolo indipendente dei numeri di DGS-35 (riscontro al Messaggio 31) e DGS-36 (riscontro al Messaggio 32).
Solo aritmetica e una simulazione con seme fisso: nessun dato di mercato, nessuna rete.
Per ogni affermazione stampa il valore dichiarato dal DGS, quello ricalcolato e OK/NO (tolleranza = ultima cifra
dichiarata). Uso (dalla radice del repository): python3 -I -B brain/laboratorio/ricevute/2026-12-12-dgs35-36/verifica_dgs35_36.py
"""
import random
import sys
from itertools import product
from math import ceil, sqrt
from statistics import NormalDist

N = NormalDist()
ZA = N.inv_cdf(0.975)
Z80 = N.inv_cdf(0.80)
C, MU = 0.20, 0.25
ESITI = []


def controlla(etichetta, dichiarato, calcolato, tolleranza):
    ok = abs(dichiarato - calcolato) <= tolleranza
    ESITI.append(ok)
    print(f"  {'OK' if ok else 'NO'}  {etichetta}: dichiarato {dichiarato}  ricalcolato {calcolato:.6f}")


def pot(n, mu, s, za=ZA, c=C):
    return N.cdf((mu - c) * sqrt(n) / s - za)


def n80(mu, s, c=C):
    return ((ZA + Z80) * s / (mu - c)) ** 2


def n_eq(base, k, r):
    return round(base * k / (1 + (k - 1) * r))


def parte_a():
    print("DGS-35 §A · minimi all'80% (per eccesso)")
    casi = [("gamba singola", MU, 1.0, C, 3139.552, 3140), ("rho 0,7", MU, sqrt(0.51), C, 1601.171, 1602),
            ("rho 0,8", MU, 0.6, C, 1130.239, 1131), ("rho 0,9", MU, sqrt(0.19), C, 596.515, 597),
            ("R al 60%, c fermo 0,20", MU / 0.6, 1.0, C, 167.195, 168),
            ("R al 60%, c economico", MU / 0.6, 1.0, C / 0.6, 1130.239, 1131)]
    for nome, mu, s, c, cont, minimo in casi:
        controlla(f"{nome}, n continuo", cont, n80(mu, s, c), 0.0005)
        controlla(f"{nome}, minimo intero", minimo, ceil(n80(mu, s, c)), 0)
    controlla("potenza con 1601 (%)", 79.9958, 100 * pot(1601, MU, sqrt(0.51)), 0.00005)
    controlla("potenza con 1130 (%)", 79.9917, 100 * pot(1130, MU, 0.6), 0.00005)

    print("DGS-35 §A · le dodici percentuali (n = 226,8 k/[1+(k-1)r], arrotondato una volta)")
    attese = {(0.6, 4): (70.9, 59.5, 51.0), (0.6, 8): (94.4, 77.7, 63.0),
              (sqrt(0.51), 4): (55.9, 45.6, 38.5), (sqrt(0.51), 8): (84.7, 62.8, 48.6)}
    for (s, k), valori in attese.items():
        for r, v in zip((0.0, 0.1, 0.2), valori):
            controlla(f"sigma {s:.4f} coppie {k} r {r}", v, 100 * pot(n_eq(226.8, k, r), MU, s), 0.05)

    print("DGS-35 §A · vantaggio che si puo' perdere (sigma 0,60)")
    righe = [("una coppia", 227, 0.2781, (24.06, 16.97, 11.38)), ("4 · 0,10", n_eq(226.8, 4, 0.1), 0.2445, (59.55, 42.13, 26.14)),
             ("4 · 0,20", n_eq(226.8, 4, 0.2), 0.2494, (50.97, 35.48, 22.08)),
             ("8 · 0,10", n_eq(226.8, 8, 0.1), 0.2360, (77.70, 58.62, 37.19)),
             ("8 · 0,20", n_eq(226.8, 8, 0.2), 0.2428, (62.98, 44.95, 27.92))]
    for nome, n, mu50, pp in righe:
        print(f"  ({nome}: n equivalente {n})")
        controlla(f"{nome}, mu al 50%", mu50, C + ZA * 0.6 / sqrt(n), 0.00005)
        for mu, p in zip((0.25, 0.24, 0.23), pp):
            controlla(f"{nome}, potenza a +{mu}", p, 100 * pot(n, mu, 0.6), 0.005)
    n4 = n_eq(226.8, 4, 0.1)
    controlla("margine 4 coppie r 0,10 (R)", 0.00549, MU - (C + ZA * 0.6 / sqrt(n4)), 0.000005)
    controlla("quota 1,25%: potenza a +0,25 (%)", 48.41, 100 * pot(n4, MU, 0.6, za=N.inv_cdf(1 - 0.0125)), 0.005)
    # Ipotesi prudente DGS-34: sigma 1,25 R e 0,7 trade per seduta; 252 sedute (stessa base di 226,8 = 0,9 x 252)
    base = 0.7 * 252
    s = 1.25 * sqrt(1 - 0.8 ** 2)
    controlla("DGS-34 prudente, sigma con rho 0,8", 0.75, s, 0.0005)
    controlla("DGS-34 prudente, 4 coppie r 0,10 (%)", 34.22, 100 * pot(n_eq(base, 4, 0.1), MU, s), 0.005)
    controlla("DGS-34 prudente, 8 coppie r 0,10 (%)", 48.43, 100 * pot(n_eq(base, 8, 0.1), MU, s), 0.005)
    print(f"     (base usata: 0,7 x 252 = {base:.1f} trade per coppia; n = {n_eq(base, 4, 0.1)} e {n_eq(base, 8, 0.1)})")
    sres = (MU - C) * sqrt(227) / ZA
    controlla("|rho| per il 50% con una coppia e 227 trade", 0.923, sqrt(1 - sres ** 2), 0.0005)
    se = (MU - C) / ZA
    controlla("errore standard per il 50%", 0.02551, se, 0.000005)
    controlla("mu/SE", 9.80, MU / se, 0.005)


def pendenza_simulata(n0, ripetizioni, seme):
    """Media di (h_stimato - h_vero)^2 con regressione lineare con intercetta: sigma_Y 1, sigma_res 0,6, h 0,8."""
    rnd = random.Random(seme)
    somma = 0.0
    for _ in range(ripetizioni):
        y = [rnd.gauss(0, 1) for _ in range(n0)]
        x = [0.8 * v + rnd.gauss(0, 0.6) for v in y]
        my, mx = sum(y) / n0, sum(x) / n0
        syy = sum((v - my) ** 2 for v in y)
        sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
        somma += (sxy / syy - 0.8) ** 2
    return somma / ripetizioni


def parte_b():
    print("DGS-35 §B · errore sul rapporto di copertura (sigma_X = sigma_Y = 1, rho 0,8)")
    for dh, s, n in ((0.0, 0.6000, 1131), (0.10, 0.6083, 1162), (0.20, 0.6325, 1256), (0.40, 0.7211, 1633)):
        sig = sqrt(1 - 0.64 + dh ** 2)
        controlla(f"errore {dh}: sigma", s, sig, 0.00005)
        controlla(f"errore {dh}: trade all'80%", n, ceil(n80(MU, sig)), 0)
    for n0, v in ((20, 0.6174), (60, 0.6052), (252, 0.6012)):
        controlla(f"n0 {n0}: sigma_res sqrt(1+1/(n0-3))", v, 0.6 * sqrt(1 + 1 / (n0 - 3)), 0.00005)
    for n0, rip in ((20, 40000), (60, 20000)):
        teorico = 0.36 / (n0 - 3)
        sim = pendenza_simulata(n0, rip, seme=35 + n0)
        scarto = abs(sim - teorico) / teorico
        ok = scarto < 0.05
        ESITI.append(ok)
        print(f"  {'OK' if ok else 'NO'}  E[(h^-h*)^2] n0 {n0}: formula {teorico:.6f}  simulato {sim:.6f} "
              f"({rip} ripetizioni, scarto relativo {scarto:.2%}, tolleranza 5%)")
    sig = sqrt(1 + 0.64 - 2 * 0.8 * 0.6)
    controlla("h 0,8 con rho sceso a 0,6: sigma", 0.8246, sig, 0.00005)
    controlla("h 0,8 con rho sceso a 0,6: trade", 2135, ceil(n80(MU, sig)), 0)


def parte_c_d_e_f():
    print("DGS-35 §C, §D, §E, §F")
    # C2: (mu - c)/0,6 deve superare 0,05/1  ->  mu > 0,23; a 0,23 si torna a 3140
    controlla("C2 soglia di media netta", 0.23, C + 0.6 * (MU - C) / 1.0, 1e-12)
    controlla("C2 trade a +0,23 con sigma 0,6", 3140, ceil(n80(0.23, 0.6)), 0)
    controlla("C6 dispersione a r -0,2 (multiplo di sigma)", 0.632, sqrt((1 - 0.2) / 2), 0.0005)
    controlla("C6 fabbisogno (%)", 40, 100 * (1 - 0.2) / 2, 1e-9)
    controlla("C7 varianza residua M = n (%)", 68, 100 * (1 - 0.64 * 1 / 2), 1e-9)
    controlla("C7 varianza residua M infinito (%)", 36, 100 * (1 - 0.64), 1e-9)
    controlla("D appaiato: varianza relativa (%)", 5, 100 * (2 - 2 * 0.95) / 2, 1e-9)
    for nome, v, calc in (("Oro/Argento", 170, 0.7 * 100 + 2 * 50), ("Crude/Brent", 58, 3 * 10 + 2.8 * 10),
                          ("US500/US100", 2.10, 0.7 * 1 + 1.4 * 1), ("DAX/EuroStoxx", 60, 1.8 * 25 + 1.5 * 10)):
        controlla(f"E costo spread {nome}", v, calc, 1e-9)
    controlla("F4 confine in R'", 0.3333, 20 / 60, 0.00005)
    controlla("F4 obiettivo in R'", 0.4167, 25 / 60, 0.00005)
    controlla("F4 0,20 R' in EUR", 12, 0.20 * 60, 1e-9)
    controlla("F4 bocciatura 0,10 R in R'", 0.1667, 0.10 * 100 / 60, 0.00005)


def parte_dgs36():
    print("DGS-36 · aritmetica")
    controlla("673 + 3", 676, 673 + 3, 0)
    controlla("31 + 1", 32, 31 + 1, 0)
    controlla("C-05: +1,42236 - (-0,99954)", 2.42190, 1.42236 - (-0.99954), 5e-6)
    controlla("S05c: |-1,08 - (-0,99954)|", 0.08046, abs(-1.08 - (-0.99954)), 5e-6)
    controlla("spread 0,30 -> 2,00", 1.70, 2.00 - 0.30, 1e-9)
    controlla("754 x 525", 395850, 754 * 525, 0)
    print("DGS-36 §5 · uscita da D-56 dopo un giro 1 non pulito (2 puliti consecutivi, tetto 4)")

    def uscita(giri):
        """Primo giro (3 o 4) che chiude due puliti consecutivi; None se nessuno entro il quarto."""
        return next((k + 1 for k in range(1, 4) if giri[k] and giri[k - 1]), None)

    tabella = {}
    for g2, g3, g4 in product((True, False), repeat=3):
        tabella.setdefault((g2, g3), set()).add(uscita([False, g2, g3, g4]))
    nomi = {frozenset({3}): "uscita al 3", frozenset({4, None}): "serve il 4 pulito", frozenset({None}): "impossibile"}
    attesa = {(True, True): "uscita al 3", (False, True): "serve il 4 pulito",
              (True, False): "impossibile", (False, False): "impossibile"}
    for (g2, g3), uscite in tabella.items():
        seguito = nomi.get(frozenset(uscite), f"altro {uscite}")
        ok = seguito == attesa[(g2, g3)]
        ESITI.append(ok)
        print(f"  {'OK' if ok else 'NO'}  giro 2 {'pulito' if g2 else 'non pulito':10}  giro 3 "
              f"{'pulito' if g3 else 'non pulito':10} -> {seguito} (DGS-36: {attesa[(g2, g3)]})")
    # Un giro g non pulito e' compatibile con l'uscita se esiste un esito con uscita e g svolto prima di essa (g <= uscita)
    compatibili = []
    for g in (2, 3, 4):
        for esito in product((True, False), repeat=3):
            giri = [False] + list(esito)
            u = uscita(giri)
            if not giri[g - 1] and u is not None and g <= u:
                compatibili.append(g)
                break
    ok = compatibili == [2]
    ESITI.append(ok)
    print(f"  {'OK' if ok else 'NO'}  un altro giro non pulito (svolto prima dell'uscita) e' compatibile con l'uscita "
          f"solo per i giri {compatibili} (DGS-36: solo il 2)")


def main():
    print(f"Python {sys.version.split()[0]}")
    parte_a()
    parte_b()
    parte_c_d_e_f()
    parte_dgs36()
    print(f"Totale: {len(ESITI)} controlli, {sum(ESITI)} OK, {len(ESITI) - sum(ESITI)} NO")
    return 0 if all(ESITI) else 1


if __name__ == "__main__":
    sys.exit(main())
