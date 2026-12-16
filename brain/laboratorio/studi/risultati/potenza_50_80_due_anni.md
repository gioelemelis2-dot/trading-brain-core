# Potenza al 50% o all'80% su due anni · 16/12/2026 · ANALISI di Claude

**Domanda del titolare (16/12/2026, testo integrale):** «Allora, io penso che adesso non è il caso di interpellare il DGS. Quello che mi interessa è che comunque noi rispettiamo la statistica e non proviamo a raggirarla. Quindi io vorrei capire qual è la soluzione migliore in termini di tempo, di probabilità di riuscita se puntare all'80% è meglio di stare sul 50% in termini poi di vantaggio nell'arco di 2 anni.»

**Che cosa non è.** Non è una decisione: le regole restano quelle dei registri finché il titolare non decide. Nessun dato di mercato usato (D-29, D-33): solo formule e simulazioni su esiti inventati.

## Regole usate (registri e codice)

- **Metro D-31:** promozione se il limite inferiore supera +0,20 R. È collaudato su circa 1.000 sedute alla quota 2,5%.
- **Screening D-36 e D-47:** media dello sviluppo > +0,25 R, limite inferiore > 0, potenza stimata della verifica ≥ 50%.
- **Potenza alla media vera +0,25 R** (D-42, D-69; `ipotesi/MODELLO-SCHEDA-H-003.md` §3–4). È un controllo sul disegno della verifica (trade, σ, apertura), non sul risultato dello sviluppo.
- **Finestra della verifica di 1.000 sedute** (D-37). Nel codice: `D_COLLAUDATO = 1000` (`verdetto/verdetto_d31.py:33`); una scheda con un altro numero di sedute è rifiutata (`esecuzione/esegui_verifica.py:197`).
- **Quote D-38:** α_j = 0,05/[j(j+1)], con una variante.

## Ipotesi [IPOTESI]

- σ = 1 R per trade, con prova anche a 1,25 R.
- 0,9 trade a seduta (stima della nota di fattibilità di I-03).
- Sviluppo di 754 sedute, cioè 680 trade. Riserva dell'oro di circa 4.700 sedute, cioè 4.230 trade.
- Idee che arrivano allo screening in due anni: 4, 8 o 12. Le idee sono:
  - vere (vantaggio +0,25 o +0,30 R) con probabilità del 10% o del 20%;
  - deboli (+0,15 R) nel 15% dei casi;
  - senza vantaggio tutte le altre.
- «Ottimismo»: 0 o +0,05 R aggiunti alla sola media dello sviluppo.
- Approssimazione normale, trade indipendenti, una variante per idea. Il bootstrap a blocchi del metro, i veti e i minimi di D-37 non sono simulati.

## Risultati [CALCOLATO]

### 1. Oggi la verifica non arriva al 50%

- Con 900 trade (1.000 sedute × 0,9) la potenza a +0,25 R alla prima apertura è del 32,3% con σ = 1 R e del 22,4% con σ = 1,25 R. Alle aperture 2–4, con σ = 1 R, scende a 18,6%, 12,8% e 9,6%.
- Alla prima apertura, con 900 trade, il 50% richiede σ ≤ 0,765 R e l'80% σ ≤ 0,535 R. Con un trade per seduta (1.000 trade) il 50% richiede σ ≤ 0,807 R (modello della scheda §4, DGS-12).
- **Conseguenza:** con le regole di oggi una strategia tipica (σ fra 1 e 1,25 R, un trade al giorno) non può chiedere la verifica. Nella simulazione il disegno «oggi» non promuove mai.
- **Alzare la soglia d'ingresso all'80% senza allungare la verifica** bloccherebbe ancora più idee: servirebbe σ ≤ 0,54 R.

### 2. Quanto deve durare la verifica

| | σ = 1 R | σ = 1,25 R |
|---|---|---|
| Trade per il 50%, aperture 1–3 | 1.537 · 2.293 · 2.785 | 2.401 · 3.582 · 4.351 |
| Trade per l'80%, aperture 1–3 | 3.140 · 4.188 · 4.844 | 4.906 · 6.544 · 7.569 |
| Verifiche nella riserva dell'oro (4.230 trade), 50% | 2 | 1 |
| Verifiche nella riserva dell'oro, 80% | 1 | 0 |

- Passare dal 50% all'80% moltiplica i trade per 2,04 (alla quota 2,5%).
- Un'idea vera da +0,30 R è promossa con probabilità 97,50% nella verifica da 1.537 trade e 99,99% in quella da 3.140.

### 3. Due anni (100.000 mondi per riga)

Probabilità di promuovere almeno un'idea vera, con σ = 1 R e senza ottimismo, in percentuale:

| Idee, quota di vere | +0,25 R: oggi | 50% | 80% | +0,30 R: oggi | 50% | 80% |
|---|---|---|---|---|---|---|
| 4, 10% | 0 | 9,62 | 14,77 | 0 | 30,84 | 31,79 |
| 8, 10% | 0 | 18,22 | 26,70 | 0 | 52,46 | 52,99 |
| 8, 20% | 0 | 33,18 | 45,69 | 0 | 78,87 | 79,51 |
| 12, 10% | 0 | 25,83 | 36,61 | 0 | 67,01 | 67,69 |

- **σ = 1 R, tutte le 16 righe:**
  - se il vantaggio vero è +0,25 R, l'80% supera il 50% di 5–13 punti;
  - se è +0,30 R, la differenza va da −4 a +1 punto. Con l'ottimismo il 50% vince di poco, perché lascia spazio a una seconda verifica.
- **σ = 1,25 R:** l'80% non ci sta nella riserva dell'oro (0% in tutte le righe); il 50% va dal 9,25% al 75,50%.
- **Promozioni false** (idee da +0,15 R o senza vantaggio): 0,00% in tutte le 96 celle.
- **Costo dell'80%** (σ = 1 R): idee che passano lo screening ma non trovano più riserva. Nella riga 8 idee, 10%, +0,25 R: 5,82% contro lo 0,65% del 50%. Al massimo: 53,67% contro 23,09%.
- **Verifiche attese in due anni:** fra 0,19 e 1,39 per disegno ammesso. Le 4 verifiche su cui si basa D-36 non servono entro due anni.
- **Controlli:**
  - la riga «80%, σ = 1 R, 4 idee, 10%, +0,25 R» calcolata a mano vale 14,82%, contro il 14,77% simulato (errore di simulazione circa 0,11 punti);
  - la simulazione dà la stessa uscita su 3.13.18 e 3.9.25 (prova con 3.000 mondi per riga).

### 4. Tempo della prova in avanti (mesi veri)

Mesi per decidere al confine +0,20 R, con σ = 1 R e mercati indipendenti:

| Vantaggio vero | Mercati | 50% | 80% |
|---|---|---|---|
| +0,25 R | 1 | 81,3 | 166,1 |
| +0,25 R | 4 | 20,3 | 41,5 |
| +0,25 R | 8 | 10,2 | 20,8 |
| +0,30 R | 1 | 20,4 | 41,5 |
| +0,30 R | 4 | 5,1 | 10,4 |
| +0,30 R | 8 | 2,5 | 5,2 |

- **24 mesi:** su un solo mercato (454 trade) la potenza a +0,25 R è 18,5%; con 8 mercati indipendenti è 85,4%. Coerente con la nota di fattibilità di I-03 (18,6% e 85%).
- **Linea a 0 invece che a +0,20 R:** l'80% a +0,25 R arriva in 6,7 mesi su un mercato. Le regole di lettura della prova in avanti si fissano prima di iniziarla (D-69 punto 2).
- **Misura del vantaggio cercato:** +0,25 R a trade con 227 trade l'anno equivale a uno Sharpe annuo di 3,76 (σ = 1 R) o 3,01 (σ = 1,25 R).

## Lettura

- **Sulla riserva l'80% non costa mesi** (i dati storici ci sono già). Conviene quando ci sta: la verifica non è uno spreco, perché in due anni le idee che passano lo screening sono poche.
- **Il tempo vero si gioca nella prova in avanti:** lì l'80% costa il doppio dei trade. Le leve sono il numero di mercati e la grandezza del vantaggio: a +0,30 R basta un quarto dei trade che a +0,25 R.
- **Le promozioni false le tiene basse il metro** (confine e quote), non la soglia di potenza. 50 o 80 decide quante idee vere si perdono, non quante false passano.

## Proposta di Claude (da decidere dal titolare)

1. **Dimensionare la verifica prima dell'apertura** per l'80% a +0,25 R, con la σ dello sviluppo. Se non ci sta nella riserva, per il 50%. Se non ci sta neanche quella, niente verifica (come oggi).
2. **Che cosa richiede:**
   - cambiare D-37 e il controllo su `D_COLLAUDATO`;
   - tarare il metro su finestre più lunghe (D-31 è collaudato su circa 1.000 sedute), dentro la taratura completa già prevista;
   - far calcolare la potenza alla macchina (piano dopo D-56, fase 2, punto 4).

   Vale dalla prima scheda H-003 e non tocca il congelamento in corso.
3. **Dopo una verifica lunga la riserva dell'oro è quasi finita.** Per le idee successive servono un'altra riserva sigillata (un altro mercato) o i dati nuovi.

## Letture scartate ed errori

- **Prima bozza** (non mostrata al titolare): «oggi» con 1.537 trade per verifica. Era sbagliata: la finestra è di 1.000 sedute (D-37). L'errore è emerso rileggendo i registri, prima di rispondere.
- **Seconda lettura** (non usata per le conclusioni): soglia di potenza calcolata sulla media dello sviluppo. I registri la pianificano a +0,25 R (D-69; modello della scheda §3).
- **Errore nel messaggio al titolare del 16/12:** la tabella dava 384 trade per il 50% a +0,30 R. Sono 385: con 384 la potenza è 49,985%. Era un arrotondamento per difetto.

## Limiti

- Approssimazione normale e trade indipendenti: il metro vero è un bootstrap a blocchi, e i numeri esatti cambiano un poco.
- Le probabilità a priori, il numero di idee e la quota di idee deboli sono ipotesi. La simulazione serve a confrontare i disegni, non a prevedere.
- Non simulati: veti, minimi di D-37, varianti multiple, costi diversi fra sviluppo e riserva, cambi di regime.
- Le sedute della riserva (circa 4.700) e gli 0,9 trade a seduta sono stime.

## Script e uscite

Impronte SHA-256 dei file come sono girati (copie integrali qui sotto):
- `regole_vere_2.py`: `bb5e52f6d0af7a63fb66ed1a6e9430ffe0b18cd6e887076cad5d85c9b351b56e`
- `regole_vere_2_out.txt`: `60c0c6cbb91edb0f32354688d529193b8c93983770469c71b1e364bd801ceeac`
- `tempi_prova_in_avanti.py`: `5c08d43b0b85c104df45bc290ef3e8fd0ff67e5cbf4c84d5b7c248ac32aba3b0`
- `tempi_prova_in_avanti_out.txt`: `21ba3ab488f460b6dd21e897dba0bc41accd42c9c10ab851afc673734b0e2bd8`

Comandi: `python3 -I -B regole_vere_2.py 100000` e `python3 -I -B tempi_prova_in_avanti.py`.

### regole_vere_2.py

```python
"""Seconda versione, con la lettura dei registri: la potenza si pianifica alla media vera +0,25 R (D-69; modello della
scheda H-003 §3-4), non sulla media misurata sullo sviluppo. Quindi la soglia di potenza e' un controllo sul DISEGNO
della verifica (trade, sigma, apertura j), non sull'idea.

Disegni confrontati:
- oggi: verifica di 1.000 sedute (D-37) = 900 trade; ammessa solo se la potenza a +0,25 R e' >= 50% (D-36);
- V50: verifica lunga quanto serve per il 50% a +0,25 R all'apertura j (cambia D-37);
- V80: verifica lunga quanto serve per l'80% a +0,25 R all'apertura j (cambia D-37).
Riserva dell'oro: circa 4.700 sedute x 0,9 trade = 4.230 trade. Screening sullo sviluppo (680 trade): media > +0,25 R e
limite inferiore > 0. Promozione: limite inferiore > +0,20 R alla quota alfa_j = 0,05/[j(j+1)] (D-38, m = 1).
Idee: vere (mu_vera) con probabilita' p, deboli (+0,15 R) 15%, nulle (0) le altre; ottimismo = errore sistematico
aggiunto alla sola media dello sviluppo. Approssimazione normale, nessun dato vero."""
import math
import random
import sys
from statistics import NormalDist

N = NormalDist()
CONFINE, RISERVA, N_SVIL = 0.20, 4230, 680


def z(alfa):
    return N.inv_cdf(1.0 - alfa)


def alfa(j):
    return 0.05 / (j * (j + 1))


def potenza(mu, sigma, n, j):
    return N.cdf((mu - CONFINE) * math.sqrt(n) / sigma - z(alfa(j)))


def trade_per(pot, sigma, j):
    n = math.ceil(((z(alfa(j)) + N.inv_cdf(pot)) * sigma / (0.25 - CONFINE)) ** 2)
    while potenza(0.25, sigma, n, j) < pot:
        n += 1
    return n


def finestra(disegno, sigma, j):
    """Trade della verifica j-esima, oppure None se il disegno non ammette la verifica."""
    if disegno == "oggi":
        return 900 if potenza(0.25, sigma, 900, j) >= 0.50 else None
    return trade_per(0.50 if disegno == "V50" else 0.80, sigma, j)


def due_anni(rng, k, p, mu_vera, bias, sigma, disegno):
    usati, j, vere, false_, verif, senza_riserva = 0, 0, 0, 0, 0, 0
    for _ in range(k):
        u = rng.random()
        mu = mu_vera if u < p else (0.15 if u < p + 0.15 else 0.0)
        m = rng.gauss(mu + bias, sigma / math.sqrt(N_SVIL))
        if not (m > 0.25 and m - 1.959964 * sigma / math.sqrt(N_SVIL) > 0):
            continue
        n = finestra(disegno, sigma, j + 1)
        if n is None or usati + n > RISERVA:
            senza_riserva += 1
            continue
        j += 1; usati += n; verif += 1
        if rng.gauss(mu, sigma / math.sqrt(n)) - z(alfa(j)) * sigma / math.sqrt(n) > CONFINE:
            if mu >= 0.25:
                vere += 1
            else:
                false_ += 1
    return vere, false_, verif, senza_riserva


if __name__ == "__main__":
    for sigma in (1.0, 1.25):
        print(f"sigma {sigma}: oggi (900 trade) potenza a +0,25 R per j = 1..4:",
              [f"{potenza(0.25, sigma, 900, j):.1%}" for j in (1, 2, 3, 4)],
              "| trade per il 50%:", [trade_per(0.5, sigma, j) for j in (1, 2, 3)],
              "| per l'80%:", [trade_per(0.8, sigma, j) for j in (1, 2, 3)])
    print("sigma massima ammessa oggi (900 trade, 50% a +0,25 R, j = 1):", round(0.05 * 30 / z(0.025), 4))
    mondi = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000
    rng = random.Random(20261216)
    for sigma in (1.0, 1.25):
        for bias in (0.0, 0.05):
            for mu_vera in (0.25, 0.30):
                for k, p in ((4, 0.10), (8, 0.10), (8, 0.20), (12, 0.10)):
                    out = []
                    for d in ("oggi", "V50", "V80"):
                        r = [due_anni(rng, k, p, mu_vera, bias, sigma, d) for _ in range(mondi)]
                        out.append(f"{d}: {sum(x[0] >= 1 for x in r) / mondi:6.2%} falsa {sum(x[1] >= 1 for x in r) / mondi:5.2%} "
                                   f"verif {sum(x[2] for x in r) / mondi:4.2f} senza riserva {sum(x[3] >= 1 for x in r) / mondi:6.2%}")
                    print(f"sigma {sigma:4.2f} ott {bias:.2f} vera {mu_vera:.2f} idee {k:2d} p {p:.0%} | " + " | ".join(out))
```

### regole_vere_2_out.txt

```text
sigma 1.0: oggi (900 trade) potenza a +0,25 R per j = 1..4: ['32.3%', '18.6%', '12.8%', '9.6%'] | trade per il 50%: [1537, 2293, 2785] | per l'80%: [3140, 4188, 4844]
sigma 1.25: oggi (900 trade) potenza a +0,25 R per j = 1..4: ['22.4%', '11.6%', '7.5%', '5.4%'] | trade per il 50%: [2401, 3582, 4351] | per l'80%: [4906, 6544, 7569]
sigma massima ammessa oggi (900 trade, 50% a +0,25 R, j = 1): 0.7653
sigma 1.00 ott 0.00 vera 0.25 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 18.77% | V50:  9.62% falsa 0.00% verif 0.20 senza riserva  0.04% | V80: 14.77% falsa 0.00% verif 0.19 senza riserva  1.42%
sigma 1.00 ott 0.00 vera 0.25 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 33.87% | V50: 18.22% falsa 0.00% verif 0.40 senza riserva  0.65% | V80: 26.70% falsa 0.00% verif 0.34 senza riserva  5.82%
sigma 1.00 ott 0.00 vera 0.25 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 57.09% | V50: 33.18% falsa 0.00% verif 0.76 senza riserva  3.92% | V80: 45.69% falsa 0.00% verif 0.57 senza riserva 18.90%
sigma 1.00 ott 0.00 vera 0.25 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 46.71% | V50: 25.83% falsa 0.00% verif 0.58 senza riserva  2.06% | V80: 36.61% falsa 0.00% verif 0.46 senza riserva 12.16%
sigma 1.00 ott 0.00 vera 0.30 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 31.66% | V50: 30.84% falsa 0.00% verif 0.36 senza riserva  0.26% | V80: 31.79% falsa 0.00% verif 0.32 senza riserva  4.34%
sigma 1.00 ott 0.00 vera 0.30 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 53.36% | V50: 52.46% falsa 0.00% verif 0.70 senza riserva  3.03% | V80: 52.99% falsa 0.00% verif 0.53 senza riserva 16.15%
sigma 1.00 ott 0.00 vera 0.30 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 80.09% | V50: 78.87% falsa 0.00% verif 1.24 senza riserva 16.47% | V80: 79.51% falsa 0.00% verif 0.80 senza riserva 43.96%
sigma 1.00 ott 0.00 vera 0.30 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 67.99% | V50: 67.01% falsa 0.00% verif 0.98 senza riserva  8.90% | V80: 67.69% falsa 0.00% verif 0.68 senza riserva 29.89%
sigma 1.00 ott 0.05 vera 0.25 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 35.59% | V50: 16.97% falsa 0.00% verif 0.42 senza riserva  0.45% | V80: 24.80% falsa 0.00% verif 0.36 senza riserva  5.62%
sigma 1.00 ott 0.05 vera 0.25 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 58.65% | V50: 30.17% falsa 0.00% verif 0.79 senza riserva  4.29% | V80: 40.47% falsa 0.00% verif 0.59 senza riserva 20.12%
sigma 1.00 ott 0.05 vera 0.25 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 82.54% | V50: 50.06% falsa 0.00% verif 1.30 senza riserva 19.16% | V80: 60.91% falsa 0.00% verif 0.82 senza riserva 48.03%
sigma 1.00 ott 0.05 vera 0.25 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 73.47% | V50: 40.68% falsa 0.00% verif 1.10 senza riserva 12.36% | V80: 50.61% falsa 0.00% verif 0.74 senza riserva 36.31%
sigma 1.00 ott 0.05 vera 0.30 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 38.17% | V50: 33.52% falsa 0.00% verif 0.45 senza riserva  0.55% | V80: 33.82% falsa 0.00% verif 0.39 senza riserva  6.78%
sigma 1.00 ott 0.05 vera 0.30 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 62.07% | V50: 55.96% falsa 0.00% verif 0.85 senza riserva  5.37% | V80: 54.22% falsa 0.00% verif 0.62 senza riserva 22.97%
sigma 1.00 ott 0.05 vera 0.30 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 85.47% | V50: 81.96% falsa 0.00% verif 1.39 senza riserva 23.09% | V80: 79.56% falsa 0.00% verif 0.85 senza riserva 53.67%
sigma 1.00 ott 0.05 vera 0.30 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 76.67% | V50: 70.52% falsa 0.00% verif 1.17 senza riserva 14.81% | V80: 66.72% falsa 0.00% verif 0.76 senza riserva 40.35%
sigma 1.25 ott 0.00 vera 0.25 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 19.46% | V50:  9.25% falsa 0.00% verif 0.20 senza riserva  1.61% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 19.51%
sigma 1.25 ott 0.00 vera 0.25 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 35.45% | V50: 16.83% falsa 0.00% verif 0.35 senza riserva  6.39% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 35.06%
sigma 1.25 ott 0.00 vera 0.25 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 58.05% | V50: 28.36% falsa 0.00% verif 0.58 senza riserva 19.63% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 57.81%
sigma 1.25 ott 0.00 vera 0.25 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 47.93% | V50: 22.56% falsa 0.00% verif 0.48 senza riserva 13.02% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 47.88%
sigma 1.25 ott 0.00 vera 0.30 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 31.01% | V50: 29.05% falsa 0.00% verif 0.31 senza riserva  4.12% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 30.88%
sigma 1.25 ott 0.00 vera 0.30 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 52.32% | V50: 49.53% falsa 0.00% verif 0.52 senza riserva 15.45% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 52.13%
sigma 1.25 ott 0.00 vera 0.30 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 78.21% | V50: 75.10% falsa 0.00% verif 0.78 senza riserva 41.52% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 78.13%
sigma 1.25 ott 0.00 vera 0.30 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 66.92% | V50: 63.29% falsa 0.00% verif 0.67 senza riserva 28.49% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 66.84%
sigma 1.25 ott 0.05 vera 0.25 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 36.64% | V50: 14.39% falsa 0.00% verif 0.37 senza riserva  6.06% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 36.52%
sigma 1.25 ott 0.05 vera 0.25 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 59.70% | V50: 23.46% falsa 0.00% verif 0.60 senza riserva 21.04% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 59.64%
sigma 1.25 ott 0.05 vera 0.25 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 81.97% | V50: 36.10% falsa 0.00% verif 0.82 senza riserva 47.34% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 81.99%
sigma 1.25 ott 0.05 vera 0.25 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 74.66% | V50: 29.61% falsa 0.00% verif 0.74 senza riserva 37.36% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 74.27%
sigma 1.25 ott 0.05 vera 0.30 idee  4 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 40.11% | V50: 31.98% falsa 0.00% verif 0.40 senza riserva  7.42% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 40.30%
sigma 1.25 ott 0.05 vera 0.30 idee  8 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 64.12% | V50: 51.14% falsa 0.00% verif 0.64 senza riserva 25.11% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 64.24%
sigma 1.25 ott 0.05 vera 0.30 idee  8 p 20% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 85.88% | V50: 75.50% falsa 0.00% verif 0.86 senza riserva 54.75% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 86.25%
sigma 1.25 ott 0.05 vera 0.30 idee 12 p 10% | oggi:  0.00% falsa 0.00% verif 0.00 senza riserva 78.62% | V50: 62.30% falsa 0.00% verif 0.78 senza riserva 43.31% | V80:  0.00% falsa 0.00% verif 0.00 senza riserva 78.49%
```

### tempi_prova_in_avanti.py

```python
"""Mesi di prova in avanti per decidere al 50% o all'80% (approssimazione normale, alfa 2,5% a una coda).
0,9 trade a seduta, 252 sedute l'anno, mercati indipendenti."""
import math
from statistics import NormalDist
N = NormalDist()
z = lambda a: N.inv_cdf(1 - a)
def n(mu, linea, sigma, pot, alfa=0.025):
    return math.ceil(((z(alfa) + N.inv_cdf(pot)) * sigma / (mu - linea)) ** 2)
anno = 0.9 * 252
print("rapporto trade 80%/50% (alfa 2,5%):", round(((z(0.025) + N.inv_cdf(0.8)) / z(0.025)) ** 2, 3))
for sigma in (1.0, 1.25):
    for mu in (0.25, 0.30):
        for linea in (0.20, 0.0):
            r = []
            for mercati in (1, 4, 8):
                r.append(f"{mercati} mercati: 50% {n(mu, linea, sigma, .5) / (anno * mercati) * 12:6.1f} mesi, 80% {n(mu, linea, sigma, .8) / (anno * mercati) * 12:6.1f} mesi")
            print(f"sigma {sigma} vantaggio {mu} linea {linea}: trade {n(mu, linea, sigma, .5)}/{n(mu, linea, sigma, .8)} | " + " | ".join(r))
for mercati in (1, 8):
    nn = anno * 2 * mercati
    print(mercati, "mercati, 24 mesi:", round(nn), "trade; potenza a +0,25 (sigma 1):", f"{N.cdf(0.05 * math.sqrt(nn) - z(0.025)):.1%}")
print("potenza 1.537 trade a +0,30:", f"{N.cdf(0.10 * math.sqrt(1537) - z(0.025)):.2%}", "| 3.140 trade a +0,30:", f"{N.cdf(0.10 * math.sqrt(3140) - z(0.025)):.4%}")
print("sigma massima con 900 trade per l'80%:", round(0.05 * 30 / (z(0.025) + N.inv_cdf(0.8)), 4))
print("trade minimi per il 50% a +0,30 R (sigma 1):", n(0.30, 0.20, 1.0, .5), "| potenza con 384:", f"{N.cdf(0.10 * math.sqrt(384) - z(0.025)):.4%}")
print("sharpe annuo di +0,25 R a trade, 227 trade l'anno:", round(0.25 * math.sqrt(anno), 2), "(sigma 1);", round(0.25 / 1.25 * math.sqrt(anno), 2), "(sigma 1,25)")
```

### tempi_prova_in_avanti_out.txt

```text
rapporto trade 80%/50% (alfa 2,5%): 2.043
sigma 1.0 vantaggio 0.25 linea 0.2: trade 1537/3140 | 1 mercati: 50%   81.3 mesi, 80%  166.1 mesi | 4 mercati: 50%   20.3 mesi, 80%   41.5 mesi | 8 mercati: 50%   10.2 mesi, 80%   20.8 mesi
sigma 1.0 vantaggio 0.25 linea 0.0: trade 62/126 | 1 mercati: 50%    3.3 mesi, 80%    6.7 mesi | 4 mercati: 50%    0.8 mesi, 80%    1.7 mesi | 8 mercati: 50%    0.4 mesi, 80%    0.8 mesi
sigma 1.0 vantaggio 0.3 linea 0.2: trade 385/785 | 1 mercati: 50%   20.4 mesi, 80%   41.5 mesi | 4 mercati: 50%    5.1 mesi, 80%   10.4 mesi | 8 mercati: 50%    2.5 mesi, 80%    5.2 mesi
sigma 1.0 vantaggio 0.3 linea 0.0: trade 43/88 | 1 mercati: 50%    2.3 mesi, 80%    4.7 mesi | 4 mercati: 50%    0.6 mesi, 80%    1.2 mesi | 8 mercati: 50%    0.3 mesi, 80%    0.6 mesi
sigma 1.25 vantaggio 0.25 linea 0.2: trade 2401/4906 | 1 mercati: 50%  127.0 mesi, 80%  259.6 mesi | 4 mercati: 50%   31.8 mesi, 80%   64.9 mesi | 8 mercati: 50%   15.9 mesi, 80%   32.4 mesi
sigma 1.25 vantaggio 0.25 linea 0.0: trade 97/197 | 1 mercati: 50%    5.1 mesi, 80%   10.4 mesi | 4 mercati: 50%    1.3 mesi, 80%    2.6 mesi | 8 mercati: 50%    0.6 mesi, 80%    1.3 mesi
sigma 1.25 vantaggio 0.3 linea 0.2: trade 601/1227 | 1 mercati: 50%   31.8 mesi, 80%   64.9 mesi | 4 mercati: 50%    7.9 mesi, 80%   16.2 mesi | 8 mercati: 50%    4.0 mesi, 80%    8.1 mesi
sigma 1.25 vantaggio 0.3 linea 0.0: trade 67/137 | 1 mercati: 50%    3.5 mesi, 80%    7.2 mesi | 4 mercati: 50%    0.9 mesi, 80%    1.8 mesi | 8 mercati: 50%    0.4 mesi, 80%    0.9 mesi
1 mercati, 24 mesi: 454 trade; potenza a +0,25 (sigma 1): 18.5%
8 mercati, 24 mesi: 3629 trade; potenza a +0,25 (sigma 1): 85.4%
potenza 1.537 trade a +0,30: 97.50% | 3.140 trade a +0,30: 99.9866%
sigma massima con 900 trade per l'80%: 0.5354
trade minimi per il 50% a +0,30 R (sigma 1): 385 | potenza con 384: 49.9852%
sharpe annuo di +0,25 R a trade, 227 trade l'anno: 3.76 (sigma 1); 3.01 (sigma 1,25)
```
