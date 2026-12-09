# Risposta di Claude in chat al prompt «accelerare» (09/12/2026) · copia d'archivio

- **Prompt:** `collaborazione/da-claude/PROMPT-CLAUDE-CHAT-ACCELERARE-20261209.txt`, versione 3.
- **Parte A:** la conversazione, incollata dal titolare nella sessione di Claude Code il 09/12/2026.
- **Parte B:** il documento Claude Docs «Accelerare la ricerca di strategie — piano tecnico (richiesta v3)», revisione 56, letto per intero dal connettore dei documenti il 09/12/2026 e convertito in testo.
- **Redazioni:**
  - la menzione del titolare è sostituita da `<utente>`;
  - i link al documento non sono riportati;
  - i due grafici incorporati non sono riportati;
  - le formule restano in LaTeX, come nel documento.
- **Non archiviato:** lo script `calcoli_accelerazione.py` e il file dei risultati allegati in chat. Non sono arrivati nella sessione di Claude Code.
- **Verifica di Claude Code:** `collaborazione/da-claude/VERIFICA-RISPOSTA-CLAUDE-CHAT-20261209.md`.

---

## Parte A · Conversazione

**Claude in chat:** Preparo un documento completo con i conti verificabili: diagnosi, più di 20 soluzioni, tre versioni del progetto, un piano di 90 giorni e i limiti. Prima controllo il contesto del progetto, le fonti e i prezzi.

Struttura pronta: [link al documento]. Ora verifico fonti e prezzi, poi la riempio una sezione alla volta.

Il piano è pronto nel documento. Puoi modificarlo direttamente o commentarlo, e lo rivedo.

La parte scomoda è questa: con la soglia di 0,20 R nessuna strategia realistica passa, nemmeno spendendo di più. Per questo la scelta del criterio viene prima di tutto il resto. È l'unica decisione che lascio a te: le altre le ho prese io, e ognuna ha il suo motivo scritto nel documento.

Domani mattina, una sola azione: scrivi tu nel registro la scheda della replica di Baltussen, prima di scaricare qualsiasi dato. Assumo che l'articolo del 2021 su cui si basa la strategia sia quello di Baltussen. Se è un altro, dimmelo, perché cambiano i numeri sull'oro.

I conti si possono rifare da capo con `calcoli_accelerazione.py`.

**Titolare:** Ok, quindi modificheremo il 0,20. Considera che io non spenderò più di 250 euro al mese, è proprio, penso, il massimo. 30.000 euro è dove me li tiro fuori. Vanno bene? 200 euro al mese, massimo 250 dal mese prossimo, o se riesco anche da questo.

**Claude in chat:** Sì, 200–250 € al mese bastano. Quasi tutto il tempo che si recupera viene da scelte che non costano nulla: il nuovo criterio, la replica sui dati usciti dopo l'articolo, il caveau a 1 bit. Puoi anche partire già a dicembre:

- Fino al cancello 2 (22 gennaio): quasi 0 €. I dati rientrano nei 125 $ di crediti gratuiti di Databento, e il portale ti dice il costo esatto prima di scaricare. Tutto il resto gira sul tuo computer e con il piano Claude che già usi.
- Dopo, solo se la replica passa: circa 25–30 € al mese per due server, uno Linux per la prova in avanti e uno Windows per la demo MetaTrader.
- Il resto del budget lo metti da parte per due spese una tantum: i dati del caveau, che scaricherà il custode, e un revisore esterno prima della tua prima decisione su soldi veri.

Cosa perdi rispetto alla versione da 250–400 €: smisti 5–15 idee al mese invece di 10–20, e il revisore esterno lavora solo quando c'è da decidere. La prima decisione arriva comunque in 6–8 settimane.

Ho aggiornato il documento: nella sezione 3 c'è la tabella della versione da 200–250 €, e il piano della prima settimana è nuovo. Ho anche corretto un mio errore. I dati vanno presi da Databento, scaricando solo da novembre 2023, e non dal pacchetto FirstRate: il pacchetto contiene anche gli anni sigillati.

Lo 0,20: la decisione la scrivi tu nel registro decisioni, stasera. Deve contenere tre cose:

1. La soglia di 0,20 R a trade viene abolita.
2. Il nuovo criterio:
   - «esiste» se il limite inferiore del vantaggio netto è sopra 0, con la soglia corretta per le letture e per il numero di prove;
   - «vale» se il limite inferiore dello Sharpe netto è sopra 0,5;
   - si spegne se il limite superiore al 90% scende sotto 0,5.
3. Il motivo: il confronto in euro della scheda d1.

Il valore 0,5 l'ho scelto io: sotto quella soglia servono più di 30 anni di dati per distinguere una strategia dalla fortuna. Per l'oro da solo corrisponde a circa 0,03 R a trade.

Domani mattina tocca alla scheda della replica.

**Titolare:** Dimmi se è possibile che il lavoro che vuoi far fare all'essere umano lo possiamo far fare a un'altra AI, magari con un altro abbonamento, rendendola veramente indipendente. C'è un modo?

**Claude in chat:** Sì, quasi tutto il lavoro che avevo affidato a persone può farlo un'altra IA o un semplice programma. Resta però un limite che nessun abbonamento toglie: gli errori in comune.

Cosa vuol dire «indipendente», in due sensi:

- Nella procedura: non vede i risultati, nessuno la guida mentre giudica, non si può rifare finché dice sì. Un'IA ci arriva del tutto.
- Negli errori: sbaglia in punti diversi da chi ha scritto il lavoro. Qui un'IA ci arriva solo in parte. Lo ha misurato uno studio su oltre 350 modelli: in uno dei dataset, quando due modelli sbagliano entrambi, la risposta sbagliata coincide 6 volte su 10, e la somiglianza è più forte nei modelli più accurati, anche con architetture e aziende diverse. Inoltre i voti che un modello dà ai propri testi risultano più alti di quelli delle persone, a parità di qualità. [Correlated Errors in Large Language Models +2](https://proceedings.mlr.press/v267/kim25e.html)

I lavori umani, uno per uno

1. Custode del caveau → un programma, non un'IA. Qui correggo il mio consiglio di prima. I dati sigillati sono pubblici: nessuno può impedirti di aprire un grafico dell'oro del 2008. Quello che conta è che ogni verifica restituisca un solo bit e lasci traccia. Un'IA è il posto peggiore per un sigillo: si può convincere e non garantisce due volte la stessa risposta. Il programma può girare su GitHub. Con il piano gratuito arrivano ogni mese 12 $ di calcolo e ogni minuto su una macchina Linux standard vale 0,008 $, quindi una verifica costa pochi centesimi. [docs.github.com](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) [docs.github.com](https://docs.github.com/en/billing/managing-billing-for-github-actions/about-billing-for-github-actions)
2. Controllo di articoli e tabelle → un programma più un'IA. Il programma verifica gli identificativi degli articoli su Crossref; un'IA di un'altra azienda legge il PDF.
3. Revisione del metodo → due IA di aziende diverse, con le regole qui sotto.
4. La decisione sui soldi veri → resta tua.

Le regole per il revisore IA

- Un'azienda diversa da quella del modello che scrive il codice: se scrive Claude, giudica GPT o Gemini.
- Una chiave API a pagamento, non un altro abbonamento in chat. Motivo: la versione del modello resta fissa, non c'è memoria e ogni domanda e risposta finisce nel registro. Così chiunque può rifare la stessa revisione (vincolo 4). Costo: pochi euro al mese, stima mia da verificare sui listini.
- Revisione cieca: vede la scheda e il codice, non i risultati.
- Vale il primo verdetto: rifarla finché dice sì è come provare cento varianti.
- Errori piantati: ogni mese 5 errori noti nel codice, e si conta chi li trova.

Esempio. GPT trova 8 errori piantati su 10, Gemini anche. Se i loro errori fossero indipendenti, a entrambi ne sfuggirebbero in media 0,4 su 10. Se invece ne sfuggono 2 a tutti e due, sono gli stessi due, e il secondo revisore non aggiunge nulla. Lo sai da un numero, non perché ti fidi.

In sintesi: la procedura può essere indipendente al 100%, gli errori no, ma diventano misurabili. La revisione DGS che già fate è la base giusta: va resa cieca, con la versione del modello fissata e misurata con gli errori piantati. Ti consiglio comunque una persona, una volta sola, prima dei soldi veri: lì un errore comune a tutte le IA costerebbe denaro. La scelta è tua, e i numeri degli errori piantati ti diranno se le IA bastano.

Ho aggiornato il documento: caveau gestito da un programma, revisori IA con errori piantati, revisore umano solo prima dei soldi veri.

Stasera resta una sola cosa da fare: scrivere nel registro la decisione sul criterio.

**Titolare:** non c'è nessun modo di scovare quegli errori ? attraverso dei prompt specifici ?

**Claude in chat:** Sì, ma non basta il prompt. Un prompt cambia dove l'IA guarda, non che cosa sa vedere: un errore che sfugge a tutti i modelli resta invisibile comunque lo formuli. Quegli errori li trova il codice che gira, perché il suo esito non dipende dal giudizio di nessun modello. I prompt servono soprattutto a far scrivere quel codice.

Cosa dice la letteratura

- Senza un riscontro esterno, chiedere a un modello di ricontrollarsi non ne migliora il ragionamento. Il miglioramento arriva quando il riscontro contiene i risultati dell'esecuzione del codice. [arxiv](https://arxiv.org/pdf/2310.01798)
- Uno studio di giugno 2026 ha fatto scrivere lo stesso programma a molti agenti IA. Su 48 versioni, i guasti simultanei sono stati 429, contro i circa 115 attesi se gli errori fossero indipendenti. Si raccolgono in poche famiglie di errori, comuni ad agenti, modelli e linguaggi. La causa di quasi tutti gli errori condivisi era la specifica, e la correlazione è rimasta anche con agenti, modelli e linguaggi diversi. Sull'effetto di prompt diversi lo studio non dice nulla: tutti gli agenti ricevevano le stesse istruzioni. [arxiv.org](https://arxiv.org/abs/2606.20158)
- Non è un difetto solo delle IA. Anche fra programmatori umani, nel classico esperimento di Knight e Leveson, i guasti di versioni scritte separatamente non risultarono indipendenti. [cs.washington.edu](https://www.cs.washington.edu/homes/leveson/critics.pdf)

Che cosa funziona, dal più forte

1. Test che non chiedono il parere di nessuno:
   - Troncamento: si rifà la prova fermando i dati all'istante di ogni decisione. Se una decisione cambia, il codice guardava il futuro.
   - Segnale a caso: con un segnale casuale la strategia deve perdere circa i costi. Se guadagna, il calcolo dei risultati è sbagliato.
   - Costi raddoppiati: il risultato deve scendere esattamente di numero di trade × costo.
2. Una scheda senza ambiguità: 3–5 esempi numerici con il risultato atteso, che ogni versione del codice deve riprodurre. Motivo: gli errori comuni nascono soprattutto dalle specifiche ambigue.
3. Due versioni scritte con metodi diversi, non solo con modelli diversi: una procede barra per barra, l'altra calcola tutta la serie in un colpo. Poi si confrontano i trade uno per uno. Servono metodi di costruzione davvero diversi, non solo modelli diversi, e anche così il voto a maggioranza fra tre versioni ha portato i guasti medi da circa 387 a circa 131. [arxiv.org](https://arxiv.org/abs/2606.20158)
4. Prompt stretti, un controllo alla volta, con la regola «prova o taci». Due esempi:

```
Controlla SOLO lo sguardo in avanti.
Per ogni riga che decide un ordine all'istante t compila:
variabile | istante più recente da cui dipende | ≤ t?
Nessun giudizio generale: solo la tabella.
```

```
Elenca al massimo 5 errori del codice rispetto alla scheda.
Per ognuno scrivi un test che fallisce se l'errore c'è.
Senza un test che fallisce, l'errore non va elencato.
```

Esempio. Il codice decide alle 14:00 usando il prezzo di chiusura del giorno, che alle 14:00 non esiste ancora. La variabile si chiama «prezzo», e due revisori IA possono non accorgersene. Il test di troncamento lo trova sempre: con i dati fermi alle 14:00, la decisione cambia. Al test non serve capire il codice: gli basta vedere che la decisione cambia.

In sintesi

- Il prompt aumenta quanti errori l'IA trova.
- Il test rende inutile che qualcuno li trovi.
- Gli errori piantati misurano quanti ne restano.

Ho aggiornato il documento: sei test nella scheda e2, prompt stretti e seconda versione nella e3, esempi numerici nel modello di scheda (f3) e nel piano di giovedì.

Stasera resta da fare una cosa sola: scrivere nel registro la decisione sul criterio. Domani, nella scheda della replica, aggiungi i 3 esempi numerici.

**Titolare:** cosa mi consigli ?

**Claude in chat:** Il mio consiglio: prima i test automatici, poi due IA di aziende diverse da quella che scrive il codice, e una persona sola, una volta, prima dei soldi veri.

Chi fa cosa

- Claude, con il piano che già usi: scrive il codice che elabora i dati barra per barra, insieme ai sei test automatici.
- GPT, tramite API a pagamento: riscrive la strategia partendo solo dalla scheda, con un metodo diverso, cioè calcolando tutta la serie in un colpo. Poi si confrontano i trade uno per uno.
- Gemini, tramite API a pagamento: revisione cieca, un controllo alla volta, con la regola «prova o taci».
- Un programma: esegue i test e gestisce il caveau.
- Una persona: un solo controllo prima della tua prima decisione con soldi veri, 150–300 € presi dal fondo.

Perché, una riga per voce

- I test vengono prima perché sono l'unica difesa che non ha i punti ciechi dei modelli.
- GPT e Gemini perché sono di aziende diverse da quella che scrive il codice, e li conosci già dalla revisione DGS.
- L'API invece della chat perché la versione del modello resta fissa e ogni risposta finisce nel registro: la revisione si può rifare identica.
- La persona perché è l'unico punto in cui un errore comune a tutte le IA ti costerebbe soldi veri.

Le API costano pochi euro al mese (stima mia, da controllare sui listini), quindi stai dentro i 200–250 €.

In che ordine

1. Stasera: scrivi nel registro la decisione sul criterio.
2. Domani: la scheda della replica, con i 3 esempi numerici. È la base di tutto: i due codici e la revisione partiranno da lì.
3. Entro il 23 dicembre: dati scaricati e controllati, programma del caveau pronto.
4. Fine dicembre: Claude scrive il codice e i sei test.
5. A gennaio, prima del cancello 2: seconda versione con GPT, confronto dei trade, revisione con Gemini, primi errori piantati.

Ho aggiunto questa divisione dei compiti anche nel documento, nella scheda e5.

Per stasera ti serve solo il primo punto: la decisione sul criterio.

---

## Parte B · Documento (revisione 56)

## Accelerare la ricerca di strategie — piano tecnico (richiesta v3)
2026-12-09 · @<utente>
### Sintesi
La ricerca non è lenta per il calcolo: è lenta per tre scelte. Cambiandole, la prima decisione onesta arriva in 6–8 settimane invece che in anni [STIMA].
Etichette usate: [FATTO] con fonte · [STIMA] mio conto o giudizio, i conti sono rieseguibili (appendice) · [IPOTESI] da verificare.
**La verità scomoda.** +0,25 R a trade con 19 trade al mese equivale a uno Sharpe annuo netto di 3,8 sul solo oro [STIMA · conto]. L'articolo di partenza, che assumo sia Baltussen et al. 2021 [IPOTESI], riporta Sharpe 1,42 lordo, senza costi, per un paniere di 21 materie prime [FATTO: Tab. 6]. Per il solo oro stimo 0,3–0,8 lordo e un netto vicino a zero [STIMA]. Con la soglia 0,20 R nessuna strategia realistica passerà mai: non per lentezza, per costruzione [STIMA].
**Le tre scelte che costano più tempo**
  1. La soglia 0,20 R è vicina al vantaggio atteso: chiede 25 volte i dati del test «il vantaggio esiste?» [STIMA · conto].
  2. Un solo mercato: lo stesso effetto è documentato su 62 futures [FATTO: Baltussen et al. 2021].
  3. Solo dati futuri come prova: per un'ipotesi pubblicata, tutto ciò che segue la fine del campione dell'articolo è già «in avanti». Per Baltussen sono 6,5 anni, di cui 3,1 fuori dal caveau [STIMA · conto].
**Le decisioni tecniche che prendo io**
  - Unità: Sharpe annuo netto al posto di R per trade. Motivo: misura insieme la velocità della prova e gli euro per euro a rischio.
  - Primo test: replica pre-registrata dell'effetto di Baltussen su tutti i futures dell'articolo presenti nei dati acquistati, da novembre 2023 a oggi, con costi misurati. Motivo: i dati rientrano probabilmente nei 125 $ di crediti gratuiti di Databento [IPOTESI], e la replica dice se l'oro merita altro tempo.
  - Caveau: risposte a 1 bit, coda decisa prima, soglia corretta per il numero di verifiche. Motivo: regge circa 20 verifiche invece di 4 [STIMA · conto].
  - Versione di partenza: la piccola, ritagliata a 200–250 € al mese (sezione 3). Motivo: oltre, la spesa compra ampiezza e revisione umana, non velocità.
**La decisione che resta a te: il criterio.** Propongo due livelli. «Esiste» (limite inferiore del vantaggio netto sopra 0, corretto per letture e prove) rende la strategia candidata a capitale ridotto. «Vale» (limite inferiore dello Sharpe netto sopra 0,5) apre il rischio pieno. In euro, scenario centrale su 36 mesi, per ogni euro rischiato a trade: il criterio attuale rende 0 € al mese, quello proposto sul paniere 11,8 €; le false promozioni costano circa 1 € in tutto [STIMA · simulazione].
**Cosa nessuna spesa compra.** Il tempo di prova dipende solo dallo Sharpe: con Sharpe 1 servono 7,9 anni di dati puliti [STIMA · conto]. Oggi si possono avere solo dove esistono già: storia successiva alla pubblicazione e caveau.
**Prima azione, domani mattina:** scrivi tu nel registro la scheda della replica (regole, mercati, costi, criterio), prima di scaricare un solo dato. Stasera, prima di quella, registra tu la decisione sul nuovo criterio al posto dello 0,20.
### 1. Diagnosi: dove si perde il tempo
Il calcolo non è il collo di bottiglia. Lo sono la quantità di informazione pulita disponibile e le regole con cui la si legge [STIMA].
### La formula che comanda tutto
```
n = \left(\frac{(z_{0,975}+z_{0,80})\,\sigma}{\mu-\mu_0}\right)^2 \qquad T_{anni} = \left(\frac{z_{0,975}+z_{0,80}}{SR-SR_0}\right)^2
```
In parole: i trade necessari crescono con il quadrato del rapporto fra rumore e distanza dalla soglia. Misurato in anni, conta solo lo Sharpe annuo della strategia o del paniere [STIMA · conto].
La tabella del titolare torna esatta con σ = 1 R: 3.140 trade a +0,25 R, 785 a +0,30 R [STIMA · riprodotto]. Con uscite solo a stop o target 1:1,5, σ sale a circa 1,25 R e i trade necessari crescono del 56% [STIMA · conto]. Conviene misurare σ sui trade veri.
[grafico incorporato, non riportato]
Il tempo di prova dipende solo dallo Sharpe: 6 mesi bastano da 3,96 in su, i dati aperti dopo il 2023 da 1,57, il caveau da 0,65 [STIMA · conto].
### Le perdite di tempo, una per una
| Dove si perde il tempo | Tipo | Effetto sul tempo |
| Soglia 0,20 R con vantaggio atteso 0,25 R: si deve dimostrare una distanza di 0,05 R | Scelta di criterio | 25 volte i dati del test «esiste?»: 3.140 trade contro 126 [STIMA · conto] |
| Obiettivo +0,25 R su un mercato = Sharpe netto 3,8 | Attesa irrealistica | Con vantaggi veri di 0,02–0,06 R il criterio attuale non si supera mai [STIMA] |
| Rumore del singolo trade | Limite statistico vero | Riducibile solo in parte, con le variabili di controllo già previste [STIMA] |
| Un solo mercato, 19 trade al mese | Struttura | 30 futures con correlazione 0,1 valgono circa 7,7 volte i trade indipendenti [STIMA · conto] |
| Solo dati futuri come prova | Abitudine | Si ignorano 6,5 anni già «in avanti» rispetto all'articolo, 3,1 dei quali aperti [STIMA · conto] |
| Caveau limitato a 4 verifiche | Abitudine | Con risposte a 1 bit e coda fissata prima ne reggono circa 20 [STIMA · conto] |
| Prova in avanti e demo in sequenza | Organizzazione | Fino al doppio del calendario, se le due fasi chiedono campioni separati [IPOTESI] |
| Un'idea alla volta, scritta a mano | Organizzazione e persone | Ogni idea cattiva occupa circa 100 trade, cioè 5 mesi, prima di essere scartata [STIMA · conto] |
| Computer personale non sempre acceso | Strumenti | Il 10–20% di sessioni perse allunga i tempi dell'11–25% [STIMA · conto] |
| Dati gratuiti da CFD: orari, ora legale, buchi | Dati | Un errore scoperto tardi costa una ripartenza intera [IPOTESI] |
| Più chat e assistenti con codici diversi | Persone | Tempo di riallineamento a ogni passaggio [IPOTESI] |

### Il bilancio
  - Limite statistico vero: il rumore per trade e la grandezza vera del vantaggio. Nessuno strumento li cambia.
  - Tutto il resto è scelta, struttura o organizzazione: soglia, numero di mercati, uso dei dati già esistenti, sequenza delle fasi, macchine. Lì si recupera quasi tutto il tempo [STIMA].
### 2. Soluzioni: 29 schede in 7 aree
Ogni scheda ha quattro voci: cosa si compra o costruisce, quanto tempo fa risparmiare, il rischio di ingannarsi con il suo controllo, la prova in piccolo. ★ indica le schede da fare per prime. Prezzi letti il 9 dicembre 2026: vanno riverificati al momento dell'acquisto.
### a. Dati
Regola comune: prima si registra la scheda, poi si scaricano i dati, e ogni sguardo finisce nel registro. Assumo che il sigillo 2005–ottobre 2023 valga per tutti i mercati, non solo per l'oro [IPOTESI].
**a1 · Storia intraday di molti futures dopo il 2008 ★**
  - Cosa: Databento a consumo, da 0,50 $/GB, con 125 $ di crediti iniziali, scaricando solo le date aperte [FATTO: Databento]. In alternativa 130 futures a 1 minuto dal 2008 di FirstRate Data, circa 299 $ una tantum [FATTO: scheda NexusFi; prezzo da verificare]; contiene però anche gli anni sigillati, quindi andrebbe consegnato al custode.
  - Risparmio: con 3,1 anni di dati aperti su 30–60 mercati, un paniere con Sharpe 2 si giudica subito (t atteso 3,6). Con il solo oro servirebbero 10–30 anni [STIMA · conto].
  - Rischio: guardare i dati prima di registrare le regole; cambi di contratto e ora legale sbagliati. Controllo: scheda registrata prima del download, impronta del codice, test automatici sugli orari.
  - Prova piccola: scaricare i campioni gratuiti di 2 mercati e verificare orari e cambi di contratto.
**a2 · Costi misurati invece che stimati ★**
  - Cosa: quotazioni denaro-lettera di borsa (Databento, a consumo) e registro continuo di quotazioni ed esecuzioni del broker in demo, gratis.
  - Risparmio: il margine di 0,20 R protegge soprattutto da costi incerti, e il costo varia poco da un trade all'altro: 50–100 trade lo misurano a circa ±0,005 R [STIMA]. Anche tenendo un margine, abbassarlo a 0,10 R porta i trade necessari da 3.140 a 349 [STIMA · conto].
  - Rischio: in demo le esecuzioni sono più generose del reale. Controllo: confronto fra spread della demo e spread di borsa, più uno slittamento prudente fissato prima.
  - Prova piccola: due settimane di registro su XAUUSD in demo e sul future GC, agli stessi orari.
**a3 · Storia prima del 2005 come secondo caveau, solo per idee nuove**
  - Cosa: futures intraday 1990–2004 da fornitori storici come Tick Data o CQG, su preventivo [IPOTESI: 1.000–10.000 €, da verificare].
  - Risparmio: 15 anni puliti per un'idea nata oggi. Con Sharpe 1 il t atteso è 3,9, come 15 anni di prova in avanti [STIMA · conto].
  - Rischio: mercato diverso, con contrattazione alle grida; per le idee prese da articoli è già contaminata. Controllo: usarla solo per provare che un effetto esiste, mai per scegliere parametri.
  - Prova piccola: un solo mercato per una sola idea nuova.
**a4 · Dati del meccanismo: copertura del gamma e flussi**
  - Cosa: posizioni CFTC (gratis), open interest delle opzioni, flussi degli ETF a leva. Baltussen lega l'effetto alla copertura del gamma corto di market maker ed ETF a leva [FATTO: Baltussen et al. 2021].
  - Risparmio: filtrare i giorni giusti alza il vantaggio per trade, ma accelera la prova solo se il vantaggio cresce più di 1/√(frazione di giorni tenuti). Tenendo metà dei giorni serve almeno +41% di vantaggio [STIMA · conto].
  - Rischio: ogni variabile in più è una biforcazione. Controllo: una sola variabile, quella dell'articolo, registrata prima.
  - Prova piccola: replicare il condizionamento dell'articolo sui futures azionari, dove l'effetto è più forte.
### b. Mercati e strumenti
**b1 · L'universo dei 62 futures come unità di prova ★**
  - Cosa: provare la strategia sull'intero universo dell'articolo, cioè 17 indici azionari, 16 titoli di Stato, 21 materie prime, 8 valute [FATTO: Baltussen et al. 2021]. In demo con micro futures (conto paper IBKR, dati futures 10 $ al mese, gratis sopra 30 $ di commissioni [FATTO: IBKR]) o con i CFD del broker.
  - Risparmio: i portafogli 1/N per classe hanno Sharpe lordo da 0,87 a 1,73 [FATTO: Baltussen, Tab. 6]. Se le quattro classi sono poco correlate, l'insieme arriva a 2–2,5 lordo [IPOTESI: l'articolo non riporta le correlazioni]. Con Sharpe 2 la prova in avanti scende a circa 2 anni, contro 10–30 per l'oro da solo [STIMA · conto].
  - Rischio: orari dei CFD diversi da quelli di borsa, costi alti su alcuni mercati. Controllo: elenco dei mercati e filtro sui costi fissati nella scheda, prima dei risultati.
  - Prova piccola: misurare le correlazioni fra le ultime mezz'ore dei mercati, senza calcolare i guadagni della strategia.
**b2 · Più eventi al giorno sullo stesso mercato**
  - Cosa: trattare come ipotesi separate gli eventi a orario fisso dell'oro: le aste LBMA delle 10:30 e delle 15:00 di Londra [FATTO: LBMA e ICE], l'apertura di Londra, la chiusura COMEX. Sull'asta pomeridiana esiste letteratura [FATTO: Caminschi e Heaney 2014, riferimento bibliografico].
  - Risparmio: 3–5 eventi al giorno portano l'oro a 60–100 trade al mese, se gli eventi sono poco correlati [IPOTESI].
  - Rischio: eventi correlati scambiati per trade indipendenti; più ipotesi significano più prove da contare. Controllo: ogni evento è un'ipotesi nel registro e le correlazioni si misurano prima di sommare.
  - Prova piccola: una sola asta, replicata sui dati aperti.
**b3 · Azioni confrontate fra loro: centinaia di scommesse al giorno**
  - Cosa: strategie che mettono a confronto molte azioni, neutrali rispetto al mercato. Conto paper Alpaca gratuito, aperto anche fuori dagli USA [FATTO: Alpaca]; dati Massive, ex Polygon, a 79 o 199 $ al mese [FATTO: Massive].
  - Risparmio: per la legge di Grinold il rendimento per unità di rischio cresce con la radice del numero di scommesse indipendenti [FATTO: Grinold 1989, riferimento bibliografico]. Un segnale con correlazione 0,02 su 200 scommesse al giorno vale circa 4,5 di Sharpe lordo annuo [STIMA · conto]; al netto dei costi, metà o meno [IPOTESI].
  - Rischio: titoli usciti dal listino assenti dai dati, piccole società illiquide. Controllo: i 500 titoli più scambiati, ricostruiti giorno per giorno e con i delistati.
  - Prova piccola: replicare un solo effetto intraday pubblicato sui dati 2024–2026.
**b4 · Da non fare: accorciare la durata dei trade**
  - Cosa: niente da comprare; è una scheda in negativo.
  - Conto: il movimento tipico cresce con la radice del tempo, il costo per trade no. Con stop pari al movimento tipico di 30 minuti, i costi valgono circa 0,03–0,05 R; a 5 minuti salgono a 0,07–0,12 R, sopra i vantaggi plausibili [STIMA · conto; IPOTESI: spread più commissione 0,005–0,008% del prezzo, movimento tipico 0,2%].
  - Rischio: in demo i costi sembrano piccoli. Controllo: costo misurato con a2 prima di ogni idea ad alta frequenza.
  - Prova piccola: calcolare il costo in R per ogni durata con i dati di a2.
### c. Infrastruttura
Il calcolo non è il collo di bottiglia. Un server dedicato per la fabbrica di prove (Hetzner AX42, 97,30 € al mese più 49 € di attivazione [FATTO: Hetzner]) va comprato solo quando il registro mostra prove in coda [STIMA].
**c1 · Macchina sempre accesa, separata dal computer personale ★**
  - Cosa: server cloud Hetzner da circa 6 € al mese per registratore e prova in avanti [FATTO: listino Hetzner, via wz-it]. MetaTrader richiede Windows: server dedicati a circa 17–21 $ al mese [FATTO: NYC Servers]. Il server gratuito del broker chiede 10–20 lotti al mese di volume reale, quindi non vale per la demo [FATTO: TradersUnion].
  - Risparmio: il 10–20% di sessioni perse allunga i tempi dell'11–25% [STIMA · conto]. In più registra quotazioni ed esecuzioni per a2.
  - Rischio: blocchi silenziosi. Controllo: segnale di vita ogni ora e resoconto giornaliero che confronta ordini attesi ed eseguiti.
  - Prova piccola: due settimane in parallelo al computer di casa, contando le sessioni perse da ciascuno.
**c2 · Stesso codice per prova storica, demo e conto reale**
  - Cosa: un unico motore a eventi, open source: NautilusTrader o LEAN. LEAN gira anche nel cloud QuantConnect, piano Researcher 84 $ al mese [FATTO: listino QuantConnect, da verificare]; quel cloud contiene però dati del periodo sigillato, quindi va usato solo in locale con dati propri.
  - Risparmio: niente lavoro doppio e niente scarti fra prova storica e demo, che costano settimane a strategia [STIMA: 2–6 settimane].
  - Rischio: errori nel passaggio di codice. Controllo: stessa lista di trade, uno per uno, fra prova storica e demo sugli stessi giorni.
  - Prova piccola: portare la strategia dell'oro e confrontare un mese di trade.
**c3 · Sigillo tecnico: il caveau risponde solo «passa» o «non passa» ★**
  - Cosa: nessun dato sigillato sul tuo disco e nessun custode umano. Un programma con impronta registrata scarica il periodo sigillato solo quando parte una verifica della coda, esegue il codice della scheda, restituisce esito, impronte e codice della scheda, poi cancella i dati. Può girare su GitHub Actions: il piano gratuito include 12 $ di calcolo al mese e un minuto di macchina Linux costa 0,008 $ [FATTO: GitHub].
  - Risparmio: rende sicura la scheda d3, cioè circa 20 verifiche invece di 4 [STIMA · conto].
  - Rischio: il programma non impedisce di guardare, perché il periodo sigillato è pubblico, e può contenere errori. Controllo: programma rivisto e impronta registrata prima del primo uso; ogni modifica cambia l'impronta e resta nella cronologia che il revisore controlla.
  - Prova piccola: prova generale su un caveau finto fatto di dati sintetici.
**c4 · Registro delle prove a sola aggiunta, con marca temporale ★**
  - Cosa: ogni esecuzione registra impronte di codice e dati, parametri ed esito. Strumenti gratuiti: MLflow e git, con marca temporale OpenTimestamps; per le schede, la registrazione OSF crea una copia congelata con data e DOI [FATTO: OSF Registries].
  - Risparmio: il numero esatto di prove serve alla correzione di d4; senza, si corregge per eccesso e si perde potenza. Il revisore controlla in ore invece che in giorni [STIMA].
  - Rischio: prove fatte fuori dal sistema. Controllo: i dati si leggono solo attraverso il programma che registra.
  - Prova piccola: una settimana d'uso, poi confronto fra registro e cronologia del codice.
### d. Metodi statistici
**d1 · Unità in Sharpe annuo e criterio a due livelli ★**
  - Cosa: nessun acquisto, si riscrive la regola di promozione. «Esiste»: limite inferiore 97,5% del vantaggio netto sopra 0, con soglia corretta per le letture ripetute (z = 2,76 per 36 letture mensili) e per il numero di prove. «Vale»: limite inferiore dello Sharpe netto sopra 0,5. Spegnimento: limite superiore al 90% sotto 0,5. È una scelta di rischio, quindi decide il titolare.
  - Risparmio, in euro come richiesto: a parità di rischio il guadagno è proporzionale allo Sharpe. Il criterio attuale scarta un paniere a 0,04 R per trade (Sharpe 1,7, circa 140 € al mese su 10.000 € con volatilità 10%). Considera invece promuovibile 0,25 R con 2 trade al mese (Sharpe 1,2, circa 100 €) [STIMA · conto]. Nella simulazione a 36 mesi, scenario centrale, per ogni euro rischiato a trade: criterio attuale 0 € al mese, proposto 11,8 € sul paniere [STIMA · simulazione, appendice].
  - Rischio: più promozioni false. Controllo: «esiste» apre solo il 25% del rischio e lo spegnimento è automatico. Nella simulazione le false sono 0,22 su 4 promozioni e costano circa 1 € per euro rischiato a trade, in 36 mesi [STIMA · simulazione].
  - Prova piccola: far girare entrambi i criteri sul banco di taratura, con vantaggi noti, e confrontare decisioni e tempi.
**d2 · La prova in avanti comincia dove finisce il campione dell'articolo ★**
  - Cosa: per un effetto pubblicato, i dati successivi al campione degli autori sono fuori campione per quell'ipotesi, purché regole e mercati siano registrati prima di guardarli. Non è una prova storica: per l'ipotesi è già futuro. Baltussen chiude il campione a maggio 2020 [FATTO: Baltussen, sez. 2 e App. A]; Gao e colleghi al 2013 [FATTO: Gao et al. 2018].
  - Risparmio: per Baltussen sono disponibili subito 3,1 anni aperti, da novembre 2023, e 3,4 nel caveau. Con Sharpe 1,5 il t atteso è 2,7 sui soli dati aperti e 3,9 aggiungendo la parte sigillata [STIMA · conto].
  - Rischio: mercati già guardati, come l'oro dopo il 2023, e decadimento dopo la pubblicazione. Sulle anomalie azionarie i rendimenti calano del 58% dopo la pubblicazione [FATTO: McLean e Pontiff 2016]; il calo è affidabile solo negli USA [FATTO: Jacobs e Müller 2020]. Controllo: i mercati già guardati si escludono o si dichiarano, e si misura proprio il vantaggio dopo la pubblicazione.
  - Prova piccola: elencare 10 effetti pubblicati con la data di fine campione, sceglierne uno, registrarlo, provarlo.
**d3 · Caveau a 1 bit: circa 20 verifiche invece di 4 ★**
  - Cosa: tre regole. La coda delle verifiche si decide prima e non dipende dalle risposte. Il caveau dice solo «passa» o «non passa». Chi non passa è scartato per sempre, con tutte le varianti. La soglia si corregge per il numero totale di verifiche (Bonferroni o Holm).
  - Risparmio: 18,8 anni sigillati valgono 18,8 anni di prova in avanti. Con Sharpe 1 la potenza è 0,97 con 4 verifiche, 0,91 con 20, 0,87 con 40; con Sharpe 0,75 scende da 0,78 a 0,59 passando da 4 a 20 [STIMA · conto].
  - Rischio: domande adattive, cioè scegliere la verifica successiva in base alle risposte, consumano il caveau molto più in fretta [FATTO: Dwork et al. 2015; Blum e Hardt 2015, riferimenti bibliografici]. Per le idee prese da articoli vale solo la parte successiva al campione degli autori. Controllo: coda registrata e programma di c3.
  - Prova piccola: prova generale su un caveau sintetico con vantaggi noti, misurando falsi positivi e potenza reali.
**d4 · Contare ogni prova lungo tutto il flusso**
  - Cosa: tre strumenti gratuiti. Lo Sharpe «sgonfiato» per ogni smistamento sui dati aperti, con il numero esatto di prove dal registro [FATTO: Bailey e López de Prado 2014]. Il controllo del tasso di false scoperte lungo il flusso di idee, con alpha-investing o LORD [FATTO: Foster e Stine 2008; Javanmard e Montanari 2018]. Holm per il caveau. Tutti riferimenti bibliografici.
  - Risparmio: si provano centinaia di idee senza che la soglia diventi impossibile, accettando per esempio al massimo il 10% di promozioni false invece di zero assoluto [STIMA]. Per confronto, chi studia i fattori azionari chiede t sopra 3 [FATTO: Harvey, Liu e Zhu 2016].
  - Rischio: un tasso di false scoperte troppo largo. Controllo: vale solo per il livello «esiste», a capitale ridotto.
  - Prova piccola: applicarlo alle prove già nel registro e contare quante sopravvivono.
**d5 · Prove sempre valide e sommabili fra mercati**
  - Cosa: test «a scommessa» (e-value), validi anche guardando i dati ogni giorno e fermandosi quando si vuole [FATTO: Shafer 2021; Ramdas et al. 2023; Grünwald et al. 2024, riferimenti bibliografici]. Rispetto alle letture intermedie già previste aggiunge una cosa: l'evidenza di mercati diversi si combina moltiplicando gli e-value se indipendenti, o con la loro media in ogni caso [FATTO: Vovk e Wang 2021].
  - Risparmio: nessuna penalità per gli sguardi quotidiani e nessun campione fissato in anticipo. In media 10–30% di dati in meno quando il vantaggio è grande, nessun guadagno vicino alla soglia [STIMA].
  - Rischio: un test costruito male. Controllo: taratura sul banco con dati sintetici prima dell'uso.
  - Prova piccola: metterlo a confronto con le letture intermedie attuali sul banco di taratura.
**d6 · Media delle varianti e stime «ristrette» fra mercati**
  - Cosa: si registra come strategia la media di tutte le varianti ragionevoli, per esempio 3 finestre di segnale per 3 uscite, non la migliore. Fra mercati, un modello gerarchico stima l'effetto comune e avvicina a esso le stime dei singoli mercati [FATTO: Jensen, Kelly e Pedersen 2023, con questo metodo trovano che la maggior parte dei fattori replica; riferimento bibliografico].
  - Risparmio: una sola prova invece di nove, senza tassa per la selezione, e meno rumore della singola variante [STIMA].
  - Rischio: la media diluisce una variante davvero migliore. Controllo: accettato; la variante migliore diventa un'ipotesi nuova, su dati futuri.
  - Prova piccola: sul banco di taratura, confrontare media e variante migliore su dati con vantaggio noto.
### e. Intelligenza artificiale
**e1 · Esploratori della letteratura ★**
  - Cosa: 2 agenti costruiscono il catalogo degli effetti pubblicati: mercati, meccanismo, data di fine campione, Sharpe riportato, costi considerati. Ogni scheda riporta DOI, tabella e pagina. Strumento: Claude Code con abbonamento Max, 100 o 200 $ al mese [FATTO: Anthropic].
  - Risparmio: un catalogo di 30–50 effetti in 2–3 settimane invece che in mesi di lettura [STIMA].
  - Rischio: articoli inventati o numeri sbagliati. Controllo: un programma verifica ogni DOI sul registro Crossref; un'IA di un'altra famiglia controlla tabella e data di fine campione sul PDF.
  - Prova piccola: 10 schede controllate tutte a mano; se più di una è sbagliata, si rivede il processo.
**e2 · Esecutori con test «canarino»**
  - Cosa: 1 agente traduce la scheda registrata in codice per il motore di c2, con sei test obbligatori che girano senza il giudizio di nessuna IA. Ritrova un vantaggio piantato in dati sintetici; non trova nulla in dati senza vantaggio; perde tutto se si rimescola il futuro; prende le stesse decisioni se i dati si fermano all'istante di ciascuna decisione (troncamento); con un segnale a caso perde circa i costi; con i costi raddoppiati perde esattamente trade per costo.
  - Risparmio: dall'idea al codice provato in ore invece che in giorni, circa 5–10 volte più idee smistate al mese [STIMA].
  - Rischio: errori sottili di sguardo in avanti, e più prove fatte. Controllo: i tre test, il registro di c4, la revisione di e3.
  - Prova piccola: far riscrivere all'agente la strategia dell'oro e confrontare la lista dei trade con la versione attuale.
**e3 · Revisori ciechi di famiglie diverse, più una squadra rossa**
  - Cosa: la revisione incrociata che già fate con assistenti diversi diventa cieca. I revisori confrontano codice e scheda senza vedere i risultati, con una lista di controllo fissa. Dopo i risultati, un agente «squadra rossa» cerca spiegazioni banali, senza poter cambiare la decisione già scritta. Ogni revisore fa un controllo per volta e segnala un errore solo insieme a un test che fallisce. Una seconda IA riscrive la strategia dalla sola scheda con un metodo diverso, vettoriale invece che a eventi, e i trade si confrontano uno per uno [FATTO: Ron et al. 2026].
  - Risparmio: errori trovati prima di mesi di demo, mentre un errore scoperto tardi costa una ripartenza [STIMA].
  - Rischio: modelli di aziende diverse sbagliano spesso negli stessi punti, e un modello giudica meglio i propri testi [FATTO: Kim et al. 2025; Panickssery et al. 2024]. Controllo: accesso via API a pagamento con versione del modello fissata, primo verdetto vincolante, e ogni mese 5 errori piantati per misurare quanti ne sfuggono a ciascun revisore e a entrambi. Un umano solo prima dei soldi veri (f2).
  - Prova piccola: inserire di proposito tre errori noti in una strategia e contare quanti ne trovano i revisori.
**e4 · Confini: l'IA scrive e controlla, non tocca caveau né ordini**
  - Cosa: una decisione, non un acquisto. Gli ordini li passa un programma deterministico e versionato; un modello linguistico non decide i singoli trade. Gli agenti non hanno accesso al caveau.
  - Motivo: un ordine deciso da un modello non si riproduce identico, quindi il revisore non può ricontrollarlo (vincolo 4) e la regola non era scritta prima (vincolo 3).
  - Rischio: scorciatoie per comodità. Controllo: permessi separati; chiavi del broker e del caveau mai nell'ambiente degli agenti.
  - Prova piccola: elencare che cosa può leggere e scrivere ciascun agente.
**e5 · Quanti agenti e come si parlano**
  - Cosa: 7 ruoli per partire. 1 coordinatore, cioè una sessione di Claude Code guidata dal titolare; 2 esploratori; 1 esecutore; 2 revisori ciechi di famiglie diverse; 1 «statistico» che calcola la potenza e controlla il registro. Si parlano solo attraverso il registro (schede, codice, risultati), mai attraverso la cronologia delle chat. Assegnazione consigliata: Claude scrive il codice barra per barra con i sei test di e2; GPT, via API a pagamento, riscrive la strategia dalla sola scheda con il metodo vettoriale; Gemini, via API a pagamento, fa la revisione cieca.
  - Risparmio: 10–20 idee al mese smistate con onestà nella versione piccola, 40–80 nella media [STIMA]. Il limite non è il calcolo, ma la revisione umana e il costo dei test multipli.
  - Rischio: più idee provate alzano la soglia per tutte (d4). Controllo: ogni idea entra nel registro prima di essere provata.
  - Prova piccola: un mese con 3 ruoli soltanto (esploratore, esecutore, revisore), misurando il tempo dall'idea alla decisione.
### f. Organizzazione
**f1 · Ruoli separati, anche con una persona sola ★**
  - Cosa: cinque ruoli scritti. Ricercatore, che scrive le schede; ingegnere, che scrive il codice; revisore, cieco ai risultati; custode del caveau, che è il programma di c3; titolare, che decide. Chi è ricercatore di un'idea non ne è anche il revisore cieco.
  - Risparmio: le promozioni scattano da sole secondo regole scritte prima; il titolare decide solo il passaggio a denaro reale. Si tolgono settimane di attesa per ogni decisione [STIMA].
  - Rischio: lo stesso modello che scrive il codice finisce a giudicarlo. Controllo: la tabella dei ruoli assegna famiglie di modelli diverse a esecutore e revisore (e3).
  - Prova piccola: una tabella con ruolo, persona o agente, e cosa ciascuno può vedere.
**f2 · Un revisore umano esterno ★**
  - Cosa: un analista quantitativo a contratto, una sola volta, prima della prima decisione su denaro reale; la revisione di routine la fanno due IA (e3). Rilegge registro, schede e codice, poi rifà da solo due decisioni. Tariffe sulle piattaforme di freelance [IPOTESI: 60–150 € l'ora, da verificare].
  - Risparmio: il vincolo 4 è rispettato senza ricostruzioni dell'ultimo minuto; un errore di metodo emerge al primo trimestre invece che al secondo anno [STIMA].
  - Rischio: un revisore compiacente. Controllo: mandato scritto prima, che chiede di trovare errori; il compenso non dipende da quanti ne trova.
  - Prova piccola: due ore pagate sulla catena di lavoro attuale dell'oro.
**f3 · Ciclo settimanale, una sola numerazione, schede depositate**
  - Cosa: il lunedì si congelano le nuove schede, ogni giorno le macchine aggiornano, il venerdì si leggono solo i risultati previsti dal calendario della scheda. Ogni chat, assistente o agente usa gli stessi codici del registro (H-xxx). Le schede si depositano anche su OSF, gratis, con embargo fino a 4 anni [FATTO: OSF Registries; guida CASRAI].
  - Risparmio: niente riallineamenti fra chat e niente letture fuori calendario, la via più comune per provare cento varianti senza accorgersene [STIMA].
  - Rischio: burocrazia. Controllo: scheda di una pagina, su modello fisso, con 3–5 esempi numerici e il risultato atteso: gli errori comuni alle IA nascono soprattutto da specifiche ambigue [FATTO: Ron et al. 2026].
  - Prova piccola: un mese di calendario, misurando il tempo speso a ritrovare informazioni.
### g. Altro
**g1 · Analisi cieca, come nella fisica delle particelle**
  - Cosa: durante la prova in avanti il ricercatore non vede il guadagno; il cruscotto mostra solo costi, esecuzioni ed errori. Il risultato si apre alle date fissate nella scheda [FATTO: Klein e Roodman 2005, riferimento bibliografico].
  - Risparmio: toglie la tentazione di ritoccare a metà prova, che obbliga a ripartire da zero [STIMA].
  - Rischio: un guasto che nessuno vede. Controllo: gli allarmi operativi restano visibili e automatici.
  - Prova piccola: un mese di demo con il guadagno nascosto.
**g2 · Un giudice esterno dal vivo per i segnali sulle azioni**
  - Cosa: Numerai Signals valuta gratis segnali sulle azioni con dati futuri, senza obbligo di puntare denaro [FATTO: documentazione Numerai].
  - Risparmio: una verifica indipendente e gratuita per le idee di b3. I turni però si sovrappongono e servono mesi di punteggi per concludere qualcosa [FATTO: documentazione Numerai].
  - Rischio: il loro bersaglio non coincide con il guadagno della strategia. Controllo: seconda opinione, mai prova principale.
  - Prova piccola: un solo segnale semplice, inviato per tre mesi.
**g3 · Le challenge delle prop firm non accelerano la prova**
  - Cosa: un esame a pagamento su conto simulato, con limiti di perdita giornaliera e totale.
  - Conto: il tempo di prova dipende dallo Sharpe, non dal luogo. Una challenge di 1–2 mesi non dice nulla su una strategia con Sharpe 1–2, che richiede 2–8 anni di dati [STIMA · conto]. La quota d'iscrizione è denaro reale a rischio, da pesare con il vincolo 1.
  - Rischio: i limiti di perdita spingono a cambiare dimensione e regole a metà, cioè a rompere la scheda. Controllo: tentarla solo con una strategia già confermata e con le regole della scheda invariate.
  - Prova piccola: applicare le regole della challenge ai risultati della demo, prima di pagare.
### 3. Tre versioni del progetto potenziato
La versione piccola porta già quasi tutto il guadagno di tempo; le altre comprano ampiezza e revisione, non velocità [STIMA].
| Voce | Piccola | Media | Grande |
| Spesa | 250–400 € al mese, più circa 400 € una tantum | 3.000–5.000 € al mese | 20.000–35.000 € al mese |
| Dati | 130 futures a 1 minuto; denaro-lettera a consumo | In più: CME Databento 199 $, azioni Massive 199 $, opzioni, storia pre-2005 | In più: dati istituzionali su preventivo |
| Esecuzione in demo | Demo del broker, Alpaca paper | In più: IBKR paper su futures e azioni | In più: 2–3 broker per confrontare i costi |
| Macchine | 3 piccoli server cloud | In più: server dedicato AX42 | Ridondate e monitorate |
| IA | Claude Max, 100 $ | 2 abbonamenti Max 20x e API a consumo | Agenti per ogni classe di attivi |
| Persone | Titolare e revisore esterno a trimestre | In più: sviluppatore o statistico a contratto, 20–30 ore al mese | 2 persone a tempo pieno e revisione accademica |
| Tempo per costruirla | 3–4 settimane | 6–8 settimane | Circa 3 mesi, assunzioni comprese |
| Idee smistate al mese | 10–20 | 40–80 | 100–200 |
| Prima decisione: la replica passa o no | 6–8 settimane | 6–8 settimane | 8–12 settimane |
| Prima strategia al livello «esiste», nello scenario centrale | 2–6 mesi | 2–6 mesi | 3–6 mesi |
| Con il criterio attuale | Nessuna in 36 mesi | Nessuna | Nessuna |

Tutte le cifre della tabella sono [STIMA], costruite dai prezzi [FATTO] delle schede. Tempi e probabilità vengono dalla simulazione in appendice: «nessuna» vale negli scenari pessimista e centrale.
**Perché la grande non è molto più veloce.** La prima conferma dipende da quanta storia pulita esiste e da quante idee buone ci sono, e nessuna delle due si compra [STIMA]. La spesa in più alza il numero di strategie indipendenti, quindi lo Sharpe del portafoglio e gli euro.
**Quanto serve per la grande, e perché.** Circa 20.000–35.000 € al mese, quasi tutti per due persone a tempo pieno [IPOTESI: costo aziendale 6.000–10.000 € al mese ciascuna]. È l'unica spesa che compra revisione davvero indipendente e ricerca su più classi di attivi in parallelo.
### Versione scelta: 200–250 € al mese
Bastano. Quasi tutto il tempo recuperato viene da scelte gratuite: il criterio, la replica sui dati successivi alla pubblicazione, il caveau a 1 bit [STIMA]. Dicembre e gennaio costano quasi zero; le spese fisse partono solo se la replica passa il cancello 2.
| Voce | Quando | Costo |
| Dati della replica, con i crediti gratuiti Databento | Subito; i crediti scadono dopo 6 mesi | 0 € fino a 125 $ di dati, con preventivo esatto nel portale prima di scaricare [FATTO: Databento] |
| Registro, prove storiche, agenti IA | Subito, sul tuo computer e con il piano Claude che già usi | 0 € in più [IPOTESI: il piano attuale basta] |
| Server Linux per prova in avanti e registratore | Dal cancello 2, se la replica passa | Circa 8 € al mese con IVA [STIMA dal listino Hetzner] |
| Server Windows per la demo MetaTrader | Dal cancello 2, se la replica passa | 17–21 $ al mese [FATTO: NYC Servers] |
| Macchina del caveau | Accesa solo durante le verifiche, a ore | Pochi centesimi a verifica [STIMA] |
| Dati sigillati, scaricati dal programma del caveau | Solo se la replica passa | 50–300 € una tantum [IPOTESI] |
| Revisore esterno | Prima della tua prima decisione su denaro reale | 150–300 € una tantum [IPOTESI] |
| Fondo per le voci una tantum | Ogni mese | Il resto del budget, circa 150–200 € |

Rispetto alla versione da 250–400 € si perdono tre cose: l'abbonamento Max d'ufficio, la revisione esterna ogni trimestre, la demo sempre accesa prima del cancello 2. Le idee smistate scendono a 5–15 al mese; la prima decisione resta a 6–8 settimane [STIMA].
Due regole tecniche, con il motivo:
  - Dati da Databento, scaricando solo le date da novembre 2023 in poi. Motivo: il pacchetto FirstRate 2008–2026 porterebbe sul tuo disco anche gli anni sigillati.
  - Abbonamento Max 5x (100 $ al mese) solo se i limiti del piano attuale bloccano il lavoro per più di una settimana. Motivo: rientra nei 250 € soltanto riducendo il fondo.
### 4. Raccomandazione e piano di 90 giorni
Domani si parte con la versione piccola, e il primo esperimento non è l'oro: è la replica pre-registrata di Baltussen sui futures dell'articolo presenti nei dati, da novembre 2023 a oggi, con i costi misurati.
**Decisioni tecniche, con il motivo**
  - Prima la replica, poi l'oro. Motivo: l'oro da solo chiede 10–30 anni di prova, la replica decide in settimane se il meccanismo sopravvive alla pubblicazione [STIMA · conto].
  - Versione piccola, ritagliata a 200–250 € al mese. Motivo: porta quasi tutto il guadagno di tempo, e fino al cancello 2 costa quasi zero.
  - Prova in avanti e demo insieme, sugli stessi trade, dal cancello 2 se la replica passa. Motivo: la demo misura i costi, che si stimano bene con poche decine di trade, e non deve aspettare il suo turno.
  - Nessuna nuova variante dell'oro per 90 giorni. Motivo: ogni variante consuma prove senza aggiungere informazione.
**Decisione che spetta a te entro il giorno 1:** il criterio (d1), perché va scritto nella scheda prima dei dati.
[grafico incorporato, non riportato]
Il cancello 2 è il punto chiave: se la replica non passa, l'oro esce dal programma e il tempo va alla fabbrica di idee.
**Prima settimana, un'azione al giorno**
  - Mercoledì 9 dicembre, sera: scrivi tu nel registro decisioni il nuovo criterio al posto dello 0,20.
  - Giovedì 10: scrivi tu la scheda della replica, con mercati, regola del segnale, costi, criterio, date di lettura e 3 esempi numerici con il risultato atteso. Mentre la scrivi, nessun dato aperto.
  - Venerdì 11: deposita la scheda nel registro e su OSF con embargo, e annota l'impronta.
  - Sabato 12: apri il conto Databento e chiedi al portale il preventivo per i futures dell'articolo, solo da novembre 2023 (a1).
  - Lunedì 14 e martedì 15: scarica i dati e lancia i controlli automatici su orari, ora legale e cambi di contratto.
  - Mercoledì 16 e giovedì 17: prepara il programma del caveau e registra la sua impronta; i dati sigillati li scaricherà lui, solo al momento di una verifica (c3).
**Che cosa decide ogni cancello**
  - Cancello 1, 23 dicembre: scheda depositata, registro attivo, dati controllati, caveau pronto, con il programma registrato. Senza questi quattro punti non si guarda nessun risultato.
  - Cancello 2, 22 gennaio 2027: esito della replica. Se non passa, l'oro esce dal programma e si risparmiano anni di prova. Se passa, prima richiesta al caveau a 1 bit sul periodo giugno 2020–ottobre 2023.
  - Cancello 3, 9 marzo 2027: al massimo 3 richieste al caveau dalla coda registrata, revisione esterna, poi la tua decisione sul livello «esiste».
L'oro, già guardato dopo il 2023, si dichiara nella scheda e si analizza a parte, senza contare come prova [STIMA].
### 5. I limiti veri
Nessuna spesa compra lo Sharpe vero di una strategia, il passare del tempo, la quota di idee buone e la stabilità dei mercati. Tutto il resto è abitudine o scelta, e si può cambiare.
### Limiti matematici
| Limite | Il conto |
| Il tempo di prova dipende solo dallo Sharpe: T = 7,85 / Sharpe² anni | Sharpe 1: 7,9 anni. Sharpe 2: 2 anni. Per decidere in 6 mesi serve Sharpe 3,96 (grafico in sezione 1) [STIMA · conto] |
| La diversificazione ha un tetto: con correlazione media ρ, lo Sharpe del paniere non supera s/√ρ | Singolo mercato 0,75 e ρ 0,1: tetto 2,37. Con ρ 0,3: tetto 1,37 [STIMA · conto] |
| Il futuro arriva un giorno al giorno, e la storia pulita esistente è finita | Per Baltussen oggi ci sono 6,5 anni dopo il campione, 3,1 dei quali aperti [STIMA · conto] |
| Un vantaggio può svanire prima di essere provato: al momento della prova vale 2^(−T/h), con h il tempo di dimezzamento | Con h = 3 anni e T = 7,9 anni ne resta il 16% [STIMA · conto] |
| La quota di idee buone non si compra: le promosse vere sono 0,8π / (0,8π + 0,025(1−π)) | Con π = 5% sono il 63%, con π = 1% il 24% [FATTO: formula di Ioannidis 2005; STIMA · conto] |
| Il caveau è finito: ogni verifica alza la soglia delle altre | Potenza per Sharpe 1: 0,97 con 4 verifiche, 0,87 con 40 [STIMA · conto] |

### Abitudini e scelte
| Abitudine | Quanto costa in tempo |
| Soglia 0,20 R con vantaggio atteso 0,25 R | 25 volte i dati del test «esiste?» [STIMA · conto] |
| Ogni strategia deve provarsi da sola, trade per trade | Esclude panieri che rendono di più a parità di rischio (d1) [STIMA · conto] |
| Solo i dati di domani valgono come prova | Ignora 6,5 anni già futuri per l'ipotesi pubblicata (d2) [STIMA · conto] |
| 4 verifiche nel caveau | Con risposte a 1 bit ne reggono circa 20 (d3) [STIMA · conto] |
| Prova in avanti e demo in sequenza | Fino al doppio del calendario [IPOTESI] |

Confidenza 97,5% e potenza 80% sono scelte legittime, non limiti. Abbassarle accorcerebbe i tempi ma aumenterebbe gli errori, quindi non le tocco.
### 6. Revisione severa
Ho riletto tutto da revisore. Ho corretto sei passaggi della prima stesura e tolto sei strade che non reggevano; restano quattro debolezze dichiarate.
### Che cosa ho corretto nella prima stesura
  - Avevo dato per certo che l'articolo del 2021 fosse Baltussen: ora è un'ipotesi dichiarata. Meccanismo dell'errore: ho riempito un dato mancante con il caso più probabile.
  - Avevo scritto «prima decisione in 2–3 mesi»; il piano dice 6–8 settimane, e ora la sintesi è allineata.
  - Avevo detto «circa 60 futures»: il pacchetto di dati potrebbe non contenerli tutti, quindi ora la replica vale sui futures dell'articolo presenti nei dati.
  - Avevo scritto che il criterio attuale «ammette» 0,25 R con 2 trade al mese: lo considera promuovibile, ma per provarlo servirebbero oltre 100 anni.
  - Avevo indicato come prima scelta il pacchetto FirstRate 2008–2026, che contiene anche gli anni sigillati. Ora la prima scelta è Databento, scaricato solo per le date aperte. Meccanismo dell'errore: ho confrontato prezzo e copertura, non il contenuto rispetto al sigillo.
  - Avevo previsto un custode umano del caveau. I dati sigillati sono pubblici, quindi nessuno può impedire di vederli: conta che ogni verifica dia un solo bit e lasci traccia, e per questo basta un programma. Meccanismo dell'errore: ho applicato la soluzione pensata per dati privati, dove il custode serve davvero.
### Che cosa ho tolto
  - Alta frequenza come soluzione: resta solo come scheda in negativo (b4), perché il costo in R cresce quando la durata si accorcia.
  - Criptovalute come fonte di ampiezza: movimenti molto correlati fra loro e costi alti sui CFD [IPOTESI].
  - Scommesse sportive e mercati di previsione: tanti eventi indipendenti, ma fuori dal perimetro del trading e con dubbi legali in Italia [IPOTESI].
  - Il meccanismo «Thresholdout» per riusare il caveau: troppo complesso; l'ho sostituito con la regola più semplice del bit unico (d3).
  - Più potenza di calcolo come acceleratore: il calcolo non è il collo di bottiglia.
  - Le challenge delle prop firm come scorciatoia: restano solo come avvertenza (g3).
### Che cosa resta debole
  - La stima «oro netto vicino a zero» dipende da due ipotesi mie: correlazione fra i mercati delle materie prime fra 0 e 0,3, costi fra 0,03 e 0,05 R.
  - La simulazione è un modello semplice: esiti normali e indipendenti, distribuzioni a priori scelte da me, 3 anni di storia per ogni idea nello scenario migliore. Le sue probabilità sono ordini di grandezza, non previsioni.
  - Il risparmio del 10–30% in d5 è la cifra meno sostenuta del documento; il valore certo di d5 è la combinazione fra mercati.
  - Una mia possibile distorsione: preferisco la ricerca ampia alla singola strategia. Potrei sottovalutare una strategia dell'oro costruita molto bene.
### Che cosa regge
  - La tabella del titolare: rifatta dallo script, identica con σ = 1 R [riprodotto].
  - Il fattore 25 fra soglia 0,20 R e test contro zero, e lo Sharpe 3,8 implicito nell'obiettivo [riprodotto].
  - Il confronto con la fonte: 3,8 netto sul solo oro contro 1,42 lordo per un paniere di 21 materie prime [FATTO più conto riprodotto].
  - La tua premessa che il limite sia l'informazione nuova del mercato è giusta, ma meno stringente del previsto. Per un'ipotesi pubblicata, l'informazione nuova include anni già trascorsi dopo la fine del campione degli autori.
### Copertura di lettura
  - Baltussen et al. 2021: letto in parte, tramite estrazione mirata del testo (sezioni 2–3.5, tabelle 1, 5 e 6, appendice A). Non lette le tabelle per singolo mercato.
  - Gao et al. 2018, McLean e Pontiff 2016, Jacobs e Müller 2020, Zarattini e colleghi 2024, Kim e colleghi 2025, Panickssery e colleghi 2024, Ron e colleghi 2026, Huang e colleghi 2024, Knight e Leveson 1986: letti abstract e passaggi riportati dalle pagine indicate nelle fonti.
  - Listini e documentazione (Databento, FirstRate, Hetzner, IBKR, QuantConnect, Massive, Alpaca, Anthropic, LBMA, OSF, Numerai, FP Markets): letti negli estratti delle pagine; nessun acquisto o prova.
  - Riferimenti bibliografici di metodo (Grinold, Bailey e López de Prado, Dwork, Blum e Hardt, Foster e Stine, Javanmard e Montanari, Shafer, Ramdas, Grünwald, Vovk e Wang, Harvey, Liu e Zhu, Jensen, Kelly e Pedersen, Klein e Roodman, Caminschi e Heaney, Ioannidis): citati a memoria, non riletti oggi.
  - Riprodotto contro coerente: i conti delle sezioni 1, 2, 3 e 5 sono riprodotti dallo script; prezzi e risultati degli articoli sono solo coerenti con le fonti.
### Appendice: conti, confronto in euro, fonti
Ogni numero marcato «conto» o «simulazione» si rifà con lo script calcoli_accelerazione.py, allegato in chat: Python con numpy e scipy, seme fisso 20261209.
### Formule
```
SR_{anno} = \frac{\mu}{\sigma}\sqrt{12N} \qquad SR_{paniere} = s\sqrt{\frac{m}{1+(m-1)\rho}}
```
```
\text{potenza del caveau} = 1-\Phi\left(z_{1-0,025/k} - SR\sqrt{18,83}\right) \qquad \text{quota di promosse vere} = \frac{0,8\,\pi}{0,8\,\pi + 0,025\,(1-\pi)}
```
### La catena della stima sull'oro
  1. Portafoglio 1/N di 21 materie prime: Sharpe lordo 1,42, rendimento 4,34%, deviazione standard 3,05% [FATTO: Baltussen, Tab. 6].
  2. Singolo mercato: 0,31–0,82 se la correlazione media fra i 21 è fra 0 e 0,3 [STIMA · conto].
  3. Per trade, con un trade al giorno: 0,02–0,05 deviazioni standard, cioè 0,02–0,05 R se lo stop è pari al movimento tipico [STIMA · conto].
  4. Costi: 0,03–0,05 R [IPOTESI: spread più commissione 0,005–0,008% del prezzo, movimento tipico di 30 minuti 0,2%].
  5. Netto: fra −0,03 e +0,02 R per trade [STIMA].
Altri Sharpe pubblicati sullo stesso effetto: 1,08 sull'ETF dell'S&P 500, 1993–2013 [FATTO: Gao et al. 2018]; 1,33 su una variante per lo stesso ETF [FATTO: Zarattini et al. 2024].
### Confronto in euro, a parità di rischio
Conto di 10.000 € con volatilità del 10% annuo, σ = 1 R per trade [STIMA · conto].
| Strategia | Sharpe annuo | € al mese per 1 € a trade | € al mese su 10.000 € | Promuovibile con soglia 0,20 R |
| Oro, obiettivo: 0,25 R, 19 trade al mese | 3,77 | 4,75 | 315 | Sì |
| Oro alla soglia: 0,20 R | 3,02 | 3,80 | 252 | No |
| Oro realistico: 0,04 R | 0,60 | 0,76 | 50 | No |
| Paniere di 30 futures: 0,04 R, correlazione 0,1 | 1,68 | 5,85 | 140 | No |
| Ritmo alto: 0,10 R, 200 trade al mese | 4,90 | 20,00 | 408 | No |
| Raro e grosso: 0,25 R, 2 trade al mese | 1,22 | 0,50 | 102 | Sì |

Il criterio per trade scarta strategie che rendono di più a parità di rischio e ne promuove una che rende meno. È la ragione per misurare in Sharpe.
### Simulazione: criterio attuale contro proposto, 36 mesi
Modello: 10 idee in prova in parallelo, letture mensili con soglia z = 2,76, vantaggio netto per trade estratto da una distribuzione a priori, σ = 1 R. Paniere = 130 trade indipendenti al mese, circa 30 futures con correlazione 0,1. Le promosse dal criterio proposto partono al 25% del rischio. Scenario centrale: 50% delle idee a −0,03 R, 25% a 0, 15% a +0,03, 8% a +0,06, 2% a +0,12.
| Scenario centrale | Criterio | Prima promozione entro 6 mesi | Entro 12 mesi | Promozioni in 36 mesi, di cui false | € al mese per 1 € a trade |
| Oro da solo | Attuale | 0% | 1% | 0,01, di cui 0,01 | 0,00 |
| Oro da solo | Proposto | 13% | 24% | 0,91, di cui 0,18 | 0,22 |
| Paniere | Attuale | 0% | 0% | 0 | 0,00 |
| Paniere | Proposto | 43% | 71% | 4,0, di cui 0,22 | 11,8 |
| Paniere con 3 anni dopo la pubblicazione | Attuale | 0% | 0% | 0 | 0,00 |
| Paniere con 3 anni dopo la pubblicazione | Proposto | 98% | 99% | 10,4, di cui 0,14 | 38,6 |

Scenario pessimista (65% a −0,03, 25% a 0, 8% a +0,03, 2% a +0,06): il criterio attuale non promuove nulla; il proposto, con paniere e storia, promuove entro 6 mesi nel 79% dei casi e rende 9,5 € al mese. Scenario ottimista, con l'8% delle idee a +0,25 R: sul paniere l'attuale rende 59,8 € al mese, il proposto 122,7 [STIMA · simulazione].
### Fonti
  - [Baltussen, Da, Lammers, Martens (2021), Hedging demand and market intraday momentum, JFE 142]
  - [Gao, Han, Li, Zhou (2018), Market intraday momentum, JFE 129] e [versione di lavoro con lo Sharpe 1,08]
  - [Zarattini, Aziz, Barbon (2024), Beat the Market]
  - [McLean e Pontiff (2016), sintesi CFA Institute]
  - [Jacobs e Müller (2020), Anomalies across the globe, JFE 135]
  - [Databento, prezzi degli abbonamenti dal 22 giugno 2026], [catalogo CME] e [crediti iniziali]
  - [FirstRate Data, futures intraday] e [prezzo nella scheda NexusFi]
  - [Interactive Brokers, prezzi dei dati di mercato]
  - [QuantConnect, listino]
  - [Hetzner, adeguamento prezzi del 15 giugno 2026] e [confronto cloud e dedicati]
  - [NYC Servers, VPS per MetaTrader]; [condizioni del VPS gratuito FP Markets]
  - [Alpaca, conto paper gratuito]; [Massive, listino azioni]
  - [Anthropic, prezzo del piano Max]
  - [LBMA, orari delle aste dell'oro]
  - [OSF Registries] e [embargo fino a 4 anni]
  - [Numerai, documentazione Signals] e [tempi di lettura dei punteggi]
  - [Kim, Garg, Peng, Garg (2025), Correlated Errors in Large Language Models, ICML]
  - [Panickssery, Bowman, Feng (2024), LLM Evaluators Recognize and Favor Their Own Generations, NeurIPS]
  - [GitHub, piani] e [tariffe al minuto di Actions]
  - [Ron, Baudry, Monperrus (2026), N-Version Programming with Coding Agents]
  - [Huang et al. (2024), Large Language Models Cannot Self-Correct Reasoning Yet, ICLR]
  - [Knight e Leveson (1986), An Experimental Evaluation of the Assumption of Independence in Multi-Version Programming]