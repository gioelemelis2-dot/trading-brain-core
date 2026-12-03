# Misura integrata delle lacune sullo sviluppo (D-64 punto 3) · 03/12/2026

**Chi e come:** eseguita dal titolare sul Mac, copia separata `tb-riconta` sul commit `1bdbcee`, che contiene lo strumento integrato di `1116a10`. Stesso comando e stessa finestra della misura del 02/12: `--inizio 2023-11-15 --fine 2026-11-12`, solo sviluppo. Uscita del processo: **codice 0**. I file del 02/12 sono stati messi da parte come `misura_lacune_0212.*`. Trascrizione da screenshot del titolare; la prima riga d'intestazione non è nello screenshot.

**Uscita trascritta (solo conteggi):**
```
sedute misurate: 754; feriali esclusi dal calendario (non misurati): 28; minuti attesi per lato: 395850
file mancanti/vuoti: BID 0/0, ASK 0/0
minuti BID: con scambi 395828, senza scambi 22, senza record 0
minuti ASK: con scambi 395828, senza scambi 22, senza record 0
minuti BID senza scambi su un lato solo (l'altro ha scambi): 0
minuti ASK senza scambi su un lato solo (l'altro ha scambi): 0
minuti senza scambi su entrambi i lati (non lacune per R+): 22
minuti contraddittori (ASK sotto BID): 0 in 0 sedute; di cui solo sugli estremi: 0
regola R (lacuna = record mancante): dirette {'solo_BID': 0, 'solo_ASK': 0, 'entrambi': 0}, di cui prima delle 08:45 0, che toccano lo storico 0; propagate 0; NON VALUTABILI 0 su 754 (0,0%); minuti mancanti per lato e seduta {'1': 0, '2-5': 0, '6-30': 0, '31+': 0}; dirette per anno {}
regola S (lacuna = minuto senza scambi): dirette {'solo_BID': 0, 'solo_ASK': 0, 'entrambi': 5}, di cui prima delle 08:45 1, che toccano lo storico 1; propagate 20; NON VALUTABILI 25 su 754 (3,3%); minuti mancanti per lato e seduta {'1': 4, '2-5': 4, '6-30': 2, '31+': 0}; dirette per anno {'2023': 1, '2024': 1, '2025': 2, '2026': 1}
regola R+ (D-63, propagazione di D-64): dirette {'solo_BID': 0, 'solo_ASK': 0, 'entrambi': 0}, di cui prima delle 08:45 0, che toccano lo storico 0; propagate 0; NON VALUTABILI 0 su 754 (0,0%); minuti mancanti per lato e seduta {'1': 0, '2-5': 0, '6-30': 0, '31+': 0}; dirette per anno {}
```

**Controlli [CALCOLATO]:**
- 754 × 525 = 395.850 = 395.828 + 22 minuti per lato;
- su ciascun lato, 22 minuti senza scambi = 0 su un lato solo + 22 su entrambi: **i minuti senza scambi di BID e ASK coincidono tutti**;
- 25 / 754 = 3,32% (S, uguale al 02/12);
- **R+: 0 sedute non valutabili su 754**; minuti contraddittori: 0.

**Lettura:**
- [CALCOLATO] Sullo sviluppo la regola R+ con la propagazione di D-64 non scarta nessuna seduta. Ora è misurato, non dedotto: corregge l'affermazione del 02/12, che non era ricavabile dai conteggi per lato (DGS-27).
- [CALCOLATO] Sullo sviluppo nessun minuto ha l'ASK sotto il BID su apertura, massimo, minimo o chiusura, quindi #108 non cambia nulla qui.
- [NON VERIFICATO] La frequenza sulla riserva.
- [DEDOTTO] «Volume riportato zero su entrambi i lati» non dice come si è mosso il prezzo dentro il minuto (DGS-27): R+ li tratta come non lacune per regola decisa (D-63).

**JSON della misura** (03/12, mandato dal titolare): `misura_lacune_1bdbcee.json`, sha256 `7be1516ee57c0632389ad15c7e9453b3f39b8b9c462bc0f03956113d3f6fd847`. Coerente con la trascrizione [CALCOLATO]. Verificato anche dal DGS (DGS-29).
