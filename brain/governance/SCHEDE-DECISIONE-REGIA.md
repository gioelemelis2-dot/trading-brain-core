# Schede di decisione per il titolare

**Documento vivo** · aperto il 16/12/2026 dalla Regia · ORG-9 del [mandato](../piano/MANDATO-REGIA-E-VETRINA.md) §14. Ogni scheda ha al massimo tre opzioni, la raccomandazione con il perché, le conseguenze, se si può tornare indietro e che cosa fa la Regia se non arriva risposta (sempre l'opzione più prudente). Le schede si chiamano SD-nn e le proposte di modifica a una regola PRO-nn, per non confonderle con le regole personali P-nn del Guardian. Quando il titolare decide, la scheda diventa una riga D-nn in [`DECISIONI.md`](DECISIONI.md) e qui si segna «decisa».

Le schede sono in ordine di urgenza. Il titolare ne riceve una per volta.

---

## SD-01 · Ordine di unione delle tre richieste aperte (richieste 1, 2 e 3)

**Decisa il 16/12/2026:** opzione A, unire 3, poi 1, poi 2 (risposta del titolare sulla scheda). Le unioni le fa il titolare su GitHub.

**Contesto.** Tre richieste di sola documentazione, nate dalla stessa base: richiesta 3 (ingresso dei collaboratori, porta già la voce v2.82), richiesta 1 (struttura a sette cantieri), richiesta 2 (banco di prova sul futuro). Non hanno file in comune: la Regia le ha unite in prova in questo ordine senza conflitti [VERIFICATO: unione locale del 16/12 su `1091510`].

**Attenzione.** La richiesta 1 aggiunge il §11 a `STANDARD.md`, che è una regola vigente (`AGENTS.md` §3 punto 5). Unirla vuol dire approvare quel paragrafo: la ratifica scritta è SD-04.

| Opzione | Conseguenze |
|---|---|
| **A. Unire 3, poi 1, poi 2** (raccomandata) | I numeri del registro tornano in fila: v2.82 (richiesta 3), v2.83 (richiesta 1), v2.84 (richiesta 2), che la Regia copia nel registro |
| B. Unire solo la 3 adesso | I collaboratori possono entrare; struttura e banco aspettano |
| C. Aspettare | Nessun cambiamento; la Regia continua sul ramo che le contiene tutte e tre |

**Perché A:** sono solo documenti, sono già controllati e la Regia lavora su un ramo che le contiene: unirle toglie ogni riallineamento futuro. **Si torna indietro?** Sì, con un ripristino della richiesta. **Se non risponde:** C.

---

## SD-02 · Visibilità del repository e protezioni (DA-39)

**Decisa il 16/12: opzione B, privato con GitHub Pro** (scelta del titolare in chat). Il passaggio e le protezioni li fa il titolare più avanti; finché non li fa, il repository resta pubblico e valgono le cautele di oggi. Diventa una riga D-nn alla ratifica (SD-04); riallinea D-19.

**Contesto.** Il repository è pubblico, mentre D-19 lo voleva privato e DA-39 sconsigliava di renderlo pubblico. Finché resta pubblico, anche le bozze della vetrina e le issue sono visibili a tutti. Le regole di protezione dei rami sono gratuite solo sui repository pubblici; su quelli privati servono GitHub Pro (DA-39). Oggi nessuna protezione è attiva [VERIFICATO: la richiesta `GET repos/<account-titolare>/trading-brain-core/rulesets` restituisce un elenco vuoto il 16/12].

| Opzione | Conseguenze |
|---|---|
| **A. Resta pubblico, con le protezioni subito** (raccomandata) | Protezioni gratuite prima dell'ingresso dei collaboratori; tutto ciò che si scrive è pubblico, quindi nessun nome, segreto o dato personale (già regola) |
| B. Privato con GitHub Pro | Riservatezza e protezioni; costo mensile, da autorizzare |
| C. Privato senza Pro | Riservatezza, ma un collaboratore può scrivere su ogni ramo senza protezioni |

**Perché A:** il controllo del 16/12 (voce v2.82 del registro, fatto dalla sessione dell'ingresso dei collaboratori, non ripetuto dalla Regia) non ha trovato dati di prezzo né segreti nella cronologia; le protezioni contano più della riservatezza finché il repository contiene solo metodo e codice. **Si torna indietro?** Sì, la visibilità si cambia in ogni momento (ciò che è stato visto resta visto). **Se non risponde:** la Regia prepara comunque i passi delle protezioni (SD-02 bis) e non pubblica nulla della vetrina fuori dal repository.

---

## SD-03 · Che cosa chiediamo alle aziende, e in quale lingua

| Opzione | Conseguenze |
|---|---|
| A. Collaborazione (dati, infrastruttura, revisione) | Il dossier mette in primo piano il metodo e il governo |
| B. Visibilità e contatti | Più spazio alla presentazione breve e alla sintesi |
| C. Finanziamento | Servono un budget e obiettivi misurabili firmati dal titolare |

**Raccomandazione:** A, in italiano per ora, con la versione inglese dopo la prima lettura del collaboratore A: è la richiesta più coerente con lo stato onesto del progetto (nessuna strategia promossa). **Si torna indietro?** Sì. **Se non risponde:** la diapositiva finale e la riga «che cosa serve» della sintesi restano «in attesa della decisione del titolare».

---

## SD-04 · Ratifica delle scelte del 16/12 (D-73)

Da ratificare insieme: struttura a sette cantieri più la corsia Vetrina; `STANDARD.md` §11 (richiesta 1); due conteggi distinti delle prove; Formazione ferma fino al primo verdetto; rami propri per tutte le sessioni; registro delle modifiche scritto solo dalla Regia.

**Raccomandazione:** ratificare tutto come D-73. **Se non risponde:** le scelte restano «su delega», scritte in `STATO-PROGETTO.md`, e nessuna di esse cambia una D-nn.

---

## SD-05 · Direzione visiva della vetrina

**Decisa il 16/12/2026:** tavola d'impianto (risposta del titolare sulla scheda).

Si decide guardando le due pagine di prova (ufficio del saggio, tavola d'impianto). La Regia ne raccomanda una con il perché in una riga. **Se non risponde:** la Regia prosegue con la raccomandata, che si può cambiare fino all'approvazione.

---

## SD-06 · Proprietà intellettuale e licenza dei contributi

**Contesto.** Il repository non ha un file di licenza [VERIFICATO: nessun file LICENSE o COPYING nella radice né in `brain/` il 16/12]; senza licenza, i contributi dei collaboratori restano di chi li scrive.

| Opzione | Conseguenze |
|---|---|
| **A. Parere legale prima del primo contributo esterno** (raccomandata) | Nessun contributo si unisce finché non c'è una regola scritta |
| B. Accordo scritto semplice fra titolare e collaboratori | Più veloce; meno solido |
| C. Licenza aperta | Tutti possono riusare il lavoro |

**Se non risponde:** A; i collaboratori lavorano su compiti di sola lettura e documentazione.

---

## SD-07 · Nomi, contatti e materiale riservato

**Raccomandazione:** solo in versioni esterne della vetrina, fuori dal repository, preparate dal titolare. **Se non risponde:** nessun nome né contatto in nessun materiale.

## SD-08 · Formazione con i collaboratori

**Raccomandazione:** riattivarla solo dopo la scheda competenze del collaboratore A, se lui la vuole. **Se non risponde:** resta ferma (scelta del 16/12).

## SD-09 · Pubblicare la vetrina come sito

**Raccomandazione:** no finché non è «approvata»; poi GitHub Pages: con il repository privato (SD-02) richiede GitHub Pro, che il titolare ha già scelto, e il sito resta pubblico anche se il repository è privato. **Se non risponde:** si apre in locale.

## SD-10 · Fatti da registrare: piattaforma della demo e orizzonte

Il titolare ha indicato il 15/12 il passaggio a un altro broker con MetaTrader 5 [NON VERIFICATO: fatto riferito dal mandato] e il 14/12 un orizzonte di un anno dall'inizio delle esecuzioni in demo. Nel repository vale ancora D-70 (cTrader) e l'orizzonte non è scritto [VERIFICATO: in `DECISIONI.md` del 16/12 nessuna riga contiene «IC Markets», «MetaTrader 5», «MT5» o «un anno»; D-70 dice cTrader]. **Raccomandazione:** confermare entrambi, così la Regia scrive le righe D-nn. **Se non risponde:** la vetrina non nomina broker né piattaforme e non mette una data di fine.

## SD-11 · Come presentare l'obiettivo economico (D-30)

**Decisa il 16/12: opzione A** (scelta del titolare sulla scheda in chat). Diventa una riga D-nn alla ratifica (SD-04).

La vetrina diceva «nessun obiettivo di rendimento»: la prova del lettore del risk manager l'ha giudicato un'omissione grave, perché D-30 (13/11, attiva) registra l'obiettivo «essere in positivo, l'1–2% al mese su un futuro conto» di una società di trading proprietario, e D-42 e D-69 fissano +0,25 R a operazione come obiettivo di progetto [VERIFICATO: `DECISIONI.md`, righe D-30, D-42, D-69]. Oggi la vetrina dice entrambe le cose, come soglia di progettazione e come desiderio, senza nominare la società.
- **A (raccomandata):** tenere così: la soglia in R come obiettivo del metodo, D-30 citata come desiderio del titolare, nessun nome di società. *Perché:* è vero e non promette nulla.
- **B:** riformulare D-30 con una nuova decisione (per esempio togliere la percentuale mensile), poi aggiornare la vetrina.
- **C:** nominare anche la società: richiede prima SD-10 e un parere legale.
**Si torna indietro:** sì. **Se non risponde:** A.

## SD-12 · Gerarchia degli obiettivi del progetto

**Decisa il 16/12: opzione A, «prima la prova»** (scelta del titolare sulla scheda in chat). Diventa una riga D-nn alla ratifica (SD-04).

Fonte: [`piano/PIANO-B-E-PIANO-C.md`](../piano/PIANO-B-E-PIANO-C.md) §2. Sei obiettivi: OB-1 una strategia confermata sul futuro; OB-2 esecuzione automatica in demo; OB-3 sfida con una prop firm; OB-4 ecosistema e metodo; OB-5 presentazione alle aziende; OB-6 formazione. Con le regole di oggi OB-1 non arriva prima del 2028 (§3). L'ordine decide che cosa si sacrifica quando un piano non può tenerli tutti.

| Opzione | Ordine | Conseguenze |
|---|---|---|
| A. Prima la prova | OB-1, OB-4, OB-2, OB-5, OB-3, OB-6 | Il metodo serve a trovare una strategia vera; la vetrina e la prop firm vengono dopo |
| B. Prima il metodo | OB-4, OB-1, OB-5, OB-2, OB-6, OB-3 | Il progetto vale anche senza strategia; più spazio alla vetrina |
| C. Prima il conto | OB-1, OB-2, OB-3, OB-4, OB-5, OB-6 | Tutto punta alla sfida con la prop firm; più rischio di scorciatoie sotto pressione |

**Raccomandazione:** A. *Perché:* è l'ordine dei documenti del progetto (D-14, D-46) e tiene il metodo al secondo posto, così nessun obiettivo economico può spingere a indebolirlo. **Si torna indietro?** Sì. **Se non risponde:** A, perché è l'ordine già implicito nelle decisioni.

## SD-13 · Anticipare la parte di carta del piano B

**Decisa il 16/12: opzione A** (scelta del titolare sulla scheda in chat): la carta del piano B parte dopo la scheda di I-03 del 05/01/2027. Diventa una riga D-nn alla ratifica (SD-04).

Fonte: piano B e piano C, §0, §6, §9 (SA-1 acceso). Il piano B (paniere di mercati poco legati, giudicato come un'ipotesi sola) scatterà quasi certamente quando la procedura di potenza esisterà, perché nessuna idea del catalogo arriva al 50% richiesto da D-36. La parte di carta (decisioni e scheda del paniere, nessun codice, nessun dato) costa qualche settimana di Claude e del DGS.

| Opzione | Conseguenze |
|---|---|
| A. Anticipare la carta dopo il 05/01/2027 | Decisioni del passo 1 e scheda del paniere pronte quando la macchina è certificata; supera la proposta DA-27 «un mercato alla volta» |
| B. Aspettare che SP-1 scatti | Nessun lavoro in più ora; 2–3 mesi persi dopo la certificazione |
| C. Anticipare anche il motore generico | Più veloce, ma toglie l'Officina alla certificazione, che serve a tutti i piani |

**Raccomandazione:** A. *Perché:* costa poco, non tocca dati né codice, e accorcia di mesi il piano B se scatta. **Si torna indietro?** Sì, fino al sigillo della scheda del paniere. **Se non risponde:** B, la più prudente.

## SD-14 · Orizzonte del progetto e della prova sul futuro

**Decisa il 16/12: opzione B, 12 mesi** (scelta del titolare sulla scheda in chat, contro la raccomandazione A), in linea con l'orizzonte indicato il 14/12: un anno dall'inizio delle esecuzioni in demo. Resta da sentire il DGS (messaggio 35, domanda 7) prima della riga D-nn. Conseguenza per il piano B: servono circa 6,8 mercati effettivi, per esempio 10 mercati con correlazione 0,05 o 19 con correlazione 0,1 [CALCOLATO].

Fonte: D-69 punto 2 (le regole della prova sul futuro si fissano prima del via); SD-10 (il 14/12 il titolare ha indicato un anno dall'inizio delle esecuzioni in demo, non ancora registrato); piano B e piano C §8 e §10. Un anno di prova basta per un verdetto solo con circa 7 mercati effettivi; 24 mesi con circa 3,4.

| Opzione | Conseguenze |
|---|---|
| A. Prova di 24 mesi e orizzonte del progetto allungato di conseguenza | Il piano B diventa fattibile con 4–8 mercati; primo verdetto sul futuro dal 2029 |
| B. Prova di 12 mesi, orizzonte di un anno dalla demo | Serve un paniere di circa 7 mercati effettivi; con l'oro da solo la probabilità è l'11% |
| C. Rinviare la scelta alla prima candidata ammessa | Nessun impegno ora; il rischio è decidere dopo aver visto qualcosa |

**Raccomandazione:** A, da confermare con il DGS. *Perché:* è l'unica scelta in cui una strategia vera da +0,25 R ha più del 50% di probabilità di essere riconosciuta con un paniere realistico. **Si torna indietro?** Sì, fino al via della prima prova. **Se non risponde:** nessuna prova sul futuro parte (D-69 punto 2).

## SD-15 · Approvare i segnali dei piani B e C

**Decisa il 16/12: opzione C** (scelta del titolare sulla scheda in chat): i segnali restano una bozza, un'indicazione e non un impegno. Non si pubblicano nella sala macchine. La Regia li tiene aggiornati e può riproporre l'approvazione dopo il parere del DGS.

Fonte: piano B e piano C §9: nove indicatori di allerta (SA-1…SA-9) e nove soglie di passaggio (SP-1…SP-9), con la regola di precedenza: prima l'integrità, poi i rimedi dei criteri di ripensamento, poi il cambio di piano.

| Opzione | Conseguenze |
|---|---|
| A. Approvarli così, prima di qualsiasi risultato | Diventano una riga D-nn; si pubblicano nella sala macchine; il DGS dà il parere dopo |
| B. Approvarli dopo il parere del DGS (messaggio 35) | Una settimana in più; nessun rischio, perché oggi nessuna soglia è scattata |
| C. Tenerli come bozza | Restano un'indicazione, non un impegno scritto prima |

**Raccomandazione:** B. *Perché:* nessuna soglia scatterà prima del parere, e il DGS può correggere soglie che poi non si potranno cambiare senza una nuova versione. **Si torna indietro?** Sì, solo prima dei dati e con una nuova versione. **Se non risponde:** C.

## SD-16 · Natura della soglia di spesa e budget mensile

**Risposta del titolare del 16/12:** «quei soldi sono per gli abbonamenti». Lettura della Regia, correggibile con una parola: la soglia di 120 al mese è un **tetto per gli abbonamenti** (strumenti di IA e simili, opzione A). Le spese di dati del piano B ne restano fuori e richiedono una decisione separata su D-21. Valuta da confermare.

Fonte: criteri di ripensamento, riga 9 (soglia provvisoria di 120, valuta da confermare); parere DGS-25 (tetto di spesa o indicatore di valore, da non mescolare); D-21 (dati a costo zero). Il piano B richiede dati per più mercati, oggi non quantificati.

| Opzione | Conseguenze |
|---|---|
| A. Tetto di spesa, con valuta e cifra decise dal titolare | Superato in un mese, si ferma la voce che lo supera (SP-8); i dati del piano B richiedono una decisione separata su D-21 |
| B. Indicatore di valore | Si guarda la spesa contro le prove concluse ogni 3 mesi; nessun blocco automatico |
| C. Tutti e due: un tetto e un indicatore | Più controllo, più conti da tenere |

**Raccomandazione:** A. *Perché:* è il più semplice da controllare e protegge dalle spese che crescono senza che nessuno decida. La cifra la scrive il titolare, fuori dal repository se preferisce. **Si torna indietro?** Sì. **Se non risponde:** la soglia resta provvisoria e nessuna spesa nuova parte.

## SD-17 · La prop firm nei piani

**Decisa il 16/12: opzione C** (scelta del titolare sulla scheda in chat): la questione si riprende al primo verdetto favorevole; vale D-30 così com'è.

Fonte: D-30 (sfida solo dopo più strategie testate; arresto «quando la probabilità non è a nostro favore», da tradurre in numeri); D-14 (niente denaro reale senza autorizzazione); piano B e piano C §14. La quota d'iscrizione a una sfida è denaro reale.

| Opzione | Conseguenze |
|---|---|
| A. Sfida solo dopo due strategie confermate sul futuro; arresto in numeri: si parte se la probabilità stimata di superarla è sopra il 50%, ci si ferma se scende sotto | Non prima del 2029; ogni tentativo è una decisione separata su D-14 |
| B. Sfida dopo una sola strategia confermata | Prima, ma contro la lettura di «più strategie» di D-30 |
| C. Rinviare la questione al primo verdetto favorevole | Nessun impegno ora |

**Raccomandazione:** A. *Perché:* è la lettura più fedele di D-30 e mette un numero all'arresto. **Si torna indietro?** Sì. **Se non risponde:** C.

## PRO-02 · Proposta: collegare i criteri di ripensamento ai piani B e C (`governance/CRITERI-DI-RIPENSAMENTO-BOZZA.md`)

Oggi D-61 ha deciso solo le righe 6 e 7 dei criteri; le righe 1–5 e 8 sono in bozza con i pareri di DGS-25. Proposta: (1) approvare le righe 1, 2, 5 e 8 con i pareri di DGS-25, perché le soglie SP-1, SP-4 e SP-5 si appoggiano a loro; (2) aggiungere alla tabella una colonna «se il rimedio non basta», che rimanda alla soglia di passaggio del piano B o del piano C; (3) definire «pronta» per la riga 7 come proposto da Claude nella bozza e contare come esito anche uno screening negativo. **Perché:** senza le righe approvate, i segnali dei piani poggiano su regole in bozza. **Se non risponde:** la Regia tratta le righe in bozza come indicazioni, e SP-1, SP-4 e SP-5 restano proposte.

## PRO-01 · Proposta: chi riscrive lo stato del progetto (`STANDARD.md` §11 punto 1)

Testo attuale: «si riscrive per intero a fine sessione». Proposta: «si riscrive per intero dalla Regia, alla fine di ogni sua sessione; le altre sessioni scrivono il loro stato nella richiesta di unione». **Perché:** con più sessioni in parallelo, una pagina riscritta da tutte è una pagina che si contraddice. **Se non risponde:** la Regia applica già questa lettura senza cambiare `STANDARD.md`.
