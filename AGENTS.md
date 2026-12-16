# Istruzioni per le IA che lavorano su questo repository

Questo file vale per **ogni assistente di programmazione** (Claude Code, Codex, Cursor, Gemini CLI, Copilot e simili) aperto su questo repository, sia quelli del titolare sia quelli di un collaboratore. Leggilo tutto prima di fare qualsiasi cosa.

La guida per le persone è in [`brain/collaborazione/COLLABORATORI.md`](brain/collaborazione/COLLABORATORI.md). Chi fa che cosa e dove scrive: [`brain/collaborazione/LINE-UP.md`](brain/collaborazione/LINE-UP.md). Come ci si coordina: [`brain/collaborazione/COORDINAMENTO.md`](brain/collaborazione/COORDINAMENTO.md).

## 1. Che cos'è il progetto

Il Trading Brain è una macchina di ricerca per **provare strategie di trading senza ingannarsi**: ogni idea si scrive e si sigilla **prima** di guardare i dati, una macchina la giudica con regole fissate in anticipo, e solo poi la si prova sul futuro in conto demo. Il valore del progetto sta nelle regole, non nel codice: una scorciatoia che invalida una regola distrugge il lavoro di mesi, anche se il codice funziona.

- Lingua: **italiano**, in ogni file, commit, richiesta di unione e messaggio.
- Nei file non si scrive il nome del titolare: «il titolare», `~` per i percorsi locali, `<account-titolare>` per l'account GitHub (D-58). Lo stesso vale per il collaboratore: «il collaboratore».

## 2. Che cosa leggere, in quest'ordine

1. Questo file.
2. [`brain/README.md`](brain/README.md): la mappa del progetto.
3. [`brain/governance/STATO-PROGETTO.md`](brain/governance/STATO-PROGETTO.md): dove siamo oggi.
4. [`brain/CONTINUITA.md`](brain/CONTINUITA.md): le regole fisse e i vincoli che non cambiano.
5. Le ultime voci di [`brain/governance/REGISTRO-MODIFICHE.md`](brain/governance/REGISTRO-MODIFICHE.md) (il file è lungo: leggi solo la coda).
6. Le richieste di unione aperte su GitHub: sono la bacheca di chi sta lavorando su cosa (§5).

Non serve leggere tutto `brain/collaborazione/`: è l'archivio delle revisioni.

## 3. Regole che non si toccano

Valgono per tutti, sempre. Se un compito sembra richiederne la violazione, **fermati e chiedi** al tuo utente di parlarne con il titolare.

1. **Niente dati storici di mercato.** Non scaricare, aprire, analizzare o caricare dati di prezzo storici, per nessuno strumento e nessun periodo. In particolare **non eseguire** `brain/dati/pipeline/scarica_cache.py`, `dukascopy.py`, `ingestion.py` o qualunque altro scaricatore, e non usare lo Strategy Tester di TradingView. I dati veri stanno solo sul computer del titolare e non sono nel repository: la «riserva di verifica» è una finestra di storia che nessuno ha ancora visto, e basta per pochissime verifiche in tutto il progetto. Chi la guarda la brucia per sempre.
2. **Niente prove di strategie per conto proprio.** Ogni idea provata, anche solo per curiosità, conta come una prova e rende più severa la soglia per tutte le altre. Un'idea nuova si **scrive** come proposta (§6), non si prova.
3. **La riserva non si legge** e non si toccano i suoi meccanismi senza l'autorizzazione esplicita del titolare (D-38, D-55, D-65): `brain/laboratorio/esecuzione/riserva.py`, `sigillo.py`, i registri delle prove (`brain/laboratorio/trial_registry.json`, `brain/dati/operativo/trial_registry_xauusd.json`) e le etichette git `sigillo-*` e `riserva-*`.
4. **Denaro reale escluso.** Nessun conto reale, nessuna credenziale di broker, nessun codice che invii ordini (D-14, D-66, D-70).
5. **Le regole vigenti non si cambiano da soli:** `brain/piano/REGOLE-V2-GIRO1.md`, `brain/governance/DECISIONI.md`, `brain/governance/STANDARD.md`, `brain/guardian/regole/`. Si può proporre una modifica, mai applicarla senza una decisione del titolare (riga D-nn).
6. **Gli archivi non si modificano.** `brain/laboratorio/ricevute/` (prove con impronte), `brain/collaborazione/da-gemini/`, `da-chatgpt/`, `da-revisori-esterni/`, `brain/originale/`, `brain/archivio/`: si leggono, non si cambiano.
7. **Mai dichiarare verificato ciò che non hai controllato.** Se un test non l'hai eseguito, scrivilo.
8. **Niente segreti nel repository:** nessuna password, chiave, token, numero di conto o dato personale.

Nota sulla cecità: alcuni documenti contengono risultati misurati sui dati di sviluppo e lo dicono in testa (per esempio `brain/collaborazione/da-revisori-esterni/2026-11-15-nucleo-statistico-e-incidente.md`). Leggerli non viola le regole, ma rende «non cieco» chi li legge. Se il tuo compito è proporre idee nuove, **non leggerli**.

## 4. Flusso di lavoro

- **Mai lavorare direttamente** su `main` o sul ramo vivo `feat/esecutore-h002`. Non fare `push --force`, non cancellare rami altrui, non riscrivere la storia.
- Crea un ramo tuo dal ramo vivo: `collab/<account-github>/<argomento-breve>` (per esempio `collab/mario/glossario-sigle`). Vale per tutti, anche per le sessioni del titolare (`regia/…`, `vetrina/…`, `officina/…`): sul ramo vivo arrivano solo unioni approvate (`COORDINAMENTO.md` §5).
- Ogni lavoro arriva come **richiesta di unione verso `feat/esecutore-h002`** (finché il ramo vivo non è unito a `main`; dopo, verso `main`). Compila il modello che GitHub propone.
- Commit piccoli, messaggi in italiano che dicono che cosa e perché.
- **Non toccare** `brain/governance/REGISTRO-MODIFICHE.md`: scrivi la voce **nella descrizione della richiesta di unione**, con il titolo `## AAAA-MM-GG · v2.NN (argomento)` e proprio `v2.NN`. Dopo l'unione la Regia la copia in coda con il numero vero: la coda del registro era il punto in cui le richieste parallele si scontravano.
- `brain/governance/STATO-PROGETTO.md` lo riscrive solo la Regia. Se il tuo lavoro cambia lo stato, dillo nella richiesta di unione, alla voce «Stato».
- Nessuna unione senza l'approvazione del titolare. Le richieste di unione vengono controllate contro le regole da una sessione Claude del titolare prima che lui approvi.

## 5. Coordinamento: chi fa cosa

- **Prima di iniziare**, prenota un compito (una issue di GitHub, codice `CT-n`) e apri subito una richiesta di unione **in bozza** con il titolo `[corsia] codice · titolo`: la lista delle richieste aperte è la bacheca di chi sta lavorando su cosa. Se un'altra richiesta aperta tocca gli stessi file, non iniziare: commenta e scegli un altro compito.
- Al massimo due lavori in corso per persona, compreso ciò che fa la sua IA. Firma commit e richieste con il ruolo (`[Collaboratore A]`, `[Officina]`…).
- Prima di aprire o aggiornare la tua richiesta, porta il tuo ramo allineato: `git fetch origin && git merge origin/feat/esecutore-h002`.
- Le regole complete sono in [`brain/collaborazione/COORDINAMENTO.md`](brain/collaborazione/COORDINAMENTO.md).
- Domande, dubbi e disaccordi si scrivono nella richiesta di unione, in commenti. Il titolare li porta alle sue sessioni.

## 6. Che cosa può fare un collaboratore

| Lavoro | Si può? | Come |
|---|---|---|
| Documenti, spiegazioni, glossario, correzioni di testo | Sì | Richiesta di unione |
| Segnalare un difetto | Sì | Descrizione con prova in `brain/laboratorio/REGISTRO-DIFETTI.md` (nuova riga) o in un commento |
| Proporre un'idea di strategia | Sì, **solo scritta** | Nuova voce proposta per `brain/laboratorio/ipotesi/CATALOGO-IDEE-D67.md`, con fonte e ragionamento, **senza averla provata su dati** |
| Correggere o scrivere codice | Sì, con il ciclo completo | Test che falliscono prima, codice, suite verdi su Python 3.13 e 3.9, mutanti, ricevuta con log e impronte (vedi `CONTINUITA.md`, «Ciclo di ogni modifica al codice») |
| Eseguire i test | Sì | `python3 -s -B .github/scripts/esegui_test.py` dalla radice: i test usano solo dati inventati e girano senza rete (la suite completa può durare decine di minuti) |
| Toccare riserva, sigilli, registri delle prove, verdetto, regole vigenti | **No**, salvo richiesta esplicita del titolare | — |
| Scaricare o guardare dati storici, provare strategie | **No** | — |
| Scrivere al direttore generale della sicurezza (ChatGPT) o a Gemini | No | Passa dal titolare: i messaggi li numera e prepara la Regia |
| Provare un'idea in demo | Solo dopo la registrazione | Prima si manda al titolare, che la scrive nel registro unico delle prove in demo; finché non è registrata non parte |

## 7. Glossario minimo

- **Titolare:** il proprietario del progetto. Decide e autorizza tutto.
- **Regia, Officina:** le due sessioni Claude Code del titolare: la Regia coordina e tiene i documenti di governo, l'Officina costruisce le macchine (`LINE-UP.md`).
- **Riserva di verifica:** la parte di storia di mercato che nessuno ha visto, usata una volta sola per giudicare una strategia.
- **Sigillo:** l'impronta che fissa un'ipotesi prima di vedere i dati.
- **DGS:** il direttore generale della sicurezza, una revisione fatta con ChatGPT. Non accede al repository.
- **Gemini:** revisore indipendente; le sue consegne stanno nei rami `rev/gemini-*`.
- **Ricevuta:** la prova di un esito, con log e impronte, in `brain/laboratorio/ricevute/`.
- **D-nn / DA-nn:** decisione presa / decisione aperta, in `brain/governance/`.

Tutte le sigle e le numerazioni sono in [`brain/glossario/SIGLE.md`](brain/glossario/SIGLE.md).
