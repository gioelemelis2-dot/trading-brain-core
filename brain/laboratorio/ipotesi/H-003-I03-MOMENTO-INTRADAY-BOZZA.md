# H-003 v0 · I-03 · Momento intraday sull'oro: il resto della giornata predice l'ultimo tratto · BOZZA di Claude, 04/12/2026

**Stato:** bozza di lavoro (D-68: I-03 è la prima idea scelta dal titolare). Compilata sul modello `MODELLO-SCHEDA-H-003.md` con le aggiunte A–F. **Non è sigillabile**: restano le scelte segnate [DA SCEGLIERE], i casi d'oro, la doppia lettura, la procedura di potenza (requisito 3 dell'ultimo lotto) e la certificazione della macchina (D-33). **Nessun dato è stato toccato per scriverla.** Nessun lavoro sui dati prima della certificazione della macchina.

## 0. Origine e contaminazione

- **Chi ha avuto l'idea, quando, guardando cosa:** Claude, 03–04/12/2026, nel catalogo D-67 (`CATALOGO-IDEE-D67.md`). Fonti lette: riassunti pubblici di Baltussen, Da, Lammers, Martens, «Hedging demand and market intraday momentum», *Journal of Financial Economics* 142 (2021), su IDEAS/RePEc. Il testo completo **non** è stato letto (sito non raggiungibile da questo ambiente il 04/12). Nessun grafico né dato dell'oro guardato da Claude per questa idea.
- **Famiglia di meccanismo:** **F2, momento intraday** [assegnazione di Claude]. Serve la seconda assegnazione da un altro modello, senza vedere questa [DA FARE].
- **Che cosa ha visto chi propone:**
  - risultati di H-002 sullo sviluppo (famiglia F1, rottura d'intervallo): noti, ma di un'altra famiglia;
  - **E-001 (14/11, studio delle sessioni, sviluppo dal 13/11/2025 al 12/11/2026):** ha guardato la «stessa direzione» fra sessioni e la volatilità per ora. Esito: nessuna struttura direzionale chiaramente diversa dal caso; un indizio debole, Londra nella stessa direzione di Tokyo (56,2% contro 50,4% casuale), non significativo con molti confronti. **È un'esplorazione della stessa famiglia (persistenza della direzione nella giornata) sull'ultimo anno dello sviluppo.** Conseguenza proposta: quell'anno non conta come prova pulita; il taglio E-001 entra in N (§7);
  - nessuno screening precedente su I-03.
- **Chi ha scritto la scheda:** Claude. Il DGS scrive le obiezioni e rivede la probabilità a priori (D-68); per questo non può firmare il giudizio indipendente sulla scheda.
- **Provenienza:** da registrare in `PROVENIENZA-IDEE.md` come idea da letteratura accademica, con l'articolo come fonte [DA FARE].

## 0-bis. Controllo di fattibilità

| Domanda | Risposta |
|---|---|
| Abbiamo i dati? | Sì: XAUUSD Dukascopy, candele da 1 minuto BID e ASK, giornata intera, sviluppo dal 15/11/2023. |
| La risoluzione basta? | Sì: ingresso e uscita a orari fissi, nessuna regola dipende dall'ordine dei prezzi dentro un minuto (non c'è stop intraday nella variante base). |
| Trade sufficienti (D-37: 300 trade, 200 sedute)? | Circa uno per seduta: ~1.000 in 1.000 sedute se si entra ogni giorno; ~900 se si saltano i giorni con il primo tratto quasi piatto [STIMA]. Sopra i minimi. |
| Costi misurabili? | Spread dai dati BID/ASK al minuto d'ingresso e d'uscita; slittamento solo dalla demo. Un'operazione di 30 minuti paga lo spread intero contro un movimento atteso piccolo: è il rischio principale dell'idea. |
| Il simulatore lo sa fare? | **No.** Serve un simulatore nuovo: ingresso a orario, uscita a orario, niente range né stop; sessione diversa da H-002, quindi anche `dati_indispensabili` e la regola delle lacune vanno riscritti e provati. Lavoro medio-alto, in TDD. |
| Regole del broker e di FTMO? | Operazione dentro la giornata, niente notte né weekend. Notizie: gli annunci delle 14:00 di New York (FOMC) cadono dopo la finestra se si chiude alle 13:30; quelli delle 08:30 cadono nel tratto predittore, non nel trade. Da verificare sul regolamento FTMO in vigore [DA FARE]. |

Esito: fattibile, con un simulatore nuovo. Non è «in attesa di banco».

## 1. Ipotesi

«Sull'oro, nei giorni in cui il rendimento dal riferimento di chiusura precedente fino a 30 minuti prima della chiusura di riferimento è positivo (negativo), il rendimento degli ultimi 30 minuti è positivo (negativo) più spesso e in misura maggiore di quanto serva a pagare lo spread.»
- **Meccanismo:** chi ha venduto opzioni e copre il gamma negativo deve comprare quando il prezzo sale e vendere quando scende, e lo fa soprattutto verso la chiusura; il flusso spinge nella direzione del resto della giornata (Baltussen e altri, 2021, dai riassunti).
- **Che cosa la renderebbe falsa:** R medio netto ≤ 0 nella verifica, o L ≤ +0,20 R secondo D-31.
- **Punto debole dichiarato:** la definizione esatta di predittore e intervallo predetto per le materie prime va presa dal testo dell'articolo, non dai riassunti [DA VERIFICARE nel testo].

## 2. Dati

- Come il modello: XAUUSD Dukascopy 1 minuto, BID e ASK; sviluppo dal 15/11/2023 al 12/11/2026; verifica su una finestra della riserva assegnata dal registro; esecuzioni solo su minuti eseguibili (ASK non sotto BID su apertura, massimo, minimo e chiusura).
- **Dati indispensabili:** [DA COMPILARE dopo le scelte del §3]. La regola R+ di H-002 è scritta per la sessione 08:00–16:45 di Londra; qui servono i minuti del tratto predittore e della finestra del trade. Il codice va adeguato e provato prima del sigillo.

## 3. Definizioni [DA SCEGLIERE con il titolare, dopo la lettura del testo]

| Scelta | Opzioni | Proposta di Claude |
|---|---|---|
| Chiusura di riferimento | (a) fissaggio del COMEX alle 13:30 di New York; (b) chiusura del future alle 17:00 di New York; (c) chiusura di Londra alle 16:30 | (a): è il momento in cui si concentrano le coperture sul future, ed è quello che un articolo sui futures usa con più probabilità [DA VERIFICARE nel testo] |
| Tratto predittore | dalla chiusura di riferimento del giorno prima fino a 30 minuti prima di quella di oggi; oppure solo il primo tratto della seduta | il primo, se il testo lo conferma |
| Prezzo per i rendimenti | BID, oppure punto medio fra BID e ASK | il punto medio per il segnale; BID e ASK veri per l'esecuzione |
| Giorni piatti | entrare sempre o saltare i giorni con predittore sotto una soglia | entrare sempre (nessun parametro in più, più trade) |

Fuso: America/New_York per gli orari di riferimento, con il cambio d'ora americano (diverso da quello europeo per alcune settimane l'anno: caso d'oro obbligatorio).

## 4. Regole (bozza, variante base)

1. Al minuto T − 30 (T = chiusura di riferimento) si calcola il rendimento del tratto predittore con prezzi già noti.
2. Se è positivo si compra all'ASK del minuto T − 30; se è negativo si vende al BID; se è zero non si opera.
3. Si esce al minuto T: l'acquisto al BID, la vendita all'ASK. Se manca la quotazione, alla **prima successiva** (mai a una precedente), entro [DA COMPILARE] minuti.
4. Un trade al giorno. Nessuno stop intraday nella variante base.

## 5. Costi e dimensione

- Spread dai dati; commissione del conto [DA COMPILARE]; slittamento [DA COMPILARE]; stress +50% dei costi.
- **Unità R senza stop:** il modello (DGS-12 §2) chiede, per una posizione senza stop, l'esposizione come perdita di scenario ÷ budget di rischio fissato all'ingresso. Proposta: 1 R = una misura della volatilità di 30 minuti nota all'ingresso (per esempio la mediana dei movimenti assoluti degli ultimi 20 giorni nella stessa finestra), dichiarata e congelata. [DA SCEGLIERE]
- **Esposizione alle code:** il salto peggiore plausibile in 30 minuti, misurato sullo sviluppo autorizzato [DA COMPILARE].

## 6–7. Metriche, prove e N

- Metriche come il modello. In più: confronto con «stessa operazione in direzione casuale» e con «compro sempre negli ultimi 30 minuti».
- **Varianti:** al massimo 2, da dichiarare al sigillo [DA SCEGLIERE].
- **N:** prove del registro unico (H-002 compresa) **più E-001** (stessa famiglia).

## 8. Criteri

Quelli del modello (D-31, D-35, D-36, D-37, D-42), senza modifiche. Potenza [CALCOLATO, catalogo D-67, normale, solo metro]: con ~900 trade e σ = 1,0 R, 32,3% a +0,25 R e 85,1% a +0,30 R; sotto il 50% richiesto allo screening a +0,25 R. **σ = 1,0 R è una stima:** se la dispersione vera per trade è più alta, la potenza scende. Va misurata con la procedura congelata (requisito 3).

## 9. Limiti noti

- Le prove pubblicate sono su futures, non su un CFD al dettaglio: orari, costi e liquidità possono differire.
- Il vantaggio medio per trade negli studi è piccolo rispetto alla dispersione; +0,25 R per trade è probabilmente più di quanto suggeriscano [STIMA, da verificare con le cifre del testo].
- Un'idea pubblicata dal 2021 può essersi indebolita dopo la pubblicazione.

## 10. Casi d'oro e doppia lettura [DA FARE]

Casi minimi da calcolare a mano: predittore positivo e negativo; predittore esattamente zero; minuto d'ingresso senza scambi; uscita senza quotazione (prima successiva); ASK sotto BID all'ingresso; settimane in cui l'ora legale americana ed europea non coincidono; mezza giornata (vigilie americane); giorno festivo americano con Londra aperta.

## Lavoro che segue (proposta)

1. Lettura del testo dell'articolo per le cifre sull'oro e la definizione esatta (chiesta al DGS nel messaggio 26).
2. Obiezioni vere e probabilità a priori dal DGS.
3. Seconda assegnazione della famiglia da un altro modello.
4. Scelte del §3 e §5 dal titolare.
5. Simulatore nuovo in TDD, solo su dati inventati, con i casi d'oro e la doppia lettura.

## Aggiornamento dell'08/12/2026 · riscontro del DGS (DGS-30)

**Lettura del testo.** Il DGS ha letto l'articolo completo e riporta definizioni e cifre con le pagine (DGS-30 §3). **Claude non le ha ancora verificate:** il tentativo dell'08/12 non è andato a buon fine (prima la rete dell'ambiente, poi il controllo dei permessi della sessione). Restano [DEDOTTO dal DGS, NON VERIFICATO da Claude] finché il titolare non carica il PDF o la lettura non viene autorizzata. I calcoli del DGS sono invece rifatti da Claude e tornano tutti: potenze, 22,36% a +0,24 R, pendenza 0,0109, 1,72 punti base al giorno.

**Che cosa cambia per il §3, se le citazioni sono confermate:**
- **Orari dell'oro (GC):** seduta 08:20–13:30 di New York a fine campione (tabella A3). Il segnale va dalle **13:30 del giorno prima alle 13:00 di oggi**, quindi **comprende la notte**. Il bersaglio va **dalle 13:00 alle 13:30**. Coincide con la proposta (a) e con il tratto predittore che parte dal giorno prima.
- **Segno zero:** nella fonte la posizione è «lunga se positivo, corta altrimenti». Il simulatore di oggi con segno zero **non opera**. È una scelta da dichiarare: seguire la fonte, o astenersi e consuntivare a parte (DGS-30 §5, «giorni piatti»).
- **Chiusure anticipate:** escluse nella fonte. Servono il calendario e un caso d'oro.
- **«Fissaggio» è ambiguo:** per il contratto GC attivo il settlement CME usa la finestra 13:29–13:30 ET (documento CME citato dal DGS, non verificato da Claude). Il prezzo del broker in quell'istante è una terza osservazione. Va scritto «prezzo eseguibile del broker al confine delle 13:30 di New York», con serie, lato, fuso con ora legale e chiusure anticipate. Usare un settlement noto dopo il confine come prezzo d'uscita sarebbe un'esecuzione fittizia.

**Che cosa dice la fonte sui risultati** (DGS-30, non verificato da Claude):
- per l'oro solo la regressione: pendenza 1,09 ×10⁻², t = 2,95, R² aggiustato 0,25%, R² fuori campione 0,08%;
- nessun rendimento per trade né Sharpe del solo oro;
- per il portafoglio equiponderato di materie prime 4,34% annuo lordo, Sharpe 1,42;
- campione dell'oro fino al 1° maggio 2020.

Nessun numero netto in R su XAUUSD: **+0,25 R per trade resta un'ipotesi del progetto, non un dato della fonte**.

**Obiezione e stima del DGS:** probabilità a priori **4%** (Claude aveva stimato 8%). Obiezione principale: la pendenza è piccola e il passaggio a XAUUSD aggiunge spread e differenze di prezzo alla chiusura; «più plausibile una persistenza debole che il superamento della soglia netta». Famiglia secondo il DGS: F2. È una lettura informata, perché il DGS aveva visto l'assegnazione di Claude: non sostituisce la seconda assegnazione cieca.

**E-001:** il DGS concorda sulla parentela con F2. Propone di dichiarare l'intervallo 13/11/2025–12/11/2026 come sviluppo già osservato per questa famiglia, e di riconciliare l'identificativo di E-001 con il registro delle prove senza contarlo due volte [DA FARE].

**Stato proposto dal DGS:** «in attesa di banco», cioè la scheda aspetta l'esito della prova della preparazione assistita. [DECIDE IL TITOLARE]

### Aggiornamento dell'08/12, sera · DGS-31 §2

Il DGS ha **riletto le pagine originali** e conferma, con riferimenti puntuali [DEDOTTO da fonte, letto dal DGS; non ancora da Claude]:
- **A3, p. 396 (PDF p. 20):** GC, 9.044 osservazioni dal 05/01/1984 al 01/05/2020, fascia 08:20–13:30.
- **B3 pannello B, p. 399 (PDF p. 23):** β_ROD 1,09, t 2,95, R² aggiustato 0,25%, R² fuori campione 0,08%. I due R² sono già in percentuale.
- **Scala ×100:** dichiarata nella didascalia della tabella 2 (p. 383). Il trasferimento a B3 è controllato confrontando la regressione aggregata delle materie prime, uguale nelle due tabelle (1,21; t 3,63; 0,15%).
- **Tabella 6 pannello C, p. 387:** 4,34% annuo, volatilità 3,05%, Sharpe 1,42, giorni positivi 0,56. Sono cifre del **portafoglio**, non dell'oro.
- **CME 25-467, allegato A, p. 4:** settlement del mese attivo GC fra **13:29:00 e 13:30:00 ET**.

Il riferimento di chiusura nella scheda va quindi scritto come «quotazione eseguibile del broker al confine delle 13:30 di New York». Il settlement CME è solo il modo in cui CME fissa il proprio prezzo, non un prezzo a cui noi avremmo potuto eseguire. Il DGS non firma il giudizio indipendente sulla scheda, perché ha scritto obiezione e stima.

### Aggiornamento del 09/12/2026, notte · verifica di Claude sul testo originale

Claude ha letto il PDF pubblico dell'articolo (`laboratorio/ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md`, con impronta del file e pagine). **Tutte le citazioni del DGS riportate sopra tornano** e passano a [VERIFICATO da Claude sul testo]:
- A3, p. 396: GC, 9.044 osservazioni dal 05/01/1984 al 01/05/2020, fascia 08:20–13:30;
- B3 pannello B, p. 399: β_ROD 1,09 (t 2,95), R² aggiustato 0,25, R² fuori campione 0,08, tutti ×100;
- scala ×100 nella didascalia della tabella 2 (p. 383); regressione aggregata delle materie prime 1,21 (t 3,63) uguale in tabella 2 e in B3;
- tabella 6 pannello C, p. 387: 4,34% annuo, deviazione 3,05%, Sharpe 1,42, quota di successi 0,56, per il **portafoglio 1/N** delle materie prime;
- p. 381: predittore dalla chiusura del giorno prima a 30 minuti dalla chiusura di oggi; esclusi i giorni di chiusura anticipata;
- p. 386: costi di transazione non considerati.

Nessuna scelta della scheda cambia. **Resta non verificato da Claude** il documento CME 25-467 sulla finestra del settlement di GC.


### Aggiornamento del 16/12/2026 · verifiche senza dati

**Regole FTMO** [VERIFICATO da Claude sulle pagine ufficiali, lette il 16/12/2026: `ftmo.com/en/faq/can-i-trade-news/`, `.../can-i-hold-positions-overnight-or-over-the-weekend/`, `.../which-instruments-can-i-trade-and-what-strategies-am-i-allowed-to-use/`]:
- **Notizie:** sul conto FTMO (non nella sfida né nella verifica, e non sui conti Swing) nessun ordine può essere eseguito nei 2 minuti prima e dopo gli annunci segnati come «Restricted event», stop e target compresi. Per **XAUUSD** valgono gli annunci USA: tassi e comunicato della Fed, occupazione non agricola, disoccupazione e salari, PIL anticipato, verbali del FOMC, CPI su base annua. Si possono tenere posizioni aperte più di 2 minuti prima.
- **Pause di mercato:** sul conto FTMO (stesse eccezioni) non si tengono posizioni attraverso pause di mercato più lunghe di 2 ore, quindi nemmeno nel weekend.
- **Strategie:** ammessi trading discrezionale, algoritmico ed EA; lo stop non è obbligatorio; limiti dei server: 200 ordini contemporanei e 2.000 posizioni al giorno.
- **Per I-03** [DEDOTTO]: un trade da 13:00 a 13:30 di New York non attraversa pause di mercato. Gli orari abituali di quegli annunci (08:30 di New York per occupazione, CPI e PIL; 14:00 per la Fed e i verbali del FOMC) cadono fuori dalla finestra con i 2 minuti di margine (12:58–13:32) [da conoscenza generale, non verificato su un calendario: va controllato sul calendario economico di FTMO prima di ogni prova sul futuro]. Le regole possono cambiare: si ricontrollano prima della sfida (piano dopo D-56).

**CME 25-467** (finestra del settlement di GC): **ancora non verificato da Claude.** Il 16/12 il sito della CME ha risposto 403 con un avviso di blocco per accesso automatico; i suoi termini d'uso vietano gli strumenti automatici. Non si tenta altro. Se serve la verifica di Claude, il titolare può scaricare il PDF a mano e caricarlo. Non cambia la scheda: il riferimento resta la quotazione eseguibile del broker al confine delle 13:30 di New York.

**Provenienza:** registrata in `PROVENIENZA-IDEE.md` (riga I-03, retrospettiva).

**Decisioni aperte del titolare** (in ordine):
1. **Stato di I-03:** il DGS propone «in osservazione» (DGS-33): sul solo oro, con +0,25 R veri, la promozione resta sotto il 40% anche in 5 anni (`fattibilita/FATTIBILITA-I03-20261208.md`, tabella A), e la potenza per lo screening sullo sviluppo è sotto il 50% richiesto da D-47. Alternative: forma a paniere (servono altri mercati poco correlati, da misurare) oppure passare a I-04 o I-02 per la scheda di D-61.
2. Se I-03 resta attiva: le scelte del §3 (segno zero, prezzo dei rendimenti, chiusure anticipate) e del §5 (unità R senza stop, commissione, slittamento).
3. Seconda assegnazione della famiglia, cieca, da un altro modello.
