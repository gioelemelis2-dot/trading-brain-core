# Banco di prova sul futuro: il giudice completo · 16/12/2026 · PROPOSTA di Claude

**Richiesta del titolare (16/12/2026, testo integrale):** «sei sicuro che basti la parte giudice? mi sembra riduttiva... non dovrebbe fare molte più cose?» e poi «si. metti tutto nel progetto. lavora in loop fino a quando il giudice è completo nella struttura e hai esplorato tutte le possibilità che lo porterebbero a fallire e quindi tutti i rimedi possibili».

**Che cos'è.** È il progetto, solo scritto, del sistema che deve giudicare una strategia **sul futuro**: con i dati che arrivano ogni giorno dopo il sigillo, prima in simulazione e poi in demo. È anche il catalogo dei modi in cui questo giudizio può sbagliare, ognuno con i suoi rimedi.

**Che cosa non è.** Non decide nulla. Non tocca codice, dati di mercato o regole in vigore. Le scelte segnate **[DECIDE IL TITOLARE]** restano tue, con il parere del DGS. Rispetta in particolare:
- D-14: niente denaro reale;
- D-29: la riserva non la guarda nessuno;
- D-33: niente lavoro sui dati veri per le strategie prima della certificazione;
- D-66 e D-70: nessun codice che manda ordini prima della fine dei giri D-56 e della prima strategia;
- D-69: le regole della prova sul futuro si fissano per iscritto prima del via.

**Etichette** (come in `governance/MODELLO-EPISTEMICO.md`): [CALCOLATO] numero rifatto qui con il calcolo indicato; [DEDOTTO] ragionamento; [PROPOSTA] scelta di Claude da approvare; [DA VERIFICARE] fatto non controllato.

---

## 0 · In una pagina

1. **Il giudice di oggi copre una domanda sola: «c'è un vantaggio, o è fortuna?».** Sul futuro questo non basta. Il giudice completo ha **dodici pezzi** (§2): oggi ne esistono tre in buona parte (sigillo e registro delle prove, metro del verdetto, calcolatore del Guardian) e due in parte (controllo dei dati, simulatori). Gli altri sette sono solo accennati nei documenti.
2. **Il rischio più grande è la lentezza, non un errore di codice (§3).** [CALCOLATO, approssimazione normale] Per avere il 50% di probabilità di promuovere una strategia vera da +0,25 R servono circa **1.537 trade** (σ = 1 R, quota 2,5%). Con I-03 sul solo oro, circa 19 trade al mese, sono **circa 81 mesi, quasi 7 anni**. In 12 mesi la probabilità è dell'**11%** (`piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md` §2). Con il criterio d'ammissione proposto dal DGS (almeno 50% entro la scadenza, DGS-33), **oggi nessuna candidata del catalogo entrerebbe nella prova confermativa sul futuro**. Il DGS l'aveva già intuito: «I-03 sul solo oro in osservazione».
3. **Le vie d'uscita sono quattro, e si combinano (§3.3).** Più trade (paniere di mercati poco legati, quindi motore generico), strategie meno disperse (σ più bassa), effetti attesi più grandi, e uso della riserva come filtro dei regimi. Nessuna invalida una regola: alcune richiedono decisioni nuove.
4. **I modi di fallire catalogati sono 52 (§4)**, in nove gruppi. Per ognuno ci sono l'effetto, come lo si scopre e il rimedio. I più gravi, oltre alla potenza: la scheda cambiata durante la prova (M-02); il guardare i risultati e fermarsi quando conviene (M-27); la simulazione che diverge dal flusso in tempo reale (M-13); gli ordini mancati in modo non casuale (M-18); un solo regime di mercato in 12 mesi (M-33); la dipendenza da una sola macchina (M-40).
5. **Ordine proposto (§5):** prima le decisioni e le specifiche scritte (ora, senza codice), poi il flusso quotidiano in sola osservazione (dopo D-56), poi la demo con ordini (dopo la prima strategia, D-66), poi il paniere.

---

## 1 · Che cosa deve garantire il giudice

Un giudizio sul futuro è affidabile solo se valgono tutte queste proprietà. Ogni pezzo del §2 ne serve almeno una; ogni modo di fallire del §4 ne viola almeno una.

| # | Proprietà | In parole semplici |
|---|---|---|
| G1 | **Prima, non dopo** | Regole, soglie, durata e budget d'errore sono scritti e sigillati prima del primo dato |
| G2 | **Dati integri** | Ogni giorno i dati sono completi, nella sua ora giusta, e non cambiano dopo |
| G3 | **Simulazione fedele** | Il programma fa esattamente quello che dice la scheda, sia sul passato sia giorno per giorno |
| G4 | **Esecuzione fedele** | La demo fa quello che fa la simulazione, a parte costi e slittamenti misurati |
| G5 | **Statistica onesta** | Ogni prova è contata; si legge solo alle date fissate; l'errore complessivo resta nel budget |
| G6 | **Abbastanza informazione** | La prova può davvero arrivare a una conclusione entro la scadenza |
| G7 | **Robustezza** | Il risultato non dipende da un solo periodo, un solo regime o pochi trade fortunati |
| G8 | **Sicurezza** | Il rischio resta nei limiti FTMO e nelle tue regole, anche se tutto il resto sbaglia |
| G9 | **Portafoglio** | Più strategie insieme non sommano rischi nascosti |
| G10 | **Continuità** | Il sistema gira ogni giorno anche senza le chat di IA e senza la tua presenza |
| G11 | **Verificabilità** | Chiunque può rifare ogni numero dai registri, e nessun registro si può riscrivere di nascosto |
| G12 | **Utilità economica** | Una strategia promossa serve davvero all'obiettivo: una sfida FTMO superabile e un conto in positivo |

---

## 2 · I dodici pezzi del giudice completo

Per ognuno: che cosa fa, che cosa esiste già nel repository, che cosa manca.

### B1 · Registro delle candidate e sigillo (G1, G5, G11)
- **Fa:** iscrive ogni candidata prima del via, con scheda, codice, data d'inizio, data terminale, quota d'errore, letture previste e regole sui dati mancanti. Ogni prova, anche bocciata o fermata, conta in N.
- **Esiste:** `laboratorio/esecuzione/sigillo.py` e il registro unico delle prove (`laboratorio/trial_registry.json`, oggi 0 prove); il modello di scheda H-003 con le aggiunte A–F (D-68).
- **Manca:** i campi propri della prova sul futuro (D-69 punto 2: scadenza, budget, letture, inconclusivi). Manca anche la regola, già usata nei documenti ma non ratificata, «se cambia una regola è una prova nuova». [DECIDE IL TITOLARE]

### B2 · Flusso dati quotidiano (G2, G10, G11)
- **Fa:** ogni giorno scarica i dati nuovi, li controlla (completezza, BID sotto ASK, lacune R+, contraddizioni), ne prende l'impronta e la registra. Non corregge mai un dato in silenzio.
- **Esiste:** i controlli sul passato (`laboratorio/esecuzione/caricatore.py`, `manifesto.py`, `studi/misura_lacune.py`, regole R+ e #108); i registri dello scaricamento (D-59).
- **Manca:** lo scaricamento automatico giornaliero, la regola per il giorno che manca o arriva tardi, una seconda fonte di confronto (oggi solo Dukascopy) e il controllo delle revisioni del fornitore.

### B3 · Simulatore (G3)
- **Fa:** esegue la strategia sui dati, minuto per minuto, con costi e regole di esecuzione prudenti.
- **Esiste:** `simulatori/orb_londra.py` (H-002, nel perimetro D-56) e `simulatori/momento_intraday.py` (I-03, mutanti 22/22, fuori dal perimetro dei giri).
- **Manca:** il **motore generico** (visione, fase 3) e la **modalità incrementale**, cioè lo stesso calcolo fatto un giorno alla volta, confrontato con il calcolo sull'intero periodo.

### B4 · Registro dei segnali, ancorato (G1, G5, G11)
- **Fa:** per ogni seduta scrive **prima** dell'esito che cosa la strategia avrebbe fatto (ingresso, stop, obiettivo, lotto), con l'ora. Poi scrive l'esito. Ogni giorno l'impronta del registro si pubblica su GitHub, come per l'autorizzazione di D-55. Così nessuno può riscrivere il passato.
- **Esiste:** il journal del Guardian con catena di impronte, ancora esterna e lock (`guardian/journal/`); l'ancoraggio su GitHub deciso per la riserva (D-55).
- **Manca:** il registro dei segnali vero e proprio e il suo ancoraggio giornaliero.

### B5 · Esecuzione in demo e confronto con la simulazione (G4, G8)
- **Fa:** manda gli ordini sul conto demo cTrader (D-66, D-70) e confronta, trade per trade, quello che è successo con quello che la simulazione prevedeva: prezzo d'ingresso, slittamento, spread, commissione, ordini mancati.
- **Esiste:** le cinque protezioni scritte in D-66; il piano dei collegamenti (`piano/PROGETTO-COLLEGAMENTI-20261208.md`); le tolleranze della prova D2 (D-60).
- **Manca:** tutto il codice (vietato fino a D-56 e alla prima strategia), lo strumento di confronto e la regola che dice quale verdetto è primario, simulato o demo (§3.4). [DECIDE IL TITOLARE]

### B6 · Metro e regole di lettura (G5, G6)
- **Fa:** alle sole date fissate applica il metro D-31 (promossa se il limite inferiore supera +0,20 R, bocciata se il superiore è sotto +0,10 R). A metà percorso può solo fermare per futilità.
- **Esiste:** `verdetto/verdetto_d31.py` (bootstrap circolare a blocchi, collaudato a 1.000 sedute e quota 2,5%); `prova_futuro/disegno.py` (18 prove, mutanti 24/24) con le tabelle della bozza; lo Sharpe deflazionato (`backtester/dsr.py`). La nota v2.80 propone letture ogni 3 mesi con un tabellone di soglie (esempio a 8 mercati effettivi: promozione sopra +0,269 R a 12 mesi e sopra +0,234 R a 24).
- **Manca:** il collaudo del metro con le letture sequenziali e con un numero di trade diverso da quello delle 1.000 sedute. Oggi il codice rifiuta le altre finestre (`D_COLLAUDATO = 1000`). Manca anche la taratura con il bootstrap vero (bozza, §4 punto 3).

### B7 · Budget d'errore e molteplicità (G5)
- **Fa:** decide quanta probabilità di falsa promozione spetta a ogni candidata quando ne corrono molte insieme, e tiene il conto complessivo.
- **Esiste:** il conteggio N; tre opzioni scritte nella bozza (§3): 2,5% a testa, budget diviso, spesa come D-38.
- **Manca:** la scelta. [DECIDE IL TITOLARE] Più candidate in parallelo vogliono dire quote più piccole e più trade per ognuna.

### B8 · Robustezza: regimi, sottoperiodi, degrado (G7)
- **Fa:** controlla che il risultato non venga da un solo periodo. Dopo la promozione sorveglia che il vantaggio non svanisca.
- **Esiste:** il veto per blocchi da 250 sedute (D-37, `verdetto_d31.py`); la clausola sulle code (D-43); il gate 7 («si torna al Gate 5 se le metriche peggiorano oltre una soglia decisa prima»).
- **Manca:** [DEDOTTO] in 12 mesi ci sono circa 250 sedute, quindi **un solo blocco**: il veto per blocchi sul futuro non può funzionare. Mancano anche descrittori di regime dichiarati prima (volatilità, tendenza), la regola di sorveglianza dopo la promozione e la soglia del gate 7.

### B9 · Rischio e Guardian (G8)
- **Fa:** prima di ogni ordine calcola la perdita allo stop, i limiti FTMO e lo scenario peggiore. In demo blocca (D-66).
- **Esiste:** G0 e journal, 77 prove, mutanti al 100%; regole FTMO verificate il 12/11; 14 regole personali confermate.
- **Manca:** la riconciliazione con un conto (D2 su MT4 a metà, da rifare su cTrader); il collegamento automatico al conto; la modalità di blocco.

### B10 · Portafoglio (G9)
- **Fa:** misura come si muovono insieme le strategie e i mercati, e mette limiti per famiglia.
- **Esiste:** le famiglie dichiarate (F1…F5, DGS-09 §2); il parere del DGS sul paniere (DGS-33 §b: un paniere congelato è un'ipotesi distinta, con un solo risultato primario).
- **Manca:** tutto il resto: unità R di portafoglio, stima delle correlazioni sul solo sviluppo e stress di portafoglio nel Guardian.

### B11 · Rapporto quotidiano e allarmi (G10, G5)
- **Fa:** ogni giorno dice se tutto ha funzionato (dati, simulazione, registro, demo, Guardian) e avvisa sul telefono se qualcosa si è rotto.
- **Esiste:** il progetto delle notifiche (`PROGETTO-COLLEGAMENTI` §2.b), con il principio «i collegamenti di trading non dipendono da nessuna chat di IA».
- **Manca:** il rapporto. **[PROPOSTA] Il rapporto è «cieco» sui risultati** (è anche la proposta g1 rivalutata nella nota v2.80): mostra lo stato operativo e il numero di trade, ma non il guadagno accumulato, fino alle letture fissate. È il rimedio più forte contro M-27.

### B12 · Infrastruttura e custodia (G10, G11)
- **Fa:** una macchina sempre accesa esegue i pezzi B2–B5 e B11, in un ambiente riproducibile, con copie dei registri fuori sede.
- **Esiste:** la scelta dell'ambiente di riferimento per la riserva (D-54); le copie dei dati su iCloud e Google Drive (D-39).
- **Manca:** la decisione su dove gira (DA-33: il Mac, oggi con la batteria guasta, un computer dedicato o il cloud) e la procedura se la macchina si ferma.

---

## 3 · Il problema numero uno: abbastanza informazione in tempo utile

### 3.1 I numeri

[CALCOLATO] Approssimazione normale, trade indipendenti, quota 2,5% a una coda, promozione se il limite inferiore supera +0,20 R. Trade necessari: n = ((1,96 + z_potenza) × σ / (μ − 0,20))². Con μ = +0,25 R e σ = 1 R: n = 1.537 per il 50%, 3.140 per l'80%, come nella bozza (§3) e nell'analisi del 16/12 (`laboratorio/studi/risultati/potenza_50_80_due_anni.md`).

**Mesi necessari, a vantaggio vero +0,25 R:**

| Trade al mese | Esempio | σ = 1 R: 50% / 80% | σ = 0,8 R: 50% / 80% |
|---|---|---|---|
| 18,9 | I-03 sul solo oro (bozza) | 81 / 166 | 52 / 106 |
| 40 | due strategie poco legate, o due mercati | 38 / 79 | 25 / 50 |
| 80 | circa quattro mercati effettivi | 19 / 39 | 12 / 25 |
| 130 | circa sette mercati effettivi (il «disegno ammissibile» della bozza) | 12 / 24 | 8 / 16 |

**A frequenza di I-03 (18,9 al mese), secondo il vantaggio vero, per il 50%:** +0,25 R → 1.537 trade, 81 mesi; +0,30 R → 385 trade, 20 mesi; +0,35 R → 171 trade, 9 mesi.

[DEDOTTO] Due conseguenze:
1. **Il margine fra +0,20 R (soglia del metro) e +0,25 R (effetto pianificato) è stretto, e costa moltissimo tempo.** Raddoppiare la distanza dalla soglia divide per quattro i trade necessari.
2. **Con le regole proposte una strategia singola sull'oro non può essere confermata sul futuro in 12 mesi**, se non ha un vantaggio molto più grande di +0,25 R o una dispersione molto più bassa.

I «mercati effettivi» contano meno dei mercati veri: mercati legati fra loro (oro e argento) danno poca informazione nuova (visione, §4). Il numero effettivo va stimato, non dichiarato (DGS-33 §b.3).

**Analisi parallela dello stesso giorno.** `laboratorio/studi/risultati/prova_futuro_due_anni.md` (v2.79, altra sessione di Claude, su domanda del titolare) arriva alle stesse conclusioni con `disegno.py`. Oro da solo in 24 mesi: si conferma solo un vantaggio da +0,29 R (50%) o +0,33 R (80%). Con 8 mercati effettivi a +0,25 R: 56,40% con il disegno di DGS-33 a 12 mesi, 85,36% a 24 mesi con una lettura, 83,79% a 24 mesi con letture ogni 3 mesi (durata media 17,50 mesi). Mercati effettivi necessari per il 50%: 6,78 in 12 mesi, 3,39 in 24. Questi numeri danno la misura delle vie V1 e V5.

### 3.2 Che cosa non si può fare
Non si abbassa la soglia del metro, non si allunga la scadenza dopo aver visto i dati, non si contano due volte trade legati, non si sceglie la variante migliore a posteriori. Sono regole in vigore o principi già scritti (D-31, D-69 punto 3, il registro unico N, DA-28) e questo documento non li tocca.

### 3.3 Le vie d'uscita

| Via | Che cosa vuol dire | Che cosa serve | Costo | Tocca regole? |
|---|---|---|---|---|
| **V1 · Paniere** | La stessa idea su più mercati poco legati, giudicata come un'unica ipotesi di portafoglio (DGS-33 §b) | Motore generico, dati e costi per ogni mercato, unità R di portafoglio | Alto: è la fase 3–4 della visione | No; servono decisioni nuove sull'unità e sul conteggio |
| **V2 · Strategie meno disperse** | Preferire nel catalogo idee con σ più bassa: uscite a obiettivo fisso, stop vicini rispetto al movimento tipico | Stima di σ sullo sviluppo nello screening (già prevista dalla procedura di potenza) | Basso | No |
| **V3 · Effetti più grandi** | Candidare solo idee il cui vantaggio plausibile è ben sopra +0,25 R | Probabilità a priori e potenza dichiarate (D-67) | Basso, ma riduce il numero di idee | No: +0,25 R resta l'effetto minimo pianificato (D-42) |
| **V4 · Più frequenza** | Più sessioni al giorno o più strumenti della stessa idea | Simulatore che lo sappia fare | Medio | No, ma trade legati contano meno |
| **V5 · Orizzonte più lungo** | Scadenza a 24 mesi, decisa **prima** del via, eventualmente con letture ogni 3 mesi (analisi v2.79) | Decisione su D-69 punto 2; frontiere validate con il bootstrap | Tempo | No, se decisa prima |
| **V6 · Riserva come filtro dei regimi** | L'unica verifica sulla riserva copre molti anni e molti regimi: dice ciò che 12 mesi di futuro non possono dire (M-33) | La parte «cassaforte» della macchina, solo per la candidata più forte | Settimane di lavoro, una volta | No |
| **V7 · Prova in osservazione** | La candidata che non è ammissibile corre in osservazione: dati raccolti e registrati, nessuna promozione possibile | B1–B4 e B11 | Basso dopo D-56 | No, è ciò che DGS-33 propone per I-03 |

**[PROPOSTA]** Breve termine: V7 per I-03 appena la macchina è certificata, più V2 e V3 nella scelta delle prossime idee. Medio termine: V1 con V5 (paniere e 24 mesi, che secondo l'analisi v2.79 bastano con 3–4 mercati effettivi per il 50%), che è la ragione d'essere della fabbrica. V6 resta come filtro una tantum. Ogni combinazione di stadi (riserva poi futuro) con budget d'errore condiviso è un disegno nuovo da far giudicare al DGS: qui non lo propongo.

### 3.4 Quale verdetto conta: simulato o demo [DECIDE IL TITOLARE]
- **(a) Primario simulato.** Il verdetto si calcola sulla prova simulata, completa e senza ordini mancati. La demo misura la fedeltà dell'esecuzione (D-69 punto 3: «esecuzione conforme») e corregge i costi con valori misurati.
- **(b) Primario demo.** Il verdetto si calcola sui trade eseguiti in demo. È più realistico, ma gli ordini mancati e i giorni fermi tolgono trade, e non a caso (M-18).
- **Consiglio di Claude: (a)**, con una condizione scritta prima: se la demo diverge dalla simulazione oltre la tolleranza, il verdetto simulato non vale finché la causa non è trovata.

---

## 4 · I modi in cui il giudice può sbagliare, e i rimedi

Colonne: **effetto** se succede; **come si scopre**; **rimedio** (P = prevenzione, R = rilevamento); **stato** (✅ c'è già, ◐ in parte, ○ da fare). Gravità: A = può promuovere una strategia senza vantaggio o far perdere soldi; M = può bocciare una strategia buona o far perdere mesi; B = costo o disordine.

### 4.1 Ipotesi e pre-registrazione (G1)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-01 | Le regole si scelgono dopo aver visto i grafici recenti (lo sviluppo e i grafici dal 15/11/2023 sono visibili, D-29) | A | La strategia è adattata al passato vicino | Confronto fra la data del sigillo e quello che chi propone ha visto (aggiunta C) | P: la prova sul futuro parte **dopo** il sigillo, con qualche giorno di distacco dichiarato; R: aggiunta C della scheda | ◐ |
| M-02 | Una regola cambia durante la prova, anche come «piccola correzione» | A | Il risultato non è più quello di un'ipotesi fissata | Il sigillo del codice controllato ogni giorno (B1) | P: ogni modifica è una prova nuova, contata in N; R: controllo dell'impronta a ogni esecuzione | ◐ |
| M-03 | La scheda si può leggere in due modi | M | Simulazione e demo fanno cose diverse | Doppia lettura indipendente con casi d'oro (aggiunta D di D-68) | P: casi d'oro nei giorni difficili (ora legale, festivi, lacune) | ◐ |
| M-04 | Partono molte varianti e si guarda la migliore | A | Falso positivo da selezione | Registro: varianti iscritte prima | P: una sola variante primaria; le altre iscritte e contate in N | ✅ regola, ○ per il futuro |
| M-05 | Più candidate partono insieme e si riferisce solo di quelle andate bene | A | Il conteggio N è falso | Il registro ancorato mostra tutte le iscrizioni | P: iscrizione ancorata su GitHub prima del via (B1, B4) | ○ |
| M-06 | L'idea è presa da una fonte che ha già guardato lo stesso periodo | M | Vantaggio sovrastimato | Provenienza (`PROVENIENZA-IDEE.md`) | P: data della fonte prima del periodo di prova | ✅ |

### 4.2 Dati quotidiani (G2)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-07 | Un giorno i dati non arrivano o arrivano incompleti | M | Trade persi o inventati | Controllo di completezza giornaliero (B2) | P: regola sui dati mancanti decisa prima (DGS-33); la seduta si marca non valutabile, mai riempita dopo | ○ |
| M-08 | Il fornitore corregge dati già scaricati | A | Lo stesso giorno dà risultati diversi a seconda di quando lo si scarica | Impronta di ogni file il giorno stesso, confrontata a ogni rilettura | P: vale la prima versione registrata; R: allarme se cambia | ○ |
| M-09 | La fonte unica (Dukascopy) ha prezzi diversi da quelli del broker | M | La simulazione non corrisponde alla demo | Confronto con le barre del broker demo, giorno per giorno | R: seconda fonte (il broker stesso, via Open API); scarti registrati | ○ |
| M-10 | Ora legale e fusi orari: Londra cambia ora due volte l'anno, il server del broker è a UTC+2 (osservato nella D2) | A | Ingressi all'ora sbagliata per settimane | Casi d'oro nelle settimane di cambio dell'ora | P: tutto in UTC nel codice; orari di sessione da un calendario dichiarato | ◐ |
| M-11 | Festivi e sedute ridotte | M | Trade in giorni che la scheda escludeva | Calendario dichiarato confrontato con i dati | P: calendario nella scheda | ◐ |
| M-12 | Il flusso usa una barra non ancora chiusa al momento della decisione | A | Vantaggio impossibile nella realtà | Confronto fra l'ora del segnale nel registro e la chiusura della barra | P: ogni segnale registrato con l'ora; prove automatiche sul «guardare avanti» | ○ |
| M-49 | Il fornitore limita o vieta lo scaricamento automatico, o cambia formato | M | Il flusso si ferma | Allarme del rapporto quotidiano | P: condizioni d'uso verificate prima [DA VERIFICARE]; seconda fonte (M-09) | ○ |

### 4.3 Simulatore (G3)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-13 | Il calcolo giorno per giorno dà segnali diversi dal calcolo sull'intero periodo | A | Il giudizio vale per un programma diverso da quello che opera | Doppio calcolo ogni giorno: incrementale e completo | P: stessa funzione per i due modi; R: allarme a ogni differenza | ○ |
| M-14 | Un errore nel simulatore di una nuova idea | A | Risultati falsi | TDD, mutanti, revisione indipendente | P: ogni simulatore entra nel perimetro di un giro di revisione prima dello screening (falla 1 della pagina di stato) | ◐ |
| M-15 | Costi stimati male: spread al minuto d'ingresso, commissione, swap | M | Vantaggio sovrastimato | Riconciliazione dei costi con la demo (B5) | P: costi prudenti; R: correzione con i costi misurati, decisa prima | ◐ |
| M-16 | Stop e obiettivo toccati nello stesso minuto | M | Esito ottimistico | Conteggio dei casi ambigui per trade | P: regola pessimistica, come per #108 | ✅ sul passato |
| M-17 | Il motore generico, quando arriverà, interpreta una regola in modo diverso dal simulatore dedicato | M | Due giudizi diversi della stessa idea | Esecuzione in parallelo dei due su I-03 | P: il motore generico si collauda contro i simulatori esistenti | ○ |

### 4.4 Esecuzione in demo (G4)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-18 | Ordini mancati (rete, macchina spenta, API ferma), più spesso nei giorni agitati | A | Il campione demo è distorto | Ogni segnale ha un esito: eseguito, mancato e perché | P: verdetto primario simulato (§3.4); R: analisi dei mancati per tipo di giorno | ○ |
| M-19 | Slittamenti e riquotazioni | M | Il vantaggio reale è minore | Confronto trade per trade (B5) | R: tolleranze decise prima, come per la D2 (D-60) | ○ |
| M-20 | La demo esegue meglio del conto reale (liquidità finta) | M | Fiducia eccessiva prima del reale | Non si scopre in demo | P: dichiararlo come limite; la fase reale resta una decisione separata (D-14) | ○ |
| M-21 | Operazioni a mano sul conto del sistema (come l'ordine S1 fuori piano della D2, o un amico che opera in demo) | A | Il registro si mescola | Ogni ordine deve avere un segnale nel registro (protezione 5 di D-66) | P: conto demo dedicato solo al programma; operazioni a mano su un altro conto | ◐ |
| M-22 | Il broker cambia condizioni: spread, commissioni, simboli, leva | M | La simulazione usa condizioni vecchie | Istantanea settimanale delle specifiche, con impronta | R: allarme se cambiano | ○ |
| M-23 | Un errore nel codice degli ordini: lato o lotto sbagliati | A | Perdite, anche se in demo | Guardian che blocca e notifica a ogni ordine | P: protezioni 1–5 di D-66, prove automatiche, interruttore d'emergenza | ◐ |
| M-24 | Il conto non è demo | A | Denaro reale (vietato da D-14) | Controllo del tipo di conto e del server a ogni ordine | P: protezioni 1 e 2 di D-66 | ◐ |
| M-50 | Il Guardian blocca in demo un trade che la simulazione prende | M | Simulazione e demo divergono per una ragione legittima | Ogni blocco registrato con il segnale | P: la simulazione applica le stesse regole di rischio del Guardian, in modo deterministico; i trade bloccati si contano con una regola scritta prima | ○ |
| M-51 | Il lotto minimo (0,01) e gli arrotondamenti fanno sì che il rischio vero non sia lo 0,5% previsto | M | Risultati in R diversi fra demo e simulazione | Confronto del rischio vero per trade | P: R calcolato sul rischio effettivo dell'ordine; stessa regola di arrotondamento nella simulazione | ○ |
| M-52 | Le regole FTMO o del broker vietano trade vicino alle notizie o in certi orari, e la simulazione li prende | M | Vantaggio che sul conto vero non si può incassare | Confronto fra calendario delle notizie e segnali | P: filtro dichiarato nella scheda (già segnalato per I-03); verifica sul regolamento in vigore | ◐ |

### 4.5 Statistica (G5, G6)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-25 | Potenza insufficiente | M | Anni di prova senza conclusione | Calcolo prima del via | §3: criterio d'ammissione al 50% (DGS-33) e vie V1–V7 | ◐ |
| M-26 | Molte candidate insieme | A | Falsi positivi oltre il budget | Conteggio N | Scelta del budget (B7) | ○ |
| M-27 | Si guardano i risultati di continuo e ci si ferma quando conviene | A | La quota d'errore reale è molto più alta del 2,5%: con la soglia di una lettura sola, 8,83% guardando ogni 3 mesi e 25,42% ogni giorno (`come_si_valida_sul_futuro.md`, v2.80) | Registro delle letture: chi ha guardato che cosa e quando | P: letture solo alle date fissate; **rapporto cieco** (B11) | ○ |
| M-28 | Trade dipendenti fra loro (giorni agitati di fila) | M | Intervallo troppo stretto | Collaudo del metro con dipendenza | P: bootstrap a blocchi (D-31); collaudo sul futuro (B6) | ◐ |
| M-29 | Code: una perdita rarissima e grande non capita in 12 mesi | A | Promozione di una strategia fragile | Esposizione massima in R dichiarata (D-43) | P: stop obbligatorio; stress del Guardian | ◐ |
| M-30 | Le letture sequenziali sono calcolate con l'approssimazione normale, non con il metro vero | M | Errori diversi da quelli dichiarati | Taratura con il bootstrap (bozza §4.3) | P: frontiere validate prima del via (D-69) | ○ |
| M-31 | La scadenza arriva con esito inconclusivo e la si allunga | A | Si continua finché viene bene | Registro delle decisioni | P: regola 5 della bozza: niente proroghe; un nuovo orizzonte è una prova nuova | ◐ |
| M-32 | Il metro è collaudato solo a 1.000 sedute e quota 2,5%; il futuro ha numeri di trade diversi | M | Il verdetto esce dal dominio provato | Il codice rifiuta oggi le altre finestre | P: collaudo nuovo prima del via (B6) | ○ |

### 4.6 Robustezza (G7)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-33 | Dodici mesi tutti in un solo regime (per esempio un oro in forte salita) | A | Promossa una strategia che funziona solo in quel regime | Descrittori di regime dichiarati prima | P: V6 (riserva su molti anni); R: risultati per regime, solo descrittivi | ○ |
| M-34 | Pochi trade fanno quasi tutto il risultato | M | Vantaggio fragile | Quota del risultato dei migliori 5% dei trade | R: misura dichiarata prima, come avviso | ○ |
| M-35 | Il vantaggio svanisce dopo la promozione | A | Perdite dopo il passaggio al reale | Sorveglianza continua con soglia decisa prima (gate 7) | P: regola di sorveglianza scritta prima della promozione | ○ |
| M-36 | Il mercato cambia struttura (nuovi orari, nuove regole, crisi) | M | Le regole non hanno più senso | Calendario degli eventi strutturali | P: clausola di sospensione automatica, scritta prima | ○ |

### 4.7 Rischio e portafoglio (G8, G9)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-37 | Il Guardian calcola male (mai riconciliato) | A | Lotto sbagliato, limiti superati | Prova D2 | P: D2 su cTrader prima di ogni codice d'ordine | ◐ |
| M-38 | Le regole FTMO cambiano | M | Limiti sbagliati | Verifica periodica (prossima 12/02/2027) | R: verifica a calendario | ✅ |
| M-39 | Più strategie perdono lo stesso giorno | A | Limite giornaliero superato | Stress di portafoglio | P: limiti per famiglia; scenario «tutte allo stop» già in G0 | ◐ |

### 4.8 Infrastruttura (G10, G11)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-40 | Una sola macchina, il Mac, con la batteria guasta | A | Giorni persi, registri a rischio | Allarme se il rapporto del giorno non arriva | P: decidere DA-33; copie fuori sede | ○ |
| M-41 | L'orologio della macchina sbaglia | M | Ore dei segnali sbagliate | Confronto con un orario di rete | P: sincronizzazione automatica e controllo nel rapporto | ○ |
| M-42 | Le versioni del software cambiano | M | Risultati diversi rifacendo i calcoli | Ambiente di riferimento | P: come D-54, un solo ambiente per le letture ufficiali | ○ |
| M-43 | Registri persi o modificati | A | Nessuna prova del percorso | Catena di impronte e ancora su GitHub | P: B4; copie fuori sede | ◐ |
| M-44 | Credenziali esposte | A | Accesso al conto | — | P: solo credenziali demo sulla macchina (D-66), mai in chat | ◐ |

### 4.9 Persone e governo (G1, G10, G12)

| # | Che cosa va storto | Grav. | Effetto | Come si scopre | Rimedio | Stato |
|---|---|---|---|---|---|---|
| M-45 | Il titolare, dopo una serie di perdite, ferma o modifica a mano | M | La prova si rompe proprio quando conta | Registro degli interventi | P: rapporto cieco; interventi solo per sicurezza, registrati e distinti dal verdetto (bozza, regola 3) | ◐ |
| M-46 | Le chat di IA non sono disponibili (come oggi l'abbonamento a ChatGPT) | M | Revisioni ferme | — | P: il flusso quotidiano non dipende da nessuna chat (PROGETTO-COLLEGAMENTI §1); calendario delle revisioni tollerante | ◐ |
| M-47 | Il processo chiede più di 2 ore a settimana al titolare (D-61) | B | Il progetto si ferma | Minuti annotati ogni settimana | P: tutto automatico; una sola sintesi settimanale | ◐ |
| M-48 | Una strategia promossa dal metro non serve all'obiettivo: il vantaggio è vero ma troppo piccolo o troppo irregolare per passare una sfida FTMO | M | Promozione inutile | Analisi economica separata | P: prima del via, scrivere come si stima dalla prova la probabilità di superare una sfida e di restare nei limiti; il verbale separa «vantaggio» e «utilità» (D-69 punto 3) | ○ |

**Conteggio:** 52 modi di fallire; di gravità A 24, M 27, B 1. Rimedio già in atto: 2; in atto solo in parte o solo sul passato: 24; da fare: 26.

---

## 5 · Ordine di costruzione

Rispetta D-33 (prima la macchina), D-66 e D-70 (niente codice d'ordine prima di D-56 e della prima strategia).

| Fase | Quando | Che cosa | Pezzi |
|---|---|---|---|
| **0 · Decisioni e specifiche** | Ora, solo documenti | Decisioni del §6; specifica del registro dei segnali, del rapporto cieco, del flusso dati; specifica del motore generico con I-02, I-04 e I-06 come casi di prova; piano della D2 su cTrader | B1, B4, B7, B11, B12 sulla carta |
| **1 · Osservazione** | Dopo la certificazione D-56 | Flusso dati quotidiano, simulatore incrementale, registro dei segnali ancorato, rapporto cieco. I-03 sull'oro **in osservazione** (V7) | B1–B4, B11, B12 |
| **2 · Collaudo del metro sul futuro** | In parallelo alla fase 1 | Taratura delle letture sequenziali con il bootstrap vero; collaudo fuori dalle 1.000 sedute | B6, B7 |
| **3 · Demo** | Dopo la prima strategia (D-66) | D2 su cTrader, Guardian che blocca, ordini automatici, confronto con la simulazione | B5, B9 |
| **4 · Fabbrica** | Dopo il motore generico | Secondo mercato, paniere, portafoglio, sorveglianza dopo la promozione | B3, B8, B10 |

---

## 6 · Decisioni per il titolare

Ogni punto è una scelta nuova, non la modifica di una regola. Il parere del DGS va chiesto prima.

1. **Regole della prova sul futuro** (D-69 punto 2): scadenza, letture, soglia di futilità, regola per le candidate nulle. Base: la bozza del 09/12.
2. **Budget d'errore fra candidate** (bozza §3): (a), (b) o (c).
3. **Verdetto primario simulato o demo** (§3.4). Consiglio: simulato.
4. **«Se cambia una regola è una prova nuova»:** ratificarla come regola.
5. **Rapporto cieco** (B11): sì o no.
6. **Dove gira il flusso quotidiano** (DA-33).
7. **Ammissione:** confermare il 50% entro la scadenza (DGS-33) sapendo che oggi solo un paniere può arrivarci; quindi I-03 in osservazione.
8. **Analisi d'utilità economica** (M-48): scriverla prima del via.

---

## 7 · Giri di revisione di questo documento

Il titolare ha chiesto di lavorare «in loop». Ogni giro rilegge il documento con un metodo diverso e registra che cosa ha trovato.

- **Giro 1 · copertura delle proprietà.** Ogni proprietà G1–G12 ha almeno un pezzo e almeno un modo di fallire. Trovato: G12 (utilità economica) non aveva né un pezzo né un modo di fallire; aggiunti M-48 e la decisione 8.
- **Giro 2 · vita di un trade.** Ho seguito un trade dall'idea al registro: sigillo → dati del giorno → segnale → Guardian → ordine → esecuzione → esito → registro → lettura. Trovati due buchi: il segnale scritto **prima** dell'esito (aggiunto B4 e M-12) e il controllo del tipo di conto (M-24, già in D-66, aggiunto all'elenco).
- **Giro 3 · vita di un giorno.** Giorno normale, giorno con dati mancanti, giorno di cambio dell'ora, giorno con la macchina spenta, giorno con un cambio di condizioni del broker. Trovati M-10, M-22 e M-41.
- **Giro 4 · un anno intero.** Lettura a 6 mesi, regime unico, perdite di fila, scadenza inconclusiva. Trovati M-33 e M-45; ho verificato che il veto per blocchi non funziona su 12 mesi (B8).
- **Giro 5 · avversario.** Come farei passare di nascosto una strategia senza vantaggio? Guardando i risultati e fermandomi al momento giusto (M-27), scegliendo la variante migliore (M-04), cambiando una regola a metà (M-02), riempiendo i giorni mancanti a mio favore (M-07), scaricando di nuovo i dati dopo una correzione (M-08). Ognuno ha un rimedio nell'elenco.
- **Giro 6 · numeri.** Ho rifatto i calcoli del §3 con la formula scritta. Coincidono con la bozza del 09/12 (1.537 e 3.140 trade) e con l'analisi del 16/12, che corregge in 385 i 384 trade a +0,30 R (arrotondamento per eccesso). Ho riletto ogni rimando a una decisione su `governance/DECISIONI.md`.
- **Giro 7 · dal lato del conto.** Ho riletto i modi di fallire con gli occhi del broker e di FTMO: che cosa succede fra il segnale e l'ordine. Trovati quattro buchi: il Guardian che blocca un trade che la simulazione prende (M-50), il lotto minimo che cambia il rischio vero (M-51), i divieti su notizie e orari (M-52), il fornitore dei dati che cambia condizioni (M-49).
- **Giro 8 · regole.** Ho controllato che nessun rimedio tocchi D-14, D-29, D-31, D-33, D-42, D-66, D-69 o D-70. Le vie V1–V7 sono scelte nuove o modi di applicare regole esistenti. Ho tolto una frase che proponeva di combinare riserva e futuro in un solo budget: sarebbe un disegno nuovo, da lasciare al DGS (§3.3).
- **Giro 9 · confronto con il lavoro parallelo.** Mentre scrivevo, l'altra sessione ha pubblicato l'analisi della prova su due anni (v2.79). Ho confrontato i numeri: concordano con il §3.1 (stessa formula, stesse ipotesi). Li ho aggiunti al §3.1 e alla via V5.
- **Giro 10 · secondo confronto.** L'altra sessione ha pubblicato anche la nota su come si valida sul futuro (v2.80): letture ogni 3 mesi, misura dell'effetto delle «sbirciate», inventario degli strumenti. È complementare a questo documento: lei misura le regole di lettura (B6), qui c'è l'impianto intorno. Ho aggiunto i suoi numeri a M-27, B6 e B11. Nessun contrasto trovato.

**Limiti dichiarati.** I numeri del §3 usano l'approssimazione normale con trade indipendenti: sono un ordine di grandezza, non il metro vero. Non ho letto il testo integrale di DGS-33, solo i paragrafi citati. Le parti su cTrader non sono verificate, perché il sito non era raggiungibile dall'ambiente di Claude il 12/12. [DA VERIFICARE]

---

## 8 · Fonti

Ramo `feat/esecutore-h002` al commit `bec394a` (16/12/2026):
- `piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md`;
- `piano/VISIONE-FABBRICA-MULTIMERCATO.md`, `piano/PIANO-DOPO-D56.md`, `piano/PROGETTO-COLLEGAMENTI-20261208.md`, `piano/PROGETTO-GENERALE-20261123.md`;
- `laboratorio/studi/risultati/potenza_50_80_due_anni.md`, `laboratorio/studi/risultati/prova_futuro_due_anni.md` (commit `5b93d72`), `laboratorio/studi/risultati/come_si_valida_sul_futuro.md` (commit `a6f63b9`), `laboratorio/PROPOSTA-TARATURA-COMPLETA.md`, `laboratorio/ipotesi/MODELLO-SCHEDA-H-003.md`, `laboratorio/ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md`;
- `guardian/LEGGIMI.md`, `guardian/d2/OSSERVAZIONI-D2-20261127.md`;
- `governance/DECISIONI.md` (D-14, D-29, D-31, D-33, D-37, D-38, D-42, D-43, D-54, D-55, D-59, D-60, D-61, D-66, D-67, D-68, D-69, D-70), `governance/DECISIONI-APERTE.md` (DA-28, DA-33);
- `collaborazione/da-chatgpt/DGS-20261208-33-Riscontro-al-Messaggio-29.md`.

Nessun dato di mercato è stato letto per scrivere questo documento.
