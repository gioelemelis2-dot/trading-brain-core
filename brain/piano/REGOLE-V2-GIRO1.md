# Regole dopo il giro contato 1 · versione 2 · D-71 del 12/12/2026

**Fonte:** DGS-36 (`collaborazione/da-chatgpt/DGS-20261212-36-Riscontro-al-Messaggio-32.md`, SHA-256 `bf11abef…481fc7e43`), accolto dal titolare il 12/12/2026 («Accetto pareri DGS-36»). I testi fra virgolette sono copiati da DGS-36 senza modifiche.

**Versioni.**

| Versione | Dove | Vale per |
|---|---|---|
| 1 | D-62 punto 4, D-64 punti 1 e 2; candidato `f72acf6` | riprodurre il giro 1 (non si cancella) |
| 2 | questo documento e D-71 | il prossimo candidato e i giri successivi |

## 1 · Storico e lacune (#158; sostituisce D-62 punto 4 e D-64 punto 1)

> Si conserva la copertura delle 20 sedute successive già prevista per le lacune che toccano lo storico. Si estende l’esclusione a ogni seduta per la quale un dato incerto può modificare la composizione o il valore dello storico richiesto. Una seduta il cui ingresso nello storico è incerto resta fra le dipendenze possibili. Per uno storico delle ultime 20 osservazioni ammesse, il suo effetto è esaurito quando prima della seduta da valutare sono disponibili 20 osservazioni successive certamente ammesse e integre per quello storico. Se la storia impegnata è insufficiente, si dichiara l’insufficienza.

Inoltre, sempre da DGS-36:
- le dipendenze si calcolano sui dati propri di ciascuna seduta: una seduta esclusa solo perché ha ricevuto uno storico incerto può fornire un range e uno spread propri integri, quindi niente catena;
- resta il criterio «prima delle 08:45 **oppure** fino al minuto dello spread incluso, anche se successivo»;
- una lacuna più tarda, che non modifica lo storico, colpisce solo la seduta corrente.

**Prova indipendente richiesta:** date attese costruite a mano con 19, 20 e 21 osservazioni intermedie valide, un'esclusione certa, un'ammissione incerta al confine 23/24, due lacune sovrapposte e una data accessoria. Confronto di date, contenuto dello storico e primo giorno recuperato, con un riferimento autonomo da `prepara`. Se il passaggio da 24 a 23 minuti è impossibile per costruzione, documentarlo e provare comunque lo storico che arretra oltre 20 date.

**Esempio (spiegazione al titolare del 12/12, storico di prova, lacuna nella seduta 10):**
- caso A (la 15 saltata): la regola 1 lascia valutabile la 31, che ha la 10 nello storico;
- caso B (la lacuna fa uscire la 10 dallo storico): la proposta del messaggio 32 non escludeva nulla;
- caso C (i due insieme): la regola 1 lascia la 31, il messaggio 32 lascia 22–31.

Questa regola copre i tre casi; nei casi A e C la prima seduta recuperata è la 32.

## 2 · Minuto dello spread (#159)

- Finestra **[08:30, 16:45)** ora di Londra, minuti etichettati all'inizio: il primo minuto eseguibile ammesso è 08:30, l'ultimo 16:44.
- Prove sui minuti 08:29, 08:30, 16:44, 16:45 e 16:46. Cambiare tutte le quotazioni esterne alla sessione deve lasciare invariati storico ed esiti.
- Senza spread valido entro sessione: seduta non valutabile e dipendenza storica incerta secondo il §1. Registrare «spread indisponibile» anche quando non manca alcun record R+.
- Lo spread di una seduta entra solo nello storico delle sedute successive: «Uno spread delle 16:44 non può motivare una decisione delle 09:00». Prova: cambiare solo dati successivi alla decisione.

## 3 · Minuto contraddittorio (#162; D-64 §2 e contratto H-003)

> Un minuto con ASK inferiore al BID su almeno una componente corrispondente fra apertura, massimo, minimo e chiusura è contraddittorio. Si conta una sola volta per strumento, data e minuto, registrando le componenti coinvolte e le funzioni interessate.
>
> **Prima dell’ingresso.** Se il minuto è indispensabile per range, calcolo dello spread, segnale o ingresso, si applica la disciplina della lacuna. Non si genera un ordine dalla barra contraddittoria e non si sposta l’ingresso al minuto seguente per sostituirla. La seduta è non valutabile. Lo storico successivo segue la regola di dipendenza di #158.
>
> **Posizione già aperta.** Si conservano ingresso, rischio iniziale, costi e fatti già accertati. Il lato di chiusura è BID per una posizione lunga e ASK per una corta. Se una fonte indipendente già prevista, impegnata e autorizzata consente di ricostruire il lato eseguibile e risolvere l’evento secondo il contratto, si applicano simmetricamente le normali regole di stop, target, salti, costi e ordine degli eventi. In mancanza di tale prova, l’esito che dipende dal minuto rimane indeterminato. Non si assegna un prezzo, non si prosegue come se la posizione fosse certamente sopravvissuta e non si cancella il trade. Un’uscita già accertata prima dell’anomalia rimane registrata.
>
> **Verdetto.** Conservare data, causa, stato della posizione e consumo. Mantenere la seduta nell’elenco impegnato con somma e conteggio finali ignoti dove necessario. Applicare la riga 13 e D-35. In verifica, esito «non decidibile» salvo veto già accertato su blocchi completi indipendenti dall’anomalia. Un veto che richiede il blocco incerto non è accertato. Nessuna promozione calcolata sui soli casi superstiti.

- **Prossimo candidato:** nessuna fonte indipendente ammessa, quindi si applica direttamente il ramo indeterminato. Nessuna ricerca a posteriori di quotazioni migliori; un eventuale scenario «stop» resta una simulazione di sensibilità separata dal verdetto.
- **Atteso di C-05:**
  - controllo integro: −0,99954 R;
  - variante contraddittoria: posizione registrata ed esito ignoto. Il test respinge sia +1,42236 R sia uno stop imputato.
  - Il costruttore sintetico può conoscere il prezzo vero che l'esecutore non vede: i due livelli restano distinti nel test.
- **Gravità:** #162.3 critico; #162.1–2 bloccanti; #162.4 minore solo se l'errore di conteggio è isolato dalla valutabilità, dal verdetto e dalla riconciliazione (da correggere comunque).
- **Prove:** #108 e C-05 nelle due direzioni, con:
  - solo stop, solo target, entrambi, nessuno;
  - apertura oltre il livello;
  - anomalia prima dell'ingresso e dopo l'uscita;
  - due estremi errati nello stesso minuto;
  - chiusura ordinaria su dati integri.

## 4 · Fermi, riprese e rapporto (#160, #161, #163, #164)

| Difetto | Regola | Prove minime |
|---|---|---|
| #160 | Guasto ambientale recuperabile dopo l'autorizzazione: fermo controllato con codice 2 e avviso DGS-28, senza esito definitivo. La difformità accertata dei dati (caso I) mantiene codice 3 ed esito durevole | guasto all'apertura e durante la lettura, poi ripresa |
| #161 | Leggere lo stato iniziale e gli eventi durevoli del lancio corrente; distinguere prenotazione già autorizzata, nuova autorizzazione, rifiuto preliminare e stato non verificabile. Un arresto prima della lettura corrente non cancella un'autorizzazione precedente | arresto prima di acquisire lo stato; avvio concorrente |
| #163 | Richiesta strutturalmente insufficiente: F prima di scritture e letture (calendario impegnato, precedenza, ordine, unicità, copertura, confini). Anomalia nel catalogo: G. Insufficienza scoperta solo nei dati: riga 13 con consumo conservato. Vietato estendere a ritroso la finestra senza impegno | venti date che danno meno di 20 osservazioni |
| #164 a | Impedimento già rilevabile: verificare anche l'antenato esistente più vicino e fermarsi in F. Sopravvenuto dopo l'esito durevole: codice 2 «rapporto non consegnato» | creazione, scrittura temporanea, sostituzione finale; esito e consumo intatti; nessun residuo; rigenerazione R identica senza letture |
| #164 b | `.lettura` è una cartella: fermo controllato con codice 2 prima della lettura, nessuna cancellazione automatica, nessun aggiramento dell'esclusiva | registri invariati, concorrente attivo, ripristino controllato, completamento della richiesta valida |

**Testi dei messaggi (DGS-36 §2):**

- #161, ripresa già autorizzata fermata prima della lettura (quando il fermo è provato):
  > Ripresa interrotta. La prenotazione era già autorizzata. Questa esecuzione si è fermata prima della lettura. Una lettura precedente resta possibile. Conservare la ricevuta e verificare lo stato prima di riprendere.
- Stato non accertabile:
  > Stato dell’autorizzazione non verificabile. Verifica sospesa. Riconciliare i registri prima di riprendere

  Nessuna ripetizione automatica.
- #160: solo quando le sue affermazioni sono dimostrate, il testo di DGS-28:
  > Verifica interrotta dopo l’autorizzazione. La finestra potrebbe essere già stata letta. Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare.

## 5 · Rinvii futuri (D-56 invariata; criterio prospettico di DGS-36 §4)

> Si può rinviare una difformità puramente descrittiva di un rifiuto prudenziale già consentito da D-56 se il processo restituisce lo stato contrattuale, l’operatore e ogni chiamante supportato adottano il seguito corretto, nessuna informazione riservata trapela e il recupero è provato sul candidato. Provare anche il guasto persistente, l’assenza di falsi successi e di ripetizioni indebite, la riconciliazione integrale e il percorso positivo dopo il ripristino. Ogni rinvio ha responsabile, prova, scadenza e verifica d’impatto prima dell’accesso. L’incertezza lascia la scheda aperta.

## 6 · Mandato del giro 2 (DGS-36 §5.4)

- Tutte le manomissioni già al giro 2.
- Per ogni caso, controllare il codice atteso (0, 2 o 3) insieme a messaggio, stato e seguito.
- Cercare anche il codice 1, le eccezioni non gestite e le terminazioni inattese. Cercare soltanto il traceback lascerebbe passare un falso successo con codice 0.
- Casi autonomi sui confini giorno/storico e autorizzazione/ripresa.
