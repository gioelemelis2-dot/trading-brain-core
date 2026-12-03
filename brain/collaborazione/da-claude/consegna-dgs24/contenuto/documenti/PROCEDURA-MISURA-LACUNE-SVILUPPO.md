# Misura delle lacune sullo sviluppo (sul Mac del titolare) · 02/12/2026

**Perché.**
- D-62 fissa la regola di #109: una seduta di H-002 è valutabile solo se ogni minuto della sessione 08:00–16:45 di Londra c'è su BID **e** ASK.
- Prima di congelarla serve sapere quante sedute scarterebbe. Se fossero troppe, la verifica vera finirebbe «non decidibile» dopo aver consumato la riserva.
- Si misura **solo sullo sviluppo** (dal 15/11/2023), come autorizzato in D-62 e come indica DGS-26 (strada c). Il risultato descrive lo sviluppo; sulla riserva la frequenza resta sconosciuta.

**Che cosa legge e che cosa scrive.**
- Dei file legge solo l'orario e il volume di ogni minuto. I prezzi non si convertono e non si stampano.
- Rifiuta, prima di aprire qualunque file, ogni data prima del 15/11/2023: la riserva non si tocca.
- Scrive **solo conteggi**: nessuna data, tranne inizio e fine della finestra chiesta.
- Distingue i minuti **senza record** (buco vero) da quelli **senza scambi** (record con volume zero, prezzo fermo), e misura le due letture della regola: R (lacuna = record mancante) e S (lacuna = minuto senza scambi).

## Integrazione del 03/12 (D-64 punto 3)

**Perché.** DGS-27: dai conteggi per lato della prima misura non si ricava quante sedute scarta la regola R+, perché non dicono se i minuti fermi di BID e ASK sono gli stessi. Il titolare ha deciso di ripetere la misura **sullo stesso sviluppo e con lo stesso comando**, con lo strumento aggiornato.

**Che cosa aggiunge** (sempre solo conteggi):
- per ogni lato, i minuti **senza scambi su quel lato solo** mentre l'altro ha scambi (lacune per R+);
- i minuti **senza scambi su entrambi i lati** (non lacune per R+);
- la regola **R+** con la propagazione di D-64: anche le lacune fino al minuto da cui viene lo spread dello storico;
- i minuti **contraddittori** (ASK sotto il BID su apertura, massimo, minimo o chiusura), e quanti lo sono solo sugli estremi. Per questo confronta fra loro i prezzi interi dei due lati dello stesso minuto: i prezzi non si convertono e non si stampano.

**Come:** i passi 0 e 1 qui sotto, identici; i file di uscita si chiamano come prima, quindi prima rinomina quelli del 02/12 (`misura_lacune.txt` → `misura_lacune_0212.txt`, `misura_lacune.json` → `misura_lacune_0212.json`). Al passo 0 annota il commit stampato.

## 0. Codice aggiornato in una copia separata
```
git -C ~/Downloads/trading-brain-core fetch origin feat/esecutore-h002
git -C ~/Downloads/tb-riconta checkout --detach origin/feat/esecutore-h002
git -C ~/Downloads/tb-riconta log --oneline -1
```
Annotare il commit stampato.

## 1. Misura
```
cd ~/Downloads/tb-riconta
C=~/Downloads/trading-brain-core/brain/dati/reali/cache_dukascopy
python3 -s -B -m brain.laboratorio.studi.misura_lacune --cache $C --inizio 2023-11-15 --fine 2026-11-12 --json ~/Downloads/misura_lacune.json > ~/Downloads/misura_lacune.txt; echo "codice $?"
```

**Come leggere i codici:**
- **0:** misura fatta;
- **2:** argomenti o cartella sbagliati, oppure un file non leggibile (il messaggio dice quale lato e quale giorno).

Dura qualche minuto: legge circa 1.500 file.

## 2. Che cosa mandare
I due file `misura_lacune.txt` e `misura_lacune.json` e il commit annotato, a Claude. Claude li ricontrolla (solo conteggi) prima di girarli al DGS.

**Cosa NON si fa:**
- non si cambia la finestra per «vedere meglio» e non si ripete con altre date: la misura si fa una volta, così com'è scritta qui;
- non si esegue sulla riserva (lo strumento lo rifiuta comunque);
- non si corregge a mano nessun file della cache.
