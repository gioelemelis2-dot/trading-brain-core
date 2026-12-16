# Regole della prova sul futuro · BOZZA di Claude · 09/12/2026

**Perché.** D-69, punto 2: prima della prima prova in avanti confermativa (D-46) si fissano per iscritto scadenza e data terminale, budget d'errore e sua ripartizione fra le candidate, regole di lettura, trattamento degli inconclusivi. Iter previsto da D-69: bozza di Claude, parere del DGS, approvazione del titolare.

**Stato.** Bozza. I valori segnati [DA FISSARE] sono scelte del titolare. La base è la proposta di DGS-33 (12 mesi, lettura intermedia di sola futilità, lettura finale, ammissione al 50%), **non ancora decisa**. **Aggiornamento del 16/12:** confronto con una scadenza di 24 mesi e letture ogni 3 mesi in `laboratorio/studi/risultati/prova_futuro_due_anni.md` (proposta di Claude, non decisa). Sguardo quotidiano, intervallo valido in ogni momento e analisi cieca: `laboratorio/studi/risultati/come_si_valida_sul_futuro.md` (proposta di Claude, non decisa).

**Strumento di prova.** `laboratorio/prova_futuro/disegno.py` calcola le probabilità di ogni esito per un disegno dato. È scritto in TDD: 18 test, con un riferimento indipendente trade per trade (`laboratorio/tests/test_disegno_prova_futuro.py`). Mutanti 24 su 24 uccisi su Python 3.13 e 3.9. Le tabelle sotto sono in `laboratorio/prova_futuro/tabella_disegno_output.txt` (uscita identica su 3.13 e 3.9). **Modello:** trade indipendenti, approssimazione normale. Il metro vero (bootstrap a blocchi di D-31) va riprovato con la taratura prima dell'uso.

## 1 · Le regole proposte

1. **Scadenza.** 12 mesi al massimo dalla data d'inizio. La data terminale si scrive prima del via. [DA FISSARE: data d'inizio]
2. **Letture prefissate.** Due sole:
   - **a 6 mesi, sola futilità.** Ci si ferma se la potenza condizionale è sotto una soglia [DA FISSARE: proposta 10%]. La potenza condizionale è la probabilità di promuovere alla fine, dati i trade già visti e supponendo i restanti alla media di riferimento +0,25 R. Se i trade sono meno di un minimo [DA FISSARE], non ci si ferma. **A 6 mesi non si promuove mai.**
   - **a 12 mesi, lettura finale** con il metro di D-31: promossa se L > +0,20 R, bocciata se U < +0,10 R, altrimenti inconclusiva.
3. **Etichette.** Una corsa fermata a 6 mesi resta «fermata per futilità»: non è «bocciata» (DGS-33). Il Guardian può fermare il sistema in ogni momento per sicurezza; un fermo di sicurezza non è un verdetto.
4. **Budget d'errore.** Una sola occasione di falsa promozione per candidata, alla lettura finale. La ripartizione fra candidate è una scelta [DA FISSARE] (§3).
5. **Inconclusivi.** L'etichetta resta. La scadenza non si allunga dopo aver visto i dati. Un nuovo orizzonte si delibera prima di una nuova prova, che conta in N con la sua quota e la tracciatura dei dati già visti (DGS-33). Con evidenza inconclusiva non si dichiara «demo favorevole» ai fini economici (D-69, punto 3).
6. **Ammissione.** Entrano solo candidate con fattibilità prudente documentata ≥ 50% di promozione a +0,25 R entro la scadenza, alla quota assegnata (proposta DGS-33).

## 2 · Che cosa fanno queste regole [CALCOLATO]

Lettura intermedia a 6 mesi, finale a 12 mesi, σ = 1 R, minimo di 100 trade a 6 mesi (valore d'esempio).

**Disegno ammissibile** (50% a +0,25 R: 1.537 trade in 12 mesi, per esempio un paniere con circa 6,8 mercati effettivi):

| Media vera | Senza lettura intermedia: promossa / bocciata | Con futilità al 10%: fermata a 6 mesi / promossa / inconclusiva | Durata attesa |
|---|---|---|---|
| 0 | 0,00% / 97,50% | 100,00% / 0,00% / 0,00% | 6,00 mesi |
| +0,20 R (confine) | 2,50% / 0,00% | 54,10% / 2,46% / 43,45% | 8,75 mesi |
| +0,25 R | 50,01% / 0,00% | 9,98% / **49,51%** / 40,51% | 11,40 mesi |
| +0,30 R | 97,50% / 0,00% | 0,38% / 97,34% / 2,28% | 11,98 mesi |

**Frequenza del catalogo** (18,9 trade al mese, 227 in 12 mesi: oggi I-03 sul solo oro):

| Media vera | Senza lettura intermedia: promossa | Con futilità al 10%: fermata a 6 mesi / promossa | Durata attesa |
|---|---|---|---|
| 0 | 0,00% | 99,90% / 0,00% | 6,01 mesi |
| +0,25 R | 11,38% | **66,39% / 9,59%** | 8,02 mesi |
| +0,35 R | 61,79% | 26,11% / 55,70% | 10,43 mesi |

**[DEDOTTO] Che cosa si vede.**
1. **Sul disegno ammissibile la futilità funziona come previsto da DGS-33.** Ferma a 6 mesi tutte le candidate senza vantaggio e costa solo mezzo punto di promozione a +0,25 R (da 50,01% a 49,51%).
2. **Su un disegno poco potente la stessa regola fa danni.** Con l'11% di potenza ferma a 6 mesi due candidate vere su tre. È una ragione in più per il criterio d'ammissione al 50%: la regola di futilità è sensata solo insieme a lui.
3. **La futilità non aumenta mai le promozioni false.** Al confine +0,20 R si resta al 2,5% o sotto (verificato dai test, per ogni soglia).
4. **Effetto sulle etichette.** Con la futilità, le candidate senza vantaggio finiscono quasi tutte «fermate per futilità» e quasi mai «bocciate» (senza lettura intermedia: 97,5% bocciate). Se il titolare vuole che una candidata nulla risulti «bocciata», serve una regola esplicita: oggi non c'è. [DA FISSARE]
5. **Soglia più alta, più tempo risparmiato, più potenza persa.** Sul disegno ammissibile, a +0,25 R: futilità al 5% → 49,89% promosse; al 10% → 49,51%; al 20% → 48,01%. A media 0 la durata è 6 mesi in tutti e tre i casi.

## 3 · Ripartizione del budget d'errore [CALCOLATO]

Disegno ammissibile, σ = 1 R, senza lettura intermedia. Se più candidate corrono insieme, ognuna riceve una quota più piccola e le servono più trade (trade minimi, arrotondati per eccesso; i valori esatti sono nel file d'uscita):

| Quota per candidata | Promossa a +0,25 R con 1.537 trade | Trade per il 50% | Trade per l'80% |
|---|---|---|---|
| 2,5% (prima candidata; D-38 con j = 1) | 50,01% | 1.537 | 3.140 |
| 0,833% (D-38 con j = 2: 5%/6) | 33,22% | 2.293 | 4.188 |
| 0,417% (D-38 con j = 3: 5%/12) | 24,89% | 2.785 | 4.844 |
| 0,25% (2,5% diviso fra 10 candidate) | 19,86% | 3.152 | 5.326 |

**Opzioni [DA FISSARE]:**
- **(a) 2,5% per candidata,** con N tracciato. L'errore complessivo cresce con il numero di candidate.
- **(b) Un budget complessivo diviso in parti uguali** fra le candidate che corrono insieme.
- **(c) Una regola di spesa come D-38** (5% totale, α_j = α/[j(j+1)]): la prima candidata riceve la quota più ampia.

D-38 oggi vale per la riserva, non per la prova sul futuro: applicarla qui sarebbe una decisione nuova.

## 4 · Che cosa resta da fare prima del via

1. Titolare: le scelte [DA FISSARE] dei §1–§3.
2. DGS: parere sulla bozza, in particolare sulla soglia di futilità, sul minimo d'informazione e sull'etichetta delle candidate nulle.
3. Claude: provare le stesse regole con il metro vero di D-31 (bootstrap) su mercati sintetici, come nella taratura, perché il calcolo qui usa l'approssimazione normale. Le «frontiere sequenziali validate» chieste da D-69 richiedono questa prova.
4. La scheda di ogni candidata riporta il proprio calcolo con la propria frequenza, dispersione e quota.
