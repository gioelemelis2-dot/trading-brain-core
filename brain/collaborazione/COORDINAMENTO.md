# Coordinamento: come si lavora su più fronti senza pestarsi i piedi

**Documento vivo** · aggiornato il 16/12/2026 · custode: la Regia. Chi fa che cosa e dove scrive: [`LINE-UP.md`](LINE-UP.md). Regole che non si toccano: [`AGENTS.md`](../../AGENTS.md) §3.

Questo è l'unico documento con le regole di coordinamento. `LOCK.md` e le parti di coordinamento di `PROTOCOLLO-OPERATIVO.md` sono superati da qui (vedi [`ARCHIVIO.md`](../ARCHIVIO.md)); il ciclo di revisione con Gemini e i criteri di qualità Q1–Q8 restano in `PROTOCOLLO-OPERATIVO.md` §5–§6.

## 1. Il compito

Ogni lavoro è un **compito** con:
- **codice:** `CT-n`, dove n è il numero della issue su GitHub (per esempio CT-12); i compiti del mandato della Regia hanno i codici ORG-n e VET-n;
- **corsia** (`LINE-UP.md` §2);
- **file che toccherà**;
- **dimensione:** piccolo (entro due ore), medio (mezza giornata), grande (si divide prima di iniziare);
- **da che cosa dipende** e **chi lo aspetta**.

## 2. Arretrato: le issue di GitHub

I compiti non ancora presi sono le **issue aperte** del repository: una issue = un compito; assegnarsela = prenotarlo. Etichette: `corsia-0` … `corsia-7`, `piccolo`, `medio`, `grande`, `in-attesa-del-titolare`.

*Motivazione:* le issue sono già attive (impostazione del repository `has_issues: true` il 16/12), si leggono dal telefono, un collaboratore se le assegna da solo e il numero diventa il codice del compito; un file tenuto dalla Regia avrebbe avuto un solo scrittore e un aggiornamento in ritardo.

Le issue sono pubbliche come il repository: niente nomi, segreti o dati personali (D-58).

## 3. La bacheca: le richieste di unione

| Stato della richiesta | Significa |
|---|---|
| In bozza | «Ci sto lavorando io» |
| Pronta | «Da controllare» |
| Unita | Fatta |

- **Titolo:** `[corsia] codice · titolo`, per esempio `[7] VET-1 · Identità e sistema visivo`.
- **Descrizione** (il modello lo chiede): i file che tocca, la voce del registro delle modifiche con `v2.NN`, lo stato del progetto se cambia.
- **Prenotazione.** Prima di iniziare si apre la bozza. Se un'altra richiesta aperta tocca gli stessi file non si inizia: si commenta e si sceglie un altro compito. Vale la bozza aperta per prima.
- **Firma.** Ogni commit e ogni richiesta dicono chi li ha fatti: `[Regia]`, `[Officina]`, `[Vetrina]`, `[Collaboratore A]`, `[Collaboratore B]`.

## 4. Limiti e cambi di corsia

- Al massimo **due lavori in corso per persona**, compreso ciò che fa la sua IA. La Regia ne tiene due, uno per linea (organizzazione e vetrina).
- Chiunque prende un compito pronto di un'altra corsia se nessuna richiesta aperta tocca quei file e se avvisa il custode nella richiesta.

## 5. Rami: ognuno il suo

Tutti, anche le sessioni del titolare, lavorano su **rami propri** e arrivano al ramo vivo `feat/esecutore-h002` con una richiesta di unione approvata dal titolare. *Motivazione:* con più sessioni e più persone, un ramo vivo su cui arrivano solo unioni approvate è l'unico punto fermo da cui tutti si allineano; è anche la condizione per proteggerlo (DA-39).

| Chi | Rami |
|---|---|
| Regia | `regia/<argomento>`, `vetrina/<argomento>` |
| Officina | `officina/<argomento>` |
| Collaboratori | `collab/<account>/<argomento>` |
| Gemini | `rev/gemini-<argomento>` |

**Allineamento.** Prima di aprire o aggiornare una richiesta: `git fetch origin && git merge origin/feat/esecutore-h002`.

## 6. Registro delle modifiche e stato del progetto

- La voce del registro si scrive **nella descrizione della richiesta**, con il titolo `## AAAA-MM-GG · v2.NN (argomento)`. Dopo l'unione la Regia la copia in coda a `governance/REGISTRO-MODIFICHE.md` con il numero vero, senza cambiarne il testo.
- Lo stato del progetto lo riscrive solo la Regia; le altre sessioni scrivono il loro stato nella richiesta.

## 7. Quando qualcosa si blocca o va storto

- **Regole di lavoro.** Cambiano solo con un'unione approvata e si annunciano con un commento in tutte le richieste aperte, così nessuno lavora con regole vecchie.
- **Blocchi.** Un blocco fermo da 48 ore diventa una scheda di decisione per il titolare.
- **Disaccordi.** In [`DISACCORDI.md`](DISACCORDI.md), fra IA e fra persone: le due posizioni e che cosa le risolverebbe. Decide il titolare; sul metodo si sente il DGS.
- **Incidenti.** Se una regola viene violata, anche per errore: si ferma quel lavoro, si scrive che cosa è successo senza attenuarlo, la Regia lo registra, il DGS valuta le conseguenze sul metodo, decide il titolare.
- **Revisori esterni.** Il DGS e Gemini ricevono solo messaggi numerati, preparati dalla Regia e portati dal titolare.

## 8. Cadenze

- **Ogni sera:** il piano della sera, una pagina in `piano/` con la data (al massimo tre priorità per domani, la prima azione del titolare, al massimo tre decisioni in attesa con la risposta raccomandata, che cosa è successo oggi in tre righe).
- **Ogni settimana:** un punto di 30 minuti fra i membri, con ordine del giorno e verbale di una pagina in `piano/` (in archivio dopo 7 giorni); la revisione della line-up: chi è sovraccarico, chi è fermo, quali corsie sono scoperte.

## 9. Ingresso di una persona o di una IA

1. [`COLLABORATORI.md`](COLLABORATORI.md) §2, il primo giorno.
2. La scheda competenze: che cosa sa, ore a settimana, quale IA usa, corsie preferite, vincoli.
3. Un primo compito piccolo.

## 10. Lavoro e riservatezza

Il progetto non chiede né usa informazioni dei datori di lavoro dei membri; ognuno verifica per conto proprio i vincoli del suo lavoro.

## 11. Scritture che non si confondono

- `#158` (cancelletto e numero, senza parole) è sempre un **difetto** del registro dei difetti.
- Le richieste di unione si scrivono «richiesta 3»; le issue con il codice del compito, «CT-12». Mai un numero di GitHub nudo con il cancelletto nei documenti.

## 12. Dove sta ogni regola (una regola, un documento)

| Regola | Documento che la tiene | Chi la richiama soltanto |
|---|---|---|
| Regole che non si toccano (storico, prove, riserva, denaro reale, regole vigenti, archivi, segreti) | `AGENTS.md` §3 | `COLLABORATORI.md` §7, `CONTINUITA.md` |
| Regole fisse del titolare (lingua, modello, risposte pronte, nome) e vincoli | `CONTINUITA.md` | — |
| Ciclo di ogni modifica al codice | `CONTINUITA.md` | `AGENTS.md` §6, `COLLABORATORI.md` §3 |
| Chi fa che cosa, chi scrive dove, file caldi | `LINE-UP.md` | `AGENTS.md`, `README.md` |
| Compiti, bacheca, rami, registro, cadenze | questo documento | `AGENTS.md` §4–§5, `COLLABORATORI.md` §4 |
| Ciclo di revisione con Gemini e controllo di qualità Q1–Q8 | `PROTOCOLLO-OPERATIVO.md` §5–§6 | `HANDOFF-GEMINI.md` |
| Fonti, evidenze, classi di contenuto, ordine dei documenti | `governance/STANDARD.md` | — |
| Sigle e numerazioni | `glossario/SIGLE.md` | `AGENTS.md` §7 |
| Controllo delle richieste dei collaboratori | `COLLABORATORI.md` §4 | `CLAUDE.md` |

Superati: `LOCK.md`; `PROTOCOLLO-OPERATIVO.md` §2–§4 (`ARCHIVIO.md`).
