# Legenda delle sigle e delle numerazioni

**Documento vivo** · 16/12/2026 · custode: la Regia (ORG-5). Una sola legenda per tutto il progetto: chi trova una sigla che qui manca la segnala in una richiesta di unione. Le parole del mestiere (aspettativa, carry, duration…) sono nel [`GLOSSARIO.md`](GLOSSARIO.md).

## 1. Numerazioni del governo

| Scrittura | Che cos'è | Dove |
|---|---|---|
| **D-nn** (D-01…D-72) | Decisione presa dal titolare | `governance/DECISIONI.md` |
| **DA-nn** | Decisione aperta, ancora da prendere | `governance/DECISIONI-APERTE.md` |
| **SD-nn** | Scheda di decisione preparata dalla Regia per il titolare | `governance/SCHEDE-DECISIONE-REGIA.md` |
| **PRO-nn** | Proposta di modifica a una regola vigente, preparata dalla Regia | come sopra |
| **v2.xx** | Versione del registro delle modifiche: una voce per ogni lavoro unito | `governance/REGISTRO-MODIFICHE.md` |
| **v2.NN** | Voce scritta in una richiesta di unione, ancora senza numero: la Regia lo mette dopo l'unione | descrizione della richiesta |
| **#nnn** (#1…#164) | Difetto del registro dei difetti. Il cancelletto con il numero, senza altre parole, è **sempre** un difetto | `laboratorio/REGISTRO-DIFETTI.md` |
| **richiesta n** | Richiesta di unione su GitHub (in inglese *pull request*). Si scrive sempre con la parola, mai `#n` | GitHub |
| **CT-n** | Compito dell'arretrato: è il numero della issue su GitHub | GitHub, issue |
| **ORG-n, VET-n** | Consegne del mandato della Regia: organizzazione e vetrina | `piano/MANDATO-REGIA-E-VETRINA.md` |

## 2. Revisori e messaggi

| Scrittura | Che cos'è | Dove |
|---|---|---|
| **DGS** | Direttore generale della sicurezza: la revisione di metodo e statistica fatta con ChatGPT dal titolare. Non vede il repository | — |
| **DGS-nn** | Parere numerato del DGS | `collaborazione/da-chatgpt/` |
| **MESSAGGIO-nn** | Messaggio numerato della Regia al DGS o a Gemini, portato dal titolare | `collaborazione/da-claude/` |
| **G-AAAAMMGG-NN** | Rapporto di Gemini, il revisore indipendente | `collaborazione/da-gemini/`, rami `rev/gemini-*` |
| **R-CLAUDE-…** | Revisione di Claude dei materiali di Gemini | `collaborazione/revisione-materiali-gemini/` |
| **C-nn** | Punto di una contestazione a un rapporto | `collaborazione/da-claude/` |

## 3. Idee, schede e prove

| Scrittura | Che cos'è | Dove |
|---|---|---|
| **I-nn** (I-01…I-10) | Idea di strategia nel catalogo, solo scritta | `laboratorio/ipotesi/CATALOGO-IDEE-D67.md` |
| **H-nnn** | Scheda d'ipotesi: un'idea scritta con regole esatte, da sigillare. Il modello in vigore è H-003 | `laboratorio/ipotesi/` |
| **Famiglia F1, F2…** | Famiglia di meccanismo di un'idea nel catalogo. **Attenzione:** F1–F7 nello `STANDARD.md` §1 sono invece i ranghi delle fonti; il contesto dice quale | catalogo; `STANDARD.md` §1 |
| **E-nnn** | Esplorazione registrata (che cosa si è guardato, quando) | `laboratorio/studi/REGISTRO-ESPLORAZIONI.md` |
| **T-nnn** | Operazione del catalogo delle operazioni di una prova | `laboratorio/ipotesi/CATALOGO-OPERAZIONI-P001.md` |
| **STR-nnn** | Strategia dei materiali di Gemini (versione V3.1), storica | `governance/DECISIONI-APERTE.md` |
| **IA-02** | Il collaudo del metro del verdetto su dati inventati | `governance/DECISIONI.md`, D-31 |
| **N** | Numero di prove fatte: ogni prova lo fa crescere e alza la soglia per tutte | registro delle prove della macchina |
| **R** | R-multiplo: il risultato di un'operazione diviso per il rischio iniziale. «+0,20 R» è una soglia del metodo, non un rendimento promesso | `GLOSSARIO.md` |

## 4. Il progetto del banco di prova sul futuro

| Scrittura | Che cos'è |
|---|---|
| **B1–B12** | I dodici pezzi del giudice sul futuro |
| **M-01…M-52** | I modi in cui il giudice può fallire, con il loro rimedio |
| **V1–V7** | Le vie d'uscita al problema della potenza |
| **G1–G12** | Le proprietà che il giudice deve garantire |

Fonte: `piano/BANCO-PROVA-FUTURO-PROPOSTA.md` (proposta, non in vigore).

## 5. Metodo e qualità

| Scrittura | Che cos'è | Dove |
|---|---|---|
| **E1–E7** | Livelli di evidenza di un'affermazione | `STANDARD.md` §2 |
| **F1–F7** | Ranghi delle fonti, dal paper all'opera divulgativa | `STANDARD.md` §1 |
| **V, V-sec, C, X** | Stato di una fonte: letta, confermata di seconda mano, citata a memoria, non trovata | `STANDARD.md` §3 |
| **L1–L5** | Livelli di padronanza di una competenza | `STANDARD.md` §5 |
| **[VERIFICATO], [CALCOLATO], [SIMULATO], [ESEMPIO]…** | Classi di contenuto: dicono da dove viene un'affermazione o un numero | `STANDARD.md` §8; [CALCOLATO], [DEDOTTO], [OPINIONE] e REGOLA vengono dal mandato della Regia (§11) e si usano nella vetrina |
| **Q-nn** | Domanda aperta della formazione | `glossario/DOMANDE-APERTE.md` |
| **Giro contato** | Verifica indipendente della macchina; ne servono due puliti di fila (D-56) | `DECISIONI.md` |
| **Mutanti** | Sabotaggi controllati del codice: se le prove non se ne accorgono, le prove sono deboli | `CONTINUITA.md` |
| **CI** | Le prove automatiche che GitHub esegue a ogni modifica, su due versioni di Python | `.github/workflows/` |
| **TDD** | Si scrive prima la prova che fallisce, poi il codice | `CONTINUITA.md` |
| **Gate n** | Cancello di un piano passato (per esempio Gate 2, i dati); oggi si parla di cancelli e decisioni | fotografie in `piano/` |

## 6. Guardian e demo

| Scrittura | Che cos'è | Dove |
|---|---|---|
| **G0** | Il Guardian nella versione consultiva: calcola, avvisa, registra; non blocca | `guardian/LEGGIMI.md` |
| **D2** | La prova di riconciliazione del Guardian con il conto demo | `guardian/PROCEDURA-D2-RICONCILIAZIONE-DEMO.md` |
| **P-nn** | Regola personale del titolare per il Guardian | `guardian/regole/regole_personali.toml` |
| **FTMO** | Una società che finanzia trader con regole di rischio proprie; le sue regole sono nel Guardian | `guardian/regole/` |

## 7. Mercati e dati

| Scrittura | Che cos'è |
|---|---|
| **XAUUSD** | Oro contro dollaro: il primo mercato su cui si mette alla prova la macchina |
| **BID, ASK** | Prezzo a cui si vende e prezzo a cui si compra; la differenza è lo spread |
| **ORB** | *Opening range breakout*: la rottura del range d'apertura, l'idea di H-002 |
| **DSR** | *Deflated Sharpe ratio*: il rapporto di Sharpe corretto per il numero di prove (Bailey e López de Prado, 2014) |
| **Sviluppo, riserva** | La storia che si può guardare per costruire, e quella che si apre una volta sola per giudicare |
