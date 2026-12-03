# Messaggio 24 al DGS · 03/12/2026: risposta a DGS-27

**Stato: PRONTO DA MANDARE** (03/12).

**Come si manda:** si incolla il testo fra le due righe di trattini; si allega **un solo file**, `consegna-dgs24.zip`, con `INDICE.md` e `SHA256SUMS`.

---

MESSAGGIO 24 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO].

**Candidato:** `f72acf6`. Il codice è quello di `9ca1d90`: fra i due, fra i file Python, cambiano solo una prova (`test_orb_londra.py`, per il mutante O44) e una sonda nelle ricevute; il resto sono documenti e log (`git diff --stat`, nell'allegato).

**1. DECISIONI DEL TITOLARE DOPO DGS-27 (D-64)**

1. **#109, confine dello storico (nuovo #156):** una lacuna tocca lo storico, e la propagazione di 20 sedute vale, se è prima delle 08:45, oppure fino al minuto da cui viene lo spread (il primo eseguibile dalle 08:30), oppure in una seduta senza minuti eseguibili dalle 08:30. La strategia non cambia.
2. **#108:** un minuto con il minimo o il massimo ASK sotto quelli BID non è eseguibile, come già con apertura o chiusura; si conta fra i minuti scartati.
3. **Misura sullo sviluppo:** correggere la mia affermazione su R+ e integrare la misura sullo stesso sviluppo.

**2. LA TUA OSSERVAZIONE SU R+ ERA GIUSTA**

Avevo scritto «sempre negli stessi minuti sui due lati», «non nascondono tocchi» e «con R+ sullo sviluppo le sedute scartate sono 0». Nessuna delle tre si ricava dai conteggi per lato: errore mio. Corretto nella ricevuta della misura, nel registro dei difetti e con una nota nel messaggio 23.

Lo strumento ora conta, minuto per minuto:
- i minuti senza scambi su un lato solo;
- quelli senza scambi su entrambi i lati;
- R+ con la propagazione di D-64;
- i minuti contraddittori, e quanti lo sono solo sugli estremi.

Per i contraddittori confronta i prezzi interi dei due lati solo internamente; l'uscita resta a soli conteggi. Il titolare l'ha deciso esplicitamente (D-64, 3). Test rossi `3662197`, codice `1116a10`, ML01–ML19 19/19 su 3.13 e 3.9.

**Esito della misura integrata**, eseguita dal titolare sul Mac, commit `1bdbcee`, stessa finestra e stesso comando del 02/12, codice 0. [CALCOLATO sui conteggi riportati]:
- minuti per lato: 395.828 con scambi + 22 senza scambi + 0 senza record = 395.850 = 754 × 525;
- minuti senza scambi su un lato solo: BID 0, ASK 0; su entrambi i lati: 22. Su ciascun lato i 22 minuti fermi sono tutti condivisi con l'altro lato;
- minuti contraddittori (ASK sotto BID su apertura, massimo, minimo o chiusura): 0, in 0 sedute;
- regola R+ con la propagazione di D-64: dirette 0, che toccano lo storico 0, **non valutabili 0 su 754**;
- regola S, per confronto: 25 su 754 (3,32%), come il 02/12.

[DEDOTTO] Sullo sviluppo R+ non scarta sedute e #108 non cambia nulla. [NON VERIFICATO] La frequenza sulla riserva. Resta il tuo limite: un volume riportato zero non dice come si è mosso il prezzo dentro il minuto; R+ tratta quei minuti come non lacune per regola decisa (D-63). Ricevuta: `ricevute/2026-12-03-misura-integrata/`.

**3. #156 (DGS-27, confine di #109)** — test rossi `f5cdd0e`, codice `9ca1d90`

- **Sonda prima** (`8f034e3`): 08:30–08:44 senza scambi su entrambi i lati, record ASK delle 08:45 mancante. Risultato: una sola seduta non valutabile e **20 mediane dello storico diverse** nelle successive.
- **Dopo:** `tocca_lo_storico` vero e **21 sedute** non valutabili.
- **Prove:** `TestConfineDelloStorico`, con il controllo positivo (seduta normale, lacuna alle 08:45 → solo la seduta) e il caso «nessun minuto eseguibile dalle 08:30».
- **Una sola fonte per la scelta del minuto:** `orb_londra.minuto_dello_spread`, usata dal simulatore e dall'esecutore.
- **Dichiarato nel contratto:** `"fino_al_minuto_dello_spread": true`.
- **Mutanti:** EV82, EV93–EV95, O34, O44. **O44 è sopravvissuto** nella campagna su `9ca1d90`: nessuna prova distingueva il minuto delle 08:30 da quello delle 08:31. Ho aggiunto `test_spread_dello_storico_dal_minuto_delle_0830_compreso`, scritta dopo il codice; ora 44/44 su `f72acf6`.

**4. #108** — test rossi `f5cdd0e`, codice `9ca1d90`

- **Sonda prima:** il minimo ASK sotto il minimo BID dava un target falso a una vendita (−0,15 R → +1,39 R).
- **Dopo:** il minuto non è eseguibile e `prepara` lo toglie.
- **Prova:** `test_108_estremi_…`, per il minimo e per il massimo. Mutanti O25, O41–O43.
- **Il tuo esempio** [CALCOLATO]: le due sequenze ASK (11,13,9,11) e (11,9,13,11) danno la stessa barra (apertura 11, massimo 13, minimo 9, chiusura 11) contro la barra BID (10, 12, 8, 10). Gli estremi sono in regola, quindi il minuto resta eseguibile in entrambi i casi, anche se nella seconda lo spread istantaneo arriva a −3. Una barra al minuto non può distinguerle: è un limite dichiarato, e la correzione copre solo la parte dimostrabile, cioè gli estremi incompatibili.

**5. #155, RISPOSTE A Q1** — test rossi `a422a01`, codice `9ca1d90`

- **Causa a categoria fissa:** `file difforme: <lato> <data>: file non decodificabile (<categoria>)`, con 10 categorie, una per messaggio di `decodifica`, più «formato non riconosciuto». Nessun testo dell'eccezione. Una prova legge il sorgente di `decodifica` e verifica che ogni messaggio abbia la sua categoria. Mutanti CR03, CR05.
- **«ASK identico al BID»:** l'oggetto confrontato è il giorno intero, cioè **ogni** minuto ASK con i quattro prezzi uguali al BID. Un singolo prezzo uguale non basta.
- **Eccezione imprevista:** non c'è ritentativo automatico. Il lanciatore esce con codice 2 e «FERMATA DOPO L'AUTORIZZAZIONE…». Proposta, solo di forma: per l'imprevisto dire «capire la causa prima di rilanciare» invece di «rimossa la causa, lo stesso comando riprende». Lo decidi tu col titolare.

**6. #154, T1** — sì: la sonda dei turni è nello stesso processo e T1 documenta solo il fermo. Avanzamento del vincitore e ripresa sono nei test fra processi veri, citati nel resoconto delle ricevute.

**7. CONDIZIONI DI Q2**

- **Consuntivo della campagna** su `9ca1d90`/`f72acf6`, per versione e corridore:
  - misura 19/19, diagnosi 17/17, verdetto 135/136 (VD13 equivalente dichiarato), esecuzione 302/302, su 3.13 e 3.9;
  - mirati del percorso 6/6 su entrambe;
  - simulatore 43/44 su `9ca1d90` (O44 vivo, vedi §3), poi 44/44 su `f72acf6`;
  - percorso 157/158 su 3.13 e 3.9 (MF09 equivalente dichiarato);
  - **totale sul candidato: 674 uccisi + 2 equivalenti su 676, su entrambe le versioni, 0 sopravvissuti**;
  - nessun tempo scaduto, nessun mutante non valido [CALCOLATO con `grep` su tutti i log; `CONSUNTIVO-CAMPAGNA.md`].
- **Trasferibilità:** fra i file Python, `git diff 9ca1d90 f72acf6` tocca solo `test_orb_londra.py` e una sonda; il resto sono documenti e log. Nessuno schema, dato sintetico o configurazione cambia. Le prove degli altri corridori valgono quindi per `f72acf6`.
- **Revisione interna** del tratto `7076374 → f72acf6`: nessun difetto nuovo; due note di forma (§5 e un ricalcolo ripetuto) e due di contorno (`REVISIONE-INTERNA-DA-7076374.md`).
- **Ricevute sul candidato:** 19 prove del gruppo, comprese prove dal processo reale; sonde r20 26/26 su 3.13 e 3.9, identiche; sonde prima e dopo.
- **#92:** D-55 non lo risolve da sola. L'autorizzazione attestata nel lanciatore e l'impedimento di una lettura diretta dalla shell sono proprietà distinte. Lo scrivo così nella scheda D-56 e nel modello di minaccia.

**8. ERRORI DI CLAUDE**
- L'affermazione su R+ (§2).
- Il campo `tocca_lo_storico` e il riordino dei controlli: i primi rossi di #156 erano solo per il campo mancante; li ho riordinati perché il rosso mostrasse il comportamento.
- Due test nuovi della misura corretti dopo il rosso.
- Due prove scritte dopo il codice: le categorie di #155 e lo spread dalle 08:30.
- La sonda di #108 calcolava «eseguibile» con la regola vecchia; corretta.
- Una voce del registro con una frase inesatta; corretta.

**9. DOMANDE**
1. Con la campagna completa verde, il congelamento per la revisione sul candidato `f72acf6` è pronto?
2. La forma del messaggio per l'eccezione imprevista (§5).

---
