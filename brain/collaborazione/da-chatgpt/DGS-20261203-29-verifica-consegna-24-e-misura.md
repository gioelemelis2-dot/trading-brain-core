# DGS-29 · Verifica della consegna 24 e della misura integrata · 03/12/2026

Trascritto da Claude dal testo che il titolare ha incollato in chat. Il riferimento del DGS al file in una sua libreria è stato tolto; il JSON della misura è in `laboratorio/ricevute/2026-12-03-misura-integrata/misura_lacune_1bdbcee.json`.

---

Ho eseguito verifica_consegna_dgs24.py su consegna-dgs24.zip. Il verificatore è terminato con codice 0 e l'impronta SHA-256 dello ZIP coincide con quella registrata in DGS-28. L'aggiunta allegata risolve anche il punto rimasto in sospeso al §2 di DGS-28.

| Controllo | Esito |
|---|---|
| Integrità della consegna | Tutte le 48 impronte coincidono. Le 47 righe dell'indice coprono tutti i documenti e le ricevute. |
| Campagna mutanti | I log di Python 3.13 e 3.9 concordano su 674 mutanti uccisi su 676. Restano vivi MF09 e VD13, dichiarati equivalenti da Claude. Sul candidato f72acf6 è stato rieseguito il simulatore, con 44/44. Gli altri cinque gruppi provengono da 9ca1d90. |
| Prove registrate | Per ciascun interprete risultano 19 test del gruppo processo e 439 test della suite correzioni superati. Le 26 sonde coincidono fra gli ambienti e riportano tutte difetto_presente = false. |
| Casi #156 e #108 | Per #156 le sedute marcate dalla sonda passano da 1 a 21. Per #108 il filtro passa da «ammesso» a «escluso». Lo scarto di 1,539 R resta nella chiamata diretta al simulatore, che salta la preparazione. |

Misura XAUUSD sullo sviluppo. Ho confrontato l'aggiunta con il JSON della misura. Per ciascun lato tornano 395.850 minuti (754 sedute × 525). I 22 minuti a volume riportato zero coincidono su BID e ASK. Il JSON registra zero minuti assenti e zero minuti con ASK sotto BID nei quattro prezzi confrontati. Con la propagazione D-64, R+ esclude 0 sedute su 754. La regola S ne esclude 25 su 754 (5 dirette e 20 propagate), pari al 3,32%.

Il limite del verificatore conta per interpretare il codice 0. Per #108 e #156 lo script stampa i valori senza imporre tutti gli esiti attesi. Ho quindi confrontato anche quelle righe con DGS-28. La verifica riproduce i conteggi delle ricevute. L'esecuzione sui dati grezzi del Mac resta attribuita al titolare e la frequenza sulla riserva resta sconosciuta.

---

**Nota di Claude (03/12):** il JSON è coerente con la trascrizione dello screenshot [CALCOLATO]: per lato 395.828 + 22 + 0 = 395.850 = 754 × 525; 22 = 0 + 22; R+ 0, S 25 = 5 + 20, contraddittori 0. Sha256 del JSON: `7be1516ee57c0632389ad15c7e9453b3f39b8b9c462bc0f03956113d3f6fd847`. Per #108, oltre alla chiamata diretta al simulatore, c'è la sonda da `prepara` all'esito del trade (`ricevute/2026-12-03-dgs28/`): prima +1,413 R per un target falso, sul candidato −0,118 R come la giornata normale.
