# Fattibilità di I-03 alla scadenza (08/12/2026)

Richiesta da DGS-32 §a e da D-69: prima di assegnare tempo a una candidata, calcolare la probabilità di arrivare a una decisione entro l'orizzonte disponibile, con stime prudenti.

**Nessun dato di mercato.** Sono conti sulle ipotesi del catalogo D-67 (I-03: circa 900 trade in 1.000 sedute, σ = 1,0 R) e su scenari più prudenti. Non è lavoro sui dati reali (D-33) e non tocca il periodo di verifica (D-29).

- Script: `fattibilita_i03.py` (SHA-256 `6c7eab76…0c8915d8c8dd`; ripetere con `python3 -I -B fattibilita_i03.py`).
- Uscita completa: `fattibilita_i03_output.txt`.

## Schema e limiti [DEDOTTO]

- Una sola lettura alla scadenza, trade indipendenti, dispersione nota, 252 sedute l'anno.
- Promozione se L > +0,20 R; bocciatura se U < +0,10 R (D-31); altrimenti inconclusiva. Quota 2,5% unilaterale.
- Il budget d'errore per la prova in avanti non è ancora fissato (D-69 punto 2). Con più candidate in parallelo la quota scende e le probabilità di promozione calano.
- Non contano veti, requisiti minimi, dipendenza fra trade della stessa seduta, decadimento dopo la pubblicazione. Il metro vero usa il bootstrap: la potenza del percorso completo si misura con la taratura.

## Risultati [CALCOLATO]

### A. I-03 sul solo oro

Probabilità di promozione alla scadenza:

| Media vera | σ | Trade per seduta | 1 anno | 2 anni | 3 anni | 5 anni |
|---|---|---|---:|---:|---:|---:|
| +0,25 R | 1,00 | 0,9 | 11,4% | 18,6% | 25,6% | 39,1% |
| +0,25 R | 1,25 | 0,7 | 7,6% | 11,3% | 14,9% | 22,0% |
| +0,30 R | 1,00 | 0,9 | 32,5% | 56,8% | 74,1% | 92,0% |
| +0,30 R | 1,25 | 0,7 | 18,4% | 32,4% | 45,2% | 66,1% |

Con una media vera di +0,25 R la bocciatura è praticamente impossibile (≤ 0,02%): il resto è «inconclusiva».

Controllo a mano di una cella: 227 trade, σ = 1, errore standard 0,06637; soglia della media campionaria 0,20 + 1,96 × 0,06637 = 0,33009; (0,33009 − 0,25) / 0,06637 = 1,2067; 1 − Φ(1,2067) = 11,38%.

### B. Una strategia senza vantaggio si scarta presto

Media vera netta 0, 0,9 trade per seduta: bocciatura entro 1 anno 32,5% (σ 1,00) o 22,5% (σ 1,25); entro 3 anni 74,1% o 55,0%. La promozione falsa resta sotto lo 0,001%.

### C. Stessa regola su un portafoglio di mercati

Probabilità di promozione a +0,25 R, σ 1,00 (tra parentesi σ 1,25). ρ è la correlazione fra i risultati dei mercati.

| Mercati | ρ | Mercati effettivi | 1 anno | 2 anni | 3 anni |
|---:|---:|---:|---:|---:|---:|
| 4 | 0,0 | 4,00 | 32,5% (22,5%) | 56,7% (39,9%) | 74,2% (55,1%) |
| 4 | 0,2 | 2,50 | 22,1% (15,7%) | 39,1% (27,0%) | 54,1% (37,8%) |
| 8 | 0,0 | 8,00 | 56,7% (39,9%) | 85,4% (67,4%) | 95,8% (83,9%) |
| 8 | 0,2 | 3,33 | 27,9% (19,5%) | 49,4% (34,3%) | 66,3% (47,8%) |
| 8 | 0,4 | 2,11 | 19,3% (13,9%) | 33,9% (23,5%) | 47,3% (32,8%) |

Formula dei mercati effettivi con correlazione uguale fra tutte le coppie: m / (1 + (m − 1)·ρ).

### D. Lettura progressiva (Wald)

Con le approssimazioni classiche e σ nota, il numero medio di trade è il 62,6% della lettura fissa se la media vera è +0,25 R, e il 37,1% se è al confine +0,20 R. Da collaudare con il metro bootstrap prima dell'uso (D-69).

### E. Il portafoglio dell'articolo, per confronto

Tabella 6 pannello C (riferita da DGS-31): Sharpe annuo 1,42 su un portafoglio equiponderato di materie prime, misurato contro zero. Anni per l'80% di potenza contro zero: 3,9; con Sharpe 1,00: 7,8; dimezzato a 0,71: 15,6. **Non è confrontabile** con il metro in R per trade (DGS-32 §e). Il trattamento dei costi nell'articolo non è verificato da Claude.

## Lettura [DEDOTTO]

1. **I-03 sul solo oro non è verificabile in tempi utili** se il vantaggio vero è +0,25 R: meno del 40% di promozione anche in 5 anni. Diventa ragionevole solo se il vantaggio vero è almeno +0,30 R (57% in 2 anni, 74% in 3, con lo scenario del catalogo).
2. **La forma a portafoglio è la leva più forte**, ma solo con mercati poco correlati. Otto mercati indipendenti danno l'85% in 2 anni; con correlazione 0,2 si scende al 49%. La correlazione vera va misurata.
3. **Un'idea falsa si scarta in fretta**: un terzo delle volte entro un anno, tre quarti entro tre. Il costo del tentativo è basso se la regola di futilità è scritta prima.
4. Le decisioni (orizzonte, budget, forma a portafoglio, stato di I-03) restano al titolare, con il parere del DGS (messaggio 29).

## Riscontro del DGS (DGS-33, 08/12)

- Tabelle A, B e C riprodotte dal DGS alla precisione pubblicata; ricalcolate anche da Claude (11,37858%, 7,64584%, 22,523177%, 55,020559%, 18,55004%).
- **Convenzione del quantile.** Lo script usa il quantile esatto Φ⁻¹(0,975) = 1,959964; il controllo a mano sopra usa 1,96 (z = 1,206674 invece di 1,206638). Entrambi danno 11,38%. Da qui in avanti vale il quantile esatto, salvo dove è scritto 1,96.
- Con una sola lettura, «a 1 anno» e «a 3 anni» sono **due disegni terminali distinti**: la tabella non dice quante candidate si fermerebbero prima durante un giro di più anni.
- Nella sezione C il numero di trade equivalenti è arrotondato una sola volta alla fine; è una convenzione sull'informazione, non il numero di trade osservabili.
- Il rapporto di Wald (62,6% e 37,1%) non dà la probabilità di promozione entro la scadenza con il bootstrap; raggiungere il bordo inferiore non equivale a U < +0,10 R.
- Sezione E: secondo il DGS (articolo, p. 386) lo Sharpe 1,42 esclude i costi di transazione. [VERIFICATO da Claude sul testo il 09/12: «Note that we do not consider transaction costs», `laboratorio/ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md`]
- **Esito del DGS:** con un massimo di 12 mesi e il criterio «promozione corretta ≥ 50% a +0,25 R nello scenario prudente», I-03 sul solo oro va tenuta in osservazione. Decisione del titolare.

## Paniere per famiglie (messaggio 30, DGS-34)

- Calcolo: `paniere_famiglie.py` e `paniere_famiglie_output.txt`. Riprodotto dal DGS (DGS-34 §1) e ricontrollato da Claude: (m, W, B) = (11, 28, 82) per le materie prime e (24, 74, 478) per il paniere misto.
- **Soglie verificabili [CALCOLATO, Claude e DGS]:**
  - per il 50% a 12 mesi servono 1.537 trade equivalenti con σ 1,00 o 2.401 con σ 1,25, cioè 6,78 o 10,59 mercati effettivi;
  - nel paniere misto, con ρ_dentro 0,3, la correlazione media fra famiglie deve stare sotto **0,081** (σ 1,00) o **0,017** (σ 1,25);
  - con frequenza prudente 0,7 e σ 1,25 servono 13,61 mercati effettivi, più dei 12,47 dello scenario migliore.
- **Tetto:** con pesi uguali e quote di famiglia stabili q_g, il limite è 1 / [ρ_fra + (ρ_dentro − ρ_fra)·Σ q_g²]; con ρ_dentro ≥ ρ_fra il tetto è al più 1/ρ_fra.
- **Altri flussi indipendenti** (stesso schema): 2 → 18,6%; 3 → 25,6%; 7 → 51,3%; 11 → 70,5% (σ 1,00).
- Le correlazioni sono ipotesi. Il dato che può cambiare il giudizio è la dispersione del risultato netto di un paniere eseguibile, a rischio prefissato (DGS-34).
