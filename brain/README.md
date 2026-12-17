# Brain · trading e sistema finanziario

Base di conoscenza e macchina di ricerca, versionate e verificabili, per studiare i mercati e provare strategie senza ingannarsi.
Nasce dal **Manuale del Brain v1** (artifact del 23/09/2026), conservato intatto in [`originale/`](originale/).

> Strumento di formazione e ricerca. **Non è consulenza finanziaria, fiscale o legale.**
> Studio, ricerca, simulazione e operatività reale restano separati (vedi [`governance/STANDARD.md`](governance/STANDARD.md) §6).
> **Il denaro reale resta escluso** senza l'autorizzazione esplicita del titolare (D-14).

## Da dove partire

1. **Dove siamo oggi:** [`governance/STATO-PROGETTO.md`](governance/STATO-PROGETTO.md), una pagina, riscritta dalla Regia a ogni sua sessione.
2. **Regole fisse e ripresa del lavoro:** [`CONTINUITA.md`](CONTINUITA.md) e [`PROMPT-RIPRESA.md`](PROMPT-RIPRESA.md).
3. **Che cosa è deciso:** [`governance/DECISIONI.md`](governance/DECISIONI.md). Che cosa è aperto: [`governance/DECISIONI-APERTE.md`](governance/DECISIONI-APERTE.md).
4. **Che cosa è superato:** [`ARCHIVIO.md`](ARCHIVIO.md). Un documento con una data nel nome è una fotografia, non la fonte di verità.

## La struttura: sette cantieri

La struttura è **logica** (sette cantieri più la Vetrina, aggiunta il 16/12): le cartelle non si spostano, perché il codice, la CI e le impronte delle ricevute citano i percorsi di oggi. Ogni file appartiene a un solo cantiere. I numeri sono l'ordine di lettura.

Il cammino di un'idea attraversa i cantieri 2 → 3 → 4 → 5: si studia, si scrive come scheda, la macchina la giudica, si prova sul futuro in demo. Governo e Revisioni attraversano tutto.

| Cantiere | Scopo | Documenti vivi | Cartelle |
|---|---|---|---|
| **0 · Ingresso** | Dire in due minuti dove siamo e dove guardare | questo file, `governance/STATO-PROGETTO.md`, `CONTINUITA.md`, `PROMPT-RIPRESA.md`, `ARCHIVIO.md` | — |
| **1 · Governo** | Che cosa è deciso, che cosa è aperto, con quali regole si lavora | `governance/DECISIONI.md`, `DECISIONI-APERTE.md`, `STANDARD.md`, `MODELLO-EPISTEMICO.md`, `IMPEGNI-ANTICIPATI.md`, `CRITERI-DI-RIPENSAMENTO-BOZZA.md` (D-61), `REGISTRO-MODIFICHE.md`; regole vigenti fuori cartella: `piano/REGOLE-V2-GIRO1.md` (D-71, D-72); visione: `piano/VISIONE-FABBRICA-MULTIMERCATO.md` | `governance/`, `piano/` |
| **2 · Formazione** | Il manuale: capire i mercati da più discipline | `architettura/ARCHITETTURA.md`, `mappa/MAPPA-COMPETENZE.md`, `mappa/DIPENDENZE.md`, `moduli/m02-macro/` (L2.1–L2.6), `glossario/`, `bibliografia/BIBLIOGRAFIA.md`, `audit/01–03` | `originale/`, `audit/`, `mappa/`, `architettura/`, `moduli/`, `glossario/`, `bibliografia/`, `strumenti/` |
| **3 · Ricerca** | Trovare idee e scriverle come schede verificabili, prima di vedere i dati | `laboratorio/ipotesi/CATALOGO-IDEE-D67.md`, `MODELLO-SCHEDA-H-003.md`, `H-003-I03-MOMENTO-INTRADAY-BOZZA.md`, `QUADERNO-IPOTESI.md`, `PROVENIENZA-IDEE.md`, `laboratorio/studi/REGISTRO-ESPLORAZIONI.md` | `laboratorio/ipotesi/`, `laboratorio/studi/` |
| **4 · Macchina** | Giudicare una strategia senza ingannarsi: dati, simulatori, screening, riserva, verdetto | `laboratorio/REGISTRO-DIFETTI.md`, `laboratorio/PROPOSTA-TARATURA-COMPLETA.md`, `dati/README.md`, procedure in `dati/` | `laboratorio/` (esecuzione, verdetto, simulatori, backtester, taratura, prova_futuro, tests, ricevute), `dati/` |
| **5 · Demo e Guardian** | Provare sul futuro in demo, dentro regole di rischio | `guardian/LEGGIMI.md`, `guardian/PROCEDURA-D2-RICONCILIAZIONE-DEMO.md`, `guardian/SCHEDA-D2-PER-IL-TITOLARE.md`, regole in `guardian/regole/` | `guardian/`, `dati/reali/*.toml` |
| **6 · Revisioni** | Far controllare tutto da occhi diversi; coordinare chi lavora | `collaborazione/LINE-UP.md`, `COORDINAMENTO.md`, `COLLABORATORI.md`, `PROTOCOLLO-OPERATIVO.md` (§5–§6), `DISACCORDI.md`, `HANDOFF-GEMINI.md` | `collaborazione/` (da-gemini, da-chatgpt, da-claude, da-claude-chat, da-revisori-esterni) |
| **7 · Vetrina** | Presentare il progetto in modo vero e verificabile; la sala macchine per i membri | `vetrina/README.md` | `vetrina/` (solo testi, HTML, CSS, SVG; nessun dato di mercato) |
| **Archivio** | Tenere il passato senza confonderlo con il presente | [`ARCHIVIO.md`](ARCHIVIO.md) | `archivio/`, `laboratorio/ricevute/` (prove con impronte, mai modificate) |

**Chi lavora dove.** Il titolare decide e autorizza in ogni cantiere. L'**Officina** (sessione Claude Code) costruisce Macchina e Demo; la **Regia** (sessione Claude Code) tiene Ingresso, Governo, Revisioni e Vetrina. Gemini e il DGS lavorano in Revisioni e non modificano il codice del progetto. I dettagli, con le corsie e chi scrive dove, sono in [`collaborazione/LINE-UP.md`](collaborazione/LINE-UP.md); le regole di coordinamento in [`collaborazione/COORDINAMENTO.md`](collaborazione/COORDINAMENTO.md).

## Dove nasce ogni file nuovo

| Tipo | Dove | Nome |
|---|---|---|
| Decisione presa | `governance/DECISIONI.md` | riga D-nn |
| Decisione da prendere | `governance/DECISIONI-APERTE.md` | riga DA-nn |
| Regola nuova in vigore | `governance/` | NOME-REGOLA.md |
| Idea di strategia | `laboratorio/ipotesi/` | I-nn nel catalogo, scheda H-nnn |
| Codice e test | `laboratorio/`, `dati/`, `guardian/` | come oggi |
| Prova di un esito | `laboratorio/ricevute/AAAA-MM-GG-argomento/` | con impronte, mai modificata |
| Messaggio a un revisore | `collaborazione/da-claude/` | MESSAGGIO-nn-DESTINATARIO.md |
| Rapporto di un revisore | `collaborazione/da-gemini/`, `da-chatgpt/` | G-…, DGS-… |
| Piano di una notte, riepilogo del mattino, piano della sera, verbale | `piano/` | con la data; in `ARCHIVIO.md` dopo 7 giorni |
| Mandato di una sessione | `piano/` | MANDATO-RUOLO.md, vivo finché il lavoro dura |
| Compito da fare | issue di GitHub | CT-n |
| Materiale della vetrina | `vetrina/` | vedi `vetrina/README.md` |
| Stato del progetto | `governance/STATO-PROGETTO.md` | fisso, riscritto |

Le regole complete sono in [`governance/STANDARD.md`](governance/STANDARD.md) §11.

## Principi

1. **Il v1 non si cancella.** Si corregge con note datate e si amplia per moduli separati.
2. **Ogni affermazione ha una provenienza** e un livello di evidenza (E1–E7, vedi STANDARD §2).
3. **Una competenza non è acquisita perché esiste una lezione**: serve il superamento del cancello.
4. **"Non lo sappiamo" è una risposta valida.**
5. **I Markdown sono la fonte primaria**; il manuale HTML sarà generato da questi file (D-03).
6. **Verificato, in verifica, ipotesi, esercitazioni, dati simulati e dati reali restano separati** (STANDARD §8).
7. **Nessuno analizza i dati storici prima che le ipotesi siano scritte e sigillate** (`AGENTS.md` §3, `CONTINUITA.md`).
