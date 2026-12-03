# Misura delle lacune sullo sviluppo · 02/12/2026 (D-62, DGS-26 Q1 strada c)

**Esecuzione:** dal titolare sul Mac, copia `tb-riconta` al commit `fd9186f`, codice d'uscita 0. Testo trascritto da Claude dalla foto del terminale (solo conteggi; il file `.json` resta sul Mac).

```
Misura delle lacune XAUUSD 2023-11-15 → 2026-11-12 (solo sviluppo, D-62)
sedute misurate: 754; feriali esclusi dal calendario (non misurati): 28; minuti attesi per lato: 395850
file mancanti/vuoti: BID 0/0, ASK 0/0
minuti BID: con scambi 395828, senza scambi 22, senza record 0
minuti ASK: con scambi 395828, senza scambi 22, senza record 0
regola R (lacuna = record mancante): dirette {'solo_BID': 0, 'solo_ASK': 0, 'entrambi': 0}, di cui prima delle 08:45 0; propagate 0; NON VALUTABILI 0 su 754 (0,0%); minuti mancanti per lato e seduta {'1': 0, '2-5': 0, '6-30': 0, '31+': 0}; dirette per anno {}
regola S (lacuna = minuto senza scambi): dirette {'solo_BID': 0, 'solo_ASK': 0, 'entrambi': 5}, di cui prima delle 08:45 1; propagate 20; NON VALUTABILI 25 su 754 (3,3%); minuti mancanti per lato e seduta {'1': 4, '2-5': 4, '6-30': 2, '31+': 0}; dirette per anno {'2023': 1, '2024': 1, '2025': 2, '2026': 1}
```

**Controlli aritmetici [CALCOLATO]:** 754 × 525 = 395.850; 395.828 + 22 = 395.850 per lato; fasce di S 4 + 4 + 2 = 10 = 5 sedute × 2 lati; 1 + 1 + 2 + 1 = 5 per anno; 5 + 20 = 25; 25/754 = 3,3%. Le 754 sedute coincidono con il denominatore già usato per la frequenza di H-002 (456/754).

**Lettura [DEDOTTO]:**
- sullo sviluppo i file hanno un record per ogni minuto della sessione: nessun buco vero;
- ~~i minuti senza scambi sono sempre sugli stessi minuti di BID e ASK (5 sedute, tutte «entrambi»): momenti reali senza scambi, che non nascondono tocchi;~~ **Correzione del 03/12 (DGS-27), errore di Claude:** «entrambi» è una categoria della **seduta**, non del minuto. I conteggi per lato non dicono se i minuti senza scambi di BID e ASK coincidono, quindi non dimostrano quante sedute scarta R+ (con minuti sfalsati potrebbero essere fino a 25, come S). Anche «non nascondono tocchi» non era dimostrato: un volume riportato zero non dice come si è mosso il prezzo. Il conteggio giusto viene dall'integrazione della misura (D-64 punto 3, `PROCEDURA-MISURA-LACUNE-SVILUPPO.md`);
- la frequenza sulla riserva resta [NON VERIFICATO].

**Decisione del titolare:** regola R+ (D-63).
