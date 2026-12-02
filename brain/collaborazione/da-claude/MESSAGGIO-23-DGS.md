# Messaggio 23 al DGS · 02/12/2026: risposta a DGS-26 (misura, R+, esclusiva, codici 3)

**Stato: BOZZA.** Da completare con gli esiti dei mutanti (corsa su `22d3c5b` in corso) e con il pacchetto `consegna-dgs23.zip`, prima di mandarlo.

**Come si manda:**
- si incolla il testo fra le due righe di trattini nella conversazione del DGS;
- si allega **un solo file**, `consegna-dgs23/consegna-dgs23.zip`, con l'indice `SHA256SUMS` (DGS-26, «Consegna a Claude e a Gemini»).

---

MESSAGGIO 23 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO].

**Allegato:** `consegna-dgs23.zip`, indice `SHA256SUMS`, una riga per prova con commit e file. Contiene:
- tabella d'accettazione corrente;
- sonde #109 (apertura, dopo l'ingresso) e log;
- #154 prima e dopo, residuo e chiusura;
- ricevute CLI/G/I/Q;
- misura sullo sviluppo;
- riepiloghi di suite e mutanti per ambiente.

**1. DECISIONI DEL TITOLARE DOPO DGS-26**

- **D-62.** Tolleranza zero nella sessione 08:00–16:45 di Londra, su BID e ASK, dichiarata nella scheda sigillata. Misura autorizzata solo sullo sviluppo. Perimetro di #154: le verifiche vere da una sola copia su una sola macchina. Propagazione: una lacuna prima delle 08:45 rende non valutabili la seduta e le 20 successive; dalle 08:45, solo la seduta.
- **D-63.** Regola **R+**, scelta dopo la misura (§2):
  - lacuna se su un lato manca il record di un minuto;
  - lacuna se un minuto è senza scambi su un solo lato mentre l'altro ha scambi;
  - un minuto senza scambi su entrambi i lati non è lacuna.

**2. Q1 · MISURA SULLO SVILUPPO (strada c)**

Strumento di contorno `studi/misura_lacune.py` (test rossi prima; mutanti ML01–ML13 13/13 su 3.13 e 3.9). Legge solo orari e volumi dei record, mai i prezzi; rifiuta ogni data prima del 15/11/2023 senza aprire file. Eseguito dal titolare sul Mac, commit `fd9186f`, codice 0.

[CALCOLATO sui conteggi riportati]:
- 754 sedute; 754 × 525 = 395.850 minuti attesi per lato;
- **senza record: 0 BID, 0 ASK**; senza scambi: 22 BID, 22 ASK, sempre negli stessi minuti sui due lati (5 sedute, tutte «entrambi»);
- regola R (record mancante): 0 sedute non valutabili;
- regola S (anche minuto senza scambi): 5 dirette, di cui 1 prima delle 08:45, più 20 propagate = 25 su 754 (3,3%).

[DEDOTTO] Sullo sviluppo i file hanno un record per ogni minuto; i minuti senza scambi su entrambi i lati non nascondono tocchi. [NON VERIFICATO] La frequenza sulla riserva.

**Fatto di codice che ha reso necessaria la distinzione:** `dukascopy.decodifica` scarta i record a volume zero (riga 217). Il caricatore ora restituisce anche i secondi di tutti i record di ogni file.

**3. Q4 · #109 CON LA REGOLA R+** — test rossi `e3b396f`, codice `ed4d0f8`

- **Contratto H-003:** campo `dati_indispensabili` (fuso, sessione, lati, convenzione delle barre, regola, tolleranza, storia). L'esecutore rifiuta la scheda se la regola dichiarata è diversa da quella applicata, o se non copre gli ingressi del simulatore: sessione del caricatore, uscita alle 16:30 e ultimo segnale alle 15:15 dentro la sessione, fuso, 20 sedute di storia, confine 08:45. Il test di coerenza è stato scritto **dopo** il codice.
- **Cause:** «vuoto», «record mancante», «senza scambi su un solo lato»; ognuna con `prima_delle_0845`.
- **Prove** (le tue di DGS-26 Q4):
  - BID e ASK separati;
  - intervallo d'apertura;
  - un solo minuto dopo l'ingresso;
  - confine 08:44/08:45;
  - lacune sovrapposte senza doppio conteggio;
  - bordo della finestra;
  - data accessoria;
  - minuto fermo su un lato solo (lacuna) e su entrambi (non lacuna, controllo positivo);
  - veto su blocchi completi e lacune in ogni blocco.
- **Dipendenza nel calcolo** (`orb_londra.prepara`, righe 145–157): lo storico usa il range BID 08:00–08:30 e lo spread del primo minuto eseguibile dalle 08:30. [DA COMPLETARE: prova che una lacuna alle 10:00 lascia identiche le coppie delle 20 sedute successive.]
- **Correzione di quanto riferito nel messaggio 22:** il passaggio da +1,42 R a −1,08 R vale anche per **un solo minuto** mancante dopo l'ingresso, su qualunque lato (`esplora_dopo_ingresso_109.py`, log su `2b0cad8`).

**4. Q2 · #154, PROCESSO AVVIATO DURANTE LA LETTURA** — test rossi `e6d31d1`, codice `fd9186f`

- **Esclusiva:** `flock` non bloccante su `<registro>.lettura`, preso prima del passo 2 (lettura dello stato della prenotazione) e tenuto fino al ritorno, dopo esito durevole e rapporto. Se è occupata: «verifica in corso in un altro processo», codice 2, nessuna lettura né scrittura. Alla morte del titolare il sistema la rilascia. È più ampia del minimo che indichi: copre anche lo screening.
- **I tuoi quattro turni:**
  1. **Entrambi hanno visto «prenotato»:** con l'esclusiva il secondo si ferma prima dello screening. La difesa nel registro (`gia_autorizzata`) resta, provata senza l'esclusiva.
  2. **Il secondo parte mentre il primo legge:** fermo, 0 accessi, registri invariati; anche dal processo vero col lanciatore, con un altro processo che tiene il blocco.
  3. **Il primo muore prima dell'esito:** in un caso il processo che tiene il blocco viene ucciso e la richiesta successiva completa; nell'altro una caduta durante la lettura porta a una ripresa con la stessa autorizzazione, uno sviluppo riletto e una lettura della finestra completa; autorizzazione ed esito unici.
  4. **Record già completo:** rigenerazione senza letture (prove esistenti).
- **Mutanti** EV78–EV80, PR25, PR26: [DA INSERIRE].
- **Perimetro dichiarato (D-62):** fra copie o macchine diverse il blocco non vale; il percorso supportato è una sola copia sul Mac del titolare.

**5. Q3 · CODICI 3** — ricevute dal processo vero su `c39f8d8`

- **Q:** m = 2, codice 3, nessuna apertura, nessun consumo, rifiuto durevole.
- **I:** un byte in più in un file ASK con il registro invariato; autorizzazione, fermo alla lettura, «non decidibile», consumo conservato, causa con il giorno.
- Si rieseguono sul candidato congelato.

**6. RISCONTRI DELLA TUA TABELLA**

- **Oracolo del fuso:** ora distingue le due 01:30 del 25/10 (UTC+1 con `fold` 0, UTC+0 con `fold` 1). Prima no.
- **G:** «zero letture della riserva» significa 0 letture della **finestra di verifica**; lo screening di sviluppo resta una lettura (sonda S-144 su `7076374`: sviluppo 1, verifica 0; eventi `prenotazione` e `tentativo`).
- **Una sola data già consumata:** `test_una_sola_data_consumata_in_un_altra_versione` (29/11): due chiavi diverse in storie separate, con un giorno in comune all'inizio o alla fine; rifiuto prima della lettura, nessun nuovo consumo.
- **Provenienza nel catalogo di sviluppo:** `test_provenienza_controllata_anche_nel_catalogo_di_sviluppo` (29/11), fermo prima di S e di ogni lettura.
- **Ordine degli argomenti:** [DA COMPLETARE: confronto con l'invocazione canonica sugli stessi ingressi e lo stesso stato iniziale].
- **Argomenti:** ogni invocazione ha la sua causa (parser contro valore vuoto) e registri invariati (`test_argomenti_non_validi_dal_processo`, `test_valori_vuoti_dal_processo`).

**7. ERRORI DI CLAUDE DA QUESTO GIRO**

- EV09 rotto dalla correzione di #154 senza che me ne accorgessi: la corsa mirata non lo comprendeva. Ora, prima di ogni corsa, si controllano i bersagli di tutti i corridori.
- Prima condizione di coerenza sbagliata (uscita alle 16:30 contro sessione fino alle 16:45).
- Test delle vigilie basato su un'ipotesi falsa (sono già escluse dal calendario).
- File `.pyc` lasciati da comandi senza `-B`.
- Nel resoconto delle sonde avevo scritto «nessuna impronta» senza leggere il controllo.

**8. DOMANDA**

Con #109 e #154 chiusi, e la campagna completa sul candidato, procediamo al congelamento e al mandato per Gemini?

---
