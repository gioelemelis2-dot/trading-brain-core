# Consuntivo della campagna completa dei mutanti · candidato `f72acf6` (codice di `9ca1d90`) · 03/12/2026

**Come:** copia fissa di `9ca1d90` (`git worktree`), Python 3.13.18 e 3.9.25, due processi per versione, rete bloccata. Prima della corsa i bersagli di tutti i 676 mutanti sono stati controllati: ogni sostituzione compare una sola volta e ogni file mutato compila, su entrambe le versioni. Per ogni corridore la copia non mutata (M00) passa la suite prima dei mutanti. Il simulatore è stato rifatto sulla copia fissa di `f72acf6`, dopo la prova aggiunta per O44.

**Trasferibilità** [CALCOLATO con `git diff --stat 9ca1d90 f72acf6 -- '*.py'`]: fra i file Python cambiano solo `tests/test_orb_londra.py` (+14) e la sonda `ricevute/2026-12-02-dgs27/sonda_estremi_108.py`. Il resto del diff sono documenti, registri e log di ricevute. Nessun file di codice, schema, dato sintetico o configurazione. `test_orb_londra` è nella suite del solo corridore del simulatore, che infatti è stato rifatto.

| Corridore | Mutanti | 3.13.18 | 3.9.25 | Vivi | Log |
|---|---|---|---|---|---|
| misura (contorno) | 19 | 19 uccisi | 19 uccisi | — | `campagna_9ca1d90_misura_lacune_*` |
| diagnosi (contorno) | 17 | 17 | 17 | — | `campagna_9ca1d90_diagnosi_manifesto_*` |
| simulatore su `9ca1d90` | 44 | 43 | 43 | **O44** (vedi sotto) | `campagna_9ca1d90_orb_*` |
| simulatore su `f72acf6` | 44 | **44** | **44** | — | `campagna_f72acf6_orb_*` |
| verdetto | 136 | 135 | 135 | VD13, equivalente dichiarato | `campagna_9ca1d90_verdetto_*` |
| esecuzione | 302 | 302 | 302 | — | `campagna_9ca1d90_esecuzione_*` |
| percorso | 158 | 157 | 157 | MF09, equivalente dichiarato | `campagna_9ca1d90_percorso_*` |
| **Totale sul candidato `f72acf6`** | **676** | **674 + 2 equivalenti** | **674 + 2 equivalenti** | 0 sopravvissuti | |

I mutanti nuovi e riallineati sono stati fatti girare anche in testa, a parte: percorso EV82, CR03, CR05, EV93–EV95 6/6; esecuzione N71, N72 2/2, su entrambe le versioni (`campagna_9ca1d90_mirati_*`).

**Tempi scaduti, mutanti non validi, errori:** 0 [CALCOLATO con `grep` su tutti i log]. Le sole righe trovate cercando «errore» sono nomi di mutanti uccisi (PI24, EV67).

**O44** («spread cercato da dopo le 08:30»): sopravvissuto su `9ca1d90` perché nessuna prova distingueva il minuto delle 08:30 da quello delle 08:31 (nei dati di prova lo spread è uguale in tutti i minuti). Aggiunta `test_spread_dello_storico_dal_minuto_delle_0830_compreso`, scritta **dopo** il codice (dichiarato). Con O44 applicato fallisce; sul codice giusto passa su 3.13 e 3.9. Su `f72acf6` il simulatore dà 44/44.

**Equivalenti dichiarati** (invariati, motivo nel nome del mutante):
- VD13: l'assegnazione `s, k = c` solleva comunque `ValueError`;
- MF09: lati e giorni sono già generati in ordine.
