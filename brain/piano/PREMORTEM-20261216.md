# Pre-mortem del Trading Brain · scritto il 16/12/2026, guardando dal 16/12/2027

**Nota della Regia (16/12):** scritto da un sotto-agente a freddo per il piano B e il piano C, versione 2 (`PIANO-B-E-PIANO-C.md` §4), copiato qui senza modifiche al contenuto. Unica modifica: i codici dei modi di fallimento hanno il prefisso PM- (per esempio PM-T01), perché T-nnn ed E-nnn sono già usati in `glossario/SIGLE.md`.

**Metodo.** Pre-mortem secondo Klein (HBR, 2007): si dà per accaduto il fallimento e si scrive perché è successo. **Scenario:** «È il 16/12/2027 e il progetto non ha nessun verdetto su nessuna strategia: nessuna promossa né bocciata sulla riserva, nessuna confermata sul futuro. Perché?»

**Chi scrive.** Un revisore a freddo (Claude, sotto-agente), che non ha partecipato al lavoro e non ha letto `brain/piano/PIANO-B-E-PIANO-C.md`.

**Copertura di lettura.** Ho letto, in tutto o in parte: `AGENTS.md`; `brain/governance/STATO-PROGETTO.md`; `brain/governance/CRITERI-DI-RIPENSAMENTO-BOZZA.md`; `brain/governance/DECISIONI.md` (righe D-01…D-72); `brain/piano/VISIONE-FABBRICA-MULTIMERCATO.md`; `brain/piano/BANCO-PROVA-FUTURO-PROPOSTA.md` (§0, §1, §2 fino a B6, §3 e i titoli del §4); `brain/piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md` (§1–§4); `brain/laboratorio/ipotesi/CATALOGO-IDEE-D67.md` (tabelle, «Come leggere i numeri», sezione I-03, scelta D-68); `brain/collaborazione/LINE-UP.md` (§1–§3); le ultime 150 righe di `brain/governance/REGISTRO-MODIFICHE.md` (v2.76–v2.84); poche righe di `SCHEDE-DECISIONE-REGIA.md` (SD-02) e una di `DECISIONI-APERTE.md`, trovate con una ricerca per parola.
**Non ho letto né aperto:** codice, registri delle prove, sigilli, riserva, dati di prezzo, documenti dichiarati «non ciechi», `PIANO-B-E-PIANO-C.md`. Non ho eseguito nulla.

**Etichette.** [VERIFICATO: file] l'ho letto nel repository · [DEDOTTO] ragionamento mio · [STIMA] probabilità soggettiva al 16/12/2027 · [CONOSCENZA GENERALE] fatto esterno non verificato nel repository.
**Scala.** Probabilità: alta (più di 1 su 2), media (circa 1 su 5 – 1 su 2), bassa (meno di 1 su 5). Impatto: **bloccante** (da solo impedisce ogni verdetto entro il 16/12/2027), **grave** (ritarda di mesi), **medio** (ritarda di settimane o consuma risorse).

---

## Premessa: la matematica del calendario

Prima dei modi di fallimento, una constatazione che restringe tutto il resto.

- La bozza delle regole sul futuro prevede 12 mesi di scadenza, nessuna promozione a 6 mesi e un verdetto solo alla lettura finale. Uno stop a 6 mesi è «fermata per futilità», che non è una bocciatura. [VERIFICATO: `piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md` §1, punti 1–3]
- Per avere un verdetto sul futuro entro il 16/12/2027, una prova da 12 mesi avrebbe dovuto partire **entro il 16/12/2026, cioè oggi**. Oggi non esistono le regole fissate (D-69 punto 2), il flusso dati quotidiano, il registro dei segnali e nessuna candidata ammissibile. [VERIFICATO: DECISIONI D-69; BANCO-PROVA §2 B2, B4; §0 punto 2]
- Quindi **l'unica strada possibile per un verdetto entro il 16/12/2027 era la riserva.** [DEDOTTO] Tutti i modi qui sotto vanno letti così: o bloccano la strada della riserva, o fanno credere che quella del futuro fosse percorribile.

---

## A · Modi tecnici (macchina e codice)

### PM-T01 · Il Gate 2½ non si chiude in quattro giri
- **È andata così:** il giro 2 trova due bloccanti nuovi, la correzione azzera la sequenza dei giri puliti, il giro 3 ne trova uno, e al giro 4 scatta lo stop di D-56. Il titolare decide un nuovo ciclo nell'estate 2027, e la macchina non è certificata a dicembre.
- **Probabilità [STIMA]: alta.** Nessun giro della storia del progetto è mai arrivato a due puliti di fila: R16 annullato, R18 con 3 difetti, R19 archiviato «non pulito», giro contato 1 con 7 difetti. Il contatore è a 0 su 2. [VERIFICATO: DECISIONI D-26, D-48, D-56; STATO-PROGETTO, «Contatori»]
- **Impatto:** bloccante. Senza la macchina certificata non partono né lo screening (D-33, D-67) né la riserva.
- **Primo segnale:** il rapporto di Gemini sul giro 2 con anche un solo difetto classificato «bloccante».
- **Fonte:** `governance/DECISIONI.md` D-56, D-71 (4); `CRITERI-DI-RIPENSAMENTO-BOZZA.md` riga 1 e parere DGS-25 («un nuovo congelamento da solo non azzera il contatore»).

### PM-T02 · La macchina certificata è quella sbagliata: I-03 non ci entra
- **È andata così:** la certificazione arriva sul perimetro di H-002 (rottura del range di Londra). La prima candidata è I-03, che lavora sulla sessione USA con un simulatore fuori dal perimetro dei giri e con un caricatore che ha la sessione di Londra scritta nel codice. Per portarla in verifica bisogna generalizzare il caricatore, scrivere le regole di valutabilità per la sessione USA ed estendere il perimetro. Il perimetro cambiato richiede nuovi giri D-56.
- **Probabilità [STIMA]: alta.** [DEDOTTO dai fatti verificati qui sotto]
- **Impatto:** bloccante, oppure grave se i giri sul nuovo perimetro vanno lisci.
- **Primo segnale:** la prima stesura della scheda H-003 di I-03 che chiede un campo «sessione» o «finestra dello spread» diverso da [08:30, 16:45) di Londra.
- **Fonte:** `piano/VISIONE-FABBRICA-MULTIMERCATO.md` §5 («`caricatore.py`: NON neutro… sessione di Londra fissa 8:00–16:45»); `BANCO-PROVA-FUTURO-PROPOSTA.md` §2 B3 (`momento_intraday.py` «fuori dal perimetro dei giri»); DECISIONI D-72 (contratto H-003 versione 2 con la finestra di Londra); CATALOGO I-03 («sessione diversa da H-002»). [VERIFICATO: tutti e quattro]

### PM-T03 · Il ciclo di una correzione è troppo lento
- **È andata così:** ogni correzione richiede test rossi, codice, suite su due interpreti (36 suite, circa 34 e 23 minuti), una campagna di 777 mutanti in 9 fasi sotto il limite di 2 ore dell'ambiente, una ricevuta con impronte, poi un congelamento e un giro di Gemini mandato a mano dal titolare. Ogni giro costa 3–5 settimane di calendario: quattro giri prendono quasi tutto il 2027.
- **Probabilità [STIMA]: alta.** Il giro 1 congelato il 03/12 non ha ancora un candidato nuovo il 16/12, e la campagna è alla fase 1 di 9. [VERIFICATO: REGISTRO-MODIFICHE v2.77, v2.78; DECISIONI D-65]
- **Impatto:** grave.
- **Primo segnale:** più di 4 settimane fra il rapporto di un giro e il congelamento del candidato successivo.
- **Fonte:** REGISTRO-MODIFICHE v2.77 (durate della CI, «fasi sotto il limite di 2 ore dell'ambiente»), v2.78.

### PM-T04 · La CI cresce fino a sforare di nuovo il limite
- **È andata così:** la suite su Python 3.13 durava 2010 secondi il 16/12. Con le prove nuove per I-03, il caricatore generalizzato e il flusso sul futuro supera i 60 minuti. I lavori vengono annullati come nel novembre 2026, e #157 non si chiude.
- **Probabilità [STIMA]: media.** Il limite è già stato alzato una volta da 30 a 60 minuti perché 4 lavori su 5 venivano annullati. [VERIFICATO: DECISIONI D-72; REGISTRO v2.77]
- **Impatto:** medio. Diventa grave se tocca un congelamento.
- **Primo segnale:** un lavoro «suite» sopra i 45 minuti.
- **Fonte:** DECISIONI D-72.

### PM-T05 · Python 3.9 sparisce dagli strumenti
- **È andata così:** la regola del progetto vuole tutte le suite e i mutanti verdi su 3.13 **e** 3.9. Le immagini dei runner o le dipendenze (Twisted e `ctrader-open-api` comprese) smettono di supportare la 3.9. La «doppia corsa» diventa impossibile senza una decisione nuova, e nessuno l'ha prevista.
- **Probabilità [STIMA]: media.** La 3.9 è fuori supporto da ottobre 2025. [CONOSCENZA GENERALE]
- **Impatto:** medio. Diventa grave se succede durante un giro.
- **Primo segnale:** un avviso di deprecazione nei log di GitHub Actions o un'installazione che fallisce su 3.9.
- **Fonte:** AGENTS.md §6 («suite verdi su Python 3.13 e 3.9»). [VERIFICATO]

### PM-T06 · Il percorso di prima lettura della riserva non è mai stato esercitato davvero
- **È andata così:** D-54 (immagine dei test riproducibile come ambiente ufficiale), D-55 (autorizzazione pubblicata su GitHub prima della lettura) e la barriera di #92 restano «aperti per l'accesso reale». Quando la macchina è finalmente pronta, quei pezzi si costruiscono e richiedono un giro di revisione proprio. Si scopre un difetto e la prima lettura slitta oltre dicembre.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave.
- **Primo segnale:** un mandato a Gemini che contiene D-55 o #92 come «da provare», dopo il giro 2.
- **Fonte:** DECISIONI D-55 («da scrivere in TDD… da portare in un giro di revisione»), D-65 («D-54, D-55 e la barriera di #92 restano aperti»). [VERIFICATO]

### PM-T07 · La procedura di potenza non esiste
- **È andata così:** D-36 chiede una potenza ≥ 50% «calcolata con una procedura congelata nella scheda prima del sigillo». La procedura non era costruita al 29/11, e nel 2027 la si scrive, la si revisiona e la si porta in un giro. Diventa un altro pezzo sul cammino critico.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave.
- **Primo segnale:** una scheda H-003 che arriva alla firma con il campo della potenza in stato «da fare».
- **Fonte:** CRITERI-DI-RIPENSAMENTO, nota di Claude sulla riga 7 («la procedura di potenza… non è ancora costruita»); STATO-PROGETTO, «Cosa manca», punto 4. [VERIFICATO]

### PM-T08 · Il simulatore incrementale e il flusso quotidiano non esistono
- **È andata così:** la «prova in avanti simulata» è il motore della fabbrica, ma lo scaricamento quotidiano, il registro dei segnali ancorato e la modalità incrementale non esistono. Si costruiscono dopo D-56, che non si chiude, e quindi non partono mai.
- **Probabilità [STIMA]: alta.**
- **Impatto:** bloccante per la strada del futuro (vedi la Premessa).
- **Primo segnale:** nessun file di codice per B2 o B4 entro marzo 2027.
- **Fonte:** BANCO-PROVA-FUTURO-PROPOSTA §2 B2, B3, B4 («Manca»); §5 (ordine: «flusso quotidiano in sola osservazione (dopo D-56)»). [VERIFICATO]

---

## B · Modi statistici (potenza, priori, budget d'errore, riserva)

### PM-S01 · Nessuna idea del catalogo può passare la regola della potenza
- **È andata così:** D-36 ammette alla riserva solo con una potenza stimata ≥ 50% a +0,25 R (D-42). Con le regole di oggi la verifica arriva al 22–32%, e la soglia blocca ogni strategia con σ sopra circa 0,77 R. Le idee del catalogo hanno σ fra 1,0 e 1,25 e una potenza a +0,25 R fra il 15,3% e il 49,1%. **Nessuna arriva al 50%:** I-03 si ferma al 32,3%. La riserva resta chiusa per costruzione, non per un difetto.
- **Probabilità [STIMA]: alta.** Gli ingressi sono numeri già calcolati nel repository. Lo eviterebbe soltanto una σ misurata sullo sviluppo molto più bassa delle stime, oppure una procedura di potenza che usi la media osservata invece di +0,25 R, il che sarebbe un cambio di regola.
- **Impatto:** bloccante.
- **Primo segnale:** già visibile. La nota v2.78 lo scrive, e non c'è nessuna decisione che lo affronti.
- **Fonte:** CATALOGO-IDEE-D67, tabella «Idee che il banco di oggi può studiare»; REGISTRO-MODIFICHE v2.78 («la soglia del 50% (D-36) blocca le strategie con σ sopra circa 0,77 R»); DECISIONI D-36, D-42, D-47. [VERIFICATO]

### PM-S02 · Il filtro funziona e uccide tutto prima che arrivi a un verdetto
- **È andata così:** lo screening sullo sviluppo (media > +0,25 R **e** limite inferiore > 0) scarta I-03, poi I-04, poi I-02. Una bocciata allo screening **non è un verdetto** nel senso dello scenario. Il progetto lavora bene e produce zero verdetti, perché il disegno trasforma «nessun vantaggio» in «nessuna ammissione».
- **Probabilità [STIMA]: alta.** Le probabilità a priori di Claude vanno dal 3% al 10%, e il catalogo stesso scrive che «per l'oro intraday la letteratura non mostra vantaggi così grandi in modo solido».
- **Impatto:** bloccante per lo scenario. Dal punto di vista del metodo, però, è un esito sano.
- **Primo segnale:** il primo screening sullo sviluppo con una media sotto +0,25 R.
- **Fonte:** DECISIONI D-36; CATALOGO-IDEE-D67, «Come leggere i numeri» («ogni idea ha circa il 3–5% di probabilità di essere promossa»). [VERIFICATO]

### PM-S03 · Lo screening non parte mai, perché aspetta la certificazione
- **È andata così:** D-33 e D-67 legano lo screening sullo sviluppo alla certificazione della macchina. Il progetto non sa nemmeno se le sue idee hanno una possibilità finché il Gate 2½ non si chiude. Dodici mesi di macchina e zero informazione sulle idee.
- **Probabilità [STIMA]: alta**, condizionata a PM-T01.
- **Impatto:** grave. Toglie l'unico segnale precoce sull'utilità di tutto il resto.
- **Primo segnale:** la riga 7 dei criteri di ripensamento (nessuna scheda H-003 pronta entro il 05/01/2027) che scatta senza che nessuno possa dire se le idee valgono.
- **Fonte:** DECISIONI D-33, D-67 («lo screening sullo sviluppo parte dopo la certificazione della macchina»). [VERIFICATO]

### PM-S04 · La verifica sulla riserva si fa, ma esce «non decidibile»
- **È andata così:** una candidata passa, la riserva si apre, ma l'esito è «non decidibile». Le cause possibili sono tre: un minuto contraddittorio a posizione aperta (D-71 (3)), i minimi tecnici di 300 trade e 200 sedute non raggiunti, oppure un intervallo a cavallo fra +0,10 e +0,20 R. Data e quota sono consumate, e il riesame è ammesso **solo sulla demo futura** (D-35).
- **Probabilità [STIMA]: media**, condizionata all'apertura della riserva. Con un effetto vero vicino al confine e una potenza al 30% circa, l'esito intermedio è il più probabile [DEDOTTO]. La frequenza dei minuti contraddittori sulla riserva «è ignota».
- **Impatto:** bloccante per lo scenario, e consuma una delle circa 4 verifiche.
- **Primo segnale:** nella scheda, un intervallo atteso più largo della distanza fra +0,10 e +0,20 R.
- **Fonte:** DECISIONI D-35, D-37, D-71 (3) («sulla riserva la frequenza è ignota»). [VERIFICATO]

### PM-S05 · La seconda verifica non si può fare: la quota non è collaudata
- **È andata così:** la prima verifica non decide. La seconda riceve una quota di 5%/6 ≈ 0,83% (D-38), ma il metro è collaudato solo alla quota del 2,5%. Una quota diversa «richiede una giustificazione o un collaudo specifico», e la richiesta viene «rifiutata per quota» (D-50) finché quel collaudo non c'è.
- **Probabilità [STIMA]: media**, condizionata a una prima verifica senza verdetto.
- **Impatto:** grave.
- **Primo segnale:** una scheda che chiede j = 2 senza che esista un collaudo IA-02 alla quota dello 0,83%.
- **Fonte:** DECISIONI D-31 («una quota diversa… richiede… un collaudo specifico»), D-38, D-50; REGOLE-PROVA-FUTURO §3 (potenza a quote ridotte). [VERIFICATO]

### PM-S06 · La riserva è più piccola o più sporca del previsto
- **È andata così:** la riserva va dal 2005 a circa il 31/10/2023. La regola di valutabilità ha tolleranza zero, e una lacuna propaga l'esclusione alle 20 sedute successive. Sullo sviluppo (dal 2023) le lacune sono zero, ma i dati BID/ASK al minuto del 2005–2012 sono molto più bucati: le finestre ammissibili da 1.000 sedute scendono sotto 2, e scatta la riga 3 dei criteri. Lo si scopre solo con una diagnosi a soli conteggi, che richiede un'autorizzazione e un passaggio sul Mac.
- **Probabilità [STIMA]: media.** [DEDOTTO: la qualità dello sviluppo non dice niente su quella di vent'anni prima]
- **Impatto:** grave, bloccante se le finestre ammissibili sono meno di una.
- **Primo segnale:** il consuntivo dell'ASK e la diagnosi delle lacune per anno, con una quota di sedute scartate sopra il 20% negli anni più vecchi.
- **Fonte:** DECISIONI D-29, D-37, D-38 (date ed embargo ancora da fissare), D-62, D-63, D-71 (1); CRITERI-DI-RIPENSAMENTO righe 3 e 4. [VERIFICATO]

### PM-S07 · La provenienza della riserva non si dimostra
- **È andata così:** i periodi scaricati senza registro, la provenienza B1 non ammessa e i doppioni portano a escludere interi tratti della riserva (riga 4 dei criteri). Le date non si fissano, e D-38 non diventa mai operativa.
- **Probabilità [STIMA]: bassa–media.**
- **Impatto:** grave.
- **Primo segnale:** una decisione su B1 rinviata oltre il primo trimestre 2027.
- **Fonte:** CRITERI-DI-RIPENSAMENTO riga 4; DECISIONI D-59, D-65 («la provenienza B1… secondo la loro applicabilità»). [VERIFICATO]

### PM-S08 · Sul futuro la potenza è un miraggio
- **È andata così:** si spera che «il futuro è illimitato» compensi la riserva. Ma I-03 sul solo oro richiede circa 81 mesi per il 50%, e la conferma servirebbe solo per un vantaggio di +0,29 R o più in 24 mesi. Il paniere che risolverebbe (circa 7 mercati effettivi in 12 mesi) richiede il motore generico e il secondo mercato, cioè le fasi 3–4 che vengono dopo la macchina.
- **Probabilità [STIMA]: alta.**
- **Impatto:** bloccante per la strada del futuro entro il 2027.
- **Primo segnale:** già visibile (BANCO-PROVA §0 punto 2: «oggi nessuna candidata del catalogo entrerebbe»).
- **Fonte:** BANCO-PROVA-FUTURO-PROPOSTA §3.1; REGOLE-PROVA-FUTURO §2; REGISTRO v2.79. [VERIFICATO]

### PM-S09 · La maledizione del vincitore fra screening e riserva
- **È andata così:** lo screening sceglie le idee con una media sullo sviluppo sopra +0,25 R. Fra quelle che passano, la media vera è più bassa di quella vista (regressione verso la media). La potenza reale in riserva è più bassa di quella dichiarata, e l'esito scivola verso «non decidibile» (PM-S04).
- **Probabilità [STIMA]: media**, condizionata al passaggio dello screening.
- **Impatto:** grave.
- **Primo segnale:** una media sullo sviluppo appena sopra +0,25 R con un limite inferiore appena sopra 0.
- **Fonte:** DEDOTTO. La nota v2.81 lo misura per la scelta fra varianti («il vantaggio visto è 3,5 volte quello vero»). [VERIFICATO: REGISTRO v2.81]

### PM-S10 · Lo sviluppo è già consumato per le famiglie scelte
- **È andata così:** per la famiglia F1 (I-01, I-02) lo sviluppo «non è più pulito». Per F2 (I-03) un periodo risulta già visto (13/11/2025–12/11/2026, E-001). Il DGS o Gemini contestano lo screening come non cieco: serve una seconda assegnazione cieca, che non c'è, e la scheda si ferma.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave.
- **Primo segnale:** un parere del DGS sulla scheda I-03 che chiede di escludere il periodo E-001 o di ridurre lo sviluppo.
- **Fonte:** DECISIONI D-68 (1); REGISTRO v2.77 (provenienza I-03, «seconda assegnazione cieca della famiglia» fra le decisioni aperte). [VERIFICATO]

### PM-S11 · Un incidente d'integrità brucia o congela la riserva
- **È andata così:** un'IA di un collaboratore esegue uno scaricatore, oppure qualcuno apre un grafico dell'oro del 2008 su TradingView, oppure un documento non cieco finisce nel contesto di chi propone le idee. Con il fermo per incidente d'integrità (proposto dal DGS) la macchina si ferma, segue un riesame indipendente, e parte della riserva diventa «esposizione incerta».
- **Probabilità [STIMA]: bassa–media.** Il progetto ha già un incidente documentato (il file del 15/11 citato in AGENTS.md), e da dicembre entrano persone nuove con IA che il progetto non controlla.
- **Impatto:** grave, bloccante se la finestra esposta è quella scelta.
- **Primo segnale:** una richiesta di unione di un collaboratore che tocca `dati/pipeline/` o cita cifre di H-002.
- **Fonte:** AGENTS.md §3 (regola 1 e «Nota sulla cecità»); CRITERI-DI-RIPENSAMENTO, parere sulla riga 8; DECISIONI D-32 (stati vista, esposizione incerta, ammissibile). [VERIFICATO]

### PM-S12 · Il budget d'errore sul futuro non si decide
- **È andata così:** ci sono tre opzioni sulla ripartizione dell'errore, letture ogni 3 mesi o una sola, futilità al 5, 10 o 20%, 12 o 24 mesi, verdetto primario simulato o in demo. Tutte sono «da fissare», con il parere del DGS e l'approvazione del titolare. Le note si moltiplicano (v2.78, v2.79, v2.80, v2.81 in un solo giorno) e la decisione non arriva.
- **Probabilità [STIMA]: alta.**
- **Impatto:** bloccante per il futuro (D-69 punto 2 vieta di partire senza).
- **Primo segnale:** il messaggio 33 al DGS senza una decisione D-nn entro febbraio 2027.
- **Fonte:** DECISIONI D-69; REGOLE-PROVA-FUTURO §1–§4 ([DA FISSARE]); BANCO-PROVA §3.4, §6. [VERIFICATO]

---

## C · Modi organizzativi (persone, tempo del titolare, coordinamento, collaboratori)

### PM-O01 · Il titolare è il collo di bottiglia di tutto
- **È andata così:** il titolare è l'unico che approva le unioni, l'unico canale verso DGS e Gemini, l'unico che tiene il registro delle prove in demo e l'unico che esegue sul Mac le misure e le verifiche. Le «due ore a settimana» si superano per settimane di fila. Si applica il rimedio (raggruppare le richieste), ma raggruppare vuol dire aspettare.
- **Probabilità [STIMA]: alta.**
- **Impatto:** grave.
- **Primo segnale:** la coda delle richieste di unione aperte da più di 7 giorni; schede di decisione senza risposta.
- **Fonte:** LINE-UP §1 (riga «Titolare»); CRITERI-DI-RIPENSAMENTO riga 6 (D-61); DECISIONI D-62 (3). [VERIFICATO]

### PM-O02 · Il progetto si allarga invece di stringersi
- **È andata così:** nello stesso giorno (16/12) il lavoro si divide fra campagna dei mutanti, vetrina con sette letture, ingresso dei collaboratori, line-up e coordinamento, struttura a sette cantieri, il «giudice completo» con 52 modi di fallire, i disegni sperimentali e il pre-mortem. Il principio «non va semplificato, va aggiustato» impedisce di togliere qualcosa, e ogni domanda del titolare produce una nota nuova. Il cammino critico verso la riserva riceve una frazione del lavoro.
- **Probabilità [STIMA]: alta.** Otto versioni del registro (v2.77–v2.84) in un giorno, di cui una sola sul cammino critico.
- **Impatto:** grave.
- **Primo segnale:** la quota di voci del registro che toccano il cammino critico (D-56 → scheda → riserva), sotto la metà per un mese.
- **Fonte:** REGISTRO-MODIFICHE v2.77–v2.84; CRITERI-DI-RIPENSAMENTO («Principio del titolare»); STATO-PROGETTO, cantiere 7. [VERIFICATO]

### PM-O03 · Le sessioni di IA si pestano i piedi e perdono il filo
- **È andata così:** Regia, Officina, «altra sessione di Claude», Claude in chat, Gemini, DGS e le IA dei collaboratori lavorano tutti in parallelo. Ogni sessione riparte da `PROMPT-RIPRESA.md` e `CONTINUITA.md`, mentre il registro supera le 2.600 righe e le decisioni passano le 72. Si accumulano errori di contesto: numeri di mutanti duplicati, voci di registro mancanti nei commit, comandi lasciati appesi. Ogni errore costa un giro di correzione e, sopra le due settimane, la riga 8 dei criteri.
- **Probabilità [STIMA]: alta** che succeda spesso; **media** che faccia scattare la riga 8.
- **Impatto:** medio, grave se tocca un candidato congelato.
- **Primo segnale:** la sezione «Errori di Claude» presente in più della metà delle voci del registro (oggi è già così).
- **Fonte:** REGISTRO-MODIFICHE v2.76, v2.78, v2.80, v2.81 (errori elencati); LINE-UP («due sessioni in parallelo sugli stessi file caldi si scontravano»). [VERIFICATO]

### PM-O04 · Il titolare non può giudicare la tecnica che approva
- **È andata così:** il titolare «non valuta le scelte tecniche: le riceve già prese». Un errore d'impostazione di Claude passa la revisione del DGS, che non vede il repository, e quella di Gemini, che lavora su un perimetro dichiarato da Claude. Lo si scopre tardi, e mesi di lavoro vanno rifatti.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave.
- **Primo segnale:** un rilievo del DGS o di Gemini fuori dal perimetro del mandato.
- **Fonte:** LINE-UP §1 (righe «Titolare» e «DGS»: «Non vede il repository»); CRITERI-DI-RIPENSAMENTO riga 8; DECISIONI D-33 («Claude riconosce di aver anticipato il lavoro… contro l'ordine concordato»). [VERIFICATO]

### PM-O05 · I collaboratori consumano più di quanto producono
- **È andata così:** l'ingresso di due collaboratori con le loro IA porta richieste di unione da controllare con la lista di `COLLABORATORI.md` §4, domande da tradurre, rischi di cecità e conflitti sui file. Il tempo della Regia e del titolare va al controllo. Il collaboratore A propone idee scritte, che allungano il catalogo ma non la potenza.
- **Probabilità [STIMA]: media.**
- **Impatto:** medio.
- **Primo segnale:** più ore della Regia sul controllo delle richieste dei collaboratori che sul cammino critico.
- **Fonte:** LINE-UP §1–§2; AGENTS.md §5–§6; REGISTRO v2.82. [VERIFICATO]

### PM-O06 · Il titolare perde motivazione, o tempo, o salute
- **È andata così:** dopo un anno senza nessun risultato economico e con il progetto che chiede decisioni tecniche ogni settimana, il titolare rallenta per lavoro, famiglia o stanchezza. Non esiste un sostituto: nessuno può approvare, mandare i messaggi o usare il Mac.
- **Probabilità [STIMA]: media.**
- **Impatto:** bloccante se dura più di 2–3 mesi.
- **Primo segnale:** settimane senza decisioni, e richieste di unione ferme.
- **Fonte:** DEDOTTO da LINE-UP §1 e DECISIONI D-62 (3) («una sola copia… una sola macchina»).

### PM-O07 · Le scadenze di ripensamento scattano e producono un riorientamento, non un verdetto
- **È andata così:** il 05/01/2027 scatta la riga 7 (nessuna scheda pronta), che dice di «aggiustare la ricerca delle idee prima di continuare a rifinire la macchina». Si apre un cantiere sulle idee mentre la macchina è a metà dei giri. Due mesi dopo scatta la riga 1 (quattro giri) e si torna alla macchina. Le soglie funzionano come allarmi, ma il rimedio prescritto è sempre «aggiusta e riparti», mai «riduci il perimetro».
- **Probabilità [STIMA]: alta** che la riga 7 scatti; **media** che il riorientamento costi mesi.
- **Impatto:** grave.
- **Primo segnale:** il 05/01/2027.
- **Fonte:** CRITERI-DI-RIPENSAMENTO righe 1 e 7, e la nota di Claude («Il 05/01/2027 è una soglia stretta e può scattare»). [VERIFICATO]

### PM-O08 · Le decisioni restano aperte o «su delega» e non si ratificano
- **È andata così:** si accumulano scelte su delega non ratificate (D-73 proposta), schede SD, DA aperte, proposte del DGS da applicare (riga 7 «pronta», riga 9 «natura») e la decisione su «una riserva per mercato o condivisa». Ogni passo tecnico incontra una dipendenza non decisa.
- **Probabilità [STIMA]: alta.**
- **Impatto:** grave.
- **Primo segnale:** il numero di voci «da decidere dal titolare» in crescita per tre settimane.
- **Fonte:** STATO-PROGETTO («Scelte prese su delega… ratificarle come D-73»); CRITERI-DI-RIPENSAMENTO («Da decidere dal titolare»); VISIONE §7. [VERIFICATO]

---

## D · Modi economici (costi, abbonamenti, dati)

### PM-E01 · Il repository privato finisce i minuti della CI
- **È andata così:** il repository passa a privato con GitHub Pro (SD-02). Sui repository privati i minuti di GitHub Actions sono contati (circa 3.000 al mese con Pro [CONOSCENZA GENERALE]). Una corsa completa della CI costa circa 57 minuti sui due interpreti, quindi circa 50 corse al mese. Il ciclo TDD e i congelamenti richiedono più corse: la CI si ferma a fine mese, oppure si pagano minuti extra oltre la soglia di spesa.
- **Probabilità [STIMA]: media.**
- **Impatto:** medio–grave.
- **Primo segnale:** un avviso di consumo dei minuti di Actions al 75%.
- **Fonte:** REGISTRO v2.77 (2010 s + 1402 s per corsa); SCHEDE-DECISIONE-REGIA SD-02; DECISIONI D-72 («repository pubblico, runner standard gratuiti»). [VERIFICATO per i tempi; CONOSCENZA GENERALE per il tetto di minuti]

### PM-E02 · La soglia di spesa scatta senza nessuna prova conclusa
- **È andata così:** abbonamenti a Claude per due sessioni con Opus, ChatGPT per il DGS, Gemini, GitHub Pro, eventuali dati per un secondo mercato. La spesa supera i 120 al mese, e senza nessuna «prova conclusa» la riga 9 impone di rivedere gli strumenti. Si toglie Opus a una sessione o si sospende Gemini, e i giri rallentano.
- **Probabilità [STIMA]: media.** La soglia è provvisoria, con valuta e natura ancora da decidere.
- **Impatto:** medio.
- **Primo segnale:** il primo mese con un consuntivo sopra la soglia.
- **Fonte:** CRITERI-DI-RIPENSAMENTO riga 9; DECISIONI D-61; LINE-UP §1 (modelli per ruolo). [VERIFICATO]

### PM-E03 · I dati del paniere non sono gratuiti
- **È andata così:** la via V1 (paniere di mercati poco legati) richiede storici BID/ASK al minuto e flussi quotidiani per 5–8 mercati. D-21 vuole dati a costo zero, ma le fonti gratuite non coprono tutto o hanno una provenienza non dimostrabile. La fabbrica resta sulla carta.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave per la strada del futuro, nullo per la riserva dell'oro.
- **Primo segnale:** il primo preventivo di dati per un indice o una coppia forex.
- **Fonte:** DECISIONI D-21; VISIONE §2 punto 2; BANCO-PROVA §3.3 V1 («Costo: alto»). [VERIFICATO]

---

## E · Modi esterni (fornitori di dati, broker e piattaforme, fornitori di IA, GitHub, hardware, normativa, prop firm)

### PM-X01 · L'unica fonte di dati cambia o chiude
- **È andata così:** tutto lo storico e il futuro previsto passano da Dukascopy, l'unica fonte. Cambiano l'interfaccia, i termini d'uso o i dati passati (revisioni del fornitore). Lo scaricatore si rompe, oppure le impronte non tornano più con i registri.
- **Probabilità [STIMA]: bassa–media.**
- **Impatto:** grave.
- **Primo segnale:** errori HTTP ripetuti o impronte diverse su un giorno già scaricato.
- **Fonte:** BANCO-PROVA §2 B2 («oggi solo Dukascopy»; «il controllo delle revisioni del fornitore» manca). [VERIFICATO]

### PM-X02 · cTrader e l'Open API non sono disponibili come previsto
- **È andata così:** la demo cTrader di FP Markets con XAUUSD, l'accesso all'Open API per quei conti, la registrazione dell'applicazione e i limiti di richiesta non sono mai stati verificati. Quando si costruisce l'esecuzione, uno di questi manca o cambia. In più i conti demo scadono per inattività [CONOSCENZA GENERALE] e la prova D2 va rifatta.
- **Probabilità [STIMA]: media.**
- **Impatto:** medio. Non tocca la riserva, ma blocca la conferma in demo.
- **Primo segnale:** la registrazione dell'applicazione sull'Open API rifiutata o in attesa da più di due settimane.
- **Fonte:** DECISIONI D-70 («Non verificato… demo cTrader di FP Markets con XAUUSD, accesso all'Open API…»). [VERIFICATO]

### PM-X03 · La regola «nessun codice d'esecuzione prima della prima strategia» crea un circolo
- **È andata così:** D-66 e D-70 vietano il codice d'esecuzione «prima della fine dei giri D-56 e della prima strategia». Se «prima strategia» vuol dire una strategia promossa, la demo non parte finché la riserva non promuove, e la riserva non promuove (PM-S01). La demo resta vietata per tutto il 2027.
- **Probabilità [STIMA]: alta** che l'ambiguità blocchi; **media** che lo faccia in modo esplicito.
- **Impatto:** grave per la strada del futuro.
- **Primo segnale:** la prima discussione su «che cosa conta come prima strategia».
- **Fonte:** DECISIONI D-66, D-70; STATO-PROGETTO, «Dove siamo». [VERIFICATO; l'ambiguità è DEDOTTO]

### PM-X04 · I fornitori di IA cambiano sotto i piedi
- **È andata così:** un modello viene ritirato o sostituito, cambia il comportamento di Gemini come revisore, cambiano i limiti dell'ambiente (2 ore, rete bloccata verso cTrader e CME) o i prezzi. Un giro di Gemini fatto con un modello diverso viene contestato come non confrontabile, e i pareri del DGS cambiano tono e severità fra le versioni.
- **Probabilità [STIMA]: media.**
- **Impatto:** medio.
- **Primo segnale:** un rapporto di Gemini fuori dal formato del mandato, o un cambio di modello annunciato.
- **Fonte:** REGISTRO v2.77 (limite di 2 ore, sito CME 403); DECISIONI D-15 («sistema indipendente dai singoli fornitori»); D-70 (siti bloccati). [VERIFICATO]

### PM-X05 · GitHub diventa un punto di blocco
- **È andata così:** D-55 vuole l'autorizzazione committata **e pubblicata su GitHub** prima di leggere la riserva. Le protezioni dei rami (D-49) richiedono un'approvazione che l'autore non può dare a sé stesso: serve un secondo account o delle regole apposite, «da verificare». Il passaggio a privato, le protezioni e l'unione in `main` sono tutti sul cammino critico e tutti a carico del titolare.
- **Probabilità [STIMA]: media.**
- **Impatto:** grave.
- **Primo segnale:** CT-8 (privato e protezioni) ancora aperto a fine gennaio 2027.
- **Fonte:** DECISIONI D-49 («Da verificare prima di applicarla…»), D-55; STATO-PROGETTO, «Cosa manca», punto 3. [VERIFICATO]

### PM-X06 · Il Mac del titolare si rompe o si perde
- **È andata così:** le verifiche vere si fanno «da una sola copia del progetto su una sola macchina». Il Mac tiene i dati veri, la cache, le chiavi della demo e il blocco d'esclusiva. Un guasto o un furto impone di ricostruire l'ambiente, verificare le impronte di ogni copia e ridimostrare la provenienza: mesi.
- **Probabilità [STIMA]: bassa.**
- **Impatto:** grave, bloccante se le copie esterne di D-39 non sono state fatte o non tornano.
- **Primo segnale:** nessuna verifica periodica delle copie di D-39 registrata.
- **Fonte:** DECISIONI D-39, D-62 (3); D-70 («Le chiavi… restano sul Mac»). [VERIFICATO]

### PM-X07 · Le regole della prop firm cambiano o la prop firm esce dal mercato
- **È andata così:** l'obiettivo economico è un conto FTMO. Nel 2027 FTMO cambia le regole su notizie, pause o strategie ammesse, oppure cambia piattaforme o paesi serviti per ragioni regolatorie (era già successo nel 2024 con alcune piattaforme [CONOSCENZA GENERALE]). La scheda di I-03, «aggiornata con le regole FTMO», va riscritta prima del sigillo.
- **Probabilità [STIMA]: media.**
- **Impatto:** medio. Ritarda il sigillo, non la macchina.
- **Primo segnale:** una modifica alle pagine ufficiali FTMO lette il 16/12.
- **Fonte:** REGISTRO v2.77 (regole FTMO lette il 16/12); DECISIONI D-30. [VERIFICATO]

### PM-X08 · Il repository pubblico espone il progetto
- **È andata così:** finché il repository resta pubblico, bozze, issue, vetrina e documenti non ciechi sono leggibili da chiunque. Uno scraper o un'IA di terzi rilancia contenuti, oppure un difetto di segregazione espone un dato che poi va ritirato, con un'indagine d'integrità. Nel frattempo le protezioni gratuite non sono ancora attive.
- **Probabilità [STIMA]: bassa.**
- **Impatto:** medio.
- **Primo segnale:** fork o stelle sconosciute sul repository; un riferimento esterno al progetto.
- **Fonte:** REGISTRO v2.82 («il repository risulta pubblico»); SCHEDE-DECISIONE-REGIA SD-02. [VERIFICATO]

---

## Conteggio

Tecnici 8 · statistici 12 · organizzativi 8 · economici 3 · esterni 8 · **totale 39**.

---

## I cinque modi più probabili e più gravi

1. **PM-S01 · Nessuna idea può passare la regola della potenza (≥ 50% a +0,25 R con σ ≥ 1 R).** Lo dicono già i numeri del repository: il catalogo si ferma fra il 15% e il 49%, e la nota v2.78 fissa a σ ≈ 0,77 R il tetto implicito. È il modo più grave, perché non dipende da nessun errore: la riserva resta chiusa per costruzione. [VERIFICATO: CATALOGO; REGISTRO v2.78. STIMA: alta]
2. **PM-T01 + PM-T03 · Il Gate 2½ non si chiude in tempo.** Zero giri puliti in tutta la storia del progetto, 3–5 settimane per giro, stop a quattro giri. Il 2027 basta appena per quattro tentativi, se tutto il resto va liscio. [VERIFICATO: D-56, STATO-PROGETTO. STIMA: alta]
3. **PM-T02 · La macchina certificata è quella di H-002, la candidata è I-03.** Sessione USA contro un caricatore legato a Londra e un contratto H-003 versione 2 con la finestra di Londra: per la prima candidata il perimetro va riaperto. [VERIFICATO: VISIONE §5, D-72, BANCO-PROVA B3. STIMA: alta]
4. **Premessa + PM-S08 + PM-S12 · Il futuro non può dare un verdetto nel 2027.** Una prova da 12 mesi doveva partire oggi. Le regole non sono decise, il flusso non esiste e la candidata non è ammissibile (81 mesi per il 50%). [VERIFICATO: REGOLE-PROVA-FUTURO §1–§2, BANCO-PROVA §0. STIMA: quasi certa]
5. **PM-O01 + PM-O02 · Titolare come unico collo di bottiglia, progetto che si allarga.** Ogni passo critico passa per una persona con 2 ore a settimana, mentre il lavoro si disperde su vetrina, collaboratori e note nate da domande. [VERIFICATO: LINE-UP §1, CRITERI riga 6, REGISTRO v2.77–v2.84. STIMA: alta]

---

## Che cosa mi sembra che il progetto stia sottovalutando

1. **Che le sue regole rendono la riserva irraggiungibile per le idee che ha.** [DEDOTTO da VERIFICATO] D-36 + D-42 + D-37 (1.000 sedute) + σ realistiche ≥ 1 R portano a «nessuna ammissione». Il fatto è scritto in una nota (v2.78), ma nessuna decisione lo affronta. Le vie di uscita (σ più bassa, effetti più grandi, finestre più lunghe) sono tutte o decisioni nuove sulle regole, o idee che il catalogo non ha.
2. **Che «nessuna ammissione» non è un verdetto e quindi non si vede.** [DEDOTTO] Il disegno trasforma le idee senza vantaggio in idee mai provate. Per il titolare un anno di «niente» sembra un fallimento anche se il metodo sta funzionando. Manca un indicatore che conti gli esiti negativi dello screening come risultati, cosa che il parere DGS-25 sulla riga 7 accenna soltanto. [VERIFICATO: CRITERI-DI-RIPENSAMENTO, parere sulla riga 7]
3. **Che il calendario del futuro è già scaduto per il 2027.** [DEDOTTO da VERIFICATO] La visione parla del futuro come «illimitato», ma il primo verdetto possibile sul futuro arriva almeno 12 mesi dopo un via che oggi non ha né regole né codice né candidata.
4. **Che la prima candidata non coincide con la macchina che si sta certificando.** [VERIFICATO: VISIONE §5, D-72] Tutto il lavoro di D-62, D-63, D-64 e D-71 (lacune, spread, storico) è specifico della sessione di Londra di H-002, un'ipotesi che per D-51 non andrà più in verifica così com'è. Le regole di valutabilità per la sessione USA di I-03 non esistono.
5. **Che il principio «non si semplifica, si aggiusta» non ha un freno.** [VERIFICATO: CRITERI-DI-RIPENSAMENTO] Ogni soglia che scatta aggiunge lavoro e nessuna toglie perimetro. Con 164 difetti registrati, 777 mutanti, 72 decisioni e 52 modi di fallire censiti solo per il giudice sul futuro, il costo marginale di ogni passo cresce più in fretta della capacità del titolare.
6. **Che la qualità della riserva antica è ignota.** [DEDOTTO] Le lacune zero sullo sviluppo (2023 in poi) vengono usate implicitamente come rassicurazione. La tolleranza zero con propagazione a 20 sedute, applicata ai dati del 2005–2012, può svuotare le finestre.
7. **Che il progetto non ha un piano di continuità per il titolare né per il Mac.** [VERIFICATO: D-62 (3), LINE-UP §1] Tutto ciò che è irreversibile (lettura della riserva, approvazioni, chiavi, dati veri) dipende da una persona e da una macchina.
8. **Che «prima strategia» in D-66 e D-70 è ambiguo, e una delle due letture blocca la demo in un circolo.** [DEDOTTO da VERIFICATO: D-66, D-70]
