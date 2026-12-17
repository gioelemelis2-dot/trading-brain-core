# Scheda di stato del progetto

**Aggiornata:** 16/12/2026, fine della prima sessione della Regia · **a cura di:** la Regia, che sola la riscrive ([`collaborazione/LINE-UP.md`](../collaborazione/LINE-UP.md) §4). Una pagina, **riscritta per intero** e mai allungata (STANDARD §11). La versione precedente, del 26/11, è in [`archivio/STATO-PROGETTO-20261126.md`](../archivio/STATO-PROGETTO-20261126.md); la storia completa è nel [registro delle modifiche](REGISTRO-MODIFICHE.md) e in git.

## Dove siamo, in tre frasi
- La **macchina che giudica una strategia** ha chiuso il lotto di correzioni del giro contato 1 (#158–#164) e ha il contratto H-003 versione 2 (D-72). Sta preparando il **nuovo candidato** per il giro contato 2: campagna dei mutanti avviata il 16/12.
- **Nessuna idea ha superato lo screening** e la riserva di verifica non è mai stata letta. La prima candidata è I-03 (momento intraday), con la scheda in bozza.
- La **demo automatica su cTrader** è decisa (D-66, D-70) ma non si scrive codice di esecuzione prima della fine dei giri D-56 e della prima strategia.

## I cantieri
| Cantiere | Stato al 16/12 | Prossimo passo | Fonte |
|---|---|---|---|
| 1 · Governo | Decisioni D-01…D-72 (ultima il 14/12) | Ratificare le scelte su delega del 16/12 (sotto) | `DECISIONI.md` |
| 2 · Formazione | Modulo 2, unità 2.1 (L2.1–L2.6) in verifica; ferma dal 18/11 | Riparte dopo il primo verdetto (scelta su delega) | `moduli/m02-macro/` |
| 3 · Ricerca | Catalogo D-67 v0.1, 10 idee; ordine D-68: I-03, poi I-04 e I-02. Scheda I-03 aggiornata il 16/12 con le regole FTMO | Scelte del titolare elencate nella scheda I-03 (stato, §3, §5, seconda assegnazione cieca) | `laboratorio/ipotesi/` |
| 4 · Macchina | Giro contato 1 su `f72acf6` **non pulito** (09/12, 7 difetti #158–#164), tutti corretti sul ramo (v2.71–v2.74), da riverificare al giro 2. CI verde su `538a2a7`: 36 suite, 993 prove per versione. Campagna di 777 mutanti in corso | Chiudere la campagna, congelare il nuovo candidato, giro contato 2 | `REGISTRO-MODIFICHE.md` v2.77; `laboratorio/REGISTRO-DIFETTI.md` |
| 5 · Demo e Guardian | Guardian G0 consultivo; D2 da fare sul profilo cTrader (D-70); automazione in demo decisa (D-66) | Iscrizione alla demo cTrader e all'Open API (incarico del 12/12) | `guardian/`; `DECISIONI.md` D-66, D-70 |
| 6 · Revisioni | Gemini: giro contato 1 consegnato e verificato (09/12). DGS: DGS-35 e DGS-36 archiviati (12/12) | Mandato del giro contato 2 a Gemini, dopo il congelamento | `collaborazione/` |
| 7 · Vetrina | Stato «candidata», unita nel ramo vivo il 17/12 (richiesta 5): sette letture del risk manager, l'ultima senza rilievi importanti | Lettura del collaboratore A (CT-9, guida in `vetrina/LETTURA-COLLABORATORE-A.md`), parere del DGS (messaggio 34), approvazione finale del titolare; manca la prova con un vero lettore di schermo | `vetrina/index.html`, `vetrina/README.md` |
| Piani di ripiego (Regia) | Piano B e piano C, versione 2, proposti (richiesta 15, unita il 17/12) | Schede SD-12…SD-17 e messaggio 35 al DGS | `piano/PIANO-B-E-PIANO-C.md` |
| Coordinamento (Regia) | Line-up, corsie, regole di coordinamento e legenda delle sigle (richiesta 4, unita il 17/12); arretrato nelle issue CT-6…CT-11 | Richieste 3, 1, 2 unite il 16/12; 4, 5 e 15 il 17/12 | `collaborazione/LINE-UP.md`, `COORDINAMENTO.md` |

## Contatori
| Cosa | Valore | Fonte |
|---|---|---|
| Decisioni prese | 72 (D-01…D-72) | `DECISIONI.md` |
| Difetti registrati | 164; alcuni minori o di contorno restano aperti (per esempio #92, #116, #121) | `laboratorio/REGISTRO-DIFETTI.md` |
| Giri contati puliti (D-56) | 0 su 2 richiesti; stop dopo 4 giri | D-56; giro 1 del 09/12 |
| Riserva di verifica | mai letta (D-65) | D-38, D-65 |
| Idee nel catalogo | 10 (6 studiabili, 4 in attesa di banco); nessuna oltre la scheda | `CATALOGO-IDEE-D67.md` |

**Piani di ripiego (16/12, proposta):** con le regole e le idee di oggi il piano A non arriva a un verdetto entro il 2027; il piano B (paniere di mercati) e il piano C (salvare il metodo), con i segnali scritti prima, sono in [`piano/PIANO-B-E-PIANO-C.md`](../piano/PIANO-B-E-PIANO-C.md) (richiesta 15), in attesa delle schede SD-12…SD-17.

## Decisioni del titolare del 16/12

SD-01 (richieste 3, 1, 2 unite), SD-02 (repository privato con GitHub Pro: passaggio e protezioni da fare, CT-8), SD-05 (direzione visiva «tavola d'impianto»), SD-11 (obiettivo economico presentato come soglia del metodo e desiderio del titolare). Dettagli in [`SCHEDE-DECISIONE-REGIA.md`](SCHEDE-DECISIONE-REGIA.md).

## Scelte prese su delega del titolare (16/12)
Il 16/12 il titolare ha dato a Claude carta bianca sull'organizzazione, con tre limiti: **non toccare il codice, non guardare lo storico, non invalidare le regole**. Su questa delega:
1. **Struttura a sette cantieri** (risposta a DA-05): logica, senza spostare file; descritta nel [README](../README.md).
2. **Un solo registro per conteggio:** le verifiche sulla riserva (N del metro D-31) si contano solo nel **registro delle prove della macchina**; le prove sul futuro in demo solo nel **registro delle prove in demo** del titolare, finché non ne esiste uno nel repository. Sono due conteggi distinti; la ripartizione del budget d'errore fra i due spetta alle regole della prova sul futuro (D-69 punto 2).
3. **Formazione** ferma fino al primo verdetto, per non disperdere il lavoro.
4. **Rami propri per tutti** e **registro delle modifiche scritto solo dalla Regia**, con la voce nella descrizione di ogni richiesta (`collaborazione/COORDINAMENTO.md` §5–§6).

Le decisioni che aspettano il titolare sono in [`SCHEDE-DECISIONE-REGIA.md`](SCHEDE-DECISIONE-REGIA.md).

Nessuna di queste scelte cambia una decisione D-nn. Il titolare può ratificarle come D-73 o cambiarle.

## Cosa manca per il primo accesso reale alla riserva, in ordine
1. Campagna dei mutanti sul candidato, poi congelamento (D-65 per il precedente).
2. Due giri contati puliti secondo D-56.
3. Repository privato con GitHub Pro e protezione dei rami (DA-39, deciso con SD-02, CT-8), poi l'unione in `main`: oggi tutto il lavoro è sul ramo `feat/esecutore-h002`.
4. Scheda H-003 di I-03 sigillata, con la potenza calcolata, e le date della riserva (D-38).
