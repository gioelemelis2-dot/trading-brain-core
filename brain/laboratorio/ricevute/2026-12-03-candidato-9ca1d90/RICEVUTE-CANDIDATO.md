# Ricevute sul candidato `9ca1d90` · 03/12/2026

**Come:** copia fissa del commit `9ca1d90d9da7c541e792f0148dba469137190d93` (`git worktree`), rete bloccata, Python 3.13.18 e 3.9.25. Il codice prima della correzione di #154 viene dalla copia fissa di `c895574`; quello prima di DGS-27 da `8f034e3` (ricevute in `2026-12-02-candidato-0989386/` e `2026-12-02-dgs27/`).

## 1. Prove dal processo vero e gruppo collegato — `log/processo_vero_py313.log`, `log/processo_vero_py39.log`

[CALCOLATO] 19 prove del gruppo, tutte «ok», su entrambe le versioni. Comprendono prove dal processo reale col lanciatore (CLI, P, Q, I con byte cambiati, I con file non decodificabile, esclusiva occupata), la prova G e la chiamata al `main` per T. Dicitura di DGS-27: «19 prove del gruppo, comprese prove dal processo reale».

## 2. Sonde r20 di Gemini, invariate — `log/sonde_r20_py313.jsonl`, `log/sonde_r20_py39.jsonl`

[CALCOLATO] 26 righe per versione, `difetto_presente` falso in tutte, codice 0 con `--esigi-zero-difetti`; contenuti JSON identici fra 3.13 e 3.9. Sono corse di Claude su sonde di Gemini, non una revisione di Gemini.

## 3. Sonde prima e dopo

| Sonda | Prima | Dopo, su `9ca1d90` |
|---|---|---|
| **#156** confine dello spread (08:30–08:44 fermi su entrambi i lati, record ASK delle 08:45 mancante) | su `8f034e3`: lacuna «dalle 08:45», 1 seduta non valutabile, **20 mediane dello storico diverse** | `log/sonda_confine_spread_109_dopo_py313.log`: `tocca_lo_storico` vero, **21 sedute non valutabili** (la seduta e le 20 successive); le mediane cambiano ancora, ma ora le sedute che ne dipendono sono escluse |
| **#108** minimo ASK sotto il minimo BID | su `8f034e3`: il minuto è eseguibile per il codice; una vendita prende un target falso (−0,15 R → +1,39 R) | `log/sonda_estremi_108_dopo_py313.log`: il minuto **non è eseguibile** per il codice, quindi `prepara` lo toglie dal giorno. La sonda chiama `simula` su minuti dati a mano: l'esito di `simula` resta uguale, e la correzione si prova in `prepara` (`test_108_estremi_ask_sotto_bid_minuto_non_eseguibile`) |
| **#155** minuto doppio | su `7c07b24`: `ErroreDati` senza esito | `log/sonda_minuto_doppio_dopo_py313.log`: «file difforme», «non decidibile», causa `file difforme: <lato> 2011-04-18: file non decodificabile (minuto ripetuto)`, solo categoria fissa |
| **#154** turni fissati | `log/turni_154_prima_c895574_py313.log`: T2, 2 letture della finestra | `log/turni_154_dopo_py313.log`: T2, 1 lettura, un'apertura, un esito; T1 si ferma con zero aperture (vedi nota) |
| **#109** apertura e un minuto dopo l'ingresso | log su `2c9c574` e `2b0cad8` | `log/apertura_109_dopo_py313.log`, `log/dopo_ingresso_109_dopo_py313.log`: «non decidibile», coppia `None`; dopo le 08:45 `tocca_lo_storico` falso (lo spread viene dalle 08:30) |

**Note:**
- **#154, T1** (DGS-27): la sonda simula i turni **nello stesso processo**. L'intercettatore fa partire il primo lavoratore dentro l'autorizzazione del secondo, che tiene già l'esclusiva: il primo si ferma e l'eccezione esce dal secondo, quindi zero aperture. Documenta il fermo nel banco simulato, non l'avanzamento del vincitore. Avanzamento del vincitore e ripresa dopo la morte durante la lettura sono provati da test distinti, fra processi veri: `test_esclusiva_il_secondo_parte_mentre_il_primo_legge`, `test_esclusiva_tenuta_da_un_altro_processo_poi_rilasciata_alla_sua_morte`, `test_ripresa_dopo_la_caduta_del_primo_durante_la_lettura`, `test_esclusiva_occupata_dal_processo_codice_2`.
- Le sonde di #109 sono sottoclassi di `TestLacuneNeiDati`: eseguono anche le 29 prove ereditate, tutte verdi.
- **Errore di Claude:** la prima versione della sonda di #108 calcolava «eseguibile per il codice» con la regola vecchia scritta nella sonda. Ora usa `orb_londra.quote_eseguibili` quando c'è.
