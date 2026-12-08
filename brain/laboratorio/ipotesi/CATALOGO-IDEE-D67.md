# Catalogo delle idee · v0.1 · 04/12/2026 · proposto da Claude (D-67)

**Che cos'è.** Le idee di strategia per l'oro (XAUUSD) che Claude propone al titolare, nel formato della valutazione del 03/12 (`piano/VALUTAZIONE-IDEE-RICERCA-SPAZIO-AUTOMIGLIORAMENTO.md`). **Nessun dato è stato toccato** per scriverlo: solo fonti pubbliche e quanto il progetto già sapeva. Il titolare sceglie; lo screening sullo sviluppo parte dopo la certificazione della macchina (D-33).

## Come leggere i numeri

- **Probabilità a priori** [STIMA, di Claude]: probabilità che l'idea, così com'è scritta, abbia dopo i costi un vantaggio vero di **almeno +0,25 R per trade**, la soglia utile al metro. È soggettiva. Dipende da quanto è solida la fonte, da quante conferme indipendenti ha e da quanto l'idea è nota e sfruttata. **Va rivista dal DGS.**
- **Potenza** [CALCOLATO]: probabilità che la macchina promuova l'idea **se** il vantaggio è vero. Formula del progetto Φ((μ − 0,20)·√n/σ − 1,96), dove n sono i trade in 1.000 sedute e σ la deviazione per trade. Controllo: μ = 0,25, n = 1.000, σ = 1,25 dà 24,35%, il valore di riferimento del progetto.
- **Probabilità di promozione** — **scenario illustrativo** (DGS-30 §2, 08/12: la formula concentra lo scenario favorevole a +0,25 R e quello sfavorevole alla frontiera +0,20 R; un vantaggio vero di +0,24 R appartiene al complemento e passerebbe con il 22,36% per I-03. Non è una probabilità predittiva) [CALCOLATO dalle due precedenti] = a priori × potenza + (1 − a priori) × 2,5%. Il 2,5% è il **massimo** di falsi positivi del metro; per un'idea senza alcun vantaggio è molto meno (0 su 2.000 nella misura del 22/11).
- **Se promossa, probabilità che sia vera** = a priori × potenza / probabilità di promozione. Con il 2,5% pieno è un **minimo**.
- **n e σ** sono stime per il numero di trade e per la dispersione, da sostituire con le misure dello screening.

**Il messaggio dei numeri, detto chiaro.** Con queste stime, ogni idea ha circa il 3–5% di probabilità di essere promossa, e una promossa è vera almeno nel 25–55% dei casi. Il metro è severo: chiede un vantaggio sopra +0,20 R per trade, e per l'oro intraday la letteratura non mostra vantaggi così grandi in modo solido. Quindi:
- servono **molte** idee;
- conta molto il **numero di trade** (la potenza cresce con √n);
- la **prova in avanti** resta il giudice vero.

## Idee che il banco di oggi può studiare

| Id | Idea | Famiglia | Trade in 1.000 sedute | σ | A priori | Potenza a +0,25 / +0,30 R | Promozione | Vera se promossa |
|---|---|---|---|---|---|---|---|---|
| I-01 | ORB Londra (H-002) | rottura di un intervallo d'apertura | ~605 | 1,25 | 10% | 16,5% / 50,3% | 3,9% | ≥ 42% |
| I-02 | Rottura del range asiatico all'apertura di Londra | rottura di un intervallo d'apertura (**stessa famiglia di I-01**) | ~700 | 1,25 | 8% | 18,4% / 56,2% | 3,8% | ≥ 39% |
| I-03 | Momento intraday: il primo tratto della sessione USA predice l'ultimo | momento intraday | ~900 | 1,0 | 8% | 32,3% / 85,1% | 4,9% | ≥ 53% |
| I-04 | Stagionalità oraria: «l'Asia compra, l'Occidente vende» | stagionalità oraria | ~1.000 | 1,0 | 5% | 35,2% / 88,5% | 4,1% | ≥ 43% |
| I-05 | Movimento attorno all'asta LBMA (10:30 e 15:00 di Londra) | microstruttura / asta | ~1.500 | 1,0 | 3% | 49,1% / 97,2% | 3,9% | ≥ 38% |
| I-06 | Ritorno dopo un eccesso della prima ora | ritorno alla media | ~350 | 1,0 | 5% | 15,3% / 46,4% | 3,1% | ≥ 24% |

[CALCOLATO] i numeri delle ultime quattro colonne, dalle stime delle prime.

### I-01 · ORB Londra (H-002)
- **Idea:** rottura del range BID 08:00–08:30 di Londra, ingresso alla candela successiva, stop al lato opposto. È la strategia su cui la macchina è stata costruita.
- **Perché l'oro:** l'apertura di Londra è il primo momento di liquidità piena dopo l'Asia.
- **Fonte:** pratica diffusa; nessuno studio pubblicato specifico sull'oro dopo i costi. Gli studi accademici sull'ORB riguardano azioni e indici; una replica non accademica su cinque indici trova il vantaggio lordo ma circa zero dopo i costi.
- **Obiezione provvisoria di Claude** (quella vera la scrive un altro modello): è l'idea più nota e più sfruttata; il filtro «6 × costo» scarta il 39,5% dei giorni e non è mai stato giustificato.
- **Che cosa ha visto chi propone:** **i risultati di H-002 sullo sviluppo sono già noti** (documento del 15/11, `collaborazione/da-revisori-esterni/2026-11-15-nucleo-statistico-e-incidente.md`). Lo sviluppo non è più una prova pulita per questa famiglia: restano la riserva e la prova in avanti.
- **Fattibilità:** sì, ed è già il banco attuale.
- **Lavoro mancante:** quasi nullo per la verifica. Prima di provarla va deciso il destino delle versioni già viste (v3, v3.2).

### I-02 · Range asiatico all'apertura di Londra
- **Idea:** si usa il range della notte asiatica (per esempio 00:00–07:00 di Londra) al posto del range 08:00–08:30; ingresso alla rottura dopo l'apertura di Londra.
- **Perché l'oro:** la notte asiatica dell'oro è un intervallo lungo e relativamente calmo.
- **Fonte:** pratica diffusa fra i trader al dettaglio; nessuno studio solido trovato.
- **Obiezione provvisoria:** è una variante di I-01: conta nella **stessa famiglia** e rende il metro più severo per entrambe.
- **Fattibilità:** dati sì (i file Dukascopy coprono il giorno intero). Il codice no: sessione e dati indispensabili sono costanti fisse per H-002 (08:00–16:45), quindi serve un simulatore parametrico.
- **Lavoro mancante:** medio (simulatore parametrico, dati indispensabili per scheda).

### I-03 · Momento intraday
- **Idea:** il rendimento del primo tratto della sessione (per esempio la prima mezz'ora dall'apertura di New York) predice la direzione dell'ultimo tratto; si entra solo nell'ultimo tratto.
- **Perché l'oro:** l'effetto è documentato su più di 60 futures (azioni, obbligazioni, materie prime, valute) dal 1974 al 2020 (Baltussen, Da, Lammers, Martens, *Journal of Financial Economics* 142, 2021). La spiegazione proposta è la copertura di posizioni corte in opzioni, che spinge a comprare quando sale e vendere quando scende.
- **Fonte:** la più solida del catalogo. Non ho trovato **le cifre specifiche per l'oro** nei riassunti: vanno lette nel testo completo.
- **Obiezione provvisoria:** il vantaggio per trade negli studi è piccolo rispetto alla dispersione. +0,25 R per trade è molto più di quanto suggeriscano.
- **Fattibilità:** dati sì. Codice: simulatore nuovo (uscita a orario, niente range), sessione diversa da H-002.
- **Lavoro mancante:** medio-alto.

### I-04 · Stagionalità oraria «l'Asia compra, l'Occidente vende»
- **Idea:** comprare all'apertura asiatica e chiudere all'apertura europea (o l'inverso nelle ore americane).
- **Perché l'oro:** domanda fisica asiatica e diversi fusi.
- **Fonti:** una tesi di master della Copenhagen Business School («Gold Price Dynamics Around the Clock») trova un andamento «a cappello», con l'oro che sale nelle ore orientali e scende nel resto del giorno. Commenti recenti di StoneX e del World Gold Council (2026) riportano lo stesso schema, ma su periodi brevi e senza test.
- **Obiezione provvisoria:** fonte debole (tesi non pubblicata, commenti); lo schema potrebbe dipendere dal periodo; il vantaggio per trade è probabilmente piccolo rispetto alla dispersione notturna.
- **Fattibilità:** dati sì; codice come I-02.
- **Lavoro mancante:** medio.

### I-05 · Asta LBMA
- **Idea:** movimento del prezzo nei minuti attorno all'asta di Londra (10:30 e 15:00).
- **Fonte:** Caminschi e Heaney, *Journal of Futures Markets* 34 (2014): sul vecchio fissaggio pomeridiano, le operazioni nei primi minuti predicevano la direzione del prezzo fissato. Nel 2014 l'autorità britannica ha multato Barclays per la manipolazione del fissaggio; nel 2015 il fissaggio è stato sostituito dall'asta elettronica LBMA Gold Price.
- **Obiezione provvisoria:** è il caso tipico di anomalia **scomparsa** dopo la scoperta e il cambio di regole. La riserva (2005–2023) mescola i due regimi. L'effetto stava nei primi minuti: la barra al minuto è al limite della precisione.
- **Fattibilità:** precisione temporale al limite (stato «in attesa di banco» probabile).
- **Lavoro mancante:** alto.

### I-06 · Ritorno dopo un eccesso della prima ora
- **Idea:** dopo un movimento molto ampio nella prima ora di Londra, entrare nel verso opposto.
- **Fonte:** pratica diffusa; le prove sono miste e in parte contrarie (I-03 dice il contrario).
- **Obiezione provvisoria:** è l'opposto di I-03, quindi al massimo una delle due può avere ragione nello stesso regime; pochi trade.
- **Fattibilità:** sì, con simulatore nuovo.
- **Lavoro mancante:** medio.

## Lista a parte: idee che il banco di oggi non può ancora provare

| Id | Idea | Che cosa manca |
|---|---|---|
| I-07 | Compressione della volatilità e rottura (giornate NR4 o NR7) | **Troppi pochi trade:** circa 140–250 in 1.000 sedute, sotto il minimo di 300 (D-37). Servirebbe una finestra più lunga o più mercati. |
| I-08 | Momento di serie storica su orizzonte di mesi (Moskowitz, Ooi, Pedersen, *Journal of Financial Economics* 2012: 58 futures, materie prime comprese; cifre per l'oro da leggere nel testo) | Troppi pochi trade per il metro con 1.000 sedute; è una strategia da portafoglio multi-mercato. |
| I-09 | Notizie macro USA (CPI, FOMC, occupazione) | Calendario storico delle notizie (P-08); gli spread si allargano; le regole FTMO sulle notizie vanno controllate. Nessuno studio solido trovato sulla deriva dopo l'annuncio. |
| I-10 | Relazioni con altri mercati (argento, dollaro, rendimenti reali) | Dati di altri mercati: è la «fabbrica multi-mercato» di D-46. |

## Scelta del titolare (D-68, 04/12)

Prima **I-03**, poi I-04 e I-02. Le obiezioni vere e la revisione delle probabilità a priori le scrive il DGS.

## Che cosa si chiedeva al titolare

1. **Quali idee meritano tempo.** La proposta di Claude:
   - **I-03** è l'unica con una fonte accademica solida;
   - **I-04** e **I-02** costano poco, una volta fatto il simulatore parametrico;
   - **I-01** resta il riferimento, ma lo sviluppo non è più pulito.
2. **Chi scrive le obiezioni vere** (il DGS o un critico separato) e rivede le probabilità a priori.

## Fonti

- [Baltussen, Da, Lammers, Martens, «Hedging demand and market intraday momentum», JFE 2021 (IDEAS)](https://ideas.repec.org/a/eee/jfinec/v142y2021i1p377-403.html); [testo](https://www3.nd.edu/~zda/intramom.pdf)
- [Caminschi, Heaney, «Fixing a leaky fixing», Journal of Futures Markets 2014 (IDEAS)](https://ideas.repec.org/a/wly/jfutmk/v34y2014i11p1003-1039.html)
- [Gold Price Dynamics Around the Clock, tesi CBS](https://research.cbs.dk/en/studentProjects/gold-price-dynamics-around-the-clock/)
- [StoneX, «Asia buys the dip, US hammers the rip», 16/11/2026](https://www.stonex.com/en-gb/news-and-analysis/gold-outlook-asia-buys-the-dip-us-hammers-the-rip-2026-11-16/)
- [Replica non accademica dell'ORB su cinque indici (MQL5)](https://www.mql5.com/en/blogs/post/776235)
- [Moskowitz, Ooi, Pedersen, «Time series momentum», JFE 104(2), 2012, 228–250 (EconPapers)](https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250): 58 futures e forward (indici, valute, materie prime, obbligazioni), persistenza da 1 a 12 mesi. Le cifre specifiche per l'oro non sono nei riassunti: da leggere nel testo.
