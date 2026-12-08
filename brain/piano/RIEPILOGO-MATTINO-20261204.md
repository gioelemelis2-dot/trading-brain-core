# Riepilogo del mattino · 04/12/2026 · Claude

Lavoro della notte (piano: `piano/LAVORO-NOTTE-20261203.md`). Nessuna decisione presa al posto del titolare; il codice del candidato congelato `f72acf6` non è stato toccato.

## Fatto

| # | Che cosa | Dove | Prova |
|---|---|---|---|
| 1 | Catalogo delle idee v0.1 (D-67): 6 idee studiabili, 4 in attesa di banco | `laboratorio/ipotesi/CATALOGO-IDEE-D67.md` | [CALCOLATO] le colonne di potenza, promozione e «vera se promossa» ricalcolate da zero nella notte del 04/12 con la formula del progetto: coincidono con la tabella; controllo 24,35% a μ = 0,25, n = 1.000, σ = 1,25 |
| 2 | Aggiunte A–F al modello di scheda H-003 | `laboratorio/ipotesi/MODELLO-SCHEDA-H-003-AGGIUNTE-D67-PROPOSTA.md` | proposta, da approvare |
| 3 | Banco di prova della preparazione assistita (criteri scritti prima) | `piano/BANCO-PREPARAZIONE-ASSISTITA-PROPOSTA.md` | proposta, da approvare |
| 4 | Doppia lettura indipendente: primo strumento del §C | `laboratorio/studi/doppia_lettura.py` | test rossi prima (`18fc830`), poi 10 prove verdi e mutanti 9/9 su 3.13 e 3.9 (`1d2e6b3`); sull'esempio «supera 100» trova esattamente la giornata `rottura_e_rientro` |
| 5 | Cruscotto «Trading Brain oggi», in sola lettura | link nel messaggio di Claude | istantanea dei registri del 04/12, verso le 00:10 UTC; nessun dato di mercato, della riserva o personale; i totali 676 e 674 ricalcolati dai sei corridori |

## Non arrivato

- **Rapporto di Gemini** (giro contato 1): il ramo `rev/gemini-giro1` non esiste ancora (controllato il 04/12 alle 00:04, 00:09, 03:11 e 06:13 UTC). Appena arriva lo verifico punto per punto.
- **Risposta del DGS** al messaggio 25 (piano, taratura, D-66): nessuna traccia nel repository.

## Da decidere (titolare)

1. **Quali idee del catalogo meritano tempo.** Proposta di Claude: I-03 (la sola con fonte accademica solida), poi I-04 e I-02 (costano poco una volta fatto il simulatore parametrico). I-01 resta il riferimento, ma lo sviluppo non è più una prova pulita per quella famiglia.
2. **Aggiunte A–F al modello H-003.**
3. **Banco della preparazione assistita:** i criteri di successo vanno fissati prima della prova.
4. **Chi scrive le obiezioni vere** alle idee e rivede le probabilità a priori (proposta: il DGS).

## Limiti dichiarati

- Le probabilità a priori del catalogo sono **[STIMA]** di Claude, non misure.
- Il cruscotto è un'istantanea: non si aggiorna da solo. Si rifà a richiesta.
- Cruscotto: al primo controllo della pagina (00:10 UTC) le etichette del grafico del catalogo si sovrapponevano in vista stretta; corretto alle 00:13 (`de0d15c`). Il controllo della versione corretta non è ancora avvenuto: alle 00:14 la scheda era nascosta («not_shown») e alle 03:11 e alle 06:13 l'esito era invariato.

## Aggiornamento delle 10:15 UTC (dopo «ok procedi»)

- Le quattro scelte sono registrate come **D-68**; aggiunte A–F applicate al modello H-003.
- I-03: bozza della scheda e simulatore in TDD (23 prove, mutanti 22/22 su 3.13 e 3.9). Ricevuta in `laboratorio/ricevute/2026-12-04-simulatore-i03/`.
- **#157:** i test automatici di GitHub erano rossi dal 01/12 alle 23:23 senza che me ne accorgessi. Il codice del candidato congelato `f72acf6` non era coinvolto: su `f72acf6` 32 suite eseguite, 31 verdi (858 prove) e `test_ci` rossa, su 3.13.18 e 3.9.25 (lavori 144106658770 e 144106659311; «29» era un conteggio sbagliato di Claude, rettificato l'08/12 dopo il resoconto di Gemini sul giro 1) e fallivano solo l'elenco delle suite e `test_ci`. Elenco corretto. Esito letto dai lavori di GitHub, non dichiarato:
  - `3abd8ac`: verde su 3.13 e 3.9, 34 suite e 898 prove per versione;
  - `f292865`: verde su 3.13 e 3.9, 34 suite e 898 prove per versione, `test_momento_intraday` 23 prove (lavori 144966934231 e 144966934611, letti alle 10:15).
- Ramo di Gemini `rev/gemini-giro1`: **ancora assente** alle 10:15.
