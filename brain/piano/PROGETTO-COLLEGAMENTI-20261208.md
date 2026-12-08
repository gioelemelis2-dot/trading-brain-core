# Progetto dei collegamenti: notifiche, dati di mercato, connettori di Claude · 08/12/2026 · PROPOSTA di Claude

**Che cos'è.** Il progetto scritto chiesto dal titolare l'08/12. Le risposte del titolare: app da collegare = notifiche sul telefono, grafici e dati di mercato, connettori di Claude; lavoro di adesso = progetto scritto, senza codice d'esecuzione. **Non è una decisione:** le scelte segnate [DECIDE IL TITOLARE] restano sue, con il parere del DGS.

**Vincoli che questo progetto rispetta** (letti in `governance/DECISIONI.md` l'08/12):
- **D-66:** nessun codice che manda ordini prima della fine dei giri D-56 e della prima strategia. Qui non c'è codice: solo progetto e prove da fare.
- **D-29:** il periodo di verifica sigillato (2005 → circa 31/10/2023) non lo guarda nessuno: né dati, né grafici, né TradingView. **Ogni collegamento ai dati e ai grafici deve rispettarlo.**
- **D-33:** niente lavoro sui dati veri per le strategie prima della certificazione della macchina.
- **D-14 e D-16:** nessuna operazione reale; il Guardian sul reale resta consultivo.
- **Sicurezza e riservatezza:** solo conti demo; nessuna credenziale in chat; nome, email e numeri di conto mai nei commit né verso servizi esterni.

**Etichette:** [VERIFICATO] = controllato oggi con lo strumento indicato; [DA VERIFICARE] = fatto esterno che non ho controllato; [PROPOSTA] = scelta mia, da approvare.

## 1. Il principio: due tipi di collegamento, separati

| | Collegamenti di **lavoro** | Collegamenti di **trading** |
|---|---|---|
| A che cosa servono | Far arrivare a Claude, Gemini e al DGS file, relazioni, esiti delle prove; avvisare il titolare che c'è qualcosa da guardare | Segnali, avvisi del Guardian, notifica a ogni ordine sulla demo (D-66, protezione 4) |
| Chi li fa funzionare | I connettori delle chat e le sessioni di Claude | **Codice deterministico** che gira su una macchina, provato in TDD |
| Se si rompono | Si perde tempo | Si perde il controllo di un ordine |
| Regola [PROPOSTA] | Possono dipendere da una chat | **Non devono dipendere da nessuna chat di IA**: se Claude, Gemini o ChatGPT non rispondono, avvisi e blocchi funzionano lo stesso |

**Parere del DGS (DGS-31 §6, 08/12): favorevole al §1 e al §3.a**, sui principi riassunti da Claude; il testo integrale non l'ha esaminato.
- **Prova di accettazione proposta per il §1:** rendere indisponibile la chat durante un segnale sulla demo, poi verificare l'esito previsto, il registro, la notifica e la riconciliazione con il broker.
- **Dipendenze:** se manca una dipendenza essenziale, il sistema registra il blocco e lo rende visibile al titolare.

## 2. Notifiche sul telefono

### 2.a Notifiche di lavoro (si possono fare subito)
- **Cosa:** «relazione di Gemini arrivata su GitHub», «test automatici rossi», «messaggio del DGS da incollare».
- **Come [PROPOSTA]:** un'attività pianificata di Claude (un controllo al giorno, all'ora che sceglie il titolare). Legge GitHub, cioè gli esiti dei test e i rami `rev/gemini-*`, e manda una notifica tramite l'app Claude con l'esito e la prova: il numero del lavoro e l'hash del commit.
- **Prova di accettazione:**
  - una settimana di controlli;
  - ogni notifica confrontata con lo stato reale di GitHub;
  - nessuna notifica falsa e nessuna mancata.
- **Limite:** dipende dalle sessioni di Claude. Va bene solo per il lavoro.

### 2.b Notifiche di trading (si progettano ora, si costruiscono dopo D-56)
Requisiti [PROPOSTA]:
1. **Contenuto minimo:**
   - strategia, lato, ingresso, stop, target, lotto;
   - esito del Guardian;
   - ora del server e ora italiana;
   - identificativo del segnale nel registro.
   **Mai** il numero di conto né il nome.
2. **Conferma di consegna:** il registro scrive «inviata» e, se il canale lo permette, «consegnata». Una notifica non consegnata entro N secondi genera un secondo avviso su un altro canale. [N lo DECIDE IL TITOLARE]
3. **Prova automatica:** a ogni ordine sulla demo corrisponde una notifica nel registro. Se manca, il Guardian blocca il successivo (D-66, protezioni 3 e 4).
4. **Indipendenza:** il canale non passa da una chat di IA.

Canali candidati, **tutti [DA VERIFICARE]** (costi, limiti e affidabilità non li ho controllati):

| Canale | Pro attesi | Dubbi da verificare |
|---|---|---|
| Notifiche native di MetaTrader (MetaQuotes ID nell'app per telefono) | Stanno dentro la piattaforma dove avviene l'ordine | Limiti di frequenza; serve un programma dentro MT4; nessuna conferma di consegna |
| Bot di Telegram | Gratuito, veloce, messaggi strutturati | Un servizio esterno vede il contenuto: niente dati personali nel testo |
| Servizi di notifica dedicati (per esempio Pushover, ntfy) | Priorità e conferma di lettura (dove previste) | Costo, dove passano i dati |
| Email (Gmail) | Già usata | Lenta, si perde fra le altre |

**Proposta:** due canali, uno principale e uno di riserva. Scelta dopo una **prova misurata sulla demo:**
- 50 notifiche di prova per canale;
- si misurano il ritardo (mediana e massimo) e quante arrivano.

[DECIDE IL TITOLARE quali canali provare]

## 3. Grafici e dati di mercato

### 3.a Il problema da risolvere per primo: D-29
TradingView e ogni fonte di prezzi permettono di scorrere indietro fino al periodo sigillato. Un collegamento automatico che chiede «gli ultimi N anni» guarderebbe la verifica senza che nessuno se ne accorga. Regole [PROPOSTA]:
1. **Ogni lettura automatica di dati storici** passa da un controllo di data nel codice. Qualunque richiesta che tocca date prima del 15/11/2023 viene **rifiutata**, con un test che lo prova. `dati/pipeline/partizione_date.py` non basta: divide in blocchi e sigilla dati **già scaricati**, non impedisce a una fonte nuova di chiedere date vecchie (letto l'08/12). Serve quindi un controllo nuovo, in TDD, davanti a ogni fonte.
2. **I grafici per l'occhio del titolare** (TradingView) restano solo visivi (progetto generale del 15/11: «TradingView resta lo strumento per vedere») e solo dal 15/11/2023, come oggi.
3. **Nessun connettore di IA riceve prezzi storici** senza passare dal punto 1.
4. **Integrazioni del DGS (DGS-31 §6):**
   - il limite di data vale **prima** della richiesta alla fonte, anche per lo storico automatico, la paginazione e i recuperi dopo un'interruzione;
   - l'intervallo **effettivamente restituito** si controlla di nuovo prima dell'uso;
   - se un connettore non si può limitare a monte, serve una sorgente già partizionata;
   - per notizie, calendari e serie riviste conta il **momento in cui quella versione era conoscibile**, non la data dell'evento: una revisione successiva non può alimentare un segnale simulato prima. Il primo filtro protegge il perimetro dei dati, il secondo la causalità.

### 3.b Quale fonte per quale uso

| Uso | Fonte [PROPOSTA] | Perché |
|---|---|---|
| Sviluppo e verifica delle strategie | Dukascopy BID/ASK al minuto (come oggi) | Già scaricata, controllata dal manifesto e dalla regola R+ |
| Segnali sulla demo | **I prezzi del broker che esegue** (FP Markets, dalla piattaforma) | Segnale ed esecuzione devono usare le stesse quotazioni; altrimenti si mescolano due mercati |
| Controllo dei costi | Confronto fra le due fonti negli stessi minuti | È il criterio «aderenza dei costi al backtest» di D-66: la differenza di spread va **misurata**, non supposta |
| Grafici per guardare | TradingView, dal 15/11/2023 | Solo occhio, nessun dato al laboratorio |

**Fatti da verificare prima di scegliere [DA VERIFICARE]:**
- se TradingView offre un accesso ai dati leggibile da un programma per il proprio piano;
- se gli alert via webhook richiedono un piano a pagamento;
- come si leggono i prezzi dalla piattaforma MT4 di FP Markets fuori dal programma, e su quale sistema operativo gira la piattaforma che eseguirà.

**Prova di accettazione [PROPOSTA]:** una settimana di prezzi dal broker (solo lettura, conto demo), confrontati minuto per minuto con Dukascopy:
- quanti minuti mancano da una parte o dall'altra;
- spread mediano per ora;
- differenze di prezzo oltre una soglia fissata prima.

Esito scritto in una ricevuta.

### 3.c Dove gira [DECIDE IL TITOLARE]
Il codice che legge i prezzi e, più avanti, manda gli ordini sulla demo ha bisogno di una macchina sempre accesa. Lo spegnimento del Mac per giorni (08/12) mostra che **il Mac non basta**. Opzioni da valutare con costi verificati: un server sempre acceso (VPS) oppure un computer dedicato. Sulla macchina che esegue ci sono solo le credenziali demo (D-66, protezione 2).

## 4. Connettori di Claude

**Stato [VERIFICATO con l'elenco dei connettori, 08/12/2026]:**

| Connettore | Stato | Uso proposto | Regole |
|---|---|---|---|
| Google Drive | collegato | Scambio di file fra il titolare e Claude: foto della prova D2, relazioni da archiviare, pacchetti per il DGS | Niente dati della riserva né di `dati/reali/`; niente numeri di conto (foto da coprire prima del caricamento); niente credenziali |
| Gmail | **collegamento non completato** | Leggere gli estratti giornalieri del conto demo, se il broker li manda per email [DA VERIFICARE], per la riconciliazione D2 | Solo lettura; i numeri di conto restano fuori dal repository. Per usarlo il titolare completa il collegamento nelle impostazioni dei connettori di claude.ai |
| tradingcalc | collegato | **Secondo calcolo indipendente** delle formule del Guardian (valore del pip, margine, P&L) su casi inventati, come controllo incrociato dei casi d'oro | Solo numeri inventati o già pubblici; mai dati del conto |
| Canva, Lovable | collegati | Nessun uso proposto ora | — |
| GitHub | in uso (strumento `gh`) | Esiti dei test, rami di revisione | Come oggi |

**Altri collegamenti di lavoro possibili [PROPOSTA]:** un'attività pianificata di Claude per il controllo quotidiano (§2.a) e per la lettura dei rami di Gemini appena arrivano.

## 5. Criteri della demo «andata bene» (D-66: da scrivere prima di avviare la demo)

Non li fisso io. La base sta nel piano dopo D-56 (`piano/PIANO-DOPO-D56.md`):
- almeno 100 trade e 3 mesi;
- risultato medio con intervallo;
- perdita massima;
- aderenza di costi ed esecuzione al backtest;
- arresto di Wald.

**Il DGS li ha già proposti** in DGS-29 bis del 04/12 (`collaborazione/da-chatgpt/DGS-20261204-29bis-Riscontro-al-Messaggio-25.md`, §D-66), ricevuto da Claude solo l'08/12. Sono sei condizioni da superare **tutte insieme**:
- durata e denominatore;
- sicurezza operativa, con zero ordini su conti non autorizzati;
- operazioni saltate riconciliate;
- costi ed esecuzione con tolleranza in R fissata prima;
- rendimento e rischio con soglia netta scritta prima;
- arresto di Wald dichiarato.

Le soglie economiche dipendono dalla prima strategia. Il titolare può approvare ora i criteri e mettere i valori nella scheda prima della demo. [DECIDE IL TITOLARE]

**Integrazione da DGS-32 §c (08/12) [PROPOSTA DEL DGS, DECIDE IL TITOLARE].**
- Il verbale della demo separa due giudizi: «Esecuzione demo conforme ai criteri operativi» e «Evidenza sul vantaggio: favorevole / inconclusiva / sfavorevole alla data prevista». Con evidenza inconclusiva non si dichiara «demo favorevole» ai fini economici.
- I minimi di 100 trade e 3 mesi sono il **primo momento di valutazione**, non una prova sufficiente per +0,25 R. [CALCOLATO da Claude, schema normale con trade indipendenti] Con 100 trade e media vera +0,25 R, la probabilità di superare il metro è 7,21% (σ 1,00) e 5,94% (σ 1,25); l'inconclusivo è circa 92,76% e 93,98%.
- La soglia economica non si abbassa alla scadenza. Prima della prima prova in avanti confermativa vanno fissati: orizzonte e data terminale, budget d'errore e sua ripartizione fra le candidate, regole di lettura (una sola lettura finale o frontiere sequenziali validate) e trattamento degli inconclusivi.

## 6. Ordine dei lavori [PROPOSTA]

| Passo | Quando | Codice d'esecuzione? |
|---|---|---|
| 1. Notifiche di lavoro (§2.a) con l'attività pianificata | Subito, dopo il sì del titolare | No |
| 2. Gmail completato e prova di lettura di un estratto demo, se esiste | Subito, se il titolare vuole | No |
| 3. Verifiche dei fatti [DA VERIFICARE] su canali, TradingView, MT4 | Subito | No |
| 4. Controllo di data per le fonti nuove (§3.a), in TDD | Subito: è una protezione, non un'esecuzione | No |
| 5. Prova dei prezzi del broker in sola lettura (§3.b) | Dopo la scelta della macchina (§3.c) | No, ma serve la macchina |
| 6. Notifiche di trading (§2.b) e protezioni D-66 | **Dopo D-56 e la prima strategia** | Sì: solo allora |

## 7. Decisioni del titolare raccolte qui

1. Il principio del §1 (i collegamenti di trading non dipendono da nessuna chat di IA).
2. Le notifiche di lavoro (§2.a): sì o no, a che ora.
3. Quali canali provare per le notifiche di trading (§2.b) e il tempo massimo di consegna N.
4. Le regole su dati e grafici del §3.a.
5. La macchina che esegue (§3.c).
6. Gmail: completare il collegamento o no.
7. Chi scrive i criteri della demo (§5): proposta, il DGS.
