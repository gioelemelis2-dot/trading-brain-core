# Verifica della fonte di I-03 sul testo originale · 09/12/2026 (notte) · Claude

**Fonte.** Baltussen G., Da Z., Lammers S., Martens M., *Hedging demand and market intraday momentum*, Journal of Financial Economics 142 (2021) 377–403, doi:10.1016/j.jfineco.2021.04.029.

**Copia letta.** È il PDF pubblico all'indirizzo citato dal DGS (`academicweb.nd.edu/~zda/intramom.pdf`), letto l'08/12 alle 23:28 UTC. Ha 27 pagine e i metadati riportano titolo, rivista e doi qui sopra. SHA-256 del file: `623ba82490acd01546f568cf582de5a9b45dfbd97731cd548cb119d7a0acec57`. Il PDF **non** è nel repository (diritti dell'editore): resta solo nella cartella temporanea della sessione. Testo estratto con `pdftotext -layout`.

**Esito.** Tutte le citazioni del DGS controllate qui (DGS-30 §3, DGS-31 §2, DGS-34 §1) **tornano**. Le voci sotto passano da [NON VERIFICATO da Claude] a [VERIFICATO da Claude sul testo].

| Voce | Pagina (rivista / PDF) | Che cosa dice il testo | Citata da |
|---|---|---|---|
| Campione | 377 / 1 | Oltre 60 future su azioni, obbligazioni, materie prime e valute, 1974–2020 | DGS-34 |
| Composizione | 381 / 5 | 17 future su indici azionari, 16 su titoli di Stato, 21 su materie prime (5 metalli, 4 energie, 12 «softs»), 8 su valute | DGS-34 |
| Filtri | 381 / 5 | Tolti i giorni non lavorativi, i giorni di chiusura anticipata («the exchange closed earlier») e i giorni con meno di 100 contratti | DGS-30 |
| Predittore | 381 / 5 | r_ROD = rendimento «of buying at previous day's close and selling 30 minutes before today's close» | DGS-30, DGS-34 |
| Orari dell'oro | 383 / 7 e 396 / 20 | GC (COMEX) 08:20–13:30; dati dal 05/01/1984 al 01/05/2020, 9.044 osservazioni | DGS-31 |
| Scala delle tabelle | 383 / 7 | «Adjusted R2 and slope coefficients are multiplied by 100» (didascalia della tabella 2) | DGS-31 |
| Regressione aggregata delle materie prime | 383 / 7 e 398 / 22 | β_ROD 1,21 (t 3,63) nella tabella 2; nella B3 «Total» 1,21, R² 0,15, R² fuori campione 0,07 | DGS-31 |
| Regressione dell'oro | 399 / 23 | GC: β_ROD 1,09 (t 2,95), R² aggiustato 0,25, R² fuori campione 0,08. **Rettifica del 12/12 (DGS-35, ricontrollata sulla p. 23):** la didascalia della B3 dice «Adjusted R2, R2OOS, and slope coefficients are multiplied by 100» e le colonne sono intestate «R2 (%)». Quindi la pendenza vale 0,0109, i due R² sono già percentuali (0,25% e 0,08%) e la t (2,95) non è moltiplicata. La dicitura di prima, «tutti ×100», era sbagliata perché comprendeva anche la t | DGS-30, DGS-31, DGS-35 |
| Tabella 6, regola η(r_ROD) | 387 / 11 | Portafogli 1/N per classe, «long position when … positive, and a short position otherwise». Rendimento annuo / deviazione / Sharpe / quota di successi: indici 6,86 / 3,96 / 1,73 / 0,55; titoli di Stato 2,16 / 1,33 / 1,62 / 0,55; materie prime 4,34 / 3,05 / 1,42 / 0,56; valute 0,85 / 0,98 / 0,87 / 0,53 | DGS-31, DGS-34 |
| Costi | 386 / 10 | «Note that we do not consider transaction costs.» Gli autori aggiungono che sul future S&P 500 lo Sharpe netto resta positivo con un costo pari a un tick | DGS-33, DGS-34 |

**Che cosa cambia per il progetto [DEDOTTO].**
1. **Nessuna rettifica alla scheda I-03.** Le scelte scritte su orari, segno zero, chiusure anticipate e tratto predittore poggiano ora su un testo verificato.
2. **L'errore di Claude registrato in v2.48 è confermato:** la fonte studia quattro classi, non solo le materie prime. Le cifre della tabella 6 sono di **portafogli** per classe, non del solo oro.
3. **Per l'oro la fonte dà solo la regressione,** senza rendimento per trade né Sharpe del solo oro. L'ipotesi «+0,25 R per trade» resta del progetto, non della fonte.
4. **Restano non verificati da Claude:** il documento CME 25-467 sulla finestra del settlement di GC (13:29–13:30 ET; DGS-35 lo ha ricontrollato alla p. 4, mentre il 12/12 il sito ha rifiutato lo scaricamento automatico a Claude); le pagine di Interactive Brokers, CME e IG Italia citate in DGS-34; gli studi di Heston, Korajczyk e Sadka e di Gao e altri.
