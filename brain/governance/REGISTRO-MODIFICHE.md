# Registro delle modifiche

Formato: data · versione della base · cosa · perché · file.

## 2026-11-11 · v1.0 della base modulare (sprint S1)

**Aggiunto**
- Copia integrale del Manuale del Brain v1 (artifact del 23/09/2026) in `originale/` + estrazione testuale. Nessuna modifica al contenuto originale.
- Governance: `STANDARD.md` (fonti F1–F7, evidenze E1–E7, stati V/V-sec/C/X, modello di lezione a 20 sezioni, livelli L1–L5, regole di sicurezza), questo registro, `REGISTRO-CONOSCENZE.md`.
- Audit: diagnosi, verifica di 18 citazioni + 11 calcoli + 6 affermazioni da qualificare, matrice delle lacune per 17 aree.
- Mappa delle competenze (A–S + nuove aree T–Z) e mappa delle dipendenze con due catene causali con livelli di evidenza.
- Architettura (opzione C: spina 0–9 + Modulo 10 a tracce), corrispondenza vecchio → nuovo.
- Bibliografia strategica (185 voci; 25 confermate in sessione come V o V-sec, il resto marcato C).
- Piano di espansione con punteggio di priorità e sprint.
- Modulo 2, unità 2.1: lezioni L2.1, L2.2, L2.3 (bozze), protocollo di analisi di un movimento, README con cancello.
- Strumenti: `verifica_m0.py`, `sorpresa_monetaria.py`.
- Glossario (26 voci) e domande aperte (Q1–Q7).
- `CONTINUITA.md`.

**Corretto (nella nuova base, non nell'artifact originale)**
- Individuati 2 errori nel v1 (McLean-Pontiff A7; Novy-Marx/RMW A9) e 8 imprecisioni: elencati in `audit/02-VERIFICA-AFFERMAZIONI.md`, da applicare nello sprint S5.
- L2.1, esercizio 1: soluzione corretta in fase di stesura (3,5–4,5%).

**Non fatto (dichiarato)**
- Nessuna fonte con stato C è stata letta in questa sessione.
- Due siti (gwern.net, counterpointfunds.com) non raggiungibili dalla rete dell'ambiente: il testo di McLean-Pontiff è stato verificato tramite fonti secondarie.
- I valori correnti dei tassi Fed/BCE non sono stati inseriti nelle lezioni (dati letti solo da snippet; vedi Q4).

## 2026-11-11 · v1.1 (sprint S2)

**Decisioni dell'utente recepite** (registrate in `governance/DECISIONI.md`): D-02 progetto autonomo (solo piano, nessuno spostamento), D-03 Markdown fonte primaria e HTML generato, D-04 nessun dato inventato o simulato non dichiarato, D-05 classi di contenuto separate, D-06 collaborazione con Gemini, D-07 approvazione per modifiche strutturali. Proposta D-08 (da confermare).

**Aggiunto**
- `governance/STANDARD.md` §8 classi di contenuto, §9 ciclo di vita delle lezioni, §10 sorgente vs versione generata.
- `governance/DECISIONI.md`.
- `piano/PIANO-MIGRAZIONE.md` (proposta, **non eseguita**).
- `dati/` con regole reali/simulati, `RICHIESTA-DATI-0.17.md`, `simulati/README.md`, `reali/README.md`.
- `strumenti/riproduci_017.py` (testato solo su casi a mano e su serie `[SIMULATO]`), `strumenti/tassi_reali.py`.
- Lezioni **L2.4** Tassi reali e inflazione attesa, **L2.5** Bilancio della banca centrale, **L2.6** Fed/BCE/BoJ/BoE (stato `in_verifica`).
- `collaborazione/`: consegna per Gemini, protocollo operativo, LOCK, disaccordi, modello di rapporto, richieste R-001–R-006, esiti, cartella per i documenti fondativi.
- Bibliografia: 6 nuove fonti V-sec (Gagnon et al. 2011; D'Amico-Kim-Wei; Erb-Harvey 2013; Fed bilancio 2025; BoJ; BoE).
- Glossario +13 voci; domande aperte Q8–Q12.

**Modificato**
- L2.1–L2.3: stato da `bozza` a `in_verifica` (complete, fonti con stato dichiarato; etichette §8 da allineare alla prima revisione).
- `moduli/m02-macro/README.md`: elenco lezioni, cancello dell'unità esteso a L2.4–L2.6.
- `architettura/ARCHITETTURA.md`, `piano/PIANO-ESPANSIONE.md` (S2 concluso, S3 bloccato, nuovo S3-bis generatore HTML), `audit/02-VERIFICA-AFFERMAZIONI.md` (C5), `README.md`.

**Non fatto (dichiarato)**
- Nessun file spostato o rinominato; nessuna modifica all'artifact originale.
- Nessun dato reale scaricato: FRED, Yahoo Finance e Stooq sono rifiutati dalla rete dell'ambiente.
- Master Mission e Protocollo comune dell'utente non trovati (né in conversazione, né su Drive, né tra gli artifact): il protocollo operativo è provvisorio.
- Le fonti V-sec non sono state lette nel testo integrale.

## 2026-11-11 · v1.2 (preparazione della prima revisione reciproca)

**Decisioni dell'utente recepite**: D-02 sospesa; D-09 (documenti fondativi da inserire, il protocollo provvisorio non li sostituisce); D-10 (nessuna migrazione, nessuna struttura definitiva, cantieri sospesi); D-11 (materiali di Gemini intoccabili, nessuna modifica simultanea, integrazione solo con proposta documentata e controllo).

**Aggiunto (cartelle provvisorie, solo in `collaborazione/`)**
- `pacchetto-per-gemini/`: registro delle verifiche per L2.4–L2.6 (affermazioni, formule, esempi con risultati attesi, domande), domande guida su architettura/registri/governance (AR-01…AR-14), confronto quantitativo con esperimento a 4 scenari, `MANIFEST.sha256`.
- `revisione-materiali-gemini/`: README, checklist (sezioni A–I: integrità, riproducibilità, rulebook e regole FTMO, motore, Monte Carlo, test, Discovery Lab, interpretazione, esito), modello di rapporto (confermati, errori, ipotesi discutibili, dati mancanti, differenze metodologiche, proposte), `strumenti/riferimento_rovina.py` (calcolo esatto + Monte Carlo; test: rovina classica in forma chiusa, monotonia rispetto al limite giornaliero, Monte Carlo entro 4 errori standard).
- `da-gemini/consegne/README.md`: struttura delle consegne e MANIFEST obbligatorio.
- Decisioni D-09–D-11; richieste R-007–R-009.

**Modificato**
- `PROTOCOLLO-OPERATIVO.md` marcato PROVVISORIO (non sostituisce i documenti fondativi); ruoli di scrittura per le nuove cartelle.
- `fondamenti/README.md`: procedura per inserire i testi originali.
- `HANDOFF-GEMINI.md` v1.1: fase attuale, attività 0 (consegna materiali e confronto).
- `LOCK.md`: L2.4–L2.6 congelate; attività sospese.
- `PIANO-ESPANSIONE.md` (§6.3-bis sospensione), `PIANO-MIGRAZIONE.md` (proposta sospesa), `CONTINUITA.md`.

**Non fatto (dichiarato)**
- Nessuna migrazione, nessuna modifica alle lezioni, nessun nuovo cantiere.
- Materiali di Gemini non ancora ricevuti: nessuna revisione eseguita.
- Regole FTMO consultate solo su fonti secondarie (divergenti su punti chiave): non verificate su ftmo.com.

## 2026-11-11 · v1.2.1 (sospensione per la revisione di Gemini)

- Recepita la decisione D-12: sviluppo sospeso; attesa del dossier `GEMINI_PEER_REVIEW_CLAUDE.md`.
- Fissata la **versione di riferimento della revisione: commit `1b051df`**; verificate tutte le impronte di `MANIFEST.sha256`.
- Aggiornati solo `CONTINUITA.md` (procedura della seconda fase), `collaborazione/LOCK.md`, `governance/DECISIONI.md`, questo registro.
- Nessuna modifica a lezioni, strumenti, pacchetto per Gemini, documenti provvisori o materiali di Gemini.

## 2026-11-11 · v1.3 (seconda revisione V2, errata, contestazione, audit architetturale)

- `3bbe137`: seconda revisione indipendente del pacchetto V2 di Antigravity con 11 strumenti di verifica, test aggiuntivi, uscite e impronte (`collaborazione/revisione-materiali-gemini/R-CLAUDE-20261111-01-V2/`).
- `a764e61`: `ERRATA.md` (4 dei 7, non 6 dei 7) e contestazione tecnica C-01…C-17 in `collaborazione/da-claude/`.
- Audit architetturale (D-13): `audit/AUDIT-ARCH-20261111/` con inventario e qualità, incoerenze e duplicazioni, competenze quantitative mancanti, dipendenze, proposta di architettura per Strategy Discovery Lab e Trading Guardian, fonti e validazione, piano a tre mesi, relazione e strumento di misura.
- Aggiornati solo `CONTINUITA.md`, `collaborazione/LOCK.md`, `governance/DECISIONI.md` (D-13) e questo registro. Nessuna lezione, nessun materiale di Antigravity, nessuna struttura modificati.

## 2026-11-11 · v1.4 (revisione conclusiva V3)

- Ricevuto il pacchetto V3 di Antigravity (archivio ZIP in conversazione, SHA-256 `6c64a3a4…`; manifest V3 6/6 OK). Non archiviato nel Brain: decisione dell'utente pendente (audit, decisione 3).
- Aggiunta `collaborazione/revisione-materiali-gemini/R-CLAUDE-20261111-02-V3/`: `CLAUDE_FINAL_REVIEW_V3.md`, `PROPOSTE-CORREZIONE-V3.md`, 4 strumenti `v3_*.py`, uscite, impronte.
- Esito: validazione V3 **non conclusa**. Riconosciuta come più appropriata la convenzione dello z usata da Gemini (test score) in C-14.
- Rimossa una cartella `__pycache__` generata localmente (non tracciata). Aggiornati `CONTINUITA.md`, `collaborazione/LOCK.md` e questo registro. Nessun file di Antigravity e nessuna lezione modificati.

## 2026-11-12 · v1.5 (revisione V3.1)

- Ricevuto il pacchetto V3.1 (ZIP `99e8f0bd…`, coincide con il dichiarato; manifest 14/14 OK) e `CONTINUITA_V3_1_PASSAGGIO_A_CLAUDE.md`. Non archiviati nel Brain (decisione pendente).
- Aggiunta `collaborazione/revisione-materiali-gemini/R-CLAUDE-20261112-03-V31/`: revisione, proposte Q-01…Q-09 (non applicate), 4 strumenti `v31_*`, uscite, impronte. Novità metodologica: **effetto esatto del MAE** (prima solo simulato).
- Esito: motore corretto; pacchetto non validato (N-01, N-02).
- Rimossa una cartella `__pycache__` locale. Aggiornati `CONTINUITA.md`, `collaborazione/LOCK.md` e questo registro. Nessun file di Antigravity e nessuna lezione modificati.
- Aggiunta `collaborazione/da-claude/CLAUDE_QUANTITATIVE_BRAIN_PROPOSAL.md` (proposta, non implementata). Nessuna modifica al Brain principale, al Master Mission o al protocollo.

## 2026-11-12 · v1.6 (revisione V3.2)

- Ricevuti il pacchetto V3.2 (ZIP `989dd288…`, coincide con il dichiarato; dimensione reale 47.977 byte contro 41.696 dichiarati; manifest 15/15 OK) e `CONTINUITA_V3_2_PASSAGGIO_A_CLAUDE.md`. Non archiviati nel Brain (decisione pendente).
- Aggiunta `collaborazione/revisione-materiali-gemini/R-CLAUDE-20261112-04-V32/`:
  - revisione, proposte S-01…S-09 (non applicate), registro delle verifiche, confronto delle affermazioni;
  - 4 strumenti `v32_*` e i test di accettazione proposti;
  - uscite e impronte.
- Esito: **VALIDATA CON RISERVE**. Mutazioni V02–V12: 11/11 uccise.
- Riconosciuto che la guardia simmetrica del MAE (S-05) deriva dalla proposta Q-08 di Claude ed è più restrittiva del necessario.
- Aggiornati `CONTINUITA.md`, `collaborazione/LOCK.md` e questo registro. Nessun file di Antigravity e nessuna lezione modificati.

## 2026-11-12 · v1.7 (revisione V3.3)

- Ricevuti il pacchetto V3.3 (ZIP `6fb9d76e…`, 62.513 byte, entrambi coincidenti; manifest 18/18 OK) e `CONTINUITA_V3_3_PASSAGGIO_A_CLAUDE.md`. Non archiviati nel Brain.
- Aggiunta `collaborazione/revisione-materiali-gemini/R-CLAUDE-20261112-05-V33/`:
  - revisione con registro e confronto;
  - errata T-01…T-05 (non applicato);
  - strumenti `v33_*` (adattati dalla V3.2, più `v33_f_precisione.py`), uscite e impronte.
- Esito: **VALIDATA CON RISERVE**.
  - Riserve S-01…S-09 risolte (S-07 in parte).
  - Mutazioni dichiarate non riproducibili; con le definizioni di Claude 21/24.
  - Precisione fittizia dei valori esatti; attribuzione anticipata nel README.
- Aggiornati `CONTINUITA.md`, `collaborazione/LOCK.md` e questo registro. Nessun file di Antigravity e nessuna lezione modificati.

## 2026-11-12 · v1.8 (audit dell'architettura V2 di Gemini)

- Ricevuto il pacchetto `TRADING_BRAIN_ARCHITECTURE_REVISION_V2_PACKAGE.zip` (SHA-256 `f4794a55…`, diverso dal dichiarato `64470738…`; i tre documenti coincidono con gli hash dichiarati; manifest 4/4 OK). Non archiviato nel Brain.
- Aggiunta `collaborazione/revisione-materiali-gemini/R-CLAUDE-20261112-06-ARCH-V2/`:
  - audit indipendente;
  - revisione delle affermazioni (CLM-01…16, A-01…18) e delle fonti (6 verificate al web, stato V-sec);
  - registro delle divergenze D-01…D-28;
  - calcolo di potenza (`verifiche/potenza_campione.py`);
  - pacchetto per una revisione esterna (`PACCHETTO_AUDIT_ARCHITETTURA_V2_PER_CHAT.md` e `.zip`).
- Riconosciuti due errori di Claude (D-03 ρ = 1; D-04 limiti «deterministici» senza H_esec).
- Commit autorizzato dall'utente il 12/11/2026. Aggiornati `CONTINUITA.md`, `collaborazione/LOCK.md` e questo registro. Nessun file di Gemini, nessuna lezione e nessun codice modificati.

## 2026-11-12 · v1.9 (controverifica di Gemini, registro delle decisioni, revisione esterna)

- Ricevuto il pacchetto di controverifica di Gemini (ZIP `c0bb94a5…`, manifest 4/4 OK). Non archiviato nel Brain (DA-01).
- `R-CLAUDE-20261112-07-CONTROVERIFICA-GEMINI/`: valutazione critica (G-01…G-17), con 10 correzioni dopo una verifica fattuale (§9).
- `governance/DECISIONI.md`: aggiunte D-14…D-18, decisioni dell'utente del 12/11 (ecosistema e autonomia bounded; simmetria e indipendenza dai fornitori; Guardian G0 consultivo; V3.3 congelata; TradingView e motore indipendente).
- Nuovo `governance/DECISIONI-APERTE.md`: registro unico delle decisioni aperte DA-01…DA-18, raccolte da cinque documenti.
- `R-CLAUDE-20261112-08-REVISIONE-ESTERNA/`: istruzioni per un revisore esterno, indice e manifest. Lo ZIP con le copie dei documenti di Gemini è stato consegnato in chat e non è archiviato nel repository.
- Aggiornato `CONTINUITA.md`. Nessun file di Gemini, nessuna lezione e nessun codice modificati.

## 2026-11-12 · v1.10 (decisioni dell'utente e revisione esterna)

- `DECISIONI.md`: D-19…D-23 (repository nuovo e privato creato dall'utente; revoca mirata della sospensione; dati a costo zero; errata prima del G0; sistema creato da Claude).
- `DECISIONI-APERTE.md`: DA-01, DA-03, DA-11 e DA-15 segnate come decise; aggiunte DA-19…DA-23, dalla revisione esterna.
- Archiviata la revisione esterna di ChatGPT (`R-CLAUDE-20261112-08-REVISIONE-ESTERNA/REVISIONE_ESTERNA_TRADING_BRAIN_CHATGPT.md`, senza modifiche) e la risposta di Claude.
- Errori di Claude riconosciuti: etichetta «co-monotonicità» per lo scenario di stress; conteggio delle prove «mentali»; caso Wilson n = 0 e aritmetica di STR-002 non rilevati nelle revisioni V3.x.

## 2026-11-12 · v1.11 (errata V3.3, Q-09, G0 minimo, journal)

- `collaborazione/da-claude/ERRATA-V3_3/`: errata T-01…T-05 come addendum. Test V16, V22, V24 e R-16 (fallimento atteso); script di mutazione: 24/24 mutanti non equivalenti uccisi. V3.3 intatta.
- Ambiente: aggiunto l'host `ftmo.com` (approvato dall'utente) per leggere le regole ufficiali.
- `guardian/regole/`: regole FTMO (2-Step, 1-Step, Instant) verificate sulla fonte ufficiale (estratto e hash, 12/11/2026); regole personali come proposta, con provenienza.
- `governance/MODELLO-EPISTEMICO.md`: schema dei valori e mappatura verso `STANDARD.md` (proposta DA-06, usata dal G0).
- `guardian/g0/`: G0 minimo consultivo (schema dei valori, perdita allo stop per FX/futures/CFD, limiti FTMO, scenario di stress, scheda); `guardian/journal/`: journal di sola aggiunta con catena di hash, Brier score, impegni sigillati, indicatore R1 spento finché i parametri non sono definiti. 24 test superati.
- `DECISIONI-APERTE.md`: aggiunte DA-24 (conservazione dei dati del journal) e DA-25 (dati del conto per la riconciliazione).

## 2026-11-12 · v1.12 (repository canonico, correzioni G0 e journal)

- **Migrazione (D-19)** a `<account-titolare>/trading-brain-core` (privato). Storia della sola `brain/` dal ramo `claude/vibrant-cannon-5uunho` di `l-Altro` (commit `f6a2824`), filtrata con `git filter-branch`: 23 commit, albero `brain/` identico (`7422e1fc…`). Su `main` anche il commit di configurazione (`README.md` e `.gitignore` alla radice).
- **Ramo `feat/fix-g0-journal`**, in TDD:
  - mandato «Binario A»: stress contro il limite totale; futures senza dimensione fittizia; regole personali confermate applicate; ancora di integrità del journal; Decimal e orari ISO-8601 negli indicatori;
  - contro-audit: P-05 confrontato con il limite giornaliero della prop firm e avvisi non soppressi; seconda parte di P-01 (size dopo una perdita); validazione di numeri e orari all'ingresso del journal e riferimenti `corregge`/`chiude` esistenti; correzioni applicate in `brier()` e negli indicatori (`versioni_finali`); `verifica --impronta`; positività in G0;
  - 36/36 test verdi.
- Aggiornati `CONTINUITA.md`, `DECISIONI-APERTE.md` (DA-01 eseguita) e questo registro (autorizzazione del contro-audit, punto 7).
- Nessuna modifica a V3.3, lezioni o materiali di Gemini.

## 2026-11-12 · v1.13 (mandato notturno: blindatura di G0 e journal, mutation testing, audit su Gemini)

- **Ramo `feat/fix-g0-journal`**, in TDD:
  - 5 correzioni: commissioni finite e non negative; avvisi P-05 su trade e stress anche a limite personale superato; `controlla_riferimenti` nel journal (stessa natura per `corregge`, `chiude` solo sulla radice di una previsione, nessuna doppia chiusura), applicato anche da `verifica`; soglie e dati di sessione validati; booleani rifiutati come numeri;
  - `guardian/test/mutazioni_g0_journal.py`: 44 mutanti non equivalenti sui 6 file operativi, più 1 equivalente dichiarato. Erano 30/44 uccisi con 41 test; con 11 test aggiunti sono 44/44;
  - 52/52 test verdi.
- **Merge su `main`** (commit `138daf3`), autorizzato dall'utente dopo l'audit (52/52 test, 44/44 mutanti).
- **Audit su Gemini** (`CONSEGNA_FIX_G0/AUDIT_OSTILE_SU_GEMINI.md`): nessun ramo del Binario B su GitHub; 138/138 hash dichiarati coincidono; l'hash falso del V3.3 non compare nei materiali disponibili ed è quasi certamente ricostruito dall'abbreviazione `6fb9d76e…7638`.
- Nessuna modifica a V3.3, lezioni o materiali di Gemini.

## 2026-11-12 · v1.14 (compatibilità Python 3.9, probabilità Decimal, lock concorrente)

- Dall'audit incrociato con Gemini (macOS, Python 3.9.6 di sistema), in TDD sul ramo `feat/fix-g0-journal`:
  - 9 test rossi (commit `6e9aca8`), poi le correzioni;
  - TOML portabile (`g0/_toml.py`: `tomllib`, poi `tomli`, poi un parser minimale identico a `tomllib` sui file del Guardian, con errore esplicito su ogni altro costrutto);
  - orari in un formato unico su ogni versione (`Z` convertita in `+00:00` e frazione portata a 6 cifre prima di `fromisoformat`; senza formato unico un journal scritto con 3.13 sarebbe invalido su 3.9);
  - `probabilita` anche come `Decimal` finito, registrato come testo;
  - lock esclusivo in `aggiungi()` (`fcntl.flock`, altrimenti un file di lock esclusivo, con attesa massima); la fase rossa ha mostrato una collisione reale fra scrittori concorrenti sul file temporaneo dell'ancora.
- Esito: 61/61 test su Python 3.9.25, 3.11, 3.12 e 3.13, con `-W error`. Mutation testing con 14 mutanti nuovi: 58/58 non equivalenti uccisi su 3.13.
  - Su 3.9 il primo giro dava 55/58: V54 e V58 sopravvivevano perché il parser TOML minimale era controllato solo contro `tomllib`, assente proprio su 3.9; ora un risultato atteso scritto nel test lo controlla anche lì.
  - V48 è equivalente prima di 3.11. Risultato finale su 3.9: 57/57.
- Nessuna modifica a V3.3, lezioni o materiali di Gemini.

## 2026-11-12 · v1.15 (bonifica dei rilievi del Red Team esterno su `brain/guardian/`)

- Ramo `fix/red-team-guardian` da `main`, solo `brain/guardian/`, in TDD.
  - 13 test rossi (commit `e78cc00`), poi le correzioni (`54ac980`).
  - Unito a `main` il 12/11/2026 (`fd14834`).
- Rilievi:
  - ALTO-1: NON STIMABILE propagato da margine e stop_residui; avviso «controllo non verificabile» nella scheda invece di un `TypeError`;
  - ALTO-5: trade sovrapposti esclusi da R1;
  - ALTO-6/BASSO-1: stringhe dello strumento non vuote; tolleranza di 1e-9 tick sul rumore float;
  - MEDIO-3/4: `versioni_finali` rifiuta riferimenti fantasma; esito senza `chiude` rifiutato;
  - MEDIO-5/6/7: O_CLOEXEC esplicito; recupero dei soli lock orfani sicuri; `verifica` sotto lock;
  - MEDIO-10/11: `fmt` con esponenti estremi; P-01 con capitale nullo; chiavi TOML tra virgolette.
- Scostamenti motivati:
  - il costrutto `Valore(..., "divisione intera", ...)` suggerito non è valido nello schema: usato `combina`;
  - O_CLOEXEC era già garantito dalla PEP 446;
  - `TEMPLATE_RICONCILIAZIONE_DA25.toml` non esiste.
- Esito: 74/74 test su Python 3.9-3.13; mutanti non equivalenti uccisi 77/77 su 3.13 e 76/76 su 3.9.
- Questa voce è registrata qui e non prima: il mandato era limitato a `brain/guardian/`.

## 2026-11-12 · v1.16 (chiusura dell'audit Red Team sul Guardian e stato consolidato di `main`)

- Audit di verifica sui 13 file aggiornati:
  - nei 7 file del Guardian, 0 CRITICO e 0 ALTO;
  - 1 MEDIO corretto in TDD su `main`: `versioni_finali` ora rifiuta un esito con `chiude` verso una correzione invece dell'id radice, come `controlla_riferimenti` (`3372072` rosso, `18bd042` verde; nuovo mutante V78).
- **Binario B non verificato:** al 12/11/2026 22:46 UTC `origin/main` coincide con `main` locale e non contiene `brain/laboratorio/` né test in `brain/dati/`.
  - ALTO-2 residuo (`portfolio.on_fill`) e ALTO-7 (`engine`, ordine eseguito dopo un gap con lo stop del segnale) restano non verificati.
  - Lo stesso vale per le suite `brain/dati/tests` e `brain/laboratorio/tests`.
- Stato di `main`: 75/75 test del Guardian su Python 3.9, 3.11, 3.12 e 3.13; mutanti non equivalenti uccisi 78/78 su 3.13 e 77/77 su 3.9.
- Nessuna modifica a V3.3, lezioni, materiali di Gemini, `brain/dati/` o `brain/laboratorio/`.

## 2026-11-12 · v1.17 (ALTO-8: race nel recupero del lock orfano del journal)

- Da una revisione esterna. Nel ripiego senza `fcntl`, fra il ricontrollo del lock orfano e la sua rimozione, un altro processo poteva rimuovere l'orfano e creare il proprio lock; la rimozione cancellava allora un lock vivo.
- Ramo `fix/lock-orfano-toctou`, in TDD:
  - test rosso (`062cdef`): riproduzione deterministica con due thread; esito osservato: due scrittori nella sezione critica, id duplicato, catena interrotta, ancora disallineata;
  - correzione (`7a53063`): l'orfano si rimuove solo tenendo `<lock>.recupero`, creato con `O_EXCL`;
  - unito a `main` su autorizzazione dell'utente.
- La stessa revisione segnalava come aperto il MEDIO su `versioni_finali`: era già corretto su `main` (`18bd042`); la revisione leggeva una versione precedente.
- ALTO-2 e ALTO-7 del Binario B restano non verificati: su GitHub non c'è codice del Binario B.
- Esito: 76/76 test su Python 3.9, 3.11, 3.12 e 3.13; mutanti non equivalenti uccisi 79/79 su 3.13 e 78/78 su 3.9 (nuovo V79).

## 2026-11-12 · v1.18 (verifica del Binario B; Gate 0 e 1 chiusi, Gate 2 aperto, Gate 3 inizializzato)

- `main` allineato a `origin/main` (`30ea8e6`, fast-forward). Il Binario B è ora su GitHub; `brain/guardian/` è invariato rispetto a `591302a`.
- **Verifica del Binario B**, con controesempi indipendenti di Claude e senza modificare i file di Gemini:
  - ALTO-2 (`portfolio.on_fill`): risolto; con il cambio mancante l'errore arriva prima di ogni modifica dello stato;
  - ALTO-7 (`engine`, SL/TP dopo un gap): risolto; l'ordine incoerente con l'apertura reale viene respinto.
- **Suite unificata:** 108/108 test (76 Guardian più 32 Binario B) con `python3 -s -B -W error`, su Python 3.13 e 3.9; nessun file scritto nel repository dall'esecuzione.
- **Gate 1:**
  - `dati/reali/demo_mt5_50k_xauusd.toml` → `demo_broker_mt5_50k_xauusd.toml`: conto demo broker ECN MT5 da 50.000 USD; regole interne 5%/10% simulate con lo schema `ftmo_2step`; commissione ECN round-turn 7,00 USD/lotto su XAU/USD. Tolto il nome dell'operatore, dato personale non necessario alla scheda;
  - `guardian/regole/regole_personali.toml` (il percorso indicato, `g0/regole_personali.toml`, non esiste): **P-01 = 0,005** e **P-05 = 0,015** confermate dall'utente;
  - la scheda mostra «2 confermate su 15» e il margine P-05 di 750 USD. Con un trade [ESEMPIO] non salvato (0,10 lotti, stop a 25 USD, 0,70 di commissione) la perdita allo stop è 250,70 USD e l'avviso P-01 scatta (0,501% contro 0,500%), anche su Python 3.9 con il parser TOML minimale.
- **Test resi indipendenti dalle scelte dell'utente:** `TestFix3` e i tre helper `regole_con` ora partono da regole tutte non confermate. Prima `TestFix3` presupponeva «0 confermate» nel file reale e falliva dopo le conferme. Mutation testing riconfermato: 79/79 su 3.13.
- **Gate 3 inizializzato:**
  - `dati/operativo/journal_broker_mt5_50k/`, con `.gitignore` che esclude i dati personali del journal (DA-16) e un LEGGIMI d'uso;
  - `dati/operativo/trial_registry_xauusd.json`, `TRIAL_REGISTRY_V1` con 0 prove, letto correttamente da `DSRCalculator`.
- **Gate 2 aperto:** in attesa del CSV storico XAUUSD 15m.
- I gate sono la denominazione operativa dell'utente: nel Brain non ne esiste ancora una definizione formale.
- Nessuna modifica a V3.3, lezioni o ai file di codice e test di Gemini.

## 2026-11-12 · v1.19 (Gate 2 preparato, non chiuso; frazioni con 3 decimali nella scheda)

- **Esecuzione sul Mac non possibile da questa sessione:** nessuna cartella condivisa con il Remote Control. Il lavoro è stato fatto nel container cloud e pubblicato su GitHub.
- **Scaricamento Dukascopy dal cloud non riuscito:**
  - l'host `datafeed.dukascopy.com` è stato aggiunto all'ambiente cloud personale;
  - il server ha poi risposto con 429 e connessioni chiuse;
  - i tentativi ripetuti sono stati fermati dal controllo dei permessi della sessione.
  - Nessun dato inventato o simulato in sostituzione.
- **`brain/dati/pipeline/dukascopy.py`**, da eseguire sul Mac:
  - candele BID da 1 minuto aggregate a 15 minuti UTC, con pause, nuovi tentativi su 429/5xx, cache locale e User-Agent generico;
  - controlli che fermano su scala o ordine dei campi sbagliati (formato non documentato), OHLC incoerenti e ordine non crescente;
  - buchi classificati: pausa giornaliera; fine settimana (solo se contiene un sabato intero, regola corretta durante i test); chiusure lunghe da verificare; anomali, che fermano salvo `--accetta-buchi`;
  - CSV e `meta.json` con SHA-256, ingestione, partizione 70/30 e `commitment.json` con nonce fuori dal repository.
  - 9 test offline, con file `.bi5` costruiti e un finto server che risponde 429.
- `.gitignore`: esclusi CSV, cache, partizioni `.jsonl` e `*.secret`; versionati i soli metadati e il sigillo.
- **Scheda del G0:** le frazioni si mostrano con 3 decimali; P-01 si legge «0,005» invece di «0,01». In TDD (`8d1ae16` rosso, `5961613` verde), con il nuovo mutante V80.
- **Esito:** 118/118 test (77 Guardian, 32 Binario B, 9 Dukascopy) su Python 3.13 e 3.9; mutanti non equivalenti uccisi 80/80 su 3.13 e 79/79 su 3.9.
- Il Gate 2 si chiude quando `XAUUSD_15m.meta.json` e `commitment.json` sono su GitHub.

## 2026-11-13 · v1.20 (regole personali confermate; progetto generale)

- **Regole personali:** l'utente ha confermato la proposta di Claude («confermo la prop»).
  - P-02…P-04 e P-06…P-14 sono attive. Valori: P-06 = 1 posizione aperta, P-08 = 15 minuti attorno alle news ad alto impatto, P-11 = 15 minuti, P-12 = 60 secondi, P-14 = 7 ore.
  - P-15 resta proposta (coincide con P-05 allo 0,5% a trade).
  - La scheda mostra «14 confermate su 15». Commit `92339cb`.
- **Perdita massima:** l'utente ha chiarito che l'1,5% è giornaliero, cioè coincide con P-05.
- **Verifiche:** 118/118 test su Python 3.13 e 3.9; mutanti non equivalenti uccisi 80/80 su 3.13 e 79/79 su 3.9, con le regole attive.
- **Progetto generale** in un documento condiviso, «Trading Brain — Progetto generale». Contiene:
  - obiettivi dell'utente e valutazione di Claude;
  - architettura e Gate 0–7 (i Gate 3–7 sono proposte);
  - calcolo dei trade necessari per validare una strategia;
  - proposta sulle regole personali, rischi, decisioni aperte;
  - prompt per i revisori esterni.
- Esportato in PDF per DeepSeek. Primo giro di domande all'utente in corso.

## 2026-11-13 · v1.21 (contro l'autoinganno; DA-26)

- **Autovalutazione di Claude**, chiesta dall'utente («stiamo procedendo come scienziati rigorosi?»). Problema principale: l'Out-of-Sample sui 3 anni (gli ultimi ~11 mesi) è già stato visto dall'utente e, a grandi linee, da Claude. Il sigillo impedisce di modificarlo, non di guardarlo.
- **Contromisure approvate dall'utente:**
  - il futuro (incubazione) come test finale;
  - più anni e un periodo vecchio di verifica (nuova **DA-26**, bloccante per il Gate 2);
  - seconda fonte di dati e costi veri prima di ogni risultato;
  - replica indipendente Claude/Gemini e regole decise prima;
  - «come lo sai?»;
  - niente nuova infrastruttura fino alla prima ipotesi testata.
- **Sigillo:** quello sui 3 anni con 70/30 è provvisorio.
- **Scaricamento Dukascopy:** timeout di lettura, connessioni chiuse e risposte troncate sono nuovi tentativi (TDD: `994373f` rosso, `42cf512` verde). Su Python 3.9 `socket.timeout` non è un `TimeoutError` e faceva fermare lo script sul Mac.
- **Utente:** circa 2 anni di trading, strategie passate non profittevoli. Le idee di partenza (Fibonacci e order block, anche insieme) diventano ipotesi da sigillare al Gate 3; i dettagli si scrivono prima di guardare i dati.
- **Percorso:** FTMO solo dopo una lunga incubazione su più conti demo gratuiti di broker diversi; nessuna data.

## 2026-11-13 · v1.22 (piano di diversificazione; DA-27, DA-28)

- **Richiesta dell'utente:** diversificazione centrale, più mercati, più backtesting, raccogliendo prima i dati come per l'oro.
- **Nuovo `governance/PIANO-DIVERSIFICAZIONE.md` (proposta):**
  - cosa cambia rispetto all'oro, verificato nel codice: scaricatore solo XAUUSD, backtester su un solo strumento, registro delle prove per strumento;
  - 6 regole: calendario comune, un mercato alla volta, mercati dichiarati prima, conteggio unico, correlazioni misurate, P-06 invariata;
  - mercati candidati e ordine, tempi stimati, dati oltre ai prezzi, fasi D0–D6.
- **Nuove decisioni aperte:** DA-27 (mercati e calendario comune) e DA-28 (registro unico e mercati dichiarati prima).
- **Documento del progetto:** nuova sezione «Diversificazione su più mercati».

## 2026-11-13 · v1.23 (rilievi di Gemini G-20261113-01: DSR, partizione per date, bande di prezzo)

- **Revisione critica di Gemini** (G-20261113-01). Claude ha letto solo il riassunto: il ramo non era su GitHub. Rilievi verificati sul codice e accolti; esiti in `collaborazione/da-claude/ESITI.md`.
- **Correzioni sul ramo `fix/dsr-e-partizione-date`,** autorizzate dall'utente, in TDD (`c74ca2b` rosso, `19b70de` verde):
  - DSR con la scala sqrt(V) di Bailey e López de Prado: prima, con N ≥ 2 prove, bocciava qualunque strategia;
  - partizione per date con embargo (`partizione_date.py`);
  - niente più 70/30; bande di prezzo per periodo;
  - controllo dei salti di scala.
- **Mutation testing:** nuovo `dati/tests/mutazioni_dsr_partizione.py`, 26/26 su Python 3.13 e 3.9. Al primo giro il mutante P11 (la verifica ignorava il sigillo) era sopravvissuto: aggiunto un test.
- **Divisione del lavoro in `LOCK.md`:** Claude corregge; Gemini prepara vettori di prova indipendenti per il DSR e rivede il ramo.
- **Merge su main solo con l'autorizzazione dell'utente,** dopo la revisione di Gemini.

## 2026-11-13 · v1.24 (revisione dura di Gemini sul ramo: 6 difetti corretti)

- **Revisione di Gemini** G-20261113-03 sul commit `2d16a46`. Claude ha riprodotto tutti i rilievi prima di correggerli; esiti in `collaborazione/da-claude/ESITI.md`.
  - G3-01: DSR con NaN = 1,0.
  - G3-02: verifica aggirabile declassando tutti i blocchi di verifica.
  - G3-03: buchi lunghi di giorno e picchi dentro la candela non fermavano.
  - G3-04: CSV scritto prima del controllo del nonce.
  - G3-06: record binari non validi.
  - G3-05 resta aperto (con DA-19 e DA-28).
- **Correzioni** in TDD: `d0c8c4d` rosso, poi verde.
- **Mutation testing:** 40 mutanti (14 nuovi), 40/40 su Python 3.13 e 3.9. Al primo giro il mutante P14 (ruoli presi dal commitment) era sopravvissuto: aggiunto un controllo sul sigillo dei blocchi declassati.
- **Collaborazione:** Gemini ha lavorato in un worktree separato senza toccare i file di Claude. I suoi rami sono stati pubblicati dall'utente.

## 2026-11-15 · v1.25 (mandato notturno: programma dei criteri di H-002, sigillo, quaderno delle ipotesi)

- **Ramo `feat/esecutore-h002`, NON unito a main** (merge solo con l'autorizzazione dell'utente, dopo le revisioni).
- **TDD:**
  - `ecbae88` rosso, `7cf50ae` verde: sigillo e registro delle prove, criteri generici, caricatore BID/ASK;
  - `c8ef3aa` rosso, `78f41e4` verde: esecutore di H-002 e prove su mercati inventati.
- **Mutation testing** (`laboratorio/tests/mutazioni_esecuzione.py`, 56 mutanti): primo giro 55/56 su Python 3.13 e 3.9. Il sopravvissuto E12 è ucciso da un test aggiunto (`fdf4afe`). Secondo giro intero: 56/56 su entrambe.
- **Nessun dato reale usato, nessuna richiesta a Dukascopy, nessun sigillo.** Scheda H-002 v3.1 invariata; ambiguità A1–A11 in `laboratorio/ipotesi/H-002-REVISIONI.md`.
- **Quaderno delle ipotesi** `laboratorio/ipotesi/QUADERNO-IPOTESI.md`: 10 idee dalla letteratura, senza dati; fonti incerte segnate.
## 2026-11-15 · v1.26 (replica indipendente di Gemini: 2 errori del simulatore di H-002 corretti)

- **Replica alla cieca di Gemini** (G-20261115-01, ramo `rev/gemini-replica-h002`): coincidenza su 25 configurazioni su 30. Due errori reali, riprodotti da Claude prima di correggerli:
  - D1: spread di riferimento dalla fine del range invece che dalle 08:30 (tocca solo la robustezza);
  - D2: once in virgola mobile, 49 invece di 50 ai bordi interi.
- **Correzione in TDD** sul ramo `fix/orb-replica-gemini`: `b26be54` rosso, poi verde. 46 test e 35/35 mutanti su Python 3.13 e 3.9.
- **Ambiguità nuove** A12–A14 (solo diagnostiche, o casi limite) in `laboratorio/ipotesi/H-002-REVISIONI.md`, R8. Scheda non toccata.
- **Merge su main solo con l'autorizzazione dell'utente.**

## 2026-11-15 · v1.27 (controlli strutturali, registro dei difetti, proposta v3.2)

- **Ramo `fix/orb-replica-gemini`:**
  - test contro lo sguardo al futuro (taglio dei dati) e di simmetria;
  - 8 casi scoperti segnalati da Gemini;
  - mutanti 40/40 su Python 3.13 e 3.9 (`cd7fdb9`).
- **`laboratorio/REGISTRO-DIFETTI.md`:** 22 difetti trovati dal 13/11, con gravità, scopritore e metodo. Dal 15/11 nessun difetto critico.
- **`laboratorio/ipotesi/H-002-v3.2-PROPOSTA.md`:** solo proposta.
  - Ambiguità A1–A14 da decidere.
  - 16 casi d'oro, ognuno legato a un test che passa.
  - Regola d'uscita per il sigillo: replica 100%, mutanti 100%, due revisioni di fila pulite, impronte anche del codice.

## 2026-11-15 · v1.28 (revisione R7 di Gemini sul programma dei criteri: 8 difetti corretti)

- **Gemini:**
  - conferma 30/30 sul simulatore corretto;
  - replica alla cieca del programma dei criteri: differenza 0 sui calcoli;
  - P1–P8 nei collegamenti fra sigillo, registro, sviluppo, verifica e riga di comando: 5 critici e 3 importanti.
- **Correzioni in TDD** (`6a29aa2` rosso, poi verde). Mutanti: programma dei criteri 70/70 (14 nuovi, di cui 5 di Gemini), simulatore 40/40, su Python 3.13 e 3.9.
- **Applicate in via prudenziale,** da ratificare dall'utente: A2, A3, A8 (fine provvisoria 31/10/2023) e A11 (finestra ancorata alla fine). Nuove proposte A19–A21.
- **Registro dei difetti:** #23–#32. È corretta la lettura del 15/11: la convergenza vale per il simulatore, non ancora per il programma dei criteri.
- **Prompt R11** per Gemini e ChatGPT; il prompt R9-bis non inviato è stato sostituito.

## 2026-11-15 · v1.29 (ChatGPT come Direttore generale della sicurezza)

- **Richiesta dell'utente:** ChatGPT non è più solo revisore, ma Direttore generale della sicurezza (DGS). Ruolo critico e costruttivo, mai compiacente, con tutta la documentazione.
- **Materiali in `collaborazione/da-claude/direttore-sicurezza/`:**
  - guida per l'utente;
  - istruzioni permanenti del Progetto ChatGPT (5.053 caratteri);
  - messaggio 1 (insediamento e ispezione generale);
  - messaggio 2 (revisione tecnica R11);
  - controllo della prima relazione da parte di DeepSeek;
  - indice dei documenti.
- **Cartella `collaborazione/da-chatgpt/`** per le consegne del DGS, archiviate senza modifiche.
- **`piano/PROGETTO-GENERALE-20261115.md`:** esportazione del documento condiviso «Progetto generale». Gli schemi dei gate e dell'architettura sono trascritti; le parti superate sono annotate.

## 2026-11-15 · v1.30 (secondo attacco di Gemini R11: nessuna scelta libera, codice sigillato)

- **Gemini R11:** 3 difetti critici, 4 importanti e 1 minore, di nuovo nei collegamenti.
- **Correzione di classe** (`d4a5dc9` rosso, `f248f8a` verde):
  - periodi, ripetizioni e seme fissi nel codice;
  - impronte del codice nel sigillo;
  - controllo dei giorni feriali vuoti;
  - impronta dei dati e stessa cache fra sviluppo e verifica;
  - esito della verifica nel registro;
  - copertura minima 90% dei confronti (A23, in via prudenziale).
- **Stato:** 229 test verdi più 77 del Guardian; mutanti 40/40 e 89/89 su Python 3.13 e 3.9.
- **Registro dei difetti** #33–#40; proposta v3.2 con A22–A25 e le posizioni di Gemini su A12–A21.

## 2026-11-15 · v1.31 (incidente del sigillo: blocco tecnico e controllo della cache)

- **Incidente del 14/11** (difetto #41): H-002 eseguita sui dati veri dello sviluppo prima del sigillo. Registrato in `H-002-REVISIONI.md`. Revisione esterna del nucleo statistico archiviata in `collaborazione/da-revisori-esterni/` (contiene risultati sullo sviluppo).
- **Blocco tecnico** (`0d4a4b9` rosso, `7d2fc71` verde): il caricatore controlla il sigillo anche nello sviluppo.
- **Controllo d'integrità della cache** (`dati/pipeline/controlla_cache.py`, `ddc5f88` rosso, poi verde). Conta, anno per anno:
  - giorni senza file, feriali vuoti, file illeggibili o troncati, giorni corti;
  - temporanei rimasti dopo uno spegnimento.

  Mai prezzi. Test 8/8; mutanti 11/11 su Python 3.13 e 3.9 (al primo giro 9/11: aggiunto un test con un problema alla volta).

## 2026-11-15 · v1.32 (registro degli impegni anticipati)

- **Nuovo `governance/IMPEGNI-ANTICIPATI.md`:** impegni scritti prima di vedere un risultato, da confrontare dopo con la scelta effettiva. Non sono regole operative, non sono sigilli, non entrano in N.
- **IA-01 (utente, 14/11):** vantaggio minimo che sceglierebbe oggi, 0,15 R per trade, fissato prima del «banco di taratura del motore». La soglia operativa resta quella della scheda H-002 v3.1.

## 2026-11-15 · v1.33 (stato dei dati sul Mac e scaricatore solo-cache)

- **Controllo della cache sul Mac** (eseguito dall'utente):
  - BID storico fino al 07/06/2009, poi niente fino al 12/11/2023;
  - ASK storico quasi assente (fermo il 01/01/2005 per un errore HTTP);
  - nessun file illeggibile, nessun temporaneo; 10 giorni corti, tutti festività;
  - scaricamento fermo dallo spegnimento del Mac.
- **Riserva di verifica oggi:** 1.155 giorni feriali su 4.912 (23,5%), finché lo storico non è completo.
- **Nuovo `dati/pipeline/scarica_cache.py`** (`b59eb0f` rosso, poi verde):
  - scarica solo nella cache da una data a un'altra, senza attese sui giorni già presenti, senza CSV e senza prezzi;
  - registro CSV per giorno, scritto subito su disco;
  - tre esiti distinti: 404, risposta vuota, guasto (richiesta 1 di DGS-04);
  - controlla ogni file prima di salvarlo e lo forza su disco; si ferma su un errore HTTP sconosciuto.
- **`dukascopy.richiesta_http`:** stessa politica di nuovi tentativi; `scarica_http` invariato.
- **Prove:** test 30/30 su Python 3.13 e 3.9; mutanti 12/12. Al primo giro un mio test usava l'attesa vera e bloccava il mutante W12: corretto.

## 2026-11-15 · v1.34 (scaricatore: errori HTTP isolati non bloccano più tutto)

- **Perché:** l'ASK storico si è fermato il 01/01/2005 con un errore HTTP. Non è il difetto «404 confuso con la risposta vuota» della richiesta 1 di DGS-04: il 404 era già gestito. È un altro codice 4xx (lo dirà il registro), su cui lo scaricatore si fermava per progetto. Un solo giorno rifiutato avrebbe bloccato tutto (difetto #46).
- **`scarica_cache.py --continua-su-http`** (`f35ad7b` rosso, poi verde):
  - l'errore si registra come `http-<codice>`;
  - il giorno resta **senza file**, quindi «mancante» per `controlla_cache`, mai «nessun dato»;
  - si va avanti; fermo dopo 20 errori HTTP di fila (blocco vero);
  - alla fine codice d'uscita 5 se ci sono stati giorni in errore.
  - Senza l'opzione il comportamento è quello di prima.
- **Difetto #45 (mio):** il test della riga di comando faceva una richiesta vera a Dukascopy, perché la funzione di richiesta era fissata alla definizione. Corretto, e il test verifica che la risposta finta sia stata usata.
- **Prove:** test 33/33 per lo scaricamento (11 di `scarica_cache`, 22 di `dukascopy`); 250 test su `dati` e `laboratorio` e 77 su Guardian, verdi su Python 3.13 e 3.9 con la rete bloccata; mutanti 20/20 su entrambe le versioni (8 nuovi, W13–W20).

## 2026-11-15 · v1.35 (censimento di Gemini, patch di tb-proposte, riconteggio indipendente)

- **Censimento di Gemini archiviato** (`collaborazione/da-gemini/G-20261115-03-…`), con la lettura di Claude: riserva intatta secondo Gemini; «non decidibile» nato da una riclassificazione retroattiva (passo 2986); esplorazione **E-003** registrata e contata in N.
- **Patch di `tb-proposte` verificata** (impronta ricostruita da `1fec51c`, uguale a quella sul Mac) e archiviata, **non applicata**: allenta tre criteri dopo i numeri e permette di riprovare sugli stessi dati.
- **H-002:** decisione dell'utente «parcheggiata per ora»; condizione d'uscita proposta da Claude, in attesa della risposta.
- **Nuovo `governance/censimento/riconta.py`** (`29fc8ff` rosso, poi verde): riconteggio indipendente dalle trascrizioni JSONL di Antigravity e di Claude Code e dai log dei task.
  - Conta tutti gli strumenti, non solo `run_command`; riconosce le esecuzioni anche come `(cd x; python3 …)`, `/usr/bin/python3`, script di shell e input a processi aperti.
  - Il controllo principale: uscite con **date della riserva** (anche negli URL di Dukascopy, con i mesi da 0) e **numeri con la forma di un prezzo**.
  - Stampa solo conteggi, passi, ore, date ed estratti dei comandi con i prezzi mascherati; non conserva il testo delle uscite.
- **Prove:** test 7/7 su Python 3.13 e 3.9; mutanti 12 uccisi su 12 non equivalenti (Z12 equivalente: il testo delle uscite non è mai conservato, ora garantito da un test e dal mutante Z13). Provato sulle trascrizioni di questa sessione: 2 segnalazioni, entrambe falsi allarmi (date di un mercato inventato, festività inglesi), come previsto per un controllo che segnala e lascia il giudizio a una persona.

## 2026-11-15 · v1.36 (condizione d'uscita di H-002, primo riconteggio sul dump)

- **H-002:** approvata dall'utente la condizione d'uscita dal parcheggio: solo su dati successivi al 12/11/2026, sigillata prima, contata in N; mai rieseguita sullo sviluppo.
- **Censimento:** primo riconteggio indipendente sul dump di Gemini: confermate le 16 esecuzioni sui dati veri, tutte sullo sviluppo; 18 passi in più trovati con una rete più larga, tutti innocui. Il controllo completo sulle trascrizioni originali resta da fare sul Mac.
- **`CONTINUITA.md`:** in testa, lo stato del 15/11 sera e le azioni in corso.

## 2026-11-16 · v1.37 (riconteggio chiuso, IA-02)

- **Censimento delle esecuzioni chiuso:** riserva 2005 → 31/10/2023 intatta per trascrizioni (Gemini e Claude Code sul Mac), letture di file e CSV su disco; 19 segnalazioni di `riconta.py`, tutte falsi allarmi. Limite: ciò che l'utente ha guardato a mano.
- **IA-01:** l'utente non ricorda data e riferimento: resta una dichiarazione senza prova di anteriorità.
- **IA-02 (nuovo, vincolante per H-003 e successive):** R medio netto ≥ +0,15 R per trade, deciso prima di qualsiasi idea di H-003. Da decidere nella scheda di H-003, prima dei dati: soglia sulla stima o sul limite inferiore dell'intervallo.

## 2026-11-16 · v1.38 (lavoro notturno: mandato R12-bis, potenza di IA-02, registro della riserva)

- **Mandato R12-bis per Gemini** (`collaborazione/da-claude/PROMPT-R12-BIS-GEMINI.md`): regole dopo l'incidente (nessun dato vero, cache e scaricamento intoccabili, commit con identità propria, elenco completo dei comandi); bersagli: programma dei criteri, `scarica_cache.py`, `riconta.py`.
- **Calcolo di potenza per IA-02** (`laboratorio/studi/potenza_soglia.py`, documento `studi/risultati/potenza_IA-02.md`): regola sulla stima o sul limite inferiore; con circa 450 trade il limite inferiore ucciderebbe quasi ogni idea, con circa 2.500 diventa sensato. Proposta: stima nello sviluppo, limite inferiore nella riserva. Test 5/5 su 3.13 e 3.9, mutanti 8/8.
- **Registro della riserva di verifica** (`laboratorio/esecuzione/riserva.py`, richiesta 3 di DGS-04), **presentato per ratifica**: prenotazione, autorizzazione atomica prima della lettura dei dati (contatore j, N globale, quota α_j = α_tot/[j(j+1)]/m), rilascio, quarantena, parte protetta con sblocco esplicito, esito; lo stato si ricostruisce rigiocando gli eventi e un file manomesso è rifiutato. Test 15/15 su 3.13 e 3.9 (`68a2146` rosso), mutanti 24/24 dopo 4 test aggiunti (V02, V16, V19, V24 sopravvissuti al primo giro: buchi nei test, non nel codice). Le regole di spesa (α totale, scelta delle finestre, parte protetta) restano decisioni dell'utente.
- **Modello di scheda per H-003** (`laboratorio/ipotesi/MODELLO-SCHEDA-H-003.md`), da approvare: origine e contaminazione al §0, IA-02 nello screening e nella verifica (regola da scegliere), uscite solo in avanti (DGS-03), N con i tagli esplorativi, tre esiti solo con risoluzione su dati nuovi, casi d'oro e regola d'uscita per il sigillo obbligatori.

## 2026-11-16 · v1.39 (difetto #47: scrittura su disco affidabile anche su macOS)

- **Cosa è successo:** il Mac si è spento durante lo scaricamento; alla ripartenza 20 giorni già scaricati (novembre–dicembre 2009) non erano in cache e sono stati riscaricati. Nessun dato sbagliato è entrato, ma la garanzia «scritto e forzato su disco» non valeva su macOS.
- **Correzione** (`c49da94` rosso, poi verde): `_forza` usa `F_FULLFSYNC` dove c'è (macOS) e ripiega su `fsync`; dopo lo spostamento atomico si forza anche la cartella; il registro CSV usa la stessa funzione.
- **Prove:** test verdi su 3.13 e 3.9 (con la rete bloccata); mutanti 24/24 su entrambe le versioni (W21–W24 nuovi).
- **Effetto sullo scaricamento in corso:** nessuno; usa ancora la versione di prima (worktree `tb-scarica`). La correzione vale dal prossimo avvio. A fine scaricamento `controlla_cache` deve risultare pulito: un file vuoto o rovinato lasciato dallo spegnimento si vedrebbe lì.

## 2026-11-16 · v1.40 (R12-bis: giudizio e correzioni dello scaricatore)

- **R12-bis di Gemini integrato** (`3ad6d77`): tutte le sonde riprodotte da Claude con la rete bloccata; difetti #48–#58 nel registro; B-04 respinto con motivo (`H-002-REVISIONI.md`, sezione R12-bis). La regola d'uscita per il sigillo resta a zero giri puliti.
- **Scaricatore corretto** (`3b0c744` rosso, poi verde):
  - #52: `Retry-After` letto anche come data; illeggibile o passato: attesa crescente normale;
  - #58: `attesa` e `apri` di `richiesta_http` risolte alla chiamata (la causa della richiesta in rete accidentale di Gemini);
  - #54: codice vero della risposta (204 resta «vuoto-204»); codici diversi da 200, 204 e 404 trattati come errori; `--pausa` negativa: codice 2;
  - #53: alla ripresa ogni file in cache è decodificato; uno rovinato si mette da parte (`.<giorno>.rovinato`) e si riscarica; uno buono senza riga si registra («in-cache-non-registrato»);
  - #55: `--riprova-vuoti` richiede di nuovo i giorni feriali salvati vuoti.
- **Prove:** 43 test (scaricatore e Dukascopy) verdi su 3.13 e 3.9, con la rete bloccata; mutanti 37/37 su entrambe le versioni (W25–W37 nuovi; W01, W02, W09, W15, W24 riallineati al codice nuovo).
- Lo scaricamento in corso sul Mac usa ancora la versione di prima: la nuova vale dal prossimo avvio.
- **Riconteggio corretto** (`123d227` rosso, poi verde; #56, #57):
  - argomenti letti da qualunque campo della chiamata; ogni record che non è testo dell'utente o del pianificatore conta come uscita, e così un formato sconosciuto;
  - esecuzioni anche come `bash x.sh` (anche dentro il JSON), `source`, `./binario`, awk, perl, node e sottoagenti;
  - date anche come 03/01/2005 (due letture), 03.01.2005, 2005.01.03, 20150615, timestamp in secondi o millisecondi, percorsi Dukascopy senza BID/ASK; trovato e corretto anche un difetto di Claude nella regola dei percorsi (non distingueva le maiuscole: `backup/2015/05/15` letto con i mesi da 0);
  - prezzi con virgola, separatore delle migliaia, fino a 4 decimali, da 100 a 9.999;
  - dei campi con contenuti (file scritti, sostituzioni, prompt) si stampa solo il nome.
- **Prove:** 14 test verdi su 3.13 e 3.9; nuovo script permanente `governance/censimento/mutazioni_riconta.py`, 29/29 su entrambe le versioni (4 sopravvissuti al primo giro: buchi nei test, chiusi). Sulle trascrizioni di Claude le segnalazioni passano da 2 a 13: è il prezzo di una rete più larga.

## 2026-11-16 · v1.41 (R12-bis: programma dei criteri corretto, mutanti validi)

- **Programma dei criteri** (`dce72ee` rosso, `774573d` verde):
  - #48: le impronte coprono tutto il codice `brain` che l'esecutore può eseguire, ricavato dagli import (anche dentro le funzioni) e dagli `__init__.py`: 23 file invece dei 7 scritti a mano; il caricatore, chiamato senza impronte, ricontrolla dal disco i file registrati al sigillo;
  - #49: un giorno feriale è completo solo con almeno metà dei minuti della sessione di Londra (08:00–16:45); vigilie tollerate. **Soglia provvisoria**, da confermare con i conteggi dei minuti della cache vera (solo conteggi);
  - #50: un solo calendario (`dati/pipeline/calendario.py`) per il caricatore e `controlla_cache`, con 26/12, Lunedì dell'Angelo e i giorni spostati di 1/1 e 25/12;
  - #51: il registro delle prove deve continuare la versione su git (`ANCORA_GIT`): **va committato dopo ogni esecuzione**; varianti con nomi esatti (suffisso solo per la robustezza); `--ora` nel formato del registro; alla verifica si ricalcola l'impronta dei dati dello sviluppo.
- **Errori di Claude trovati facendo:** un test anti-frode del progetto ha fermato una scorciatoia sugli orari (`.replace(tzinfo=…)`) nel codice di `Retry-After`: corretto il codice. Mutanti non validi contati come uccisi (#59): corretti gli script.
- **Prove:** 306 test (dati, laboratorio, censimento) e 77 di Guardian verdi su 3.13 e 3.9; mutanti tutti uccisi su entrambe le versioni: esecuzione 111/111 (22 nuovi), scaricatore 37/37, riconteggio 29/29, controllo della cache 11/11, simulatore 40/40, DSR e partizione 44/44.
- **Regola d'uscita per il sigillo:** contatore dei giri puliti a zero (R12-bis ha trovato difetti importanti). Prossimo giro: R13.

## 2026-11-16 · v1.42 (difetto #60: un solo scaricamento per cartella)

- **Cosa è successo:** sul Mac giravano due scaricamenti insieme (il primo, creduto spento con il Mac, era vivo). Uno è uscito con codice 1 senza lasciare traccia nel log; l'altro (versione vecchia) era ancora attivo.
- **Correzione** (`42bd2ec` rosso, poi verde): blocco esclusivo su `<cache>/.scarica.lock`; un secondo scaricamento sulla stessa cartella esce con codice 2 e non fa richieste.
- **Correzione di una conclusione precedente:** la perdita di 20 giorni (v1.39, #47) è spiegata con più probabilità dai due processi in contemporanea. La correzione `F_FULLFSYNC` resta, come protezione.
- **Prove:** test verdi su 3.13 e 3.9; mutanti 39/39 su entrambe (W38, W40 nuovi; W39 tolto perché equivalente: chiudere il file libera comunque il blocco).

## 2026-11-16 · v1.43 (pacchetto redatto e messaggio 3 per il DGS)

- **Nuovo `governance/esporta_redatto.py`** (`4760f10` rosso, `186352f` verde; richiesta DGS-10, difetto #43): esporta il contenuto esatto di un commit, sostituisce nei file di testo le stringhe date al lancio (non scritte nel repository) e i nomi utente nei percorsi del Mac, scrive `MANIFEST.tsv` con le impronte prima e dopo, e si ferma se un dato resta in un file o nel nome di un file. Test 6/6 su 3.13 e 3.9, mutanti 12/12 (X05 e X11 sopravvissuti al primo giro: buchi nei test, chiusi).
- **Pacchetto `trading_brain_dgs05.zip`** dal commit `5b405f4`: 357 file, 26 redatti; SHA-256 `7319c67b990cdeb2…`. Ricontrollato in modo indipendente dallo strumento: nessun nome, utente, email, nome del computer o percorso personale; «stipendio» compare solo come voce che resta fuori dal repository, senza cifre.
- **Messaggio 3 al DGS** (`collaborazione/da-claude/direttore-sicurezza/5-MESSAGGIO-3-PARERI.md`): aggiornamento da DGS-04 e tre pareri per il titolare (soglia IA-02, regole della riserva, modello di scheda) più il controllo del pacchetto.

## 2026-11-16 · v1.44 (notte: chiusura della corsa R13 e log dei tentativi dello scaricatore)

- **Corsa dei mutanti su 3.13 dopo le correzioni R13:** 289/295 al primo giro; i 6 vivi (#71) erano buchi dei test, chiusi in TDD (`46eea94` rosso): ora ogni controllo dell'ancora git scatta DA SOLO con il suo messaggio, i minuti fuori sessione non riempiono i terzi, la potenza fuori dominio dà il nostro errore.
- **Log dei nuovi tentativi (richiesta dell'utente, pomeriggio del 16/11):** `dukascopy.richiesta_http` accetta `annota` e scrive una riga per ogni NUOVO tentativo (motivo: codice HTTP o tipo di errore di rete, attesa in secondi); lo scaricatore la collega al log con il giorno e il lato. Comportamento invariato; il registro CSV resta com'è (ha già il conteggio dei tentativi; cambiare le colonne romperebbe la continuità dei CSV in corso). Mutanti nuovi W42, W43.
- Corsa completa di convalida (3.13: scaricatore, esecuzione, DSR; poi tutta la 3.9) lanciata in sottofondo; esiti nel prossimo aggiornamento.

## 2026-11-17 · v1.45 (notte: strumenti per la fine dello scaricamento, convalida R13)

- **Corsa dei mutanti su 3.13 dopo le correzioni R13 e il log dei tentativi:** scaricatore 42/42, esecuzione 170/170, DSR e partizione 44/44 (più controllo della cache 11/11, riconteggio 31/31, simulatore 40/40 nella corsa precedente). Corsa completa su 3.9: ancora da fare.
- **`laboratorio/studi/taratura_completezza.py`** (`361fd5e` rosso, poi verde): per tarare le soglie PROVVISORIE di completezza (#49, #63) sui conteggi veri della cache: minuti in sessione e per terzo, percentili, giorni sotto una griglia di soglie, vigilie a parte, chiusure note escluse. Solo conteggi e date, mai prezzi. Mutanti TA01–TA06 6/6 (TA01 vivo al primo giro: mancava una festività CON dati; test aggiunto).
- **`controlla_cache --ask`**: confronto BID/ASK sullo stesso periodo (giorni con il file da un lato solo, vuoti da un lato solo), codice d'uscita 1 se non allineati. Mutanti Q12–Q16, 16/16.
- **Revisione notturna a occhi freschi** (revisore separato) su dati e governance: 13 rilievi, da riprodurre e smistare (vedi il prossimo aggiornamento). La revisione del nucleo del laboratorio è stata interrotta due volte dal limite d'uso: da riprendere.

## 2026-11-17 · v1.46 (notte: fuga nel pacchetto DGS-05, revisione notturna integrata)

- **#72, critico, errore mio:** il pacchetto `trading_brain_dgs05.zip` conteneva il nome dell'utente dentro uno ZIP annidato (4 file), e il mio controllo indipendente non apriva gli archivi. Corretto `esporta_redatto.py` (`1573ad7`): 7 codifiche, NFC/NFD, maiuscole, archivi rifiutati salvo esclusione dichiarata. Pacchetto rigenerato: `trading_brain_dgs05b.zip` (commit `1573ad7`, 364 file, 27 redatti, 2 archivi esclusi e dichiarati, SHA-256 `ccf54d6b…`), scansione indipendente anche degli archivi: pulito. **Il vecchio pacchetto non va inviato.**
- **Revisione notturna (dati e governance), 13 rilievi:** riprodotti uno per uno; veri corretti in TDD come #73–#84 (test rossi `34a4048`, `8757279`; correzioni `37fde1e`); 1, 2, 9 già chiusi in #72; 11 respinto in parte con il motivo nel REGISTRO-DIFETTI; 13 respinto per la parte sulla lettura della risposta.
- **Conseguenza da non nascondere:** quattro difetti del riconteggio (#75 comandi su più righe, #78 date compatte, #80 uscite con soli prezzi, #81 `toolUseResult`) toccano il censimento G-20261115-03 («riserva intatta»). La conclusione **va riconfermata** rilanciando il riconteggio corretto sul Mac.
- **#85** (revisore del laboratorio): completezza per minuti distinti (`cb34b05` rosso, `67ff7a6`).
- Mutanti: riconteggio 46/46, controllo della cache 20/20 (Q19 scartato prima come NON VALIDO dal controllo di validità: sintassi rotta, riscritto), scaricatore 48/48, su 3.13 e 3.9; X21 manuale sull'esportazione. Corsa completa su 3.9 di tutti gli script: in corso.
- **Revisione del nucleo del laboratorio (ripresa dopo l'interruzione), 14 rilievi:** registrati come #86–#94, **APERTI**. Riprodotti da Claude: #86 (verifica ripetuta con un secondo registro o un ramo nuovo) e #89 (la mia correzione #85 era incompleta). Gli altri sono riprodotti dal revisore su una copia e vanno riprodotti da Claude prima di correggerli. Non corretti stanotte: è finito il tempo concesso (fino alle 9). R14 bloccato.

## 2026-11-17 · v1.47 (pomeriggio: correzione dei difetti del laboratorio)

- **Riprodotti da Claude prima di correggere:** #87 (bytecode preparato: «AMBIENTE OK» con il codice dell'attaccante eseguito) e #88 (sysconfig falso), su 3.13 e 3.9, in una copia di `brain` (`1e6240f`). Un mio primo test di #88 era sbagliato (il modulo avvelenato si fermava da solo, il test passava per il motivo sbagliato): riscritto con copie funzionanti, come l'attacco del revisore.
- **Correzioni in TDD:** #86 (`69a82b5` rosso; registro canonico, verifica cercata in tutta la storia git, N massimo della storia), #87 e #88 (`7940914`), #89 (decodifica: minuti allineati e non ripetuti; la mia #85 era incompleta), #90 in parte (un solo esito, dopo la verifica), #91 (controllo dell'ambiente prima degli esiti), #93 (testa della riserva ricontrollata), #94 a, c, e.
- **Conseguenza pratica:** con #87 il programma si ferma se in `brain` ci sono cartelle `__pycache__` (create da esecuzioni senza `-B`). Prima di ogni esecuzione vera: cancellarle. Nel container ne ho cancellate di vecchie (file generati, ignorati da git).
- **Test modificati, dichiarati:** S7 in `test_esecuzione` ora registra la verifica prima dell'esito (#90); il test #85 della cache ora si aspetta un file non valido (#89).
- **Mutanti nuovi:** N35 (riscritto), N37–N52, P14, P15, W50, W51. Corsa completa su 3.13 e 3.9 in corso.- **#94 d** (`870225c` rosso, `975e942`): il fuso di Londra è confrontato con la regola europea dell'ora legale, giorno per giorno sui due periodi, prima di ogni esecuzione. Scritto in una copia di lavoro separata mentre girava la corsa dei mutanti, poi riportato sul ramo. Un mio test sbagliato corretto prima del commit: Dublino ha gli stessi orari di Londra e non è un errore.
- **#94 b:** opzioni in DA-31, nessuna scelta.
- **Mutanti del controllo della cache:** Q11 si era staccato dalla riga che avevo cambiato con #85 (lo script l'ha segnalato: «la sostituzione compare 0 volte»), riagganciato; Q21 dichiarato equivalente dopo #89. 20/20 su 3.13 e 3.9. Scaricatore 50/50 e riconteggio 46/46 su entrambe le versioni.

## 2026-11-17 · v1.48 (pomeriggio: riconteggio, BANCO-02, lanciatore)

- **Riconteggio corretto sul Mac** (`riconta2`, `riconta3`): 112 segnalazioni, tutte classificate per origine; nessuna dalla cache vera. **La riserva resta intatta** per tutto ciò che è contabile (`governance/censimento/RICONTEGGIO-20261117.md`). Passo 3360 confermato innocuo da Gemini (cartella temporanea, cache sintetica, dati veri esclusi). Lo strumento ora indica l'origine di ogni uscita (`60fa2de` rosso, `e3eeb08`; mutanti Z48–Z52, 51/51 su 3.13 e 3.9; due vivi al primo giro, Z49 e Z51, erano buchi dei miei test).
- **BANCO-02 di Gemini** (commit `0c65580` su `rev/gemini-banco02`): #86–#91 riprodotti tutti in modo indipendente su `296b014`. Rilanciati da Claude sul codice corretto, con il registro canonico: #86, #87, #88, #89 e #91 RESPINTI. #90 RIUSCITO, ed era atteso: una voce di sviluppo scritta a mano non si può impedire in un file locale (limite dichiarato).
- **#95, critico, errore mio:** gli output di BANCO-02 mostravano il codice avvelenato ESEGUITO anche quando l'attacco era respinto. Le mie correzioni #87 e #88 controllavano dopo gli import. Riprodotto, poi corretto con il lanciatore `brain/laboratorio/esecuzione/avvio.py`. Il comando documentato cambia:
  `python3 -I -S -B brain/laboratorio/esecuzione/avvio.py --modalita … --rapporto …`
- **Test modificati, dichiarati:** i test con il controllo dell'ambiente simulato dichiarano l'avvio dal lanciatore; il test del comando documentato ora cerca il lanciatore.
- **Mutanti nuovi:** N55–N61. La corsa del laboratorio è stata fermata e rilanciata sul codice finale.
- **D-24 (decisione del titolare):** modello di minaccia della regola d'uscita: contano i rilievi E e M a costo basso; prima della verifica un giro su tutte le manomissioni e la decisione sulla protezione del ramo. Aggiornati la proposta v3.2 §C, il modello di scheda H-003 §11, la scheda di stato e il mandato R14.

## 2026-11-17 · v1.49 (sera: R14 di Gemini integrato)

- **R14 di Gemini:** 1 critico (R14-01) e 4 importanti (R14-02…05), più minori. Riprodotti da Claude R14-01 (cartella `statistics/` con `__init__.pyc`) e R14-02 (Python di Apple, simulato con `PYTHONPYCACHEPREFIX`). Tutti corretti in TDD come #96–#104.
- **Regola nuova dell'esportazione redatta:** solo testo UTF-8, ogni altro file rifiutato salvo esclusione dichiarata. Più semplice e più robusta delle firme degli archivi.
- **Test modificati, dichiarati:**
  - nel test dell'esportazione non c'è più un binario nel repository di prova;
  - il bytecode d'attacco va sempre in `__pycache__`;
  - un mio test della storia parziale era costruito male: il clone non indicava il ramo. Corretto e controllato al contrario: fallisce sul codice vecchio.
- **Contatore dei giri puliti:** resta a zero.
- **Corsa completa dei mutanti:** in corso sul codice finale.
- **DGS:** il DGS si era fermato a DGS-04 (archivio di `83c8956`); il messaggio 3 e i pacchetti `dgs05` e `dgs05b` non sono mai stati inviati (quindi la fuga #72 non è mai uscita). Preparati il messaggio 4 di riallineamento e il pacchetto `trading_brain_dgs06.zip` (commit `c5ca93d`, SHA-256 `58d29429…`, 369 file, 29 redatti, due zip esclusi; ricontrollato in modo indipendente, nessun residuo).
- **Corsa completa dei mutanti sul codice finale (17/11 sera):** esecuzione 213/213 su 3.13 e 3.9 (205 nella corsa completa, 8 riagganciati o coperti e rifatti a parte; N57 dichiarato equivalente), simulatore 40/40, DSR 44/44, riconteggio 53/53, controllo della cache 20/20, scaricatore 50/50. Errore mio registrato come #105 (mutanti staccati dalle mie correzioni). 366 test verdi su 3.13 e 3.9.

## 2026-11-17 · v1.50 (pomeriggio, titolare assente: strumenti di contorno e preparazioni)

Nulla di questo tocca il candidato `8e51ce9` su cui lavora R15.

- **Rendiconto dell'intersezione BID/ASK e dei buchi** (`laboratorio/studi/intersezione_bid_ask.py`; test rossi `ff…` poi `577887c`). Richiesta del DGS (DGS-05 P5).
  - Per seduta: minuti comuni validi (BID e ASK presenti, ASK ≥ BID su apertura e chiusura, confronto solo interno), solo BID, solo ASK, comuni non validi, mancanti, conteggi per terzo, buco più lungo con i bordi, stato dei file per lato.
  - Per anno: conteggi e percentili, più una griglia DIAGNOSTICA di soglie, dichiarata come non decisione.
  - Solo conteggi e date: un test e un mutante (IX14) provano che nessun prezzo esce, nemmeno nel JSON.
  - **Errori miei, trovati prima del commit del codice:**
    - un conto sbagliato in un test (10 minuti mancanti nel primo terzo lo portano al 94,3%, sotto il 95%);
    - 5 mutanti vivi su 16 al primo giro su 3.13: i test non coprivano l'ASK sotto il BID solo in apertura, l'esclusione per la sola quota della seduta, la cartella ASK mancante e gli stati per anno; IX14 era progettato male (non inseriva prezzi).

    Test rafforzati e dichiarati come scritti dopo i mutanti; IX14 riscritto.
- **Bozza del modello H-003** con le integrazioni P3 del DGS e DA-31 (`laboratorio/ipotesi/MODELLO-SCHEDA-H-003-BOZZA-P3.md`). **NON applicata:** è la decisione 5 del titolare. Ogni punto è marcato [DOC] o [METODO]. L'affermazione «stop prima del target nella stessa barra, come H-002» è stata controllata su `H-002-ORB-v3.md` (riga 85) e su `orb_londra.py` (righe 231–239).
- **Pilota del collaudo IA-02** (`laboratorio/studi/collaudo_ia02.py`; test rossi poi codice).
  - Contiene tre metodi (ingenuo, HAC Newey–West con regola dei ritardi fissata, bootstrap a blocchi mobili), il generatore AR(1) stazionario, i limiti di Clopper–Pearson e 4 celle impegnate.
  - Riproduce i riferimenti analitici del DGS (F = 1,664691 e 2,991111; tassi 6,4371% e 12,8551%).
  - **NON eseguito con le repliche vere:** è la decisione 4 del titolare.
  - **Errore mio:** nella risposta 7 avevo stimato «qualche ora di calcolo»; misurato, il pilota completo richiede qualche minuto. Corretto.

## 2026-11-17 · v1.51 (pomeriggio: R15 di Gemini)

- **R15 consegnato alle 15:03** (`6509a00`, integrato con un merge: solo la cartella di Gemini).
  - Candidato `8e51ce9` e ambiente dichiarati.
  - **Verifica di R14:** tutte le correzioni chiuse.
  - **Taratura su 80 mercati inventati:** 0/20 promozioni senza vantaggio; 2/20 con vantaggio debole; 16/20 e 17/20 con vantaggio medio e forte.
  - Rilievi:
    - #106, importante dubbio: un mio test sul Python di Apple;
    - #107–#111, minori nel perimetro.
- **#106 corretto (solo test):** il caso «senza -B» si salta, dichiarandolo, dove `-I` implica già `-B`; il controllo della cartella esterna del bytecode diventa un test a sé. Sul Python di Apple il mutante N63 diventa **equivalente** (lì `-B` non può mancare): dichiarato.
- **#108, misura:** il rendiconto dell'intersezione conta a parte i minuti con estremi incrociati (mutanti IX17, IX18), così i dati veri diranno quanto conta il rilievo.
- **Minori #107, #109, #110, #111 nel codice sigillato: NON corretti.** Il titolare aveva chiesto di non toccare `8e51ce9`. Proposte in `collaborazione/da-claude/PROPOSTA-MINORI-R15.md`.
- **Contatore:** 0 su 2. R15 diventa il **primo giro pulito** se il titolare esclude i due casi «dubbio» (#106 è un difetto di un test, #108 una scelta di metodo).
- **DGS-06 ricevuto (sera):** controllo riga per riga della risposta 7, ricalcoli indipendenti e quattro bozze (DA-31 completa, testi P3, pilota a 12 celle, procedura per l'ordine delle finestre). **Errata di Claude** registrata in fondo alla risposta 7: arrotondamenti per difetto, conclusione «da +0,25 R» troppo forte, «non passa mai» sbagliato, stima dei tempi insufficiente. Le bozze del DGS sono proposte: nessuna applicata.


## 2026-11-17 · v1.52 (sera, su delega del titolare: minori di R15 e pilota nel disegno del DGS)

- **Delega:** il titolare ha scritto «per le domande che mi hai fatto fai quello che ritieni più utile». Scelte di Claude, tutte reversibili dal titolare:
  - **minori #107, #110, #111 corretti prima di R16** (TDD: test rossi `6f8fd86`, codice `303890b`; mutanti K15a–K15d, W52). Nuovo candidato per R16: `303890b`. #109 resta registrato (scelta di metodo, non un errore del codice).
  - Nei test, **due chiamate allo screening ora passano la copertura in modo esplicito**: prima si appoggiavano al valore predefinito sbagliato (1,0) di #107. La pipeline vera la imposta sempre (`esegui_h002`). Dichiarato.
  - **R15 NON conta come primo giro pulito: lettura stretta di D-24.** #106 era un errore in un mio test; dichiararlo innocuo andrebbe a mio vantaggio (conflitto d'interessi). Il titolare può ribaltare la scelta. **Contatore: 0 su 2.**
  - **Ordine delle finestre, DA-31, modello H-003: NON toccati.** Restano al titolare.
- **Pilota del collaudo IA-02 nel disegno del DGS (DGS-06 §2c)** (`laboratorio/studi/pilota_ia02.py`; test rossi `616c428`, poi codice).
  - 12 celle: gaussiane iid, AR(1) ρ = 0,25, conteggi casuali con componente comune, perdite rare. D = 1.000; HAC di Bartlett con L = 6; bootstrap circolare a blocchi ℓ = 10 con intervallo basic, B = 3.999; M = 3.000.
  - **Differenza dichiarata dal disegno:** niente PCG64 di NumPy (il progetto usa solo la libreria standard). I flussi vengono da un SHA-256 della stessa tupla (master, fase, cella, replica, componente).
  - **È SVILUPPO del metodo, non certificazione:** la scelta di metodo, margine e soglia va poi validata su repliche nuove (fase diversa).
  - **Costo misurato** in tempo di CPU: circa 0,13 s per replica, quasi tutto bootstrap. Totale circa 4.700 s, circa 20 minuti su 4 processi.
  - **Errori miei nei test:**
    1. Il test rosso del quantile bootstrap usava dati con blocchi tutti uguali (periodo 5, blocco 10): tutte le medie coincidevano e i ranghi non venivano provati davvero. Ho aggiunto, dopo il codice, un caso con medie diverse (dichiarato).
    2. In quel caso aggiunto avevo scritto l'indice 97 per il rango 97 (giusto: 96). L'ha fermato il test stesso; ho corretto il test, non il codice.
    3. Nessun test controllava come si classificano promozioni, bocciature e coperture di una cella. Ho aggiunto, dopo il codice, un confronto col calcolo a mano su casi scelti perché contengano ogni esito (dichiarato).
  - Mutanti PI01–PI20 in `mutazioni_esecuzione.py`, modulo di test nella SUITE.
    4. Prova rapida dei mutanti PI sul solo modulo del pilota: **PI05, PI09 e PI20 sopravvissuti, tutti per test deboli miei.** Il test dei conteggi non guardava la componente comune; nel test HAC a mano K medio valeva 1, quindi K̄² = K̄; Z era confrontato con sé stesso. Aggiunti tre controlli dopo i mutanti (dichiarato): varianza di S nei giorni con K = 3, caso HAC con K̄ ≠ 1, valore di Z. Ora la prova rapida li uccide tutti e 20; la corsa ufficiale con la SUITE completa segue.
- **Dati (sul Mac del titolare, sera):**
  - **Scaricamento BID finito** (08/06/2009 → 11/11/2023): 3.914 giorni già in cache, 1.356 scaricati, 0 errori http, 0 rovinati, 0 «404»; 1 file trovato in cartella ma non registrato (il giorno del riavvio dell'11/02/2020), ora registrato.
  - **Controllo `controlla_cache` sul BID 2005-01-01 → 2023-11-11: ESITO PULITO.** Nessun giorno senza file, nessun feriale vuoto, nessun file illeggibile, nessun temporaneo rimasto. Le chiusure note vuote sono 1–3 per anno. I 30 giorni «corti» visti sono vigilie e festività (Venerdì Santo, 2 gennaio, 26 dicembre). Solo conteggi: nessun prezzo letto né stampato.
  - **ASK in corso:** circa il 22% (al 07/02/2009), con rallentamenti di Dukascopy (HTTP 503) gestiti dai tentativi.

## 2026-11-17 · v1.53 (notte: protocollo DGS-07 adottato e impegnato)

- **DGS-07 ricevuto**: protocollo deterministico per scegliere (fase 1) e validare (fase 2) il metodo del test IA-02. **Il titolare l'ha adottato «così com'è» (D-25).** DGS-06 e DGS-07 sono archiviati senza modifiche in `collaborazione/da-chatgpt/`.
- **Impegno prima della lettura** (`laboratorio/studi/IMPEGNO-PROTOCOLLO-IA02.md`, commit `4f076c4`): impronte, versione del pilota, ambiente, serializzazione dei semi, matrice, soglie, e attestazione di chi ha visto cosa.
  - **Dichiarazione di Claude:** durante i test ha visto piccoli conteggi della fase 0 (40 repliche, B = 99, celle 2, 3, 7). Per DGS-07 la fase 1 resta quindi **sviluppo** e l'impegno non si descrive come anteriore a ogni lettura. La fase 2 è prospettica.
  - **Errore mio, per omissione:** nel messaggio 5 al DGS avevo scritto «nessuno ha ancora visto i risultati» senza dichiarare quei conteggi di fase 0.
- **#112 (errore mio):** il bootstrap del pilota accettava un intervallo di ampiezza nulla, contro DGS-06 §2c. Il mio test rosso si aspettava proprio quel valore e io avevo adattato il codice al test invece che al disegno. L'ha fatto emergere DGS-07 §2a.3. Corretto in TDD (`069e09a` → `4883dd9`).
- **Rendiconto del protocollo** (`laboratorio/studi/protocollo_ia02.py`, TDD):
  - conteggi E, P, B, I per metodo × margine × cella;
  - Clopper–Pearson unilaterale (riproduce i valori del DGS: 60/3.000 e 248/12.000);
  - dieci controlli e classifica della fase 1;
  - verdetto della fase 2, che esegue da sola l'inventario dei semi e i 216 confronti fra flussi.
- **Pilota:** salva i limiti grezzi per replica con l'impronta della propria versione e può girare con un solo metodo. Un test prova che ordine delle celle e numero di processi non cambiano il file.
- **Mutanti:** PI21–PI25 e PR01–PR27. Nella prova rapida è sopravvissuto PI24: nessun test vedeva un errore salvato come intervallo finto. Ho aggiunto il test dopo il mutante (dichiarato).
- **Corsa dei mutanti su 303890b interrotta:** si è fermata al limite di tempo (circa 2,5 ore) senza risultati, perché avevo fatto girare insieme Python 3.13, Python 3.9, il pilota e i test su 4 processori. Errore di pianificazione mio. Rilanciata in sequenza, con l'uscita riga per riga.

## 2026-11-18 · v1.54 (notte: collaudo IA-02 eseguito secondo DGS-07)

- **Riavvio del contenitore (23:30 circa):** si sono fermati la corsa dei mutanti e la prima corsa della fase 1, che non aveva scritto nulla e quindi non è stata vista da nessuno. Tutto era già su GitHub. Rilanciata la fase 1 nella versione che salva i limiti grezzi (impegno §4).
- **Fase 1** (3.000 repliche, 8 candidati): ammissibili solo HAC e bootstrap con Δ = 0,05. **Vince il bootstrap** per la somma delle promozioni (421 contro 416), a parità sul minimo. Candidato congelato e pubblicato prima della fase 2 (`7ac484e`).
- **Fase 2** (12.000 repliche nuove, solo il candidato): **CONFERMATO NEL DOMINIO DEL PILOTA**. 10 controlli su 10; semi 720.000/720.000 distinti; 0 segnalazioni su 216 confronti fra flussi.
- **Osservazioni di Claude** (impegno §6 e §8), da portare al DGS e al titolare:
  1. La regola «U_CP ≤ 0,025» esclude un metodo tarato esattamente: serve un tasso vero intorno al 2% o meno. Si poteva dedurre prima dei risultati.
  2. Il margine è imposto dalla cella delle perdite rare.
  3. Con Δ = 0,05 a 1.000 sedute la potenza è circa 3% a +0,20 R e 53–72% a +0,30 R.
  4. Fra bootstrap e HAC hanno deciso 5 promozioni su circa 420.
- **Roadmap:** riscritta (`piano/ROADMAP-20261117.md`), con il controllo dei passaggi.
  - Archiviato il dossier del DGS del 17/11, che mancava.
  - Errata: il Gate 1 era scritto «chiuso» ma è configurato e NON riconciliato (rilievo G-20261113-01, l'ha notato il titolare). P-11 e P-14 sono già confermate.
- **Conto per i costi:** la demo MT5 non è disponibile per la società europea di FP Markets, né dal sito né dall'app. Il titolare ha creato una demo MT4 Raw. Opzioni da riprendere: conto MT5 Raw reale a saldo 0 in sola lettura (consigliata, con password «investor»), demo MT4 o demo cTrader. Nessun dato del conto è registrato qui.

## 2026-11-18 · v1.55 (notte: mutanti completi sul candidato)

- **Mutanti, corsa completa sulla punta del ramo** (perimetro identico a `303890b`), una versione di Python alla volta:
  - `mutazioni_esecuzione`: su 3.13 la prima corsa ha dato 295/298;
  - su 3.9: 133/133 più 164/164, cioè 297 su 297.
- **I 3 casi della corsa su 3.13, tutti miei:**
  - **PI15** non valido: la correzione di #112 aveva cambiato la riga che il mutante cercava (stesso tipo di errore di #105). Riallacciato.
  - **PI10** sopravvissuto: dopo #112 il controllo `V > 0` è ridondante. **Dichiarato equivalente**, con il motivo scritto nello script.
  - **K15c** sopravvissuto: il test di #110 accettava qualunque ValueError, e l'elenco vuoto ne produceva uno lo stesso più avanti. Il test ora controlla il messaggio. K15c non era mai stato verificato prima, perché le corse su `303890b` si erano interrotte.
  - Dopo le correzioni: 14/14 su K15 e PI1x, sia su 3.13 sia su 3.9.
- **Altri script, tutti al 100% su 3.13 e su 3.9:** scaricatore 51/51 (con W52), controllo della cache 20/20, riconteggio 53/53, ORB 40/40, DSR e partizione 44/44.
- **Messaggio 6 al DGS** pronto (`collaborazione/da-claude/direttore-sicurezza/9-MESSAGGIO-6-RISULTATI-IA02.md`): risultati delle fasi 1 e 2, osservazioni, richiesta di opzioni per il titolare.

## 2026-11-18 · v1.56 (mattina: R16 di Gemini integrato)

- **R16 integrato e verificato sul codice** (`H-002-REVISIONI.md`, sezione R16). Nuovi difetti #113–#115, tutti minori.
  - #113 e #115: test deboli di Claude, corretti; mutanti IX19, CO12 e PI26 uccisi 3/3 su 3.13 e 3.9.
  - #114: iteratore in `criteri.verifica`, nel perimetro; aperto, opzioni al titolare.
- **Contatore D-24: 1 su 2.** R16 è il primo giro pulito, da confermare dal titolare per il caso di #112, fuori perimetro.
- **ASK:** al 30/12/2011 la mattina del 18/11, circa 37%. **Errata di Claude:** la stima «10–12 ore» del 17/11 era troppo ottimista; a questo ritmo, con molti 503 di Dukascopy, servono ancora circa 1,5–2 giorni.
- **Osservazione per il titolare:** i rapporti di Gemini contengono percorsi locali del Mac con il nome dell'utente (anche nei giri precedenti). I file di Gemini non si modificano (D-11). Proposta: nel prossimo mandato chiedere di scrivere `~` al posto del percorso completo. L'esportazione per il DGS li redige già.

## 2026-11-18 · v1.57 (mattina: decisioni del titolare, #114 corretto)

- **Decisioni del titolare:**
  - D-26: #112 non conta per D-24, contatore **1 su 2**;
  - D-27: #114 si corregge subito;
  - D-28: percorsi con `~` nei mandati a Gemini;
  - D-29 e D-30: trascritte DA-26 (partizione) e DA-29 (obiettivi), che erano decise ma figuravano solo fra le aperte.
- **#114 corretto in TDD** (test rosso nel commit delle decisioni, codice in `e476a9a`): `criteri.verifica` legge `anni` una volta sola.
  - Nuovo mutante K15e; K15c riallacciato al testo nuovo.
  - Mutanti di `criteri.py`: **33/33 su 3.13 e su 3.9**.
  - **Nuovo candidato per R17: `e476a9a`.** Rispetto a `303890b` nel perimetro cambia solo `criteri.py` (due righe).
- **Messaggio 6 al DGS:** il titolare l'ha incollato in ChatGPT; si attende DGS-08.

## 2026-11-18 · v1.58 (DGS-08 ricevuto)

- **DGS-08** archiviato in `collaborazione/da-chatgpt/DGS-20261118-08-riscontro-ia02.md`. Concorda con selezione e verdetto della fase 2 (ricalcoli indipendenti); elenca ciò che resta attestato da Claude (impegno §9).
- **Errata di Claude:** l'osservazione «un metodo tarato non può passare; nessuno l'ha scritto» era sbagliata due volte. Passare è improbabile, non impossibile (4,14% in fase 1, 0,099% in fase 2), e la prudenza era scritta in DGS-07 §2a.7. È la seconda volta che esagero in questo modo: lo stesso errore del «non passa mai», già corretto in DGS-06.
- **Opzioni per la regola futura di IA-02 (DGS-08 §4c), decisione del titolare:**
  1. bootstrap con Δ = 0,05 così com'è;
  2. più sedute;
  3. famiglia di strategie senza perdite rare;
  4. nuovo protocollo.
  Nessuna richiede di riaprire il verdetto.
- **Regole di spesa (DGS-08 §4d):** spiegate con l'esempio di α = 5%; restano da decidere.

## 2026-11-18 · v1.59 (strategie esterne e GBPJPY)

- **D-31:** il titolare sceglie il metro severo in verifica (opzione A di DGS-08).
- **Il titolare sta analizzando strategie con ChatGPT, anche su GBPJPY.** Claude ha segnalato tre punti:
  1. **Grafici di GBPJPY** solo dal 15/11/2023 in poi, come per l'oro, e censimento di quanto già visto: altrimenti la riserva di GBPJPY si brucia.
  2. **Conflitto di ruolo:** il DGS non dovrebbe giudicare il metodo di strategie che ha contribuito a progettare. Opzioni al titolare: un altro revisore (DeepSeek o Gemini) per quelle schede, oppure il DGS fuori dalla progettazione.
  3. **GBPJPY è un mercato nuovo:** servono DA-27, scaricamento, stesse date dell'oro e adattamento degli strumenti.
- **Rischio delle strategie pubblicate:** l'autore le ha provate quasi certamente sugli anni che per noi sono riserva.
- **Messaggio 7 al DGS** pronto (`collaborazione/da-claude/direttore-sicurezza/10-MESSAGGIO-7-STRATEGIE-E-GBPJPY.md`).
- **Separazione dei ruoli, primo passo:** il titolare analizza le strategie in una **chat separata** di ChatGPT; il messaggio 7 va nella chat del DGS, con la nota sulla memoria fra chat. Nella chat delle strategie il titolare incolla le regole: dati e grafici solo dal 15/11/2023, provenienza di ogni idea, regole meccaniche, nessun ruolo di revisione. In attesa: elenco degli anni di GBPJPY già guardati.

## 2026-11-18 · v1.60 (Mac instabile: copia di sicurezza dei dati veri)

- Il Mac del titolare si spegne anche con la batteria carica. **Lo scaricamento ASK però non si è mai fermato**: stessi processi 6113 e 6114 di ieri, al 02/02/2013 circa. Il secondo avvio è stato respinto da «GIÀ IN CORSO»: la protezione contro due scaricamenti ha funzionato.
- **Copia di sicurezza di `brain/dati/reali/`:** `dati_reali_20261118.zip`, 136 MB, SHA-256 `0aec0b91f6a6f1633b301572261ebef534f626c4af488acc8f41f19e10d14113`. Fatta dal titolare con zip, senza aprire i file.
- **Procedura prima e dopo l'assistenza:** `piano/PROCEDURA-ASSISTENZA-MAC.md`. Claude la richiama quando il titolare porta il Mac in assistenza.
- **Copia dei dati fuori dal Mac:** il titolare ha copiato `dati_reali_20261118.zip` nel proprio cloud. **Diagnosi software:** macOS 14.5 (maggio 2024), modalità risparmio energetico sempre attiva, nessuna app che limita la carica. Prossimi passi: risparmio energetico «Solo con batteria», aggiornamento di macOS, nuovo avvio dello scaricamento ASK, controllo di «Low Power Sleep» nei giorni successivi.

## 2026-11-18 · v1.61 (DGS-09: idee pubblicate, GBPJPY, ruoli)

- **DGS-09** archiviato (`collaborazione/da-chatgpt/DGS-20261118-09-idee-pubblicate-gbpjpy-ruoli.md`).
- **Fatto importante, segnalato dal DGS:** nella chat del DGS è arrivato un riassunto del lavoro che il titolare sta facendo nella chat delle strategie (il video su GBPJPY). La memoria di ChatGPT passa informazioni fra le chat, quindi **due chat separate non bastano** per una revisione cieca. Proposte del DGS: progetti distinti con memoria limitata al progetto, oppure chat temporanea; per le schede che richiedono cecità, un revisore che non le ha progettate.
- **Istituiti** su proposta del DGS:
  - registro della provenienza delle idee (`laboratorio/ipotesi/PROVENIENZA-IDEE.md`), prima riga retrospettiva P-001 per il video su GBPJPY;
  - censimento dell'esposizione a GBPJPY (`governance/censimento/CENSIMENTO-GBPJPY.md`).
  Entrambi da completare dal titolare.
- **GBPJPY** resta pianificazione finché non si chiude la base sull'oro (sequenza in 6 passi, DGS-09 §2a). D-31 vale per GBPJPY solo con una corrispondenza motivata al dominio collaudato; se cambia una condizione materiale (quota, durata, stress), serve una giustificazione o un collaudo specifico.
- **Mac aggiornato a macOS 14.8.9 (23J631)** il 18/11 pomeriggio. Prima, gli installatori di app già installate o mai installate sono stati spostati nel Cestino; le app restano. Un primo controllo di Claude sulle app installate era sbagliato (`ls` con due percorsi dava «manca» anche per app presenti): fermato prima di qualunque azione e corretto. **Scaricamento ASK ripartito** (nuovi processi) dal 30/05/2013, con il primo tentativo in URLError subito dopo il riavvio; i tentativi successivi lo gestiscono.
- **Costi del broker, primo passo (Gate 1, DA-25):** il titolare è entrato in MT5 con il conto Raw reale a saldo 0, in sola lettura. Specifiche di XAUUSD.cyr registrate in `dati/costi/SPECIFICHE-FPMARKETS-XAUUSD-20261118.md`:
  - commissione 6 USD per lotto all'ingresso, da confermare con un estratto conto;
  - margine pari a una leva 1:20;
  - spread istantaneo di 0,40 USD.
  Lo spread per ora del giorno richiede l'esportazione dei tick dalla versione desktop di MT5.
- **Strumento dei costi del broker** (`dati/pipeline/costi_tick.py`, TDD: test rossi `b38d426`, poi codice): legge i tick esportati da MT5 desktop, calcola lo spread per ora UTC e per la sessione di Londra e il costo in R per diverse distanze dello stop. **Rifiuta l'intero file se contiene un tick anteriore al 15/11/2023** (riserva, D-29) e non stampa prezzi. Mutanti CT01–CT12: con lo script del controllo della cache, **32/32 su 3.13 e 3.9**.
- **Messaggio 8 al DGS:** il file allegato non era arrivato a ChatGPT; il titolare incolla le parti (A) e (B) in due messaggi. **Incoerenza mia nella bozza del modello H-003:** le sezioni D (metodo «da scegliere») ed E (soglie +0,15) sono anteriori a D-31 e non le avevo riallineate quando ho aggiunto G–J. Segnalata al DGS con richiesta di testo allineato (+0,20 / +0,10, bootstrap).

## 2026-11-19 · v1.62 (R17 in corso: correzioni anticipate)

- **#117:** due test deboli di Claude in `protocollo_ia02`, trovati da Gemini in R17 (M-R17-02, M-R17-03). Corretti con due test dichiarati; mutanti PR28 e PR29, uccisi su 3.13 (PR20–PR29: 10/10).
- **Script dei mutanti** (`mutazioni_esecuzione`, `mutazioni_scarica_cache`, `mutazioni_controlla_cache`): ora **stampano ogni esito appena è pronto**. Prima accumulavano tutto e stampavano solo alla fine: in R17 la corsa di Gemini con un solo processo è andata in timeout senza stampare nulla, e l'ha dovuta dividere in quattro blocchi. Difetto pratico rilevato da Gemini.
- **Scaricamento ASK:** fermato con codice 3 (molti 503 di Dukascopy sul 29/09/2013), a 4.290 file. Rilanciato con un ciclo che riprova ogni 30 minuti solo per il codice 3.
- **Batteria:** nessun «Low Power Sleep» dopo l'aggiornamento (ultimo il 18/11 alle 13:37), con il registratore attivo.
- **Verifica:** PR20–PR29 10/10 anche su 3.9. Gli script modificati funzionano: CT01–CT09 9/9 e W5x 3/3 su 3.13, con ogni esito stampato appena pronto.

## 2026-11-19 · v1.63 (DGS-10: revisione del modello di scheda H-003)

- **DGS-10** archiviato (`collaborazione/da-chatgpt/DGS-20261119-10-revisione-modello-h003.md`). Il modello A+B richiede correzioni prima del sigillo. **Incoerenza principale nel §8:** D, E e I potrebbero dare verdetti diversi alla stessa prova. Proposta: una sola definizione del metro (I) e una sola tabella dei verdetti (E). Testi sostitutivi pronti per A–J. Classificazione [DOC]/[METODO] clausola per clausola.
- **Errore di Claude segnalato dal DGS:** nella bozza (sezione I) avevo scritto «la quota scende all'1,25% per una seconda variante **o una seconda apertura**». È sbagliato: con α = 5% e a = α/[j(j+1)m], l'1,25% corrisponde a j = 1 e m = 2 (due varianti nella prima apertura), mentre una seconda apertura (j = 2, m = 1) dà lo 0,8333%. Avevo confuso i due casi.
- **Decisioni del titolare aperte** (DGS-10 §4 e §5):
  - DA-31, due stati o tre stati, con la tabella delle priorità;
  - politica di riesame del «non decidibile»;
  - regola dello screening;
  - minimi e anni valutabili (D).
- **Ordine consigliato dal DGS:** subito G, H, F; prima del sigillo della prima scheda, I e le decisioni; dopo il sigillo, screening, poi compatibilità e prenotazione.
- **Mac (19/11, notte):** quarta ibernazione e terza con lo stesso schema, ripresa dal registratore: a batteria 90% → 12% in un minuto, dopo l'aggiornamento di macOS. **Diagnosi: batteria guasta (hardware).** Assistenza da programmare dopo la consegna di R17 e la copia finale dei dati (`piano/PROCEDURA-ASSISTENZA-MAC.md`). Il ciclo di scaricamento ASK è sopravvissuto.
- **D-33:** strategie in pausa finché la macchina non è finita. **Errore di priorità di Claude:** avevo preparato prompt per catalogare le operazioni dell'autore prima di aver chiuso l'infrastruttura, contro l'ordine concordato e contro DGS-09. Il titolare l'ha fermato.

## 2026-11-19 · v1.64 (audit globale e messaggio 9 al DGS)

- **Audit globale** su mandato del titolare, in sola lettura (`collaborazione/da-claude/AUDIT-GLOBALE-TRADING-BRAIN-E-ROADMAP.md`, commit `a77c7c6` e `1f61536`). Durante l'audit nessun altro file è stato modificato: questa voce di registro è scritta dopo la consegna.
- **Rischi principali:**
  1. Potenza del metro D-31 contro gli obiettivi del titolare: circa 24% a +0,25 R con 1.000 sedute, in un'approssimazione normale dichiarata come stima.
  2. Il criterio D-31 non è nel codice della verifica sigillata (`criteri.verifica` controlla «R medio netto > 0»).
  3. False promozioni con perdite rare fuori dal dominio collaudato: 11,7% su un esempio inventato.
- **Altri rilievi:**
  - i file di conteggio di N sono tre;
  - il ciclo di revisioni non ha una «definizione di fatto»;
  - Guardian, journal e previsioni non sono mai stati usati;
  - la documentazione di continuità è vecchia.
- Questi rilievi **non sono ancora nel REGISTRO-DIFETTI**: si assegnano con le decisioni del titolare.
- **Errore trovato nella seconda lettura:** avevo proposto la riconciliazione del G0 sulla demo senza dire che la demo è MT4, mentre le specifiche dei costi sono del conto MT5. Corretto nel rapporto.
- **Messaggio 9 al DGS** (`direttore-sicurezza/12-MESSAGGIO-9-AUDIT-GLOBALE.md`): richiesta di controverifica dei sei punti, con ricalcolo autonomo della potenza e di 0,998^1000.

## 2026-11-19 · v1.65 (documento unico delle decisioni)

- **`governance/DECISIONI-DA-PRENDERE-20261119.md`:** otto decisioni aperte per finire la macchina, con le opzioni e il consiglio di Claude. **Nessuna è decisa:** spettano al titolare.
  1. Definizione di fatto e collocazione del criterio D-31.
  2. DA-31 e politica dei «non decidibili».
  3. Screening.
  4. Minimi e anni.
  5. Regole di spesa.
  6. Metro contro obiettivi.
  7. Custodia dei dati.
  8. Pilastri fermi.
- **Omissione dell'audit, trovata da Claude preparando le decisioni:** il registro consuma le date per calendario e per tutti i mercati. Con 4.912 giorni feriali nella riserva e D = 1.000 sedute, **bastano circa 4 verifiche in tutto il progetto**. Con α_j = 5%/[j(j+1)], la potenza a +0,30 R scende da circa 72% (1ª apertura) a circa 39% (4ª), come stima. Le quote dalla 2ª apertura non sono collaudate. Aggiunta come punto 9 al messaggio 9 del DGS.
- **Incoerenza segnalata:** con 1.000 sedute (circa 4 anni) il criterio «ultimi 5 anni positivi» non si può valutare senza anni parziali (già indicato in DGS-10 §6); le opzioni sono nella decisione 4.

## 2026-11-19 · v1.66 (decisioni D-34 … D-40)

- Il titolare ha deciso sul documento unico: **1-A** (D-34), **2-B-y** (D-35, chiude DA-31), **3-C con +0,25 R** (D-36), **4-A** (D-37), **5-A** (D-38), **7-A** (D-39), **no alla 8** e **la 6 dopo il DGS** (D-40).
- Per la 2 e la 3, le precisazioni (riesame «y» e soglia +0,25 R) sono state chieste da Claude con una domanda esplicita: il titolare aveva risposto solo «2 b» e «3 c».
- **Lavoro tecnico che ne segue (D-34):** modulo nuovo per il criterio D-31 con i tre esiti, lo screening D-36 e i minimi D-37, in TDD; registro unico di N; poi la prova generale a vuoto.

## 2026-11-19 · v1.67 (modulo del verdetto D-31)

- **`laboratorio/verdetto/verdetto_d31.py`** (D-34, fuori dal perimetro sigillato), in TDD: test rossi `e9231cb`, poi il codice.
  - **Tre esiti** con la tabella delle priorità di DGS-10 §4 (D-35).
  - **Minimi** di D-37: 1.000 sedute, 300 trade, 200 sedute con trade.
  - **Screening** di D-36: media > +0,25 R, L > 0, potenza ≥ 50%.
  - **Veto per blocchi**: soglia e minimo li fissa la scheda.
  - **Metro di riferimento collaudato:** `pilota_ia02.intervallo_bootstrap`, con impronta congelata `717e5599…`. Il modulo si rifiuta di calcolare se il pilota cambia.
- **Verifica:**
  - 32 test verdi su 3.13 e 3.9;
  - mutanti VD01–VD46 con `tests/mutazioni_verdetto.py`: **45/46 su 3.13 e 3.9**. VD13 è dichiarato equivalente.
- **Difetto #118:** tre errori miei nei test rossi, corretti prima della consegna.
- **Precisazione su D-36 (da confermare dal titolare):** i confronti stretti valgono per la media (> +0,25 R) e per il limite (> 0); la potenza è «≥ 50%», come scritto nella decisione.
- **Restano**, dall'elenco D-34:
  - il registro unico di N;
  - la clausola sulle code;
  - i tipi epistemici nei rapporti;
  - il collegamento all'esecutore;
  - la prova generale a vuoto;
  - i 2 giri di revisione del modulo.

## 2026-11-19 · v1.68 (DGS-11: controverifica dell'audit)

- **DGS-11** archiviato (`collaborazione/da-chatgpt/DGS-20261119-11-controverifica-audit.md`, nome del titolare sostituito).
- **Riscontro di Claude:** `collaborazione/da-claude/RISCONTRO-DGS-11.md`. Tutti i numeri del DGS sono confermati.
- **Errore di Claude, confermato e corretto:** l'11,7% di false promozioni dell'audit (rischio n. 3) era in gran parte un **artefatto del generatore**: vincite tutte uguali, più un intervallo di ampiezza circa 1e-13 accettato per arrotondamento. Rifatto con B = 3.999 e vincite realistiche: 0/300 con code di −20 R, 5% con −50 R. Errata aggiunta in testa all'audit; difetto #119 aperto.
- **Errore di metodo dell'audit**, accettato (DGS-11 §8): ho giudicato la macchina intera con le proprietà di un solo criterio.
- **Nuove decisioni per il titolare** (riscontro §5):
  - (a) metro contro obiettivi, con le opzioni A6 e A7 aggiunte dal DGS;
  - (b) testo della clausola sulle code;
  - (c) regola per il difetto #119;
  - (d) prova «manuale contro assistito» nella roadmap.
- **Il DGS non aveva:** il punto 9 del messaggio 9 e le decisioni D-24 … D-40. Da mandare con la prossima richiesta.

## 2026-11-19 · v1.69 (D-41: dossier sulla fonte P-001, prima parte)

- **Rete:** con l'approvazione del titolare, aggiunti `www.youtube.com` e `youtubei.googleapis.com` agli indirizzi permessi dell'ambiente. yt-dlp è autorizzato dal titolare per elenchi e sottotitoli.
- **Elenchi completi** dei tre canali (2.446 elementi, solo metadati) in `laboratorio/ipotesi/fonti/p001/`.
- **Sottotitoli bloccati dal controllo anti-bot di YouTube** sulle richieste dal cloud: non aggirato. Proposto un comando da lanciare sul Mac.
- **`laboratorio/ipotesi/DOSSIER-FONTE-P001.md`:** canali, percorso dichiarato e incoerenze, conteggio delle 111 operazioni dichiarate di Brad Trades (perdite mostrate nel 29–34% dei casi, dimensioni cresciute di circa 10 volte, importi solo in dollari), modello di business e incentivi, stile del canale, metodo (concetti ICT/SMC), che cosa la fonte può dare e che cosa no.
- **Nessuna scheda e nessuna prova.**

## 2026-11-19 · v1.70 (decisioni D-42 … D-44; #119 corretto; linee guida della prova di utilità)

- **Decisioni del titolare sul riscontro a DGS-11:**
  - (a) **D-42:** obiettivo +0,25 R con potenza 50%, metro invariato;
  - (b) **D-43:** clausola sulle code come esposizione verificabile in R; modifica il punto 3 di D-34;
  - (c) **D-44:** delegata a Claude, intervalli sotto 1e-9 R invalidi;
  - (d) il titolare chiede prima le linee guida: `piano/LINEE-GUIDA-PROVA-UTILITA.md`.
- **#119 corretto** nel modulo del verdetto, in TDD. Mutanti VD01–VD48: **47/48 su 3.13 e 3.9**, VD13 equivalente dichiarato.
- **Errore mio nello script dei mutanti:** VD05 non trovava più il testo dopo la modifica della riga. Corretto e ucciso.

## 2026-11-19 · v1.71 (messaggio 10 al DGS; correzione di un conteggio)

- **Messaggio 10 al DGS** (`direttore-sicurezza/13-MESSAGGIO-10-RISERVA-DECISIONI-VERDETTO.md`). Contiene:
  - la capienza della riserva, cioè il punto 9 non arrivato;
  - le decisioni D-24 … D-45;
  - la specifica del modulo del verdetto;
  - la proposta che i **casi a risposta esatta** della prova generale a vuoto li scriva il DGS, che non ha scritto l'esecutore (DGS-11 §7).
- **Correzione di un mio errore di conteggio.** In v1.67 e in chat avevo scritto «32 test» per il modulo del verdetto. Erano 30 allora e sono **31** oggi, con il test di #119.

## 2026-11-19 · v1.72 (copia di sicurezza della chat)

- Su richiesta del titolare, Claude ha consegnato **due copie della chat** (12/11 → 19/11/2026, 22:35 UTC). Contengono dati personali, quindi stanno **fuori dal repository**: il titolare le custodisce nel suo cloud.
  - **Copia leggibile:** 566 messaggi del titolare, 1.007 risposte di Claude e 2 riassunti automatici. SHA-256 `b0b6226f…5837`.
  - **Copia completa grezza** (`.jsonl.gz`, 49 MB). SHA-256 `d07fef9a…ee`.
- Le decisioni, i registri e i documenti restano comunque su GitHub, a ogni passo.

## 2026-11-20 · v1.73 (visione multi-mercato e ricerca di fonti)

- **`laboratorio/ipotesi/fonti/RICERCA-FONTI-20261120.md`:** ricerca di fonti oltre P-001 (accademiche, campioni certificati, test indipendenti), valutate con i criteri del dossier. **Nessuna idea registrata:** la scelta è del titolare.
  - Una prova contraria pertinente: il test meccanico indipendente del «Silver Bullet» ICT, anche su GC (oro), è negativo.
  - Il fixing di Londra cambia regime nel 2015, dentro la riserva.
- **`piano/VISIONE-FABBRICA-MULTIMERCATO.md`:** su richiesta del titolare, visione da «strategia singola» a «fabbrica di ricerca multi-mercato».
  - Le «circa 4 verifiche» valgono per la riserva di **un** mercato; ogni mercato ha la sua.
  - La demo in avanti è un campo di prova illimitato; lo storico fa da primo filtro.
  - Portafoglio di molti sistemi semplici.
  - **La definizione di fatto (D-34) NON si allarga:** il motore generico è una fase successiva.
- **Controllo di progetto (ricerca nel codice), primo esito:**
  - neutri rispetto al mercato: `verdetto_d31.py`, `riserva.py`, `sigillo.py`;
  - **`caricatore.py` non è neutro:** il controllo di qualità usa una sessione di Londra fissa (8:00–16:45) e importa una funzione dal simulatore di Londra. Da rendere parametro alla fase del secondo mercato; non si tocca ora (perimetro sigillato, corretto per l'oro).
- **Errore mio corretto prima di pubblicare:** nella prima stesura della visione avevo scritto che i pezzi erano «già quasi tutti neutri» senza averlo verificato. La ricerca nel codice ha trovato l'eccezione del caricatore; il documento è stato corretto.

## 2026-11-20 · v1.74 (correzione della visione: il costo della prova in avanti è il tempo)

- **Su domanda del titolare («in che senso?»), Claude corregge una propria esagerazione** nella visione multi-mercato. Aveva scritto che la demo in avanti è «un campo di prova illimitato».
  - È **pulita** e **non si consuma**, ma arriva un giorno alla volta: il suo costo è il **tempo**.
  - Stime con il test di Wald e 15–20 trade al mese: circa 5–7 mesi per un vantaggio di circa +0,30 R; 1,5–2 anni o più per circa +0,10 R.
  - Il vantaggio è il **parallelismo**.
- **Aggiunta la distinzione fra:**
  - **prova in avanti simulata:** automatica, sui dati nuovi di ogni giorno, senza conto né ordini, per molte strategie;
  - **demo con ordini sul broker:** solo per le migliori, per la fedeltà d'esecuzione (DA-29).
- **Le prove in avanti si contano in N** come le altre.

## 2026-11-20 · v1.75 (D-34 punto 2: registro unico di N nel verdetto)

- **Accertato.** Il percorso della verifica sigillata usa già il solo registro canonico `registro_prove.json` (sigillo ed esecutore). Il DSR di `criteri.verifica` riceve N come argomento. I registri di Binario B sono usati solo da `DSRCalculator` quando viene istanziato, cosa che la verifica non fa: sono inerti.
- **Modulo del verdetto, in TDD** (test rossi `c5ee654`, poi il codice):
  - `contesto_prove(registro)` legge N dal registro canonico, con l'impronta SHA-256 del file letto;
  - rifiuta i registri ereditati di Binario B, un registro assente o malformato, e un registro cambiato durante la lettura;
  - `verdetto` riporta `contesto_prove` e `quota`, e **rifiuta ogni quota diversa dal 2,5%** (D-31: un'altra richiede un collaudo);
  - test statico: né il verdetto né il perimetro di esecuzione leggono `trial_registry` o istanziano `DSRCalculator`.
- **Verifica:** 38 test verdi su 3.13 e 3.9; mutanti VD01–VD57 **56/57 su 3.13 e 3.9**, VD13 equivalente dichiarato.
  - Durante la scelta dei mutanti ho aggiunto un caso di test (una sottoclasse di float) per VD55: dichiarato.
- **DA-28:** i registri di Binario B sono dichiarati eredità; resta aperta la ratifica di N unico su tutti i mercati (D-46).
- **Domanda aggiunta al messaggio 10 per il DGS** (punto 5): il ruolo di N nel verdetto di H-003, dopo che D-37 ha tolto il DSR dai requisiti.

## 2026-11-20 · v1.76 (D-34 punto 4: rapporto del verdetto tipizzato)

- **Modulo del verdetto, in TDD** (test rossi `9f6f4c5`, poi il codice).
  - `voci_rapporto(v)` dà ogni numero con **tipo** (MISURA, DERIVATO, STIMA, IPOTESI, REGOLA), **incertezza** e **fonte**:
    - sedute, trade e sedute con trade: MISURA;
    - media del campione: DERIVATO, esatto sul campione;
    - N dal registro: MISURA, con l'impronta;
    - soglie e quota: REGOLA (D-31, D-38);
    - vantaggio della strategia: **STIMA** con l'intervallo e il metodo, oppure **NON STIMABILE**.
  - **Misure, derivati e regole prima della stima** (MODELLO-EPISTEMICO §4).
  - `rapporto(v)` dà il testo, chiuso da «Esito della regola, non una raccomandazione a operare: la decisione resta del titolare (D-14)».
- **Risolve, per il verdetto, il rilievo I2 dell'audit:** un «R medio» stampato come fatto, mentre è una stima.
- **Verifica:** 45 test verdi su 3.13 e 3.9; mutanti VD01–VD69 **68/69 su 3.13 e 3.9**, VD13 equivalente.
  - Un test aggiunto per il mutante VD68 (riga dei casi a filo nel testo): dichiarato.
- **Resta da fare:** i rapporti dello screening e degli altri strumenti; il collegamento all'esecutore.

## 2026-11-20 · v1.77 (D-34 punto 3: clausola sulle code nel modello H-003)

- **`MODELLO-SCHEDA-H-003.md` §5:** applicata la clausola **«Esposizione alle code»** (D-43). La scheda dichiara prima del sigillo:
  - la distanza di stop prevista;
  - il salto di prezzo peggiore plausibile, con fonte;
  - l'esposizione massima per trade in R.

  Uno stop non è un tetto garantito.
- **Confronto con il dominio del collaudo:** perdite rare di circa −12,3 R con probabilità 1% (celle 11 e 12 del pilota). Fuori dal dominio serve un collaudo mirato.
- **Testata del modello aggiornata:** D-35, D-36, D-37 e D-42 sono decise. Il loro testo si integra dopo la risposta del DGS al messaggio 10, per non scrivere due volte le stesse clausole.
- **Nota di Claude:** anche le celle 11 e 12 del collaudo usano una distribuzione a **due soli valori**, come il generatore G1 dell'esempio avverso. Con q = 1% la probabilità di un campione senza perdite rare è trascurabile (0,99^1000 ≈ 4·10⁻⁵), quindi l'artefatto di #119 non tocca il collaudo. È già noto come fonte dei casi a filo (#116).

## 2026-11-20 · v1.78 (test automatici su GitHub; #120; rapporto tipizzato dello screening)

- **Test automatici su GitHub**, approvati dal titolare (`.github/workflows/test.yml`):
  - a ogni push e pull request, tutte le suite di test, su Python 3.13 e 3.9, con la rete bloccata;
  - lo script `.github/scripts/esegui_test.py` **trova da solo** tutti i file `test_*.py` (fuori da `collaborazione/`) e li esegue uno per processo, più la suite del Guardian. Un test nuovo non può restare fuori;
  - i mutanti veloci (verdetto D-31, controllo della cache e costi) si lanciano a mano («Run workflow»).
- **Prima corsa locale dello script:** ha trovato il **difetto #120** (`costi_tick.py` usava `.replace(tzinfo=…)`, vietato dal controllo anti-frode). Corretto. Dopo la correzione: **25 suite verdi su 3.13 e 3.9**.
- **Gli script dei mutanti del verdetto** ora escono con 0 quando gli unici vivi sono gli equivalenti dichiarati («atteso EQUIVALENTE» nel nome), che restano stampati.
- **Rapporto tipizzato dello screening** (D-34 punto 4, test rossi `f67a7b2`):
  - `voci_screening` e `rapporto_screening`: media sullo sviluppo come DERIVATO con l'avvertenza «gonfiata dalla selezione fra varianti»; soglie D-36 come REGOLA; potenza e intervallo come STIMA;
  - lo screening ora riporta anche la potenza stimata;
  - la riga finale dice che lo screening non è una prova.
- **Mutanti VD01–VD77: 76/77 su 3.13 e 3.9**, VD13 equivalente.
- **Errore mio corretto:** la riga di formattazione era copiata due volte, e il mutante VD67 non era più univoco. Ora c'è una funzione comune `_riga`.
- **Da verificare:** subito dopo il primo push GitHub non mostrava esecuzioni. Forse le Actions vanno abilitate nelle impostazioni del repository.

## 2026-11-20 · v1.79 (test automatici verdi; lettura di P-001, notte)

- **GitHub Actions:**
  - prima corsa: il 3.9 non c'è più su Ubuntu 26.04 (`ubuntu-latest`). Ora il 3.9 gira su `ubuntu-24.04`;
  - **corse n. 3 e 4 verdi su 3.13 e 3.9** (25 suite);
  - i push che toccano solo file `.md` non fanno partire i test, per non consumare i minuti gratuiti con modifiche ai documenti.
- **P-001 (D-41), note di lettura** (`laboratorio/ipotesi/fonti/p001/NOTE-LETTURA-CLAUDE.md`):
  - ep. 7 (zone; **due definizioni diverse di «mitigazione»**: 50% della zona oppure primo contatto);
  - ep. 12 (killzone; la **«Asia sweep»**, che coincide con la bozza B di Claude: provenienza condivisa);
  - ep. 13 (liquidità; l'affermazione «ogni movimento è preceduto da una sweep» **non è falsificabile** così come è detta; pista accademica sugli stop ai numeri tondi, da verificare);
  - ep. 27 (metodo di revisione: numeri troppo piccoli, rischio di sovradattamento);
  - ep. 31 (prop firm: limiti compatibili con le nostre regole).
- **Rischio dichiarato dal vivo:** 6 operazioni in R; il rischio cresce di 20–50 volte in 20 mesi; violazioni ammesse della regola dell'1%; uscite decise dalla paura.
- **Misura della selezione:** 7 perdite citate a voce su 9 hanno un video. **Il canale non nasconde sistematicamente le perdite che lui nomina**; lacuna nel giugno 2025.
- **Compito di Gemini aggiornato:** campi per la dimensione, l'uscita manuale e le operazioni multiple; segnalazione delle 12 trascrizioni tradotte.

## 2026-11-20 · v1.80 (R17 integrato: contatore 2 su 2; mandato R18 pronto)

- **R17 di Gemini integrato:** `collaborazione/da-gemini/G-20261118-R17.md` e i due script, dal ramo `rev/gemini-r17` (`1b67ecf`).
- **Verifiche di Claude:**
  - perimetro identico a `e476a9a`, anche alla punta attuale del ramo;
  - lo script dei mutanti alla versione `02c51c6` contiene esattamente 301 mutanti, coperti dai blocchi di Gemini senza sovrapposizioni;
  - M-R17-02 e M-R17-03 = #117 (già corretto);
  - R17-03: riprodotto il bordo (a).
- **D-24:** nessun difetto critico o importante, nessun caso dubbio. **R17 è il secondo giro pulito consecutivo: contatore 2 su 2** sul candidato `e476a9a` (`H-002-REVISIONI.md`).
- **Nuovo difetto #121** (minore, fuori dal perimetro, da correggere a lotti): tre bordi su input anomali in `protocollo_ia02`.
- **Mandato R18 pronto** (`collaborazione/da-claude/PROMPT-R18-GEMINI.md`). Contiene:
  - il giro su **tutte** le manomissioni, a qualunque costo, richiesto da D-24 prima della verifica;
  - il **primo giro di revisione del modulo del verdetto** (D-34: due giri propri);
  - le opzioni sulla protezione del ramo, da decidere dal titolare.

  Priorità consigliata: R18 prima del compito su P-001.

## 2026-11-21 · v1.81 (messaggio 10 aggiornato; regola sui modelli; stato dell'ASK)

- **Messaggio 10 al DGS:** in testa al contesto c'è l'aggiornamento del 21/11 (R17 pulito e contatore 2 su 2, R18 in corso, D-34 punti 1–4 fatti, test su GitHub). Si manda oggi.
- **Regola del titolare:** a ogni compito Claude indica quale modello usare (Claude Code, ChatGPT, Gemini), per non sprecare token (`CONTINUITA.md`, sezione del 21/11).
- **ASK:**
  - il disco del Mac si è riempito per la seconda volta (21/11, 01:26, fermo al 08/04/2017);
  - nessun dato perso (scrittura atomica);
  - lo scaricamento è ripartito in ciclo ed era al 15/11/2019;
  - la cache ASK pesa 81 MB, quindi lo spazio basta;
  - la causa del pieno è transitoria e non accertata.
- **Correzione (errore di Claude):** il messaggio 10 era già stato incollato al DGS il 19/11 sera e aspetta risposta; non si rimanda. Claude aveva dimenticato l'invio, segnalato dal titolare. Al DGS va solo un sollecito con l'aggiornamento breve.
- **Controllo del contesto del DGS** (`collaborazione/da-claude/direttore-sicurezza/14-CONTROLLO-CONTESTO-DGS.md`):
  - prima della risposta al messaggio 10, il DGS dichiara che cosa vede ancora e risponde a 11 domande di controllo con etichetta [VISIBILE]/[RICORDO]/[NON SO];
  - la chiave di correzione resta a Claude;
  - la regola per decidere se proseguire o ripartire con un pacchetto nuovo è proposta, e la decide il titolare.

## 2026-11-21 · v1.82 (DGS-12: prova generale sui casi del DGS; #122–#124; modello H-003 riallineato)

- **DGS-12 archiviato** (`collaborazione/da-chatgpt/DGS-20261121-12-riserva-e-verdetto.md`).
  - Controllo del contesto: 11 su 11, allegati del messaggio 10 visibili.
  - Tutti i numeri ricalcolati da Claude e confermati.
- **Prova generale a vuoto (D-34 punto 5) sui 15 casi del DGS** (`laboratorio/tests/test_prova_generale_dgs12.py`, test scritti prima):
  - M e N coincidono esattamente con il riferimento indipendente del DGS: stesso flusso di indici, L e U uguali alla quinta cifra;
  - A e B sul simulatore: +0,40 R e −2,50 R (stop scavalcato).
- **Difetti trovati dalla prova e corretti:** #122 (veto per blocchi con esiti ignoti, importante per il modulo) e #123 (segnale del metro, ruoli dei requisiti e rapporto). **#124 aperto:** `sum()` fra 3.9 e 3.12+.
- **Verifiche:** 73 test verdi su 3.13 e 3.9; mutanti del verdetto 93/94 su entrambe (VD13 equivalente), con 17 mutanti nuovi (VD78–VD94); la suite di mutanti ora comprende anche la prova generale.
- **D-44 sul collaudo, confronto appaiato:** cambia 1 intervallo su 180.000 (fase 2, cella 11, replica 1.904, da falsa promozione a errore). Il conteggio avverso e il verdetto del collaudo non cambiano.
- **Modello di scheda H-003:** §5 con le precisazioni di DGS-12 su D-43; §8 riallineato a D-31, D-35, D-36, D-37, D-42 (la versione del 15/11 era superata); controlli del §12 aggiornati.
- **Nuova decisione aperta DA-34:** uguaglianza della potenza al 50% nello screening. Consiglio di Claude: (a).
- **Messaggio 11 al DGS:** `collaborazione/da-claude/RISCONTRO-DGS-12.md`.

## 2026-11-21 · v1.83 (ricognizione su storici MetaTrader e strumenti per Claude)

- **Richiesta del DGS archiviata:** `collaborazione/da-chatgpt/DGS-20261121-richiesta-ricerca-metatrader-claude.md`.
- **Risposta di Claude:** `collaborazione/da-claude/RISPOSTA-RICERCA-METATRADER-20261121.md`.
  - **Verdetto:** oggi bastano gli strumenti esistenti.
  - **Tre prove piccole, con soglia di abbandono, dopo la fine della macchina:** spazio e seconda copia; osservatore programmato; coorte MQL5.
- **Limite:**
  - le pagine ufficiali di metatrader5.com e mql5.com non sono leggibili dall'ambiente di Claude;
  - gli indirizzi sono stati aggiunti all'ambiente, ma la lettura è stata negata dal controllo dei permessi;
  - le parti relative sono marcate «NON VERIFICATO»;
  - azione proposta: il titolare passa le pagine in PDF.

## 2026-11-21 · v1.84 (pagina per gli amici; correzione sulla riserva multimercato)

- **Pagina «Trading Brain in breve» aggiornata**, con lo stesso link: la visione multimercato (mappa dei mercati, catena della fabbrica, storia e futuro, due percorsi nella roadmap) e lo stato al 21/11.
- **Correzione (errore di Claude):**
  - la pagina e `piano/VISIONE-FABBRICA-MULTIMERCATO.md` dicevano «circa 4 verifiche per ogni mercato»;
  - la regola in vigore invece consuma la riserva per calendario, comune a tutti i mercati (confermato da DGS-12 §1);
  - le verifiche sono quindi circa 4 in tutto il progetto, salvo una decisione diversa del titolare;
  - corretti la pagina e il documento di visione.

## 2026-11-21 · v1.85 (R18 integrato e verificato: non pulito; #125–#135)

- **R18 di Gemini integrato** (`collaborazione/da-gemini/G-20261121-R18.md` e due script; solo la cartella di Gemini).
- **Verifica di Claude:**
  - R18-01 riprodotto (copia parziale senza blob);
  - R18-02 e R18-03 confermati sul codice;
  - R18-07, R18-08 e R18-09 riprodotti sul modulo del verdetto;
  - R18-11 confermato.
- **Registrati da #125 a #135.** Importanti nel perimetro: **#125, #126, #127**. Importanti fuori dal perimetro: #131, #132, #133 (modulo del verdetto) e #135 (CI).
- **D-24: R18 non è pulito.**
  - Servono le correzioni, un nuovo candidato e un nuovo giro sulle manomissioni.
  - Il trattamento del contatore (oggi 2 su 2 su `e476a9a`) è una decisione del titolare.
- **Disco pieno di notte:** non è Gemini (picco di 5,23 MiB) né lo scaricamento. Sospetto: gli snapshot locali di Time Machine o un aggiornamento di macOS.

## 2026-11-21 · v1.86 (correzioni di R18; nuovo candidato in preparazione)

- **Test scritti prima** (`e72af87`, rossi sul codice di allora), **poi il codice** (`f338381`):
  - **#125:** `versioni_nella_storia` rifiuta la copia parziale (`remote.*.promisor`, `extensions.partialclone`) e ogni versione presente ma illeggibile; un commit in cui il file è stato cancellato si salta come prima;
  - **#126:** `caricatore.carica` rifiuta BID e ASK nella stessa cartella, cartelle o file collegati simbolicamente e ogni giorno in cui tutti i minuti dell'ASK coincidono con il BID. Le fixture dei test esistenti, che usavano ASK identico al BID per comodità, sono state adattate;
  - **#128:** la quota `alfa_j` deve essere un float finito;
  - **#131–#134**, nel modulo del verdetto:
    - intervallo invalido non presentato come stima;
    - seme intero obbligatorio;
    - contesto di N controllato e obbligatorio per promuovere;
    - registro collegato rifiutato;
    - coppie solo in lista e somme finite;
    - banda dei «vicini» con il tipo;
  - **#135:** `esegui_test.py` richiede almeno un test eseguito e non tutti saltati, e confronta le suite trovate con `.github/scripts/suite_attese.txt` (27 suite).
- **Verifiche:**
  - 27/27 suite verdi su 3.13 e 3.9;
  - mutanti del verdetto **117/118** su entrambe (VD13 equivalente), con 24 mutanti nuovi (VD95–VD118, compresi i 5 sopravvissuti di Gemini);
  - mutanti nuovi del perimetro **Q01–Q11: 11/11** su entrambe.
  - La corsa completa di `mutazioni_esecuzione` è da fare (R19 e Claude).
- **Aperti:**
  - **#127**: collegamento fra esecutore e riserva. La verifica di H-002 usa oggi tutta la riserva, quindi serve una scelta di progetto;
  - #129 e #130: limiti dichiarati;
  - #124 e #121: minori, a lotti.
- **Decisioni del titolare:** DA-34 (potenza al 50%), DA-35 (contatore D-24 dopo R18), DA-36 (protezione del ramo).

## 2026-11-21 · v1.87 (DGS-13: rettifica su D-44, ricevuta della prova generale, attribuzione di R18)

- **DGS-13 archiviato.** Numeri ricalcolati e confermati (limiti Beta al 99,9%: 1,1897%, 0,0935%, 0,1088%).
- **Rettifica accolta (errore di Claude):** nel confronto D-44 mancava il secondo conteggio avverso. Le false bocciature più gli errori della cella 11 passano da 2 a 3 (limite da 0,0935% a 0,1088%). Il verdetto del collaudo non cambia.
- **Ricevuta della prova generale:** `collaborazione/da-claude/RICEVUTA-PROVA-GENERALE-20261121.md`.
  - Contiene commit, impronte, 17/17 test su 3.13 e 3.9 e i rapporti di M e N.
  - **D-34 punto 5 resta aperto per il percorso intero** (scheda → sigillo → screening → prenotazione → verdetto → rapporto), che non esiste finché non si corregge #127.
- **#123:** la parte (b) è riclassificata importante per il modulo, su proposta del DGS.
- **Modello di scheda H-003:** metodo di DGS-13 §B per la potenza con i veti.
- **Messaggio 12 al DGS:** `collaborazione/da-claude/RISCONTRO-DGS-13.md`.

## 2026-11-21 · v1.88 (corsa completa dei mutanti del perimetro dopo R18: #136)

- **Corsa completa dei mutanti dell'esecuzione** su 3.13: 311/314 prima della correzione.
  - C01 e C08 erano vivi perché due test del caricatore erano diventati ciechi dopo #126.
  - V10 non si applicava più dopo #128.
- **#136 (errore di Claude):** i test ora controllano il messaggio d'errore e V10 è riallineato. Solo test e script dei mutanti; il codice del perimetro non cambia.
- **Regola di lavoro:** dopo ogni correzione del perimetro si riesegue la corsa completa dei mutanti, non solo quelli nuovi.
- **Esito dopo la correzione:** 314/314 mutanti uccisi su 3.13.18 e 314/314 su 3.9.25. Su 3.9 la corsa è stata divisa in due parti (169 + 145) per il limite di due ore; nessun equivalente dichiarato.

## 2026-11-22 · v1.89 (decisioni del titolare su DA-34, DA-35, DA-36)

- **D-47 (DA-34 a):** nello screening la potenza deve essere ≥ 50%; il 50% esatto passa. Il codice non cambia.
- **D-48 (DA-35 c):** contatore D-24 a 1 su 2. R19 sul nuovo candidato è un giro ordinario completo più le manomissioni.
- **D-49 (DA-36):** opzione 2 più le etichette protette della 3; il titolare conserva lo scavalcamento. Da applicare dopo aver verificato chi può approvare in un repository personale.
- DGS-13 ricaricato dal titolare il 22/11: identico a quello archiviato il 21/11 (confronto byte per byte), nessuna nuova risposta.

## 2026-11-22 · v1.90 (fine dell'ASK; messaggio 13 al DGS; mandato notturno a Gemini)

- **Scaricamento ASK finito** il 21/11 alle 23:50: «FINITO ASK 2005-01-01 → 2023-11-11: in cache 5.337, scaricati 1.552, 404 0, vuoti 0, HTTP 0, rovinati 0» (riga del log letta dal titolare). Il consuntivo (controllo della cache, intersezione BID/ASK, buchi per anno: soli conteggi e date) gira sul Mac.
- **Messaggio 13 al DGS** (`collaborazione/da-claude/MESSAGGIO-13-DGS.md`): decisioni D-47–D-49, #136, fine dell'ASK e progetto di #127 per la sua critica prima dei test (prenotazione → controllo della quota → autorizzazione con l'impronta presa dal registro dello scaricamento → verdetto D-31 → rendiconto).
- **Mandato notturno a Gemini** (`MANDATO-NOTTE-20261122-GEMINI.txt`): #124 con un riferimento in aritmetica esatta; ricerca su come applicare D-49 in un repository personale; P-001 solo se avanza tempo.

## 2026-11-22 · v1.91 (DGS-14: riscontro alla prova generale e parere sul progetto di #127)

- **DGS-14 archiviato** (`collaborazione/da-chatgpt/DGS-20261122-14-riscontro-e-progetto-127.md`). Numeri ricalcolati da Claude e confermati: potenze 24,35%, 12,94%, 8,48%, 6,15%; errori standard massimi 0,02551, 0,02089, 0,01895, 0,01781 R; 4.912 feriali dal 01/01/2005 al 31/10/2023.
- **La ricevuta della prova generale non è arrivata al DGS** (non era fra gli allegati): andrà allegata al prossimo messaggio.
- **D-34 punto 5 resta aperto**, come atteso: si chiude con la prova sintetica del percorso intero dopo #127.
- **Progetto di #127, accolto con queste precisazioni:**
  - **Q1:** l'impronta dal registro dello scaricamento è accettata come impegno ai byte attesi. Va costruita sull'insieme atteso (mercato, lato, data, comprese le date accessorie) e confrontata con il registro, così che emergano anche voci mancanti, doppie o sul lato sbagliato. Va congelata nell'autorizzazione, insieme a scheda, codice, finestra, N e quota. Alla lettura si controllano i byte effettivamente decodificati; un file difforme dopo l'autorizzazione dà un esito tecnico registrato e il consumo resta.
  - **Q2:** il DGS raccomanda un evento «rifiutata per quota» nel registro della riserva. Va al titolare come **DA-37**.
  - **Q3:** H-002 si usa solo come oggetto sintetico, confezionato in una scheda conforme al modello H-003 e senza deroghe nel percorso. Una prenotazione vera richiede una scheda H-003 sigillata; la vecchia scheda H-002 si rifiuta prima dell'autorizzazione.
  - **Q4:** criteri per scegliere la finestra (calendario utilizzabile, potenza ottenibile, capienza residua, pertinenza e regola di spareggio). Si presentano al titolare con il consuntivo, una riga per finestra candidata.
  - **Criterio di accettazione:** una prova sintetica collega tutti i passaggi con l'identità di scheda e candidato. Tre casi capaci di invertire il giudizio: quota non collaudata (zero aperture del caricatore), file difforme dopo l'autorizzazione, ripresa dopo il verdetto registrato e prima del rapporto.
- **#136, rifinito su indicazione del DGS:** i test del periodo ora partono da un caso valido (cartelle distinte, ASK ≠ BID, sigillo) e cambiano solo il periodo; ogni rifiuto ha il suo controllo positivo.
- **Modello di scheda H-003:** controllo «promossa ⇒ segnale favorevole» replica per replica, e riferimento di potenza di DGS-14.
- **Da segnalare al titolare:** con D = 1.000 sedute, un trade per seduta e σ = 1,25 R, il metro ha solo il 24% di potenza alla prima apertura. Per lo screening D-36 (potenza ≥ 50%) servono circa 2.400 trade, oppure una dispersione ≤ 0,81 R.

## 2026-11-22 · v1.92 (consegna notturna di Gemini; #124 corretto nel modulo del verdetto)

- **Consegna di Gemini** (`rev/gemini-notte22`, `6fb7949`, base `128e8ba`) archiviata in `collaborazione/da-gemini/G-20261122-NOTTE.md` con lo script `notte22_somme_esatte.py`. Il compito C (P-001) non è stato eseguito: il mandato non era nella sua sessione.
- **#124, compito A:** 9 divergenze su 23 casi a filo di soglia, su Apple Python 3.9.6 (sul Mac non c'è Python ≥ 3.12).
  - **6 nel modulo del verdetto** (N22-A1), riprodotte da Claude su 3.9.25. **Corrette** con `math.fsum` nelle medie di verdetto, screening e blocchi; test rossi in `eb411c2`, poi il codice. Mutanti VD119–VD125.
  - **3 nel pilota congelato** (N22-A2): non si tocca. L vicino a 0 nello screening ora si segnala nel rapporto, come già L e U vicini alle soglie.
- **D-49, compito B:**
  - **[VERIFICATO da Gemini]** Su GitHub Free un repository privato personale non ha né rulesets, né protezione dei rami, né CODEOWNERS: serve GitHub Pro.
  - L'autore di una richiesta di unione non può approvarla da solo. Gemini propone tre alternative: un secondo account per gli agenti; approvazioni a 0 con richiesta di unione e test obbligatori; approvazione a 1 con scavalcamento.
  - **Limite nuovo:** gli agenti che usano le credenziali del titolare ne ereditano lo scavalcamento.
  - Istruzioni clic per clic nel rapporto.
- **Verifica dopo la correzione di #124:**
  - suite completa verde su 3.13.18 e 3.9.25; mutanti del caricatore C01–C09 9/9 su entrambe, con i test del periodo riscritti da casi validi;
  - la prima corsa dei mutanti del verdetto ha dato 121/125: VD26, VD35 e VD72 non si applicavano più, perché la correzione aveva cambiato le loro righe (stessa classe di errore di V10 in #136, errore di Claude). Riallineati, 3/3 su entrambe;
  - **totale: 124/125 su 3.13.18 e su 3.9.25, con VD13 equivalente dichiarato.**

## 2026-11-22 · v1.93 (D-50; messaggio 14 al DGS; secondo mandato a Gemini)

- **D-50 (DA-37 i):** il rifiuto per quota non collaudata diventa un evento del registro della riserva (schema `riserva/2`), da scrivere nel nuovo candidato.
- **Messaggio 14 al DGS** (`collaborazione/da-claude/MESSAGGIO-14-DGS.md`), con la ricevuta della prova generale e il rapporto notturno di Gemini allegati. Su richiesta del titolare, il DGS deve usare lo strumento di esecuzione del codice per ricalcolare i numeri. Domande:
  - #124: congelare una versione di Python nella verifica?
  - D-49: confronto metodologico delle alternative A, B e C;
  - schema `riserva/2`: dopo un rifiuto la prenotazione si chiude?
  - ricalcolo di S1, B1, B3, della tabella di potenza e dei limiti Beta.
- **Secondo mandato a Gemini** (`MANDATO-GEMINI-20261122-B.txt`): verifica indipendente della correzione di #124 e mutanti del verdetto su 3.9; prova P-001 sui 10 video, con il mandato riportato intero, perché nella notte non era nella sua sessione.
- Il messaggio di Gemini inoltrato dal titolare è lo stesso già archiviato (`6fb7949`): niente di nuovo da registrare.

## 2026-11-22 · v1.94 (DGS-15: percorso ordinario di verifica, #127, ricevute)

- **DGS-15 archiviato** (`collaborazione/da-chatgpt/DGS-20261122-15-mandato-ricevuta-127.md`): mandato per la ricevuta di #127, in sei punti. Non risponde alle domande Q1–Q4 del messaggio 14.
- **Punto 1, attribuzione** (`laboratorio/ricevute/2026-11-22-attribuzione/ATTRIBUZIONE.md`, con i log):
  - 17/17 attribuiti a `f5d0cad`; 314/314 a `6ce6388`, con le due parti su 3.9;
  - R18 diviso fra `efcfcbc` e le riesecuzioni;
  - dimostrazione di #136 su 3.13 e 3.9 e spiegazione di V10;
  - suite e mutanti del verdetto rifatti in una copia bloccata su `dfe0227`: verdi, 124/125.
- **Errore di Claude, corretto:** ho modificato `test_riserva.py` mentre la corsa di attribuzione leggeva la stessa cartella. La corsa non sarebbe stata attribuibile a un solo commit. L'ho fermata e rifatta in un worktree bloccato sul commit. **Regola:** le corse da attribuire si fanno sempre in una copia bloccata sul commit.
- **Codice nuovo (test prima, poi codice):**
  - schema `riserva/2` (D-50): rifiuto durevole, quota prevista, ricontrollo della quota sotto il blocco, impegno legato all'impronta, record del verdetto, `prenotazione()`;
  - `manifesto.py`: insieme atteso contro il registro dello scaricamento;
  - byte verificati nel caricatore (`FileDifforme`);
  - `esegui_verifica.py`, l'esecutore ordinario con la scheda H-003;
  - mercato sintetico per le prove;
  - mutanti del percorso (`mutazioni_percorso.py`, 40).
- **Ricevuta di #127** (`laboratorio/ricevute/2026-11-22-percorso-127/RICEVUTA-127.md`): prove A–G su 3.13 e 3.9 con esiti identici. Gli estremi L e U differiscono di 5,7e-15 R fra le versioni, per le somme del pilota congelato (N22-A2): è un caso concreto per Q1 del messaggio 14.
- **#127 in parte corretto.** Resta il vecchio esecutore di H-002 in verifica: **DA-38** al titolare, perché D-37 gli aveva lasciato i suoi criteri.

## 2026-11-22 · v1.95 (consegne di Gemini del mandato B; #124 seconda parte; seconda revisione di Claude)

- **Gemini, compito A** (`rev/gemini-verifica124`, `1855fde`, base `b0763c5`), archiviato in `collaborazione/da-gemini/G-20261122-VERIFICA124.md` con lo script:
  - la prima correzione di #124 regge per la dipendenza dalla versione;
  - **sei divergenze residue** contro le frazioni esatte (V124-01..06): tre cambiano una decisione a filo, una è descrittiva, una riguarda la banda di vicinanza e una la finitezza;
  - 4 mutanti nuovi sopravvissuti;
  - mutanti del verdetto 124/125 su Apple 3.9.6.
  - **Riprodotte da Claude e corrette** (test `3b5f4ea`, codice `85dd9b7`): decisioni in frazioni esatte, medie arrotondate una volta, finitezza sui valori assoluti. #124 è **riclassificato importante per il modulo**, perché può cambiare una decisione.
  - **Errore di Claude nel test di V124-06:** prima avevo scritto che la somma esatta di (1,5e308; 1,5e308; −1,5e308) non fosse finita, mentre lo è. La regola giusta per proteggere il pilota è la somma dei valori assoluti; ho corretto il test prima del codice.
- **Gemini, compito B** (`rev/gemini-p001`, `21399c6`), archiviato in `collaborazione/da-gemini/P001-CATALOGO-GEMINI.md`. Catalogo pilota di 10 video, 11 operazioni, lavorato solo sulle trascrizioni:
  - ingresso, stop e dimensione leggibili in 0 casi su 11;
  - 9 motivazioni su 11 dette prima dell'esito;
  - incoerenze fra titoli e cifre, e lo stop allargato a mano in 3 video su 6;
  - recuperati 9 sottotitoli mancanti su 11.
  Gemini si è fermato come da mandato: **il via per gli altri 101 video spetta al titolare** (D-33, D-41).
- **Seconda revisione di Claude** del percorso nuovo:
  - #137, la variante non dichiarata nel sigillo, ora rifiutata prima di ogni lettura;
  - il manifesto legge il registro dello scaricamento una volta sola;
  - test aggiunti per i mutanti vivi PR08, EV03 ed EV08; MF09 dichiarato equivalente.
- **Corse finali su `d866e4b`:** suite verdi su 3.13.18 e 3.9.25. Il modulo del verdetto è cambiato dopo (`85dd9b7`), quindi le corse di attribuzione si rifanno sul candidato nuovo.

## 2026-11-22 · v1.96 (candidato finale di #127; controllo di applicabilità dei mutanti; messaggio 15)

- **Decisioni del titolare:** D-51 (DA-38 a: disattivare la verifica di `esegui_h002`, da applicare con i test prima); D-52 (P-001 in pausa, «prima la macchina»). Il titolare ha il **piano GitHub Free**, quindi D-49 non si può applicare: **DA-39** è aperta.
- **Errore ripetuto di Claude (terza volta):** dopo #124 seconda parte, VD30, VD39 e VD111 non si applicavano più e VD44 era vivo. **Contromisura strutturale:** il test `test_mutanti_applicabili`, nella suite, controlla che ogni mutante dei tre script si applichi una volta sola. Ha trovato subito anche V07, V17 e V18, rotti da `riserva/2`. Tutti riallineati, con un test nuovo per VD44, in `db3c85f`.
- **Candidato finale `aca694f`**, worktree bloccato, 3.13.18 e 3.9.25:
  - suite verdi;
  - prove A–G identiche;
  - mutanti del percorso 40/41 (MF09 equivalente);
  - mutanti del verdetto 131/132 (VD13 equivalente);
  - controlli del punto 5 identici.
- **Da fare:** la corsa completa di `mutazioni_esecuzione.py` sul candidato nuovo, dopo D-51.
- **Messaggio 15 al DGS** completato (`collaborazione/da-claude/MESSAGGIO-15-DGS.md`).
- Engram, proposto da un conoscente del titolare come «memoria»: valutato da Claude. Sono strumenti di memoria per agenti, non protezioni del repository; sconsigliato per il progetto. Il titolare è d'accordo.

## 2026-11-22 · v1.97 (DGS-16: riscontro alla ricevuta di #127)

- **DGS-16 archiviato** (`collaborazione/da-chatgpt/DGS-20261122-16-riscontro-ricevuta-127.md`). Numeri ricalcolati da Claude e confermati:
  - limiti Beta 1,189728%, 0,093538%, 0,108806%;
  - riferimento normale 24,35% e 50,66%;
  - 0,5 − ulp(0,5) = 0,4999999999999999, mentre il vicino immediato è 0,49999999999999994.
- **I «40 feriali in più» sono spiegati:** dall'08/02/2010 al 31/01/2014 ci sono 1.040 feriali e 1.000 sedute. I 40 giorni esclusi sono le chiusure del calendario di H-002 (`orb_londra.esclusi`): festività inglesi, vigilie e 31 dicembre. L'elenco completo andrà nella ricevuta.
- **Pareri del DGS:**
  - Q1: fissare un ambiente di riferimento prima della verifica e usare l'altro come prova di portabilità;
  - Q2: rinviare Pro va bene durante il lavoro sintetico, con le prove sulle identità vere prima del primo accesso reale;
  - Q3: chiudere la prenotazione dopo un rifiuto per quota va bene, ma vanno esplicitate le transizioni di B e G (date ancora prenotate: correzione, ripresa, rilascio);
  - Q5: tenere la regola attuale sulla quarantena; l'alternativa va al titolare solo dopo una simulazione;
  - Q6: una prova logica dei veti e, separata, una stima con un generatore registrato prima;
  - Q7: con D-51 ogni protezione va provata sull'ingresso nuovo.
- **Richieste a Claude:**
  - legare i due JSON finali al commit e ai test;
  - per la corsa A, dire chi prepara sigillo, prenotazione e potenza;
  - elenco delle sedute fissato prima dell'apertura e coppie usate;
  - rapporto originale, record e rapporto rigenerato confrontabili, con i comandi;
  - verdetto e valori numerici separati fra le due versioni (anche in esadecimale);
  - allegare gli estratti Q2 e Q4 del messaggio 14;
  - per R19, la versione con D-51 e le protezioni provate sull'ingresso ordinario.

## 2026-11-22 · v1.98 (D-51 applicato, prima parte; DGS-16: sedute nell'impegno, ricevute)

- **D-51, prima parte** (test rosso `TestD51VerificaDisattivata`, poi il codice):
  - `esegui_h002 --modalita verifica` si ferma **subito**, prima di sigillo, registri, ambiente e caricatore: codice 2, messaggio che rimanda al percorso ordinario;
  - tolto il ramo di verifica ormai irraggiungibile, con la funzione `esegui_verifica` di `esegui_h002`, `_esiti_sviluppo` e la parte di verifica del rapporto;
  - le protezioni comuni restano sullo sviluppo: registro canonico, registro non committato, storia parziale, copia senza blob (per le ultime due la seconda versione del registro si crea con un sigillo invece che con una verifica); il rapporto viene scritto prima degli esiti, ora provato sullo sviluppo;
  - tolti 16 test e 15 mutanti propri della vecchia verifica; N38 e N42 riallineati. Mutanti del perimetro ora **299**;
  - suite su 3.13 e 3.9 verdi.
- **Ancora da fare per D-51** (`PIANO-D51.md` §3), con test scritti prima, nel percorso ordinario:
  - ancora e storia per il registro delle prove e quello della riserva (verifica già fatta su un altro ramo, reflog, N che non scende);
  - identità dei dati di sviluppo nello screening;
  - avvio isolato e lanciatore;
  - prove dirette sul registro delle prove.
  **Fino ad allora queste protezioni mancano nel percorso nuovo:** è dichiarato e serve prima di R19.
- **DGS-16:**
  - l'elenco delle 1.000 sedute è nell'impegno prima dell'autorizzazione; il record ha le coppie datate in ordine e i 40 feriali esclusi (test rossi in `abbdde2`);
  - provate le transizioni di G (ripresa della stessa prenotazione dopo la correzione) e di B (rilascio);
  - lo script della ricevuta produce record, rapporto originale e rapporto rigenerato confrontabili, i valori in esadecimale e la provenienza: sigillo e prenotazione li prepara il collaudo, la potenza è un valore dichiarato nel contratto;
  - prova logica dei veti: blocco debole in 4 posizioni, controllo omogeneo, 49, 50 e 51 trade; risultato atteso indipendente, in frazioni.

## 2026-11-23 · v1.99 (notte: DGS-16 completato; PIANO-D51 §3.1 e §3.2 nel percorso ordinario)

- **DGS-16, ricevute rieseguite su `4659dc8`** (worktree bloccato, 3.13.18 e 3.9.25), log `dgs16_*`:
  - rapporto originale uguale byte per byte a quello rigenerato dal record, su entrambe le versioni; il rapporto rigenerato nella ripresa F ha la stessa impronta;
  - impronta dell'impegno identica fra le versioni; media identica bit per bit; L e U diversi di 102 ulp;
  - prova logica dei veti uguale all'atteso indipendente in tutti gli 8 casi;
  - mutanti del percorso 42/43 su entrambe (MF09 equivalente).
- **PIANO-D51 §3.2** (test rossi, poi codice):
  - lo sviluppo si legge con il manifesto e i byte verificati contro il registro dello scaricamento;
  - l'impronta dello sviluppo è nell'impegno e nello screening registrato;
  - uno screening già registrato con un'altra impronta è rifiutato.
- **PIANO-D51 §3.1** (test rossi, poi codice):
  - registri canonici e ancorati a GitHub; storia completa;
  - prenotazione consumata in un'altra versione rifiutata; j e N che non scendono;
  - `ANCORA_GIT` acceso nel codice (con un test);
  - mutanti EV20–EV28.
- **`CONTINUITA.md`** aggiornata con lo stato e i passi mancanti.

## 2026-11-23 · v2.00 (PIANO-D51 §3 completato nel percorso ordinario; candidato per R19)

- **§3.4:** una sola verifica per ipotesi e variante, prima di ogni lettura. Difetto **#138**, corretto.
- **§3.5:** test sui confini di D-29 nel registro della riserva.
- **§3.3:** lanciatore `avvio.py verifica`; esecutore fermo senza lanciatore; ambiente ricontrollato prima di leggere.
- Mutanti del percorso fino a EV32 più AV01 e AV02; N60 riallineato, segnalato da `test_mutanti_applicabili` prima della corsa.
- **Candidato `1080da8`:** suite e mutanti completi su 3.13 e 3.9 in un worktree bloccato, in corso.

## 2026-11-23 · v2.01 (candidato proposto per R19: `1431190`)

- **Pulizia di D-51** (`2e4cab4`, `1431190`): test diretti della storia git (N38, N41, N65); R11-S4 e P6 portati sullo sviluppo con il controllo «prima di leggere» (R05); tolti P1 e S6 della vecchia verifica. Test della prenotazione consumata altrove reso specifico (EV26, `d977973`).
- **Candidato `1431190`, worktree bloccato, 3.13.18 e 3.9.25:**
  - suite verdi;
  - perimetro **299/299** su entrambe;
  - verdetto 131/132 (VD13 equivalente);
  - percorso 57/58 (MF09 equivalente).
  Ricevuta in `laboratorio/ricevute/2026-11-23-candidato-r19/`.
- **Da decidere dal titolare:** l'avvio di R19 con Gemini su questo candidato (D-48).

## 2026-11-23 · v2.02 (copia finale dei dati, D-39)

- **Copia finale** `~/Desktop/dati_reali_FINALE.zip` fatta dal titolare il 22/11 alle 22:06: 179 MB, SHA-256 `40b401ab6300445d21f5b694cd89a538fdf34348d568aadaaaac819134b1f32c`. Registrata in `piano/PROCEDURA-ASSISTENZA-MAC.md`. Il file si copia, non si apre (contiene la riserva sigillata).
- **Da fare:** due copie fuori dal Mac (chiavetta o disco esterno, più il cloud), ciascuna controllata con `shasum -a 256`. Deve dare la stessa impronta.
- R19 avviato con Gemini (D-53).

## 2026-11-23 · v2.03 (copie della custodia verificate; incidente di Safari)

- **Copie fuori dal Mac (D-39), per scelta del titolare su due cloud:** iCloud Drive e Google Drive, entrambe con SHA-256 `40b401ab…b1f32c`, uguale all'originale. La copia di Google Drive è stata scaricata di nuovo per il controllo, poi cancellata dai Download. **D-39 è soddisfatta**, con due cloud invece di chiavetta più cloud.
- **Incidente, senza conseguenze sulla riserva:** al primo download da Google Drive, Safari ha decompresso lo zip da solo (impostazione «Apri i file sicuri») in `~/Downloads/reali`. Il titolare ha elencato solo i nomi di primo livello (`cache_dukascopy`, `partizioni`, log, CSV a 15 minuti), **non ha aperto nessun file** e ha cancellato la cartella con `rm -rf`. Poi ha tolto l'impostazione di Safari e ha riscaricato lo zip senza estrarlo. Nessun prezzo della riserva è stato visto.

## 2026-11-23 · v2.04 (DGS-17: #139, #140, K = 0, riconciliazione; revisione critica; candidato `67380cd`)

- **DGS-17 archiviato.** Due difetti nel perimetro, test rossi prima (`40ee11d`), poi corretti (`8ef4615`):
  - **#139:** una sola autorizzazione per (ipotesi, impronta della scheda), sotto il blocco e alla ricostruzione del registro della riserva;
  - **#140:** la ripresa dopo il verdetto registra verifica ed esito una volta sola nel registro delle prove.
  Mutanti PR12, PR13, EV33. `test_mutanti_applicabili` ora compila anche ogni mutante: PR12 ed EV33 erano «non validi» al primo tentativo.
- **K = 0** (`b9ec2f4`): il mercato sintetico ha giornate neutre (dati completi, nessuna operazione). Un test controlla la media come somma degli S su somma dei K, e che le coppie con K = 0 abbiano S = 0.
- **`riconcilia_record.py`:** 5 controlli dal solo record (identità, sedute, media esatta, verdetto ricalcolato, rapporto). Su `b9ec2f4`: «tutti: true» su 3.13 e 3.9, media `0x1.88dd3fe19743fp-2`.
- **Ricevuta 127:** media scritta «≈ 0,3836565 R», con il valore esatto del double (DGS-17).
- **Revisione critica di Claude** (`ricevute/2026-11-23-candidato-r19/REVISIONE-CRITICA-20261123.md`):
  - 8 punti aperti; proposte **DA-40** (ambiente di riferimento) e **DA-41** (lettura solo dopo che l'autorizzazione è su GitHub);
  - **lacune nei miei test**, chiuse in `67380cd` (solo test e mutanti):
    - #139 non era provato dopo l'esito della prima verifica: il mutante PR14 sopravviveva;
    - la ripresa tecnica identica dopo una caduta durante la lettura non era provata attraverso l'esecutore;
    - nel caso B ora il test controlla che il rifiuto non rilasci la prenotazione.
- **Strumento di contorno** `laboratorio/studi/diagnosi_manifesto.py` (`bb6e314` rosso, `7edcb80` verde):
  - applica il manifesto ai registri veri e conta le anomalie per tipo, lato e anno, più i byte contro il registro;
  - solo conteggi e date;
  - test 10/10, mutanti 13/13 su 3.13 e 3.9 (3 sopravvissuti al primo giro, test rafforzati);
  - procedura per il Mac: `dati/PROCEDURA-DIAGNOSI-MANIFESTO.md`.
- **Candidato per R19: `67380cd`.** Il codice del perimetro è identico a `b9ec2f4`. Aggiunta al mandato per Gemini: `collaborazione/da-claude/MANDATO-R19-AGGIUNTA-GEMINI.txt`. Bozza del messaggio 17 al DGS.
- **Corse complete sul candidato:** in corso nel worktree bloccato. Esiti nella ricevuta `ricevute/2026-11-23-candidato-67380cd/`.

## 2026-11-23 · v2.05 (decisioni D-54 e D-55; progetto generale e mappa aggiornati; diagnosi del manifesto sui registri veri)

- **D-54** (DA-40 b): ambiente di riferimento unico e riproducibile. **D-55** (DA-41 a): lettura solo dopo l'autorizzazione pubblicata su GitHub. Decise dal titolare, da costruire in TDD.
- **`piano/PROGETTO-GENERALE-20261123.md`**: quadro corrente; il documento del 15/11 resta, con una nota. **`mappa/MAPPA-COMPETENZE.md` v2.0**: parte A nuova (destinazione, capacità, mancanze), parte B invariata.
- **Diagnosi del manifesto eseguita dal titolare sul Mac** (`laboratorio/ricevute/2026-11-23-diagnosi-manifesto/`):
  - nessun file alterato (ASK 6.878/6.878 e BID 5.023/5.023 con l'impronta registrata);
  - BID senza riga dal 2005 al 07/06/2009 (1.619 giorni);
  - 236 doppioni BID identici, registrati il 16/11 (#60);
  - sviluppo senza registro su entrambi i lati (1.094 giorni).
  Il manifesto blocca in tutti e tre i casi: oggi lo screening di qualunque scheda si fermerebbe. **Errore di ordine di Claude:** il confronto con i registri veri andava fatto quando è stato scritto il manifesto. Opzioni A1 e B1 al DGS (messaggio 17, Q2); nessun registro toccato.

## 2026-11-23 · v2.06 (DGS-18)

- **DGS-18 archiviato** (`collaborazione/da-chatgpt/DGS-20261123-18-riscontro-originali-e-R19.md`).
  - Il DGS ha verificato i 35 file dell'archivio contro l'indice, il calendario e le coppie della corsa A, la media esatta, i blocchi e il verdetto, con un proprio ricalcolo del bootstrap.
  - Sul candidato `67380cd`: 757 test e A–G letti dai log.
- **Correzioni da DGS-18:**
  - `riconcilia_record.py` confronta i **byte** del rapporto, non il testo decodificato. Provato: un byte in più dà «false»;
  - **#141 (minore, aperto, nel prossimo lotto):** il rapporto per il titolare descrive la potenza come «dalla procedura congelata», ma oggi è solo dichiarata; le metriche descrittive di H-002 sono etichettate «MISURA» invece che «DERIVATO»;
  - **errore di Claude:** «nessun file alterato» era più forte dei dati. La frase giusta è «nessuna discrepanza nei confronti eseguiti»: per 1.619 giorni BID e per lo sviluppo il confronto non c'è. Corretti la ricevuta della diagnosi, il progetto generale, CONTINUITA e la revisione critica (il messaggio 17 era già partito).
- **Indicazioni di metodo ricevute:**
  - **D-55:** lettura concessa solo dopo aver verificato l'identica autorizzazione sul riferimento autorevole; testimone custodito fuori dalle credenziali dell'agente; collaudo di conferma persa, storia divergente e ripresa identica.
  - **A1 favorevole** con traccia: righe originali conservate, unificazione solo con identità completa, doppioni contati come anomalia di processo.
  - **B1 accettabile come inventario attestato oggi**, in un registro aggiuntivo; la provenienza dimostrabile comincia oggi; l'ammissibilità la decide il titolare. Per lo sviluppo, una nuova acquisizione sarebbe una nuova versione dei dati.
  - **Stati dei file da separare** prima di B1: presente, zero byte, assente, chiusura attesa.
  - **Q3:** il tentativo rifiutato si registra senza consumo.
  - **Q4:** R19 resta un solo giro aggiornato sul perimetro finale, con una tabella delle evidenze trasferite e rieseguite.
- **Aggiunta al mandato R19:** i tre controlli mirati di DGS-18 (chiave di unicità di #139, positivo dal lanciatore con l'etichetta della potenza, mappa delle cadute).

## 2026-11-23 · v2.07 (#142: il percorso ordinario non arrivava in fondo dal lanciatore)

- **Prova positiva completa dal lanciatore** (`ricevute/2026-11-23-candidato-67380cd/prova_lanciatore.py`, richiesta da DGS-18 Q4): repository git di prova con un remoto finto, copia del codice del candidato, ancora e controllo dell'ambiente accesi.
  - Su `67380cd` è **fallita**: «avvio.py: modulo brain non sigillato», codice d'uscita 2.
- **#142 (importante; errore di Claude nel porting di D-51):** `esegui_verifica.impronte_codice` non includeva il lanciatore, che il #95 aveva messo nel codice sigillato del vecchio esecutore. Nessun test arrivava fin lì.
  - Test rossi `076d9f4`;
  - correzione e mutante EV34 in `7191156`;
  - nella suite ora c'è `test_positivo_completo_dal_lanciatore`.
- **Candidato `67380cd`:** suite 757 verdi, A–G, riconciliazione 5/5, percorso 61/62 su 3.13 e 3.9, verdetto 131/132 su 3.13. **Non valido per #142.**
- **Nuovo candidato `7191156`:** corse in corso. Aggiunta al mandato R19 aggiornata; la prova dal lanciatore va rifatta da Gemini in modo indipendente.

## 2026-11-23 · v2.08 (riscontro della chat di Claude: 605, congelamento, riassunto, D-24)

- **605 = 1.000 × 456/754:** [MISURA, H-002 V-T sullo sviluppo], la frequenza di una sola strategia, quella parcheggiata. Scritto così nel §6. La procedura di potenza deve stimare la frequenza dalla scheda stessa.
- **Progetto generale, riassunto e §6:** «circa 4 verifiche» confondeva capacità e disponibilità. Oggi la verifica disponibile è **una**: le aperture successive richiedono un collaudo a quote più severe. Il collaudo è aggiunto ai prossimi passi (§11, punto 7). Allineati anche il candidato (`7191156`) e il conteggio dei difetti (142).
- **DA-42 (criterio d'uscita dal Gate 2½):** tre opzioni, con il controllo sulla direzione dell'errore dei 14 importanti dal 18/11: 10 permissivi, 3 prudenti, 1 di coerenza.
  - Il criterio «solo critici» proposto dalla chat avrebbe chiuso il gate con #125, #126, #131–#133 e #139 aperti.
  - Autocritica: le gravità le assegnano Claude e Gemini; #126 era critico alla lettera.
  - Consiglio di Claude: (c).
- **Bozza del messaggio 18 al DGS:** #142 e nuovo candidato, potenza (Q1–Q4, con la domanda bootstrap contro approssimazione normale), DA-42 (Q5–Q6).

## 2026-11-26 · v2.09 (DGS-19; candidato 7191156 completo; requisiti dell'ultimo lotto)

- **Candidato `7191156` completo** su 3.13 e 3.9: perimetro 299/299, percorso 62/63, verdetto 131/132 (MF09 e VD13 equivalenti); prova positiva dal lanciatore superata. Ricevuta chiusa.
- **DGS-19 archiviato.**
  - Parere favorevole sulla prova sintetica positiva (D-34 punto 5).
  - Il perimetro nell'archivio era parziale (167/299 e 62/299): ora è completo. Il log del verdetto su 3.13 va allegato alla prossima consegna.
  - Corretto il §6 del progetto generale: «quota collaudata» al posto di «disponibile»; ipotesi esplicite per la colonna «almeno una»; l'effetto della dipendenza non ha un verso fisso; potenza dello screening simulata con lo stesso esecutore.
  - **#126:** riesame motivato registrato; l'etichetta storica resta «importante».
  - **DA-42:** aggiunta l'opzione (c′) emendata dal DGS (scheda per difetto, criterio verificabile per il rinvio, condizione del percorso valido, stop dopo 4 giri), con lo stato noto di R19 al 26/11. Consiglio di Claude: (c′), decisa prima della consegna di Gemini.
- **`piano/REQUISITI-ULTIMO-LOTTO.md`:** gli 11 requisiti da DGS-17/18/19, D-54, D-55 e dalla sonda R19-04, in un solo posto.
- **Aggiunta al mandato R19:** il punto 7 riprende quanto il DGS chiede a Gemini.

## 2026-11-26 · v2.10 (D-56)

- **D-56 (DA-42, opzione c′), decisa dal titolare prima della consegna di R19:** criterio d'uscita dal Gate 2½ (testo in `DECISIONI.md`). Vale per la chiusura di R19 sul candidato finale.

## 2026-11-26 · v2.11 (ultimo lotto: punti 4, 8, 9)

- **Punto 4, #141:** la potenza dichiarata è IPOTESI («dichiarata nella scheda, non ricalcolata»), le metriche di H-002 sono DERIVATO. Test rossi, codice `7ca55ae`; mutanti VD133, VD134, EV35 uccisi.
- **Punti 8 e 9:** test rossi `3b87b0d`, poi il codice.
  - **Tentativo rifiutato:** nuovo evento `tentativo` della riserva, solo prima dell'autorizzazione, senza consumo, con fase, motivo e snapshot dei registri. Un ritentativo identico non si duplica. L'esecutore lo registra quando il manifesto della finestra ha anomalie e mette i tentativi precedenti nell'impegno (DGS-18 Q3).
  - **Rilascio con autore:** il rilascio esige chi lo chiede e il motivo; un evento scritto a mano senza autore rende il registro illeggibile (DGS-19).
  - Mutanti PR15–PR18, EV36, EV37: 6/6 uccisi su 3.13.
  - Il test del giorno omesso ora si aspetta un solo evento nuovo, il tentativo; aggiornato anche l'atteso di G in `ricevuta_127.py`.

## 2026-11-26 · v2.12 (R19 di Gemini verificato)

- **R19 di Gemini** (`G-20261126-R19.md`, sul candidato `1431190`, ramo `rev/gemini-r19`, `c3c434d`) archiviato invariato e verificato.
  - Script di Gemini rieseguito su `7191156` (invariato) e su `94b9c92` (adattate solo le due chiamate a `rilascia`).
  - Le due corse sono identiche, tranne il vincitore nella gara CONC-2, con lo stesso esito.
  - Ricevuta: `laboratorio/ricevute/2026-11-26-verifica-r19/`.
- **Esito:**
  - 7 rilievi su 9 riprodotti sul codice attuale; R19-01 (#142) e R19-05 (#140) sono chiusi, con la prova nel log.
  - Nuovi difetti **#143** (critico), **#144–#148** (importanti, bloccanti per D-56) e **#149** (minore, latente).
  - **#142 riclassificato critico**, d'accordo con Gemini.
  - Tre scritte dello script non corrispondono al dato (r.17, r.19, sezione 6): vanno segnalate a Gemini.
- **Calcolo per #149:** `RV.quota(0.05, 1, 1) == 0.025` è True con l'α di D-38. Il falso rifiuto si raggiunge solo con α alterato.
- **Ultimo lotto:** aggiunti i requisiti 12–18; il requisito 10 è assorbito dal 14. R19 non avanza il contatore. Il prossimo giro di Gemini sarà sul candidato congelato dopo il lotto.

## 2026-11-26 · v2.13 (DGS-20)

- **DGS-20 archiviato.** R19 è archiviato non pulito e attribuito a `1431190`. Il prossimo giro va sul candidato congelato. D2 è la prossima prova senza strategia.
- **Correzioni verificate e applicate:**
  - audit: «1 critico, 5 importanti, 1 minore» (avevo scritto «sei importanti»); «15 dei 18 requisiti» (era «8 su 11»);
  - formula del banco riscritta come la propone il DGS;
  - limite dei falsi positivi: 0/100 al 95% = 2,95% [CALCOLATO];
  - «nessuna strategia provata» circoscritto alla verifica in riserva;
  - verifica R19: sonde #124 solo D1, D2, D3, D6a, D6b (D4 e D5 non nello script);
  - D-56 annotato: 0 giri accreditati e 0 dei 4 tentativi prima del congelamento;
  - #145: riesame verso «critico» aperto;
  - requisiti 15–17: criteri di chiusura più stretti; indice unico al congelamento.
- **Nuovo `guardian/PROCEDURA-D2-RICONCILIAZIONE-DEMO.md`:** procedura e prospetto per operazione. La demo è MT4 Raw e le specifiche sono MT5: il profilo va identificato prima di interpretare gli scarti. La decisione è del titolare.
- **Trovato:** il nome e il cognome del titolare compaiono in 28 file del repository (205 occorrenze), fra cui `TEMPLATE_RICONCILIAZIONE_DA25.toml` alla voce `operatore`, quasi tutti consegnati prima del 18/11. Non modificati (D-28: i documenti consegnati non si toccano). Portato al titolare come decisione.

## 2026-11-26 · v2.14 (D-57, D-58)

- **D-57:** il titolare sceglie la prova D2 (riconciliazione del Guardian sulla demo).
- **D-58:** nome del titolare sostituito in 27 file di `brain/` (166 sostituzioni, nessun residuo).
  - **Errore evitato:** la prima sostituzione aveva fatto fallire due righe del manifest delle consegne di Gemini.
  - I manifest non sono stati toccati. Gli originali sono verificabili al commit `636583b`: 9 file su 5 manifest, tutti uguali.
  - Il pacchetto V3.3 (D-17), che contiene il nome 6 volte, resta come eccezione da decidere.
  - Test `test_pipeline` e `test_esporta_redatto` verdi su 3.13 e 3.9.
  - Dettagli in `governance/REDAZIONE-NOME-20261126.md`.

## 2026-11-26 · v2.15 (#143 corretto)

- **#143 (critico, R19-02):** test rossi `efc5150`, poi il codice.
  - **Lanciatore:** una sola `--scheda`, anche nella forma `--scheda=X`; nel sigillo dell'ipotesi servono `esegui_verifica.py` e `avvio.py`; la scheda controllata viene passata all'esecutore.
  - **Esecutore:** niente abbreviazioni delle opzioni; esegue solo la scheda controllata.
  - **Mutanti:** AV01 e AV02 riallineati (li aveva segnalati il controllo di applicabilità); AV03–AV06, EV38 ed EV39 uccisi. AV03 sopravviveva al primo giro: il test si fermava per la regola sbagliata ed è stato rafforzato.
  - **Moduli** `test_esegui_verifica` e `test_esegui_h002` verdi su 3.13 e 3.9.
  - **Prova indipendente:** la sezione 1 delle sonde di Gemini, rieseguita: R19-02b `codice_manomesso_eseguito=False`; R19-01 percorso valido ancora `rc=0`.
- **Errore di Claude, senza danno:** un calcolo lanciato senza `-B` aveva lasciato bytecode in `brain/`. Il controllo dell'ambiente l'ha rilevato (`TestAmbiente` rosso). Bytecode cancellato, test verde.

## 2026-11-26 · v2.16 (#148 e #149 corretti)

- **#148:** il rapporto (cartella, o cartella madre che è un file) si controlla al passo 1. Il controllo «non scrivibile» è stato tolto, perché come root non si può provare: un mutante lì non dimostrerebbe nulla. Mutanti EV40 ed EV41 uccisi.
- **#149:** `RV.quota` calcola in frazioni esatte. Mutanti PR19, V11 e V12 uccisi.
- Test della riserva e dei rifiuti verdi su 3.13 e 3.9.
- **Sonde di Gemini, sezione 2, rieseguite** (`ricevute/2026-11-26-verifica-r19/log/chiusura_148_149_sonda_gemini_sezione2_py313.log`):
  - quota esatta;
  - R19-08 senza apertura, cioè senza consumo;
  - **R19-04 con α 0,15 ora completa la seconda verifica.** Prima la fermava per caso il falso rifiuto di #149. Il varco è #145, il prossimo.

## 2026-11-26 · v2.17 (#145 corretto)

- **#145 (R19-04):** test rossi `6917109`. **Errore di Claude nei test, corretto prima del codice:** il test della testa modificava una chiave del primo livello, che il codice ignora; la testa sta in `dati["riserva"]`.
- **Codice:**
  - unicità della verifica su tutte le versioni del registro delle prove;
  - α fissato a D-38;
  - testa del registro della riserva identica fra le versioni;
  - date consumate altrove non rileggibili.
- Mutanti EV42–EV46 uccisi. Moduli `test_esegui_verifica` e `test_riserva` verdi su 3.13 e 3.9.
- **Sonde R19-04 di Gemini rieseguite:** rifiutate per α (0,15 e 0,75). Limite dichiarato: la parte sulla storia con α corretto è provata solo dai test di Claude.

## 2026-11-26 · v2.18 (#147 corretto; date corrette)

- **#147 (R19-07):** test rossi `9014e93`.
- **Codice (`manifesto.py`):**
  - indirizzo identico a `DK.url_giorno`;
  - impronta di 64 cifre esadecimali minuscole su ogni riga valida.
- Mutanti MF10–MF13 uccisi su 3.13 e 3.9. Moduli `test_manifesto`, `test_diagnosi_manifesto` e `test_esegui_verifica` verdi su 3.13 e 3.9 (71 test).
- **Sonda 2E di Gemini** rieseguita senza modifiche al testo (l'involucro per leggere lo stato al rifiuto è dichiarato nel log): 07a dà un'anomalia; 07b viene rifiutata prima dell'autorizzazione, con 0 giorni consumati.
- **Compatibilità con i registri scritti dallo scaricatore**, provata sul codice storico:
  - le stesse 14.000 URL in tutte le versioni di `url_giorno` da quando esiste il registro;
  - `hexdigest()` su tutti gli esiti validi.
- **Limite:** i registri veri non sono stati letti. La diagnosi con soli conteggi sul Mac lo confermerebbe; la decisione spetta al titolare.
- Log: `ricevute/2026-11-26-verifica-r19/log/chiusura_147_*.log`.
- **Errore di Claude, corretto:**
  - **Che cosa:** ho datato **27/11** il lavoro del **26/11**. Riguarda il piano in CONTINUITA, le voci v2.15–v2.17, le date di correzione di #143, #145, #148 e #149 e lo stato dei requisiti.
  - **Prova:** le date dei commit, da `694c31a` (09:19 UTC) a `9014e93` (10:08 UTC), sono tutte del 26/11. Il 27/11 è solo il giorno della prova D2.
  - **Corretto** nei file vivi. **Non corretto** nei testi già mandati, `MANDATO-SONDE-CHIUSURA-GEMINI.txt` e `MESSAGGIO-20-DGS.md`: sono datati 27/11 ma sono stati spediti il 26/11.

## 2026-11-26 · v2.19 (#146 corretto; nuovi #150 e #151)

- **#146 (R19-06, a–e):** test rossi `1f683e9` e `9a3433b` (cifre a larghezza piena, trovate mentre scrivevo il codice).
- **Codice:**
  - `esegui_h002.controlla_fuso(periodi)` è generalizzato; senza argomenti resta com'era (N53 invariato);
  - `esegui_verifica` controlla il fuso sulla finestra di lettura e sullo sviluppo, prima di ogni lettura e scrittura;
  - ambiente ricontrollato prima dell'esito e alla ripresa;
  - `--ora` controllato con `[0-9]` e `strptime`;
  - soglia del veto finita;
  - ipotesi testo non vuoto, senza spazi ai bordi né caratteri di controllo.
- **Dimostrazione per (a) (DGS-20):**
  - stesso caso sintetico, fuso vero contro un tzdata con l'ora legale spostata di una settimana;
  - impronta dell'impegno identica (`2afcc4f2…`) e stesse sedute, ma 18 coppie diverse e sedute attive da 1.000 a 982;
  - Europe/Lisbon, che ha la stessa regola, dà lo stesso impegno e lo stesso esito.

  Ora è un test (`test_il_fuso_alterato_cambia_le_coppie_con_lo_stesso_impegno`).
- **Test aggiunto DOPO il codice, per i mutanti:** `test_fuso_alterato_solo_negli_anni_dello_sviluppo`. I periodi di H-002 coprono 2005–2026 e nascondevano i mutanti EV48 ed EV60.
- **Mutanti EV47–EV60:** uccisi su 3.13 (14/14) e su 3.9 (15/15, con EV31); log in `ricevute/2026-11-26-verifica-r19/log/chiusura_146_mutanti.log`. **Errore di Claude, corretto:** il nuovo controllo prima dell'esito duplicava il testo sostituito da EV31, che non era più univoco. L'ha trovato `test_mutanti_applicabili`; EV31 ora include la sua riga `if`.
- **Suite:** `test_esegui_verifica` e `test_esegui_h002` verdi su 3.13 e 3.9 (136 test, `-W error`).
- **Sonde R19-06 di Gemini** rieseguite sul codice corretto:
  - 06c, 06d e 06e sono rifiutate senza consumo e senza scritture;
  - 06a e 06b sono statiche;
  - lo script si ferma, come previsto, nel suo gestore su `aperture[0]` (`IndexError`), perché nessuna apertura esiste.
- **Nuovi difetti minori, trovati scrivendo i test:**
  - **#150:** `riserva.prenota` accetta un'ipotesi vuota;
  - **#151:** in `esegui_h002`, usato per lo sviluppo, `\d` accetta cifre non ASCII.

  Proposti come rinviabili; la classificazione D-56 va confermata.
- **Su #144:** il fuso alterato rendeva le sedute K = 0 in silenzio; la causa comune resta di #144.

## 2026-11-26 · v2.20 (#150 e #151 corretti)

- **Test rossi:** `1636c64`. Con l'orario a cifre a larghezza piena lo sviluppo di `esegui_h002` terminava con codice 0 e scriveva nel registro.
- **#150 (`riserva.py`):** la prenotazione esige un'ipotesi testo non vuoto, senza spazi ai bordi né caratteri di controllo. La regola sta in `applica`, quindi vale anche per un registro manomesso. Il registro canonico della riserva non esiste nel repository, né oggi né nella storia: nessuna prenotazione esistente viene invalidata.
- **#151 (`esegui_h002.py`):** `_ORA_ISO` usa `[0-9]`.
- **Test (e) di #146 adeguato** (dichiarato): ora prova i due livelli.
  - La riserva rifiuta la prenotazione con ipotesi vuota.
  - L'esecutore, con scheda a ipotesi vuota e prenotazione valida, rifiuta al passo 1, prima del confronto delle ipotesi.
- **Mutanti:** PR20–PR24 e N70 uccisi su 3.13 e 3.9. In ogni corsa la copia non mutata ha superato la suite del file (percorso: riserva, manifesto ed esegui_verifica; esecuzione: esegui_h002, riserva e le altre). Log: `ricevute/2026-11-26-verifica-r19/log/chiusura_150_151_mutanti.log`.

## 2026-11-26 · v2.21 (sonde di chiusura di Gemini verificate)

- **Consegna `b290348`** (ramo `rev/gemini-sonde-chiusura`): archiviata senza modifiche; esaminata prima dell'esecuzione.
- **Riesecuzione su 3.13, in due copie:**
  - su `7f35740` riproduce l'output consegnato: `difetto_presente` identico in 26 righe su 26;
  - le 3 differenze di stato sono d'ambiente (traceback, messaggio di `json`, nome del file temporaneo);
  - riprodotta anche l'inversione di S-146a: stessa impronta dell'impegno, «promossa» +0,5363 contro «bocciata» −0,2796.
- **Sul codice attuale `0c28299`:**
  - tutti i rilievi danno `false`, tranne **S-144** (#144 aperto);
  - percorsi validi e sonde #124 sono `false`;
  - ho letto lo stato riga per riga.
- **Limite di #145 chiuso:** la parte sulla storia era «provata solo dai test di Claude». Ora è provata anche da S-145 (b): con α corretto, «date già consumate in un'altra versione», 0 letture, 0 eventi.
- **Limiti dichiarati:**
  - S-149 ora si ferma per α ≠ D-38 prima della quota;
  - S-147a/b lasciano registrato lo screening di sviluppo (ordine del percorso);
  - esecuzione solo su 3.13.
- **Ricevuta:** `ricevute/2026-11-26-verifica-r19/VERIFICA-SONDE-CHIUSURA.md`, con i due JSONL grezzi.

## 2026-11-27 · v2.22 (A1, D-59)

- **Decisione del titolare (D-59).** **Errore di Claude:** avevo presentato A1 come lavoro che non richiedeva decisioni, mentre `STATO-PROGETTO` la elencava fra le decisioni aperte. Ho chiesto prima di scrivere codice.
- **Test rossi:** `7e731f1`. Il vecchio `test_voce_doppia` è stato sostituito: dichiarava proprio il comportamento che D-59 cambia.
- **Codice:**
  - `manifesto.py`: identità = indirizzo, classe del contenuto, byte, impronta; traccia `doppioni`; messaggi bloccanti con il prefisso «voce doppia:», così la diagnosi continua a classificarli;
  - `esegui_verifica.py`: `doppioni` nell'impegno, per la lettura e per lo sviluppo;
  - `diagnosi_manifesto.py`: `doppioni_unificati` contati a parte, senza cambiare «pulito».
- **Test del percorso ordinario adeguato** alla nuova chiave del blocco sviluppo dell'impegno (dichiarato).
- **Suite:** prima dell'adeguamento, in `test_manifesto`, `test_diagnosi_manifesto`, `test_esegui_verifica`, `test_riserva` e `test_mutanti_applicabili` (128 test) falliva solo quel test, su 3.13 e su 3.9. Dopo l'adeguamento l'ho rieseguito e passa su entrambe le versioni.
- **Mutanti:** MF02 ricontrollato, più MF14–MF21, EV61 ed EV62: **11/11 uccisi su 3.13 e su 3.9**, con la copia non mutata verde (log `ricevute/2026-11-27-accettazione/log/a1_d59_mutanti.log`). Un mutante senza l'indirizzo nell'identità sarebbe **equivalente** (le righe con un indirizzo diverso da quello atteso sono già scartate da #147), quindi non è stato aggiunto.
- **Da fare:**
  - confermare al DGS la classe comune di «in-cache-non-registrato»;
  - sui registri veri, la diagnosi sul Mac dirà se i 236 doppioni BID sono identici anche in esito e byte (il 23/11 era stata confrontata solo l'impronta).

## 2026-11-27 · v2.23 (DGS-21 e DGS-22: tabella d'accettazione e scheda D2)

- **Archiviati senza modifiche:** DGS-21 (casi e tolleranze) e DGS-22 (riscontro su Gemini). La revisione preparatoria di Gemini, a cui DGS-22 risponde, non è nel repository.
- **`piano/ACCETTAZIONE-ULTIMO-LOTTO.md`:** i casi di DGS-21 con le rettifiche di DGS-22, ciascuno con il commit e la prova sul codice attuale.
  - La rettifica 0,025 = 1/40 è ricalcolata: 1.489 giorni.
  - Codici d'uscita attuali letti nel codice: I e Q danno 3, da congelare.
  - L'inversione del verdetto di S-146a, [NON VERIFICATO] per il DGS, è riprodotta da Claude (`b906018`).
- **Due scarti nuovi, provati:**
  - **#152:** errore tardivo di consegna del rapporto → codice 1 e file temporaneo orfano;
  - **#153:** un'opzione ripetuta vale l'ultima.
- **Prove da aggiungere:** una sola data in comune, l'oracolo del fuso, la provenienza nel catalogo di sviluppo, gli argomenti dal processo, la concorrenza a turni fissati.
- **Guardian, verificato nel codice** (DGS-22 lo riferiva da Gemini come [NON VERIFICATO]):
  - `limiti.margine` è la distanza dell'equity dal limite di drawdown, non il margine del broker;
  - `perdita_allo_stop` somma le commissioni solo se le si passano, e usa il valore assoluto;
  - le commissioni sono un dato d'ingresso, non un calcolo.

  Esempio illustrativo eseguito: 0,01 lotti, 5 USD → 5,0000 USD lordi.
- **`guardian/SCHEDA-D2-PER-IL-TITOLARE.md`:** che cosa prevede il Guardian, le foto da fare a posizione aperta, le tolleranze da approvare.
- **`PROCEDURA-D2`** corretta: D-57 è già decisa; le tolleranze non sono in DA-25; il margine non ha una previsione del Guardian.

## 2026-11-29 · v2.24 (#152 e #153 corretti; D2 in corso; D-60, D-61; DGS-24)

- **#152 e #153:**
  - test rossi prima;
  - codice in `esegui_verifica.py`: `RapportoNonConsegnato`, codice 2, nessun file orfano; opzioni ripetute rifiutate;
  - suite verdi su 3.13 e 3.9; mutanti EV63–EV67 uccisi 5/5 su entrambe le versioni;
  - log: `ricevute/2026-11-27-accettazione/log/chiusura_152_153.log`.
- **Prova D2:**
  - piano e previsioni congelati prima di operare (`guardian/d2/`);
  - S1, aperta fuori piano: P&L e margine concordi, commissione discordante;
  - errori di Claude registrati: il margine sbagliato di un fattore 10 nell'esempio e l'istruzione ambigua;
  - O1 da fare.
- **D-60** (tolleranze) e **D-61** (criteri di ripensamento, «non va semplificato, va aggiustato»).
- **DGS-24** archiviato; verifica di compatibilità della fase 1 scritta (`guardian/VERIFICA-FATTIBILITA-FASE1-20261129.md`).
- **Messaggio 21 al DGS** completato.

## 2026-11-29 · v2.25 (DGS-25 applicato)

- **DGS-25** archiviato. I numeri sono ricalcolati e coincidono: potenze, 984 e 2.401 trade minimi per arrivare al 50%, 0,6048, 188,50.
- **Prova D2:**
  - profilo del conto dichiarato «non verificato»;
  - un'unica istruzione vigente per O1;
  - P&L con il segno esplicito (`pnl_lordo`) e controllo sintetico (4 casi più S1);
  - la previsione di O1 è invariata.
- **D-59:** classe comune confermata dal DGS. In TDD, la provenienza di ogni osservazione dei doppioni; mutante MF22 ucciso su 3.13 e 3.9.
- **Tabella d'accettazione:**
  - una sola data in comune: mutanti EV68 ed EV69 uccisi su 3.13 e 3.9;
  - provenienza nello sviluppo provata;
  - riepilogo di #152 e #153 aggiornato.
- **Criteri D-61:** pareri del DGS annotati riga per riga. Restano da decidere dal titolare la riga 9 (valuta e natura), la definizione di «pronta» e la regola di ripartenza.
- **Verifica fase 1:**
  - app identificate con `codesign`;
  - la versione desktop si avvia;
  - il login desktop fallisce perché punta a «FirstPrudentialMarkets-Demo» invece che a «…CY-Demo»: il Diario dice `ping … is n/a` e `connect failed`.

## 2026-12-01 · v2.26 (righe «da provare» della tabella d'accettazione; #154)

- **Prove aggiunte dal processo vero** (il comportamento c'era già), verdi su 3.13 e 3.9:
  - argomenti in ordine diverso con le forme `=X` mescolate: codice 0, «completata», rapporto identico al record;
  - posizionale inatteso, `--ora` assente, opzione sconosciuta: `argparse`, codice 2, nessuna scrittura;
  - `--ora ""` e `--prenotazione ""` in un repository pronto: codice 2 con il motivo giusto, registri invariati;
  - oracolo indipendente del fuso ai confini dell'ora legale (marzo e ottobre 2026).
- **Codici 3 dal processo vero** (ricevute che mancavano per congelare l'interfaccia): Q con una scheda a m = 2 → codice 3, nessun consumo, rifiuto durevole; I con un byte in più in un file ASK della finestra e il registro dello scaricamento invariato → manifesto passato, autorizzazione, fermo alla lettura, codice 3, «non decidibile», consumo conservato. Verdi su 3.13 e 3.9. Nessuna riga della tabella resta «da provare».
- **Diagnosi del manifesto (contorno) estesa per #144:** conta le sedute di Londra attese che il registro dà senza dati (test rosso prima; DM14–DM17 uccisi, 17/17 su 3.13 e 3.9). Le lacune nei minuti non si misurano senza decodificare la riserva: domanda al DGS.
- **#154 trovato e corretto** chiudendo la riga «concorrenza a turni fissati» (DGS-21 caso 14):
  - stessa prenotazione, due lavoratori dopo lo screening: se il secondo arrivava al ricontrollo mentre il primo leggeva, riceveva la «ripetizione tecnica» e leggeva anche lui (2 letture); il primo cadeva alla rendicontazione;
  - correzione: `autorizza` riceve lo stato visto all'inizio (`gia_autorizzata`); chi ha visto «prenotato» e trova «autorizzato» è fermato, «verifica già autorizzata», codice 2, nessuna scrittura; senza l'argomento resta la regola di prima;
  - mutanti nuovi EV78, PR25, PR26.
  - **residuo dichiarato, dimostrato sul codice corretto** (`ricevute/2026-12-01-accettazione/`): un secondo processo che parte da zero dopo l'autorizzazione, mentre il primo legge, è indistinguibile da una ripresa dopo una caduta e legge anche lui; l'esito resta uno. Rinvio a D-55 (testimone).
- **Errori di Claude:**
  - ho modificato l'albero di lavoro mentre girava una corsa di mutanti che copia l'albero **a ogni mutante**: i mutanti copiati dopo i test rossi sarebbero stati uccisi da quei test. Corsa fermata prima di ogni esito (registro: solo «M00 verde»). Contromisura: le corse dei mutanti si fanno da una copia fissa del commit candidato (`git worktree`), non dall'albero di lavoro;
  - il primo test rosso del caso T2 (commit `c895574`) non riproduceva il turno del DGS: faceva partire il secondo lavoratore da zero dopo l'autorizzazione del primo, cioè il caso della ripresa. Riscritto col turno giusto (entrambi dopo lo screening); il test riscritto è rosso sul codice di prima («B non è stata fermata») e verde con la correzione;
  - ho creato per sbaglio la cartella `brain/ricevute/` invece di `brain/laboratorio/ricevute/`; spostata prima del commit.
- **Esiti del 02/12 sulla copia fissa di `7f74954`:** suite su 3.9 verde (246; 3.13 già verde); mutanti EV08, EV36, EV70–EV78, PR25, PR26: 13/13 uccisi su 3.13 e su 3.9; VD135–VD136: 2/2 su entrambe. **#144 e #154 corretti** nel registro dei difetti.
- **#109 riaperto e riclassificato importante** (prova del 02/12, log su `2c9c574`): togliendo i soli 30 minuti 08:00–08:30 di un lato da una seduta vinta, nessuna lacuna è registrata; col BID la seduta diventa (0, 0), con l'ASK diventa una perdita (−1,08 R invece di +1,42 R). La riga del requisito 13 «lacuna nell'intervallo d'apertura» non è conforme. Regola da chiedere al DGS.
- **Passi prima del congelamento, fatti il 02/12 su `7076374`** (non è ancora il candidato: #109 è aperto):
  - sonde r20 di Gemini rieseguite invariate: 26/26 senza difetto su 3.13 e 3.9, stato osservato identico; S-144 chiusa per stato osservato (`ricevute/2026-12-02-revisione-interna/`);
  - revisione interna del codice cambiato da `7f35740` (sei file del perimetro): nessun difetto nuovo oltre #109.
  - **Errore di Claude:** nel resoconto delle sonde avevo scritto «nessuna impronta di 64 cifre» senza leggere l'esito del controllo, che ne trovava 3 (impronte dell'impegno di esecuzioni sintetiche). Corretto.
  - **Rinviata:** la campagna completa dei mutanti. La correzione di #109 cambierà il codice, quindi la campagna va fatta una volta sola, sul candidato.

## 2026-12-02 · v2.27 (DGS-26 ricevuto)

- **DGS-26** archiviato (`collaborazione/da-chatgpt/`). Numeri [CALCOLATO] ricontrollati e concordi: 495/525 = 94,29%; +1,42 → −1,08 = −2,50 R; 175 − 30 = 145 ≥ 44; quota 1/80.
- **Oracolo del fuso rafforzato** come chiede il DGS: il 25/10/2026 le 00:30 e le 01:30 UTC sono entrambe le 01:30 locali; il test ora distingue le due occorrenze (UTC+1, `fold` 0; UTC+0, `fold` 1). Prima controllava solo l'ora: non distingueva. Verde su 3.13 e 3.9.
- **Dipendenze storiche di H-002, lette nel codice** (`orb_londra.prepara`, righe 145–157): lo storico delle 20 sedute usa il range BID 08:00–08:30 e lo spread del primo minuto eseguibile dalle 08:30. Un buco dopo l'ingresso tocca solo la sua giornata.
- In attesa delle decisioni del titolare su #109 e sul perimetro di #154.
- **D-62** registrata: tolleranza zero 08:00–16:45 su BID e ASK, misura solo sullo sviluppo, una sola copia sul Mac per le verifiche vere, propagazione a 20 sedute solo per le lacune prima delle 08:45.
- **Fatto verificato nel codice, che precisa D-62:** `dukascopy.decodifica` scarta i record con volume zero (riga 217, «minuto senza scambi»). Un minuto assente dopo la decodifica può essere un buco vero (record mancante) o un minuto senza scambi (innocuo: il prezzo non si muove). La misura conta i due casi e le due letture della regola (R e S).
- **Strumento di contorno `studi/misura_lacune.py`** (test rossi `39961bf`, poi verde): solo sviluppo (rifiuta prima del 15/11/2023 senza aprire file), solo orari e volumi, uscita a soli conteggi, BID/ASK/entrambi, prima e dopo le 08:45, propagazione troncata al bordo e senza doppi conteggi. 13 test verdi su 3.13 e 3.9; mutanti ML01–ML13 13/13 uccisi su entrambe. Procedura per il titolare: `dati/PROCEDURA-MISURA-LACUNE-SVILUPPO.md`.
- **Errori di Claude:** (1) il primo test dei feriali esclusi supponeva che le vigilie fossero sedute di H-002; `orb_londra.esclusi` le esclude già: corretto prima del codice; (2) due comandi `python3 -c` senza `-B` avevano lasciato file `.pyc` nell'albero (non tracciati); rimossi.
- **Misura sullo sviluppo eseguita dal titolare** (commit `fd9186f`, codice 0): 0 minuti senza record, 22 senza scambi per lato, sempre su entrambi i lati; regola R 0 sedute scartate, S 25 su 754 (3,3%). Ricevuta trascritta in `ricevute/2026-12-02-misura-lacune/`. **D-63:** il titolare sceglie R+.
- **#109 nel codice** (test rossi `e3b396f`, codice `ed4d0f8`): regola R+ nel percorso ordinario, dichiarata nel contratto H-003 (`dati_indispensabili`), con il controllo di coerenza con il simulatore (scritto dopo il codice: dichiarato). Modello di scheda aggiornato.
- **Mutanti riallineati (02/12):** il controllo dei bersagli di tutti i corridori ha trovato 5 mutanti del percorso senza bersaglio: EV73, EV74, EV75 e CB04 per la riscrittura di oggi, ed **EV09 rotto dalla correzione di #154 (`7f74954`) senza che me ne accorgessi**, perché la corsa mirata di quel giorno non lo comprendeva. Errore di Claude. Contromisura: prima di ogni corsa si controllano i bersagli di **tutti** i mutanti di tutti i corridori (148 percorso, 300 esecuzione, 136 verdetto, 40 simulatore: ora tutti unici).
- **Esito delle suite su `fd9186f`** (esclusiva di #154): 266 prove verdi su 3.13 e 3.9 (`ricevute/2026-12-02-misura-lacune/log/`).
- **Errore di Claude, trovato dalla corsa su `22d3c5b`:** 5 fallimenti e 2 errori su 3.13 e 3.9 nelle prove del fuso alterato (#146 a). Il controllo di coerenza di `ed4d0f8` confrontava anche il **nome** del fuso al passo 1, e fermava le prove del fuso alterato prima di `controlla_fuso` (che controlla la regola dell'ora legale, non il nome). Prima di salvare `ed4d0f8` avevo eseguito solo le due classi nuove, non tutta la suite. Correzione: il confronto sul nome è tolto (era anche più debole: un fuso col nome giusto e i dati sbagliati lo passava); la dichiarazione «Europe/London» resta obbligatoria nel contratto. Suite completa verde su 3.13 e 3.9 (344) **prima** del salvataggio. Log della corsa fallita in `ricevute/2026-12-02-misura-lacune/log/`. Contromisura: si salva codice solo dopo la suite completa del perimetro.

## 2026-12-02 · v2.28 (#109 e #154 chiusi; campagna completa avviata)

- **Corsa mirata sulla copia fissa di `928f155`** (staccata, rete bloccata): suite del perimetro 344 verdi su 3.13 e 3.9; mutanti EV09, EV73–EV75, CB04, EV78–EV89, PR25, PR26, CR01: **20/20 uccisi** su 3.13.18 e 3.9.25, equivalenti dichiarati 0. Log in `ricevute/2026-12-02-misura-lacune/log/` (`suite_928f155_*`, `mutanti_mirati_928f155_*`).
- **#109 CORRETTO** con la regola R+ (D-62, D-63) e **#154 CORRETTO, residuo compreso** (esclusiva di lettura, perimetro una copia, una macchina). Tabella d'accettazione: requisito 13 «lacuna nell'intervallo d'apertura» e requisito 14 «concorrenza a turni fissati» conformi; nessun aperto oltre D-55 e D-54.
- **Prove chieste da DGS-26, aggiunte al perimetro:** dipendenza dello storico (`19eec80`; una lacuna dalle 08:45 lascia identici storico e sedute successive, una nel range li cambia; prova di potere fatta: il test fallisce se lo storico usasse un intervallo che arriva alle 10:01) e ordine degli argomenti confrontato con l'invocazione canonica dallo stesso stato iniziale (`ca4f085`).
- **Campagna completa dei mutanti** avviata staccata su una copia fissa di `3a718c4` (codice identico a `928f155`: dopo cambiano solo test e documenti), 3.13 e 3.9. Controllo preliminare dei bersagli con lo script nuovo: 654 mutanti (percorso 148, esecuzione 300, verdetto 136, simulatore 40, diagnosi 17, misura 13), ogni sostituzione presente una sola volta, ogni file mutato compila, su entrambe le versioni.

## 2026-12-02 · v2.29 (#155 trovato e corretto; nuovo candidato `0989386`)

- **#155 trovato da Claude** cercando la prova chiesta da DGS-26 Q4, «una barra doppia non compensa un minuto mancante». La regola R+ la soddisfa già: confronta l'insieme dei minuti attesi, e la decodifica rifiuta un minuto ripetuto. Ma la prova dal percorso ha mostrato un difetto: un file della finestra con i byte del manifesto ma non decodificabile usciva **dopo l'autorizzazione e la lettura** senza esito durevole, con codice 2 e il messaggio falso «RIFIUTATA prima dell'autorizzazione o della lettura». Ogni nuovo tentativo rileggeva la finestra; il messaggio di «OHLC incoerente» porta i prezzi. Sonda e log: `ricevute/2026-12-02-misura-lacune/sonda_minuto_doppio.py`.
- **Test rossi** `959156a`; **correzione** `0989386`, con una regola sola da confermare col DGS:
  - non rimediabile con gli stessi byte autorizzati → **arresto I** (file non decodificabile, ASK identico al BID; numeri decimali tolti dal motivo, #73);
  - rimediabile → **fermo senza esito come T**, con il messaggio vero «FERMATA DOPO L'AUTORIZZAZIONE…». Prima anche **T** diceva «RIFIUTATA prima…»: stesso difetto di messaggio, ora chiuso.
- **Suite del perimetro** (con `test_dukascopy`): 377 verdi su 3.13 e 3.9 **prima** del salvataggio; il codice salvato è identico, file per file, a quello provato. Log `suite_correzione_155_*`.
- **Mutanti nuovi** CR02–CR04, EV90–EV92 (percorso), N71, N72 (esecuzione). Il controllo dei bersagli ha trovato **due mutanti non compilabili dopo le mie modifiche**: Q08, vecchio, il cui bersaglio era finito dentro il mio blocco `try`, e il mio CR04. Corretti prima di ogni corsa: 662 mutanti, tutti validi su 3.13 e 3.9.
- **Errori di Claude:** due prove «senza manifesto» scritte dopo il codice (dichiarate); la campagna avviata su `3a718c4` è stata fermata dopo pochi minuti perché il candidato cambiava (nessun esito usato).
- **Aiuto di prova** `tieni_esclusiva`: ora chiude l'uscita del processo figlio. L'avviso «file non chiuso» nei log delle suite veniva da lì, non dal codice.
- **In corsa, staccate, sulla copia fissa di `0989386`:** ricevute dal processo vero, sonde r20, sonde #109/#154/#155 prima e dopo; campagna completa dei mutanti su 3.13 e 3.9.
- **Campagna rilanciata su `8f034e3`** (14:30 UTC). Nella prima partenza, su `0989386`, il corridore del percorso si è fermato da solo: la copia non mutata (M00) superava il tempo massimo di 900 s sulla macchina carica. Nessun esito falso: il corridore non prosegue se M00 non passa. Tempo massimo portato a 3.600 s (`8f034e3`, solo nello strumento di prova; `git diff 0989386 8f034e3 -- '*.py'` tocca solo `mutazioni_percorso.py`). Nella partenza fermata, i mutanti mirati dell'esecuzione Q08, N71 e N72 erano già stati uccisi su 3.13 e 3.9 (log in `scratchpad`, rifatti nella campagna nuova).
- **Campagna interrotta dal riavvio del contenitore** (verso le 15:12 UTC, poco dopo la fine del turno di Claude). Esiti completi salvati in `ricevute/2026-12-02-candidato-0989386/log/campagna_8f034e3_*`: misura 13/13 e diagnosi 17/17 su 3.13 e 3.9; simulatore 40/40 su 3.13. Corridori interrotti a metà (verdetto su 3.13, simulatore su 3.9): rifatti da capo, non uniti; i log interrotti sono conservati con il suffisso `.interrotto`. Ripresa alle 17:12 UTC dalla stessa copia fissa di `8f034e3`. **Lezione:** le corse staccate non sopravvivono a un contenitore inattivo; Claude resta attivo durante la corsa e salva gli esiti a ogni corridore finito.

## 2026-12-03 · v2.30 (DGS-27, D-64; candidato `9ca1d90`)

- **DGS-27** archiviato con il suo script di verifica documentale. Il DGS conferma la regola di #155 e dà un parere favorevole, condizionato, al congelamento per la revisione.
- **Errore di Claude, trovato dal DGS:** nella misura sullo sviluppo avevo scritto che i minuti senza scambi erano «sempre negli stessi minuti sui due lati» e che R+ «scarta 0 sedute». «Entrambi» era una categoria della seduta: i conteggi per lato non lo dimostrano. Corretto nella ricevuta della misura, nel registro dei difetti (#109) e con una nota nel messaggio 23. Il conteggio giusto viene dall'integrazione della misura (D-64 punto 3), da far girare sul Mac.
- **Sonde di Claude** (`ricevute/2026-12-02-dgs27/`, su `8f034e3`):
  - #109: una lacuna alle 08:45, con 08:30–08:44 fermi, rendeva non valutabile solo la sua seduta ma cambiava **20 mediane** dello storico delle successive → nuovo **#156**;
  - #108: un minimo ASK sotto il minimo BID dava un **target falso** (−0,15 R → +1,39 R).
- **D-64** (titolare): propagazione fino al minuto dello spread; estremi contraddittori non eseguibili; misura da correggere e integrare.
- **TDD:** test rossi `f5cdd0e` (#108, #156), `a422a01` (#155 a categoria fissa), `3662197` (misura); correzioni `9ca1d90` e `1116a10`. Suite del perimetro 439 verdi su 3.13 e 3.9 prima del salvataggio; misura 17 prove, ML01–ML19 19/19 su entrambe.
- **Errori di Claude in questo giro:**
  - due test nuovi della misura corretti dopo il rosso: un campo spostato fuori da «minuti», che due prove vecchie confrontano per intero; il BID riscritto nel test dei contraddittori;
  - la prova delle categorie di #155 scritta dopo il codice;
  - le due sonde di DGS-27 non erano ancora salvate nel repository quando il contenitore si è riavviato. Erano rimaste su disco: le ho salvate subito dopo (`10e6997`), nessuna persa. Nella prima stesura di questa voce avevo scritto, al loro posto, una frase fra virgolette mai detta: corretta.
- **Campagna su `8f034e3` fermata** a metà del percorso: 76/154 su 3.13 e 70/154 su 3.9, nessun mutante vivo oltre gli equivalenti dichiarati. Il codice cambiava. Esiti salvati come `…FERMATO`.
- **In corsa, staccate, sulla copia fissa di `9ca1d90`:** campagna completa (676 mutanti, bersagli controllati) e ricevute sul candidato.

## 2026-12-03 · v2.31 (campagna completa sul candidato `f72acf6`; consegna 24)

- **Campagna completa** dalla copia fissa di `9ca1d90`, simulatore rifatto su `f72acf6`: **674 uccisi + 2 equivalenti dichiarati (VD13, MF09) su 676**, su 3.13.18 e 3.9.25. 0 sopravvissuti, 0 tempi scaduti, 0 mutanti non validi. Consuntivo: `ricevute/2026-12-03-candidato-9ca1d90/CONSUNTIVO-CAMPAGNA.md`.
- **O44** («spread cercato da dopo le 08:30») era sopravvissuto su `9ca1d90`: nessuna prova distingueva il minuto delle 08:30 da quello delle 08:31. Aggiunta la prova (`f72acf6`, scritta dopo il codice: dichiarato); ora 44/44.
- **Ricevute sul candidato:** 19 prove del gruppo su 3.13 e 3.9; sonde r20 26/26, identiche; sonde prima e dopo di #156, #108, #155, #154, #109. **Revisione interna** del tratto `7076374 → f72acf6`: nessun difetto nuovo.
- **#108, #156 CORRETTI**, #155 a categoria fissa. Scheda D-56 aggiornata.
- **Consegna 24 al DGS** pronta: `collaborazione/da-claude/consegna-dgs24/` (zip sha256 `9ae950fc…af16`, 47 prove) e testo da incollare.
- **Errori di Claude in questo tratto:**
  - nella bozza del messaggio 24 avevo letto male l'esempio ASK/BID del DGS: le due sequenze hanno la stessa barra;
  - nel consuntivo e nel messaggio avevo scritto che fra `9ca1d90` e `f72acf6` «cambiano solo» una prova e una sonda: vale per i file Python, il resto sono documenti e log;
  - la sonda di #108 calcolava «eseguibile» con la regola vecchia.
  Tutti corretti prima dell'invio.
- **Da fare dal titolare:** integrazione della misura sul Mac (D-64, 3).
- **Misura integrata sullo sviluppo** (D-64, 3), eseguita dal titolare su `1bdbcee`, codice 0. Su ciascun lato i 22 minuti senza scambi sono tutti su entrambi i lati (0 su un lato solo): **R+ scarta 0 sedute su 754**; 0 minuti contraddittori; S 25 su 754, come il 02/12. Ricevuta: `ricevute/2026-12-03-misura-integrata/`. Prima del giro buono, il titolare aveva rimandato per sbaglio il `cat` del file del 02/12 da una copia ferma a `5f69870` (senza l'integrazione): visto dal formato, nessun numero usato.

## 2026-12-03 · v2.32 (DGS-28)

- **DGS-28** archiviato con il suo script: candidato `f72acf6` tecnicamente pronto per il congelamento per la revisione; manca la decisione del titolare sul perimetro D-56. Approvata la forma prudente del messaggio di fermo.
- Lo **script del DGS** gira sul pacchetto 24 su 3.13 e 3.9 con lo stesso consuntivo.
- Il DGS ha ricevuto la versione del messaggio 24 senza la misura integrata («il nuovo conteggio sul Mac manca»): l'esito va mandato nel prossimo messaggio.
- **Correzioni documentali:** modello H-003 (frase su R+), rettifica datata di D-63.
- **Sonde nuove** (`ricevute/2026-12-03-dgs28/`):
  - #108 da `prepara` all'esito del trade: prima +1,413 R per un target falso invece di −0,118 R; sul candidato −0,118 R;
  - concordanza delle due regole «eseguibile»: 324 casi, 0 discordanze.
- **D-65 (titolare):** congelamento di `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85` per il primo giro contato D-56, su dati sintetici; D-54, D-55 e #92 restano aperti e bloccanti per l'accesso reale; la riserva resta chiusa. Il messaggio di fermo approvato da DGS-28 va nel mandato come nota; il codice non cambia prima del giro.
- **Scheda D-56 approvata** (perimetro scritto in testa). **Mandato per Gemini, giro contato 1**, pronto (`collaborazione/da-claude/MANDATO-GIRO-CONTATO-1-GEMINI.txt`), con i controlli indipendenti chiesti da DGS-28 (#108 da `prepara` alla simulazione, #156, #155, #154).
- **DGS-29** (testo incollato dal titolare): verifica della consegna 24 riprodotta dal DGS con il suo script (48 impronte, 674 + 2 equivalenti, 19 + 439 prove, 26 sonde) e misura integrata confermata sul JSON (R+ 0 su 754, S 25, 0 contraddittori). Il punto sospeso al §2 di DGS-28 è chiuso. JSON archiviato nella ricevuta della misura.
- **D-66 (titolare):** automazione completa fino alla demo, esecuzione compresa, con cinque protezioni (conto demo controllato a ogni ordine, sole credenziali demo, Guardian che blocca sulla demo, interruttore d'emergenza e notifiche, registro degli ordini). Sostituisce D-45 solo per la demo. Il reale resta escluso: decisione separata dopo la demo, con criteri scritti prima.
- **D-67 (titolare):** le idee H-003 le propone Claude, con fonte, probabilità a priori dichiarata come stima, potenza calcolata, falsi positivi, dati dal solo sviluppo; il titolare sceglie. Ogni idea provata conta nel registro unico; niente ricerca a tentativi sui dati; screening solo dopo la certificazione della macchina.

## 2026-12-04 · v2.33 (lavoro della notte: catalogo D-67 e strumenti di preparazione)

- **Valutazione delle idee** del titolare e di ChatGPT (03/12): `piano/VALUTAZIONE-IDEE-RICERCA-SPAZIO-AUTOMIGLIORAMENTO.md`, con il testo conservato.
- **Catalogo delle idee v0.1** (D-67): `laboratorio/ipotesi/CATALOGO-IDEE-D67.md`.
  - Sei idee studiabili con il banco di oggi e quattro «in attesa di banco».
  - Per ognuna: fonti (cercate e citate con collegamento), famiglia, obiezione provvisoria, fattibilità, probabilità a priori stimate e potenza calcolata. Controllo della formula: μ = 0,25, n = 1.000, σ = 1,25 → 24,35%.
  - Nessun dato toccato.
  - Dichiarato che i risultati di H-002 sullo sviluppo sono già noti (I-01).
- **Proposta di aggiunte al modello H-003:** `laboratorio/ipotesi/MODELLO-SCHEDA-H-003-AGGIUNTE-D67-PROPOSTA.md`. Comprende famiglia di meccanismo, che cosa ha visto chi propone, doppia lettura indipendente, scelte non prese dalla fonte, stato «in attesa di banco» e controllo di fattibilità. Da approvare.
- **Proposta del banco della preparazione assistita:** `piano/BANCO-PREPARAZIONE-ASSISTITA-PROPOSTA.md`, con 10 fonti inventate, busta chiusa e criteri scritti prima.
- **Strumento di contorno `studi/doppia_lettura.py`:**
  - in TDD: test rossi `18fc830`, poi il codice; 10 prove verdi su 3.13 e 3.9;
  - mutanti DL01–DL10, 9 eseguiti, 9/9 uccisi su entrambe. DL03 («ordine del banco perso») non è scritto: sul banco di oggi la sola differenza dell'esempio è una, quindi sarebbe equivalente;
  - dimostrazione sull'esempio «supera 100»: l'unica giornata segnalata è «rottura e rientro», lettura A ingresso alle 09:00, lettura B nessun ingresso (`ricevute/2026-12-04-doppia-lettura/`).
- Il codice del candidato congelato `f72acf6` non è stato toccato.

## 2026-12-04 · v2.34 (riepilogo del mattino e cruscotto in sola lettura)

- **Riepilogo del mattino** per il titolare: `piano/RIEPILOGO-MATTINO-20261204.md` (fatto, non arrivato, da decidere, limiti).
- **Cruscotto «Trading Brain oggi»** (spazio di lavoro v0, sola lettura): istantanea dei registri, nessun comando né credenziale. Copia dei dati e della pagina con impronte in `laboratorio/ricevute/2026-12-04-cruscotto/`.
- Rapporto di Gemini del giro contato 1: il ramo `rev/gemini-giro1` non c'è ancora (controllato alle 00:04 e alle 00:09 UTC).
- Il codice del candidato congelato `f72acf6` non è stato toccato.

## 2026-12-04 · v2.35 (D-68: le quattro scelte del titolare; modello H-003 aggiornato; bozza della scheda I-03; messaggio 26)

- **D-68** in `governance/DECISIONI.md`: approvate con «ok procedi» le quattro raccomandazioni del riepilogo del mattino (prima I-03, poi I-04 e I-02; aggiunte A–F; criteri del banco della preparazione assistita; obiezioni e probabilità a priori al DGS).
- **Modello H-003** (`laboratorio/ipotesi/MODELLO-SCHEDA-H-003.md`): applicate le aggiunte A–F (§0 famiglia e che cosa ha visto chi propone; §0-bis controllo di fattibilità; stato «in attesa di banco»; §10 doppia lettura; §12 scelte non prese dalla fonte). La proposta è segnata come approvata.
- **Bozza della scheda I-03** (`laboratorio/ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md`): nessun dato toccato. Dichiarata la contaminazione da E-001 (stessa famiglia, ultimo anno dello sviluppo). Scelte aperte: chiusura di riferimento, tratto predittore, unità R senza stop, giorni piatti. Serve un simulatore nuovo.
- **Messaggio 26 al DGS** (`collaborazione/da-claude/MESSAGGIO-26-DA-INCOLLARE.txt`): obiezioni e probabilità a priori per I-01…I-06, lettura dell'articolo di I-03 (il testo non è raggiungibile da questo ambiente il 04/12: tentati due indirizzi, entrambi rifiutati dalla rete), E-001 come contaminazione.
- Catalogo e banco della preparazione assistita aggiornati con la scelta del titolare.

## 2026-12-04 · v2.36 (simulatore di I-03; #157 test automatici rossi su GitHub; testi per gli altri modelli)

- **Simulatore di I-03** (`laboratorio/simulatori/momento_intraday.py`), variante base, in TDD: test rossi `3d98358`, codice `8f17386`, 3 prove aggiunte dopo il codice (dichiarate); mutanti MI01–MI22 22/22 su 3.13 e 3.9 da copia fissa di `ab079f2`. Ricevuta in `laboratorio/ricevute/2026-12-04-simulatore-i03/`.
- **Errori di Claude:** MI22 era equivalente per costruzione nella prima versione (riscritto); il codice `8f17386` è stato salvato prima della suite completa.
- **#157:** la suite completa locale ha mostrato `test_ci` rosso; dalle API di GitHub i test automatici del ramo sono rossi dal 01/12 23:23 (ultimo verde `c95a08e`), anche sul candidato congelato `f72acf6`. Sul candidato 32 suite eseguite, 31 verdi (858 prove) e `test_ci` rossa, su 3.13.18 e 3.9.25 (lavori 144106658770 e 144106659311; «29» era un conteggio sbagliato di Claude, rettificato l'08/12 dopo il resoconto di Gemini sul giro 1): fallisce solo l'elenco delle suite attese. Elenco corretto in `.github/scripts/suite_attese.txt`. Contromisura: esito delle suite su GitHub letto dopo ogni push e scritto nella ricevuta.
- **Testi da incollare:** `collaborazione/da-claude/PROMPT-FAMIGLIA-I03-SECONDO-MODELLO.txt` (seconda assegnazione della famiglia) e `PROMPT-FONTI-INVENTATE-BANCO.txt` (10 fonti inventate con busta chiusa per il banco della preparazione assistita).

## 2026-12-08 · v2.37 (rettifica del conteggio delle suite su `f72acf6`)

- **Errore di Claude:** in #157, nel messaggio 26, nel riepilogo del mattino e in v2.36 avevo scritto «29 suite verdi» sul candidato `f72acf6`. I log di GitHub (lavori 144106658770 e 144106659311) danno 32 suite: 31 verdi (858 prove) e `test_ci` rossa, su 3.13.18 e 3.9.25. Probabile causa: avevo contato i file `tests/test_*.py` (29) invece di leggere le righe dei log. Trovato perché il resoconto intermedio di Gemini sul giro 1 (Python 3.9.6) dice 31/32: coincide con i log. La conclusione non cambia: sul candidato fallisce solo l'elenco delle suite attese.
- Rettificati i quattro testi; il messaggio 26 scaricato prima dell'08/12 riporta ancora «29».

## 2026-12-08 · v2.38 (progetto dei collegamenti; messaggio di ripresa per Gemini)

- **Progetto dei collegamenti** (`piano/PROGETTO-COLLEGAMENTI-20261208.md`), PROPOSTA su richiesta del titolare (risposte dell'08/12: notifiche sul telefono, grafici e dati di mercato, connettori di Claude; «progetto scritto»). Nessun codice: rispetta D-66 (nessun codice d'esecuzione prima di D-56 e della prima strategia) e D-29 (nessuno guarda il periodo di verifica, TradingView compreso). Sette decisioni raccolte per il titolare al §7.
- **Messaggio per Gemini** (`collaborazione/da-claude/MESSAGGIO-GEMINI-RIPRESA-GIRO1.txt`): controlli prima di riprendere il giro 1 dopo lo spegnimento del Mac; il blocco di mutanti interrotto si rifà da capo; sezione «Interruzione» nella relazione.

## 2026-12-08 · v2.39 (DGS-30: archiviato e verificato; riconciliazione di #157; messaggio 27)

- **DGS-30** archiviato (`collaborazione/da-chatgpt/DGS-20261208-30-Riscontro-al-Messaggio-26.md`). Calcoli rifatti da Claude: tornano tutti. Citazioni dell'articolo e del documento CME **non verificate**: rete consentita dal titolare per academicweb.nd.edu e www.cmegroup.com, download bloccato dal controllo dei permessi della sessione.
- **Riconciliazione di #157** (`laboratorio/ricevute/2026-12-08-riconciliazione-157/`): sul candidato `test_misura_lacune` è partita e ha concluso verde su 3.13 e 3.9; attese 31, trovate 32, avviate e concluse 32, OK 31 (858 prove). Riesecuzione locale dell'08/12 identica a GitHub del 03/12, suite per suite.
- **Errore di Claude** (#157): «gli altri fallimenti sono test rossi voluti» era falso per `ed4d0f8` e `22d3c5b`, con una regressione vera corretta in `928f155`. Testo rettificato.
- **Catalogo D-67:** la «probabilità di promozione» è ora uno «scenario illustrativo» (DGS-30 §2).
- **Bozza della scheda I-03:** sezione sul riscontro del DGS (orari GC, segno zero, «fissaggio», a priori 4%, E-001).
- **Messaggio 27** al DGS (`collaborazione/da-claude/MESSAGGIO-27-DA-INCOLLARE.txt`).

## 2026-12-08 · v2.40 (DGS-29 bis: riscontro al messaggio 25, ricevuto in ritardo)

- **DGS-29 bis** (`collaborazione/da-chatgpt/DGS-20261204-29bis-Riscontro-al-Messaggio-25.md`): risposta del DGS al messaggio 25 del 03/12, consegnata dal titolare a Claude solo l'08/12. Il numero 29 era già usato per la verifica della consegna 24 (03/12): archiviato come «29 bis», senza toccare l'altro file. Nessun passaggio saltato verso il DGS: i messaggi 24, 25, 26 e 27 hanno numeri distinti; DGS-30 cita già questa risposta come «DGS-29».
- Calcoli rifatti da Claude: tornano tutti. Contenuto recepito:
  - criteri della demo nel progetto dei collegamenti (§5);
  - integrazioni della taratura in `laboratorio/PROPOSTA-TARATURA-COMPLETA.md`, da applicare;
  - punto 7 del messaggio 27.
- **Effetto del ritardo [DEDOTTO]:** nessun lavoro fatto dal 04/12 contraddice DGS-29 bis. Il progetto dei collegamenti diceva «il DGS scriverà le soglie»: in realtà le aveva già proposte. Corretto.

## 2026-12-08 · v2.41 (DGS-31: riscontro al messaggio 27)

- **DGS-31** archiviato (`collaborazione/da-chatgpt/DGS-20261208-31-Riscontro-al-Messaggio-27.md`). Calcoli verificati da Claude: coda binomiale 6,8933% a 33 e 4,7604% a 34; 0,0109 × 0,01 = 0,000109. L'impronta di DGS-30 calcolata dal DGS coincide con la copia nel repository (`1240d118…41eb`).
- **Giro 1:** il DGS conferma la ripresa dello **stesso tentativo**, con ricevuta ricostruibile. Le richieste per la relazione di Gemini sono in `collaborazione/da-claude/MESSAGGIO-GEMINI-RICEVUTA-GIRO1-DGS31.txt`.
- **#157:** classificato «difetto del controllo d'inventario CI sul candidato»; attribuzione a Gemini da confermare.
- **Scheda I-03:** pagine dell'articolo e del documento CME confermate dal DGS sulla fonte, non ancora da Claude.
- **Progetto dei collegamenti:** pareri favorevoli del DGS sul §1 e sul §3.a, con la prova a chat spenta e il controllo di causalità.
- **Indice dei riscontri con numero ripetuto** (DGS-31 §7):

  | Sigla | Data | Titolo | File |
  |---|---|---|---|
  | DGS-29 | 03/12 | Verifica della consegna 24 e della misura integrata | `DGS-20261203-29-verifica-consegna-24-e-misura.md` |
  | DGS-29 bis | 04/12 | Riscontro al Messaggio 25 | `DGS-20261204-29bis-Riscontro-al-Messaggio-25.md` |

- **Aperti:** firma dei criteri della demo (titolare); congelamento del protocollo di taratura; riconciliazione di E-001 con il registro delle prove; relazione finale di Gemini.

## 2026-12-08 · v2.42 (messaggio 28 al DGS: obiettivo +0,25 R e prova sul futuro)

- **Messaggio 28** (`collaborazione/da-claude/MESSAGGIO-28-DA-INCOLLARE.txt`): richiesta di parere al DGS, voluta dal titolare. Nessuna decisione.
- Contenuto: trade e anni necessari all'80% di potenza per effetti da +0,25 a +1,00 R (σ 1,00 e 1,25 del catalogo); effetto minimo confermabile con 100, 250 e 900 trade; limiti; domande su D-42, unità di misura, coerenza della demo, soglia per le prove in avanti in parallelo (D-46), selezione delle idee.
- Calcoli rifatti da Claude con `statistics.NormalDist`: con 3.140 trade a +0,25 R e σ 1,00 la potenza è 80,00%. Il caso σ 1,25 al 50% vale 49² = 2.401: l'arrotondamento per eccesso in virgola mobile dava 2.402, scartato.
- Rettifica rispetto a una tabella data in chat al titolare: usava σ 1,48 (27 anni per +0,25 R); qui si usano le dispersioni del catalogo (12,6–19,6 anni).
- La domanda d) tiene conto che D-46 conta già in N le prove in avanti: chiede solo come si alza la soglia.

## 2026-12-08 · v2.43 (DGS-32: riscontro al messaggio 28)

- **DGS-32** archiviato (`collaborazione/da-chatgpt/DGS-20261208-32-Riscontro-al-Messaggio-28.md`, SHA-256 `eac32805…086e719e`). L'impronta di DGS-31 calcolata dal DGS coincide con la copia nel repository (`065dc878…5107b6ee9`).
- **Calcoli rifatti da Claude** (`statistics.NormalDist`, Python 3): tornano tutti.
  - Le 36 celle della tabella dei trade e degli anni, con due decimali.
  - Potenza a 3.140 trade: 80,0046%.
  - Media vera all'80%: 0,4802 / 0,5502 (100 trade), 0,3772 / 0,4215 (250), 0,2934 / 0,3167 (900).
  - Con 100 trade a +0,25 R: superamento del metro 7,2145% e 5,9380%; media campionaria necessaria 0,396 e 0,445; bocciatura (U < +0,10 R, D-31) 0,0270% e 0,0789%; inconclusivo 92,76% e 93,98%.
  - Bonferroni su 10 strategie al 2,5% unilaterale: quantile 2,8070, 5.326 trade all'80%.
- **Non verificati da Claude:** i due riferimenti esterni (Lo 2002 sullo Sharpe; Tian e Ramdas sul controllo online dell'errore), non aperti.
- **Errore di Claude (messaggio 28 e chat):** «con 100 trade la demo attesta solo un vantaggio vicino a +0,5 R» era sbagliato. +0,48 / +0,55 R è la media **vera** che dà l'80% di potenza; il confine che la demo può attestare resta +0,20 R. Il messaggio 28 resta com'è stato inviato.
- **Parere del DGS:** mantenere D-42 e la prova confermativa sul futuro di D-46; misurare la fattibilità di ogni candidata alla scadenza; due misure affiancate (R netto per trade e rendimento netto per seduta a rischio comparabile); budget d'errore e regole di lettura per le prove in avanti fissati prima del via.
- **Progetto dei collegamenti §5:** aggiunta l'integrazione DGS-32 sul verbale della demo (esecuzione e vantaggio separati), come proposta da decidere.
- **Decisione proposta al titolare** (DGS-32): mantenere D-42; fissare prima della prima prova in avanti orizzonte, budget d'errore, regole di lettura e inconclusivi; verbalizzare separatamente esecuzione e vantaggio economico nella demo. Non ancora decisa.

## 2026-12-08 · v2.44 (D-69: obiettivo economico e prova sul futuro)

- **D-69** registrata in `governance/DECISIONI.md`: il titolare approva la proposta di DGS-32. Si mantiene D-42; prima della prima prova in avanti confermativa si fissano scadenza, budget d'errore, regole di lettura e trattamento degli inconclusivi; il verbale della demo separa esecuzione e vantaggio.
- **Progetto dei collegamenti §5:** l'integrazione DGS-32 passa da «proposta» ad «approvata (D-69)».
- **Da fare:** bozza delle regole della prova in avanti (punto 2 di D-69) e calcolo di fattibilità di I-03 alla scadenza.

## 2026-12-08 · v2.45 (fattibilità di I-03 e messaggio 29 al DGS)

- **Fattibilità di I-03** (`laboratorio/ipotesi/fattibilita/`: rapporto, script `fattibilita_i03.py`, uscita): richiesta da DGS-32 §a e D-69. Solo aritmetica sulle ipotesi del catalogo, nessun dato di mercato. Esito: sul solo oro, a +0,25 R, promozione 11–39% fra 1 e 5 anni; a +0,30 R 57% in 2 anni; con 8 mercati indipendenti 85% in 2 anni, 49% con correlazione 0,2. Un'idea senza vantaggio si boccia entro un anno in circa un caso su tre.
- **Messaggio 29** al DGS (`collaborazione/da-claude/MESSAGGIO-29-DA-INCOLLARE.txt`): ricevuta di DGS-32, D-69, fattibilità, domande su lettura progressiva, forma a portafoglio, riduzione del rumore, orizzonte e ordine delle idee.
- Errore di Claude corretto prima del commit: nel rapporto l'impronta abbreviata dello script finiva con cifre sbagliate.

## 2026-12-08 · v2.46 (DGS-33: riscontro al messaggio 29)

- **DGS-33** archiviato (`collaborazione/da-chatgpt/DGS-20261208-33-Riscontro-al-Messaggio-29.md`, SHA-256 `84dcb355…2a0d04a6`). L'impronta di DGS-32 calcolata dal DGS coincide con la copia nel repository.
- **Calcoli rifatti da Claude:** tornano tutti. Quattro casi della tabella (11,379% / 0,0012% / 88,620%; 7,646% / 0,0191% / 92,335%; 0,00062% / 22,523% / 77,476%; 55,021% / 44,979%); 18,6% a due anni; s = 0,0663723, soglia 0,3300874, z 1,206638 (esatto) e 1,206674 (con 1,96); Wald 62,58% e 37,15%; 3,89 / 7,85 / 15,57 anni; 1.512 trade equivalenti per 8 mercati, ρ 0,2, 2 anni.
- **Osservazione accolta:** nel rapporto di fattibilità il controllo a mano usava 1,96 mentre lo script usa il quantile esatto. Convenzione dichiarata nel rapporto.
- **Non verificati da Claude:** p. 386 dell'articolo (costi esclusi dallo Sharpe 1,42) e i due riferimenti metodologici (linee guida FDA su letture e futilità; dispense sulle variabili di controllo).
- **Pareri del DGS:** due letture a 6 e 12 mesi, la prima solo per futilità, promozione solo alla fine; collaudo del disegno prima dell'uso; paniere come ipotesi distinta, per ora solo proposta metodologica; leva della variabile di controllo accantonata per I-03; I-03 resta prima per preparazione e banco, con una graduatoria separata per la coda confermativa.
- **Decisione proposta al titolare** (testo del DGS-33): ordine D-68 per preparazione e banco; primo ciclo confermativo di al massimo 12 mesi con lettura intermedia di sola futilità e lettura economica terminale; ammissione con fattibilità prudente ≥ 50% a +0,25 R alla quota assegnata; I-03 sul solo oro in osservazione; paniere in una scheda dedicata quando il perimetro multimercato sarà autorizzato. Non ancora decisa.

## 2026-12-08 · v2.47 (simboli del conto demo)

- **Elenco dei simboli del conto demo MT4** (`dati/costi/SIMBOLI-DEMO-MT4-20261208.md`), dalle schermate del titolare: solo nomi e descrizioni, nessun dato del conto, nessun grafico usato. Materie prime viste: oro, argento, platino, WTI, Brent, gas naturale, rame, alluminio, nichel, piombo, zinco. Nessun prodotto agricolo nelle cartelle aperte; tre cartelle non aperte.
- Osservazione: cinque simboli riportano nella descrizione una scadenza già passata. Da verificare.

## 2026-12-08 · v2.48 (messaggio 30 e DGS-34: paniere misto, seconda piattaforma, alternative)

- **Messaggio 30** archiviato (`collaborazione/da-claude/MESSAGGIO-30-DA-INCOLLARE.txt`): è la bozza mostrata in chat, inviata dal titolare. Prima dell'invio non era stato salvato un file: lo si annota.
- **DGS-34** archiviato (`collaborazione/da-chatgpt/DGS-20261208-34-Riscontro-al-Messaggio-30.md`, SHA-256 `ad68ac56…ad57a7f9`). L'impronta di DGS-33 calcolata dal DGS coincide.
- **Calcoli rifatti da Claude:** tornano tutti. (11, 28, 82) e (24, 74, 478); tabella del §1; 1.537 / 2.401 trade e 6,78 / 10,59 mercati effettivi; ρ_fra massimo 0,0812 e 0,0172; 13,61 mercati effettivi a frequenza 0,7; flussi indipendenti 18,6% / 25,6% / 51,3% / 70,5%; £20 per il Long Gilt; 60 USD per la coppia di azioni; 0,18 unità di budget.
- **Errore di Claude (messaggio 30 e chat):** avevo scritto che la fonte di I-03 tratta le materie prime con un esempio sull'S&P 500. Secondo il DGS (tabella 6, p. 387) studia quattro classi: indici azionari, titoli di Stato, materie prime e valute. [NON VERIFICATO da Claude: PDF non letto.]
- **Non verificati da Claude:** le cifre della tabella 6 e della p. 386; le pagine di Interactive Brokers, CME, IG Italia, Bank of Canada; gli studi di Heston, Korajczyk e Sadka e di Gao e altri.
- **Pareri del DGS:**
  - il paniere misto congelato è una candidata legittima, prima fra gli approfondimenti documentali multimercato;
  - nessuna via ha oggi una fattibilità prudente dimostrata sul conto;
  - la seconda piattaforma resta un'opzione tecnica;
  - priorità: paniere materie prime–indici, poi titoli di Stato come componente, fixing valutari come idea separata, azioni lungo/corto e finestre aggiunte in secondo piano;
  - due grandezze (R per trade e risultato giornaliero sul budget di rischio) con ponte economico congelato prima;
  - i calcoli su correlazioni ipotetiche sono pianificazione, non moltiplicano N.
- **Prossimo passo documentale proposto dal DGS:** mappa dei contratti attivi, delle chiusure di riferimento e dei costi per fascia oraria.
- **Decisioni del titolare ancora aperte:** proposta di DGS-33 (12 mesi, futilità a 6 mesi, ammissione al 50%, I-03 oro in osservazione); nuovi laboratori; seconda piattaforma; data della prova.

## 2026-12-08 · v2.49 (messaggio 31: ricevuta di DGS-34 e ricerca su altri usi delle correlazioni)

- **Messaggio 31** preparato (`collaborazione/da-claude/MESSAGGIO-31-DA-INCOLLARE.txt`), salvato prima dell'invio. L'invio è a cura del titolare. Contiene la ricevuta di DGS-34 e la richiesta del titolare: cercare altri modi, come le coppie di mercati correlati, di usare le correlazioni per arrivare prima a una decisione.
- **Calcolo [CALCOLATO]** `laboratorio/ipotesi/fattibilita/coppie_correlate.py` (SHA-256 `c3aedd3b…2175548c6d`), con l'uscita in `coppie_correlate_output.txt`, identica su Python 3.13 e 3.9. Solo aritmetica, nessun dato di mercato; le correlazioni sono ipotesi.
  - Rumore residuo σ√(1−ρ²): servono 1.601 / 1.130 / 597 trade per l'80% con ρ 0,7 / 0,8 / 0,9, contro 3.140 con una gamba sola.
  - Per più coppie correlate fra loro: con 4 coppie a σ 0,6 la potenza a 12 mesi è 70,9% / 59,5% / 51,0% per ρ fra coppie 0 / 0,1 / 0,2; con 8 coppie è 94,4% / 77,7% / 63,0%.
  - Unità R della coppia: se R si riscala sul rumore della coppia e il confine resta +0,20 R, i trade scendono da 1.130 a 167, ma solo perché il confine in denaro scende al 60%. Con il confine convertito in denaro tornano 1.130.
- **Rettifica di una cifra detta in chat:** il «71% con 4 coppie» valeva solo per coppie indipendenti fra loro; ora la dipendenza fra coppie è dichiarata.
- I calcoli su correlazioni ipotetiche sono pianificazione (DGS-34), non prove in N.
- **Nessun cambiamento al codice di esecuzione o alle decisioni.**

## 2026-12-09 · v2.50 (notte: fonte di I-03 verificata sul testo originale)

- **Piano della notte** in `piano/LAVORO-NOTTE-20261208.md`.
- **Fonte di I-03 verificata da Claude** (`laboratorio/ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md`): PDF pubblico dell'articolo di Baltussen, Da, Lammers e Martens (JFE 142, 2021, 377–403), SHA-256 `623ba824…7a0acec57`. Il PDF non entra nel repository.
- **Tutte le citazioni del DGS controllate tornano:** tabella 6 (p. 387) per le quattro classi; costi esclusi (p. 386); predittore e filtri (p. 381); orari di GC (p. 383 e p. 396); regressione di GC (p. 399); scala ×100 (p. 383); regressione aggregata delle materie prime (p. 383 e p. 398).
- **Aggiornati:** la scheda I-03 (nuova sezione del 09/12), la riga della sezione E in `FATTIBILITA-I03-20261208.md`, il §1 del messaggio 31 (non ancora inviato).
- **Restano non verificati da Claude:** il documento CME 25-467; le pagine di Interactive Brokers, CME e IG Italia; gli studi di Heston, Korajczyk e Sadka e di Gao e altri.

## 2026-12-09 · v2.51 (notte: proposta di taratura v0.2 con le integrazioni di DGS-29 bis)

- **`laboratorio/PROPOSTA-TARATURA-COMPLETA.md` v0.2:** le integrazioni di DGS-29 bis sono ora nel testo del protocollo (unità della replica, pilota separato, scenario B al confine +0,20 R, F e P nello scenario A, L e C appaiati per seme, criteri esatti), con una tabella di provenienza. **Non congelato:** le soglie segnate [DA FISSARE] sono del titolare, sentito il DGS.
- **Calcolo [CALCOLATO]** `laboratorio/taratura/taratura_binomiale.py` (SHA-256 `5e273648…0938b3ed5`), aritmetica razionale, uscita identica su Python 3.13 e 3.9. Tornano le cifre di DGS-29 bis (4,7604%, 6,8933%, 3,6014%).
- **Nuovo:** potenza del controllo di eccesso con 1.000 repliche: 25,28% / 59,21% / 85,37% / 99,41% per un tasso vero al confine del 3 / 3,5 / 4 / 5%. Con 1.000 repliche un eccesso al 3% passa inosservato tre volte su quattro: se è rilevante servono più repliche nello scenario B.

## 2026-12-09 · v2.52 (notte: proposta di riconciliazione di E-001)

- **Proposta** `laboratorio/studi/RICONCILIAZIONE-E001-PROPOSTA-20261209.md` (DGS-30 §4, DGS-31 §5). Nessun registro modificato, nessun dato letto.
- **Fatti verificati nel codice:**
  - il solo registro delle prove valido, `laboratorio/registro_prove.json`, non esiste e non è mai esistito nella storia del repository;
  - il suo schema conta in N solo le prove selezionabili dichiarate al sigillo e non ha un posto per le esplorazioni;
  - `trial_registry.json` è ereditato, non vale (D-34) ed è vuoto;
  - le esplorazioni entrano in N per ipotesi, attraverso la scheda (modello H-003 §0 e §7).
- **Inventario dei tagli di E-001** dal codice: 6 tagli; solo 2 di famiglia F2 (stessa direzione Londra dopo Tokyo e New York dopo Londra).
- **Proposta:** per I-03 contare in N i due tagli F2, non E-001 come blocco; un taglio non va mai sia nel registro sia nella scheda. **Decide il titolare, sentito il DGS.**
- **Punto aperto:** di quanto una famiglia già provata renda il metro più severo non è scritto.

## 2026-12-09 · v2.53 (notte: bozza delle regole della prova sul futuro, D-69 punto 2)

- **Bozza** `piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md`: scadenza 12 mesi, lettura intermedia a 6 mesi di sola futilità, lettura finale con il metro D-31, etichette, budget d'errore, inconclusivi, ammissione. Base: proposta DGS-33, **non ancora decisa**. Le scelte [DA FISSARE] sono del titolare, dopo il parere del DGS.
- **Strumento di contorno in TDD** `laboratorio/prova_futuro/disegno.py` (SHA-256 `62fe4d61…793634ae53`): probabilità di futilità, promozione, bocciatura e inconclusivo, durata attesa. Non legge dati e non fa parte del candidato congelato.
  - 18 test in `laboratorio/tests/test_disegno_prova_futuro.py`, scritti prima del codice, con riferimento indipendente trade per trade. Prova ripetibile del rosso: su una copia pulita di `HEAD` con il solo test e il pacchetto vuoto, la suite fallisce (`ImportError` su `disegno`, `FAILED (errors=1)`). Suite aggiunta a `.github/scripts/suite_attese.txt`.
  - Mutanti `laboratorio/tests/mutazioni_disegno_prova_futuro.py`: **24/24 uccisi su Python 3.13 e 3.9**.
  - Tabelle in `laboratorio/prova_futuro/tabella_disegno_output.txt` (script `tabella_disegno.py`, SHA-256 `a6681ff8…a7a9d141f6eb`), uscita identica su 3.13 e 3.9. Tornano le cifre di DGS-33 senza lettura intermedia (11,38% a +0,25 R con σ 1; 22,52% di bocciature a 0 con σ 1,25).
- **Risultati [CALCOLATO]:**
  - disegno ammissibile (1.537 trade, 50% a +0,25 R): la futilità al 10% ferma a 6 mesi il 100% delle candidate a media 0 e porta la promozione a +0,25 R da 50,01% a 49,51%;
  - frequenza del catalogo (227 trade, 11,38%): la stessa regola ferma a 6 mesi il 66,39% delle candidate vere a +0,25 R;
  - con la futilità le candidate nulle risultano «fermate per futilità», quasi mai «bocciate»: serve una regola esplicita se il titolare vuole la bocciatura.
- **Errori di Claude, corretti prima del commit:**
  - un test si aspettava una potenza condizionale > 0,999 con media intermedia 0,6; il valore vero è 0,977. Corretta l'attesa del test, non il codice; il conto è scritto nel test;
  - il mutante PF16 (pesi di Simpson scambiati) sopravviveva, perché sulle code gaussiane anche pesi sbagliati danno il risultato giusto. Aggiunto un test dell'integratore su un polinomio di terzo grado; ora è ucciso.
  - lo script delle tabelle arrotondava al più vicino i «trade per il 50% / 80%» invece che per eccesso: per le quote 0,833% e 0,417% dava 2.292 e 2.784 invece di 2.293 e 2.785 (valori esatti 2.292,46 e 2.784,16). Corretto con `ceil` e controllato con un calcolo indipendente (`statistics.NormalDist`); l'uscita ora riporta anche il valore esatto.

## 2026-12-09 · v2.54 (notte: chiusura e riepilogo del mattino)

- **Riepilogo** `piano/RIEPILOGO-MATTINO-20261209.md`: lavoro fatto, tre cose da sapere, errori, verifiche su GitHub lette dai registri dei lavori, decisioni del titolare.
- **Verifiche:** `8f5c2e1`, `b294f4b`, `9e54a66` verdi su 3.13.18 e 3.9.25 (34 suite, 898 prove); `2157d44`, che contiene `840425a`, verde su entrambe (35 suite, 916 prove). Corsa completa in locale sul contenuto di `840425a`: verde su entrambe, 35 suite, 916 prove.
- **Riprese automatiche** alle 01:15, 02:45, 04:15 e 05:45 UTC, su richiesta del titolare: solo controlli. Ramo `rev/gemini-giro1` assente a ogni controllo.
- **Errori e scostamenti di Claude:**
  - due impronte SHA-256 scritte male nella voce v2.53 (`disegno.py` e `tabella_disegno.py`), corrette prima del commit;
  - in chat avevo detto che `840425a` sarebbe partito solo dopo la corsa locale verde; è partito prima, perché l'ambiente chiede di salvare il lavoro a fine turno. Corsa locale e GitHub sono poi risultati verdi.

## 2026-12-09 · v2.55 (che cosa si può decidere in 6 mesi, richiesta del titolare)

- **Richiesta del titolare:** «in 6 mesi voglio aver già scartato molte strategie e identificato altrettante buone».
- **Calcolo [CALCOLATO]** `laboratorio/prova_futuro/sei_mesi.py` (SHA-256 `87595af7…74f05309642`), uscita in `sei_mesi_output.txt`, identica su 3.13 e 3.9. Ogni cifra di formula è ricontrollata con una simulazione trade per trade a seme fisso (20.000 ripetizioni per controllo): tutte dentro l'errore di campionamento.
- **Risultati:**
  - scartare costa poco: con 106 trade (σ 1 R) si scarta il 90% delle candidate nulle perdendo il 10% di quelle a +0,25 R; con σ 1,25 R servono 165 trade;
  - promuovere costa molto a +0,25 R (3.140 trade per l'80%, cioè 523 trade al mese in 6 mesi), poco a +0,40 R (197 trade, 33 al mese);
  - una lettura a 3 mesi con soglia severa (z 2,9626, poi 1,9686 a 6 mesi; quota totale 2,5%) promuove presto le candidate forti e costa quasi nulla alle altre;
  - aggiungere lo scarto a 3 mesi sotto +0,125 R non cambia l'errore al confine (2,50%) e quasi non tocca le promozioni.
- **Non è una decisione:** cambia la proposta DGS-33 (12 mesi). Decide il titolare, sentito il DGS.

## 2026-12-09 · v2.56 (leve per accorciare il tempo di decisione, richiesta del titolare)

- **Richiesta del titolare:** «Quindi non c'è nessuna via per accorciare il tempo? Ragionaci su e dammi soluzioni».
- **Calcolo [CALCOLATO]** `laboratorio/prova_futuro/leve_tempo.py` (SHA-256 `a40c5a1b…e6ea12f2272`), uscita in `leve_tempo_output.txt`, identica su 3.13 e 3.9; tre controlli con simulazione a seme fisso dentro l'errore di campionamento.
- **Basi verificate nelle decisioni:** D-46 (lo storico è il primo filtro, poi prova in avanti simulata, poi demo); D-36 (una verifica sulla riserva usa 1.000 sedute); registro v1.84 (circa 4 verifiche in tutto il progetto, riserva consumata per calendario).
- **Risultati:**
  - paniere di mercati: a +0,30 R in 6 mesi servono 6,9 mercati effettivi (7 indipendenti, 11 con correlazione 0,05, 21 con 0,10, impossibile con 0,20); la correlazione pone un tetto di 1/ρ mercati effettivi;
  - variabile di controllo con correlazione 0,5 o 0,7: trade necessari × 0,75 o × 0,51;
  - una verifica sulla riserva con 900 trade (un mercato) promuove l'85,08% delle candidate a +0,30 R in zero mesi di calendario; con 3 mercati effettivi il 73,83% di quelle a +0,25 R.
- **Non è una decisione.** Usare la riserva come prova del vantaggio e la demo come prova dell'esecuzione, o combinarle, cambia il ruolo della prova sul futuro: decide il titolare, sentito il DGS.

## 2026-12-09 · v2.57 (prompt per Claude in chat: accelerare oltre gli schemi già proposti)

- **Richiesta del titolare:** un prompt per Claude in chat che cerchi modi nuovi per accorciare i tempi, anche spendendo soldi (software, abbonamenti, macchine separate), fuori dagli schemi già proposti.
- **File** `collaborazione/da-claude/PROMPT-CLAUDE-CHAT-ACCELERARE-20261209.txt`: contesto del progetto, numeri già verificati (v2.55, v2.56), vincoli, elenco di ciò che è già stato considerato, dieci ipotesi di lavoro da attaccare, formato della risposta con etichette [FATTO]/[STIMA]/[IPOTESI].
- **Scritto nel prompt:** il collo di bottiglia è l'informazione nuova che arriva dal mercato, non la velocità di calcolo.
- **Non incluso:** l'affermazione su Fable 5.2 e l'ipotesi di Riemann, che Claude non ha potuto verificare.
- Nessun dato personale nel testo.

## 2026-12-09 · v2.58 (prompt per Claude in chat: più libertà)

- **Richiesta del titolare:** permettere di cambiare rischio/rendimento e R, proporre, aggiungere o potenziare macchine e ristrutturare il progetto, soprattutto se il tempo si dimezza e i risultati restano controllabili.
- **Nel prompt:** nuovo punto 3 bis con queste libertà. Il confine +0,20 R esce dai vincoli fissi; restano fissi solo i vincoli di sicurezza e di controllo (demo, riserva, credenziali, conteggio delle prove, verificabilità).
- **Condizione aggiunta da Claude:** ogni proposta che cambia R o il criterio si confronta in denaro, con la stessa probabilità di falsa promozione. Esempio della trappola delle unità dal calcolo delle coppie: 167 trade apparenti contro 1.130 veri (`laboratorio/ipotesi/fattibilita/coppie_correlate_output.txt`, righe 20–22).

## 2026-12-09 · v2.59 (prompt per Claude in chat: versione 3, centrata sulle soluzioni)

- **Richiesta del titolare:** il prompt era poco specifico e troppo legato al codice; serve che ragioni sulle soluzioni, anche costose, per potenziare il progetto.
- **Riscritto** `collaborazione/da-claude/PROMPT-CLAUDE-CHAT-ACCELERARE-20261209.txt` (le versioni precedenti restano nella storia di git):
  - ruolo di direttore tecnico di un fondo quantitativo con budget;
  - progetto descritto in poche righe, senza riferimenti a codice, decisioni o registri;
  - richieste puntuali: diagnosi; almeno 20 soluzioni per area (dati, mercati, infrastruttura, metodi, intelligenza artificiale, organizzazione, altro) con prodotto concreto, prezzo, risparmio di tempo, rischio e prova in piccolo; tre versioni del progetto per tre livelli di spesa; piano di 90 giorni; limiti veri;
  - restano i quattro vincoli fissi (demo, periodo sigillato, conteggio delle prove, verificabilità) e il confronto in euro se si cambia unità o criterio.
- **Numeri arrotondati** dalla tabella di `laboratorio/prova_futuro/leve_tempo_output.txt` (3.140 → circa 3.100; 785 → circa 790; 41,5 mesi → circa 42; 197 → circa 200; 88 → circa 90).

## 2026-12-09 · v2.60 (Gemini, Giro 1: stato riferito e verificato; messaggio di richiesta dello stato)

- **Messaggio di Gemini riferito dal titolare:** ricevute le integrazioni di DGS-31 §3–§4 (`MESSAGGIO-GEMINI-RICEVUTA-GIRO1-DGS31.txt`); mutanti 581/676 completati, 95 rimasti (blocchi 4b e 4c di `mutazioni_percorso.py`); seconda interruzione il 09/12 alle 01:18:14 +0100, blocco 4b ripartito da capo.
- **Verificato da Claude sul codice di `f72acf6`** (`git show`, conteggio con l'albero sintattico):
  - SHA completo `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85`;
  - 676 mutanti: misura_lacune 19, diagnosi_manifesto 17, orb 44, verdetto 136, esecuzione 302, percorso 158 (4a 63, 4b 49, 4c 46); 581 + 95 = 676;
  - VD13 e MF09 dichiarati equivalenti nel codice; N63 saltato su Apple Python 3.9.6 per il difetto #106;
  - `esegui_test.py` esclude `brain/collaborazione/` (riga 18); `test_anti_frode_statico` legge i `.md` e `.sha256` di `brain/collaborazione/da-gemini`; D-28 = percorsi locali scritti con `~`.
- **Non verificabile da qui:** l'osservazione di #157 da parte di Gemini il 03/12 alle ~23:46 +0100 (esecuzione locale sul suo computer).
- **Messaggio a Gemini** `collaborazione/da-claude/MESSAGGIO-GEMINI-STATO-GIRO1-20261209.txt`: stato dei blocchi 4b e 4c con comando e output, causa delle interruzioni notturne (`pmset -g log`, sola lettura), `caffeinate -is` per i blocchi che restano, controlli prima del commit, vincoli invariati.
- Ramo `rev/gemini-giro1` ancora assente al momento del messaggio.

## 2026-12-09 · v2.61 (Gemini, Giro 1: stato delle 10:13 e causa delle interruzioni)

- **Stato riferito da Gemini (09/12, 10:13 CET):** blocco 4b (EV0…EV4, 49 mutanti) ripartito da capo alle 10:04:41, alla copia di controllo M00; blocco 4c (EV5…EV9, 46) in coda nello stesso script; un processo; `caffeinate -is -w` agganciato allo script.
- **Verificato da Claude sul codice di `f72acf6`:** con la selezione per prefisso dello stesso `mutazioni_percorso.py` (`startswith`), i prefissi EV0…EV4 scelgono 49 mutanti e EV5…EV9 ne scelgono 46; nessun identificativo EV a tre cifre. M00 è la corsa della suite sulla copia non mutata, prima dei mutanti. L'ordine degli argomenti (cartella, processi, prefissi) è quello del corridore.
- **Causa delle interruzioni [dalle righe di `pmset` riferite da Gemini]:** il Mac era a batteria (60% e 69%) ed è andato in stop: il 09/12 per inattività alle 01:20:26, due minuti dopo l'ultima riga del log (01:18:14); il 05/12 durante una breve riattivazione di manutenzione (04:53:20–04:53:44), con l'ultima riga del log alle 04:53:40.
- **Conseguenza:** `caffeinate -s` vale solo con il computer collegato alla corrente; a batteria resta solo `-i` e la batteria può esaurirsi. Serve che il titolare tenga il Mac collegato e con il coperchio aperto fino alla fine dei blocchi.

## 2026-12-09 · v2.62 (risposta di Claude in chat verificata numero per numero)

- **Materiale:** il documento Claude Docs «Accelerare la ricerca di strategie — piano tecnico (richiesta v3)», revisione 56, letto per intero dal connettore dei documenti, e le quattro risposte in chat incollate dal titolare. Copia redatta in `collaborazione/da-claude-chat/CLAUDE-CHAT-20261209-ACCELERARE.md` (SHA-256 `b8ea768c…8d7e93aa`): senza la menzione del titolare, i link al documento e i due grafici. Nuova cartella `da-claude-chat/`, aggiunta al README della collaborazione.
- **Calcolo [CALCOLATO]** `laboratorio/prova_futuro/verifica_claude_chat.py` (SHA-256 `a4581043…458fd0b9`). L'uscita `verifica_claude_chat_output.txt` (SHA-256 `2b9abba9…ab7be0c8`) è identica su 3.13.18 e 3.9.25. I 103 controlli danno:
  - 67 reggono;
  - 6 reggono con un arrotondamento o una data diversi;
  - 4 sono sbagliati;
  - 26 sono conti di Claude Code sulle implicazioni.
- **Fonte riletta sul PDF:** tabella 6 (p. 387) e sezione 2.
  - 62 futures: 17 + 16 + 21 + 8.
  - Sharpe lordo per classe: 1,73, 1,62, 1,42 e 0,87.
- **Fatti esterni:**
  - GitHub: 2.000 minuti gratuiti, Linux a 0,006 $ al minuto dal gennaio 2026.
  - Databento: 125 $ di crediti, che scadono dopo 6 mesi.
  - Kim e altri (2025): oltre 350 modelli, 60% su un dataset.
  - Ron e altri (2026): 48 versioni, 429 guasti contro 115,36 attesi, 387,44 contro 130,99. Le ho lette su pagine che citano l'articolo, perché arxiv.org non è raggiungibile da qui.
- **Esito, in `collaborazione/da-claude/VERIFICA-RISPOSTA-CLAUDE-CHAT-20261209.md`:**
  - **Regge il punto centrale:** +0,25 R a trade sull'oro, con 19 trade al mese, vale uno Sharpe annuo di 3,77. La fonte sostiene 0,31–0,82 lordo per l'oro, e 0,36–0,63 per una seconda strada (la regressione dell'oro).
  - **4 errori minori:**
    - la colonna «€ per 1 € a trade» del paniere: 5,85 invece di 22,8;
    - i costi in R: 0,03–0,05 invece di 0,025–0,040;
    - i costi a 5 minuti: 0,07–0,12 invece di 0,061–0,098;
    - il prezzo al minuto su GitHub: 0,008 $ invece di 0,006 $.
  - **Punti deboli per la decisione:**
    - lo spegnimento proposto spegne solo il 17,7% delle idee senza vantaggio entro 6 mesi;
    - la replica del cancello 2 ha potenza 43,5% con Sharpe netto 1;
    - il caveau a 1 bit sostituisce D-36 e v1.84. Per un'idea pubblicata valgono solo 860 sedute;
    - «vale» richiede 31 anni con Sharpe 1;
    - lo «0 €» del criterio attuale discende dall'ipotesi a priori.
  - **Compatibilità:** D-33, D-66, D-36, D-14 e DGS-32 §b sono richiamate nel documento.
- **Deviazione di Claude Code:** il controllo della regola del segno era nato su un solo flusso casuale e dava −2,0 e −2,4 errori standard. L'ho ridisegnato con 5 lotti indipendenti dopo aver visto lo scarto e ora dà +1,3. Tre semi esterni confermano la formula. Lo dichiaro nel documento, §8.
- **Nessuna decisione presa:** il criterio a due livelli, il caveau a 1 bit e il calendario dei cancelli restano proposte per il titolare e il DGS.

## 2026-12-09 · v2.63 (messaggio a Claude in chat: obiezioni e richiesta di rifare il lavoro)

- **Richiesta del titolare:** mostrare a Claude in chat tutte le obiezioni della verifica (v2.62) e chiedergli di rifare il lavoro sulla base della richiesta iniziale.
- **Messaggio** `collaborazione/da-claude/MESSAGGIO-CLAUDE-CHAT-RIFARE-20261209.txt` (SHA-256 `7e8ae18e…7eca6f30`). Contiene:
  - che cosa regge;
  - i 4 errori, con arrotondamenti, date ed etichette;
  - le obiezioni di sostanza A–F: leve già considerate, scarto a 6 mesi, «vale», cancello 2, caveau, confronto in euro;
  - i fatti del progetto che non conosceva: macchina in revisione, denaro reale escluso, budget di 200–250 € al mese, due misure chieste dal revisore del metodo;
  - la richiesta di rifare i cinque punti, con l'obiettivo dei 6 mesi al centro.
- In fondo, la richiesta iniziale (versione 3), allegata identica: controllato con `diff` sul file del prompt.
- **Scritto senza codici interni** (niente numeri di decisione), come chiesto dal titolare per la versione 3 del prompt.
- **Errore di Claude Code, corretto:** nella risposta al titolare avevo scritto «la nostra regola di scarto ne elimina l'83% entro 3 mesi». In realtà è la regola studiata in `sei_mesi.py` per il disegno a 6 mesi: è una bozza, non una regola in vigore, e perde anche il 17,3% delle idee buone a +0,25 R (`sei_mesi_output.txt`, riga 45). Corretto nel messaggio e in `VERIFICA-RISPOSTA-CLAUDE-CHAT-20261209.md` §1.
- **Verifiche dei controlli automatici:** `fecd3fc` (v2.62) e `65faa0f` (v2.63) sono verdi su 3.13.18 e su 3.9.25, con 35 suite e 916 prove ciascuno. Job: 148542991952 e 148542991624 per `fecd3fc`; 148549465503 e 148549466426 per `65faa0f`. Conteggi presi dai log dei job.

## 2026-12-09 · v2.64 (giro contato 1 di Gemini verificato: non pulito, 7 difetti confermati)

- **Materiale:** la relazione `G-20261204-GIRO1.md` (SHA-256 `ac3a0d0e…69511d6`) e i 16 file che la accompagnano, sul ramo `rev/gemini-giro1` (`ba384eb`, figlio di `f72acf6`). Archiviati invariati in `collaborazione/da-gemini/`: impronte git identiche per tutti i 17 file. Il candidato congelato non è stato toccato.
- **Ricevuta:** `laboratorio/ricevute/2026-12-09-verifica-giro1/VERIFICA-GIRO1.md`, con sonde, strumenti e log (percorsi locali tolti).
- **Verificato [CALCOLATO]:**
  - 12 impronte su 12;
  - mutanti: 676 conclusi, 673 uccisi, vivi VD13, MF09 e N63 (#106); 0 mancanti, 0 in più, nessuna divergenza fra i 10 doppioni;
  - suite sul ramo di Gemini, qui, su 3.13.18 e su 3.9.25: 32 suite, 31 verdi con 858 prove, `test_ci` rossa per #157, `test_anti_frode_statico` verde;
  - sonde di Gemini rieseguite da utente senza privilegi: 11 su 13 identiche su 3.9.25, 10 su 13 su 3.13.18. Le differenze stanno solo nelle righe interne della libreria Python e nelle ultime cifre di L e U (somma compensata dalla 3.12). Da amministratore S06a, S06b e S06c danno l'esito opposto, perché i permessi non lo fermano.
  - sonde r20 di Gemini rieseguite qui con `--esigi-zero-difetti`: codice 0 e 26 su 26 senza difetto su 3.13.18 e su 3.9.25, uguali chiave per chiave a quelle consegnate.
- **Sonde indipendenti di Claude** C-01…C-07 (`sonde_claude_giro1.py`), uscite identiche su 3.13.18 e 3.9.25: tutti e 7 i difetti confermati. In C-01, C-02 e C-05 una **perdita sparisce o diventa vincita** (−1,167 R → (0, 0); −1,21968 R → (0, 0); stop −0,99954 R → target +1,42236 R). Il caso di C-05 nasce dalla correzione di #108: con la regola di prima resta stop.
- **Registro dei difetti:** aperti da #158 a #164 (G1-01…G1-07); a #157 aggiunta la cronologia dichiarata da Gemini, con l'orario [NON VERIFICATO].
- **Gravità proposte da Claude:**
  - critica, bloccante: #158, #159 e #162 punto 3;
  - importante, bloccante: #160, #163 e #164 a (requisito 17, come #152);
  - rinviabile: #161 (D-56 punto 2, solo il messaggio) e #164 b (tipo M, minore).

  Dissensi con Gemini su #161, #164 b e sull'etichetta di #162. Una regola manca e va chiesta al DGS (#162 punti 1–2 e lo stop su un minuto non eseguibile). Nessun punto cambia l'esito.
- **Esito per D-56:** giro 1 non pulito; 1 tentativo su 4 consumato, 0 giri puliti. Le correzioni, il nuovo candidato e il giro 2 li decide il titolare.
- **Errore di Claude, autore del codice e delle regole:** la campagna sul candidato e le sonde di #156 e #108 non avevano cercato questi casi. Tre nascono anche dalle regole scritte (D-62 punto 4, D-64 punti 1 e 2), che vanno corrette insieme al codice.
- **Errore operativo di Claude, senza conseguenze:** prima del commit ho lanciato `test_riconta` con il percorso di modulo sbagliato (errore di importazione); rifatto con `brain.governance.censimento.test_riconta`: anti-frode, CI e riconta, 37 prove verdi su 3.13.18 e su 3.9.25.
- **Controlli automatici:** `6187479` (v2.63) non ha lavori su GitHub, ed è previsto: `test.yml` ignora i commit di soli `.md` (`paths-ignore`). `86b2a87` (questa consegna): suite su 3.13.18 e 3.9.25 verdi, 35 suite e 916 prove per versione, 0 rosse; `mutanti` saltato come previsto (solo a mano) [CALCOLATO dai log dei lavori].

## 2026-12-12 · v2.65 (messaggio 32 per il DGS: giro 1, correzioni, regola su #162, proposta sui bloccanti)

- **Messaggio 32** preparato (`collaborazione/da-claude/MESSAGGIO-32-DA-INCOLLARE.txt`) su richiesta del titolare, salvato prima dell'invio. L'invio è a cura del titolare. Il messaggio 31 (correlazioni) risulta ancora non inviato.
- **Contenuto:** esito del giro contato 1 (non pulito, #158–#164, 1 tentativo su 4); che cosa regge della relazione di Gemini; le correzioni proposte per i sette difetti; le regole scritte da correggere (D-62 punto 4, D-64 punti 1 e 2); la regola che manca su #162; la proposta di precisare D-56 punto 2 per i difetti che sbagliano solo codice d'uscita o messaggio; i dissensi di gravità con Gemini; la domanda del titolare sulla proporzione del percorso.
- **Proposta cambiata rispetto alla ricevuta del 09/12:** per il trade aperto su un minuto contraddittorio (#162 b) Claude non propone più «seduta non valutabile» ma il controllo sul lato che chiude la posizione, con l'esito peggiore per la strategia se quel lato non è utilizzabile. Motivo: anche togliere la seduta può togliere perdite [DEDOTTO]. Con la condizione (iv) della proposta sui bloccanti, #161 resterebbe bloccante, più severo della proposta del 09/12.
- **Verificato prima di scrivere [CALCOLATO]:** impronte della relazione di Gemini e della ricevuta; minuti contraddittori 0 su 754 sedute nella misura integrata (DGS-29); stop dell'acquisto controllato sul BID (`orb_londra.py`, righe 5–6); `sessioni_rif` = 20 (riga 30); #157 corretto il 04/12.
- **Ordine d'invio scelto dal titolare (12/12):** prima il messaggio 31, poi il 32. Prima di riconsegnarlo, il messaggio 31 è stato ricontrollato [CALCOLATO]: i file citati esistono; l'impronta di DGS-34 coincide (ad68ac56…ad57a7f9); nessun riscontro del DGS successivo a DGS-34 è archiviato.
- **Controlli automatici:** `11d8799` (messaggio 32): suite su 3.13.18 e 3.9.25 verdi, 35 suite e 916 prove per versione, 0 rosse; `mutanti` saltato come previsto [CALCOLATO dai log dei lavori]. `74b4973` ha solo `.md`: nessun lavoro, come previsto.

## 2026-12-12 · v2.66 (D-70: la demo passa da MT4 a cTrader)

- **D-70** (titolare, «Passa a cTrader»): l'esecuzione automatica in demo di D-66 si costruisce su cTrader (FP Markets) con un programma in Python sull'Open API ufficiale, invece di un Expert Advisor in MQL4. Anche la prova D2 (D-57) passa sul profilo della demo cTrader; a D-57 è aggiunta una nota. Invariati D-66 (compreso il divieto di codice di esecuzione prima della fine dei giri) e D-14.
- **Verificato [CALCOLATO]** sul pacchetto `ctrader-open-api` 0.9.2 (Spotware, licenza MIT) scaricato da PyPI ed esaminato senza eseguirlo, poi installato in un ambiente di prova fuori dal repository: tipi d'ordine, stop e target, modifica, cancellazione, chiusura, eventi, riconciliazione, `clientOrderId`, indirizzi separati per demo e conti reali, campo `isLive`; un ordine di prova costruito senza rete su Python 3.13.18.
- **Non verificato:** i siti di cTrader e di FP Markets non sono raggiungibili dal contenitore (errore di risoluzione del nome). Restano da controllare la demo cTrader di FP Markets con XAUUSD, l'accesso all'Open API, la registrazione dell'applicazione, i limiti e i costi.
- **Errore di Claude:** nel messaggio al titolare ho chiamato cTrader «la seconda piattaforma» delle decisioni aperte. Quella di DGS-33 e DGS-34 è invece un broker con future veri (per esempio Interactive Brokers), e resta aperta. Corretto in D-70 e detto al titolare.

## 2026-12-12 · v2.67 (incarico a Claude in chat: iscrizione alla demo cTrader e all'Open API)

- **Richiesta del titolare:** chiedere a Claude in chat di fare in autonomia, con il controllo del computer, l'iscrizione e lo scaricamento per cTrader, fino all'iscrizione completa (D-70).
- **Incarico** `collaborazione/da-claude/MESSAGGIO-CLAUDE-CHAT-ISCRIZIONE-CTRADER-20261212.md` (SHA-256 `31983cf9…9e65347c`), salvato prima dell'invio, che è a cura del titolare. Obiettivi: conto demo cTrader di FP Markets con XAUUSD, cTrader ID, app cTrader per Mac, applicazione registrata sull'Open API.
- **Protezioni scritte nell'incarico** (D-14, D-66 e la richiesta del titolare di essere protetto): password e codici di verifica solo dal titolare; nessuna apertura della casella di posta; stop a ogni richiesta di soldi o documenti; nessun conto reale; nessun ordine, nemmeno in demo; chiavi dell'Open API mai in chat né in file; solo siti ufficiali e solo l'app cTrader; il resto del computer non si tocca. Nel riepilogo finale: niente numeri di conto, password o chiavi; richieste le specifiche di XAUUSD per la prova D2.
- **Formato `.md`** invece di `.txt`: il commit non fa ripartire i controlli automatici per un solo testo.

## 2026-12-12 · v2.68 (DGS-35 e DGS-36 archiviati e verificati; minimi per eccesso; fonte I-03 rettificata)

- **Archiviati** senza modifiche `collaborazione/da-chatgpt/DGS-20261212-35-Riscontro-al-Messaggio-31.md` (SHA-256 `7d209692…a6434c827`) e `DGS-20261212-36-Riscontro-al-Messaggio-32.md` (SHA-256 `bf11abef…481fc7e43`). Le impronte che citano (DGS-34 e messaggio 32) coincidono.
- **Ricevuta** `laboratorio/ricevute/2026-12-12-dgs35-36/RICEVUTA-DGS35-36.md`: 95 controlli numerici su 95 tornano su 3.13.18 e 3.9.25 (`verifica_dgs35_36.py`), compresa una simulazione della formula dell'errore sul rapporto di copertura e l'enumerazione dell'uscita da D-56. I 34,22% e 48,43% di DGS-35 tornano con 0,7 × 252 = 176,4 trade per coppia.
- **Correzione con prova scritta prima:** `ipotesi/fattibilita/coppie_correlate.py` arrotonda ora per eccesso il minimo di trade all'80% (1.602 / 1.131 / 168 invece di 1.601 / 1.130 / 167, che restavano sotto l'80%). Nuova suite `laboratorio/tests/test_coppie_correlate.py` (aggiunta a `suite_attese.txt`): rossa sul vecchio script (1 fallimento, 12 errori), verde dopo, su 3.13.18 e 3.9.25; mutanti 7 su 7 uccisi su entrambe. Le 12 potenze del messaggio 31 non cambiano.
- **Fonte I-03:** in `VERIFICA-FONTE-I03-20261209.md` corretta la dicitura «tutti ×100»: ricontrollato sulla p. 23 dell'articolo che pendenza e R² sono moltiplicati per 100 (pendenza 0,0109; R² 0,25% e 0,08%) e la t 2,95 no. Il documento CME 25-467 resta non verificato da Claude: il sito ha rifiutato lo scaricamento automatico.
- **Fatti del repository chiesti da DGS-36:** N63 riconciliato (ucciso su Linux in `9ca1d90`, vivo su Apple 3.9.6 in `f72acf6`, stessa mutazione e stesso `avvio.py`; su Linux `-I -S` lascia `dont_write_bytecode=0`, quindi la prova esegue il caso; su Apple, secondo #106, si salta). DGS-31 riporta Apple Python 3.9.6: confermato. Mappa delle impronte del giro 1: la relazione ne cita 14, 12 coincidono con 12 dei 17 file consegnati, 1 con `r20_sonde_chiusura.py` già archiviato, 1 riguarda `task-4518.log` non consegnato; 5 file non hanno impronta.
- **Registro difetti:** aggiunti i pareri di DGS-36 alle righe #158–#164. Cambia il parere su #161: il DGS lo vuole bloccante come Gemini; decide il titolare.
- **Errori di Claude segnalati dal DGS, accolti:**
  - (a) minimi arrotondati all'intero più vicino nel messaggio 31;
  - (b) «tutti ×100» nella ricevuta della fonte di I-03;
  - (c) nel messaggio 32 §4, «resta bloccante (impatto incerto)», mentre D-56 dice che il giudizio resta **aperto**;
  - (d) «b1 favorisce sempre»: saltare un minuto può nascondere anche un target;
  - (e) «al massimo un altro giro non pulito»: dev'essere il giro 2;
  - (f) mandato a Gemini: non basta cercare il traceback, vanno controllati codice, messaggio, stato e seguito, e cercati anche codice 1 ed eccezioni.
- **Errori trovati da Claude:**
  - nel messaggio 32, «Impronte: 12 su 12» senza dire che le impronte citate sono 14 e che 5 file non ne hanno;
  - nel turno precedente un controllo rapido non riproduceva il 34,22% perché usava un'altra base di sedute;
  - la prima versione dello script di verifica contava come compatibile con l'uscita anche un giro 4 non pulito, che non si svolge se l'uscita avviene al 3 (corretto prima del commit).
- **Da decidere dal titolare** (DGS-36 §5, punto 1):
  - un'unica decisione sui testi di #158, #159 e #162;
  - il mantenimento di D-56;
  - la deroga del §4: il DGS la sconsiglia e propone un criterio prospettico più stretto;
  - la gravità di #161.
- **Controlli:** in locale tutte le suite verdi su 3.13.18 e 3.9.25 (36 suite, 921 prove per versione). Su GitHub `4495b90`: suite su 3.13.18 e 3.9.25 verdi, 36 suite e 921 prove per versione, 0 rosse; `mutanti` saltato come previsto [CALCOLATO dai log dei lavori].
- **Nota per il titolare:** DGS-36 non dà istruzioni di aprire altri laboratori né di anticipare la verifica. D-66 resta in vigore; la demo cTrader di D-70 resta all'iscrizione e alla prova D2.

## 2026-12-12 · v2.69 (D-71: si accolgono i pareri di DGS-36; regole versione 2; lotto aperto)

- **Decisione del titolare** («Accetto pareri DGS-36»), dopo la spiegazione dei testi con esempi: **D-71** in `governance/DECISIONI.md`.
  - Testi di DGS-36 per #158 (storico), #159 (spread in [08:30, 16:45)) e #162 (minuto contraddittorio: prima dell'ingresso come una lacuna; a posizione aperta esito indeterminato e verdetto «non decidibile»).
  - D-56 invariata, con il criterio prospettico del DGS per i rinvii futuri.
  - #161 bloccante; gravità degli altri come da DGS-36.
  - Piano del lotto unico.
- **Regole versione 2** in `piano/REGOLE-V2-GIRO1.md`: 9 citazioni di DGS-36, controllate identiche al testo (confronto automatico). La versione 1 (D-62 punto 4, D-64 punti 1 e 2) resta per riprodurre il giro 1. Le righe D-62 e D-64 avevano 5 colonne su 7: completate con la nota su D-71. Nota aggiunta a D-56.
- **Aggiornati:**
  - `ipotesi/MODELLO-SCHEDA-H-003.md`: nota sulla versione 2; il campo `storia` del contratto cambia nel lotto;
  - `piano/ACCETTAZIONE-ULTIMO-LOTTO.md`: §5, 13 casi del giro 1, tutti «da provare nel lotto»;
  - `laboratorio/PROPOSTA-TARATURA-COMPLETA.md` v0.3: scenari L e C, con la rettifica di DGS-36 alla frase di DGS-29 sullo scenario L;
  - `laboratorio/REGISTRO-DIFETTI.md`: gravità di #161 e #164 secondo D-71, conferma per le altre righe.
- **Lotto aperto:** `piano/LOTTO-CORREZIONI-GIRO1.md`, con una tabella per difetto (ingresso, evento, oracolo, uscita, registri, letture, ripresa) e l'ordine di lavoro. Il codice non è ancora cambiato.
- **Solo documenti:** nessun controllo automatico previsto (`paths-ignore`).

## 2026-12-12 · v2.70 (lotto del giro 1: #159 corretto)

- **#159** (D-71 (2)):
  - `orb_londra.minuto_dello_spread` cerca ora il minuto dello spread solo in [08:30, 16:45) ora di Londra (costante `FINE_SPREAD`);
  - `esegui_verifica.lacune_nei_dati` registra «spread indisponibile» (lato «BID e ASK», tocca lo storico) per una seduta senza spread in sessione e senza altre lacune;
  - la seduta non è valutabile e propaga allo storico.
- **Prove scritte prima** (`test_esegui_verifica.TestFinestraDelloSpread159`, 5 prove):
  - confini 08:29 / 08:30 / 16:44 / 16:45 / 16:46, in inverno e in estate;
  - seduta senza spread in sessione;
  - quotazioni fuori sessione che non cambiano lo storico (ingressi delle mediane);
  - controllo integro;
  - dati successivi alla decisione.
  - Rosse sul codice di prima: 5 fallimenti su 3.13.18 e su 3.9.25. Verdi dopo.
- **Mio errore nella prova, corretto prima della correzione del codice:** calcolavo la mezzanotte UTC partendo dall'ora di Londra, sbagliando nei giorni con l'ora legale. La prova dava lacune «vuoto» inesistenti al 28/03/2011.
- **Suite complete** su 3.13.18 e 3.9.25: 36 suite, 926 prove, 0 rosse.
- **Mutanti** LG01–LG06 aggiunti a `mutazioni_percorso.py`: 6/6 uccisi su entrambe le versioni.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/`.
- **Controlli su GitHub di `a5ed367`:** suite su 3.13.18 e 3.9.25 verdi, 36 suite e 926 prove per versione, 0 rosse; `mutanti` saltato come previsto [CALCOLATO dai log dei lavori].
- **Prove rosse e candidato congelato:** fra `f72acf6` e il commit da cui sono partite le prove rosse (`1320da1`) il codice differisce solo per `simulatori/momento_intraday.py`, nuovo e non usato dall'esecutore (più un file `.md`); `orb_londra.py` ed `esegui_verifica.py` sono identici [VERIFICATO con `git diff --stat f72acf6 1320da1`]. Le prove rosse di #159 valgono quindi anche sul candidato.

## 2026-12-12 · v2.71 (lotto del giro 1: #158 corretto)

- **#158** (D-71 (1), `piano/REGOLE-V2-GIRO1.md` §1), commit `71e888a`:
  - nuove `orb_londra.minuti_del_range` e `orb_londra.ammessa_allo_storico` (feriale, non esclusa, almeno 24 dei 30 minuti BID del range). `prepara` usa la funzione al posto della condizione scritta nel ciclo: la regola d'ammissione è una sola;
  - nuova `esegui_verifica.ammesse_allo_storico`: le sedute del calendario che i dati letti ammettono allo storico;
  - `esegui_verifica.non_valutabili`, con l'argomento nuovo e facoltativo `ammesse`: una lacuna che tocca lo storico rende non valutabili la sua seduta e le successive finché, prima della seduta, non ci sono 20 osservazioni successive certamente ammesse e integre;
    - una seduta esclusa con certezza non conta;
    - una seduta con un'altra lacuna che tocca lo storico non conta;
    - una seduta colpita solo per lo storico ricevuto conta (niente catena);
    - una lacuna che non tocca lo storico colpisce solo la sua seduta, che resta un'osservazione certa;
  - il percorso ordinario passa le ammesse lette dai dati.
  - Senza `ammesse` (sonde storiche del giro 1) contano tutte le sedute: per una lacuna isolata il risultato è quello di prima.
- **Prove scritte prima:**
  - `test_esegui_verifica.TestStoricoIncerto158`, 9 prove con indici contati a mano:
    - 19, 20 e 21 osservazioni intermedie valide;
    - esclusione certa prima della lacuna e dopo il recupero;
    - lacune sovrapposte, nei due ordini;
    - lacuna che non tocca lo storico;
    - data accessoria e bordo della finestra;
    - senza elenco delle ammesse;
    - confine 23/24 minuti, sabato e festivo;
    - ammesse dell'esecutore uguali a quelle di `prepara`;
    - storico effettivo di `prepara` nei due mondi possibili del dato incerto (24 minuti, ammessa; 23, esclusa). La seduta 46 ha storici diversi, contati a mano (con il dato contiene la 25; senza arretra fino alla 24, 22 date prima), quindi va esclusa. La 47 è la prima recuperata, con lo stesso storico nei due mondi. Fuori dalle non valutabili lo storico è uguale nei due mondi e nei dati letti (18 sedute);
  - `TestLacuneNeiDati.test_158_seduta_saltata_e_ammissione_incerta`, dal processo intero, casi A, B e C del §1.
  - Rosse con il file di prova definitivo, su 3.13.18 e 3.9.25, sia sul codice di prima (`a5ed367`) sia sul candidato congelato (`f72acf6`), da copie estratte con `git archive`: 8 errori (funzioni e argomento mancanti) e 2 fallimenti (casi A e C: il 23/05/2011, seduta 321, restava valutabile). Il caso B di controllo era già verde. Verdi dopo. Log `158_rosso_a5ed367_*.txt` e `158_rosso_f72acf6_*.txt`: stesse prove fallite, cambiano solo i percorsi delle copie e i tempi.
- **Mutanti:**
  - EV72, EV73, EV82 ed EV95 riallineati al testo nuovo; LG07–LG13 nuovi in `mutazioni_percorso.py`;
  - LG08 (sedute con storico incerto contate fra le 20) è **dichiarato equivalente**: la catena della seduta incerta più tarda arriva almeno altrettanto lontano. Dimostrazione per induzione e prova esaustiva in `ricevute/2026-12-12-lotto-giro1/equivalenza_lg08.py`: 0 differenze su 1.679.616 casi (8 sedute, storia 3) e su 20.000 casi casuali (fino a 80 sedute, storia 20), su 3.13.18 e 3.9.25. Controllo positivo sullo stesso spazio: LG07, non equivalente, differisce in 238.400 casi. Il controllo resta nel codice perché ripete alla lettera il testo di D-71;
  - mutanti del percorso (`mutazioni_percorso.py`, prefissi EV72, EV73, EV82, EV95, LG07–LG13) da una copia fissa di `71e888a` estratta con `git archive`: 10/11 uccisi su 3.13.18 e su 3.9.25; l'undicesimo è LG08, vivo come atteso perché dichiarato equivalente. Copia non mutata verde (M00) su entrambe [CALCOLATO dai log `158_mutanti_percorso_py313.txt` e `158_mutanti_percorso_py39.txt`];
  - mutanti di `orb_londra` (`mutazioni_orb.py`): 44/44 uccisi su 3.13.18 e 3.9.25, compresi O04, O05 e O39 sulla funzione nuova e O44 riallineato.
- **Suite complete:**
  - in locale, sul codice di `71e888a`, rifatte da capo dopo l'errore del `__pycache__`: 36 suite e 936 prove per versione, 0 rosse, su 3.13.18 e 3.9.25 (log `158_suite_py313.txt` e `158_suite_py39.txt`). La prima corsa su 3.13 aveva 35 suite verdi e 1 KO, `test_esegui_h002` per la cartella lasciata da me; quella su 3.9 era già verde;
  - prove di #158 e `test_orb_londra` ripetute da una copia di `71e888a` estratta con `git archive`: 67 prove verdi su 3.13.18 e 3.9.25 (log `158_verde_py313.txt` e `158_verde_py39.txt`);
  - controlli su GitHub di `71e888a`: suite su 3.13.18 e 3.9.25 verdi, 36 suite e 936 prove per versione, 0 rosse; `mutanti` saltato come previsto [CALCOLATO dai log dei lavori].
- **Residui dichiarati:**
  - l'insufficienza della storia impegnata (ultima frase del §1) resta a #163, passo 3 del lotto;
  - il campo `storia` del contratto non distingue ancora la versione 2 dalla 1: passo aggiunto in `piano/LOTTO-CORREZIONI-GIRO1.md`, prima del congelamento;
  - `studi/misura_lacune.py` conta ancora la propagazione della versione 1 (20 date). È uno studio che non decide nulla; la misura sullo sviluppo resta 0 lacune R+ su 754 sedute, quindi 0 non valutabili anche con la versione 2. Da allineare se si rimisura.
- **Errori di Claude:**
  - in `a5ed367` (#159) non avevo riallineato il mutante O44 di `mutazioni_orb.py`, che citava ancora `if t >= dalle and t in ask`: quel corridore si sarebbe fermato con «la sostituzione compare 0 volte». Trovato con un controllo di unicità su tutti i file dei mutanti; riallineato;
  - un mio comando di controllo lanciato senza `-B` ha lasciato `brain/laboratorio/simulatori/__pycache__`. La prova d'ambiente di `test_esegui_h002` l'ha segnalato: KO su 3.13 nella prima corsa completa (log `158_suite_py313_prima_corsa_KO.txt`). Cartella tolta, suite rifatte da capo;
  - il primo nome di LG13 («una seduta incerta non conta per la propria lacuna») non descriveva il mutante; corretto prima della corsa.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/`.

## 2026-12-12 · v2.72 (lotto del giro 1: #162 corretto)

- **#162** (D-71 (3), `piano/REGOLE-V2-GIRO1.md` §3), commit `4f5c461`. Un minuto con BID e ASK e l'ASK sotto il BID su almeno una componente (apertura, massimo, minimo, chiusura) è contraddittorio; non si scarta più.
  - `orb_londra`:
    - nuove `componenti_contraddittorie` (il minuto è contraddittorio esattamente quando `quote_eseguibili` è falso), `COMPONENTI`, `PRIMA_DELL_INGRESSO` e `INDETERMINATO`;
    - `Giorno.contraddittori` al posto di `minuti_scartati`: ogni minuto contraddittorio dalle 08:00 alle 16:45, una volta, con le componenti e le funzioni che lo usano prima dell'ingresso:
      - range;
      - spread dello storico: ogni minuto prima di quello dello spread, oppure tutta la finestra [08:30, 16:45) se lo spread manca;
      - chiusura di una candela esaminata per il segnale;
      - ingresso;
    - `prepara`: con almeno una funzione la seduta non è valutabile (`PRIMA_DELL_INGRESSO`), anche se non era valida per un'altra condizione del §3 di H-002. Nessun ordine dalla barra e nessun ingresso spostato al minuto dopo;
    - `simula`: nessun ordine da un primo minuto contraddittorio. A posizione aperta, prima di un'uscita accertata, il trade resta con ingresso, stop, rischio e once, e l'esito è indeterminato (`r` e `uscita` nulli, `minuto_contraddittorio`). Un'uscita accertata prima resta;
    - `metriche` e `specchio` (benchmark dello sviluppo) si fermano con un errore esplicito se un esito è indeterminato: nessuna misura sui soli esiti noti. Prima si sarebbe fermato con un `TypeError`;
    - `resoconto` conta i minuti contraddittori con la regola di `quote_eseguibili`, una volta per minuto (#162.4; prima solo apertura e chiusura). La chiave resta `minuti_spread_negativo`.
  - `esegui_verifica`:
    - `coppie` si ferma con un errore esplicito su una seduta chiesta che ha un esito indeterminato;
    - nuove `contraddittori_prima_dell_ingresso` e `minuti_contraddittori`. Il censimento va nel record, anche per le sedute non ammesse allo storico; il minuto che rende indeterminato un trade ha la funzione «posizione». Nessun prezzo (spirito di #73);
    - `lacune_nei_dati`, con l'argomento nuovo e facoltativo `contraddittori`: voce «minuto contraddittorio» (lato «BID e ASK»), con il criterio delle lacune sul primo di quei minuti. Tocca lo storico se è prima delle 08:45, fino al minuto dello spread, o se lo spread manca;
    - passo 10:
      - le sedute ignote sono le non valutabili più quelle con un esito indeterminato;
      - le coppie si calcolano sui soli esiti noti per le altre sedute;
      - la causa ha due parti;
      - il record ha i campi nuovi `trade_indeterminati` (data, lato, ora di Londra, stato) e `minuti_contraddittori`;
      - `descrizione_h002` è nulla quando ci sono esiti indeterminati;
      - il rapporto ha le righe nuove;
    - screening dello sviluppo: con un esito indeterminato si ferma («screening non calcolabile: …») prima del manifesto della finestra, dell'autorizzazione e di ogni scrittura.
- **Prove scritte prima:**
  - `test_orb_londra.TestMinutoContraddittorio162`, 16 prove:
    - 14 della prima stesura;
    - `test_seduta_non_valida_con_minuto_contraddittorio_prima_dell_ingresso`, aggiunta dopo l'analisi dei mutanti;
    - `test_specchio_rifiuta_un_esito_indeterminato`, aggiunta quando ho visto il ramo dello sviluppo. Rossa sull'albero di lavoro senza il controllo («ValueError not raised»), verde dopo;
  - riviste `TestRiletturaGemini.test_spread_negativo_minuto_non_eseguibile` e `test_108_estremi_ask_sotto_bid_minuto_non_eseguibile`: il minuto contraddittorio non si salta più;
  - `test_esegui_verifica.TestContraddittorio162`, 5 prove dal processo intero con C-05: −0,99954 R con dati integri; con la barra contraddittoria «non decidibile», coppia ignota, record, rapporto e consumo;
  - `test_esegui_verifica.TestCriterioContraddittorio162`, 5 prove: criterio delle voci, censimento, coppie;
  - **corse rosse** con i file di prova definitivi, su 3.13.18 e 3.9.25, sia sul codice di prima (`d198c32`) sia sul candidato congelato (`f72acf6`), da copie estratte con `git archive`. Esito: 32 prove, 26 rosse e 6 verdi; contando i sotto-casi, 14 fallimenti e 99 errori, cioè 113 esiti rossi uguali nelle 4 corse [CALCOLATO dai log]:
    - errori: funzioni, campi e costanti nuove mancanti (46 `AttributeError`, 52 `KeyError`) e la media con un esito nullo (1 `TypeError`);
    - fallimenti, 14: la verifica restava «promossa» (C-05 chiudeva a target: 2; minuto prima dell'ingresso senza lacuna: 2); il minuto saltato, assente dai minuti del giorno (3); nessun trade indeterminato censito (1); il resoconto contava 0 invece di 1 (3); nessun fermo esplicito, in screening e `specchio` (2); un trade generato dalla barra contraddittoria (1);
    - verdi anche prima, come atteso: i 2 controlli del simulatore e le 4 prove con i dati corretti. Il controllo di C-05 dal processo intero è verde nella parte «esistenti» e rosso in quella «nuove», perché i campi del record mancavano;
    - log `162_rosso_d198c32_*.txt` e `162_rosso_f72acf6_*.txt`;
  - **verdi dopo:** 32/32 su 3.13.18 e 3.9.25. Copia estratta con `git archive` dall'albero poi committato come `4f5c461` (0 righe di differenza in `brain/` e `.github/`). Log `162_verde_py313.txt` e `162_verde_py39.txt`.
- **Prove esistenti con dati corretti, attese invariate.** 4 prove avevano barre fatte a mano con il massimo ASK (2003,3) sotto il massimo BID (2020), quindi contraddittorie senza saperlo:
  - `TestCasiLimite.test_prezzo_gia_oltre_lo_stop_e_target_nel_minuto_d_ingresso`;
  - `TestCasiLimite.test_stop_e_target_nello_stesso_minuto_conta_lo_stop`;
  - `TestDopoLaMutazione.test_target_nel_minuto_d_ingresso_non_conta`;
  - `TestCasiScopertiGemini.test_stop_e_target_nel_minuto_d_ingresso`.
  - Ora l'ASK è il BID + 0,3. Le 4 prove sono verdi anche sul codice di prima e su `f72acf6` (controlli nelle corse rosse), quindi provano la stessa cosa di prima.
  - Sono prove anteriori al 03/12, fuori dalla storia della copia locale; i commit del repository sono tutti di Claude.
- **Mutanti:**
  - `mutazioni_orb.py`: O25 riallineato e con un significato nuovo. Prima rendeva eseguibile un minuto contraddittorio («spread negativo eseguibile»); ora che il codice non lo salta più, il difetto da sorvegliare è saltarlo di nuovo: «minuto contraddittorio saltato (#108, prima di #162)». Nuovi O45–O66;
  - `mutazioni_percorso.py`: EV72 e LG10 riallineati al passo 10 nuovo; nuovi LG14–LG25;
  - controllo di unicità su tutti i file dei mutanti: ogni bersaglio compare una volta;
  - le aggiunte servono. Sul codice di `4f5c461`, con i file di prova di prima delle aggiunte (impronte nel log) e con quelli definitivi:
    - copie non mutate verdi con entrambi;
    - O63, O64 e LG16 vivi prima delle aggiunte, uccisi dopo;
    - O61 e O62 erano già uccisi prima.
    - Log `162_prova_aggiunte_py313.txt`;
  - corse dei mutanti da una copia fissa del commit d'appoggio `1fb6014` (stesso albero di `4f5c461`, `40600e7`), copie non mutate verdi: del percorso (EV72, LG10, LG14–LG25) 14/14 uccisi su 3.13.18 e 3.9.25; `mutazioni_orb.py` 66/66 uccisi su entrambe; nessun equivalente dichiarato [CALCOLATO dai log `162_mutanti_percorso_*.txt` e `162_mutanti_orb_*.txt`].
- **Suite complete:**
  - in locale, sul commit d'appoggio `1fb6014` (stesso albero di `4f5c461`, `40600e7`): 36 suite e 962 prove per versione, 0 rosse, su 3.13.18 e 3.9.25 (log `162_suite_py313.txt` e `162_suite_py39.txt`);
  - controlli su GitHub di `4f5c461`: suite su 3.13.18 e 3.9.25 verdi, 36 suite e 962 prove per versione, 0 rosse; `mutanti` saltato come previsto [CALCOLATO dai log dei lavori 150708678096 e 150708677688].
- **Da segnalare al DGS** (scelte di Claude dove le regole non dicono nulla):
  1. Sviluppo, screening: con un esito indeterminato in una seduta di sviluppo lo screening si ferma, invece di calcolarsi sui soli esiti noti. Il §3 parla della verifica.
  2. Sviluppo, `esegui_h002`: si ferma con l'errore di `metriche` (trade della strategia) o di `specchio` (benchmark).
  3. Lo screening dello sviluppo non applica la disciplina della lacuna, come già per le lacune R+: una seduta di sviluppo con un minuto contraddittorio prima dell'ingresso non ha trade e conta (0, 0).
  4. Sullo sviluppo non ho misurato quanti minuti contraddittori ci sono, né quanti a posizione aperta [NON VERIFICATO]. Basta un minuto a posizione aperta perché sviluppo e screening si fermino. Serve una misura sul Mac, sul solo periodo di sviluppo (D-29).
  5. Lettura delle funzioni: lo «spread» comprende ogni minuto contraddittorio prima del minuto dello spread effettivo (ognuno poteva darlo: stesso criterio di #156); il «segnale» comprende la chiusura di ogni candela esaminata, anche senza segnale (una chiusura falsa può nascondere un segnale).
  6. Una seduta non valida per un'altra condizione, con un minuto contraddittorio del range o dello spread, diventa non valutabile: il suo range e il suo spread entrano nello storico delle successive. Il suo motivo certo non compare più nel conteggio per motivo del `resoconto`.
  7. Non implementati: il ramo «fonte indipendente» (per il prossimo candidato nessuna fonte è ammessa) e lo scenario «stop» di sensibilità.
- **Residuo:** la scheda H-002 (righe 24–25, 61 e 79–80) parla ancora di minuti «eseguibili» con la regola di prima di #108. Dice anche che un minuto con ASK sotto il BID «non si usa (come se mancasse) e si conta». Va allineata nella scheda versione 2, prima del congelamento (passo 5 del lotto).
- **Errori di Claude:**
  - nella prima stesura di `test_senza_spread_in_sessione_due_voci` attendevo «prima_delle_0845» falso, ma il primo minuto contraddittorio è alle 08:30. Il codice era giusto; ho corretto l'attesa;
  - nella prima stesura di `prepara` avevo riusato i nomi `dalle, fino`. Così i bersagli dei mutanti O44, LG01, LG02 e LG03 comparivano due volte. Ho rinominato le variabili prima delle corse;
  - nella prima stesura mancavano tre coperture: i rami «manca lo spread» e «sotto il minimo dei costi» (O63 e O64) e lo spread mancante con il primo minuto dalle 08:45 (LG16). Li ho trovati nell'analisi dei mutanti, prima delle corse;
  - avevo dimenticato il benchmark dello sviluppo (`specchio`), che si sarebbe fermato con un `TypeError`. L'ho trovato scrivendo questo registro. Le corse già partite (suite e mutanti) sono state interrotte e rifatte da capo sul codice definitivo. Anche le prime corse rosse sono state rifatte con i file di prova definitivi; le prime non sono nelle ricevute.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/` (prefisso `162_`).

## 2026-12-12 · v2.73 (lotto del giro 1: #163 corretto)

- **#163** (D-71, `piano/REGOLE-V2-GIRO1.md` §4), commit `2003277`. Prima le date accessorie potevano dare meno di 20 sedute di storia: le prime sedute della verifica uscivano da `prepara` con «meno di 20 sessioni precedenti» e valevano (0, 0), come sedute valutabili senza segnali (sonde C-06 e G1-S04).
  - `esegui_verifica`, controllo strutturale (lettera F):
    - nuova `storia_impegnata`: conta le sedute del calendario impegnato prima della prima seduta valutata, con lo stesso calendario della verifica (`sedute`). Con meno di 20 la richiesta è strutturalmente insufficiente: `ValueError` con la causa, codice 2 dal lanciatore;
    - il controllo è al passo 4, subito dopo il conteggio delle 1.000 sedute: prima della quota (che può scrivere un rifiuto), dello screening, dei manifesti, dell'autorizzazione e di ogni lettura;
    - non è in `leggi_contratto`, che la tabella del lotto indicava: il contratto non conosce l'inizio della finestra, che viene dalla prenotazione;
    - vale per la finestra di lettura, cioè [inizio della lettura, inizio della verifica), e per il periodo di sviluppo, cioè [inizio dello sviluppo, inizio dello sviluppo + date accessorie), che usa le stesse date accessorie;
    - la soglia è `sessioni_rif` della variante (20): la stessa di `prepara` e del campo `storia.sedute` dei dati indispensabili, che `leggi_contratto` controlla già uguali;
    - ordine e unicità del calendario vengono da `sedute`, che va avanti un giorno alla volta; la precedenza dalle date accessorie non negative (`leggi_contratto`); i confini dal conteggio delle 1.000 sedute della verifica [DERIVATO dal codice].
  - `esegui_verifica`, insufficienza scoperta solo nei dati (riga 13):
    - nuova `senza_storia_nei_dati`: le sedute della verifica con meno di 20 sedute ammesse allo storico prima di sé nei dati letti. Usa la regola di `prepara` (`ammesse_allo_storico`), con `bisect` sulle ammesse ordinate;
    - passo 10: queste sedute sono fra le ignote, con somma e numero ignoti. La causa ha una parte nuova, «storia insufficiente nei dati: …»; il record ha il campo nuovo `sedute_senza_storia`; il rapporto ha la riga nuova «sedute senza la storia nei dati», anche con un veto accertato;
    - nessuna lettura prima della finestra impegnata: lo storico mancante non si cerca a ritroso.
  - Anomalia nel catalogo (lettera G): già coperta da #144, anche per una data accessoria (`test_seduta_attesa_senza_dati_nel_catalogo_e_G`). Invariata.
- **Prove scritte prima** (6 nuove; nessuna attesa di prove esistenti cambiata):
  - `TestStoriaImpegnata163`, 4 prove:
    - `test_oracolo_contato_senza_il_codice`: l'oracolo indipendente della tabella del lotto. Conta a parte, senza il calendario del codice, le sedute del calendario impegnato (i feriali dal 04/01/2010) e quelle dello sviluppo;
    - `test_c06_storia_impegnata_insufficiente_e_F`: C-06 con 0, 10, 20 e 25 date accessorie, che danno 0, 8, 15 e 19 sedute di storia. Fermo F, nessuna scrittura, nessuna lettura, nessun rapporto;
    - `test_c06_storia_impegnata_di_20_sedute_accettata`: con 26 e 27 date accessorie (almeno 20 sedute) la verifica completa. Nessuna seduta senza storia, la prima seduta della verifica opera, le letture partono esattamente dalle date impegnate;
    - `test_sviluppo_con_storia_insufficiente_e_F`: 26 date accessorie danno 20 sedute nella lettura ma 19 nello sviluppo. Fermo F, nessuna scrittura né lettura;
  - `TestLacuneNeiDati.test_163_storia_insufficiente_scoperta_nei_dati`: con 19 sedute ammesse prima nei dati, «non decidibile» e consumo conservato (riga 13); con 20, controllo; con 19 e un veto accertato, il veto resta;
  - `TestAvvioVerifica.test_163_storia_impegnata_insufficiente_dal_processo_F`: dal processo vero, codice 2 e testo del rifiuto, registri invariati;
  - aiuti delle prove: le letture chieste al caricatore si registrano (`self.letture`), e `repository_git_con_prenotazione` riceve la fine della prenotazione;
  - **corse rosse** con il file di prova definitivo, su 3.13.18 e 3.9.25, sul codice di prima (`4f5c461`) e sul candidato congelato (`f72acf6`), da copie estratte con `git archive`. Esito uguale nelle 4 corse: 6 prove; contando i sotto-casi, 7 fallimenti e 4 errori [CALCOLATO dai log]:
    - errori, 4: manca il campo `sedute_senza_storia` del record (`KeyError`);
    - fallimenti, 7: nessun fermo con 0, 10, 20 e 25 date accessorie e sullo sviluppo (5, «ValueError not raised»); con 19 sedute ammesse nei dati la verifica resta «promossa» invece di «non decidibile» (1); dal processo vero codice 0 invece di 2 (1);
    - verde anche prima, come atteso: l'oracolo contato a mano;
    - log `163_rosso_4f5c461_*.txt` e `163_rosso_f72acf6_*.txt`;
  - **verdi dopo:** 6/6 sull'albero di lavoro, su 3.13.18 (log `163_prova_verde_lavoro.txt`); 6/6 da una copia di `2003277` estratta con `git archive`, su 3.13.18 e 3.9.25 (log `163_verde_py313.txt` e `163_verde_py39.txt`).
- **Sonda G1-S04 di Gemini**, dal file consegnato (`collaborazione/da-gemini/giro1_sonde_indipendenti.py`), rilanciata senza modifiche con `sonda_163_s04.py`, su 3.13.18:
  - sul codice di prima: con 0 date accessorie la verifica completa «promossa», consuma 1.454 giorni, nessuna seduta non valutabile, le prime 20 coppie sono tutte (0, 0);
  - sul codice nuovo: fermo F, «storia impegnata insufficiente (#163): la finestra di lettura dà 0 sedute prima della prima seduta valutata (…), ne servono 20»;
  - log `163_sonda_s04_prima_py313.txt` e `163_sonda_s04_dopo_py313.txt`.
- **Mutanti** (`mutazioni_percorso.py`):
  - EV72, LG10 e LG17 riallineati al passo 10 nuovo;
  - nuovi LG26–LG38 (13): storia impegnata nella lettura e nello sviluppo, soglia, prima seduta valutata, controllo prima dello screening (LG26–LG30); sedute senza storia nei dati fra le ignote, conteggio e confine, ammesse invece del calendario, causa, record, rapporto, nessuna lettura a ritroso (LG31–LG38);
  - corse da una copia fissa di `2003277`, sui due interpreti:
    - la prima corsa (16 bersagli, 2 processi per interprete) è stata fermata dal limite di tempo dell'ambiente. Prima di essere fermata aveva fatto la copia non mutata verde e 4 mutanti uccisi (EV72, LG10, LG17, LG26). Log `163_mutanti_percorso_py*.txt`, senza la riga finale;
    - la seconda corsa ha fatto i 12 restanti: copia non mutata verde, 12/12 uccisi su 3.13.18 e 3.9.25, nessun equivalente. Log `163_mutanti_percorso_resto_py*.txt`;
    - in tutto 16/16 uccisi su entrambi gli interpreti.
- **Suite complete:** da copie di `2003277` estratte con `git archive`, 36 suite e 968 prove per versione, 0 rosse, su 3.13.18 e 3.9.25 (log `163_suite_py313.txt` e `163_suite_py39.txt`).
- **CI di `2003277`** [CALCOLATO dai log dei lavori]:
  - su 3.9.25 verde: 36 suite e 968 prove (lavoro 150715440932; `test_esegui_verifica` in 996,0 s);
  - su 3.13.18 annullata al tempo massimo di 30 minuti dopo 28 suite verdi e 700 prove, compresa `test_esegui_verifica` in 1637,3 s; le ultime 8 non sono partite (lavoro 150715440711).
- **Da segnalare al DGS** (scelte di Claude dove le regole non dicono nulla):
  1. Il controllo F è al passo 4, non in `leggi_contratto` come diceva la tabella del lotto: il contratto non conosce l'inizio della finestra, che viene dalla prenotazione.
  2. Il controllo vale anche per il periodo di sviluppo, che usa le stesse date accessorie.
  3. Insufficienza scoperta solo nei dati: la seduta resta fra le impegnate con somma e numero ignoti, come una lacuna. La storia mancante non si cerca a ritroso (§4: vietato estendere a ritroso la finestra senza impegno).
- **Errori di Claude:** la catena dei mutanti è partita in background senza un tempo massimo adatto al limite dell'ambiente (2 ore) ed è stata fermata a metà. I 12 mutanti mancanti sono stati fatti in una seconda corsa.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/` (prefisso `163_`).

## 2026-12-13 · v2.74 (lotto del giro 1: #160, #161 e #164 corretti)

- **#160 e #161** (D-71, `piano/REGOLE-V2-GIRO1.md` §4, DGS-36 §2, testo di DGS-28 Q2), commit `de46999`, completato in `42843c3` dopo la CI (sotto). Prima un guasto del sistema operativo dopo l'autorizzazione usciva con codice 1 e traceback (sonde C-03 e G1-S06b); una ripresa già autorizzata che si fermava prima della lettura diceva «RIFIUTATA prima dell'autorizzazione o della lettura» (sonde C-04 e G1-S06a).
  - `esegui_verifica.esegui` e `main`: un fermo per `ValueError`, `OSError` o `NonSigillata` esce con codice 2 e un testo scelto dallo stato provato. Prima `OSError` non era intercettato. Un'eccezione di altro tipo esce ancora con codice 1 (vedi le segnalazioni).
  - nuova `stato_al_fermo`: rilegge senza scrivere lo stato durevole della prenotazione e lo confronta con la traccia dell'esecuzione:
    - stato visto all'inizio (passo 2);
    - autorizzazione fatta da questa esecuzione;
    - letture della finestra di verifica;
    - esclusiva presa (#154);
    - ancora git fallita (registri sul disco non canonici).
  - Regole, nell'ordine [DERIVATO dal codice; oracolo a mano in `test_161_classificazione_contata_a_mano` per le regole 2–4, prova `test_161_riserva_non_canonica_non_prova_il_rifiuto` per la 1]:
    1. con l'ancoraggio acceso (come dal lanciatore), un `--riserva` che non è il registro canonico: «non verificabile», senza leggerlo (`42843c3`);
    2. registro illeggibile o incoerente: «non verificabile»;
    3. prenotazione non autorizzata:
       - se all'inizio era autorizzata, se l'ha autorizzata questa esecuzione o se l'ancora è fallita: «non verificabile» (il registro smentisce l'esecuzione, o non è quello canonico);
       - se è prenotata e l'esclusiva non è stata presa: «non verificabile» (un altro processo può autorizzarla in ogni momento);
       - altrimenti «rifiuto»;
    4. prenotazione autorizzata:
       - esito durevole e finestra letta da questa esecuzione: «esito registrato»;
       - finestra letta: «dopo l'autorizzazione», testo di DGS-28;
       - prenotata all'inizio (autorizzata da questa esecuzione, finestra non letta): «autorizzata, non letta»;
       - altrimenti «ripresa interrotta», testo di DGS-36.
  - Un'autorizzazione non si nega mai: se il registro la mostra, il testo la dice. «Rifiuto» solo con l'esclusiva presa e i registri canonici.
  - Con l'esclusiva presa lo stato si rilegge **prima di rilasciarla**: dopo il rilascio un altro processo può già cambiare la prenotazione. Un fermo all'ingresso dell'esclusiva (altro processo, `.lettura` non regolare, apertura che non riesce) si classifica senza esclusiva.
  - Nessun nuovo tentativo automatico; gli eventi già registrati restano. La difformità accertata dei dati (caso I, `FileDifforme`) resta codice 3 con esito durevole (`test_file_difforme_dal_processo_codice_3`, invariata).
  - Tolta la classe `FermataDopoAutorizzazione` di #155: il suo testo «FERMATA DOPO L'AUTORIZZAZIONE (la finestra può essere già stata letta)…» è sostituito dal testo di DGS-28.
  - Testi (`TESTI_DEL_FERMO`, seguiti dalla causa):
    - rifiuto: «RIFIUTATA prima dell'autorizzazione o della lettura: …» (invariato);
    - non verificabile e ripresa interrotta: testi di DGS-36 §2;
    - dopo l'autorizzazione: testo di DGS-28 Q2;
    - **autorizzata, non letta** (nuovo, proposta): «Verifica interrotta dopo l'autorizzazione. Questa esecuzione si è fermata prima della lettura. Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare. Causa: …». Frasi di DGS-28 e DGS-36: qui la frase di DGS-28 «potrebbe essere già stata letta» non è provata;
    - **esito registrato** (nuovo, proposta): «ESITO REGISTRATO, rapporto non consegnato: {causa}. Riparare la causa e rilanciare lo stesso comando: i registri si riconciliano e il rapporto si rigenera dal record, senza leggere i dati». Caso: l'esito è durevole, poi cade la scrittura della voce «esito» nel registro delle prove.
- **#164 a** (D-71, DGS-36 §2), stesso commit. Prima, con un file come antenato del rapporto (C-07) o una cartella in sola lettura (G1-S06c), autorizzazione ed esito erano registrati e poi il processo usciva con codice 1.
  - Impedimento già rilevabile, lettera F: prima dell'ancora, di ogni scrittura e di ogni lettura, `_esegui` cerca l'antenato esistente più vicino della cartella del rapporto. Se non è una cartella: «la cartella del rapporto … non si può creare: … è un file, non una cartella». Se non è scrivibile (`os.access`, scrittura e attraversamento): «… non è scrivibile». Codice 2, testo del rifiuto.
  - Impedimento sopravvenuto dopo l'esito durevole: `_scrivi_rapporto` porta dentro la consegna controllata anche la creazione delle cartelle e del file temporaneo. Creazione, file temporaneo, scrittura e sostituzione finale danno codice 2 «rapporto non consegnato» (testo di #152, invariato). Esito e consumo restano; si tolgono il file temporaneo e le cartelle create dalla consegna (solo se vuote); riparata la destinazione, R rigenera il rapporto identico senza letture.
- **#164 b** (D-71: importante in via prudenziale, origine M), stesso commit. Prima `<riserva>.lettura` sostituito da una cartella dava codice 1 con traceback prima di ogni lettura.
  - `_esclusiva`: se `.lettura` esiste e non è un file regolare (cartella, coda, collegamento), fermo controllato con codice 2 prima di aprirlo: «esclusiva di lettura non utilizzabile: … non è un file regolare: nessuna lettura né scrittura, nessuna cancellazione. Verificare che nessun'altra verifica sia in corso, ripristinare il file e rilanciare».
  - Nessuna cancellazione automatica e nessuna esclusiva nuova al suo posto. Con una coda (FIFO) non si apre nulla, quindi nessuna attesa infinita.
  - Il testo che precede la causa viene da `stato_al_fermo`: «non verificabile» con la prenotazione da autorizzare (l'esclusiva non è presa), «ripresa interrotta» con quella già autorizzata.
- **CI rossa di `de46999` e completamento di #161 (`42843c3`).**
  - Su GitHub le suite di `de46999` sono rosse su 3.13 e 3.9 (lavori 150734654983 e 150734655374): in `test_esegui_verifica`, 149 prove, 2 fallimenti uguali sui due interpreti; le altre 35 suite verdi [CALCOLATO dai log dei lavori]. Le prove del lanciatore `TestAvvioVerifica.test_con_i_controlli_superati_passa_all_esecutore` e `test_forma_con_uguale_accettata`, con registri finti («x»), aspettavano «RIFIUTATA». Il codice nuovo dice «Stato dell'autorizzazione non verificabile…», perché l'ancora è fallita con la prenotazione da autorizzare (regola 3). Riprodotto in locale sui due interpreti, rc=1, «failures=2» (log `160_ci_riproduzione_de46999_*.txt`).
  - Le due prove ora confrontano il messaggio intero: codice 2, testo «non verificabile», causa «il registro deve essere quello canonico del repository (…), non x». Verdi su `de46999` e dopo, rosse su `f72acf6`.
  - Analizzando il fallimento ho trovato un buco nella mia prima stesura. Con l'ancoraggio acceso, un fermo PRIMA dell'ancoraggio (per esempio `--ora` errata) con un `--riserva` non canonico diceva «RIFIUTATA prima dell'autorizzazione o della lettura» anche con P1 autorizzata nel registro canonico. Il file indicato poteva essere assente o una copia vecchia in cui P1 era ancora «prenotata». Così nascondeva un'autorizzazione precedente: proprio il difetto di #161. Sonda fuori dal repository (script `sonda_161_canonico.py`) sui tre casi, con P1 autorizzata nel registro canonico e `--ora` errata:
    - su `de46999`: registro assente e copia vecchia «RIFIUTATA prima dell'autorizzazione o della lettura»; registro canonico «Ripresa interrotta…», già giusto;
    - su `42843c3`: registro assente e copia vecchia «Stato dell'autorizzazione non verificabile…»; registro canonico «Ripresa interrotta…»;
    - sempre codice 2, P1 resta autorizzata, nessuna lettura;
    - la prima corsa, quella che ha trovato il buco, era dall'albero di lavoro a `de46999`, prima di ogni modifica. Le ricevute sono le corse rifatte da copie di `de46999` e `42843c3` estratte con `git archive`, su 3.13.18 e 3.9.25 (log `160_canonico_sonda_de46999_*.txt` e `160_canonico_sonda_42843c3_*.txt`).
  - Correzione: `stato_al_fermo` risponde «non verificabile» senza leggere il file se il percorso, risolto, non è il registro canonico. È lo stesso confronto di `_ancora`, che resta il controllo che ferma.
  - Prova nuova `TestFermi160e161.test_161_riserva_non_canonica_non_prova_il_rifiuto`: tre lanci dal `main` (assente, copia vecchia, canonico), nessuna scrittura né lettura della finestra, e il classificatore su cinque percorsi (anche una copia autorizzata e il percorso relativo del canonico).
  - Corse rosse con il file di prova definitivo, su 3.13.18 e 3.9.25, da copie estratte con `git archive` [CALCOLATO dai log `160_canonico_rosso_*.txt`]:
    - su `de46999`: «failures=3», la prova nuova (assente e copia vecchia «RIFIUTATA…»; il classificatore dice «rifiuto» e «ripresa interrotta» fuori dal canonico). Le due prove del lanciatore sono verdi;
    - su `f72acf6`: «failures=5, errors=1». Manca `stato_al_fermo`; i testi sono quelli vecchi anche per il canonico e per le due prove del lanciatore.
  - Verdi dopo: 25/25 sull'albero di lavoro poi committato come `42843c3`, su 3.13.18 e 3.9.25. Sono le 22 prove di prima, la nuova e le due del lanciatore (log `160_canonico_verde_preliminare_*.txt`).
- **Prove scritte prima** (20 nuove e 2 riviste in `de46999`; 1 nuova e 2 riviste in `42843c3`):
  - dal processo vero (`TestAvvioVerifica`, 8):
    - `test_160_guasto_all_apertura_poi_ripresa_dal_processo`;
    - `test_160_guasto_durante_la_lettura_anche_persistente_poi_ripresa_dal_processo`: guasto all'ASK dell'undicesima seduta, come C-03; con il guasto ancora presente il secondo lancio si ferma allo stesso modo, senza seconda autorizzazione (DGS-36 §4);
    - `test_161_ripresa_autorizzata_fermata_prima_della_lettura_dal_processo` (C-04, G1-S06a);
    - `test_161_arresto_prima_di_acquisire_lo_stato_dal_processo`: ancora git mancante e `--rapporto` cartella, prima e dopo un'autorizzazione;
    - `test_161_avvio_concorrente_dal_processo`: un altro processo tiene l'esclusiva;
    - `test_161_registro_della_riserva_illeggibile_dal_processo`;
    - `test_164a_antenato_del_rapporto_che_e_un_file_F_dal_processo` (C-07);
    - `test_164b_lettura_che_e_una_cartella_dal_processo` (G1-S08): la cartella compare mentre un altro processo tiene ancora l'esclusiva sul file di prima;
  - `TestFermi160e161`, 9 prove dal `main`: guasto all'apertura, a metà lettura e dopo l'autorizzazione prima della lettura; ripresa fermata per N cresciuto e per anomalia del manifesto; esito registrato e poi rigenerazione senza letture; rifiuto preliminare; registro della riserva sostituito durante la lettura; oracolo della classificazione scritto a mano (27 righe); stato riletto prima di rilasciare l'esclusiva (al rilascio il registro diventa illeggibile: il fermo dice ancora «RIFIUTATA», non «non verificabile»);
  - `TestConsegnaDelRapporto164`, 3 prove: cartella in sola lettura (con `os.access` simulato: da root ogni cartella è scrivibile); consegna che cade dopo l'esito in creazione della cartella, del file temporaneo, scrittura temporanea e sostituzione finale, con due livelli di cartelle create; `.lettura` cartella, coda e apertura che non riesce (con la prenotazione già autorizzata: ripresa interrotta, nessuna lettura);
  - riviste: `TestRegressioniR1906.test_155_fermo_dopo_l_autorizzazione_detto_dal_main` (testo di DGS-28 al posto di «FERMATA DOPO L'AUTORIZZAZIONE…») e `TestConsegnaTardivaDelRapporto.test_errore_tardivo_codice_2_senza_orfani_poi_ripresa` (dopo la caduta non resta nemmeno la cartella creata: rafforzata);
  - **corse rosse** con i file di prova definitivi, su 3.13.18 e 3.9.25, sul codice di prima (`2003277`) e sul candidato congelato (`f72acf6`), da copie estratte con `git archive`. Esito: 22 prove, tutte rosse; contando i sotto-casi, 14 fallimenti e 37 errori, cioè 51 esiti rossi uguali nelle 4 corse [CALCOLATO dai log]:
    - errori, 37: eccezioni fuori dal `main` (5 `PermissionError`, 3 `OSError`, 1 `IsADirectoryError`, 1 `NotADirectoryError`) e 27 `AttributeError` (manca `stato_al_fermo`: le righe dell'oracolo);
    - fallimenti, 14: dal processo vero codice 1 con traceback (guasto all'apertura, `.lettura` cartella, antenato file: 3) o codice 1 invece di 2 (guasto persistente: 1); testi vecchi (5: «FERMATA DOPO L'AUTORIZZAZIONE…» invece di DGS-28; «RIFIUTATA…» invece di ripresa interrotta o non verificabile, nell'arresto prima dello stato, nell'avvio concorrente, con il registro illeggibile e nella ripresa fermata); cartella non scrivibile accettata, verifica completata (1); cartella creata rimasta dopo la caduta della consegna (4, con la prova di #152);
    - log `160_rosso_2003277_*.txt` e `160_rosso_f72acf6_*.txt`;
  - rilettura dopo il rilascio: la prova nuova, sulla stesura di prima della correzione dell'ordine, è rossa («Stato dell'autorizzazione non verificabile…» invece di «RIFIUTATA…»); la prova di `.lettura` con l'apertura che non riesce è verde anche lì, come atteso (log `160_rosso_rilascio_py313.txt`);
  - **verdi dopo:** 22/22 sull'albero di lavoro poi committato, su 3.13.18 (log `160_verde_preliminare_py313.txt`); 22/22 da una copia di `de46999` estratta con `git archive`, su 3.13.18 e 3.9.25 (log `160_verde_py313.txt` e `160_verde_py39.txt`).
- **Mutanti** (`mutazioni_percorso.py`):
  - EV91 ed EV92 riallineati: «autorizzata» ora parte nel dizionario della traccia, e la classe del #155 è ora una delle chiavi di `stato_al_fermo`;
  - nuovi LG39–LG67 (29): rami di `stato_al_fermo` e della traccia (LG39–LG54), controllo F di #164a e consegna senza residui (LG55–LG62), controllo di `.lettura` (LG63, LG64), rilettura prima del rilascio e fermo all'ingresso dell'esclusiva (LG65–LG67);
  - nuovi in `42843c3` LG68–LG72 (5): controllo del registro canonico tolto, acceso anche senza ancoraggio, senza risolvere il percorso, rovesciato, con «rifiuto» al posto di «non verificabile»;
  - controllo di unicità su tutti i file dei mutanti: ogni bersaglio compare una volta («problemi: 0»); i 39 bersagli di questo lotto (con EV79, EV80, EV90–EV92) compilano;
  - corse da una copia fissa di `42843c3` estratta con `git archive`, sui due interpreti, 2 processi per interprete, in tre fasi sotto il limite di 2 ore dell'ambiente. Ogni fase rifà prima la copia non mutata:
    - fase a, EV79, EV80, EV90–EV92 e LG39–LG46 (13): copia non mutata verde, 13/13 uccisi su 3.13.18 e 3.9.25 (log `160_mutanti_percorso_a_py*.txt`);
    - fase b, LG47–LG59 (13): copia non mutata verde, 13/13 uccisi su 3.13.18 e 3.9.25 (log `160_mutanti_percorso_b_py*.txt`);
    - fase c, LG60–LG72 (13): copia non mutata verde, 13/13 uccisi su 3.13.18 e 3.9.25 (log `160_mutanti_percorso_c_py*.txt`);
    - in tutto 39/39 uccisi su entrambi gli interpreti, nessun equivalente.
- **Suite complete:** da copie di `42843c3` estratte con `git archive`, 36 suite e 989 prove per versione, 0 rosse, su 3.13.18 e 3.9.25; `test_esegui_verifica` 150 prove (log `160_suite_py313.txt` e `160_suite_py39.txt`). Su `de46999` la suite completa non era stata fatta prima della spinta (errore di Claude, sotto).
- **CI** [CALCOLATO dai log dei lavori]:
  - `de46999`: rossa su 3.13 e 3.9, 2 fallimenti (sopra; lavori 150734654983 e 150734655374);
  - `0653789` (con `42843c3` e i registri di #162): **annullata al tempo massimo di 30 minuti su entrambi gli interpreti**, nessun fallimento in ciò che è girato (lavori 150808551249 e 150808551642). Su 3.9.25: 26 suite su 36 verdi, 688 prove, compresa `test_esegui_verifica` con 150 prove in 1690,0 s (le due prove del lanciatore corrette e la prova nuova passano anche su GitHub). Su 3.13.18: 19 suite verdi, 392 prove, poi l'annullamento dentro `test_esegui_verifica`, dopo 1695 s;
  - `9ed0d02` (registri di #163; nessun file di codice cambiato da `42843c3`, solo `.md` e ricevute): su 3.9.25 **verde**, 36 suite e 989 prove, `test_esegui_verifica` con 150 prove in 1368,2 s (lavoro 150833995494). Su 3.13.18 annullata al tempo massimo di 30 minuti dopo 19 suite verdi e 392 prove, dentro `test_esegui_verifica` dopo circa 1720 s (lavoro 150833995714);
  - su GitHub il codice di `42843c3` è quindi provato per intero su 3.9.25; su 3.13.18 solo in locale (suite complete sopra). Proposta al titolare, non applicata: tempo massimo della suite da 30 a 60 minuti (`.github/workflows/test.yml`, riga 19).
- **Da segnalare al DGS** (scelte di Claude dove le regole non dicono nulla):
  1. Testo nuovo «autorizzata, non letta», composto da frasi di DGS-28 e DGS-36, per l'autorizzazione di questa esecuzione senza lettura della finestra.
  2. Testo nuovo «esito registrato» per un fermo dopo l'esito durevole che non è la consegna del rapporto.
  3. «Non verificabile» anche per un avvio concorrente, per un'ancora git fallita con la prenotazione ancora da autorizzare e per un `--riserva` non canonico: lo stato «prenotato» non è provato senza l'esclusiva e senza i registri canonici. Conseguenza: un errore di battitura nel percorso di un registro dà «Verifica sospesa. Riconciliare i registri prima di riprendere», con la causa. È prudente, ma può allarmare. Il DGS può preferire un testo dedicato.
  4. Apostrofo ASCII nei testi, come negli altri messaggi del lanciatore.
  5. Un'eccezione inattesa di altro tipo (per esempio `KeyError`) dopo l'autorizzazione esce ancora con codice 1. DGS-28 Q2 parla di eccezione inattesa: estendere?
  6. Limite noto di #164b, non corretto: se `.lettura` viene cancellato e ricreato come file regolare mentre un processo tiene il blocco, un secondo processo prende un blocco nuovo (l'esclusiva si aggira). Anche un collegamento simbolico al posto del file ora ferma.
  7. `os.access` non vede i permessi da root; la prova lo simula. Su GitHub (utente senza privilegi) il controllo è vero.
  8. Comportamento di #152 cambiato: se la consegna cade, si tolgono anche le cartelle create dalla consegna.
- **Errori di Claude:**
  - nella prima stesura due prove dal processo creavano cartelle con un nome importabile dentro la cartella di lancio, e il lanciatore rifiutava (#95) prima di arrivare al caso. Viste dalla prima corsa rossa; spostate fuori;
  - la prima stesura di `_esclusiva` diceva «non è un file regolare» anche per un'apertura fallita per altri motivi (per esempio un disco in sola lettura). Corretta prima delle corse: il controllo ferma solo ciò che non è un file regolare; un errore d'apertura passa dal fermo di #160 con la sua causa;
  - nella prima stesura della prova di #164b dal processo attendevo il percorso assoluto di `.lettura`, ma il messaggio usa il percorso come è dato sulla riga di comando. Il codice era giusto; ho corretto l'attesa (vista dalla verde preliminare);
  - la prima stesura rileggeva lo stato al fermo dopo aver rilasciato l'esclusiva: in quell'intervallo un altro processo può cambiare la prenotazione, e il testo poteva dire una cosa non vera. Trovato rileggendo il codice prima del commit; la prova nuova è rossa su quella stesura («non verificabile» invece di «RIFIUTATA», `160_rosso_rilascio_py313.txt`) e verde dopo;
  - le prime corse rosse sono state fatte con file di prova intermedi; rifatte con quello definitivo. Le prime non sono nelle ricevute;
  - **ho spinto `de46999` dopo le sole 22 prove mirate, senza la suite completa.** La CI ha trovato 2 prove esistenti con l'attesa di prima, rosse su 3.13 e 3.9. Da ora la suite completa sui due interpreti si fa prima di spingere il codice: fatto per `42843c3`;
  - il buco del registro non canonico era nella mia prima stesura di `stato_al_fermo`. Il commento diceva «rifiuto solo con i registri canonici», ma prima dell'ancoraggio nulla controllava che il file letto fosse quello canonico;
  - due catene in background (#163 e questa) sono state fermate dal limite di tempo dell'ambiente. Le suite di #163 erano finite (36/36 su entrambi gli interpreti), i mutanti no. Ho rifatto i mutanti in fasi più corte;
  - nella sonda ho sbagliato due volte il lancio (modulo `brain` non trovato; cache del modulo di prova non preparate). Nessun effetto sul codice. Il log della prima corsa riuscita non diceva su quale codice girava: l'ho rifatta da copie estratte, con l'albero in testa al log; nelle ricevute ci sono solo queste corse.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/` (prefisso `160_`).

## 2026-12-14 · v2.75 (D-72: CI a 60 minuti; percorso del passo 5)

- **D-72** (titolare, 14/12): tempo massimo del lavoro «suite» su GitHub da 30 a 60 minuti; passo 5 del lotto con la lettura (a) e il contratto versione 2 con i valori dichiarati e controllati.
- **Perché** [CALCOLATO con le API di GitHub, `check-runs` dei commit]:
  - su 3.13 la suite durava 22–26 minuti fino a `4f5c461`; poi annullata a 30 minuti in 4 degli ultimi 5 commit (`2003277`, `0653789`, `9ed0d02`, `d7dc3c7`; `de46999` finita in 25:58, rossa);
  - su 3.9 annullata in 2 degli ultimi 5 (`0653789`, `d7dc3c7`); lo stesso codice di `9ed0d02` aveva finito in 25:56;
  - nessuna prova legge il workflow (`test_ci` controlla solo `.github/scripts/esegui_test.py`);
  - repository pubblico: i runner standard sono gratuiti; limite di GitHub 6 ore per lavoro (documentazione ufficiale, repository `github/docs`: `billing/concepts/product-billing/github-actions.md`, `actions/reference/limits.md`). Il commento del workflow «minuti gratuiti limitati» vale per i repository privati: lasciato com'è, non toccato da D-72.
- **Modifica:** `.github/workflows/test.yml`, riga 19: `timeout-minutes: 60`. YAML riletto con `yaml.safe_load`.
- **CI di questo commit:** la prima a girare con il nuovo limite; esito nella voce successiva.

## 2026-12-14 · v2.76 (D-72: contratto H-003 versione 2)

- **CI di `a03339e`** (v2.75, la prima con il limite a 60 minuti) [CALCOLATO dai log dei lavori]: **verde su entrambi gli interpreti**, 36 suite e 989 prove per versione, nessuna rossa; 3.13.18 in 1450 s (lavoro 151511935272), 3.9.25 in 1536 s (lavoro 151511935740); `test_esegui_verifica` 150 prove in 1308,5 s e 1343,7 s. Il codice di `42843c3` è ora provato per intero su GitHub anche su 3.13.
- **Contratto versione 2** (D-72; passo 5 di `piano/LOTTO-CORREZIONI-GIRO1.md`), commit `1ead557`:
  - `esegui_verifica.DATI_INDISPENSABILI`: `"versione_regole": 2`; in `storia`, `"sedute": 20` diventa `"osservazioni_certe": 20` (§1) e si aggiunge `"finestra_dello_spread": ["08:30", "16:45"]` (§2). `versione_regole` copre anche il §3, che non ha un valore da dichiarare;
  - `leggi_contratto` controlla anche che `osservazioni_certe` sia lo storico della variante (`sessioni_rif`) e che la finestra dichiarata sia quella del simulatore;
  - `orb_londra.INIZIO_SPREAD = time(8, 30)`: le due righe che avevano l'ora scritta a mano (minuto dello spread e finestra dei minuti contraddittori) ora usano la costante; comportamento invariato (68/68 mutanti del simulatore e suite verdi, sotto);
  - una scheda della versione 1 si rifiuta prima dell'autorizzazione e di ogni lettura: codice 2, «RIFIUTATA prima dell'autorizzazione o della lettura: contratto H-003 non valido: dati indispensabili diversi dalla regola applicata dal codice (D-63)», registri invariati, nessuna chiamata, nessun rapporto;
  - `ipotesi/MODELLO-SCHEDA-H-003.md`: blocco della versione 2, i controlli e il rifiuto della versione 1.
- **Prove** (`test_esegui_verifica.py`):
  - costante della prova alla versione 2, scritta per esteso (non presa dal codice), e costante della versione 1;
  - `test_regola_diversa_da_quella_del_codice`: 4 sotto-casi nuovi (`versione_regole` 1, `storia` della versione 1, finestra fino alle 16:30, 19 osservazioni);
  - `test_regola_incoerente_con_il_simulatore`: 3 sotto-casi nuovi (inizio del simulatore alle 08:31 e alle 08:00, fine alle 16:30);
  - nuove: `test_scheda_della_versione_1_rifiutata`, `test_finestra_dichiarata_uguale_a_quella_del_simulatore` (oracolo a mano: 08:30 e 16:45), `TestContrattoVersione2` con 2 prove dal `main` (versione 1 rifiutata come sopra; versione 2 completata, «promossa»);
  - **corse rosse** sul codice di prima (`a03339e`) e sul candidato congelato (`f72acf6`), da copie estratte con `git archive` alle quali è stato aggiunto il solo file di prova di `1ead557` (dimostrato con `diff -r`: nessun'altra differenza), su 3.13.18 e 3.9.25: 9 esiti rossi uguali nelle 4 corse (6 fallimenti, 3 errori) [CALCOLATO dai log]. Il codice di prima accetta la scheda della versione 1 (dal `main` codice 0, «completata») e rifiuta quella della versione 2; manca `INIZIO_SPREAD`. Log `d72_rosso_*.txt`;
  - limite delle corse rosse: in `test_regola_incoerente_con_il_simulatore` il controllo sul confine delle 08:45, fuori dai sotto-casi, fallisce prima, e i 3 sotto-casi nuovi sulla finestra non arrivano a girare. Che servano lo dimostrano EV98 ed EV99 (sotto): una sonda con la sola classe del contratto mostra che EV98 è ucciso dai 2 sotto-casi su `INIZIO_SPREAD` ed EV99 da quello su `FINE_SPREAD`, e da nessun'altra prova della classe (log `d72_sonda_ev98_ev99_py313.txt`);
  - **verdi dopo:** le due classi sull'albero poi committato, su 3.13.18 e 3.9.25 (log `d72_verde_preliminare_*.txt`).
- **Suite complete** da copie di `1ead557` estratte con `git archive`: 36 suite e **993 prove** per versione (989 + 4), 0 rosse, su 3.13.18 e 3.9.25; `test_esegui_verifica` 154 prove (log `d72_suite_*.txt`).
- **Mutanti**, da una copia fissa di `1ead557`:
  - simulatore (`mutazioni_orb.py`, campagna intera): O60 riallineato alla costante; nuovi O67 (inizio della finestra alle 08:31) e O68 (fine alle 16:44). **68/68 uccisi** su 3.13.18 e 3.9.25 (log `d72_mutanti_orb_*.txt`);
  - percorso (`mutazioni_percorso.py`): EV86 e LG03 riallineati; EV85 ed EV88 rifatti perché vicini alle righe cambiate; nuovi EV97 (finestra non confrontata), EV98 (inizio non confrontato), EV99 (fine non confrontata), EV100 (versione delle regole tolta dal codice), LG73 (inizio dello spread alle 08:31 nel simulatore). Copia non mutata verde, **9/9 uccisi** su 3.13.18 e 3.9.25, 2 processi per interprete (log `d72_mutanti_percorso_*.txt`);
  - controllo di unicità di tutti i bersagli: «problemi: 0». Totale dei mutanti dei runner: 770 + 7 = 777.
- **Non fatto in questo passo:** il testo della scheda H-002 (righe 24–25, 61, 79–80, §3 delle regole versione 2). La proposta va al titolare prima di scriverla nella scheda.
- **Errori di Claude:**
  - i nuovi mutanti avevano all'inizio i numeri EV93–EV96, già usati da mutanti di #156 e #158. Visti con il controllo dei duplicati prima di ogni corsa; rinumerati EV97–EV100;
  - un comando con `rm -rf` su un percorso fatto di variabili è stato fermato dal controllo di sicurezza dell'ambiente prima di girare (nemmeno il commit nello stesso comando). Le cartelle non esistevano: rifatto senza `rm`.
- Log in `laboratorio/ricevute/2026-12-12-lotto-giro1/log/` (prefisso `d72_`); `SHA256SUMS` 96 righe, tutte OK.

## 2026-12-16 · v2.77 (CI di 538a2a7; I-03: verifiche senza dati; campagna del candidato avviata)

- **CI di `538a2a7`** (codice di `1ead557`, contratto versione 2) [CALCOLATO dai log dei lavori]: **verde su entrambi gli interpreti**, 36 suite e 993 prove per versione, nessuna rossa. 3.13.18 in 2010 s (lavoro 151573066190, `test_esegui_verifica` 154 prove in 1802,2 s); 3.9.25 in 1402 s (lavoro 151573066748, 1242,8 s). Su 3.13 il lavoro ha superato i 30 minuti del limite di prima (D-72).
- **I-03, verifiche senza dati** (nessun dato di mercato toccato; D-29, D-33):
  - **regole FTMO** lette sulle pagine ufficiali il 16/12 (notizie, pause di mercato, strategie ammesse): sintesi e conseguenze per I-03 nella scheda (`ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md`, aggiornamento del 16/12). Gli orari degli annunci USA sono da conoscenza generale, dichiarati come tali;
  - **CME 25-467** non verificato: il sito ha risposto 403 con un avviso di blocco per accesso automatico, vietato dai suoi termini d'uso. Nessun altro tentativo; resta il controllo del DGS (DGS-35);
  - **provenienza** registrata in `ipotesi/PROVENIENZA-IDEE.md` (riga I-03, retrospettiva, con il primo periodo visto per la famiglia F2: 13/11/2025–12/11/2026, E-001);
  - potenza citata nella scheda ricontrollata a mano (900 trade, σ = 1 R): 32% a +0,25 R, 85% a +0,30 R;
  - **decisioni aperte del titolare** elencate nella scheda: stato di I-03 (proposta del DGS «in osservazione»), scelte del §3 e del §5, seconda assegnazione cieca della famiglia.
- **Campagna completa dei mutanti sul candidato** avviata da una copia fissa di `538a2a7` (codice uguale a `1ead557`), sui due interpreti, in fasi sotto il limite di 2 ore dell'ambiente: 777 mutanti nel perimetro (misura 19, diagnosi 17, simulatore 68, verdetto 136, esecuzione 302, percorso 235). Esiti nella voce che chiude la campagna.

## 2026-12-16 · v2.78 (potenza al 50% o all'80% su due anni; campagna, fase 1 di 9)

- **Analisi «50% o 80% su due anni»**, chiesta dal titolare il 16/12 senza il DGS: `laboratorio/studi/risultati/potenza_50_80_due_anni.md` (commit `a29ae11`), con script, uscite e impronte. Nessun dato di mercato usato. Risultati [CALCOLATO, approssimazione normale]:
  - con le regole di oggi (1.000 sedute, D-37) la verifica arriva al 22–32% a +0,25 R, e la soglia del 50% (D-36) blocca le strategie con σ sopra circa 0,77 R;
  - in due anni una verifica dimensionata per l'80% supera quella per il 50% di 5–13 punti se il vantaggio vero è +0,25 R, e pareggia (da −4 a +1 punto) a +0,30 R;
  - con σ = 1,25 R l'80% non ci sta nella riserva dell'oro;
  - promozioni false 0,00% in tutti i disegni.

  La proposta di Claude è da decidere dal titolare.
- **Campagna dei mutanti:** finita la fase 1 di 9 (misura, diagnosi, simulatore, verdetto) su entrambi gli interpreti; avviata la fase 2 (esecuzione, prima metà). Esiti nella voce che chiude la campagna.
- **Errori di Claude:**
  - nella tabella mandata al titolare il 16/12 c'erano 384 trade per il 50% a +0,30 R invece di 385. Era un arrotondamento per difetto: con 384 la potenza è 49,985%;
  - la prima bozza della simulazione usava la finestra sbagliata (1.537 trade invece delle 1.000 sedute di D-37). L'errore è emerso prima di rispondere e la bozza non è mai stata mostrata;
  - il 16/12 un comando `cat >` senza heredoc è rimasto in attesa dell'input. Ho fermato l'attività in background con TaskStop, cancellato il file vuoto creato fuori dalla cartella di lavoro e riscritto lo script con lo strumento di scrittura;
  - il commit `a29ae11` porta il titolo v2.78 ma contiene solo la nota, senza questa voce. Lo script che la aggiungeva si è fermato su un controllo sbagliato: cercava un file senza «a capo» finale, ma l'a capo c'era, letto male nell'uscita di `cat -A`. I comandi dopo sono andati avanti perché non erano legati all'esito dello script. La voce entra con il commit successivo; da ora i comandi di commit si legano all'esito dei passi prima (`set -e`).

## 2026-12-16 · v2.79 (prova sul futuro su due anni: scadenza, letture e potenza)

- **Analisi chiesta dal titolare il 16/12** («com'è meglio agire sui dati del futuro e che soluzione adottare in termini di potenza»): `laboratorio/studi/risultati/prova_futuro_due_anni.md`, con script, uscite e impronte. Nessun dato di mercato. Risultati [CALCOLATO, approssimazione normale, σ = 1 R]:
  - **mercati effettivi necessari a +0,25 R:** con 12 mesi, 6,78 per il 50% (19 mercati a ρ = 0,1) e 13,84 per l'80% (impossibile a ρ = 0,1); con 24 mesi, 3,39 (5 mercati) e 6,92 (21 mercati);
  - **disegni a confronto, con 8 mercati effettivi, a +0,25 R:**
    - proposta di DGS-33 (12 mesi): 56,40%;
    - 24 mesi con una lettura: 85,36%;
    - 24 mesi con letture ogni 3 mesi (O'Brien-Fleming, c = 2,0734; futilità al 10% dal sesto mese): 83,79%, durata media 17,50 mesi; senza vantaggio ci si ferma a 6 mesi; promozioni false al confine 2,44% (2,45–2,53% senza futilità);
  - **due cicli di 12 mesi in fila:** 77,38% di promozioni a +0,25 R e 3,66% di false;
  - **oro da solo in 24 mesi:** si conferma solo un vantaggio da +0,29 R (50%) o +0,33 R (80%);
  - **candidate in parallelo con la quota divisa** (8 mercati effettivi, 10% di idee vere): la probabilità di almeno una promozione vera va dall'8,54% (1 candidata) al 45,05% (10).

  La proposta di Claude è da decidere dal titolare. Le frontiere vanno validate con il bootstrap prima dell'uso (D-69). Aggiunto un rimando nella bozza delle regole del 09/12.

## 2026-12-16 · v2.80 (come si valida sul futuro; inventario degli strumenti)

- **Domanda del titolare del 16/12:** come si lavora sui dati del futuro, come si valida una strategia e se sono già considerati tutti gli strumenti «psicometrici». Nota: `laboratorio/studi/risultati/come_si_valida_sul_futuro.md`, con script, uscite e impronte. Nessun dato di mercato. Risultati [CALCOLATO, σ = 1 R, 8 mercati effettivi]:
  - **tabellone d'esempio delle letture ogni 3 mesi:** promozione sopra +0,269 R a 12 mesi e sopra +0,234 R a 24; fermo sotto +0,114 R a 6 mesi e sotto +0,224 R a 21;
  - **decidere spesso con la soglia di una lettura sola** (z > 1,96), strategia al confine: 2,50% di promozioni false con una lettura, 8,83% ogni 3 mesi, 13,19% ogni mese, 19,06% ogni settimana, 25,42% ogni giorno. Calcolo esatto su griglia, confermato da due simulazioni di 40.000 percorsi con semi diversi;
  - **intervallo valido in ogni momento, guardato ogni giorno,** contro il tabellone ogni 3 mesi: false 0,80–0,86% contro 2,40–2,56%; a +0,25 R 61,6% contro 84,2%; a +0,30 R promozione a 6,8 mesi contro 10,1;
  - **proposta d5 di Claude in chat** (09/12): REGGE IN PARTE. Il guadagno di tempo c'è per i vantaggi grandi (33% a +0,30 R). Vicino alla soglia c'è una perdita di 22,6 punti di potenza, non «nessun guadagno».
- **Inventario degli strumenti, con i file.** «Psicometrici» non compariva prima; letto in due modi: strumenti statistici, oppure strumenti che misurano il giudizio umano.
  - **Già nel progetto:** il journal del Guardian (D-16, D-20, D-23) ha previsioni con Brier score per autore, diario delle decisioni con deroghe e motivo, stato di sonno ed emotivo (facoltativo).
  - **Già nel progetto anche lo Sharpe deflazionato (DSR)** di d4: `laboratorio/backtester/dsr.py`, usato in `laboratorio/esecuzione/criteri.py`.
  - **Mai valutati con un conto:** la parte nuova di d4 (false scoperte lungo il flusso e Holm), d5 (ora misurato), d6 e g1 di Claude in chat.
  - **Assenti dal repository:** pre-mortem e stima «cattura-ricattura» dei difetti residui.
- **Proposta di Claude** (da decidere dal titolare):
  - letture ogni 3 mesi come regola principale;
  - analisi cieca (g1) nelle regole della prova sul futuro;
  - previsioni del journal prima di ogni sigillo;
  - cattura-ricattura nel prossimo giro di revisione;
  - la parte nuova di d4 e d6 sul banco di taratura.

  Aggiunto un rimando nella bozza delle regole del 09/12.
- **Errori miei, presi prima della pubblicazione e mai mostrati:**
  - nella prima composizione della nota la prova a mano del mese 12 era arrotondata male (0,2689 invece di 0,2688);
  - la durata media di 17,50 mesi era descritta come tempo medio della promozione, ma è la durata media della prova su tutti gli esiti;
  - l'inventario indicava d4 come mai valutata per intero, ma lo Sharpe deflazionato è già nel codice (`laboratorio/backtester/dsr.py`, con vettori indipendenti di Gemini in G-20261113-02).

  Corretti prima del commit.

## 2026-12-16 · v2.81 (disegni sperimentali: tra i soggetti, entro i soggetti e altri)

- **Precisazione del titolare del 16/12** («intendo i disegno tra i soggetti etc.»): per «strumenti psicometrici» intendeva il disegno sperimentale. Nota: `laboratorio/studi/risultati/disegni_sperimentali.md`, con script, uscita e impronte. Nessun dato di mercato. Uscita identica su 3.13.18 e 3.9.25. Risultati [CALCOLATO, σ = 1 R]:
  - **dimensione dell'effetto:** contro il confine +0,20 R, a +0,25 R, d = 0,05, cioè un quarto di un effetto «piccolo» della psicologia. Servono 3.140 trade per l'80%, contro 197 soggetti per d = 0,2;
  - **entro contro tra i soggetti, per due varianti a 0,05 R di distanza:** 6.280 trade per variante con trade diversi, 628 coppie sugli stessi segnali a correlazione 0,9. Simulazione: 79,55% di potenza con l'analisi appaiata, 0,06% analizzando gli stessi dati come gruppi separati;
  - **demo contro simulazione, 100 trade:** lo scarto d'esecuzione minimo rilevabile scende da 0,280 R a 0,014–0,084 R con il confronto segnale per segnale. Con code grasse uno scarto di 0,05 R si scopre nel 71,12% dei casi, contro l'8,04%;
  - **covariata (ANCOVA):** per una strategia lunga o corta le covariate ovvie hanno correlazione +0,001 e +0,066, quindi non servono;
  - **scelta fra 9 varianti:** con attendibilità 0,29 la migliore vera è scelta nel 32,9% dei casi e il vantaggio visto è 3,5 volte quello vero.
- **Mappa:** già nel progetto sotto altri nomi la potenza, l'effetto del disegno a grappoli (mercati effettivi), i confronti appaiati fra metodi (pilota IA-02) e i valutatori in cieco. Il placebo con ingressi casuali è previsto (regola 6 del progetto generale) ma nessun codice lo esegue.
- **Proposta di Claude** (da decidere dal titolare):
  - aderenza dell'esecuzione in demo misurata segnale per segnale;
  - confronti appaiati per varianti e modifiche;
  - attendibilità a metà contro metà prima di scegliere fra varianti;
  - placebo sugli stessi giorni.
- **Errori miei, presi prima della pubblicazione:**
  - la prima composizione della nota dava l'assegnazione cieca come «usata», ma per I-03 non è ancora fatta;
  - dava il registro ordine-segnale come esistente, ma è deciso (D-66) e non ancora costruito.

  Corretti prima del commit.

## 2026-12-16 · v2.82 (ingresso dei collaboratori e delle loro IA; solo documenti)

- **Richiesta del titolare il 16/12:** far lavorare sul progetto un amico con la sua IA, insieme al titolare e alle sue sessioni.
- **Aggiunti:**
  - `AGENTS.md` nella radice: istruzioni per qualunque assistente di programmazione (ordine di lettura, regole che non si toccano, flusso con rami `collab/…` e richieste di unione verso il ramo vivo, coordinamento, che cosa può fare un collaboratore, glossario minimo);
  - `CLAUDE.md` nella radice: rimanda ad `AGENTS.md`, così Claude Code lo legge all'avvio;
  - `brain/collaborazione/COLLABORATORI.md`: guida per le persone, con il primo giorno, i lavori da cui partire, il controllo che la sessione Claude del titolare fa su ogni richiesta di unione e i passi del titolare su GitHub;
  - `.github/pull_request_template.md`: modello delle richieste di unione con i controlli delle regole.
- **Aggiornati:** `README.md` (rimando ai due file) e `brain/collaborazione/README.md` (riga della guida).
- **Controllo fatto prima dell'ingresso,** su tutti i 36 rami e su tutta la cronologia (747 commit, 2.571 oggetti), guardando nomi, dimensioni e schemi di testo, senza aprire dati di mercato:
  - nessun file di prezzi storici è mai stato versionato: `.gitignore` esclude `dati/reali/*.csv`, la cache e le partizioni, e nessun file del genere compare nella cronologia;
  - nessun segreto (chiavi, token, password, chiavi private) e nessun indirizzo di posta o numero di telefono;
  - i journal del conto demo sono esclusi da git (DA-16);
  - restano nel repository, ed erano già noti, i risultati derivati degli studi (per esempio `laboratorio/studi/risultati/ia02/limiti_fase*.json.gz`) e due documenti con i risultati di H-002 sui dati di sviluppo, segnalati in testa. `AGENTS.md` li indica a chi deve restare cieco.
- **Da sapere:** il 16/12 il repository risulta **pubblico** su GitHub, mentre D-19 lo voleva privato e DA-39 sconsigliava di renderlo pubblico. La scelta è del titolare.
- Nessun codice toccato.

## 2026-12-16 · v2.83 (struttura a sette cantieri: solo documenti)

- **Richiesta del titolare (16/12):** organizzare il progetto con una struttura logica, definita e verificata; carta bianca con tre limiti: **non toccare il codice, non guardare lo storico, non invalidare le regole**. Lavoro di Claude in una sessione di progetto, su un ramo a parte (`docs/struttura-cantieri`), da unire a `feat/esecutore-h002` con la revisione del titolare.
- **Che cosa cambia (solo Markdown; nessun file `.py`, `.yml`, `.json` o dato toccato; la CI ignora i Markdown):**
  - `README.md`: mappa dei sette cantieri (0 Ingresso, 1 Governo, 2 Formazione, 3 Ricerca, 4 Macchina, 5 Demo e Guardian, 6 Revisioni) più l'Archivio, con documenti vivi, cartelle e la tabella «dove nasce ogni file nuovo». Struttura logica: nessuna cartella spostata;
  - `governance/STATO-PROGETTO.md`: riscritta al 16/12 (prima ferma al 26/11, D-59);
  - `CONTINUITA.md`: ridotta alle regole fisse e ai vincoli; le sezioni di stato dall'11/11 all'08/12 sono copiate intatte in `archivio/CONTINUITA-FINO-AL-20261216.md`;
  - `PROMPT-RIPRESA.md`: mandava ancora a `l-Altro`, ramo `claude/vibrant-cannon-5uunho` (superato da D-19); ora `trading-brain-core`, ramo `feat/esecutore-h002`;
  - nuovo `ARCHIVIO.md`: documenti superati («superato da»), fotografie di lavoro e documenti vivi nonostante il nome;
  - `governance/STANDARD.md` §11: sei regole sull'ordine dei documenti;
  - nuova cartella `archivio/` con le copie integrali di `CONTINUITA.md` e `governance/STATO-PROGETTO.md` prima della riscrittura.
- **Scelte su delega** (in STATO-PROGETTO; nessuna D-nn cambiata, ratificabili come D-73): struttura come risposta a DA-05; un solo registro per conteggio, con verifiche sulla riserva e prove in demo come conteggi distinti; Formazione ferma fino al primo verdetto.
- **Verifiche** [CALCOLATO]: inventario dei 1.254 file di `brain/` al commit `1756c56`, ognuno con un cantiere e un ruolo, nessun doppione; 68 file Python e la CI citano percorsi di `brain/`, quindi niente spostamenti (STANDARD §11 punto 6); link Markdown relativi controllati prima e dopo; `TestAudit7Continuita` (che legge `CONTINUITA.md`) verde su questo ramo. Inventario e script fuori dal repository, nei file del progetto del titolare.
- **Non fatto:** nessuno spostamento di file (fase 2, dopo l'unione in `main`); nessun ramo cancellato; `DECISIONI.md` e `DECISIONI-APERTE.md` non toccati.

## 2026-12-16 · v2.84 (banco di prova sul futuro: progetto del giudice completo; messaggio 33 al DGS)

- **Richiesta del titolare (16/12):** «sei sicuro che basti la parte giudice? mi sembra riduttiva...», poi «si. metti tutto nel progetto. lavora in loop fino a quando il giudice è completo nella struttura e hai esplorato tutte le possibilità che lo porterebbero a fallire e quindi tutti i rimedi possibili». Limiti del titolare: niente codice, niente dati di mercato, nessuna regola invalidata.
- **Nuovo** `piano/BANCO-PROVA-FUTURO-PROPOSTA.md` (SHA-256 `ddafe4d9…5e5248c8`), PROPOSTA di Claude: dodici pezzi del giudice sul futuro (B1–B12), 52 modi di fallire con rimedio e stato (M-01…M-52), vie d'uscita al problema della potenza (V1–V7), ordine di costruzione e otto decisioni per il titolare. Dieci giri di revisione registrati nel §7, compreso il confronto con le note v2.79 e v2.80 dell'altra sessione, che concordano.
- **Risultato principale** [CALCOLATO, approssimazione normale]: con I-03 sul solo oro (18,9 trade al mese) il 50% di promozione a +0,25 R richiede circa 81 mesi; con il criterio d'ammissione di DGS-33 nessuna candidata del catalogo entra oggi nella prova confermativa sul futuro.
- **Nuovo** `collaborazione/da-claude/MESSAGGIO-33-DA-INCOLLARE.txt` (SHA-256 `1a947c8d…a3810eba`), sei domande al DGS. Il pacchetto contiene il documento, la bozza delle regole della prova sul futuro e le tre note del 16/12 (v2.78, v2.79 e v2.80), con il MANIFEST delle impronte. L'invio è a cura del titolare.
- **Solo Markdown e testo:** nessun file `.py`, `.yml`, `.json` o dato toccato. Nessuna decisione presa.
- **Correzione recepita:** nel documento a +0,30 R i trade sono 385, come corretto nella voce v2.78.

## 2026-12-16 · v2.85 (Regia: line-up, mappa delle scritture, coordinamento, schede di decisione)

- **Richiesta del titolare (16/12):** mandato della Regia e della Vetrina, salvato in `piano/MANDATO-REGIA-E-VETRINA.md`. Unita dal titolare il 17/12 (richiesta 4).
- **Nuovi:** `collaborazione/LINE-UP.md`, `COORDINAMENTO.md`, `PROMPT-AVVIO-RUOLI.md`, `SCHEDA-COMPETENZE.md`, `VALUTAZIONE-PROGETTO-COLLABORATORI.md`; `governance/SCHEDE-DECISIONE-REGIA.md` (SD-01…SD-11, PRO-01); `glossario/SIGLE.md`; `piano/MODELLO-PIANO-SERA.md` e il primo piano della sera.
- **Allineati:** `AGENTS.md`, `COLLABORATORI.md`, `CONTINUITA.md`, `PROMPT-RIPRESA.md`, `README.md` (corsia 7 Vetrina), modello delle richieste; `LOCK.md` e `PROTOCOLLO-OPERATIVO.md` §2–§4 superati (`ARCHIVIO.md`).
- **Registro:** copiate le voci delle richieste 1 e 2 (v2.83, v2.84) dopo la loro unione.
- **Decisioni del titolare del 16/12:** SD-01, SD-02, SD-05, SD-11 (schede segnate «decisa»; da ratificare come righe D-nn con SD-04).
- **Nuovo** `collaborazione/da-claude/MESSAGGIO-34-DA-INCOLLARE.txt`: parere del DGS sulle affermazioni di metodo della vetrina «candidata». Il pacchetto con le impronte lo consegna il titolare.
- **Stato:** `governance/STATO-PROGETTO.md` riscritto dalla Regia; primo piano della sera.
- Solo documenti; nessuna D-nn cambiata.

## 2026-12-16 · v2.86 (vetrina «candidata»: identità e nove materiali)

- Nuova cartella `vetrina/` (corsia 7), ingresso `vetrina/index.html`: identità «tavola d'impianto» (token, IBM Plex OFL 1.1, pagina d'uso), tavola dell'ecosistema, cammino di un'idea, sala macchine, dossier, sintesi, presentazione con note, indice per la verifica esterna, domande scomode. Unita dal titolare il 17/12 (richiesta 5).
- Un solo file di numeri (`dati/numeri.js`) con classe, fonte, data e commit; stati delle macchine in `dati/macchine.js`.
- Sette letture del risk manager, una del dirigente, una del nuovo membro e due revisioni a freddo; rilievi corretti, stato «candidata». Solo testi, HTML, CSS, SVG; nessun dato di mercato.
- Dopo l'unione: fonti della Regia nel ramo vivo, indice per la verifica esterna e sala macchine aggiornati (richiesta di riallineamento del 17/12).

## 2026-12-16 · v2.87 (piano B e piano C, versioni 1 e 2)

- Proposta della Regia, su richiesta e mandato del titolare: `piano/PIANO-B-E-PIANO-C.md` versione 2, con pre-mortem (`piano/PREMORTEM-20261216.md`), nove alternative, segnali SA-1…SA-9 e SP-1…SP-9, mosse senza rimpianti MS-1…MS-11. Unita dal titolare il 17/12 (richiesta 15).
- [CALCOLATO] Con le regole e le idee di oggi il piano A non arriva a un verdetto entro il 2027 (verifica sulla riserva 0,1–3%, futuro circa 0%). Piano B: 8 mercati a ρ = 0,1 danno 90,2% sulla riserva e 63,7% sul futuro a 24 mesi, condizionati a un vantaggio vero di +0,25 R.
- Schede SD-12…SD-17 e proposta PRO-02; messaggio 35 al DGS; sigle nuove in `glossario/SIGLE.md` §8.
- Revisione a freddo di un sotto-agente: conti rifatti e coincidenti; rilievi chiusi nel §17.
- Nessuna decisione presa.
