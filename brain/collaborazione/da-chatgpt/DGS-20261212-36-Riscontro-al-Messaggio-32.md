# DGS-36 · Riscontro al Messaggio 32

12 dicembre 2026 · Al titolare e a Claude · Gate 2½ · Parere di governance

**[DEDOTTO] Giro 1 non pulito. Confermo il conteggio proposto di 1 tentativo consumato su 4 e 0 puliti consecutivi.** Raccomando di correggere insieme #158–#164, conservare D-56 e decidere la regola di #162 prima di modificare il simulatore. Il candidato successivo resta da congelare. Nessun accesso alla riserva è autorizzato da questo parere.

La priorità è impedire che una perdita scompaia perché manca un dato. **Una seduta di esito ignoto deve restare riconoscibile come tale.** Questo principio vale sia prima dell’ingresso sia quando esiste già una posizione. Nel secondo caso occorre conservare anche la posizione e la parte accertata del suo percorso.

## 1 · Che cosa posso confermare

**[NON VERIFICATO direttamente]** Ho il Messaggio 32. Mancano nella consegna attuale la relazione integrale G-20261204-GIRO1, VERIFICA-GIRO1, i due insiemi di sonde e le loro uscite. Le impronte abbreviate non consentono il confronto dei file. I risultati sul candidato `f72acf6` e sul ramo `86b2a87` sono riferiti da Claude. Questo parere valuta le conseguenze dei casi descritti. Non attesta l’esecuzione di Gemini o di Claude.

**[CALCOLATO sui dati del messaggio]**

| Punto | Riscontro |
|---|---|
| §1, inventario | 673 uccisi + 3 vivi = 676. 31 verdi + 1 rossa = 32. Per dimostrare la copertura dei 17 file con 12 impronte serve la mappa tra impronte, file ed eventuali contenitori. I due numeri da soli non dimostrano un ammanco. |
| §1, ripetizioni | Su 13 sonde restano 2 uscite diverse su 3.9.25 e 3 su 3.13.18. Distinguere le 26 sonde r20 e le 7 di Claude. Per le somme riportare valori, scarti e distanza dalla soglia. Confrontare esattamente decisioni, coppie interessate, accessi e registri, anche vicino al confine. |
| §2, C-01 e C-02 | −1,167 R e −1,21968 R diventano (0,0). Sparisce anche un’operazione dal conteggio. La variazione della media non si ricava dalla sola perdita rimossa. Lo spread indicato passa da 0,30 a 2,00, differenza 1,70 nelle unità della sonda. |
| §2, C-05 e §1, S05c | +1,42236 − (−0,99954) = **+2,42190 R**. Fra −1,08 e −0,99954 lo scarto assoluto è **0,08046 R**. Correggere la didascalia conservando l’originale. |

**N63 va riconciliato.** Nei due log di esecuzione della consegna DGS-24, `campagna_9ca1d90_esecuzione_py313.log` e `…_py39.log`, ho trovato in entrambi «UCCISO N63 lanciatore: -B non richiesto (R14-09)». Il vecchio consuntivo di 674/676 combinava campagne su due commit. Il Messaggio 32 riporta 673/676, con N63 vivo. In VERIFICA-R19 su `1431190` era già documentata l’equivalenza di piattaforma #106 su Apple Python 3.9.6.

**[DEDOTTO]** La differenza di un mutante è compatibile con #106. Per chiuderla, affiancare le due righe di esecuzione con commit, modifica N63, interprete effettivo, piattaforma, comando e opzioni, ambiente, prova che dovrebbe intercettarlo e causa dell’esito. Controllare se il requisito coperto da N63 rimane verificato nell’ambiente supportato. DGS-31 riporta Apple Python 3.9.6 nei controlli iniziali di questo giro. Collegare quel dato al processo che ha eseguito N63 e documentare la continuità fra i blocchi prima e dopo lo spegnimento, contando una sola volta ogni identificatore concluso. Un errore del processo o un tempo scaduto non dimostra equivalenza.

Per S06a–c indicare identità e privilegi effettivi, permessi e operazione che deve fallire. Una sonda che riesce a scrivere da amministratore non ha prodotto il guasto richiesto. Per gli orari senza marcature lasciare «non verificato». Per lo spazio riportare 13 GiB nel log e documentare a parte l’origine dei 14 GiB. La suite rossa #157 rimane nel consuntivo del candidato. Le 35 suite e 916 prove per versione sul ramo successivo valgono per quel ramo.

## 2 · Risposta a) Correzioni e prove minime di chiusura

### #158 · Critico, bloccante

**La frase proposta copre lo storico effettivamente selezionato. Manca il caso in cui la lacuna cambia proprio la selezione.** Esempio sintetico da provare se il conteggio del range scende con il minuto mancante. Una seduta che avrebbe avuto 24 minuti ne mostra 23, esce dall’elenco e fa entrare una seduta più vecchia. Cercare la lacuna soltanto nelle righe rimaste dà un falso via libera. Se quel passaggio è impossibile per costruzione, documentarlo e provare comunque il caso dello storico che arretra oltre 20 date.

**[DEDOTTO] Testo proposto per D-62 §4 e D-64 §1**

> Si conserva la copertura delle 20 sedute successive già prevista per le lacune che toccano lo storico. Si estende l’esclusione a ogni seduta per la quale un dato incerto può modificare la composizione o il valore dello storico richiesto. Una seduta il cui ingresso nello storico è incerto resta fra le dipendenze possibili. Per uno storico delle ultime 20 osservazioni ammesse, il suo effetto è esaurito quando prima della seduta da valutare sono disponibili 20 osservazioni successive certamente ammesse e integre per quello storico. Se la storia impegnata è insufficiente, si dichiara l’insufficienza.

Calcolare le dipendenze sui dati propri di ciascuna seduta. Una seduta esclusa solo perché ha ricevuto uno storico incerto può fornire un range e uno spread propri integri. Propagare meccanicamente ogni esclusione genererebbe una catena senza fine. Conservare il criterio prima delle 08:45 **oppure** fino al minuto dello spread incluso, anche se successivo. Una lacuna più tarda che non modifica lo storico colpisce solo la seduta corrente.

**Prova indipendente.** Costruire a mano le date attese con 19, 20 e 21 osservazioni intermedie valide, un’esclusione certa, un’ammissione incerta al confine 23/24, due lacune sovrapposte e una data accessoria. Confrontare le date, il contenuto dello storico e il primo giorno recuperato. Usare un riferimento autonomo da `prepara`.

### #159 · Critico, bloccante

Accolgo **[08:30, 16:45)**, ora di Londra, con minuti etichettati all’inizio. Il primo minuto eseguibile ammesso è 08:30, l’ultimo 16:44. Provare 08:29, 08:30, 16:44, 16:45 e 16:46. Cambiare tutte le quotazioni esterne alla sessione deve lasciare invariati storico ed esiti. In assenza di spread valido entro sessione, seduta non valutabile e dipendenza storica incerta secondo #158. Registrare «spread indisponibile» anche quando non manca alcun record R+.

Distinguere il valore che entrerà nello storico dei giorni successivi da ciò che era osservabile a un dato istante della giornata. Uno spread delle 16:44 non può motivare una decisione delle 09:00. Provare il caso cambiando solo dati successivi alla decisione.

### #160, #161, #163 e #164 · Tutti da chiudere nel lotto

| Difetto e parere | Correzione richiesta e criterio di prova |
|---|---|
| #160 · importante, bloccante | Per guasto ambientale recuperabile dopo l’autorizzazione, fermo controllato con codice 2 e avviso DGS-28. Conservare gli eventi già avvenuti, senza creare un esito definitivo. Distinguere la difformità accertata dei dati del caso I, che mantiene codice 3 ed esito durevole. Provare guasto all’apertura e durante la lettura, poi ripresa. |
| #161 · importante, bloccante | Leggere lo stato iniziale e considerare anche gli eventi durevoli del lancio corrente. Distinguere prenotazione già autorizzata, nuova autorizzazione, rifiuto preliminare e stato non verificabile. Un arresto prima della lettura corrente non cancella un’autorizzazione precedente. Provare anche un arresto prima di acquisire lo stato e un avvio concorrente. |
| #163 · importante, bloccante | Se la richiesta è strutturalmente insufficiente, F prima di scritture e letture. Controllare calendario impegnato, precedenza, ordine, unicità, copertura e confini. Venti date sono un minimo e possono fornire meno di 20 osservazioni utilizzabili. Un’anomalia scoperta nel catalogo segue G. L’insufficienza scoperta solo nei dati segue la riga 13, con consumo conservato. Vietato estendere a ritroso la finestra senza impegno. |
| #164a · importante, bloccante | Se l’impedimento è già rilevabile, verificare anche l’antenato esistente più vicino e fermarsi in F. Se sopravviene dopo l’esito durevole, codice 2 «rapporto non consegnato». Coprire creazione, scrittura temporanea e sostituzione finale. Esito e consumo intatti, nessun residuo parziale, rigenerazione R identica senza letture dopo la riparazione. |
| #164b · importante in via prudenziale, giudizio aperto sulla rinviabilità | Se `.lettura` è una cartella, fermo controllato con codice 2 prima della lettura, nessuna cancellazione automatica e nessun aggiramento dell’esclusiva. Provare registri invariati, concorrente già attivo, ripristino controllato e completamento della richiesta valida. |

**Messaggio per #161 in ripresa già autorizzata**, quando è provato il fermo prima della lettura corrente

> Ripresa interrotta. La prenotazione era già autorizzata. Questa esecuzione si è fermata prima della lettura. Una lettura precedente resta possibile. Conservare la ricevuta e verificare lo stato prima di riprendere.

Se lo stato non è accertabile, indicare «Stato dell’autorizzazione non verificabile. Verifica sospesa. Riconciliare i registri prima di riprendere». Nessuna ripetizione automatica. Per #160 usare il testo DGS-28 solo quando le sue affermazioni sono dimostrate.

> Verifica interrotta dopo l’autorizzazione. La finestra potrebbe essere già stata letta. Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare.

## 3 · Risposta b) #162, regola da decidere prima dei test

**[DEDOTTO] Accolgo «come una lacuna» per range e segnale. Per la posizione aperta propongo b4.** In b3 è corretta la scelta del lato di chiusura. La coerenza interna di una candela BID non dimostra che l’errore appartenga all’ASK. Se il lato è inaffidabile, anche l’escursione usata per decidere se lo stop fosse raggiungibile è incerta. In presenza di un salto, il prezzo dello stop potrebbe perfino essere più favorevole del prezzo ottenibile.

Rettifico «b1 favorisce sempre». Saltare un minuto può occultare anche un target. C-05 dimostra un errore favorevole nel caso costruito. La direzione media rimane ignota. Anche b2 può produrre selezione se si prosegue sui soli risultati rimasti. Il precedente #108 mostra perché riabilitare automaticamente un lato può reintrodurre un target spurio.

### Testo proposto per D-64 §2 e contratto H-003

> Un minuto con ASK inferiore al BID su almeno una componente corrispondente fra apertura, massimo, minimo e chiusura è contraddittorio. Si conta una sola volta per strumento, data e minuto, registrando le componenti coinvolte e le funzioni interessate.
>
> **Prima dell’ingresso.** Se il minuto è indispensabile per range, calcolo dello spread, segnale o ingresso, si applica la disciplina della lacuna. Non si genera un ordine dalla barra contraddittoria e non si sposta l’ingresso al minuto seguente per sostituirla. La seduta è non valutabile. Lo storico successivo segue la regola di dipendenza di #158.
>
> **Posizione già aperta.** Si conservano ingresso, rischio iniziale, costi e fatti già accertati. Il lato di chiusura è BID per una posizione lunga e ASK per una corta. Se una fonte indipendente già prevista, impegnata e autorizzata consente di ricostruire il lato eseguibile e risolvere l’evento secondo il contratto, si applicano simmetricamente le normali regole di stop, target, salti, costi e ordine degli eventi. In mancanza di tale prova, l’esito che dipende dal minuto rimane indeterminato. Non si assegna un prezzo, non si prosegue come se la posizione fosse certamente sopravvissuta e non si cancella il trade. Un’uscita già accertata prima dell’anomalia rimane registrata.
>
> **Verdetto.** Conservare data, causa, stato della posizione e consumo. Mantenere la seduta nell’elenco impegnato con somma e conteggio finali ignoti dove necessario. Applicare la riga 13 e D-35. In verifica, esito «non decidibile» salvo veto già accertato su blocchi completi indipendenti dall’anomalia. Un veto che richiede il blocco incerto non è accertato. Nessuna promozione calcolata sui soli casi superstiti.

**Per il prossimo candidato propongo di usare solo i dati già previsti.** In assenza di una fonte indipendente ammessa, si applica direttamente il ramo indeterminato. Nessuna ricerca a posteriori di quotazioni migliori. L’eventuale scenario «stop» resta una simulazione di sensibilità separata dal verdetto.

**Atteso di C-05.** Nel controllo integro, −0,99954 R secondo il Messaggio 32. Nella variante contraddittoria con la sola coppia di barre, posizione registrata ed esito ignoto. Il test deve respingere sia +1,42236 R sia uno stop imputato senza prova. Il costruttore sintetico può conoscere il prezzo vero che l’esecutore non vede. Tenere distinti questi due livelli nel test.

**Gravità e chiusura.** #162.3 critico per l’inversione osservata. #162.1–2 bloccanti perché possono cambiare ingresso e campione. #162.4 minore soltanto se si prova che l’errore di conteggio è isolato dalla valutabilità, dal verdetto e dalla riconciliazione. Correggerlo comunque. Riprovare insieme #108 e C-05 nelle due direzioni, con solo stop, solo target, entrambi, nessuno, apertura oltre il livello, anomalia prima dell’ingresso e dopo l’uscita, due estremi errati nello stesso minuto. Verificare anche la chiusura ordinaria su dati integri.

**Frequenza.** La precedente misura sullo sviluppo copriva 754 sedute e 395.850 minuti accoppiati, con zero contraddizioni rilevate. [CALCOLATO] 754 × 525 = 395.850. Questi dati non quantificano il costo atteso nella riserva, né la frequenza condizionata alla presenza di un trade. Aggiornare le attese dello scenario C della taratura prima di eseguirla. Separare le lacune eliminabili secondo un disegno specifico dalle lacune indispensabili della riga 13. Rettifico esplicitamente la frase generale di DGS-29 sullo scenario L. Per una lacuna indispensabile della riga 13 la promozione è esclusa anche se le altre sedute basterebbero numericamente.

## 4 · Risposte c) e d) D-56 e dissensi

**Confermo un lotto unico. Sconsiglio la deroga del §4 nella forma proposta.** In D-56 §2 del 26 novembre il rinvio è limitato a un rifiuto prudenziale circoscritto, con stato corretto, recupero provato e percorso valido esercitabile. Un arresto con eccezione dopo un esito durevole non rientra automaticamente in questa categoria. Estendere il rinvio sarebbe una modifica da decidere per il futuro. Nessun credito retroattivo.

**Rettifica del §4.** Il testo di D-56 dice che, se l’impatto è incerto, il giudizio resta **aperto**. Finché resta aperto non attesterei un giro pulito. La distinzione conta per il registro.

Le quattro condizioni sono utili ma insufficienti. Il punto (iii) va confrontato con la ripresa prevista per quella fase. Una prima lettura ancora dovuta è legittima. Una rigenerazione R ne deve fare zero. Ripetere lo stesso comando dopo aver riparato il guasto non dimostra cosa accade finché il guasto persiste.

**[DEDOTTO] Criterio prospettico che proporrei al titolare**

> Si può rinviare una difformità puramente descrittiva di un rifiuto prudenziale già consentito da D-56 se il processo restituisce lo stato contrattuale, l’operatore e ogni chiamante supportato adottano il seguito corretto, nessuna informazione riservata trapela e il recupero è provato sul candidato. Provare anche il guasto persistente, l’assenza di falsi successi e di ripetizioni indebite, la riconciliazione integrale e il percorso positivo dopo il ripristino. Ogni rinvio ha responsabile, prova, scadenza e verifica d’impatto prima dell’accesso. L’incertezza lascia la scheda aperta.

- **#161.** Concordo con Gemini sulla gravità. L’avviso è almeno ambiguo su un fatto già noto e può indurre a trattare una ripresa come una prima richiesta. La condizione (iv) deve coprire anche questa ambiguità.
- **#164b.** Per la sonda che sostituisce deliberatamente il file proporrei M come origine della manomissione. Registrerei separatamente il guasto di ambiente E se riproducibile senza sostituzione deliberata. [NON VERIFICATO] Non dispongo della legenda vincolante M/E del mandato. La classificazione formale resta da allineare. Ai fini della copertura includere comunque la sostituzione nella campagna sulle manomissioni.
- **#162.3.** Concordo con Claude sulla gravità critica. Il cambio di segno è provato dai valori riferiti. Non è documentata un’inversione del verdetto aggregato.
- **#160 e #164a.** Mantengo il carattere bloccante. Il primo riguarda il seguito dopo autorizzazione, il secondo anche l’eventuale consumo evitabile quando la destinazione è già invalida. La riga 17 disciplina espressamente la consegna tardiva.

Conservare nel registro le proposte originarie e la motivazione della chiusura. Il dissenso storico non va cancellato quando il test diventa verde.

## 5 · Risposta e) Proporzione, calendario e mandato

**Mantengo i due giri puliti. Accorcerei il lavoro fra i giri.** Il primo ha trovato due modi di far sparire una perdita e uno di trasformarla in una vincita dopo una correzione precedente. Questo giustifica il controllo indipendente. Non consente di assegnare una probabilità di sicurezza ai due giri né di stimare quanti giorni si risparmieranno.

**[CALCOLATO] Dopo il primo tentativo** le possibilità di uscita sono le seguenti, a parità di perimetro e con almeno un giro della coppia pulita su tutte le manomissioni.

| Giro 2 | Giro 3 | Seguito |
|---|---|---|
| Pulito | Pulito | Uscita al 3 se tutti i requisiti sono soddisfatti. |
| Non pulito | Pulito | Serve il 4 pulito e la copertura completa nella coppia 3–4. |
| Pulito | Non pulito | Il solo 4 non può chiudere. Presentare subito al titolare l’impossibilità di uscita nel ciclo. |
| Non pulito | Non pulito | Stessa impossibilità. Nessun azzeramento automatico dei tentativi. |

**Un altro giro non pulito è compatibile con l’uscita solo se è il secondo.** Raccomando al titolare di fermarsi appena il risultato diventa irraggiungibile, senza consumare un quarto giro solo a fini di conteggio. Il tetto di quattro resta quello di D-56.

### Piano operativo proposto

1. **Un’unica decisione del titolare** su #158, #159, #162 e mantenimento di D-56. Registrare la nuova versione delle regole in D-62, D-64, H-003, criteri di accettazione e taratura. Conservare quelle precedenti per riprodurre il giro 1.
2. **Claude prepara un solo lotto.** Prove che falliscono sul vecchio candidato, correzioni e controlli positivi. Un’unica tabella per difetto lega ingresso, evento, oracolo, uscita, registri, letture e ripresa. Riutilizzarla per il resoconto. Nessun giro indipendente informale da ripetere poi come giro contato.
3. **Prima del congelamento.** Chiudere #157 sul nuovo candidato, riconciliare N63, eseguire le suite, l’accettazione e la campagna completa sui due interpreti previsti. Conservare un indice con impronte, privilegi e differenze rispetto al candidato precedente. Nessun difetto aperto con effetto incerto presentato come risolto.
4. **Mandato a Gemini.** Fare tutte le manomissioni già al giro 2. Se fallisce, riprogrammare la copertura nella coppia utile. Verificare per ogni caso il codice atteso fra 0, 2 e 3 insieme a messaggio, stato e seguito. Cercare anche codice 1, eccezioni non gestite e terminazioni inattese. Cercare soltanto il traceback lascerebbe passare un falso successo con codice 0. Richiedere casi autonomi sui confini giorno/storico e autorizzazione/ripresa.
5. **In parallelo, su carta.** Preparare la prima scheda H-003 sulla linea già ammessa, con fonte, ipotesi, costi, criterio di esclusione e fattibilità. Esporre subito gli elementi che impediscono di giudicarla. Secondo D-61 del 29 novembre la scadenza per una scheda pronta è il **5 gennaio 2027**. Se manca, riesaminare la ricerca delle idee prima di continuare a rifinire la macchina. Se l’impegno del titolare supera 2 ore settimanali per 3 settimane consecutive, raggruppare le decisioni e riorganizzare il lavoro. Nessuna istruzione di aprire altri laboratori o anticipare la verifica.

**Distinzione finale.** La chiusura dei giri riguarda il candidato esaminato. Restano separati la taratura, la verifica delle modifiche successive e i requisiti per l’accesso effettivo, inclusi D-54, D-55 e #92. Il nuovo congelamento non concede l’accesso.

## Traccia documentale

- Messaggio 32 ricevuto il 12/12/2026, SHA-256 `de34beb4431f9b5d56a08326ae7914a92310c7a2b01b7107bd90a6f64f6849f2`.
- Consegna DGS-20, D-56-D-57-D-58 e VERIFICA-R19. Consegna DGS-21, D-59-D-60-D-61 e criteri di ripensamento.
- Consegna DGS-24, estratto D-62–64, modello H-003, scheda D-56 per difetto, accettazione righe 13–17, differenze fra candidati e log N63. La scheda per difetto è una bozza distinta dalla decisione D-56.
- Riscontri precedenti DGS-20, DGS-22, DGS-25–29 e DGS-31 per conteggio, lacune, riprese, #108 e #157.

Parere del DGS per il titolare. Nessuna modifica al codice o ai registri del progetto e nessuna lettura della riserva.
