# Riconciliazione di #157 sul candidato `f72acf6` · 08/12/2026 · per DGS-30 §6

**Domanda del DGS (DGS-30 §6, «prova discriminante»):** `test_misura_lacune` è partita e ha concluso sul candidato, o mancava anche dall'esecuzione? Elencare le suite attese, trovate, avviate e concluse, su entrambi gli interpreti, con ricevuta attribuibile allo stesso SHA.

**Risposta [CALCOLATO dai log, con `riconcilia_suite.py`]:** è partita e ha concluso **verde, 17 prove**, su Python 3.13.18 e 3.9.25. L'unico scarto fra le suite trovate e quelle attese è proprio `test_misura_lacune`, assente da `suite_attese.txt`. Per questo il controllo dell'elenco la segna KO e `test_ci` fallisce. Nessuna suite attesa manca, nessuna suite trovata è rimasta non avviata.

## Fonti

| Log | Origine | SHA del codice | SHA-256 del file salvato |
|---|---|---|---|
| `log/github_f72acf6_lavoro144106658770_py313.log` | GitHub, lavoro 144106658770, corsa 47064134868, 03/12 08:10–08:32 UTC, Python 3.13.18 | `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85` | `5caa3501…beb39` |
| `log/github_f72acf6_lavoro144106659311_py39.log` | GitHub, lavoro 144106659311, stessa corsa, 03/12 08:10–08:23 UTC, Python 3.9.25 | idem | `2891c541…d0cab` |
| `log/locale_f72acf6_20261208_py313.log` | Riesecuzione di Claude l'08/12 in una copia fissa (`git worktree`, HEAD verificato), Python 3.13.18 | idem | `95f1c463…e470e` |
| `log/locale_f72acf6_20261208_py39.log` | idem, Python 3.9.25 | idem | `c7216875…5ba0` |

- **Redazione:** nei due log di GitHub il nome del proprietario del repository è sostituito con `<proprietario>`, 4 volte per file; nient'altro è cambiato. SHA-256 dei log originali, scaricati con `gh api …/actions/jobs/<id>/logs`: 3.13 `d17f5855…f0c0b`, 3.9 `0151c303…18368`. Si possono riscaricare con lo stesso comando finché GitHub li conserva.
- **Comando:**
  - su GitHub, dal workflow: `python -s -B .github/scripts/esegui_test.py`;
  - in locale, lo stesso comando con la rete bloccata (`HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9`).
- **Regole di scoperta** (da `esegui_test.py` del candidato):
  - `brain/**/test_*.py`, esclusi `brain/collaborazione/` e `brain/guardian/`;
  - più `brain/guardian (discover)`.

## Esito (`riconciliazione_output.txt`)

| | Attese | Trovate | Avviate e concluse | OK | KO | Prove nelle OK |
|---|---:|---:|---:|---:|---:|---:|
| GitHub 3.13.18 | 31 | 32 | 32 | 31 | 1 (`test_ci`) | 858 |
| GitHub 3.9.25 | 31 | 32 | 32 | 31 | 1 (`test_ci`) | 858 |
| Locale 08/12 3.13.18 | 31 | 32 | 32 | 31 | 1 (`test_ci`) | 858 |
| Locale 08/12 3.9.25 | 31 | 32 | 32 | 31 | 1 (`test_ci`) | 858 |

- **Causa di `test_ci`:** `AssertionError: Tuples differ: ([], ['brain.laboratorio.tests.test_misura_lacune']) != ([], [])`. È solo il confronto fra le suite trovate e l'elenco atteso.
- **Confronto fra GitHub (03/12) e locale (08/12):** nessuna suite con esito o numero di prove diverso, su nessuno dei due interpreti. Dimostra anche che i giorni di pausa del Mac del revisore non cambiano l'esito del candidato.

## Collegamenti chiesti dal DGS

- **Diff di `3abd8ac`** (04/12 09:37 UTC):
  - aggiunge 3 righe a `.github/scripts/suite_attese.txt` (`test_doppia_lettura`, `test_misura_lacune`, `test_momento_intraday`);
  - il resto sono documenti e ricevute (`git show --stat 3abd8ac`);
  - nessun file di codice o di test cambiato.
- **EV09, chiusura storica:**
  - il bersaglio EV09 di `test_mutanti_applicabili` si è rotto con `7f74954` (01/12 23:23, #154);
  - si è riallineato in `22d3c5b` (02/12 11:23: «EV09 (rotto da #154 senza essere visto)»);
  - da quel commit in poi `test_mutanti_applicabili` non compare più fra i falliti (`esiti_commit_per_commit.txt`).
- **Tabella commit per commit** (`esiti_commit_per_commit.txt`): esito del lavoro 3.13 per ogni commit da `7f74954` a `f72acf6`.

## Rettifiche di Claude emerse da questa riconciliazione

1. **«29 suite»** (messaggio 26, #157, riepilogo, v2.36): erano 32, di cui 31 verdi. Già rettificato in v2.37 (`2c21ebe`).
2. **«Gli altri fallimenti del periodo sono test rossi voluti»** (#157): falso per `ed4d0f8` e `22d3c5b`.
   - Su quei due commit `test_esegui_verifica` falliva per una regressione vera: `test_fuso_alterato_rifiutato_prima_di_ogni_lettura`, con il messaggio d'errore cambiato dal codice di #109.
   - È stata vista dalle prove locali e corretta in `928f155` (02/12 12:07, «suite 344 verdi su 3.13 e 3.9»).
   - Non tocca il candidato, che è posteriore e ha `test_esegui_verifica` verde (98 prove).

## Che cosa non prova

- Non dice se D-56 richieda i test di GitHub verdi sullo SHA congelato. Cercando «CI», «GitHub», «suite» e «test automatici» nel testo di D-56, di D-65 e di DGS-28 non ho trovato quella condizione. Il mandato del giro 1 chiede «suite complete» su Apple Python 3.9 sulla macchina del revisore. La classificazione spetta al DGS e al titolare.
- Non riguarda i mutanti: il lavoro «mutanti» di GitHub parte solo a mano (`workflow_dispatch`) e sul candidato risulta «skipped».
