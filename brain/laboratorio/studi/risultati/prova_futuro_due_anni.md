# Prova sul futuro su due anni: scadenza, letture e potenza · 16/12/2026 · ANALISI di Claude

**Domanda del titolare (16/12/2026, testo integrale):** «ma tutto questo vale solo per lo storico e non per i dati sul futuro ? lo storico ci servirà una volta. io voglio sapere com'è meglio agire sui dati del futuro e che soluzione adottare in termini di potenza etc.»

**Che cosa non è.** Non è una decisione. Le regole della prova sul futuro si fissano per iscritto prima della prima prova in avanti confermativa (D-69, punto 2). La bozza del 09/12 (`piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md`) segue la proposta di DGS-33 e non è ancora decisa. Nessun dato di mercato usato (D-29, D-33).

## Regole e strumenti usati

- **Metro D-31:** promossa se L > +0,20 R, bocciata se U < +0,10 R. Media vera di riferimento +0,25 R (D-42, D-69).
- **D-46:** fabbrica multi-mercato; la prova in avanti è simulata, automatica e in parallelo.
- **D-69, punto 2:** scadenza, budget d'errore, regole di lettura, inconclusivi.
- **DGS-33** (proposta, non decisa): 12 mesi, lettura intermedia di sola futilità a 6 mesi, verdetto a 12 mesi, ingresso con potenza ≥ 50% a +0,25 R.
- **DGS-32:** quota α/m per le candidate in parallelo (Bonferroni).
- **Strumenti:** il disegno di DGS-33 (G12) è calcolato con `laboratorio/prova_futuro/disegno.py` (provato in TDD il 09/12). I mercati effettivi si contano come in `leve_tempo.py`: k/(1+(k−1)ρ), mai oltre 1/ρ.

## Ipotesi [IPOTESI]

- σ = 1 R per trade.
- 18,9 trade al mese per mercato (frequenza del catalogo di I-03).
- 1, 4 o 8 mercati effettivi, trade indipendenti, approssimazione normale.
- Quota del 2,5% a una coda per candidata.
- Futilità al 10% con almeno 100 trade, come nell'esempio della bozza del 09/12.

## Risultati [CALCOLATO]

### 1. Frontiere delle letture ogni 3 mesi (S24)

- **Costante di O'Brien-Fleming per 8 letture:** c = 2,0734, tarata con 2.000.000 di percorsi.
- **Soglie z** da 3 a 24 mesi: 5,865 · 4,147 · 3,386 · 2,932 · 2,623 · 2,394 · 2,217 · 2,073.
- **Controllo, senza futilità, al confine +0,20 R:** promozioni 2,531%, 2,452% e 2,478% (atteso 2,5%; errore di simulazione circa 0,035 punti).

### 2. Tre disegni a confronto (8 mercati effettivi, 151,2 trade al mese)

| Disegno | Media 0 | +0,20 R (falsa) | +0,25 R | +0,30 R |
|---|---|---|---|---|
| G12 (DGS-33): futilità a 6 mesi, verdetto a 12 | fermata 100%, 6,00 mesi | 2,47% | 56,40% | 98,87% |
| F24: una lettura a 24 mesi | bocciata 100%, 24 mesi | 2,50% | 85,36% | 100% |
| S24: letture ogni 3 mesi fino a 24 | fermata 100%, 6,00 mesi | 2,44% | 83,79%, 17,50 mesi in media (21,32% entro 12) | 100%, 10,07 mesi in media (90,91% entro 12) |

**Con 4 mercati effettivi (75,6 al mese), a +0,25 R:** G12 31,38%, F24 56,73%, S24 53,24% (18,31 mesi in media). A +0,30 R: 84,12%, 98,93% e 98,37% (53,23% entro 12 mesi). Promozioni false al confine: 2,38%, 2,50% e 2,27%.

**Due cicli di 12 mesi uno dopo l'altro** (8 mercati effettivi, quota piena a ciascuno, secondo ciclo solo se il primo è inconclusivo): promossa a +0,25 R 77,38%, falsa al confine 3,66%. Il disegno S24 dà 83,79% e 2,44%.

### 3. Oro da solo (18,9 trade al mese, 454 trade in 24 mesi)

- **A +0,25 R:** F24 18,55%, S24 13,21%. A +0,30 R: 56,78% e 43,68%. A +0,35 R: 89,18% e 77,08%.
- **Vantaggio minimo confermabile in 24 mesi** con una lettura: +0,292 R per il 50%, +0,332 R per l'80%.
- **Su un disegno poco potente la futilità ferma anche le candidate vere:** S24 ferma l'81,68% delle candidate a +0,25 R. È la stessa conclusione della bozza del 09/12, §2 punto 2: la futilità ha senso solo con il criterio d'ingresso.

### 4. Mercati necessari per decidere entro la scadenza (σ = 1 R, lettura unica)

| Scadenza e potenza a +0,25 R | Mercati effettivi | ρ = 0 | ρ = 0,05 | ρ = 0,1 | ρ = 0,2 |
|---|---|---|---|---|---|
| 12 mesi, 50% | 6,78 | 7 | 10 | 19 | impossibile |
| 12 mesi, 80% | 13,84 | 14 | 43 | impossibile | impossibile |
| 24 mesi, 50% | 3,39 | 4 | 4 | 5 | 9 |
| 24 mesi, 80% | 6,92 | 7 | 11 | 21 | impossibile |

Con σ = 1,25 R i mercati effettivi necessari crescono di 1,5625 volte. A 24 mesi: 5,29 per il 50% e 10,82 per l'80%, quindi l'80% è impossibile a ρ = 0,1.

### 5. Candidate in parallelo con la quota divisa (F24, media vera +0,25 R, 10% di idee vere)

| Candidate (quota ciascuna) | 4 mercati effettivi: potenza / almeno una vera promossa | 8 mercati effettivi: potenza / almeno una vera promossa |
|---|---|---|
| 1 (2,5%) | 56,73% / 5,67% | 85,36% / 8,54% |
| 2 (1,25%) | 45,55% / 8,90% | 77,95% / 14,98% |
| 4 (0,625%) | 35,64% / 13,51% | 69,65% / 25,08% |
| 10 (0,25%) | 24,91% / 22,29% | 58,12% / 45,05% |

## Lettura

- **Sul futuro il limite è il tempo, non i dati.** La potenza si compra con mesi e mercati: dal 50% all'80% servono 2,04 volte i trade.
- **24 mesi con letture ogni 3 mesi** battono 12 mesi (DGS-33) per potenza a +0,25 R (+22–27 punti) e restano veloci dove conta: le strategie senza vantaggio si fermano a 6 mesi, quelle forti si promuovono in anticipo. Rispetto a una lettura unica a 24 mesi costano 1,6–3,5 punti di potenza a +0,25 R. Battono anche due cicli di 12 mesi in fila, sia per potenza sia per promozioni false.
- **Ingresso dal 50%, obiettivo 80%.** Una candidata che arriva solo al 50% è un tentativo in più; una che non ci arriva consuma quota e viene fermata dalla futilità anche quando è vera.
- **Più candidate in parallelo** aumentano la probabilità di almeno una scoperta vera, anche con la quota divisa. Il limite sono le idee distinte e scritte prima.
- **Oro da solo:** a +0,25 R non si conferma in due anni. Serve il paniere (D-46) oppure un vantaggio da +0,29–0,33 R in su.

## Proposta di Claude (da decidere dal titolare)

1. Scadenza massima di 24 mesi; letture ogni 3 mesi con frontiera di O'Brien-Fleming per la promozione anticipata; futilità al 10% dal sesto mese; verdetto finale con il metro D-31.
2. Ingresso solo con potenza ≥ 50% a +0,25 R entro la scadenza, nello scenario prudente; paniere dimensionato per arrivare all'80%.
3. Quota delle candidate in parallelo fissata prima del via (D-69, punto 2).
4. Validazione delle frontiere con il metro vero (bootstrap a blocchi) su mercati sintetici prima dell'uso, come chiede D-69 («frontiere sequenziali validate»).

## Limiti

- Approssimazione normale e trade indipendenti. Il metro vero è un bootstrap a blocchi.
- Correlazione uguale fra i mercati: quella vera va misurata sullo sviluppo.
- Le colonne «segnale > 0» dell'uscita contano solo le letture fatte prima di un eventuale fermo per futilità. Non sono usate nelle conclusioni.
- Frequenza e dispersione sono stime; con σ = 1,25 R servono circa 1,6 volte i mercati.

## Script e uscite

Impronte SHA-256 dei file come sono girati (copie integrali qui sotto):
- `prova_futuro_due_anni.py`: `64104f42ebae3e89bd87d0d31df410e419488a8da52fa44dd1ab34845d267165`
- `prova_futuro_due_anni_out.txt`: `0214130071f626502a7ea7dbd07ee4d1010c078af95660b49144231aecca98d6`
- `mercati_necessari.py`: `d22a5725867883979e6cbc0e11cbbf2c59c4fca5028cdd1aa06d6524e68c7e5c`
- `mercati_necessari_out.txt`: `7c294951be11d978fb6628d65e9f017fc7fa431ddd68c38780052d16147aafe3`

Comandi: `python3 -I -B prova_futuro_due_anni.py <cartella di laboratorio/prova_futuro> 200000` e `python3 -I -B mercati_necessari.py`.

### prova_futuro_due_anni.py

```python
"""Prova sul futuro su due anni: lettura unica contro letture ogni 3 mesi · 16/12/2026 · ANALISI di Claude.
Solo aritmetica e simulazione, nessun dato di mercato (D-29, D-33). Trade indipendenti, approssimazione normale, sigma = 1 R.

Disegni:
- G12 = proposta di DGS-33 (non decisa): futilita' a 6 mesi (potenza condizionale < 10% a +0,25 R, almeno 100 trade),
  verdetto a 12 mesi. Calcolata con laboratorio/prova_futuro/disegno.py (integrazione numerica, gia' provato in TDD).
- F24 = una sola lettura a 24 mesi (formula chiusa).
- S24 = letture ogni 3 mesi fino a 24 (8 letture): promozione anticipata con frontiera di O'Brien-Fleming (z_k > c*sqrt(8/k),
  c tarato per una falsa promozione totale del 2,5% al confine +0,20 R, ignorando la futilita'); futilita' dai 6 ai 21
  mesi (potenza condizionale < 10% a +0,25 R verso la frontiera finale, almeno 100 trade); a 24 mesi promossa se z > c,
  bocciata se U < +0,10 R, altrimenti inconclusiva. Segnale «vantaggio presente»: limite inferiore della stessa
  frontiera sopra 0 (prima lettura in cui succede).
Verdetto finale come il metro D-31: promozione se L > +0,20 R, bocciatura se U < +0,10 R.
Uso: python3 -I -B prova_futuro_due_anni.py <cartella di disegno.py> <percorsi per riga>"""
import math
import random
import sys
from statistics import NormalDist

sys.path.insert(0, sys.argv[1])
import disegno as D  # noqa: E402

N = NormalDist()
CONFINE, BOCC, RIF, Z = 0.20, 0.10, 0.25, N.inv_cdf(0.975)
K = 8
PERCORSI = int(sys.argv[2])
FREQ = {"1 mercato": 18.9, "4 mercati effettivi": 75.6, "8 mercati effettivi": 151.2}
MEDIE = (0.0, 0.10, 0.20, 0.25, 0.30, 0.35)


def tara_c(prove, seme):
    rng = random.Random(seme)
    m = []
    for _ in range(prove):
        s, top = 0.0, -1e9
        for _k in range(K):
            s += rng.gauss(0.0, 1.0)
            top = max(top, s)
        m.append(top / math.sqrt(K))
    m.sort()
    return m[math.ceil(0.975 * prove) - 1]


def s24(r, mu, c, rng, futilita=True):
    n = [round(r * 3 * k) for k in range(1, K + 1)]
    nK = n[-1]
    soglia_fin = CONFINE + c / math.sqrt(nK)
    s, prima = 0.0, 0
    segnale = None
    for k in range(1, K + 1):
        dn = n[k - 1] - prima
        s += rng.gauss(dn * mu, math.sqrt(dn))
        prima = n[k - 1]
        m = s / n[k - 1]
        b = c * math.sqrt(K / k)
        if segnale is None and m - b / math.sqrt(n[k - 1]) > 0:
            segnale = 3 * k
        if (m - CONFINE) * math.sqrt(n[k - 1]) > b:
            return "promossa", 3 * k, segnale
        if k == K:
            return ("bocciata" if m + Z / math.sqrt(nK) < BOCC else "inconclusiva"), 24, segnale
        if futilita and k >= 2 and n[k - 1] >= 100:
            resto = nK - n[k - 1]
            cp = N.cdf((s + resto * RIF - nK * soglia_fin) / math.sqrt(resto))
            if cp < 0.10:
                return "futilita", 3 * k, segnale


def f24(r, mu):
    n = round(24 * r)
    pro = 1 - N.cdf(Z - (mu - CONFINE) * math.sqrt(n))
    boc = N.cdf((BOCC - Z / math.sqrt(n) - mu) * math.sqrt(n))
    return pro, boc, 1 - pro - boc


if __name__ == "__main__":
    c = tara_c(2_000_000, 1)
    print(f"c di O'Brien-Fleming per 8 letture, tarato con 2.000.000 di percorsi: {c:.4f}; frontiere z:",
          [round(c * math.sqrt(K / k), 3) for k in range(1, K + 1)])
    rng = random.Random(20261216)
    for nome, r in FREQ.items():
        print(f"\n=== {nome}: {r} trade al mese, {round(12 * r)} in 12 mesi, {round(24 * r)} in 24 mesi ===")
        for mu in MEDIE:
            g = D.caratteristiche(D.Parametri(trade_al_mese=r, sigma=1.0, mesi=12, mese_intermedio=6,
                                              potenza_condizionale_minima=0.10, media_riferimento=RIF,
                                              trade_minimi_intermedia=100), mu)
            fp, fb, fi = f24(r, mu)
            esiti = [s24(r, mu, c, rng) for _ in range(PERCORSI)]
            pro = sum(e[0] == "promossa" for e in esiti) / PERCORSI
            pro12 = sum(e[0] == "promossa" and e[1] <= 12 for e in esiti) / PERCORSI
            fut = sum(e[0] == "futilita" for e in esiti) / PERCORSI
            boc = sum(e[0] == "bocciata" for e in esiti) / PERCORSI
            inc = sum(e[0] == "inconclusiva" for e in esiti) / PERCORSI
            mesi = sum(e[1] for e in esiti) / PERCORSI
            seg6 = sum(e[2] is not None and e[2] <= 6 for e in esiti) / PERCORSI
            seg12 = sum(e[2] is not None and e[2] <= 12 for e in esiti) / PERCORSI
            seg = sum(e[2] is not None for e in esiti) / PERCORSI
            print(f"media {mu:+.2f} | G12: promossa {g['promossa']:6.2%} futilita {g['futilita']:6.2%} "
                  f"bocciata {g['bocciata']:6.2%} mesi {g['durata_attesa_mesi']:5.2f} | F24: promossa {fp:6.2%} "
                  f"bocciata {fb:6.2%} | S24: promossa {pro:6.2%} (entro 12 mesi {pro12:6.2%}) futilita {fut:6.2%} "
                  f"bocciata {boc:6.2%} inconclusiva {inc:6.2%} mesi {mesi:5.2f} | segnale >0 entro 6 mesi {seg6:6.2%}, "
                  f"entro 12 {seg12:6.2%}, mai o poi {seg:6.2%}")
        senza = [s24(r, CONFINE, c, rng, futilita=False) for _ in range(PERCORSI)]
        print(f"controllo: S24 senza futilita' al confine +0,20 R, promossa {sum(e[0] == 'promossa' for e in senza) / PERCORSI:.3%} "
              f"(atteso 2,5%)")
    print("\n=== Candidate in parallelo, quota divisa in parti uguali (F24, media vera +0,25 R, 10% di idee vere) ===")
    for nome, r in list(FREQ.items())[1:]:
        n = round(24 * r)
        for m in (1, 2, 4, 10):
            z = N.inv_cdf(1 - 0.025 / m)
            pot = 1 - N.cdf(z - 0.05 * math.sqrt(n))
            print(f"{nome}: {m:2d} candidate, quota {0.025 / m:.4%}: potenza {pot:6.2%}; "
                  f"almeno una vera promossa {1 - (1 - 0.10 * pot) ** m:6.2%}")
    print("\nmercati effettivi per l'80% a +0,25 R in 24 mesi:", round(3140 / (18.9 * 24), 2),
          "| per il 50%:", round(1537 / (18.9 * 24), 2), "| tetto dei mercati effettivi con correlazione rho: 1/rho")
```

### prova_futuro_due_anni_out.txt

```text
c di O'Brien-Fleming per 8 letture, tarato con 2.000.000 di percorsi: 2.0734; frontiere z: [5.865, 4.147, 3.386, 2.932, 2.623, 2.394, 2.217, 2.073]

=== 1 mercato: 18.9 trade al mese, 227 in 12 mesi, 454 in 24 mesi ===
media +0.00 | G12: promossa  0.00% futilita 99.90% bocciata  0.00% mesi  6.01 | F24: promossa  0.00% bocciata 56.78% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 100.00% bocciata  0.00% inconclusiva  0.00% mesi  6.02 | segnale >0 entro 6 mesi  0.00%, entro 12  0.04%, mai o poi  0.04%
media +0.10 | G12: promossa  0.02% futilita 97.82% bocciata  0.00% mesi  6.13 | F24: promossa  0.00% bocciata  2.50% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 99.99% bocciata  0.00% inconclusiva  0.01% mesi  6.33 | segnale >0 entro 6 mesi  0.11%, entro 12  1.92%, mai o poi  1.92%
media +0.20 | G12: promossa  2.06% futilita 83.01% bocciata  0.00% mesi  7.02 | F24: promossa  2.50% bocciata  0.00% | S24: promossa  1.75% (entro 12 mesi  0.18%) futilita 96.66% bocciata  0.00% inconclusiva  1.59% mesi  8.61 | segnale >0 entro 6 mesi  2.18%, entro 12 21.62%, mai o poi 21.62%
media +0.25 | G12: promossa  9.59% futilita 66.39% bocciata  0.00% mesi  8.02 | F24: promossa 18.55% bocciata  0.00% | S24: promossa 13.21% (entro 12 mesi  1.55%) futilita 81.68% bocciata  0.00% inconclusiva  5.11% mesi 11.47 | segnale >0 entro 6 mesi  6.86%, entro 12 43.86%, mai o poi 43.86%
media +0.30 | G12: promossa 28.26% futilita 45.68% bocciata  0.00% mesi  9.26 | F24: promossa 56.78% bocciata  0.00% | S24: promossa 43.68% (entro 12 mesi  7.83%) futilita 50.43% bocciata  0.00% inconclusiva  5.90% mesi 14.21 | segnale >0 entro 6 mesi 16.84%, entro 12 68.15%, mai o poi 68.15%
media +0.35 | G12: promossa 55.70% futilita 26.11% bocciata  0.00% mesi 10.43 | F24: promossa 89.18% bocciata  0.00% | S24: promossa 77.08% (entro 12 mesi 25.46%) futilita 20.59% bocciata  0.00% inconclusiva  2.33% mesi 14.58 | segnale >0 entro 6 mesi 33.61%, entro 12 85.98%, mai o poi 85.98%
controllo: S24 senza futilita' al confine +0,20 R, promossa 2.531% (atteso 2,5%)

=== 4 mercati effettivi: 75.6 trade al mese, 907 in 12 mesi, 1814 in 24 mesi ===
media +0.00 | G12: promossa  0.00% futilita 100.00% bocciata  0.00% mesi  6.00 | F24: promossa  0.00% bocciata 98.93% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 100.00% bocciata  0.00% inconclusiva  0.00% mesi  6.00 | segnale >0 entro 6 mesi  0.00%, entro 12  0.02%, mai o poi  0.02%
media +0.10 | G12: promossa  0.00% futilita 99.47% bocciata  0.00% mesi  6.03 | F24: promossa  0.00% bocciata  2.50% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 100.00% bocciata  0.00% inconclusiva  0.00% mesi  6.63 | segnale >0 entro 6 mesi  2.17%, entro 12 13.75%, mai o poi 13.75%
media +0.20 | G12: promossa  2.38% futilita 66.54% bocciata  0.00% mesi  8.01 | F24: promossa  2.50% bocciata  0.00% | S24: promossa  2.27% (entro 12 mesi  0.18%) futilita 93.49% bocciata  0.00% inconclusiva  4.24% mesi 13.20 | segnale >0 entro 6 mesi 54.34%, entro 12 89.23%, mai o poi 89.23%
media +0.25 | G12: promossa 31.38% futilita 26.17% bocciata  0.00% mesi 10.43 | F24: promossa 56.73% bocciata  0.00% | S24: promossa 53.24% (entro 12 mesi  7.85%) futilita 32.88% bocciata  0.00% inconclusiva 13.88% mesi 18.31 | segnale >0 entro 6 mesi 88.13%, entro 12 99.00%, mai o poi 99.00%
media +0.30 | G12: promossa 84.12% futilita  4.42% bocciata  0.00% mesi 11.73 | F24: promossa 98.93% bocciata  0.00% | S24: promossa 98.37% (entro 12 mesi 53.23%) futilita  0.92% bocciata  0.00% inconclusiva  0.70% mesi 13.68 | segnale >0 entro 6 mesi 98.75%, entro 12 99.97%, mai o poi 99.97%
media +0.35 | G12: promossa 99.28% futilita  0.28% bocciata  0.00% mesi 11.98 | F24: promossa 100.00% bocciata  0.00% | S24: promossa 100.00% (entro 12 mesi 94.40%) futilita  0.00% bocciata  0.00% inconclusiva  0.00% mesi  9.58 | segnale >0 entro 6 mesi 99.96%, entro 12 100.00%, mai o poi 100.00%
controllo: S24 senza futilita' al confine +0,20 R, promossa 2.452% (atteso 2,5%)

=== 8 mercati effettivi: 151.2 trade al mese, 1814 in 12 mesi, 3629 in 24 mesi ===
media +0.00 | G12: promossa  0.00% futilita 100.00% bocciata  0.00% mesi  6.00 | F24: promossa  0.00% bocciata 100.00% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 100.00% bocciata  0.00% inconclusiva  0.00% mesi  6.00 | segnale >0 entro 6 mesi  0.00%, entro 12  0.00%, mai o poi  0.00%
media +0.10 | G12: promossa  0.00% futilita 99.86% bocciata  0.00% mesi  6.01 | F24: promossa  0.00% bocciata  2.50% | S24: promossa  0.00% (entro 12 mesi  0.00%) futilita 100.00% bocciata  0.00% inconclusiva  0.00% mesi  7.04 | segnale >0 entro 6 mesi 12.73%, entro 12 32.25%, mai o poi 32.25%
media +0.20 | G12: promossa  2.47% futilita 49.38% bocciata  0.00% mesi  9.04 | F24: promossa  2.50% bocciata  0.00% | S24: promossa  2.44% (entro 12 mesi  0.19%) futilita 91.28% bocciata  0.00% inconclusiva  6.28% mesi 15.79 | segnale >0 entro 6 mesi 97.01%, entro 12 99.54%, mai o poi 99.54%
media +0.25 | G12: promossa 56.40% futilita  6.41% bocciata  0.00% mesi 11.62 | F24: promossa 85.36% bocciata  0.00% | S24: promossa 83.79% (entro 12 mesi 21.32%) futilita  7.37% bocciata  0.00% inconclusiva  8.83% mesi 17.50 | segnale >0 entro 6 mesi 99.97%, entro 12 100.00%, mai o poi 100.00%
media +0.30 | G12: promossa 98.87% futilita  0.12% bocciata  0.00% mesi 11.99 | F24: promossa 100.00% bocciata  0.00% | S24: promossa 100.00% (entro 12 mesi 90.91%) futilita  0.00% bocciata  0.00% inconclusiva  0.00% mesi 10.07 | segnale >0 entro 6 mesi 100.00%, entro 12 100.00%, mai o poi 100.00%
media +0.35 | G12: promossa 100.00% futilita  0.00% bocciata  0.00% mesi 12.00 | F24: promossa 100.00% bocciata  0.00% | S24: promossa 100.00% (entro 12 mesi 99.98%) futilita  0.00% bocciata  0.00% inconclusiva  0.00% mesi  7.10 | segnale >0 entro 6 mesi 100.00%, entro 12 100.00%, mai o poi 100.00%
controllo: S24 senza futilita' al confine +0,20 R, promossa 2.478% (atteso 2,5%)

=== Candidate in parallelo, quota divisa in parti uguali (F24, media vera +0,25 R, 10% di idee vere) ===
4 mercati effettivi:  1 candidate, quota 2.5000%: potenza 56.73%; almeno una vera promossa  5.67%
4 mercati effettivi:  2 candidate, quota 1.2500%: potenza 45.55%; almeno una vera promossa  8.90%
4 mercati effettivi:  4 candidate, quota 0.6250%: potenza 35.64%; almeno una vera promossa 13.51%
4 mercati effettivi: 10 candidate, quota 0.2500%: potenza 24.91%; almeno una vera promossa 22.29%
8 mercati effettivi:  1 candidate, quota 2.5000%: potenza 85.36%; almeno una vera promossa  8.54%
8 mercati effettivi:  2 candidate, quota 1.2500%: potenza 77.95%; almeno una vera promossa 14.98%
8 mercati effettivi:  4 candidate, quota 0.6250%: potenza 69.65%; almeno una vera promossa 25.08%
8 mercati effettivi: 10 candidate, quota 0.2500%: potenza 58.12%; almeno una vera promossa 45.05%

mercati effettivi per l'80% a +0,25 R in 24 mesi: 6.92 | per il 50%: 3.39 | tetto dei mercati effettivi con correlazione rho: 1/rho
```

### mercati_necessari.py

```python
"""Mercati necessari per decidere entro la scadenza (lettura unica, approssimazione normale, quota 2,5%, 18,9 trade
al mese per mercato, correlazione rho uguale fra i mercati: mercati effettivi = k/(1+(k-1)rho), mai oltre 1/rho)."""
import math
from statistics import NormalDist
N = NormalDist()
Z = N.inv_cdf(0.975)


def trade(mu, sigma, pot):
    return math.ceil(((Z + N.inv_cdf(pot)) * sigma / (mu - 0.20)) ** 2)


def mercati(eff, rho):
    if rho == 0:
        return math.ceil(eff)
    if eff * rho >= 1:
        return None
    return math.ceil(eff * (1 - rho) / (1 - eff * rho))


for sigma in (1.0, 1.25):
    for mesi in (12, 24):
        for pot in (0.5, 0.8):
            eff = trade(0.25, sigma, pot) / (18.9 * mesi)
            print(f"sigma {sigma} | {mesi} mesi | {pot:.0%} a +0,25 R: {trade(0.25, sigma, pot)} trade, {eff:5.2f} mercati effettivi | "
                  + " | ".join(f"rho {r}: {mercati(eff, r) if mercati(eff, r) else 'impossibile'}" for r in (0.0, 0.05, 0.1, 0.2)))
n = round(24 * 18.9)
print("oro da solo in 24 mesi:", n, "trade; vantaggio minimo per il 50%:", round(0.20 + Z / math.sqrt(n), 4),
      "per l'80%:", round(0.20 + (Z + N.inv_cdf(0.8)) / math.sqrt(n), 4))
g_pro, g_fut = 0.5640, 0.0641            # G12 con 8 mercati effettivi, +0,25 R (uscita di prova_futuro_due_anni.py)
g0_pro, g0_fut = 0.0247, 0.4938          # idem al confine +0,20 R
print("due cicli G12 da 12 mesi (8 mercati effettivi, quota piena a ciascuno): promossa a +0,25 R",
      f"{g_pro + (1 - g_pro - g_fut) * g_pro:.2%}", "| falsa al confine", f"{g0_pro + (1 - g0_pro - g0_fut) * g0_pro:.2%}")
```

### mercati_necessari_out.txt

```text
sigma 1.0 | 12 mesi | 50% a +0,25 R: 1537 trade,  6.78 mercati effettivi | rho 0.0: 7 | rho 0.05: 10 | rho 0.1: 19 | rho 0.2: impossibile
sigma 1.0 | 12 mesi | 80% a +0,25 R: 3140 trade, 13.84 mercati effettivi | rho 0.0: 14 | rho 0.05: 43 | rho 0.1: impossibile | rho 0.2: impossibile
sigma 1.0 | 24 mesi | 50% a +0,25 R: 1537 trade,  3.39 mercati effettivi | rho 0.0: 4 | rho 0.05: 4 | rho 0.1: 5 | rho 0.2: 9
sigma 1.0 | 24 mesi | 80% a +0,25 R: 3140 trade,  6.92 mercati effettivi | rho 0.0: 7 | rho 0.05: 11 | rho 0.1: 21 | rho 0.2: impossibile
sigma 1.25 | 12 mesi | 50% a +0,25 R: 2401 trade, 10.59 mercati effettivi | rho 0.0: 11 | rho 0.05: 22 | rho 0.1: impossibile | rho 0.2: impossibile
sigma 1.25 | 12 mesi | 80% a +0,25 R: 4906 trade, 21.63 mercati effettivi | rho 0.0: 22 | rho 0.05: impossibile | rho 0.1: impossibile | rho 0.2: impossibile
sigma 1.25 | 24 mesi | 50% a +0,25 R: 2401 trade,  5.29 mercati effettivi | rho 0.0: 6 | rho 0.05: 7 | rho 0.1: 11 | rho 0.2: impossibile
sigma 1.25 | 24 mesi | 80% a +0,25 R: 4906 trade, 10.82 mercati effettivi | rho 0.0: 11 | rho 0.05: 23 | rho 0.1: impossibile | rho 0.2: impossibile
oro da solo in 24 mesi: 454 trade; vantaggio minimo per il 50%: 0.292 per l'80%: 0.3315
due cicli G12 da 12 mesi (8 mercati effettivi, quota piena a ciascuno): promossa a +0,25 R 77.38% | falsa al confine 3.66%
```
