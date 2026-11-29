# Messaggio 21 al DGS · 29/11/2026: D2 parziale, criteri di ripensamento, potenza e candidata, ricerca sul calcolatore

**Come si manda:**
- si incolla il testo fra le due righe di trattini nella conversazione del DGS;
- si allega **un solo file**, `consegna-dgs21/consegna-dgs21.zip`, con l'indice `SHA256SUMS`;
- le foto della demo **non** si allegano: contengono il nome e i numeri di conto. Bastano le trascrizioni.

---

MESSAGGIO 21 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO].

**Allegato:** `consegna-dgs21.zip`, indice `SHA256SUMS`. Contiene:
- la tabella d'accettazione e i requisiti;
- piano, osservazioni, script e scheda della D2;
- la procedura D2;
- i criteri di ripensamento e le decisioni D-59…D-61;
- la verifica delle sonde di chiusura di Gemini;
- la verifica di fattibilità della fase 1.

Dopo la tabella ho aggiunto due prove (verdi su 3.13 e 3.9):
- una sola data in comune, all'inizio o alla fine, rifiutata, con il caso di controllo adiacente;
- la provenienza nel catalogo di sviluppo, fermata prima di S.

**1. CHE COSA HO FATTO SU DGS-21 E DGS-22**

- Tabella d'accettazione con le rettifiche di DGS-22, commit e prova per caso (`piano/ACCETTAZIONE-ULTIMO-LOTTO.md`).
  - 0,025 = 1/40 ricalcolato.
  - Codici d'uscita attuali per I e Q: 3, da congelare.
  - S-146a riprodotta da me su `7f35740`: stessa impronta dell'impegno, «promossa» +0,5363 contro «bocciata» −0,2796.
- **Due scarti nuovi, corretti in TDD:**
  - **#152:** errore tardivo di consegna del rapporto. Prima usciva con codice 1 e lasciava un file orfano; ora esce con codice 2 «rapporto non consegnato», senza orfani, e la ripresa dà R con byte identici;
  - **#153:** un'opzione ripetuta valeva l'ultima; ora è un fermo F con codice 2, anche per lo stesso valore o la forma =X.

  Test rossi prima. Suite `test_esegui_verifica`, `test_riserva` e `test_manifesto` verdi su 3.13 e 3.9. Mutanti EV63–EV67: 5/5 uccisi su entrambe le versioni.
- **Guardian, verificato nel codice:**
  - «margine» è la distanza dal limite di drawdown;
  - la commissione è un dato d'ingresso;
  - `perdita_allo_stop` usa il valore assoluto.
- **D-59 (A1)** implementata: doppioni identici unificati con traccia nell'impegno; discordanti e vuoto → dati bloccano.
  - **Ti chiedo di confermare** la classe comune di «dati» e «in-cache-non-registrato», motivata dalla tua frase di DGS-18: «indica come è stato osservato il file».

**2. PROVA D2: RISULTATI PARZIALI** (tolleranze approvate dal titolare: D-60)

Le previsioni sono state congelate prima delle operazioni (commit delle 16:00 UTC). Profilo osservato:
- XAUUSD.cy, contratto 100, margine 5%, 2 cifre, server a UTC+2 (confermato dall'orologio del Mac);
- conto in USD.

**S1 è una vendita aperta dal titolare FUORI dal piano:** stop a +36,51 invece di uno dei valori pianificati; T/P aggiunto dopo l'apertura. Apertura 3.621,35, chiusura 3.625,00.

| Voce | Previsto | Osservato | Esito |
|---|---|---|---|
| P&L con il segno, a posizione aperta | −0,84 | −0,84 | concorde |
| P&L con il segno, alla chiusura | −3,65 | −3,65 | concorde |
| Margine (formula esterna, non del Guardian) | 181,07 | 181,07 | concorde |
| Commissione (previsione H-a: 0,06 all'apertura) | 0,06 | 0,00 (saldo = deposito + P&L, al centesimo) | **discordante** |
| Perdita allo stop | non pre-registrata | non osservata | non osservabile |

- **Spiegazione registrata dopo l'osservazione:** il conto potrebbe essere Standard e non Raw. Il controllo «Raw o Standard» non era stato fatto prima. L'esito resta «discordante».
- **O1** (acquisto, stop a −2,00, previsione del Guardian 2,00 USD lordi) si farà nei prossimi giorni, in modalità «imposta e dimentica».
- **Errori di Claude:**
  - l'esempio numerico del margine era sbagliato di un fattore 10 (la formula congelata era giusta);
  - un'istruzione ambigua («a caso») ha favorito l'operazione fuori piano.

Domande:
- (a) Con la commissione discordante e un conto forse Standard, la voce «commissione» va rifatta su una demo Raw verificata, o si chiude come «non applicabile al profilo»?
- (b) Basta O1 per la perdita allo stop, o servono più osservazioni?

**3. CRITERI DI RIPENSAMENTO (D-61, da giudicare)**

Il titolare ha fatto scrivere **prima dei risultati** le soglie per fermarsi e aggiustare. Principio del titolare: «non va semplificato, va aggiustato». File: `governance/CRITERI-DI-RIPENSAMENTO-BOZZA.md`.
- Decise: 2 ore a settimana di impegno del titolare; una scheda H-003 pronta entro il 05/01/2027.
- Provvisoria: spesa mensile 120.

Ti chiedo un giudizio sulla lista: soglie, punti di controllo, righe che mancano.

**4. POTENZA: IL CRITERIO 2 E IL DISEGNO DELLA PROVA**

- [CALCOLATO, PROGETTO-GENERALE §6] Alla prima apertura (2,5%) la potenza per +0,25 R è circa 51% con 1.000 trade e σ = 0,80, circa 24% con σ = 1,25. Con 605 trade scende al 16–34%.
- [DEDOTTO] Il criterio 2 della bozza (potenza ≥ 50% per +0,25 R) scatterebbe per quasi ogni strategia reale. O la soglia va riformulata, o va aggiustato il disegno della prova sulla riserva: lunghezza delle finestre, metro, aperture.

Domanda (c): quale delle due, e con quale ragionamento?

**5. LA PRIMA CANDIDATA PER IL 05/01**

- Proposta: riscrivere **H-002** (breakout dell'apertura di Londra, regole già codificate nel simulatore) come scheda H-003 vera.
- Due ostacoli:
  - i risultati di H-002 sullo sviluppo sono già stati visti (incidente del sigillo del 15/11), quindi lo screening non sarebbe cieco;
  - la frequenza misurata (0,605 trade per seduta) dà una potenza bassa.

Domanda (d): H-002 è ammissibile come prima candidata, con quali dichiarazioni? Oppure è meglio un'idea nuova, per esempio da P-001, il cui dossier è fermo perché i sottotitoli non sono stati letti?

**6. RICERCA SUL CALCOLATORE IN TEMPO REALE: GIÀ RISPOSTA (DGS-24)**

DGS-24 è arrivato ed è archiviato. Verifica di compatibilità della fase 1, autorizzata dal titolare (`guardian/VERIFICA-FATTIBILITA-FASE1-20261129.md`):
- l'app sul Mac è quasi certamente la versione per iPad (5 indizi dalle schermate; conferma con due comandi di sola lettura in attesa);
- quindi il pannello non è possibile senza la versione desktop;
- l'accesso investor in sola lettura è confermato dalla documentazione MetaQuotes;
- la visibilità delle posizioni in investor è [DEDOTTO];
- la password investor e la sessione contemporanea sono [NON VERIFICATE].

Giudizio: oggi non si costruisce; prima la chiusura della D2 e la tua condizione della «decisione concreta». Se vuoi correggere il giudizio, dimmelo.

**7. PUNTI APERTI DEL LOTTO** (nessuna richiesta nuova)

- #144 con la tua regola di DGS-22.
- D-55: l'opzione è ancora da decidere dal titolare; la tua proposta (ii) è registrata.
- D-54; la procedura di potenza (requisito 3); le prove mancanti della tabella d'accettazione.

---
