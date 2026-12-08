# Riconciliazione di E-001 con il registro delle prove · 09/12/2026 (notte) · PROPOSTA di Claude

**Richiesta.** DGS-30 §4 e DGS-31 §5: collegare E-001 alle coppie di sessioni effettivamente confrontate e alle voci del registro delle prove, applicando l'unità di conteggio senza contare due volte.

**Cosa non è stato fatto.** Nessun registro è stato modificato. Nessun dato è stato letto: solo codice e documenti già nel repository. Nulla di questo documento vale finché il titolare non lo approva.

## 1 · Fatti verificati

| Fatto | Prova |
|---|---|
| Il solo registro delle prove valido è `brain/laboratorio/registro_prove.json` | `esecuzione/esegui_h002.py:41` («#86: il solo registro valido»), `esecuzione/avvio.py:33` |
| **Quel file non esiste e non è mai esistito** nella storia del repository | `git log --all -- brain/laboratorio/registro_prove.json` non restituisce nulla; `CONTINUITA.md:413` |
| Lo strumento di sigillo è pronto ma non va eseguito sul registro vero senza una decisione del titolare | `esecuzione/sigillo.py:9` |
| Schema `registro-prove/1`: `prove` (ruolo «selezionabile», una per variante dichiarata al sigillo, id `ipotesi/variante`), `sigilli`, `esecuzioni`. **N = prove selezionabili di tutte le ipotesi.** Le esecuzioni non entrano in N. **Non c'è un posto per le esplorazioni** | `esecuzione/sigillo.py:1-8`, `:79-81`, `:105-106` |
| `trial_registry.json` è un registro ereditato e non vale (D-34). È vuoto | `verdetto/verdetto_d31.py:47`; `total_trials` = 0 |
| Regola scritta: «N = tutte le prove selezionabili del registro (H-002 compresa) **più i tagli esplorativi usati dall'ipotesi** (§0)»; «Ogni taglio usato conta in N» | `ipotesi/MODELLO-SCHEDA-H-003.md` §7 e §0 |
| H-002 non è mai stata sigillata: è parcheggiata, ed esce solo su dati successivi al 12/11/2026, sigillata prima e contata in N | `CONTINUITA.md:258` |
| La scheda I-03 conta oggi «E-001» come un blocco unico, senza dire quanti tagli | `ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md:69` |

**[DEDOTTO]** E-001 non ha un identificativo nel registro delle prove perché il registro non esiste ancora e il suo schema non prevede le esplorazioni. Le esplorazioni entrano in N **per ipotesi**, attraverso la scheda (§0 e §7). Il rischio di doppio conteggio nascerebbe solo se un giorno le esplorazioni entrassero anche nel registro, che conta N per tutte le ipotesi insieme.

## 2 · Inventario dei tagli di E-001

Ricavato dal codice di `studi/studio_sessioni.py` (commit dei risultati `9f47272`). Periodo: dal 13/11/2025 al 12/11/2026, sviluppo. Famiglie secondo l'elenco chiuso di D-68.

| Id proposto | Taglio | Dove nel codice | Confronti | Famiglia | Pertinente a I-03? |
|---|---|---|---|---|---|
| E-001/T1 | Per ora italiana: escursione, movimento netto con e senza segno, volume, ora del massimo e del minimo del giorno | `studio_ore`, r. 93 | fino a 24 ore | F4 (stagionalità oraria) per il netto con segno; il resto è descrittivo | No: misura medie per ora, non il rendimento condizionato al segno della giornata |
| E-001/T2 | Per sessione (Tokyo, Londra, New York): escursione, netto, efficienza, quota del giorno | `studio_sessioni`, r. 125-139 | 3 sessioni | F4 / descrittivo | No |
| **E-001/T3a** | **Stessa direzione: Londra dopo Tokyo** | r. 129, 142-144 | 1 | **F2 (momento)** | **Sì, stessa famiglia** |
| **E-001/T3b** | **Stessa direzione: New York dopo Londra** | r. 129, 142-144 | 1 | **F2 (momento)** | **Sì, stessa famiglia** |
| E-001/T4 | New York, dopo la chiusura di Londra, oltre il massimo o il minimo di Londra | r. 145-150 | 1 (4 esiti) | F1 (rottura) | No |
| E-001/T5 | Dimensione delle candele a 1, 5 e 15 minuti | `studio_timeframe` | descrittivo | — | No (solo costi) |
| E-001/T6 | Compressioni: 12 candele da 5 minuti sotto 0,5 × la mediana dei 20 giorni, esito nelle 12 dopo | `studio_compressioni`, r. 195 | 1 configurazione | F1 | No |

Il confronto con le direzioni casuali è un controllo, non un taglio.

## 3 · Proposta

1. **Identificativi.** Si assegnano gli id E-001/T1…T6 della tabella. Si annotano nel registro delle esplorazioni, accanto alla riga di E-001.
2. **Conteggio per I-03.** Entrano in N **i due tagli F2** (E-001/T3a e T3b), non E-001 come blocco e non tutti i tagli. L'intervallo dal 13/11/2025 al 12/11/2026 si dichiara «sviluppo già osservato per F2» (DGS-30). Gli altri tagli sono di famiglie diverse e non hanno orientato la scelta di I-03, che viene da una fonte pubblicata. Restano dichiarati come esposizione, senza contarli.
   - **Alternativa più prudente:** contare tutti i confronti di E-001 (circa 30: una riga per ogni ora con dati, più 3 sessioni, 2 coppie, 1 rottura e 1 compressione). Non è coerente con il §7, che conta i tagli «usati dall'ipotesi».
3. **Dove si conta.** N di un'ipotesi = prove selezionabili del registro (tutte le ipotesi) + tagli esplorativi elencati nella sua scheda. Un taglio non va mai in entrambi i posti. Le esplorazioni restano fuori dal registro finché il suo schema non avrà un ruolo separato per loro. Quel cambiamento è un requisito nuovo, da proporre dopo i giri D-56, non stanotte.
4. **Testo della scheda I-03, §7** (da cambiare solo dopo l'approvazione): «N: prove selezionabili del registro unico più i due tagli F2 di E-001 (E-001/T3a, E-001/T3b)». «H-002 compresa» si legge come «se e quando H-002 sarà sigillata».

## 4 · Effetto e punto aperto

- **[CALCOLATO]** Oggi il registro ha 0 prove. Con k varianti dichiarate al sigillo di I-03, N per I-03 diventerebbe k + 2.
- **[DA VERIFICARE]** Come N cambi il metro. D-31 fissa la quota del 2,5% per coda solo alla prima apertura con una variante. Il modello H-003 §0 dice che «una famiglia già provata rende il metro più severo per le nuove varianti», ma non dice di quanto. Lo chiederei al DGS prima del sigillo.

## 5 · Decisioni chieste

**Al titolare, sentito il DGS:** approvare i punti 1–3. Dopo l'approvazione, Claude aggiorna il registro delle esplorazioni e il §7 della scheda I-03.
