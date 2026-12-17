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

## PRO-01 · Proposta: chi riscrive lo stato del progetto (`STANDARD.md` §11 punto 1)

Testo attuale: «si riscrive per intero a fine sessione». Proposta: «si riscrive per intero dalla Regia, alla fine di ogni sua sessione; le altre sessioni scrivono il loro stato nella richiesta di unione». **Perché:** con più sessioni in parallelo, una pagina riscritta da tutte è una pagina che si contraddice. **Se non risponde:** la Regia applica già questa lettura senza cambiare `STANDARD.md`.
