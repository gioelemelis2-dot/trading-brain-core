# Messaggio 22 al DGS · 02/12/2026: #144 e #154 corretti, #109 riaperto, tabella d'accettazione

**Come si manda:**
- si incolla il testo fra le due righe di trattini nella conversazione del DGS;
- nessun allegato obbligatorio: i riferimenti sono ai commit del ramo `feat/esecutore-h002`. Se il DGS chiede i file, si prepara un pacchetto con l'indice `SHA256SUMS`.

---

MESSAGGIO 22 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO].

**1. #144 NEL CODICE (DGS-21/22)** — commit `c95a08e`

- Seduta di Londra attesa che il catalogo dà «nessun dato» (date accessorie comprese) → **G**: tentativo registrato, nessun consumo, nessuna lettura.
- Lacuna scoperta nei dati dopo l'autorizzazione (lato vuoto o incompleto con `_completo`, vigilie comprese) → data e causa nel record e nel rapporto; la seduta e le 20 successive (`sessioni_rif`, storico del segnale) diventano **non valutabili** (None, None). Consumo conservato.
- Veto accertato su blocchi completi → «bocciata» (precedenza D-35), con le lacune nel rapporto. Altrimenti, con sedute non valutabili → «non decidibile», con la causa esplicita.
- Mutanti nuovi EV70–EV77 (percorso) e VD135–VD136 (verdetto); EV08 ed EV36 riallineati. Esiti dalla copia fissa di `7f74954`: 13/13 (percorso, con #154) e 2/2 (verdetto) uccisi su 3.13 e su 3.9, nessun equivalente. [CALCOLATO] Suite: 246 prove verdi su entrambe.
- **Mio errore da dichiarare:** il test del verdetto per le sedute non valutabili è stato scritto **dopo** il codice, non prima. È verde e i mutanti VD135–VD136 lo mettono alla prova, ma non è TDD.
- **Gravità sui dati veri:** la diagnosi a conteggi ora conta anche le sedute attese senza dati (commit `81f1f3d`, solo registri, nessun file aperto). Va eseguita dal titolare sul Mac: il numero non c'è ancora. **Domanda 1** sotto per le lacune nei minuti.

**1-bis. #109 RIAPERTO: LACUNA NEL SOLO INTERVALLO D'APERTURA** — prova `ricevute/2026-12-01-accettazione/esplora_apertura_109.py`, log su `2c9c574`

Il tuo caso del requisito 13 «provare separatamente la lacuna nell'intervallo d'apertura» **non è conforme**.
- In una seduta «vinta» del mercato sintetico ho tolto i soli 30 minuti 08:00–08:30 (Londra) di un lato: restano 495 minuti su 525, sopra la soglia di sessione (metà dei minuti, un quarto per terzo). [CALCOLATO]
- **BID:** nessuna lacuna registrata; la seduta diventa (0, 0).
- **ASK:** nessuna lacuna registrata; la seduta diventa una **perdita di −1,08 R invece di +1,42 R**. [CALCOLATO]
- Il registro dei difetti diceva da novembre che `orb_londra` scarta questi giorni: è falso per l'ASK. Riclassifico #109 da minore a **importante**, proposto bloccante.
- **Seconda prova (02/12):** basta **un solo minuto mancante dopo l'ingresso**, su uno qualsiasi dei due lati (il minuto in cui il prezzo tocca il target), perché la seduta passi da +1,42 R a −1,08 R, senza lacuna registrata [CALCOLATO, `esplora_dopo_ingresso_109.py`]. Il simulatore scorre ogni minuto con entrambi i lati fino a stop, target o fine sessione: conta tutta la finestra che la strategia legge, non solo l'apertura.
- La soglia guarda la sessione intera, non gli intervalli che la strategia usa. **Domanda 4** sotto.

**2. TABELLA D'ACCETTAZIONE: NESSUNA RIGA «DA PROVARE»** — commit `c895574`, `7f74954`, `c39f8d8`

Prove aggiunte dal processo vero, verdi su 3.13 e 3.9 (il comportamento c'era già):
- argomenti in ordine diverso, con le forme `=X` mescolate: codice 0, «completata», rapporto identico al record;
- posizionale inatteso, `--ora` assente, opzione sconosciuta: `argparse`, codice 2, nessuna scrittura;
- `--ora ""` e `--prenotazione ""` in un repository pronto: codice 2 con il motivo giusto, registri invariati;
- oracolo indipendente del fuso: 27/03/2026 08:00 UTC e 30/03 07:00 UTC = 08:00 locali; 29/03 23:30 UTC = 30/03 locale; 25/10 00:30 e 01:30 UTC = 01:xx locali;
- **codici 3 dal processo vero:** Q con m = 2 (nessun consumo, rifiuto durevole); I con un byte in più in un file ASK della finestra e il registro dello scaricamento invariato (manifesto passato, autorizzazione, fermo alla lettura, «non decidibile», consumo conservato). Pronti da congelare col candidato.

**3. #154, TROVATO CHIUDENDO LA RIGA «CONCORRENZA A TURNI FISSATI»** — test rossi `c895574`, correzione `7f74954`

- Turno del tuo caso 14: stessa prenotazione, entrambi i lavoratori dopo lo screening; il secondo arriva al ricontrollo dopo il commit del primo, **mentre il primo legge**.
- Prima: `autorizza` dava al secondo l'autorizzazione del primo come «ripetizione tecnica» (stesso impegno) e il secondo leggeva la finestra; poi il primo cadeva alla rendicontazione. Letture della finestra: 2. Esito: uno solo e uguale. [CALCOLATO: `['sviluppo', 'sviluppo', 'verifica', 'verifica']`]
- Ora: l'esecutore passa al registro lo stato visto all'inizio. Chi ha visto «prenotato» e trova «autorizzato» sotto il blocco è fermato, «verifica già autorizzata», codice 2, senza scrivere. Totale: una A, un consumo, un esito, una S, una V, una E, una lettura. Mutanti EV78, PR25, PR26 uccisi su 3.13 e 3.9.
- Gravità proposta: **importante**, bloccante per l'accettazione del requisito 14. Nessun effetto sul verdetto (stesso impegno, stesso calcolo); viola «zero letture dal ricontrollo» e lascia il vincitore in errore.
- **Residuo dimostrato sul codice corretto** (`ricevute/2026-12-01-accettazione/`): un secondo processo che **parte** dopo l'autorizzazione del primo, mentre il primo legge ancora, all'inizio vede «autorizzato» ed è indistinguibile da una ripresa dopo una caduta (che DGS-22 permette). Legge anche lui; l'esito resta uno. Senza un testimone di vita non si separa. **Domanda 2.**
- **Mio errore:** il primo test rosso di T2 riproduceva proprio questo caso residuo, non il tuo turno. L'ho riscritto; quello nuovo è rosso sul codice di prima e verde ora.

**4. DOMANDE**

1. **Lacune nei minuti sulla riserva.** Per sapere quante sedute della riserva sarebbero non valutabili bisogna decodificare i file (anche solo gli orari, non i prezzi). La procedura di diagnosi oggi lo vieta. Tre strade: (a) non misurare e accettare il rischio di «non decidibile» dopo il consumo; (b) contare solo i minuti per seduta, senza prezzi, dal titolare sul Mac, con un'uscita a soli conteggi; (c) misurarlo solo sullo sviluppo come indicatore. Quale ammetti, e con quali vincoli?
2. **Residuo di #154.** Lo rinvio a D-55 (testimone, W)? Oppure va chiuso prima del congelamento, per esempio con un segnale di «lettura in corso» scritto all'autorizzazione e una regola per quando considerarlo scaduto?
3. **Codici 3 di I e Q.** Ricevute fatte dal processo vero: confermi il congelamento col candidato?
4. **#109, intervalli della strategia.** Proposta da valutare, non decisa: una seduta è valutabile solo se la finestra che la scheda dichiara letta dalla strategia (per H-002: dalle 08:00 alle 16:45 di Londra, cioè range, segnale e gestione del trade) ha ogni minuto su **entrambi** i lati; altrimenti è una lacuna di tipo «intervallo», con la stessa conseguenza delle altre (la seduta e le 20 successive non valutabili). Restano da fissare: tutti i minuti o una tolleranza (un minuto senza scambi nei dati Dukascopy può mancare senza nascondere nulla: [NON VERIFICATO] se il formato omette i minuti senza scambi), e se l'elenco degli intervalli va nella scheda (sigillato) o nel codice. Senza la misura sui dati veri (domanda 1) non sappiamo quante sedute toccherebbe.

**5. PROSSIMI PASSI (piano concordato col titolare)**

Sonde r20 sul candidato; revisione interna del diff da `7f35740`; campagna completa di mutanti su 3.13 e 3.9, da una copia fissa del commit; scheda D-56 per difetto; nessuna funzione nuova; congelamento con indice unico; mandato a Gemini per il giro contato.

---
