# DGS-35 · Quanto tempo può far risparmiare una copertura
12 dicembre 2026 · Riscontro al Messaggio 31 dell’8 dicembre · Per il titolare e Claude

## Parere per la decisione

**[DEDOTTO] Sì, la correlazione può accorciare la prova. La condizione è che la riduzione del rumore compensi la perdita di vantaggio netto rispetto alla soglia economica.** Una copertura può rendere il conto più stabile e insieme peggiorare la probabilità di promozione. Per la prima verifica documentale darei priorità a una regola di valore relativo su strumenti liquidi dello stesso settore, applicabile a più coppie senza gambe condivise. Fra i nomi riferiti approfondirei per primi US500/US100 e WTI/Brent per ragioni diverse: orario cash comune nel primo caso, legame economico diretto nel secondo. L’oro/argento è un confronto utile. Una proprietà della coppia, da sola, non stabilisce in che direzione operare.

**[NON VERIFICATO]** Nessuna delle vie ha qui una probabilità prudente di promozione dimostrata sul conto. Mancano distribuzione netta condizionata ai segnali, frequenza eseguibile, dipendenza residua fra coppie e costi effettivi. La soglia del 50% di potenza in 12 mesi è la proposta di DGS-33, ancora soggetta alla decisione del titolare. Una potenza del 50% *se la media vera è +0,25 R* non misura la probabilità che la strategia possieda quel vantaggio.

[CALCOLATO] L’impronta della copia disponibile di DGS-34 è `ad68ac563b899f6ec217079dd0846484d93bbc354e97eb9e68ee9733ad57a7f9`. Gli estremi comunicati coincidono. [NON VERIFICATO] Copia nel repository di Claude, script, log dei due interpreti e contratti della demo. Ho ricalcolato dalle ipotesi del messaggio, senza accedere a serie del progetto.

**Rettifica alla ricevuta della fonte.** [DEDOTTO da fonte] La dicitura «tutti ×100» va corretta. In B3 la pendenza 1,09 si interpreta come 0,0109, i due R² sono già percentuali (0,25% e 0,08%), mentre la statistica t è **2,95** e conserva quel valore. Ho ricontrollato anche il documento CME 25-467, p. 4, che indica 13:29–13:30 ET per il settlement del mese attivo GC. [B3](https://academicweb.nd.edu/~zda/intramom.pdf#page=23) · [Scala, tabella 2](https://academicweb.nd.edu/~zda/intramom.pdf#page=7) · [CME](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/rule-filings/2025/12/25-467.pdf#page=4)

## A · Ricalcolo e fragilità del risultato

[CALCOLATO] Una lettura terminale, quota unilaterale 2,5%, quantili normali esatti, σ nota, osservazioni indipendenti equivalenti. Per una media μ superiore al confine c, il minimo intero alla potenza p è l’arrotondamento **per eccesso** di [(z₀,₉₇₅ + zₚ)σ/(μ−c)]². L’obiettivo è +0,25 R e c = +0,20 R. Una coppia completata fornisce un risultato economico. Ordini, gambe e riempimenti parziali non sono repliche.

| Scenario | σ residua | n continuo all’80% | Minimo intero | Nel messaggio |
|---|---:|---:|---:|---:|
| Gamba singola | 1 | 3.139,552 | 3.140 | 3.140 |
| ρ = 0,7 | 0,714143 | 1.601,171 | **1.602** | 1.601 |
| ρ = 0,8 | 0,600000 | 1.130,239 | **1.131** | 1.130 |
| ρ = 0,9 | 0,435890 | 596,515 | 597 | 597 |
| R ridotta al 60%, c numericamente fermo a 0,20 | 1 | 167,195 | **168** | 167 |
| R ridotta al 60%, c economico invariato | 1 | 1.130,239 | **1.131** | 1.130 |

[CALCOLATO] Con 1.601 e 1.130 trade le potenze sono 79,9958% e 79,9917%. I due valori appaiono prossimi all’80% per arrotondamento. Usare tutta la precisione fino al confronto. Nel ridimensionamento le frazioni esatte sono 0,25/0,6 e 0,20/0,6.

**[CALCOLATO] Le dodici percentuali di Claude tornano.** Si arrotonda all’intero più vicino una volta sola l’informazione equivalente disponibile n = 226,8 k/[1+(k−1)r], dove r è la correlazione dei risultati netti delle coppie tra loro. Si calcola Φ[(μ−c)√n/σ−z₀,₉₇₅]. Il consumo di quota di eventuali altre candidate è escluso da questo esempio.

| Coppie e σ | r = 0 | r = 0,10 | r = 0,20 |
|---|---:|---:|---:|
| 4 · 0,600 | 70,9% | 59,5% | 51,0% |
| 8 · 0,600 | 94,4% | 77,7% | 63,0% |
| 4 · √0,51 | 55,9% | 45,6% | 38,5% |
| 8 · √0,51 | 84,7% | 62,8% | 48,6% |

### Quanto vantaggio si può perdere

[CALCOLATO] Per σ = 0,60 R, il minimo di media vera che dà il 50% di potenza è c + z₀,₉₇₅ σ/√n. La tabella mostra la sensibilità a costi o vantaggio perso per copertura. Se μ è già netta, non sottrarre di nuovo gli stessi costi.

| Coppie · r | n equivalente | μ necessaria al 50% | Potenza a +0,25 R | A +0,24 R | A +0,23 R |
|---|---:|---:|---:|---:|---:|
| Una coppia | 227 | +0,2781 | 24,06% | 16,97% | 11,38% |
| 4 · 0,10 | 698 | +0,2445 | 59,55% | 42,13% | 26,14% |
| 4 · 0,20 | 567 | +0,2494 | 50,97% | 35,48% | 22,08% |
| 8 · 0,10 | 1.067 | +0,2360 | 77,70% | 58,62% | 37,19% |
| 8 · 0,20 | 756 | +0,2428 | 62,98% | 44,95% | 27,92% |

[CALCOLATO] Con quattro coppie e r = 0,10, il margine è appena **0,00549 R**. Se la quota individuale scende dal 2,5% all’1,25%, la potenza a +0,25 R passa dal 59,55% al **48,41%**. Nell’ipotesi prudente di DGS-34, σ iniziale 1,25 R e 0,7 trade per seduta, una correlazione interna di 0,8 lascia σ = 0,75. A r = 0,10 si ottiene **34,22% con quattro coppie e 48,43% con otto**. Il caso con otto coppie supera inoltre il numero di coppie già identificate nel messaggio. Con una sola coppia, σ iniziale 1 e 227 trade, occorrerebbe |ρ| circa 0,923 o superiore per arrivare al 50%, sempre a vantaggio invariato.

**Controllo di plausibilità economica.** [CALCOLATO] Il confine 0,20 dista appena 0,05 da 0,25. Per il 50% di potenza a quota piena l’errore standard deve scendere a circa 0,02551 R. Ciò implica μ/SE ≈ **9,80** rispetto allo zero. Nel modello indipendente con un anno di flussi equivalenti è un rapporto segnale/rumore annuale molto elevato. È un vincolo imposto insieme da orizzonte, obiettivo e confine. Non va equiparato automaticamente allo Sharpe di un conto con capitale variabile. Come confronto di scala, gli Sharpe lordi di classe di I-03 vanno da 0,87 a 1,73. [Tabella 6](https://academicweb.nd.edu/~zda/intramom.pdf#page=11)

## B · Quanto costa stimare il rapporto di copertura

[DEDOTTO] X e Y sono i P&L lordi in valuta comune per unità negoziabile, sullo stesso intervallo e nelle occasioni in cui la regola entrerebbe. Orientare X secondo il segnale e Y coerentemente con la sottrazione. La coppia vale X − hY − costi. Per le sole variazioni lorde, h* = Cov(X,Y)/Var(Y) = ρσ_X/σ_Y. Completando il quadrato si ottiene

**Var(X − hY) = σ_X²(1−ρ²) + σ_Y²(h−h*)².**

Il primo termine è il minimo teorico. Il secondo misura l’errore rispetto alla copertura ottimale del periodo futuro, includendo il rapporto effettivo dopo arrotondamento dei lotti. La media netta è E[X] − hE[Y] − E[costi] per h fisso. Con una regola dinamica si usa E[hY]. Una gamba che toglie il movimento comune può togliere proprio il rendimento atteso. Costi aleatori e asincronia cambiano anche la varianza.

[CALCOLATO] Con σ_X = σ_Y = 1, ρ = 0,8 e μ netta mantenuta artificialmente a +0,25 R:

| Errore assoluto su h | σ risultante | Trade minimi all’80% |
|---:|---:|---:|
| 0 | 0,6000 | 1.131 |
| 0,10 | 0,6083 | 1.162 |
| 0,20 | 0,6325 | 1.256 |
| 0,40 | 0,7211 | 1.633 |

[CALCOLATO, modello ideale] Con n₀ coppie di osservazioni indipendenti gaussiane, regressione lineare con intercetta, omoschedasticità, finestra di stima separata e regime stabile, E[(ĥ−h*)²] = σ_res²/[σ_Y²(n₀−3)] per n₀ > 3. Infatti, condizionatamente ai regressori, la varianza della pendenza è σ_res²/Σ(Y−Ȳ)² e la somma standardizzata segue un χ² con n₀−1 gradi di libertà. La radice della varianza condizionale futura media diventa σ_res√[1+1/(n₀−3)]. Per σ_res = 0,6 e n₀ = 20, 60, 252 si ottengono rispettivamente **0,6174, 0,6052 e 0,6012 R**. Questa è la penalità media sulla sola pendenza nel modello ideale. Non è un intervallo prudente sulla potenza, né include l’incertezza della media dovuta a una gamba con rendimento atteso diverso da zero.

[CALCOLATO] Se h rimane 0,8 ma la correlazione scende a 0,6 con volatilità unitarie, σ sale a √0,68 = **0,8246**, per **2.135 trade** all’80% a media invariata. Per il progetto conta soprattutto collaudare la rottura del regime, la liquidità e il risultato netto. Ripetere stima, arrotondamento ed esecuzione in ciascuna replica del collaudo, mantenendo la cronologia.

## C · Valutazione delle vie

Le righe bibliografiche sono [DEDOTTO da fonte], le priorità sono [DEDOTTO]. Per «tenuta» distinguo verifiche su campioni successivi e studi su strumenti affini. [NON VERIFICATO] Per nessuna riga ho trovato una replica prospettica, dopo pubblicazione e al netto delle condizioni del conto MT4 del titolare, della stessa regola qui ipotizzata. I numeri di correlazione degli studi non possono essere trasferiti direttamente fra frequenze, coppie e segnali.

### 1 · Coppie dello stesso settore

Rad, Low e Faff studiano azioni USA su dati giornalieri 1962–2014. I rendimenti medi mensili in eccesso dopo i costi modellati risultano 38, 33 e 5 punti base per distanza, cointegrazione e copula. Dal 2009 calano le opportunità dei primi due metodi. Wilkens trova su azioni tedesche 2000–2023 che i costi erodono spesso i ritorni. Per il petrolio, lo studio su WTI, Brent e raffinati del 2003–2010 riporta durate di 9–55 giorni nelle categorie migliori e un forte deterioramento nel 2008. Assumere 226,8 trade annui per coppia è quindi una scelta da dimostrare. [Rad et al.](https://doi.org/10.1080/14697688.2016.1164337) · [Wilkens](https://ideas.repec.org/a/kap/fmktpm/v39y2025i2d10.1007_s11408-025-00467-8.html) · [Petrolio](https://doi.org/10.1080/14697688.2012.715749)

Per oro e argento uno studio riporta ρ = 0,75 sui rendimenti annuali in eccesso dei future campionati mensilmente. È lontano dall’orizzonte di una mezz’ora. Come sensibilità userei 0,6 / 0,7 / 0,8 / 0,9 entro coppia e includerei anche un crollo del legame. Per le coppie distinte userei la griglia del messaggio più uno scenario di stress comune. Le gambe condivise inducono dipendenza anche fra residui. La correlazione dei rendimenti non garantisce il ritorno dello spread a un equilibrio. Una regola di continuazione relativa richiede un test diverso da una regola di convergenza. [Metalli, tabella 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6587048/)

**Demo e tempo.** MT4 potenzialmente idonea se entrambe le gambe sono attive ed eseguibili insieme. Ogni giro comporta le frizioni di entrambe. Il §A dà il vantaggio teorico e il suo limite. Sceglierei per la prima scheda un solo meccanismo motivato, con coppie disgiunte determinate per ragioni economiche prima di osservare le performance.

### 2 · Coprire un fattore comune

Per S&P 500 e future sull’indice, uno studio sui settlement settimanali 1992–2002 confronta rapporti costanti e variabili. Documenta riduzione del rischio nel campione. Una copertura oro/USDX è un caso più lontano, con sensibilità al dollaro che può dipendere dal regime. [Studio sulla copertura](https://ideas.repec.org/p/wpa/wuwpfi/0512018.html)

**Demo e tempo.** Due gambe e due costi, eventuale terza esposizione valutaria. [NON VERIFICATO] Contratto USDX attivo e compatibile sul conto. Per una riduzione del fabbisogno all’80%, a quota costante e media sopra il confine, deve crescere (μ_net−c)/σ. [CALCOLATO] Passando da σ = 1 a 0,6 con media originaria +0,25, occorre conservare più di **+0,23 R**. Proprio a +0,23 R servono nuovamente **3.140 trade**. Per attenuare il rischio di conto la copertura può avere valore anche sotto tale soglia.

### 3 · Lungo/corto trasversale

Miffre e Rallis confrontano 31 future su materie prime dal 1979 al 2004, con classificazioni e detenzioni di uno o più mesi. L’evidenza riguarda orizzonti molto più lunghi di I-03. Un lavoro successivo sul momentum dei fattori commodity, 1985–2022, segnala erosione da turnover. È una verifica affine. [Miffre e Rallis](https://doi.org/10.1016/j.jbankfin.2006.12.005) · [Studio successivo](https://doi.org/10.1002/fut.70022)

**Demo e tempo.** Ogni ribilanciamento costa sulle quantità scambiate. Nei piccoli universi MT4 le esposizioni settoriali e il ricambio possono dominare il risultato. Una graduatoria mensile dà dodici date annue di ribilanciamento, anche con molti titoli. Le code del portafoglio si misurano congiuntamente. Bassa priorità per la scadenza proposta.

### 4 · Un mercato anticipa un altro

Huth e Abergel esaminano dati tick francesi tra marzo e maggio 2010. La capacità di prevedere il movimento successivo del prezzo medio arriva a circa il 60% nell’esempio, mentre lo spread assorbe il profitto della regola con ordini a mercato. La variabile rilevante è la correlazione ritardata residua dopo latenza e aggiornamenti asincroni. [Articolo e campione](https://arxiv.org/pdf/1111.7103) · [Versione pubblicata](https://doi.org/10.1016/j.jempfin.2014.01.003)

**Demo e tempo.** Un solo strumento negoziato se il primo è un segnale. Servono due feed allineati e un controllo dell’ora di disponibilità. Un prezzo vecchio sul CFD ritardatario può risultare ineseguibile. Nessun fattore automatico √(1−ρ²) sul P&L. Dare priorità ad anticipi con durata documentata superiore alla latenza misurata; oggi questa durata è ignota.

### 5 · Calendario sulla stessa materia prima

Lubnau e Todorova studiano le scadenze energetiche dal 1992 al 2013, con coperture dinamiche e costi modellati. Riportano risultati favorevoli soprattutto per WTI e gas, inclusi Sharpe oltre 2 per molte combinazioni. [NON VERIFICATO] Frequenza esatta della serie nell’abstract consultato e replica identica dopo la pubblicazione. Scadenze vicine possono muoversi insieme e separarsi sui vincoli di stoccaggio o a ridosso della consegna. [Studio](https://ideas.repec.org/a/eee/eneeco/v51y2015icp312-319.html) · [Meccanica del calendario, esempio CME](https://www.cmegroup.com/articles/faqs/frequently-asked-questions-cme-fx-futures-calendar-spreads.html)

**Demo e tempo.** Servono almeno due mesi contrattuali distinti e simultaneamente negoziabili. Un CFD continuo da solo non basta. Un ordine spread nativo può limitare il rischio di sfasamento. Misurare prezzo eseguibile dello spread e oneri delle gambe evitando doppi conteggi. Per il conto descritto valuterei questa via soltanto dopo la verifica della disponibilità dei contratti, eventualmente con la seconda piattaforma. Un’elevata correlazione dei livelli non determina la dispersione del P&L in unità di rischio.

### 6 · Strategie diverse nello stesso conto

Asness, Moskowitz e Pedersen documentano correlazioni negative fra value e momentum su più classi a frequenza mensile, con campioni variabili fino al 2011. I risultati dello stesso stile possono invece essere positivamente correlati fra mercati. La trasferibilità a due strategie intraday su CFD resta aperta. [Studio](https://w4.stern.nyu.edu/facdir/lpederse/papers/ValMomEverywhere.pdf)

**Demo e tempo.** È la via più interessante a livello di conto quando esistono strategie idonee. A pari volatilità e pesi uguali, due strategie con correlazione r hanno varianza aggregata σ²(1+r)/2. [CALCOLATO] A r = −0,2 la dispersione è 0,632σ. A parità di margine economico sopra il confine, il fabbisogno teorico scende al 40%. Congelare priorità fra ordini, compensazioni, veti, capitale e costi. Con due risultati fortemente dipendenti nelle crisi il beneficio atteso può svanire. La validazione riguarda il conto aggregato.

### 7 · Riduzione di varianza nella misura

Con coefficiente b fissato prima, la media aggiustata è media(X) − b[media(C)−m]. L’errore di centratura produce distorsione b[m−E(C)]. Conoscere C prima dell’ingresso evita anticipazioni ma non rende nota la sua media, soprattutto nei soli istanti selezionati dal segnale. Porre m uguale alla media delle stesse osservazioni annulla esattamente l’aggiustamento.

[CALCOLATO, modello ideale] Con n osservazioni appaiate e una media di C stimata indipendentemente da M osservazioni della stessa popolazione, il rapporto di varianza ottimo è 1−ρ²M/(M+n). Deriva dalla minimizzazione di Var(X)/n + b²Var(C)(1/n+1/M) − 2bCov(X,C)/n. A M = n e ρ = 0,8 resta il 68% della varianza. Il 36% si raggiunge nel limite di una media nota. La storia di sviluppo non è automaticamente una replica indipendente e rappresentativa del futuro. In presenza di dipendenza servono covarianze di lungo periodo. [Controlli con media stimata](https://doi.org/10.1016/j.jcp.2020.109257)

**Parere.** Nessun costo di una seconda gamba se si tratta soltanto di una variabile statistica. Per I-03 manterrei la media netta originaria come misura primaria. Un nuovo stimatore richiede definizione del bersaglio, verifica del bias e taratura indipendente del metro prima dell’uso.

## D · Altre vie da distinguere

**Segnale sul residuo rispetto a più fattori.** Invece di scegliere un unico metallo o indice di confronto, si può definire prima un paniere di riferimento e misurare lo scostamento del singolo strumento dalla componente comune. Avellaneda e Lee, azioni USA 1997–2007, dati giornalieri, stimano per le strategie basate su componenti principali uno Sharpe dopo i costi di 1,44 nell’intero periodo e 0,90 nel 2003–2007. Ipotesi distinta, con rischio di instabilità delle esposizioni e costo di tutte le coperture effettive. Una regressione usata solo nel segnale lascia il rischio comune nella posizione negoziata. Nel modello di regressione ideale la varianza residua in popolazione è σ²(1−R²); il guadagno fuori campione richiede misurazione separata. Il piccolo universo della demo limita le applicazioni credibili. [Studio NYU](https://math.nyu.edu/~avellane/AvellanedaLeeStatArb20090616.pdf)

**Spread economico fra prodotto e materia prima.** Una relazione industriale offre un criterio di scelta anteriore alla correlazione osservata. Turquet, Bajgrowicz e Scaillet, dati giornalieri 2014–2024, riportano risultati netti positivi su alcune regole di ritorno della differenza fra nafta e Brent, con controllo delle prove multiple. Le due gambe richiedono coefficienti economici di conversione, liquidità ed esecuzione disponibili. Il risultato non si trasferisce a WTI/Brent. [NON VERIFICATO] Disponibilità della nafta sul conto, correlazioni dopo i segnali e sopravvivenza dopo la pubblicazione del 2025. Via secondaria, anche per la frequenza ignota degli scostamenti estremi. [Studio](https://doi.org/10.1016/j.eneco.2025.108620)

**Confronto appaiato demo–simulazione.** Sugli stessi segnali stimare la differenza di P&L fra fill demo e replay congelato, valorizzando a priori anche rifiuti, omissioni e parziali. [CALCOLATO] Se le due serie hanno la stessa σ e correlazione 0,95, la differenza ha varianza 0,10σ². Rispetto a due campioni di uguale taglia indipendenti, la varianza della differenza media è il 5%. Si può quindi chiarire molto prima se il danno di esecuzione eccede la tolleranza. Il confronto riguarda il costo incrementale. Aggiungere alla differenza la media del replay sul medesimo campione restituisce esattamente la media demo. Nessun vantaggio artificiale sulla prova assoluta di D-42. Una sola esecuzione demo, nessuna piattaforma aggiuntiva. [Confronti appaiati, NIST](https://www.itl.nist.gov/div898/handbook/toolaids/pff/prc.pdf#page=69)

**Stimare la covarianza con regolarizzazione.** Per rapporti o pesi multipli può essere utile avvicinare la covarianza campionaria a un modello più stabile, imponendo anche limiti di leva e turnover. Ledoit e Wolf documentano minore varianza fuori campione su azioni NYSE e AMEX, 1972–1995. Il metodo può attenuare gli errori di stima. I pesi che ne risultano cambiano il portafoglio. Frequenza di ribilanciamento e costi vanno inclusi; una riduzione del numero di trade richiesti non si può assegnare prima della misura. [Studio](https://www.ledoit.net/Improved_JEF2003.pdf)

## E · Costi di due gambe, contratto ed esecuzione

[DEDOTTO da tariffari, CALCOLATO per i totali] Esempi pubblici IG Italia, **un contratto della taglia indicata per gamba**, andata e ritorno, prezzo medio fermo, medesimo spread in entrata e uscita. Sono esempi meccanici di costo. Il rapporto 1:1 non rappresenta una copertura stimata. [NON VERIFICATO] Costo tipico della demo nelle finestre del progetto. Le specifiche possono differire tra versioni cash e a scadenza dello stesso sottostante.

| Coppia illustrativa | Spread × valore per punto | Costo complessivo del solo spread |
|---|---|---:|
| Spot Gold / Spot Silver | 0,7 × 100 USD + 2 × 50 USD | 170 USD |
| US Crude / Brent cash | 3 × 10 USD + 2,8 × 10 USD | 58 USD |
| US 500 / US Tech 100 cash, fascia USA del listino | 0,7 × 1 USD + 1,4 × 1 USD | 2,10 USD |
| Germany 40 / EU Stocks 50, contratti standard in fascia diurna comune | 1,8 × 25 EUR + 1,5 × 10 EUR | 60 EUR |

[Tariffario materie prime](https://www.ig.com/it/assistenza-e-supporto/articles/839942-quali-sono-i-dettagli-operativi-dei-cfd-sulle-materie-prime) · [Tariffario indici, contratti cash e fasce](https://www.ig.com/it/assistenza-e-supporto/articles/839933-quali-sono-i-dettagli-operativi-dei-cfd-sugli-indici)

Per ogni gamba usare quantità effettiva × valore monetario del punto × semisomma degli spread a entrata e uscita quando si parte dal mid. Con BID/ASK eseguibili lo spread è già incluso. Aggiungere commissioni applicabili, slittamento, conversione, carry, prestito o rollover se dovuti. Confrontare in R dividendo per lo stesso budget. Le cifre in valuta della tabella non danno una classifica di economicità: cambiano quantità, nozionali e rischio dei contratti. Per il conto servono mediana e coda dei costi condizionate all’orario e al segnale. In particolare, il rischio nell’intervallo fra gli ordini può superare il costo dello spread.

## F · Regola da congelare prima dei risultati

1. **Universo e segnali.** Specificare una relazione economica, un solo criterio di entrata e uscita, calendari, unità e lati, finestra comune, prezzi validi, gestione di scadenze e segnali simultanei. Una correlazione elevata fra rendimenti non basta a modellare un ritorno della differenza. Per un segnale di convergenza specificare anche come è definito lo scostamento, quale meccanismo dovrebbe richiuderlo e a quale orizzonte la previsione fallisce.
2. **Stima causale.** Solo quando autorizzato, stimare sullo sviluppo disponibile prima della prova e all’orizzonte della posizione. Per una prima specifica semplice proporrei una copertura statica stimata su una finestra dichiarata, su variazioni di P&L per lotto in valuta comune. Se stimata su rendimenti percentuali, convertire la pendenza in quantità usando nozionali, moltiplicatori e cambio osservabili all’ingresso. Congelare soglia minima di qualità, trattamento dei mancanti, arrotondamento, limiti d’esposizione e comportamento se una quantità ammessa manca. Un eventuale aggiornamento mobile va definito prima, con soli dati anteriori all’ordine. Il coefficiente di equilibrio del segnale e quello di minima varianza possono essere diversi.
3. **Rischio e ponte monetario.** Definire B₀ come budget monetario di riferimento per una decisione della strategia a parità di rischio, determinato dal capitale prima dell’ingresso. Fissare prima gli scenari di perdita congiunta, dislocazione, gap, una sola gamba eseguita, chiusura forzata e slittamento. Dimensionare entrambe le quantità affinché la perdita di scenario rispetti B₀ e i limiti aggregati del Guardian. Verificare anche lordo, margine e rischi condivisi. Utilizzare P&L netto della coppia / B₀ come misura di confronto. B₀ è un budget, non una garanzia sulla perdita massima.
4. **Traduzione esatta.** [CALCOLATO] Se B₀ = 100 EUR, confine 20 EUR e obiettivo 25 EUR. Con unità di visualizzazione B' = 60 EUR diventano 0,3333… R' e 0,4166… R'. La soglia invariata numericamente di 0,20 R' equivarrebbe a 12 EUR. Per la bocciatura, 0,10 R originari diventano 0,1666… R'. Se il rapporto B'/B₀ cambia da trade a trade, ricondurre ogni risultato a B₀ prima di fare la media. Con rischio effettivo o mandato diversi serve una nuova decisione economica del titolare.
5. **Dipendenza e taratura.** Costruire il vettore dei risultati netti per seduta con giorni senza segnali, lacune e posizioni aperte identificati. Stimare le dipendenze fra P&L delle coppie, inclusi ritardi e shock comuni, ricampionando gli stessi blocchi temporali per tutte le gambe. Se il bersaglio è la media per trade, conservare nella replica anche il numero di trade per seduta. Per R_P,t del conto la soglia e la potenza si calcolano sul conto. Nel collaudo sintetico includere i confini, la frequenza incerta, le code, il rapporto ristimato quando previsto e il budget effettivo. Il caso ad alta potenza sul foglio resta una previsione condizionata.

### Compatibilità e registro

- **D-29 e D-33.** Tutte le vie sono qui pianificazione documentale. Applicare l’autorizzazione temporale prima di qualsiasi acquisizione, anche ai dati ausiliari per h, alle correlazioni e ai rollover. Le nuove misure sullo sviluppo e i nuovi laboratori restano subordinati al perimetro deciso dal titolare.
- **D-46.** Confermo la registrazione delle griglie ipotetiche come pianificazione, conservando scenari e fonti. Una strategia, coppia, copertura, finestra, peso o variante selezionabile in base ai risultati osservati va tracciata secondo l’unità deliberata di N, anche quando viene scartata. Una sola specifica congelata con un solo esito di portafoglio può costituire una candidata. Se si cerca anche un vincitore per componente, quelle possibilità di selezione vanno considerate. Un confronto di esecuzione che diventa selettore di rendimento cambia funzione e va dichiarato.
- **D-66.** Per ogni via negoziata, controllare identità demo e limiti prima di ogni ordine, registrare l’ID della decisione e gli ID delle gambe, gestire in modo deterministico rifiuto, riempimento parziale, perdita di connessione, limite di tempo a gamba scoperta e rientro. Riconciliare col broker prima dei reinvii. Notificare subito blocchi, omissioni e rischio residuo. Due posizioni opposte identiche sullo stesso contratto neutralizzano il rischio direzionale nella quantità coincidente e possono lasciare oneri. Oro espresso in altre valute introduce esposizione valutaria. Queste trasformazioni non creano repliche indipendenti.

**Proposta al titolare [DEDOTTO].** Per accorciare la misura dell’esecuzione userei il confronto appaiato demo–replay. Per il vantaggio economico darei priorità documentale alle coppie disgiunte con una tesi sul movimento relativo, conservando il paniere misto di DGS-34 come confronto. Il mio giudizio riguarda quale ipotesi approfondire. Nessuna via raggiunge oggi il criterio prudente con evidenze sul conto. Prima di assegnare un anno alla prova, chiederei per la stessa specifica il margine netto sopra soglia, la frequenza realmente conseguibile e la dispersione aggregata dopo costi, errori di copertura e vincoli del Guardian.
