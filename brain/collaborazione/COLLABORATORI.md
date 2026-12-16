# Lavorare sul Trading Brain con la propria IA

Guida per chi entra nel progetto insieme al titolare, con il proprio assistente di intelligenza artificiale (Claude Code, Codex, Cursor, Gemini CLI o simili). Scritta il 16/12/2026.

Le istruzioni per l'IA sono in [`AGENTS.md`](../../AGENTS.md), nella radice del repository: la tua IA le legge da sola all'avvio (Claude Code le legge tramite `CLAUDE.md`). Questa pagina è per te. Chi fa che cosa: [`LINE-UP.md`](LINE-UP.md); come ci si coordina: [`COORDINAMENTO.md`](COORDINAMENTO.md).

## 1. In due righe

Il progetto cerca strategie di trading con un metodo che impedisce di ingannarsi: le idee si scrivono e si sigillano **prima** di vedere i dati, e una parte della storia dei mercati (la riserva) resta non vista finché una strategia non è pronta per il giudizio finale. Il codice si può migliorare quanto si vuole; le regole del metodo no, perché basta una scorciatoia per rendere inutili mesi di lavoro.

## 2. Il primo giorno

1. **Accetta l'invito** sul repository GitHub (arriva per mail o in github.com/notifications).
2. **Clona il repository** e spostati sul ramo vivo:
   ```
   git clone https://github.com/<account-titolare>/trading-brain-core.git
   cd trading-brain-core
   git checkout feat/esecutore-h002
   ```
3. **Avvia la tua IA nella cartella** e come primo messaggio scrivile:
   > Leggi AGENTS.md e i file che indica, in quell'ordine. Poi riassumimi in 10 righe che cosa fa il progetto, dove siamo e che cosa non dobbiamo mai fare. Non modificare nulla.
4. **Controlla il riassunto.** Se la tua IA non nomina il divieto di scaricare dati storici e di provare strategie, rileggete insieme `AGENTS.md` §3.
5. **Scegli un primo lavoro piccolo** (vedi §3) e avvisa il titolare.

## 3. Da dove cominciare

Lavori utili e a basso rischio, per prendere confidenza:
- spiegare in parole semplici le sigle che il titolare non conosce, nel glossario (`brain/glossario/GLOSSARIO.md`);
- rileggere un documento e segnalare punti poco chiari o contraddizioni;
- far girare i test (`python3 -s -B .github/scripts/esegui_test.py`) e segnalare quelli che falliscono;
- leggere il registro dei difetti (`brain/laboratorio/REGISTRO-DIFETTI.md`) e proporre una correzione per un difetto aperto.

Per il codice vale il ciclo completo del progetto: prima un test che fallisce, poi il codice, le suite verdi su Python 3.13 e 3.9, i mutanti, una ricevuta con i log. Non è burocrazia: è quello che permette al titolare e ai revisori di fidarsi di un risultato senza rifarlo.

## 4. Come arriva una modifica

```
tuo ramo  collab/<tuo-account>/<argomento>
   │  richiesta di unione in bozza (= «ci sto lavorando io»)
   ▼
richiesta pronta per la revisione
   │  controllo di una sessione Claude del titolare contro le regole
   │  (per il codice del giudice anche Gemini e il direttore della sicurezza)
   ▼
il titolare approva e unisce in  feat/esecutore-h002
```

- La **bacheca** di chi fa cosa è la lista delle richieste di unione aperte. Apri la tua in bozza appena inizi.
- La voce del registro delle modifiche la scrivi nella descrizione della richiesta, con il numero `v2.NN`: dopo l'unione la Regia la copia nel registro con il numero vero. Il file del registro non lo tocchi.
- I compiti da prendere sono le issue aperte su GitHub (codice `CT-n`): assegnarsene una vuol dire prenotarla.
- Domande e disaccordi vanno nei commenti della richiesta di unione: restano scritti e il titolare li porta alle sue sessioni.

**Che cosa controlla la sessione Claude del titolare su ogni richiesta di unione:**
1. nessun file di dati di mercato, nessun segreto, nessun dato personale;
2. nessuna modifica a riserva, sigilli, registri delle prove, regole vigenti, archivi e materiali dei revisori (`AGENTS.md` §3);
3. per il codice: test, suite verdi sulle due versioni di Python, mutanti e ricevuta;
4. voce del registro delle modifiche nella descrizione, scritta in italiano, senza nomi propri; il file del registro non toccato;
5. nessuna affermazione «verificato» senza la prova.

## 5. Chi c'è nel progetto

| Chi | Ruolo | Come lo raggiungi |
|---|---|---|
| Il titolare | Decide, approva, unisce | Direttamente |
| La Regia (sessione Claude del titolare) | Coordina, tiene i documenti di governo, controlla le richieste di unione | Tramite il titolare o nei commenti delle richieste |
| L'Officina (sessione Claude del titolare) | Costruisce le macchine | Tramite il titolare o nei commenti delle richieste |
| Gemini | Revisore indipendente, consegna sui rami `rev/gemini-*` | Solo tramite il titolare |
| Il direttore generale della sicurezza (DGS, ChatGPT) | Revisione di metodo e statistica, non vede il repository | Solo tramite il titolare: i messaggi sono numerati e preparati dalla Regia |
| Tu e la tua IA | Collaboratore | Rami `collab/…` e richieste di unione |

## 6. Le prove in demo

Il titolare tiene un **registro unico delle prove in demo**: ogni idea si registra **prima** di provarla, anche quelle che poi falliscono, altrimenti si finisce per ricordare solo le vincenti e i conti non tornano più. Se vuoi provare qualcosa in demo, mandalo prima al titolare; finché non è nel registro non si parte. Le prove sui dati storici, invece, non si fanno mai per conto proprio.

## 7. Cose che sembrano innocue e non lo sono

- **Scaricare «solo un po'» di storico per vedere se funziona.** Rischia di consumare la riserva, che basta per poche verifiche in tutto il progetto.
- **Provare una variante «al volo» su TradingView.** Conta come una prova non registrata.
- **Chiedere alla tua IA un parere su come è andato l'oro negli ultimi anni.** Le IA lo ricordano dall'addestramento: per proporre idee, ragionate sul perché un vantaggio dovrebbe esistere, non su che cosa è successo ai prezzi.
- **Sistemare un file archiviato** (una ricevuta, un rapporto di Gemini o del direttore della sicurezza). Le impronte non tornerebbero più.

## 8. Per il titolare: come si dà e si toglie l'accesso

- **Dare l'accesso:** su GitHub, nel repository, Settings → Collaborators → Add people, con l'account GitHub dell'amico.
- **Proteggere i rami:** Settings → Rules → Rulesets → New branch ruleset. Su `main`: richiesta di unione obbligatoria con 1 approvazione, niente push forzati, niente cancellazioni. Su `feat/esecutore-h002`: niente push forzati, niente cancellazioni e, perché sul ramo vivo arrivino solo unioni approvate (`AGENTS.md` §4), richiesta di unione obbligatoria con 1 approvazione; l'Officina, che oggi vi lavora direttamente, passerà da richieste di unione o sarà esentata da te in modo esplicito. Con un tag ruleset: `sigillo-*` e `riserva-*` non si creano, spostano o cancellano senza di te (D-49).
- **Togliere l'accesso:** Settings → Collaborators → Remove. Ciò che è già stato clonato resta sul suo computer: il repository non deve mai contenere niente che non potresti lasciargli.
- **I limiti di GitHub:** su un repository personale un collaboratore ha sempre il permesso di scrittura su tutti i rami; le regole di protezione sui repository **privati** richiedono GitHub Pro (DA-39). Su un repository **pubblico** sono gratuite.
