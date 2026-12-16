# Piano B e piano C · 16/12/2026 · PROPOSTA della Regia

**Richiesta del titolare (16/12/2026, testo integrale):** «ok. adesso sempre seguendo il lavoro che hai fatto e il prompt di prima voglio che crei un piano b e un piano c. questo qualora la macchina non fosse funzionante abbastanza oppure per qualsiasi problema non risolvibile.»

**Che cos'è.** Due percorsi di ripiego, scritti **prima** dei risultati, con i segnali che li fanno scattare. Servono a non decidere a caldo, dopo una delusione, che cosa fare del progetto: è lo stesso principio del sigillo applicato al progetto intero.

**Che cosa non è.** Non decide nulla e non cambia nessuna regola: i segnali diventano validi solo con l'approvazione del titolare, poi li giudica il DGS (come per `governance/CRITERI-DI-RIPENSAMENTO-BOZZA.md`). Non tocca codice, dati di mercato, riserva o sigilli (mandato della Regia, §2).

**Etichette:** [VERIFICATO: fonte] fatto controllato nel documento citato; [CALCOLATO] numero ripreso da un calcolo già fatto, con la fonte; [DEDOTTO] ragionamento; [PROPOSTA] scelta della Regia da approvare; [DA REGISTRARE] fatto detto dal titolare e non ancora in `DECISIONI.md`.

---

## 0 · In una pagina

- **Piano A (oggi).** La macchina giudica una strategia alla volta sull'oro: scheda sigillata, screening sullo sviluppo, una verifica sulla riserva, poi la prova sul futuro in demo. È il piano in vigore e resta il primo.
- **Piano B · «Stesso giudice, più informazione».** Scatta se la macchina **funziona ma non basta**: nessuna candidata raggiunge la potenza richiesta, o la prova sul futuro chiederebbe anni. Si anticipa la fabbrica: la stessa idea su un paniere di mercati poco legati, idee meno disperse, prova sul futuro a 24 mesi decisa prima. Nessuna regola cambia; servono decisioni nuove.
- **Piano C · «Salvare il metodo».** Scatta se la macchina **non si riesce a far funzionare**, o se il piano B fallisce, o per un problema che non si può risolvere (incidente d'integrità, costi, perdita di uno strumento essenziale). Si congela tutto con le ricevute, si tiene il metodo e si sostituisce solo il pezzo che non regge; il valore presentabile diventa il metodo stesso.
- **Che cosa non fa mai scattare un piano:** un'idea bocciata, un giro contato non pulito, un verdetto sfavorevole in demo. Sono la macchina che funziona.
- **Che cosa nessun piano fa mai:** denaro reale (D-14), apertura della riserva per «salvare» il progetto, soglie abbassate (D-31, D-42), scadenze allungate dopo aver visto i dati (D-69), ricerca a tentativi sui dati (D-67).
- **Un'azione per il titolare:** approvare i segnali del §2 e del §3 (risposte pronte in fondo). Finché non li approva, valgono come bozza.

---

## 1 · Il punto di partenza: perché servono

[VERIFICATO: `governance/STATO-PROGETTO.md`, 16/12] Nessuna idea ha superato lo screening; la riserva non è mai stata letta; la macchina ha 0 giri contati puliti su 2 richiesti (D-56), con un tetto di 4 giri.

[CALCOLATO: `piano/BANCO-PROVA-FUTURO-PROPOSTA.md` §3.1, approssimazione normale] Per avere il 50% di probabilità di confermare sul futuro una strategia vera da +0,25 R servono circa **1.537 trade**. Con la prima candidata (I-03, circa 19 trade al mese sul solo oro) sono **circa 81 mesi**. In 12 mesi la probabilità è dell'11%.

[VERIFICATO: `vetrina/dati/numeri.js`, ramo `vetrina/identita`] La potenza della verifica sulla riserva per I-03 è stimata al **32%**, contro il 50% richiesto da D-36: oggi I-03 non è ammissibile.

[DEDOTTO] Quindi il rischio principale non è che la macchina «sbagli», ma che **funzioni e non riesca a dire niente in tempo utile**. Il secondo rischio è che non si stabilizzi (soglia 1 dei criteri di ripensamento). Il piano B risponde al primo, il piano C al secondo e a tutto ciò che non si può aggiustare.

**Come convivono con il principio del titolare** («non va semplificato, va aggiustato», D-61): nessuno dei due piani toglie controlli. Il B cambia il terreno su cui si prova; il C sostituisce un pezzo che non si riesce ad aggiustare, tenendo tutti gli altri.

---

## 2 · Piano B · Stesso giudice, più informazione

### 2.1 Quando scatta [PROPOSTA, DECIDE IL TITOLARE]
Basta uno di questi segnali:

| # | Segnale | Fonte della soglia |
|---|---|---|
| B-a | Le prime tre idee nell'ordine D-68 (I-03, I-04, I-02), con la procedura di potenza congelata, restano tutte sotto il 50% di potenza | Criteri di ripensamento, riga 2; D-36 |
| B-b | Nessuna scheda H-003 pronta al 05/01/2027 | D-61, riga 7 |
| B-c | Fissate le regole della prova sul futuro (D-69 punto 2), nessuna candidata arriva al 50% di probabilità di conferma entro la scadenza scelta | `BANCO-PROVA-FUTURO-PROPOSTA.md` §3 |

Il piano B **non ferma** il piano A: I-03 continua in osservazione (sotto).

### 2.2 Che cosa si fa, in ordine
1. **I-03 in osservazione** (via V7 del banco di prova). Appena la macchina è certificata, la candidata corre sul futuro con i dati registrati ogni giorno, senza nessuna promozione possibile. Costo basso, nessuna regola toccata, ed è ciò che il DGS ha già proposto (DGS-33).
2. **Scelta delle idee secondo potenza** (vie V2 e V3). Il catalogo privilegia idee con dispersione più bassa e vantaggio plausibile ben sopra +0,25 R. La soglia di +0,25 R resta l'effetto minimo pianificato (D-42).
3. **Paniere di mercati poco legati** (via V1). La stessa idea su più mercati, giudicata come un'unica ipotesi di portafoglio. [CALCOLATO: `BANCO-PROVA-FUTURO-PROPOSTA.md` §3.1, analisi v2.79] Per il 50% in 24 mesi bastano circa **3,4 mercati effettivi**; in 12 mesi ne servono circa 6,8. Richiede la fase 3 della visione (motore generico) **prima** del codice di esecuzione in demo, e il secondo mercato scelto per famiglie di correlazione (DA-27).
4. **Scadenza a 24 mesi, decisa prima del via** (via V5), eventualmente con letture ogni 3 mesi validate. [DA REGISTRARE] Il 14/12 il titolare ha portato l'orizzonte del progetto a un anno dall'inizio della demo: se resta un anno, il paniere deve avere circa 7 mercati effettivi, e il piano B diventa molto più costoso.
5. **Demo con ordini solo per le migliori del paniere**, per misurare la fedeltà dell'esecuzione; il verdetto si calcola sulla prova simulata (proposta (a) del banco di prova, §3.4).

### 2.3 Che cosa resta uguale
Metro D-31, screening D-36, registro unico delle prove (N) su tutti i mercati, sigillo prima dei dati, riserva chiusa fino al giudizio, solo demo. Un'idea provata su dieci mercati conta come dieci tentativi (DA-28).

### 2.4 Che cosa costa
- **Tempo dell'Officina:** il motore generico è un modulo nuovo con 2 giri di revisione propri (come D-34). [DEDOTTO] Settimane, non giorni.
- **Dati:** storico e costi per ogni mercato, con licenze verificate (DA-15).
- **Tempo:** la prova sul futuro resta lunga (12–24 mesi); il vantaggio è il parallelismo, non la velocità.

### 2.5 Decisioni che servono al titolare
1. Unità di misura del paniere (R di portafoglio) e come si conta N sui mercati legati.
2. Riserva per mercato o condivisa (visione, §7 punto 2).
3. Scadenza della prova sul futuro: 12 o 24 mesi, decisa prima.
4. Ordine dei mercati (DA-27).

### 2.6 Quando il piano B si chiude [PROPOSTA, DECIDE IL TITOLARE]
- **Riuscito:** una candidata del paniere è ammissibile (potenza ≥ 50% entro la scadenza) ed entra nella prova confermativa sul futuro. Si torna al flusso del piano A, allargato.
- **Fallito, si passa al piano C:** il motore generico supera il tetto di 4 giri senza 2 puliti (stessa regola di D-56), **oppure** entro 6 mesi dall'avvio del piano B nessuna candidata del paniere è ammissibile.

---

## 3 · Piano C · Salvare il metodo

### 3.1 Quando scatta [PROPOSTA, DECIDE IL TITOLARE]
Basta uno di questi segnali:

| # | Segnale | Fonte della soglia |
|---|---|---|
| C-a | La macchina arriva al tetto di 4 giri senza 2 puliti, e l'intervento sulla causa comune non porta a un giro pulito entro il ciclo successivo autorizzato | D-56; criteri, riga 1 e parere DGS-25 |
| C-b | Il piano B si chiude come fallito (§2.6) | Questo documento |
| C-c | Un incidente d'integrità che non si può recuperare: riserva vista o contaminata, registri delle prove persi o alterati senza ricostruzione | Criteri, riga 8 e parere DGS-25 |
| C-d | Spesa mensile oltre il tetto per 3 mesi di fila senza nessuna prova conclusa | Criteri, riga 9 (soglia provvisoria) |
| C-e | Uno strumento essenziale sparisce e non ha sostituto entro 2 mesi (tabella del §4) | Questo documento |

### 3.2 Che cosa si fa, in ordine
1. **Fermo e congelamento.** Si ferma il perimetro coinvolto (non tutto: regola comune di ripartenza proposta dal DGS). L'ultimo stato pulito riceve un'etichetta, con ricevute, registro dei difetti e lezioni. Non si cancella niente: ciò che è superato va in archivio con «superato da».
2. **Diagnosi scritta da chi non ha costruito** (DGS o Gemini): che cosa non regge, perché, se è un pezzo o il disegno.
3. **Si tiene il metodo, si sostituisce solo il pezzo che non regge** [DECIDE IL TITOLARE]. [VERIFICATO: `piano/VISIONE-FABBRICA-MULTIMERCATO.md` §1 e §5] Metro del verdetto, registro della riserva e registro delle prove sono già neutri rispetto al mercato; il pezzo scritto su misura è il simulatore. Se è lui a non reggere, due strade:
   - **C3-1:** un motore di simulazione già esistente e diffuso, a sorgente aperta, collegato al metro con un'interfaccia coperta da test. Va scelto con criteri scritti prima (licenza, verificabilità dei costi, nessun dato incluso) e passa i suoi giri di revisione.
   - **C3-2:** strategie scelte apposta per essere semplici da simulare, con una sola regola d'ingresso e uscite fisse, così che il simulatore su misura resti piccolo e verificabile.
4. **Prova sul futuro senza la macchina completa.** Una strategia sigillata può essere seguita in demo con il Guardian come registro e disciplina, perché il DGS l'ha giudicato «applicabile ora» per la raccolta e la pratica (`collaborazione/da-chatgpt/DGS-20261115-01-insediamento.md` §6). [DEDOTTO] Questi dati non danno un verdetto economico: servono a non fermare il progetto e a misurare l'esecuzione. Contano nel registro delle prove in demo del titolare.
5. **Il metodo diventa il risultato presentabile.** La vetrina dice già che oggi il valore è il metodo, non un rendimento. Nel piano C il dossier si ripresenta come **metodo di validazione e governo della ricerca con le IA**: preregistrazione e sigillo, registro unico delle prove, sabotaggi controllati del codice, ricevute, registro degli errori, revisioni a freddo. [DEDOTTO] È ciò che un'azienda finanziaria riconosce nel rischio di modello (SR 11-7: non è ancora in `bibliografia/BIBLIOGRAFIA.md`, va proposta come voce nuova prima di citarla nella vetrina), e resta vero anche se nessuna strategia è passata. Un esito sfavorevole ben documentato è un risultato, non un fallimento da nascondere.

### 3.3 Che cosa il piano C non è
Non è la chiusura del progetto e non è una scorciatoia: nessuna soglia si abbassa, la riserva resta chiusa, il denaro reale resta escluso. Se dopo la diagnosi il pezzo si può aggiustare, si aggiusta e si torna al piano A o B.

### 3.4 Quando il piano C si chiude
- **Ripartenza:** il pezzo sostituito supera i suoi 2 giri puliti; si torna al piano A (o B, se i suoi segnali erano già scattati).
- **Pausa:** se nemmeno la sostituzione regge, il titolare decide se mettere in pausa la ricerca di strategie e tenere vivi solo metodo, vetrina e formazione. Lo decide lui, con il parere del DGS.

---

## 4 · Problemi esterni che non si possono risolvere da dentro

[PROPOSTA] Per ognuno: che cosa si fa subito, e quando diventa segnale C-e (2 mesi senza sostituto).

| Problema | Effetto | Che cosa si fa subito |
|---|---|---|
| La fonte dei dati storici chiude o vieta lo scaricamento | Flusso quotidiano fermo | Seconda fonte (il broker della demo, banco di prova M-09 e M-49); i periodi senza provenienza dimostrata si escludono (criteri, riga 4) |
| Il broker o la piattaforma della demo non sono più disponibili | Niente ordini in demo | Verdetto sulla prova simulata, che non dipende dal broker; si sceglie un'altra demo con una decisione. [DA REGISTRARE] Il 15/12 il titolare ha indicato un cambio di broker e di piattaforma; nel repository vale ancora D-70 |
| Claude Code non è più disponibile o costa troppo | Officina e Regia ferme | Tutto è nel repository: `AGENTS.md`, `PROMPT-RIPRESA.md` e le ricevute permettono a un'altra IA di riprendere con le stesse regole. Il flusso quotidiano non dipende da nessuna chat (banco di prova, M-46) |
| ChatGPT (DGS) o Gemini non sono disponibili | Revisioni ferme | L'altro revisore prende il compito; chi produce non giudica il proprio lavoro, quindi la revisione si rinvia, non si salta |
| Il computer di casa si guasta | Giorni persi, registri a rischio | Copie fuori sede e ancora su GitHub (banco di prova, M-40 e M-43); decisione su dove gira la prova quotidiana (DA-33) |
| GitHub non è più utilizzabile | Bacheca e CI ferme | Copia completa del repository fuori da GitHub; la storia delle impronte è nei file, non solo sulla piattaforma |
| Il titolare non ha più tempo (oltre 2 ore a settimana per 3 settimane) | Il progetto rallenta | Criteri, riga 6: più lavoro preparato, richieste raggruppate; se non basta, piano C con pausa della ricerca |
| I collaboratori escono | Corsie scoperte | Line-up rivista dalla Regia; nessun lavoro dipende da una sola persona esterna |

---

## 5 · Che cosa cambia nella vetrina

[PROPOSTA] Una pagina «Se il piano non riesce» nel dossier e una risposta nelle domande scomode: i segnali scritti prima e i due piani. [DEDOTTO] Per un risk manager è un punto di forza: mostra che il progetto sa già come si comporterà se le cose vanno male. Si aggiunge solo dopo l'approvazione dei segnali, con il ramo della vetrina.

---

## 6 · Risposte pronte per il titolare

Da incollare in chat come risposta. La prima non decide nulla.

```
Ho letto il piano B e il piano C. Per ora tienili come bozza, li rileggo con calma.
```

```
[DECISIONE] Approvo i segnali di passaggio al piano B (§2.1, §2.6) e al piano C (§3.1, §3.4) così come sono scritti, prima di qualsiasi risultato. Prepara il messaggio per il parere del DGS.
```

```
[DECISIONE] Approvo i piani, ma con l'orizzonte della prova sul futuro a 24 mesi e non a 12: registralo prima del via.
```
