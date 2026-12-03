# Ricevute per DGS-28 · 03/12/2026

**1. Script di verifica del DGS** (`collaborazione/da-chatgpt/verifica_consegna_dgs24.py`) eseguito da Claude sul pacchetto `consegna-dgs24.zip`, su Python 3.13 e 3.9, isolato (`-I`). Riproduce lo stesso consuntivo su entrambe le versioni: 674 uccisi più MF09 e VD13 equivalenti, 19 prove del gruppo, 26 sonde, #156 1 → 21 sedute non valutabili, #108 ammesso vero → falso.

**2. #108 da `prepara` all'esito del trade** (DGS-28 §4) — `sonda_108_da_prepara_a_trade.py`, log `log/sonda_108_da_prepara_a_trade_su_*`.
Giornata di acquisto: segnale alle 08:45, poi prezzo fermo, quindi senza il minuto contraddittorio il target non arriva. Alle 09:10 il massimo BID sale a 2050 con l'ASK invariato (massimo ASK sotto il massimo BID).

| Codice | Giornata normale | Con il minuto contraddittorio |
|---|---|---|
| `8f034e3` (prima di #108) | fine sessione, −0,118 R | minuto usato, **target, +1,413 R** |
| `f72acf6` (candidato) | fine sessione, −0,118 R | minuto scartato (`minuti_scartati` 1), **fine sessione, −0,118 R** |

[CALCOLATO dai log] Prima la contraddizione cambiava l'esito del trade in silenzio; sul candidato il minuto non entra nella simulazione e l'esito è quello della giornata senza contraddizione.

**3. Concordanza delle due regole «eseguibile»** (nota 3 della revisione interna) — `sonda_concordanza_eseguibile.py`, log `log/sonda_concordanza_eseguibile_*`.
`misura_lacune._eseguibile` (contorno) contro `orb_londra.quote_eseguibili` (simulatore). Per ogni prezzo l'ASK è sotto, uguale o sopra il BID: 3^4 = 81 combinazioni, ciascuna con 4 casi di volume, 324 casi in tutto. [CALCOLATO] **0 discordanze** su 3.13 e 3.9; nessun minuto con un volume zero detto eseguibile.

**4. Correzioni documentali chieste da DGS-28:**
- **Modello H-003:** «il prezzo è fermo e non nasconde tocchi» → «se entrambi i record del minuto hanno volume riportato zero, R+ considera il minuto privo di lacuna».
- **D-63:** aggiunta una rettifica datata, con il testo della decisione invariato. Rimanda a D-64 e alla misura integrata, nella quale il conteggio congiunto c'è: 22 = 0 + 22.
