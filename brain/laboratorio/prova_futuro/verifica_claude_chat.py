"""Verifica numero per numero della risposta di Claude in chat del 09/12/2026 («Accelerare la ricerca di strategie»).

Solo aritmetica e tre simulazioni a seme fisso. Nessun dato di mercato (D-33), nessuno sguardo al periodo di verifica (D-29).
Ogni riga confronta la cifra scritta in chat con quella ricalcolata qui, entro l'arrotondamento usato nel testo.
Le cifre della fonte (Baltussen, Da, Lammers, Martens, JFE 142, 2021) sono rilette sul PDF pubblico: tabella 6 a p. 387,
universo dei futures nella sezione 2, regressione dell'oro già trascritta in ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md.
Esiti: REGGE · REGGE-ARR (torna con un arrotondamento o una data diversi, detti nella riga) · SBAGLIATO · AGGIUNTA (conto mio,
non una cifra della chat, che serve a giudicare una proposta).
Uso: python3 -I -B verifica_claude_chat.py   (dalla cartella del file)
"""
import random
from datetime import date
from math import ceil, pi, sqrt
from statistics import NormalDist

Z = NormalDist()
Z_A, Z_B, Z_90 = Z.inv_cdf(0.975), Z.inv_cdf(0.80), Z.inv_cdf(0.90)
K80 = (Z_A + Z_B) ** 2  # anni·Sharpe² per l'80% di potenza contro un confine, quota 2,5% unilaterale
OGGI, FINE_ARTICOLO, APERTI_DA = date(2026, 12, 9), date(2020, 5, 1), date(2023, 11, 1)
SIGILLO = (date(2005, 1, 1), date(2023, 10, 31))
CANCELLO_2, CANCELLO_3 = date(2027, 1, 22), date(2027, 3, 9)
ESITI = {"REGGE": 0, "REGGE-ARR": 0, "SBAGLIATO": 0, "AGGIUNTA": 0}


def anni(a, b):
    return (b - a).days / 365.25


def sharpe(mu, trade_mese, sigma=1.0):
    """Sharpe annuo di trade indipendenti con media mu e dispersione sigma (in R)."""
    return mu / sigma * sqrt(12 * trade_mese)


def n80(mu, confine=0.0, sigma=1.0, z=None):
    za = Z_A if z is None else z
    return ((za + Z_B) * sigma / (mu - confine)) ** 2


def mercati_effettivi(k, rho):
    return k / (1 + (k - 1) * rho)


def sr_segno(rho):
    """Sharpe per trade della regola «compra se il segnale è positivo, vendi se negativo», normale bivariata."""
    media = rho * sqrt(2 / pi)
    return media / sqrt(1 - media ** 2)


def esito(etichetta, testo, dichiarato, calcolato, nota=""):
    ESITI[etichetta] += 1
    riga = f"[{etichetta:9s}] {testo}: chat {dichiarato} · qui {calcolato}"
    print(riga + (f" · {nota}" if nota else ""))


def confronta(testo, dichiarato, calcolato, tolleranza, cifre=3, nota=""):
    etichetta = "REGGE" if abs(dichiarato - calcolato) <= tolleranza else "SBAGLIATO"
    esito(etichetta, testo, dichiarato, round(calcolato, cifre), nota)


def sezione(titolo):
    print(f"\n=== {titolo} ===")


def r_e_sharpe():
    sezione("1 · R per trade e Sharpe annuo (σ = 1 R, trade indipendenti, conto da 10.000 € con volatilità 10%)")
    keff = mercati_effettivi(30, 0.1)
    righe = [  # testo, media, trade al mese effettivi, Sharpe dichiarato, € su 10.000 dichiarati, € per 1 € a trade
        ("oro all'obiettivo 0,25 R, 19 al mese", 0.25, 19, 3.77, 315, 4.75),
        ("oro alla soglia 0,20 R", 0.20, 19, 3.02, 252, 3.80),
        ("oro «realistico» 0,04 R", 0.04, 19, 0.60, 50, 0.76),
        ("paniere 30 futures, ρ 0,1, 0,04 R", 0.04, 19 * keff, 1.68, 140, None),
        ("ritmo alto 0,10 R, 200 al mese", 0.10, 200, 4.90, 408, 20.0),
        ("raro e grosso 0,25 R, 2 al mese", 0.25, 2, 1.22, 102, 0.50),
    ]
    for testo, mu, n, sr_d, eur_d, unit_d in righe:
        sr = sharpe(mu, n)
        confronta(f"{testo} → Sharpe", sr_d, sr, 0.005)
        confronta(f"{testo} → € al mese su 10.000 €", eur_d, sr * 10000 * 0.10 / 12, 0.51, 1)
        if unit_d is not None:
            confronta(f"{testo} → € al mese per 1 € a trade", unit_d, mu * n, 0.005)
    esito("SBAGLIATO", "paniere → € al mese per 1 € a trade", 5.85, round(0.04 * 30 * 19, 2),
          f"5,85 = 0,04 × {19 * keff:.1f} trade «effettivi»; la correlazione cambia il rischio, non il guadagno "
          "atteso: con 1 € su ciascuno dei 570 trade reali il guadagno atteso è 22,8 €. La colonna in € su 10.000 € torna")
    confronta("Sharpe 3,8 dell'obiettivo (sintesi)", 3.8, sharpe(0.25, 19), 0.05, 2)
    confronta("«vale» = Sharpe 0,5 → R per trade sull'oro (19 al mese)", 0.03, 0.5 / sqrt(12 * 19), 0.005, 4)
    confronta("idem con la frequenza del catalogo, 18,9 al mese", 0.03, 0.5 / sqrt(12 * 18.9), 0.005, 4)
    confronta("30 futures con ρ 0,1 → mercati effettivi", 7.7, keff, 0.05, 3)


def trade_e_anni():
    sezione("2 · Trade e anni necessari (80% di potenza, quota 2,5% unilaterale)")
    confronta("trade a +0,25 R contro il confine 0,20", 3140, ceil(n80(0.25, 0.20)), 0, 0)
    confronta("trade a +0,25 R contro zero («esiste?»)", 126, ceil(n80(0.25)), 0, 0)
    confronta("rapporto fra i due", 25, n80(0.25, 0.20) / n80(0.25), 0.01, 3)
    confronta("crescita dei trade con σ 1,25 R (%)", 56, (1.25 ** 2 - 1) * 100, 0.5, 2)
    confronta("σ di un trade −1/+1,5 R con vincita al 50%", 1.25, 2.5 * sqrt(0.5 * 0.5), 0.005)
    confronta("trade a +0,25 R contro un margine ridotto a 0,10", 349, ceil(n80(0.25, 0.10)), 0, 0)
    confronta("costante T·Sharpe² (anni)", 7.85, K80, 0.005, 4)
    esito("REGGE-ARR", "anni con Sharpe 1", 7.9, round(K80, 3), "7,849 arrotondato due volte (7,85 → 7,9); a una "
          "cifra è 7,8, come in FATTIBILITA-I03")
    confronta("anni con Sharpe 2", 2.0, K80 / 4, 0.05, 2)
    confronta("Sharpe che basta per decidere in 6 mesi", 3.96, sqrt(K80 / 0.5), 0.005)
    a_oggi, a_canc = anni(APERTI_DA, OGGI), anni(APERTI_DA, CANCELLO_2)
    sr_aperti = sqrt(K80 / a_oggi)
    esito("REGGE-ARR", "Sharpe che basta con i soli dati aperti dal 1/11/2023", 1.57, round(sr_aperti, 3),
          f"{a_oggi:.2f} anni a oggi danno 1,59; con {a_canc:.2f} anni, fino al cancello 2, {sqrt(K80 / a_canc):.2f}")
    confronta("Sharpe che basta con il caveau 2005–ottobre 2023", 0.65, sqrt(K80 / anni(*SIGILLO)), 0.005)
    confronta("anni per «vale» (Sharpe 0,5): «più di 30»", 30, K80 / 0.25, 2, 2, "31,4 anni: regge come «più di 30»")
    t_sr2, t_sr15 = 2 * sqrt(a_oggi), 1.5 * sqrt(a_oggi)
    t_15_tutto = 1.5 * sqrt(anni(FINE_ARTICOLO, OGGI))
    esito("REGGE-ARR", "t atteso, paniere con Sharpe 2 sui dati aperti", 3.6, round(t_sr2, 2),
          f"3,6 con il periodo fino al cancello 2 ({2 * sqrt(a_canc):.2f})")
    esito("REGGE-ARR", "t atteso, Sharpe 1,5: dati aperti / aperti più sigillati dopo l'articolo", "2,7 / 3,9",
          f"{t_sr15:.2f} / {t_15_tutto:.2f}",
          f"fino al cancello 2: {1.5 * sqrt(a_canc):.2f} / {1.5 * sqrt(anni(FINE_ARTICOLO, CANCELLO_2)):.2f}")
    confronta("t atteso, 15 anni pre-2005 con Sharpe 1", 3.9, sqrt(15), 0.05, 3)
    esito("REGGE", "oro da solo «10–30 anni»", "10–30", f"Sharpe da {sqrt(K80 / 30):.2f} a {sqrt(K80 / 10):.2f}",
          "è l'intervallo di Sharpe a cui corrispondono")
    confronta("un'idea cattiva occupa «circa 100 trade, cioè 5 mesi» (mesi, σ 1, 106 trade)", 5, 106 / 18.9, 0.7, 2,
              "106 trade da sei_mesi.py; con σ 1,25 sono 165 trade, 8,7 mesi")
    confronta("0,25 R con 2 trade al mese: «oltre 100 anni» per provarlo (anni)", 100, ceil(n80(0.25, 0.20)) / 24,
              40, 1, "regge come «oltre 100»")


def catena_oro():
    sezione("3 · La stima sull'oro e la fonte (tabella 6, p. 387; sezione 2)")
    confronta("Sharpe del portafoglio di materie prime = 4,34 / 3,05", 1.42, 4.34 / 3.05, 0.005)
    confronta("futures dell'articolo: 17 + 16 + 21 + 8", 62, 17 + 16 + 21 + 8, 0, 0)
    esito("REGGE", "Sharpe lordo dei portafogli per classe, η(rROD)", "0,87–1,73",
          "1,73 · 1,62 · 1,42 · 0,87", "azioni, titoli di Stato, materie prime, valute (tabella 6)")
    s0, s3 = 1.42 / sqrt(21), 1.42 / sqrt(mercati_effettivi(21, 0.3))
    confronta("Sharpe del singolo mercato con ρ 0", 0.31, s0, 0.005)
    confronta("Sharpe del singolo mercato con ρ 0,3", 0.82, s3, 0.005)
    confronta("per trade con ρ 0 (252 trade l'anno)", 0.02, s0 / sqrt(252), 0.005, 4)
    confronta("per trade con ρ 0,3", 0.05, s3 / sqrt(252), 0.005, 4)
    righe = [("R² aggiustato 0,25%", sqrt(0.0025)), ("R² fuori campione 0,08%", sqrt(0.0008)),
             ("t 2,95 su 9.044 osservazioni", 2.95 / sqrt(9044))]
    for testo, rho in righe:
        esito("AGGIUNTA", f"altra strada, dalla regressione dell'oro ({testo})", "—",
              f"correlazione {rho:.4f} → {sr_segno(rho):.4f} per trade → Sharpe annuo {sr_segno(rho) * sqrt(252):.2f}",
              "cade dentro 0,31–0,82")
    lo, hi = 0.00005 / 0.002, 0.00008 / 0.002
    esito("SBAGLIATO", "costi in R dalle ipotesi della chat (0,005–0,008% del prezzo su 0,2% di movimento)",
          "0,03–0,05", f"{lo:.3f}–{hi:.3f}", "il limite alto è 0,04, non 0,05; la conclusione non cambia")
    esito("REGGE-ARR", "netto per trade = lordo 0,02–0,05 meno costi", "−0,03…+0,02",
          f"con i costi della chat −0,03…+0,02; con i costi ricalcolati {0.0195 - hi:+.3f}…{0.0516 - lo:+.3f}",
          "«netto vicino a zero» regge in entrambi i casi")
    m5 = 0.002 * sqrt(5 / 30)
    esito("SBAGLIATO", "costi in R con trade di 5 minuti", "0,07–0,12",
          f"{0.00005 / m5:.3f}–{0.00008 / m5:.3f}", "la chat ha moltiplicato per √6 i suoi 0,03–0,05; conclusione uguale")


def caveau_e_limiti():
    sezione("4 · Caveau, mercati e limiti")
    confronta("anni dopo la fine del campione (maggio 2020)", 6.5, anni(FINE_ARTICOLO, OGGI), 0.15, 2)
    confronta("di cui aperti, da novembre 2023", 3.1, anni(APERTI_DA, OGGI), 0.05, 2)
    confronta("di cui sigillati, giugno 2020–ottobre 2023", 3.4, anni(date(2020, 6, 1), SIGILLO[1]), 0.05, 2)
    confronta("anni del caveau 2005–ottobre 2023", 18.83, anni(*SIGILLO), 0.01, 2)

    def potenza_caveau(sr, k, anni_caveau):
        return 1 - Z.cdf(Z.inv_cdf(1 - 0.025 / k) - sr * sqrt(anni_caveau))

    t = anni(*SIGILLO)
    for sr, k, dich in [(1, 4, 0.97), (1, 20, 0.91), (1, 40, 0.87), (0.75, 4, 0.78), (0.75, 20, 0.59)]:
        confronta(f"potenza del caveau intero, Sharpe {sr}, {k} verifiche (Bonferroni)", dich,
                  potenza_caveau(sr, k, t), 0.005)
    t_dopo = anni(date(2020, 6, 1), SIGILLO[1])
    for sr, k in [(1, 4), (1, 20), (1.5, 4), (1.5, 20), (2, 20)]:
        esito("AGGIUNTA", f"potenza per un'idea pubblicata: solo giugno 2020–ottobre 2023, Sharpe {sr}, {k} verifiche",
              "—", f"{potenza_caveau(sr, k, t_dopo):.3f}", f"{t_dopo * 252:.0f} sedute, meno delle 1.000 di D-36")
    confronta("tetto del paniere s/√ρ, s 0,75, ρ 0,1", 2.37, 0.75 / sqrt(0.1), 0.005)
    confronta("tetto del paniere s/√ρ, s 0,75, ρ 0,3", 1.37, 0.75 / sqrt(0.3), 0.005)
    confronta("vantaggio residuo dopo 7,9 anni con dimezzamento in 3", 0.16, 2 ** (-7.9 / 3), 0.005)
    for p, dich in [(0.05, 0.63), (0.01, 0.24)]:
        confronta(f"quota di promosse vere con π {p:.0%} (Ioannidis)", dich,
                  0.8 * p / (0.8 * p + 0.025 * (1 - p)), 0.005)
    confronta("Grinold: correlazione 0,02 su 200 scommesse al giorno", 4.5, 0.02 * sqrt(200 * 252), 0.05)
    confronta("filtro a metà dei giorni: vantaggio in più che serve (%)", 41, (1 / sqrt(0.5) - 1) * 100, 0.5, 2)
    confronta("10% di sedute perse → tempo in più (%)", 11, (1 / 0.9 - 1) * 100, 0.5, 2)
    confronta("20% di sedute perse → tempo in più (%)", 25, (1 / 0.8 - 1) * 100, 0.5, 2)
    confronta("errori piantati: 10 × 0,2 × 0,2 sfuggiti a entrambi se indipendenti", 0.4, 10 * 0.2 * 0.2, 1e-9)


def criterio_proposto():
    sezione("5 · Il criterio proposto (d1): che cosa implica")
    centrale = {-0.03: 0.50, 0.0: 0.25, 0.03: 0.15, 0.06: 0.08, 0.12: 0.02}  # distribuzione a priori della chat
    esito("AGGIUNTA", "simulazione della chat, scenario centrale: quota di idee sopra +0,20 R", "—",
          f"{sum(p for mu, p in centrale.items() if mu > 0.20):.0%} (massimo {max(centrale):+.2f} R)",
          "lo «0 € al mese» del criterio attuale discende dall'ipotesi a priori, non dalla simulazione")
    for mu in (0.04, 0.06, 0.12):
        n = n80(mu, z=2.76)
        esito("AGGIUNTA", f"«esiste» con z 2,76 a +{mu:.2f} R: trade per l'80%", "—",
              f"{n:,.0f}".replace(",", "."), f"oro 18,9 al mese: {n / 18.9:.0f} mesi · paniere 130 al mese: "
              f"{n / 130:.1f} mesi")
    for sr in (1.0, 1.68, 2.0):
        esito("AGGIUNTA", f"«vale» (limite inferiore dello Sharpe > 0,5) con Sharpe vero {sr}: anni per l'80%", "—",
              f"{K80 / (sr - 0.5) ** 2:.1f}", f"con z 2,76 per le letture mensili: "
              f"{(2.76 + Z_B) ** 2 / (sr - 0.5) ** 2:.1f}")
    for mesi in (3, 6, 12, 36):
        a = mesi / 12
        esito("AGGIUNTA", f"spegnimento (limite superiore 90% < Sharpe 0,5) di un'idea senza vantaggio entro {mesi} "
              "mesi", "—", f"{Z.cdf(0.5 * sqrt(a) - Z_90):.1%}", "uguale per qualsiasi numero di mercati")
    for sr in (0.5, 1.0, 1.5, 2.0):
        esito("AGGIUNTA", f"cancello 2: potenza della replica sui dati aperti, Sharpe netto {sr}", "—",
              f"{1 - Z.cdf(Z_A - sr * sqrt(anni(APERTI_DA, CANCELLO_2))):.1%}",
              f"un test unico a z 1,96 con {anni(APERTI_DA, CANCELLO_2):.2f} anni")


def costi_e_date():
    sezione("6 · Costi e calendario")
    confronta("GitHub gratuito: 2.000 minuti × 0,006 $ (prezzo dal gennaio 2026)", 12, 2000 * 0.006, 1e-9, 2)
    esito("SBAGLIATO", "GitHub: prezzo al minuto di Linux", "0,008 $", "0,006 $",
          "0,008 $ è il prezzo prima del taglio di gennaio 2026; con 0,008 $ i 2.000 minuti varrebbero 16 $")
    lo, hi = 8 + 17 / 1.20, 8 + 21 / 1.10
    esito("REGGE-ARR", "due server: 8 € + 17–21 $ al mese", "25–30 €", f"{lo:.1f}–{hi:.1f} € senza IVA sul Windows; "
          f"{8 + 17 * 1.22 / 1.20:.1f}–{8 + 21 * 1.22 / 1.10:.1f} € con IVA al 22%", "cambio 1,10–1,20 $ per €")
    esito("AGGIUNTA", "revisore esterno 150–300 € a 60–150 € l'ora", "—", f"da {150 / 150:.0f} a {300 / 60:.0f} ore",
          "poche ore per rileggere registro, schede e codice e rifare due decisioni")
    esito("REGGE", "9 dicembre 2026 è mercoledì", "mercoledì", ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì",
                                                               "sabato", "domenica"][OGGI.weekday()])
    settimane = (CANCELLO_2 - OGGI).days / 7
    esito("REGGE" if 6 <= settimane <= 8 else "SBAGLIATO", "settimane da oggi al cancello 2 (22/01/2027)", "6–8",
          round(settimane, 1))
    confronta("giorni da oggi al cancello 3 (9/3/2027): piano di 90 giorni", 90, (CANCELLO_3 - OGGI).days, 0, 0)


def simulazioni(ripetizioni=100_000, seme=20261209):
    sezione(f"7 · Controlli con simulazione (seme {seme})")
    rng = random.Random(seme)
    radici = [sqrt(k) for k in range(1, 37)]
    massimi = []
    for _ in range(ripetizioni):
        s, m = 0.0, float("-inf")
        for k in range(36):
            s += rng.gauss(0.0, 1.0)
            z = s / radici[k]
            if z > m:
                m = z
        massimi.append(m)
    massimi.sort()
    q = massimi[int(0.975 * ripetizioni)]
    alfa = sum(1 for x in massimi if x > 2.76) / ripetizioni
    es = sqrt(alfa * (1 - alfa) / ripetizioni)
    esito("REGGE" if abs(q - 2.76) <= 0.03 else "SBAGLIATO", "soglia per 36 letture mensili con quota 2,5% "
          f"({ripetizioni} percorsi)", 2.76, round(q, 3), f"con 2,76 la quota stimata è {alfa:.4f} ± {es:.4f}")
    n, rho, lotti, stime = 1_000_000, 0.05, 5, []
    for lotto in range(1, lotti + 1):  # lotti indipendenti, ciascuno con il proprio seme
        rl, tot, tot2 = random.Random(seme + lotto), 0.0, 0.0
        for _ in range(n):
            x = rl.gauss(0.0, 1.0)
            y = rho * x + sqrt(1 - rho ** 2) * rl.gauss(0.0, 1.0)
            r = y if x > 0 else -y
            tot, tot2 = tot + r, tot2 + r * r
        media = tot / n
        stime.append(media / sqrt(tot2 / n - media ** 2))
    insieme = sum(stime) / lotti
    esito("AGGIUNTA", f"Sharpe per trade della regola del segno con correlazione {rho} ({lotti} lotti da {n} trade)",
          "—", f"simulato {insieme:.4f} ± {1 / sqrt(n * lotti):.4f} (lotti: "
          + ", ".join(f"{s:.4f}" for s in stime) + ")", f"formula {sr_segno(rho):.4f}")
    prove, spente, n6, soglia = 20_000, 0, round(6 * 18.9), 0.5 / sqrt(12 * 18.9)
    for _ in range(prove):
        m = sum(rng.gauss(0.0, 1.0) for _ in range(n6)) / n6
        spente += m + Z_90 / sqrt(n6) < soglia
    esito("AGGIUNTA", f"spegnimento entro 6 mesi sull'oro, idee senza vantaggio ({prove} prove, {n6} trade)", "—",
          f"simulato {spente / prove:.1%}", f"formula {Z.cdf(0.5 * sqrt(0.5) - Z_90):.1%}")


if __name__ == "__main__":
    r_e_sharpe()
    trade_e_anni()
    catena_oro()
    caveau_e_limiti()
    criterio_proposto()
    costi_e_date()
    simulazioni()
    print("\nTotale: " + " · ".join(f"{k} {v}" for k, v in ESITI.items()))
