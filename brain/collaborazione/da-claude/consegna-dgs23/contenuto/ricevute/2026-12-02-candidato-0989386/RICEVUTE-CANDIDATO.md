# Ricevute sul candidato `0989386` · 02/12/2026

**Come:** copia fissa del commit `0989386863b693f83093d120126d4d9b91abc98e` (`git worktree`), rete bloccata, Python 3.13.18 e 3.9.25. Il candidato della campagna dei mutanti è `8f034e3`: il **codice** è identico, perché `git diff 0989386 8f034e3 -- '*.py'` tocca solo `brain/laboratorio/tests/mutazioni_percorso.py` (il tempo massimo per mutante). Queste ricevute valgono quindi anche per `8f034e3`.

## 1. Prove dal processo vero (codici pubblici 0, 2, 3) — `log/processo_vero_py313.log`, `log/processo_vero_py39.log`

[CALCOLATO] 19 prove, tutte «ok», codice 0 su entrambe le versioni:
- **CLI:** argomenti non validi, valori vuoti, abbreviazione, doppia scheda, forme `=X`, ordine diverso confrontato con l'invocazione canonica;
- **P:** `test_positivo_completo_dal_lanciatore`;
- **Q:** `test_rifiutata_per_quota_dal_processo_codice_3`;
- **I:** `test_file_difforme_dal_processo_codice_3` (byte cambiati) e `test_155_file_non_decodificabile_dal_processo_codice_3` (byte del manifesto, file non decodificabile);
- **#154:** `test_esclusiva_occupata_dal_processo_codice_2`;
- **G:** `test_seduta_attesa_senza_dati_nel_catalogo_e_G`;
- **T dal `main`:** `test_155_fermo_dopo_l_autorizzazione_detto_dal_main`;
- **sigillo e lanciatore:** codice cambiato, codice non sigillato, sigillo incompleto, scheda senza contratto, lanciatore nel codice sigillato.

## 2. Sonde r20 di Gemini, invariate — `log/sonde_r20_py313.jsonl`, `log/sonde_r20_py39.jsonl`

[CALCOLATO] 26 righe per versione, `difetto_presente` falso in tutte, codice d'uscita 0 con `--esigi-zero-difetti`, stato osservato identico fra 3.13 e 3.9.

## 3. Sonde prima e dopo

| Sonda | Prima | Dopo, sul candidato |
|---|---|---|
| **#109 apertura** (30 minuti tolti 08:00–08:30 su un lato) | log su `2c9c574`: nessuna lacuna; BID (0, 0); ASK −1,08 R invece di +1,42 R | `log/apertura_109_dopo_py313.log`: BID e ASK «non decidibile», lacuna «record mancante» prima delle 08:45, coppia `None` |
| **#109 un minuto dopo l'ingresso** (10:00) | log su `2b0cad8`: −1,08 R invece di +1,42 R, nessuna lacuna | `log/dopo_ingresso_109_dopo_py313.log`: con tutti i minuti +1,42 R «promossa»; senza il minuto delle 10:00, su ASK o su BID, «non decidibile», lacuna dalle 08:45, coppia `None` |
| **#154 turni fissati** | `log/turni_154_prima_c895574_py313.log` (codice prima della correzione): T2, letture della finestra **2** (`['sviluppo', 'sviluppo', 'verifica', 'verifica']`), il primo cade con «esito già registrato» | `log/turni_154_dopo_py313.log`: il secondo è fermato con «verifica in corso in un altro processo»; T2: **una** lettura della finestra, un'apertura, un esito |
| **#155 minuto doppio** | log su `7c07b24`: `ErroreDati` dopo l'autorizzazione, nessun esito, eventi «prenotazione», «autorizzazione» | `log/sonda_minuto_doppio_dopo_py313.log`: BID e ASK «file difforme», «non decidibile», eventi «prenotazione», «autorizzazione», «esito», causa con lato e giorno |

**Note:**
- Le sonde di #109 sono sottoclassi di `TestLacuneNeiDati`: lanciate da sole eseguono anche le prove ereditate (29, tutte verdi).
- La sonda di #154 simula i turni **nello stesso processo**, con un intercettatore di `RV.autorizza`. Sul candidato l'esclusiva ferma il secondo lavoratore anche così. I turni fra **processi veri** sono nelle prove `test_esclusiva_*`.
- **Errore di Claude:** la sonda del minuto doppio cadeva sul candidato (`KeyError: 'coppie'`), perché il record dell'arresto I non ha le coppie. Ho corretto la sonda, non il codice, e l'ho rieseguita.
