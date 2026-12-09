# Riepilogo del mattino · 09/12/2026 · Claude

Lavoro della notte (piano: `piano/LAVORO-NOTTE-20261208.md`). Nessuna decisione presa al posto del titolare. Il codice del candidato congelato `f72acf6` non è stato toccato. Nessun dato reale letto, nessun ordine, nessuna rete nei test. Su richiesta del titolare («riparti ogni volta che il limite di utilizzo te lo permette») il lavoro ha avuto riprese automatiche alle 01:15, 02:45, 04:15 e 05:45 UTC: il piano era già finito alle 01:14, le riprese hanno fatto solo controlli.

## Fatto

| # | Che cosa | Dove | Prova |
|---|---|---|---|
| 1 | Messaggio 31 al DGS (correlazioni), pronto da inviare | `collaborazione/da-claude/MESSAGGIO-31-DA-INCOLLARE.txt` | il §1 ora dice che la fonte di I-03 è verificata (punto 2); calcolo delle coppie in `laboratorio/ipotesi/fattibilita/coppie_correlate.py` |
| 2 | **Fonte di I-03 verificata sul testo originale** | `laboratorio/ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md` | PDF pubblico, SHA-256 `623ba824…7a0acec57`, letto pagina per pagina. Tornano tutte le citazioni del DGS: tabella 6 p. 387, costi esclusi p. 386, predittore p. 381, orari di GC p. 383 e p. 396, regressione di GC p. 399. Il PDF resta fuori dal repository |
| 3 | Proposta di taratura v0.2 (integrazioni di DGS-29 bis) | `laboratorio/PROPOSTA-TARATURA-COMPLETA.md` | calcolo esatto in `laboratorio/taratura/taratura_binomiale.py`, uscita identica su 3.13 e 3.9; tornano le cifre del DGS (4,7604%, 6,8933%, 3,6014%) |
| 4 | Proposta di riconciliazione di E-001 con il registro delle prove | `laboratorio/studi/RICONCILIAZIONE-E001-PROPOSTA-20261209.md` | fatti con riga di codice; 6 tagli, solo 2 della famiglia di I-03 |
| 5 | Bozza delle regole della prova sul futuro (D-69 punto 2) | `piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md` | strumento `laboratorio/prova_futuro/disegno.py` in TDD: 18 test con riferimento indipendente trade per trade, mutanti 24/24 su 3.13 e 3.9 |

## Tre cose da sapere

1. **La regola di futilità a 6 mesi funziona solo insieme al criterio d'ammissione al 50%.** Sul disegno ammissibile (1.537 trade in 12 mesi) ferma subito tutte le candidate senza vantaggio e costa mezzo punto di promozione (da 50,01% a 49,51% a +0,25 R). Sulla frequenza di oggi di I-03 (227 trade in 12 mesi) ferma due candidate vere su tre (66,39%). [CALCOLATO]
2. **Con la futilità una candidata nulla finisce «fermata per futilità», quasi mai «bocciata».** Se il titolare vuole la bocciatura, serve una regola scritta. Oggi non c'è.
3. **Con 1.000 repliche, il controllo di eccesso della taratura vede un tasso vero del 3% solo una volta su quattro** (25,28%). Se un eccesso del 3% conta, lo scenario B ha bisogno di più repliche. [CALCOLATO]

## Errori e scostamenti di Claude nella notte (registrati in `governance/REGISTRO-MODIFICHE.md`, v2.49, v2.53 e v2.54)

- In chat avevo scritto «71% con 4 coppie»: supponeva coppie indipendenti. Con correlazione 0,1 fra coppie è 59,5%, con 0,2 è 51,0%. Corretto nel messaggio 31 (v2.49).
- Un test della bozza aspettava un valore sbagliato (0,999 invece di 0,977): corretta l'attesa, non il codice. Un mutante sopravviveva: aggiunto un test dell'integratore (v2.53).
- Lo script delle tabelle arrotondava al più vicino invece che per eccesso: 2.292 e 2.784 trade invece di 2.293 e 2.785. Corretto e ricontrollato con un calcolo indipendente (v2.53).
- Due impronte SHA-256 scritte male nel registro delle modifiche, corrette prima del commit.
- **Ordine cambiato rispetto a quanto detto in chat:** avevo scritto che il commit `840425a` sarebbe partito solo con la corsa completa dei test in locale verde. È partito prima, perché l'ambiente chiede di salvare il lavoro a fine turno. Dopo sono risultate verdi sia la corsa locale sia quella di GitHub (sezione «Test automatici su GitHub»): nessuna correzione è servita.

## Non arrivato

- **Rapporto di Gemini** sul Giro 1: il ramo `rev/gemini-giro1` non esiste ancora (controllato l'08/12 alle 23:27 e alle 23:41 UTC, il 09/12 alle 01:14, 02:45, 04:15 e 05:45 UTC).

## Test automatici su GitHub

Esito letto dai registri dei lavori di GitHub, non dichiarato. Il lavoro «mutanti» risulta saltato su ogni commit: in `.github/workflows/test.yml` (riga 41) parte solo con l'avvio a mano («Run workflow»).

| Commit | Che cosa | 3.13.18 | 3.9.25 |
|---|---|---|---|
| `8f5c2e1` | messaggio 31 e calcolo delle coppie | verde, 34 suite, 898 prove (lavoro 147902620759) | verde, 34 suite, 898 prove (lavoro 147902620091) |
| `b294f4b` | fonte di I-03 | verde, 34 suite, 898 prove (lavoro 147905583007) | verde, 34 suite, 898 prove (lavoro 147905583352) |
| `9e54a66` | taratura v0.2 | verde, 34 suite, 898 prove (lavoro 147906352781) | verde, 34 suite, 898 prove (lavoro 147906352187) |
| `2157d44` (contiene `840425a`) | regole della prova sul futuro (suite nuova) e bozza del riepilogo | verde, 35 suite, 916 prove, `test_disegno_prova_futuro` 18 prove (lavoro 147913433881) | verde, 35 suite, 916 prove, `test_disegno_prova_futuro` 18 prove (lavoro 147913433318) |

`840425a` e `2157d44` sono partiti con un solo invio: GitHub ha provato il commit in cima, `2157d44`, che differisce da `840425a` solo per il file del riepilogo (`git diff --stat`). Per questo `840425a` non ha verifiche proprie.

**Corsa completa in locale** sul contenuto di `840425a` (finita alle 00:13 UTC del 09/12): verde su 3.13.18 e 3.9.25, 35 suite e 916 prove per versione (898 di prima più le 18 della suite nuova).

`762d51f`, `6479d97`, `39285f5`, `a0e5ed2`, `c459f4e` e il commit finale di questo riepilogo contengono solo file `.md`: il flusso di GitHub non parte per loro, per scelta della configurazione.

## Da decidere (titolare)

1. **Inviare il messaggio 31** al DGS (previsto oggi).
2. **Proposta di DGS-33** (12 mesi, futilità a 6 mesi, ammissione al 50%) e le scelte [DA FISSARE] della bozza delle regole: data d'inizio, soglia di futilità (proposta 10%), minimo di trade, etichetta delle candidate nulle, ripartizione del budget d'errore (opzioni a, b, c).
3. **Taratura v0.2:** criteri [DA FISSARE] del §4 e congelamento, sentito il DGS.
4. **Riconciliazione di E-001:** punti 1–3, sentito il DGS.

Le tre proposte dei punti 2–4 possono andare al DGS in un unico messaggio dopo la sua risposta al 31: non lo preparo senza il via del titolare.

## Limiti dichiarati

- La bozza delle regole usa trade indipendenti e l'approssimazione normale. Prima dell'uso le regole vanno riprovate con il metro vero di D-31 (bootstrap a blocchi) su mercati sintetici, come nella taratura.
- Il documento CME 25-467 e le pagine di costo dei broker restano non verificati da Claude.
