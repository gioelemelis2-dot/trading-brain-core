# Disegni sperimentali della psicometria applicati alle nostre prove · 16/12/2026 · ANALISI di Claude

**Domanda del titolare (16/12/2026, testo integrale):** «intendo i disegno tra i soggetti etc.». Precisa la domanda precedente sugli «strumenti psicometrici» che fanno risparmiare tempo (`come_si_valida_sul_futuro.md`).

**Che cosa non è.** Non è una decisione. Nessun dato di mercato usato (D-29, D-33). Le ipotesi su scarti d'esecuzione, correlazioni e dispersione delle varianti sono [IPOTESI], da misurare.

## Corrispondenze fra il disegno sperimentale e il progetto

| Strumento della metodologia | Che cosa è da noi | Stato nel progetto |
|---|---|---|
| Potenza e dimensione dell'effetto (d di Cohen) | d = (media vera − 0,20) / σ = 0,05 per +0,25 R | usata (`laboratorio/prova_futuro/disegno.py`, v2.78), senza il nome d |
| Test a un campione contro un valore minimo d'interesse | promozione se L > +0,20 R (D-31) | è la domanda principale |
| Effetto del disegno a grappoli (Kish) | mercati effettivi k/(1+(k−1)ρ): è la stessa formula | usato (`laboratorio/prova_futuro/leve_tempo.py`) |
| Entro i soggetti (appaiato) per confrontare metodi | stessi dati per due metodi statistici | usato nel pilota IA-02 (`laboratorio/studi/pilota_ia02.py`, DGS-06) |
| Valutatori indipendenti in cieco | assegnazione cieca della famiglia di un'idea | prevista (procedura in DGS-30); per I-03 non ancora fatta |
| Gruppo placebo | ingressi casuali con la stessa struttura dei trade | previsto (progetto generale, regola 6) e chiesto da Gemini; nessun codice lo esegue |
| Entro i soggetti per demo contro simulazione | stesso segnale, esecuzione vera contro simulata | il registro di ogni ordine con il suo segnale è deciso (D-66, protezione 5); l'analisi appaiata non è scritta |
| Entro i soggetti per varianti e modifiche | due versioni sugli stessi segnali | non scritto |
| ANCOVA (covariata) | variabile di controllo con media nota | calcolata in `leve_tempo.py`, non adottata |
| Attendibilità (metà contro metà, Spearman-Brown) | stabilità della classifica delle varianti sullo sviluppo | assente; vicina al PBO, finora solo nominato |
| Fattoriale con effetti principali; modello misto | media delle varianti e stime ristrette fra mercati (d6 di Claude in chat) | proposta, mai valutata |

## Risultati [CALCOLATO]

### A. La nostra dimensione dell'effetto

- **Contro il confine +0,20 R, a +0,25 R con σ = 1 R:** d = 0,05. Servono 1.537 trade per il 50% e 3.140 per l'80%. Con σ = 1,25 R, d = 0,04: 2.401 e 4.906.
- **Se il confine fosse 0:** d = 0,25, e bastano 126 trade per l'80%.
- **In psicologia un effetto «piccolo» è d = 0,2:** 197 soggetti con un campione o con il disegno appaiato; 393 per gruppo tra i soggetti.

Il nostro effetto, misurato contro il confine, è un quarto di un effetto «piccolo». Per questo servono migliaia di trade.

### B. Due varianti che differiscono di 0,05 R

- **Tra i soggetti, con trade diversi:** 6.280 trade per variante.
- **Entro i soggetti, sugli stessi segnali:** le coppie necessarie dipendono dalla correlazione:

| Correlazione | Coppie necessarie |
|---|---|
| 0,5 | 3.140 |
| 0,8 | 1.256 |
| 0,9 | 628 |
| 0,95 | 314 |
| 0,99 | 63 |

**Simulazione, 628 coppie a correlazione 0,9, 8.000 ripetizioni:**
- l'analisi appaiata dà il 5,26% di allarmi falsi e il 79,55% di potenza;
- gli stessi dati analizzati come due gruppi separati danno lo 0,00% e lo 0,06%.

È l'errore classico di analizzare un disegno entro i soggetti con un test tra i soggetti.

### C. Demo contro simulazione dello stesso segnale, 100 trade

**Scarto d'esecuzione minimo rilevabile all'80%:**
- **media della demo contro la media attesa:** 0,280 R. Per scoprire 0,05 R servono 3.140 trade.
- **appaiato, segnale per segnale:** dipende da σ della differenza.

| σ della differenza | Scarto minimo con 100 trade | Trade per scoprire 0,05 R |
|---|---|---|
| 0,05 R | 0,014 R | 8 |
| 0,1 R | 0,028 R | 32 |
| 0,2 R | 0,056 R | 126 |
| 0,3 R | 0,084 R | 283 |

**Simulazione con code grasse**, 20.000 ripetizioni. Il 98% degli scarti è piccolo (σ 0,05 R); il 2% sono salti di ±1,5 R, per esempio uno stop preso in demo ma non in simulazione.

| Scarto vero | Appaiato | Media della demo contro l'atteso |
|---|---|---|
| 0 (allarmi falsi) | 2,00% | 5,16% |
| 0,05 R | 71,12% | 8,04% |
| 0,10 R | 97,91% | 16,55% |

### D. Covariata con media nota (ANCOVA)

- **Trade necessari:** ×0,99 a correlazione 0,1; ×0,91 a 0,3; ×0,75 a 0,5; ×0,51 a 0,7.
- **Una strategia lunga o corta che indovina il 55% delle direzioni** ha correlazione +0,001 col movimento del mercato e +0,066 con la sua ampiezza.

Le covariate ovvie non servono. Una utile va trovata e misurata sullo sviluppo.

### E. Scegliere la migliore fra 9 varianti (1.000 trade, 20.000 ripetizioni)

| Dispersione vera fra varianti | Correlazione | Attendibilità | Migliore vera scelta | Vantaggio sulla media: visto / vero |
|---|---|---|---|---|
| 0,02 R | 0 | 0,29 | 32,9% | +0,056 / +0,016 R |
| 0,02 R | 0,9 | 0,80 | 64,5% | +0,033 / +0,027 R |
| 0,05 R | 0 | 0,71 | 57,9% | +0,088 / +0,063 R |
| 0,05 R | 0,9 | 0,96 | 84,4% | +0,076 / +0,073 R |

A caso si sceglierebbe la migliore nell'11,1% dei casi. Spearman-Brown: un'attendibilità di 0,4 su metà dei dati vale 0,57 sui dati interi.

## Lettura

1. **Sulla domanda principale il disegno non accorcia i tempi.** «La strategia supera +0,20 R?» è un test a un campione contro un valore fisso, senza gruppo di controllo. Contano solo d, il numero di mercati (effetto del disegno) e le letture già previste.
2. **Il disegno entro i soggetti fa risparmiare molto dove c'è un confronto:**
   - nella demo, l'aderenza dell'esecuzione misurata segnale per segnale scopre con 100 trade scarti 3–20 volte più piccoli;
   - per varianti e modifiche, a correlazione 0,9, servono 10 volte meno trade.

   L'analisi deve essere appaiata.
3. **L'attendibilità della classifica dice se vale la pena scegliere fra varianti.** Si misura sullo sviluppo con due metà dei dati. Se è bassa, la scelta è quasi a caso e il vantaggio visto è gonfiato, come nella riga 1 della tabella E: 3,5 volte. Conviene mediare (d6).

## Proposta di Claude (da decidere dal titolare)

1. **Demo:** criterio di aderenza dell'esecuzione segnale per segnale, appaiato, da scrivere con i criteri dei «risultati favorevoli» (piano, fase 4).
2. **Varianti e modifiche:** confronti sempre sugli stessi segnali e analisi appaiata.
3. **Sviluppo:** attendibilità a metà contro metà prima di scegliere fra varianti.
4. **Placebo con ingressi casuali,** già previsto dalla regola 6 del progetto generale, sugli stessi giorni.

## Limiti

- Approssimazione normale; σ = 1 R; scarti d'esecuzione e correlazioni ipotetici.
- Il test appaiato con code grasse è prudente: 2,00% di allarmi falsi contro il 5% nominale.
- La tabella E assume varianti con vantaggi veri indipendenti e normali.

## Script e uscite

Impronte SHA-256:
- `disegni_sperimentali.py`: `38707635aaaaf9f55a90a72df22650222687669c73c4220d43e84cdcbd1f2889`
- `disegni_sperimentali_out.txt`: `9c095714f1364a08ee14417c57cae486322f5fef0c9fe20f89a3d216fe6aa744`

Comando, dalla cartella dello script: `python3 -I -B disegni_sperimentali.py`. Uscita identica su 3.13.18 e 3.9.25.

### disegni_sperimentali.py

```python
"""Disegni sperimentali della psicometria applicati alle prove del progetto: dove fanno risparmiare tempo e dove no.
16/12/2026 · ANALISI di Claude. Solo formule e simulazioni a seme fisso; nessun dato di mercato (D-29, D-33).
Approssimazione normale, alfa 5% a due code (2,5% per coda), potenza 80% salvo dove detto. sigma = 1 R per trade.
Uso: python3 -I -B disegni_sperimentali.py"""
import math
import random
from statistics import NormalDist

N = NormalDist()
ZA, ZB = N.inv_cdf(0.975), N.inv_cdf(0.80)
K = (ZA + ZB) ** 2
rng = random.Random(20261216)


def media(x):
    return math.fsum(x) / len(x)


def ds(x):
    m = media(x)
    return math.sqrt(math.fsum((v - m) ** 2 for v in x) / (len(x) - 1))


def n_uno(d, potenza=0.80):
    return math.ceil(((ZA + N.inv_cdf(potenza)) / d) ** 2)


print("=== A · Dimensione dell'effetto (d di Cohen) e unita' necessarie ===")
for mu, sigma, linea in ((0.25, 1.0, 0.20), (0.25, 1.25, 0.20), (0.25, 1.0, 0.0)):
    d = (mu - linea) / sigma
    print(f"noi: media vera {mu:+.2f} R, sigma {sigma} R, confine {linea:+.2f} R -> d = {d:.3f}: "
          f"{n_uno(d, 0.5)} trade per il 50%, {n_uno(d)} per l'80%")
for d, nome in ((0.2, "piccolo"), (0.5, "medio"), (0.8, "grande")):
    print(f"psicologia, effetto {nome} d = {d}: un campione o appaiato {n_uno(d)}; tra i soggetti {math.ceil(2 * K / d ** 2)} per gruppo")

print("\n=== B · Due varianti che differiscono di 0,05 R: tra i soggetti contro entro i soggetti ===")
DELTA = 0.05
print(f"tra i soggetti (trade diversi): {math.ceil(2 * K / DELTA ** 2)} trade per variante")
for rho in (0.0, 0.5, 0.8, 0.9, 0.95, 0.99):
    print(f"entro i soggetti (stessi segnali), correlazione {rho}: {math.ceil(2 * (1 - rho) * K / DELTA ** 2)} coppie")
RHO, NB, REP_B = 0.9, math.ceil(2 * 0.1 * K / DELTA ** 2), 8000
for delta in (0.0, DELTA):
    ap = ind = 0
    for _ in range(REP_B):
        x, y = [], []
        for _ in range(NB):
            c = rng.gauss(0.0, math.sqrt(RHO))
            x.append(0.25 + delta + c + rng.gauss(0.0, math.sqrt(1 - RHO)))
            y.append(0.25 + c + rng.gauss(0.0, math.sqrt(1 - RHO)))
        dd = [a - b for a, b in zip(x, y)]
        ap += abs(media(dd) / (ds(dd) / math.sqrt(NB))) > ZA
        ind += abs((media(x) - media(y)) / math.sqrt(ds(x) ** 2 / NB + ds(y) ** 2 / NB)) > ZA
    print(f"simulazione, {NB} coppie a correlazione {RHO}, differenza vera {delta}: analisi appaiata {ap / REP_B:.2%}, "
          f"stessi dati analizzati come gruppi separati {ind / REP_B:.2%}")

print("\n=== C · Demo contro simulazione dello stesso segnale (aderenza dell'esecuzione), 100 trade ===")
n = 100
print(f"media della demo contro la media attesa (sigma 1 R): scarto minimo rilevabile all'80% {math.sqrt(K / n):.3f} R; "
      f"per scoprire 0,05 R servono {math.ceil(K / 0.05 ** 2)} trade")
for sd in (0.05, 0.10, 0.20, 0.30):
    print(f"appaiato segnale per segnale, sigma della differenza {sd} R: scarto minimo {sd * math.sqrt(K / n):.3f} R; "
          f"per scoprire 0,05 R servono {math.ceil(K * sd ** 2 / 0.05 ** 2)} trade")
SALTO, P_SALTO, REP_C = 1.5, 0.02, 20000
print(f"simulazione con code grasse: 98% scarti piccoli (sigma 0,05 R), {P_SALTO:.0%} salti di +/-{SALTO} R "
      f"(sigma della differenza {math.sqrt((1 - P_SALTO) * 0.05 ** 2 + P_SALTO * SALTO ** 2):.3f} R)")
for delta in (0.0, 0.05, 0.10):
    ap = ing = 0
    for _ in range(REP_C):
        dd = [(-delta + (SALTO if rng.random() < 0.5 else -SALTO)) if rng.random() < P_SALTO else (-delta + rng.gauss(0.0, 0.05))
              for _ in range(n)]
        demo = [rng.gauss(0.25, 1.0) + v for v in dd]
        ap += abs(media(dd) / (ds(dd) / math.sqrt(n))) > ZA
        ing += abs((media(demo) - 0.25) / (ds(demo) / math.sqrt(n))) > ZA
    print(f"scarto vero {delta:.2f} R: appaiato {ap / REP_C:.2%} | media della demo contro l'atteso {ing / REP_C:.2%}")

print("\n=== D · Covariata con media nota (ANCOVA, variabile di controllo) ===")
for rho in (0.1, 0.3, 0.5, 0.7):
    print(f"correlazione {rho}: trade necessari x{1 - rho ** 2:.2f}")
xs, ms, assoluti = [], [], []
for _ in range(200000):
    m = rng.gauss(0.0, 1.0)
    giusta = rng.random() < 0.55
    s = (1 if m >= 0 else -1) * (1 if giusta else -1)
    xs.append(s * m)
    ms.append(m)
    assoluti.append(abs(m))


def corr(a, b):
    ma, mb = media(a), media(b)
    num = math.fsum((u - ma) * (v - mb) for u, v in zip(a, b))
    return num / math.sqrt(math.fsum((u - ma) ** 2 for u in a) * math.fsum((v - mb) ** 2 for v in b))


print(f"strategia lunga o corta che indovina il 55% delle direzioni: correlazione col movimento del mercato {corr(xs, ms):+.3f}, "
      f"con la sua ampiezza {corr(xs, assoluti):+.3f}")

print("\n=== E · Scegliere la migliore fra 9 varianti: attendibilita' della classifica e maledizione del vincitore ===")
REP_E = 20000
for nn, tau, rho in ((1000, 0.02, 0.0), (1000, 0.02, 0.9), (1000, 0.05, 0.0), (1000, 0.05, 0.9)):
    err = math.sqrt((1 - rho) / nn)
    giusta, vero, visto = 0, 0.0, 0.0
    for _ in range(REP_E):
        vere = [rng.gauss(0.0, tau) for _ in range(9)]
        viste = [v + rng.gauss(0.0, err) for v in vere]
        i = max(range(9), key=lambda j: viste[j])
        giusta += vere[i] == max(vere)
        vero += vere[i] - media(vere)
        visto += viste[i] - media(viste)
    print(f"{nn} trade, dispersione vera {tau} R, correlazione {rho}: attendibilita' {tau ** 2 / (tau ** 2 + err ** 2):.2f}; "
          f"migliore vera scelta {giusta / REP_E:.1%}; vantaggio sulla media visto {visto / REP_E:+.3f} R, vero {vero / REP_E:+.3f} R")
print("Spearman-Brown: attendibilita' di una meta' r -> dati interi 2r/(1+r); "
      + ", ".join(f"r {r} -> {2 * r / (1 + r):.2f}" for r in (0.2, 0.4, 0.6)))
```

### disegni_sperimentali_out.txt

```text
=== A · Dimensione dell'effetto (d di Cohen) e unita' necessarie ===
noi: media vera +0.25 R, sigma 1.0 R, confine +0.20 R -> d = 0.050: 1537 trade per il 50%, 3140 per l'80%
noi: media vera +0.25 R, sigma 1.25 R, confine +0.20 R -> d = 0.040: 2401 trade per il 50%, 4906 per l'80%
noi: media vera +0.25 R, sigma 1.0 R, confine +0.00 R -> d = 0.250: 62 trade per il 50%, 126 per l'80%
psicologia, effetto piccolo d = 0.2: un campione o appaiato 197; tra i soggetti 393 per gruppo
psicologia, effetto medio d = 0.5: un campione o appaiato 32; tra i soggetti 63 per gruppo
psicologia, effetto grande d = 0.8: un campione o appaiato 13; tra i soggetti 25 per gruppo

=== B · Due varianti che differiscono di 0,05 R: tra i soggetti contro entro i soggetti ===
tra i soggetti (trade diversi): 6280 trade per variante
entro i soggetti (stessi segnali), correlazione 0.0: 6280 coppie
entro i soggetti (stessi segnali), correlazione 0.5: 3140 coppie
entro i soggetti (stessi segnali), correlazione 0.8: 1256 coppie
entro i soggetti (stessi segnali), correlazione 0.9: 628 coppie
entro i soggetti (stessi segnali), correlazione 0.95: 314 coppie
entro i soggetti (stessi segnali), correlazione 0.99: 63 coppie
simulazione, 628 coppie a correlazione 0.9, differenza vera 0.0: analisi appaiata 5.26%, stessi dati analizzati come gruppi separati 0.00%
simulazione, 628 coppie a correlazione 0.9, differenza vera 0.05: analisi appaiata 79.55%, stessi dati analizzati come gruppi separati 0.06%

=== C · Demo contro simulazione dello stesso segnale (aderenza dell'esecuzione), 100 trade ===
media della demo contro la media attesa (sigma 1 R): scarto minimo rilevabile all'80% 0.280 R; per scoprire 0,05 R servono 3140 trade
appaiato segnale per segnale, sigma della differenza 0.05 R: scarto minimo 0.014 R; per scoprire 0,05 R servono 8 trade
appaiato segnale per segnale, sigma della differenza 0.1 R: scarto minimo 0.028 R; per scoprire 0,05 R servono 32 trade
appaiato segnale per segnale, sigma della differenza 0.2 R: scarto minimo 0.056 R; per scoprire 0,05 R servono 126 trade
appaiato segnale per segnale, sigma della differenza 0.3 R: scarto minimo 0.084 R; per scoprire 0,05 R servono 283 trade
simulazione con code grasse: 98% scarti piccoli (sigma 0,05 R), 2% salti di +/-1.5 R (sigma della differenza 0.218 R)
scarto vero 0.00 R: appaiato 2.00% | media della demo contro l'atteso 5.16%
scarto vero 0.05 R: appaiato 71.12% | media della demo contro l'atteso 8.04%
scarto vero 0.10 R: appaiato 97.91% | media della demo contro l'atteso 16.55%

=== D · Covariata con media nota (ANCOVA, variabile di controllo) ===
correlazione 0.1: trade necessari x0.99
correlazione 0.3: trade necessari x0.91
correlazione 0.5: trade necessari x0.75
correlazione 0.7: trade necessari x0.51
strategia lunga o corta che indovina il 55% delle direzioni: correlazione col movimento del mercato +0.001, con la sua ampiezza +0.066

=== E · Scegliere la migliore fra 9 varianti: attendibilita' della classifica e maledizione del vincitore ===
1000 trade, dispersione vera 0.02 R, correlazione 0.0: attendibilita' 0.29; migliore vera scelta 32.9%; vantaggio sulla media visto +0.056 R, vero +0.016 R
1000 trade, dispersione vera 0.02 R, correlazione 0.9: attendibilita' 0.80; migliore vera scelta 64.5%; vantaggio sulla media visto +0.033 R, vero +0.027 R
1000 trade, dispersione vera 0.05 R, correlazione 0.0: attendibilita' 0.71; migliore vera scelta 57.9%; vantaggio sulla media visto +0.088 R, vero +0.063 R
1000 trade, dispersione vera 0.05 R, correlazione 0.9: attendibilita' 0.96; migliore vera scelta 84.4%; vantaggio sulla media visto +0.076 R, vero +0.073 R
Spearman-Brown: attendibilita' di una meta' r -> dati interi 2r/(1+r); r 0.2 -> 0.33, r 0.4 -> 0.57, r 0.6 -> 0.75
```
