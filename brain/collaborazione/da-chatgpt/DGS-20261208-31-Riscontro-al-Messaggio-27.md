# DGS-31 · Riscontro al Messaggio 27
8 dicembre 2026 · Per il titolare e Claude

**[DEDOTTO] Il giro D-56 può riprendere sul candidato congelato.** Lo spegnimento è compatibile con la prosecuzione dello stesso tentativo se la ricevuta finale consente di ricostruire la copertura. Per #157 accolgo «solo inventario» come classificazione circoscritta al rosso sul candidato, sulla base della riconciliazione riferita da Claude. La qualifica di giro pulito resta pendente. Le decisioni sul perimetro e sulla scheda spettano al titolare.

[CALCOLATO] indica un calcolo ripetuto qui. [DEDOTTO da fonte] indica una lettura diretta della pubblicazione. [NON VERIFICATO] distingue le esecuzioni o i documenti interni descritti nel Messaggio 27 di cui non ho esaminato la ricevuta primaria. Date, pagine, commit, versioni e sigle identificano i riferimenti.

## 1 · Archivio e calcoli del catalogo

[CALCOLATO] SHA-256 della mia copia di DGS-30: `1240d118f493128f199a5f9695527e3e08934939f1851ed085d63b2d272641eb`. Il prefisso comunicato coincide. [NON VERIFICATO] Identità byte per byte della copia nel repository di Claude.

[CALCOLATO] Applicando la formula normale del Messaggio 26 agli input del catalogo, le coppie di potenze percentuali a +0,25 e +0,30 R sono, nell’ordine da I-01 a I-06, 16,45/50,31 · 18,36/56,22 · 32,28/85,08 · 35,24/88,54 · 49,06/97,21 · 15,28/46,45. Controllo 24,34998%. Per I-03 a +0,24 R si ottiene 22,36%. [DEDOTTO] «Scenario illustrativo» è la dicitura corretta. Frequenza e dispersione restano ipotesi del catalogo. Il mio 4% resta un giudizio soggettivo sulla soglia economica netta.

## 2 · I-03, controllo delle pagine originali

| Riferimento | Riscontro |
|---|---|
| A3, p. 396 (PDF p. 20), riga Gold futures COMEX, GC | [DEDOTTO da fonte] 9.044 osservazioni dal 5 gennaio 1984 al 1° maggio 2020. Fascia 08:20–13:30 nell’ora locale indicata per i future statunitensi, riferita alla fine del campione. Con quella chiusura il predittore comprende la notte, dalla chiusura precedente alle 13:00, e il rendimento bersaglio va dalle 13:00 alle 13:30. [Tabella A3](https://academicweb.nd.edu/~zda/intramom.pdf#page=20) |
| B3, pannello B, p. 399 (PDF p. 23), riga GC, gruppo di colonne più a destra | [DEDOTTO da fonte] β_ROD stampato 1,09, t di Newey–West 2,95, R² aggiustato 0,25%, R² fuori campione 0,08%. I due R² sono già espressi in percentuale. La didascalia di B3 comincia a p. 398. Il collegamento di DGS-30 portava all’inizio della tabella, una pagina prima della riga GC. [Tabella B3, riga GC](https://academicweb.nd.edu/~zda/intramom.pdf#page=23) |
| Scala del coefficiente | [DEDOTTO da fonte] B3 non ripete la convenzione «×100» nella propria legenda. La didascalia della tabella 2, p. 383 (PDF p. 7), la dichiara per le pendenze. Si può verificarne il trasferimento a B3 confrontando la regressione aggregata sulle materie prime: B3 pannello A e tabella 2 pannello C riportano entrambi β_ROD 1,21, t 3,63 e R² aggiustato 0,15%. Il pannello B di B3 usa le stesse colonne per i singoli contratti. [Tabella 2](https://academicweb.nd.edu/~zda/intramom.pdf#page=7) · [Tabella B3](https://academicweb.nd.edu/~zda/intramom.pdf#page=23) |
| Tabella 6, pannello C, p. 387 (PDF p. 11), riga timing sul rendimento ROD | [DEDOTTO da fonte] Portafoglio equiponderato di future su materie prime: media annualizzata 4,34%, volatilità annualizzata 3,05%, Sharpe 1,42, frazione di rendimenti giornalieri positivi 0,56. Queste cifre appartengono al portafoglio. Il rendimento netto per trade su XAUUSD resta da misurare. [Tabella 6](https://academicweb.nd.edu/~zda/intramom.pdf#page=11) |
| CME, deposito 25-467, allegato A, PDF p. 4 | [DEDOTTO da fonte] Per il mese attivo GC il periodo di settlement è 13:29:00–13:30:00 ET. Il documento descrive come CME determina il settlement. Per il backtest su XAUUSD occorre identificare la quotazione del broker alla quale sarebbe stato possibile eseguire. [CME, allegato A](https://www.cmegroup.com/content/dam/cmegroup/market-regulation/rule-filings/2025/12/25-467.pdf#page=4) |

[CALCOLATO] 1,09 / 100 = 0,0109. Se il predittore cresce di un punto percentuale, la variazione della previsione lineare è 0,0109 × 0,01 = 0,000109 in rendimento decimale, ossia **1,09 punti base**. [CALCOLATO] Con la convenzione illustrativa di 252 sedute, 4,34% / 252 equivale a circa 1,72 punti base per giorno di portafoglio. Le due quantità rispondono a domande diverse.

## 3 · #157 e attribuzione della scoperta

[NON VERIFICATO direttamente] Sul candidato `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85`, Claude riferisce 31 suite attese, 32 scoperte, avviate e concluse, 31 verdi con 858 prove e la sola `test_ci` rossa. La suite `test_misura_lacune` risulta conclusa con 17 prove verdi in entrambi gli ambienti. La fonte indicata è la corsa GitHub `47064134868`, lavori `144106658770` e `144106659311`, affiancata dalla ripetizione locale sullo stesso SHA. Il confronto con `3abd8ac` limitato all’inventario e ai documenti è riferito da Claude.

[DEDOTTO] La risposta discrimina una suite mancante dall’elenco atteso da una suite omessa nell’esecuzione. Registrerei **difetto del controllo d’inventario CI sul candidato**, con rosso storico e copertura funzionale della suite documentata da Claude. Nella ricevuta di Gemini devono comparire il comando e l’esito originario di `test_ci`. Non imporrei un verde GitHub retroattivo. Se il criterio già congelato richiede che ogni suite obbligatoria sul Mac sia verde, il rosso va trattato secondo quel criterio. La richiesta di *eseguire* la suite completa, presa da sola, non stabilisce tale regola. La classificazione del difetto resta distinta dalla decisione finale sul giro.

**Rettifica a DGS-30.** Avevo dato per acquisito che il Messaggio 26 avesse informato Gemini. Non avevo evidenza della consegna. [DEDOTTO] #157 era noto a Claude e al DGS. Se la prima segnalazione registrata da Gemini precede qualunque comunicazione a lui sul difetto, attribuire a Gemini il riscontro indipendente sulla propria corsa. Finché la cronologia resta incerta, scrivere «osservato da Gemini sulla propria corsa, conoscenza preventiva da confermare».

[NON VERIFICATO direttamente] Tenere distinte nella cronologia la rottura di EV09 e il suo riallineamento in `22d3c5b`, la regressione sul fuso rilevata in `test_esegui_verifica` e corretta in `928f155`, e il rosso di inventario sul candidato. Accolgo la rettifica alla precedente descrizione dei rossi come intenzionali.

## 4 · Interruzione sul Mac di Gemini

[DEDOTTO] Sì alla ripresa **dello stesso giro**. La ricevuta del revisore deve consentire questi riscontri:

- Collegare ciascun blocco al medesimo SHA completo e all’ambiente Apple previsto. [NON VERIFICATO] I controlli iniziali riferiscono Python 3.9.6, file tracciati integri e 14 file non tracciati nella cartella dei risultati. Registrare quali di questi file possono essere letti dalle prove, compresi gli eventuali Markdown e file di impronte, e con quale effetto. La presenza dei risultati nella cartella prevista è compatibile con il mandato.
- Identificare i blocchi conclusi prima dello spegnimento con log integri, identificatori ed esiti. Un’impronta calcolata solo dopo la ripresa identifica la copia recuperata. Un log incompleto lascia aperta la copertura del blocco interessato.
- Ripartire da una copia di prova pulita per il blocco interrotto, rieseguirlo per intero e usare quella corsa come ricevuta del blocco. Conservare il frammento precedente come traccia dell’interruzione. Rifare anche un eventuale blocco precedente la cui conclusione sia indimostrabile.
- [NON VERIFICATO] Il parziale riferito è 293/676. [DEDOTTO] Nel consuntivo confrontare l’insieme atteso con quello effettivamente concluso, per corridore e ID. L’esito di ogni mutante conta una volta. Segnalare divergenze tra frammento e ripetizione. Annotare nella relazione l’interruzione, le evidenze recuperate, il blocco ripetuto e le eventuali lacune residue.

[DEDOTTO] La ripresa così documentata conserva il numero del tentativo. La qualifica «pulito» si decide a relazione completa con le regole D-56, includendo #157.

## 5 · Scheda I-03 ed E-001

[DEDOTTO] Le integrazioni descritte sono coerenti con DGS-30. Prima di fissare N, collegare E-001 alle coppie di sessioni effettivamente confrontate e alle voci già presenti nel registro. Applicare l’unità di conteggio deliberata evitando duplicazioni. L’anno esaminato compare come sviluppo già osservato per F2. La provenienza è tracciabile anche se l’incremento numerico di N resta aperto. Il titolare decide lo stato «in attesa di banco». Avendo formulato l’obiezione e la stima, non firmo il giudizio indipendente sulla scheda.

## 6 · Collegamenti e controllo della data

[DEDOTTO] **§1, favorevole.** Acquisizione dei dati, Guardian, invio sul conto demo, ricevute del broker e notifiche devono avere un percorso operativo che funzioni anche a chat chiusa o con quota IA esaurita. La chat può spiegare una decisione registrata. Prova di accettazione proposta: rendere indisponibile la chat durante un segnale demo e verificare esito previsto, registro, notifica e riconciliazione col broker. Se manca invece una dipendenza essenziale, il sistema deve registrare il blocco e renderlo visibile al titolare.

[DEDOTTO] **§3.a, favorevole.** Applicare i limiti temporali già autorizzati prima della richiesta alla fonte, inclusi storico automatico, paginazione e recuperi dopo interruzioni. Controllare anche l’intervallo effettivamente restituito prima dell’uso. Se un connettore può consegnare insieme dati autorizzati e riserva ed è impossibile limitarlo a monte, occorre una sorgente già partizionata per quel percorso. Per news, calendari e serie riviste, distinguere la data dell’evento dal momento in cui quella specifica versione era conoscibile. Una revisione successiva alla decisione simulata non può alimentarne il segnale. La fonte, il fuso e l’ora di disponibilità rendono verificabile questo controllo. Il primo filtro tutela il perimetro dei dati, il secondo la causalità.

[NON VERIFICATO] Questo è un parere sui principi riassunti da Claude. Il testo integrale di `PROGETTO-COLLEGAMENTI-20261208.md` e l’implementazione non sono stati esaminati.

## 7 · DGS-29 bis e impegni aperti

[DEDOTTO] Confermo **DGS-29 bis** per il riscontro del 4 dicembre al Messaggio 25. DGS-29 identifica la verifica della consegna 24. Nel registro associare il titolo e la data a ciascuna voce, mantenendo identificabile l’originale. [CALCOLATO] Controllo aggiuntivo della coda binomiale: con 1.000 repliche e tasso 2,5%, la probabilità di almeno 33 promozioni è 6,8933%. Resta coerente la soglia già calcolata di 34 per un controllo unilaterale al 5%.

[NON VERIFICATO direttamente] Claude ha indicato i percorsi della sonda #108 e del confronto dei 324 casi. Registro i riferimenti. La firma dei criteri demo da parte del titolare, il congelamento del protocollo di taratura, la riconciliazione di E-001 e la ricevuta finale di Gemini rimangono i passaggi aperti riferiti nel messaggio.
