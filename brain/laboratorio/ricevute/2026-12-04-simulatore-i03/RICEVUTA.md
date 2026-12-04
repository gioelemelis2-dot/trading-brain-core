# Ricevuta · simulatore di I-03 (momento intraday, variante base) · 04/12/2026 · D-68

**Che cosa:** `laboratorio/simulatori/momento_intraday.py`, dalla bozza `laboratorio/ipotesi/H-003-I03-MOMENTO-INTRADAY-BOZZA.md` (§3–§4). Solo dati inventati, nessuna rete, nessun dato vero toccato. Fuso e chiusura di riferimento sono parametri, perché la scelta è aperta; il risultato è in unità di prezzo, perché l'unità R senza stop non è decisa.

**TDD:**
- test rossi `3d98358` (20 prove, scritte dalla bozza prima del codice; un valore corretto prima di salvarli: il caso del punto medio, dove il primo numero dava −0,05 invece di −0,1);
- codice `8f17386`: 20/20 verdi su Python 3.13.18 e 3.9.25;
- 3 prove aggiunte **dopo** il codice (dichiarato, classe `TestAggiunteDopoIlCodice`), per mutanti che le prove precedenti non distinguevano: apertura invece di chiusura del minuto, minuto ripetuto, sedute per data locale invece che UTC.

**Mutanti** (`tests/mutazioni_momento_intraday.py`, copia fissa di `ab079f2` con `git worktree`, M00 verde prima dei mutanti; bersagli controllati: ognuno compare una volta e il file mutato compila):
- 3.13.18: **22/22 uccisi**; 3.9.25: **22/22 uccisi** (`log/`).
- **Errore di Claude:** la prima versione di MI22 (su `8f17386`) era equivalente per costruzione: assegnava una variabile che quel ramo non usa. È sopravvissuta su entrambe le versioni; riscritta in `ab079f2` (uscita inventata al prezzo d'ingresso con risultato zero) e uccisa.
- **Errore di Claude:** il codice `8f17386` è stato salvato dopo la sola suite di I-03, prima della suite completa del laboratorio (contro la contromisura del 02/12). Suite completa eseguita dopo: esito sotto.

**Suite completa del laboratorio** (tutti i `tests/test_*.py`, `-W error`, rete bloccata), su `ab079f2`:
- 3.13.18: 678 prove in 960 s, **1 fallimento**: `test_ci`, perché `test_doppia_lettura`, `test_misura_lacune` e `test_momento_intraday` non erano nell'elenco delle suite attese. Ha portato alla scoperta di #157 (test automatici su GitHub rossi dal 01/12). Elenco corretto; `test_ci` verde su 3.13 e 3.9;
- 3.9.25: corsa locale **fermata dal limite di tempo** prima della fine, quindi senza esito locale. L'esito su entrambe le versioni viene dai test automatici di GitHub sul commit con la correzione, `3abd8ac`: **verdi su 3.13 e 3.9**, 34 suite e 898 prove per versione, `test_momento_intraday` 23 prove (lavori 144956594313 e 144956594833).

**Che cosa non prova:** il simulatore non dice nulla sull'oro vero. Le scelte del §3 (chiusura di riferimento, tratto predittore), l'unità R, i costi, i casi d'oro e la doppia lettura della scheda restano da fare.
