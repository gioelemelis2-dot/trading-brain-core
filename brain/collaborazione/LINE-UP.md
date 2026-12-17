# Line-up: chi fa che cosa, e dove scrive

**Documento vivo** · aggiornato il 16/12/2026 · custode: la Regia. Lo richiamano [`AGENTS.md`](../../AGENTS.md) e [`COLLABORATORI.md`](COLLABORATORI.md). Come ci si coordina sta in [`COORDINAMENTO.md`](COORDINAMENTO.md); le regole che non si toccano in `AGENTS.md` §3.

Qui si dice **chi** lavora sul progetto, **in quale corsia** e **in quali file scrive**. Una persona o una IA che entra trova qui il suo posto; chi cambia corsia lo fa prendendo un compito (`COORDINAMENTO.md` §4).

## Oggi (16/12/2026)

- **Officina:** campagna dei sabotaggi controllati (mutanti) sul nuovo candidato della macchina che giudica (richiesta 12, compito CT-11).
- **Regia:** vetrina «candidata», unita il 17/12; messaggi 34 e 35 al DGS pronti; piani B e C proposti.
- **Titolare:** incollare i messaggi 34 e 35 al DGS; decidere le schede SD-12…SD-17; passare a privato con GitHub Pro e attivare le protezioni (CT-8). Le richieste 1, 2, 3, 4, 5 e 15 sono unite. I collaboratori non sono ancora entrati.

Chi lavora a che cosa, giorno per giorno, si legge nelle richieste di unione aperte.

## 1. I ruoli

| Chi | Ruolo | Fa | Non fa | Scrive in | Strumento e modello |
|---|---|---|---|---|---|
| **Titolare** | Decide e approva | Decide il merito: priorità, rischio, obiettivi, gusto. Approva e unisce ogni richiesta di unione. Tiene il conto demo e il registro unico delle prove in demo. È l'unico canale verso il DGS e Gemini. La sera fissa le priorità del giorno dopo | Non valuta le scelte tecniche: le riceve già prese, con una riga di motivazione | Approvazioni su GitHub; il suo registro delle prove in demo | — |
| **Collaboratore A** | Competenza finanziaria (mercati e investimenti) | Idee di strategia solo scritte, con il razionale economico; controllo della credibilità finanziaria della vetrina; Formazione e macro, se riattivate; difetti segnalati con prova | Non scarica dati, non prova strategie, non tocca riserva, sigilli e regole | Rami `collab/<account>/…` | La sua IA, che segue `AGENTS.md` |
| **Collaboratore B** | Da definire con la scheda competenze | Corsia scelta dopo la scheda (per esempio glossario e documenti, test, vetrina se ha competenze grafiche o tecniche) | Come A | Come A | Come A |
| **Regia** (sessione Claude Code del titolare) | Coordinamento e custodia | Line-up e bacheca; piano della sera; controllo delle richieste di unione con la lista di `COLLABORATORI.md` §4; registri di governo e numerazione v2.xx; messaggi numerati per il DGS e Gemini; direzione della vetrina e sala macchine | Non tocca il codice, non costruisce macchine, non guarda lo storico né il sigillo | `governance/`, `piano/`, `glossario/`, `collaborazione/` (mai in `da-gemini/`; negli archivi aggiunge, non modifica), i README, `AGENTS.md`, `CLAUDE.md`, `CONTINUITA.md`, `PROMPT-RIPRESA.md`, `vetrina/` | Claude Code; Opus per le scelte, Sonnet per i lavori meccanici |
| **Officina** (sessione Claude Code del titolare) | Costruisce le macchine | Cantieri 4 e 5 con il ciclo completo (test rossi, codice, suite su 3.13 e 3.9, mutanti, ricevuta); custode del registro dei difetti | Non riscrive lo stato del progetto né numera il registro delle modifiche: consegna la sua voce alla Regia nella richiesta di unione | `laboratorio/`, `dati/`, `guardian/`; riserva e sigilli solo con l'autorizzazione del titolare | Claude Code; Opus per codice e verifiche, Sonnet per log e comandi |
| **Vetrina** (sotto-agenti della Regia, o una seconda sessione se il titolare la apre) | Studio grafico | Produce i materiali della vetrina sul brief del mandato (§9) | Scrive solo nella cartella della vetrina | `vetrina/` | Opus per concetto e diagrammi, Sonnet per impaginazione ed esportazione |
| **Gemini** | Revisore indipendente | Revisioni su mandato numerato; consegne nei rami `rev/gemini-*` | Non modifica il codice del progetto; non esegue ciò che revisiona | `collaborazione/da-gemini/` | Il modello più capace |
| **DGS** (ChatGPT del titolare, «direttore generale della sicurezza») | Metodo e statistica | Pareri sui messaggi numerati; prima di presentare, controlla le affermazioni di metodo della vetrina | Non vede il repository; non genera idee di strategia | — (i suoi testi li aggiunge la Regia in `collaborazione/da-chatgpt/`, senza modificarli) | Ragionamento esteso |
| **Claude in chat** | Guida del titolare | Lo guida un'azione per volta; prepara testi e prompt; rilegge | Non scrive nel repository né nei registri, nemmeno se il titolare lo chiede: rifiuta e glielo ricorda | — | — |
| **IA dei collaboratori** | Assistenti di A e B | Lavorano come prescrive `AGENTS.md` | Non fanno il DGS né il revisore del lavoro che hanno prodotto | Rami `collab/…` | A scelta del collaboratore |

**Correzioni rispetto ai documenti di prima** (una riga di motivazione ciascuna):
- Gemini consegna nei rami `rev/gemini-*`, non `gemini/<argomento>` come diceva `PROTOCOLLO-OPERATIVO.md` §3: i 26 rami di consegna esistenti si chiamano tutti `rev/…`.
- «Claude» del README («costruisce Macchina e Demo e tiene Governo e Ingresso») si divide in due ruoli, Officina e Regia: due sessioni in parallelo sugli stessi file caldi si scontravano nella coda del registro delle modifiche.
- Il DGS si chiama «direttore generale della sicurezza» (`AGENTS.md` §7); `COLLABORATORI.md` scriveva «direttore della sicurezza»: è la stessa figura.

**Principi.**
1. Chi produce non giudica il proprio lavoro.
2. Un file, uno scrittore alla volta. Un registro, un custode. Una numerazione, un'autorità: la Regia.
3. Corsie, non compartimenti stagni: si cambia corsia prendendo un compito; il custode garantisce la coerenza, non possiede le persone.
4. Il ruolo appartiene alla conversazione, non al prodotto: la ChatGPT di un collaboratore non è il DGS.
5. Niente canali nascosti: ciò che conta sta in una richiesta di unione, in un commento o in un file.

## 2. Le corsie

Le corsie sono i cantieri del [`README`](../README.md), più la Vetrina.

| Corsia (cantiere) | Custode | Chi ci lavora | Consultati | Decide |
|---|---|---|---|---|
| 0 · Ingresso | Regia | Regia | — | Titolare |
| 1 · Governo | Regia | Regia; il titolare detta le decisioni | DGS sul metodo | Titolare |
| 2 · Formazione (ferma fino al primo verdetto, scelta del 16/12) | Regia | Collaboratori e loro IA, se il titolare la riattiva | Gemini | Titolare |
| 3 · Ricerca | Regia, per la coerenza del catalogo | Claude propone le idee (D-67); i collaboratori propongono idee solo scritte | DGS, Gemini | Titolare |
| 4 · Macchina | Officina | Officina; i collaboratori solo con il ciclo completo | Gemini, DGS | Titolare |
| 5 · Demo e Guardian | Officina | Officina per il codice; il titolare per il conto demo e il registro delle prove in demo | DGS | Titolare |
| 6 · Revisioni | Regia (numera e prepara i messaggi) | Gemini, DGS | — | Titolare |
| 7 · Vetrina | Regia | Vetrina; collaboratore B se ha le competenze; collaboratore A per la credibilità finanziaria | DGS sulle affermazioni di metodo | Titolare |
| Valutazione del progetto dei collaboratori | Regia | Collaboratori A e B, che lo presentano | DGS sui rischi di metodo | Titolare |

## 3. Mappa delle scritture

Ogni cartella ha un custode: è chi garantisce la coerenza dei file, non l'unico che può proporre modifiche. Chi non è custode propone in una richiesta di unione e avvisa il custode nella descrizione.

| Dove | Custode | Chi altro scrive | Note |
|---|---|---|---|
| Radice: `AGENTS.md`, `CLAUDE.md`, `README.md` | Regia | — | Regole per le IA e porta d'ingresso |
| `.github/pull_request_template.md` | Regia | — | Modello delle richieste di unione |
| `.github/workflows/`, `.github/scripts/` | Officina | — | Codice: ciclo completo e decisione del titolare (per esempio D-72) |
| `brain/README.md`, `CONTINUITA.md`, `PROMPT-RIPRESA.md`, `ARCHIVIO.md` | Regia | — | Ingresso |
| `brain/governance/` | Regia | Il titolare detta le decisioni | `DECISIONI.md` e `STANDARD.md` sono regole vigenti: si cambiano solo con una riga D-nn |
| `brain/piano/` | Regia | Officina per i piani tecnici della sua corsia, in una richiesta | `REGOLE-V2-GIRO1.md` è una regola vigente citata dal codice |
| `brain/glossario/`, `bibliografia/` | Regia | Collaboratori, in una richiesta | Una sola legenda delle sigle (`glossario/`) |
| `brain/originale/`, `audit/`, `mappa/`, `architettura/`, `moduli/`, `strumenti/` | Regia | Collaboratori, se la Formazione si riattiva | `originale/` non si modifica mai |
| `brain/laboratorio/ipotesi/` | Regia (coerenza del catalogo) | Claude per le idee (D-67); collaboratori solo come proposte scritte | Nessuna idea provata su dati |
| `brain/laboratorio/` (il resto), `brain/dati/` | Officina | Collaboratori con il ciclo completo | `ricevute/` non si modifica mai; riserva, sigilli e registri delle prove solo con l'autorizzazione del titolare |
| `brain/laboratorio/REGISTRO-DIFETTI.md` | Officina | Gli altri propongono righe con prova nelle loro richieste | — |
| `brain/guardian/` | Officina | — | `guardian/regole/` è una regola vigente |
| `brain/collaborazione/` (documenti vivi e `da-claude/`) | Regia | — | — |
| `brain/collaborazione/da-gemini/` | Gemini | — | La Regia non scrive mai qui (D-11) |
| `brain/collaborazione/da-chatgpt/`, `da-revisori-esterni/` | Regia, solo per aggiungere | — | Testi aggiunti senza modifiche |
| `brain/archivio/` | Regia, solo per aggiungere | — | Copie integrali, mai modificate |
| `brain/vetrina/` | Regia | Vetrina; collaboratori A e B su compito | Solo testi, HTML, CSS, SVG; nessun dato di mercato |

## 4. File caldi

Sono i file che toccano in molti. Per ognuno vale una regola sola.

| File | Regola |
|---|---|
| `brain/governance/STATO-PROGETTO.md` | Lo riscrive **solo la Regia**, a fine della sua sessione. Le altre sessioni scrivono il loro stato nella descrizione della richiesta di unione, alla voce «Stato», e la Regia lo integra |
| `brain/governance/REGISTRO-MODIFICHE.md` | Lo scrive **solo la Regia**. Ogni richiesta porta la sua voce nella descrizione, con `v2.NN`; la Regia la copia in coda con il numero vero dopo l'unione. *Motivazione:* la coda era l'unico punto in cui le richieste parallele si scontravano; con un solo scrittore non si scontrano più e la numerazione ha una sola autorità |
| `brain/README.md`, `AGENTS.md`, `COLLABORATORI.md`, `CONTINUITA.md`, `PROMPT-RIPRESA.md` | Solo la Regia |
| `brain/laboratorio/REGISTRO-DIFETTI.md` | Custode l'Officina; gli altri propongono righe con prova |
| `brain/laboratorio/ipotesi/CATALOGO-IDEE-D67.md` | Righe nuove solo come proposta in una richiesta, mai provate su dati |

**Una differenza ancora aperta.** `STANDARD.md` §11 punto 1 dice che lo stato «si riscrive per intero a fine sessione» senza dire da chi. Finché il titolare non decide la proposta PRO-01 delle [schede di decisione](../governance/SCHEDE-DECISIONE-REGIA.md), la Regia lo legge così: lo riscrive la Regia alla fine di ogni sua sessione, integrando lo stato dichiarato dalle altre nelle loro richieste.
