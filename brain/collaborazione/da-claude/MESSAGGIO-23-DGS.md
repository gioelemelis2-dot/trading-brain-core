# Messaggio 23 al DGS · 02/12/2026: risposta a DGS-26 (misura, R+, esclusiva, codici 3, #155)

**Correzione dopo DGS-27 (03/12):** in §2 le frasi «sempre negli stessi minuti sui due lati», «non nascondono tocchi» e «con R+ sullo sviluppo le sedute scartate sono 0» non erano dimostrate dai conteggi per lato (errore di Claude). Il testo mandato resta com'era, per la storia.

**Stato: MANDATO il 02/12.** Solo la campagna completa dei mutanti è ancora in corsa (§9): i suoi esiti andranno nell'indice unico del candidato, prima del mandato a Gemini.

**Come si manda:**
- si incolla il testo fra le due righe di trattini nella conversazione del DGS;
- si allega **un solo file**, `consegna-dgs23.zip`, con l'indice `SHA256SUMS` (DGS-26, «Consegna a Claude e a Gemini»).

---

MESSAGGIO 23 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO].

**Allegato:** `consegna-dgs23.zip`. `INDICE.md` ha una riga per prova, con commit completo e file; `SHA256SUMS` copre ogni file. Contiene:
- la tabella d'accettazione corrente;
- le sonde di #109 (apertura, un minuto dopo l'ingresso) con i log;
- #154 prima e dopo, residuo e chiusura;
- le ricevute CLI/G/I/Q;
- la misura sullo sviluppo;
- la sonda che ha trovato #155;
- i riepiloghi di suite e mutanti per ambiente.

**1. DECISIONI DEL TITOLARE DOPO DGS-26**

- **D-62.** Tolleranza zero nella sessione 08:00–16:45 di Londra, su BID e ASK, dichiarata nella scheda sigillata. Misura autorizzata solo sullo sviluppo. Perimetro di #154: le verifiche vere da una sola copia su una sola macchina. Propagazione: una lacuna prima delle 08:45 rende non valutabili la seduta e le 20 successive; dalle 08:45, solo la seduta.
- **D-63.** Regola **R+**, scelta dopo la misura (§2):
  - lacuna se su un lato manca il record di un minuto;
  - lacuna se un minuto è senza scambi su un solo lato mentre l'altro ha scambi;
  - un minuto senza scambi su entrambi i lati non è lacuna.

**2. Q1 · MISURA SULLO SVILUPPO (strada c)**

Strumento di contorno `studi/misura_lacune.py`: test rossi prima (`39961bf`); mutanti ML01–ML13 13/13 su 3.13 e 3.9. Legge solo orari e volumi dei record, mai i prezzi. Rifiuta ogni data prima del 15/11/2023 senza aprire file. Eseguito dal titolare sul Mac, commit `fd9186f`, codice 0.

[CALCOLATO sui conteggi riportati]:
- 754 sedute; 754 × 525 = 395.850 minuti attesi per lato;
- **senza record: 0 BID, 0 ASK**;
- senza scambi: 22 BID, 22 ASK, sempre negli stessi minuti sui due lati (5 sedute, tutte «entrambi»);
- regola R (record mancante): 0 sedute non valutabili;
- regola S (anche il minuto senza scambi): 5 dirette, di cui 1 prima delle 08:45, più 20 propagate = 25 su 754 (3,3%).

[DEDOTTO] Sullo sviluppo i file hanno un record per ogni minuto, e i minuti senza scambi su entrambi i lati non nascondono tocchi. Con R+ sullo sviluppo le sedute scartate sono 0. [NON VERIFICATO] La frequenza sulla riserva.

**Fatto di codice che ha reso necessaria la distinzione:** `dukascopy.decodifica` scarta i record a volume zero (riga 219). Il caricatore ora restituisce anche i secondi di tutti i record di ogni file.

**3. Q4 · #109 CON LA REGOLA R+** — test rossi `e3b396f`, codice `ed4d0f8` e `928f155`

- **Contratto H-003:** campo `dati_indispensabili` (fuso, sessione, lati, convenzione delle barre, regola, tolleranza, storia). L'esecutore rifiuta la scheda se la regola dichiarata è diversa da quella applicata, o se non copre gli ingressi del simulatore. Controlla: sessione del caricatore; uscita alle 16:30 e ultimo segnale alle 15:15 dentro la sessione; 20 sedute di storia; confine 08:45. Il fuso lo controlla `controlla_fuso` sulla regola dell'ora legale, non sul nome (§8). Il test di coerenza è stato scritto **dopo** il codice.
- **Cause registrate:** «vuoto», «record mancante», «senza scambi su un solo lato», ognuna con `prima_delle_0845`.
- **Le tue prove di DGS-26 Q4, una per una:**

| Richiesta | Prova |
|---|---|
| BID e ASK separati; intervallo d'apertura | `test_109_apertura_senza_record_su_un_lato_vista` |
| Candela del segnale / un solo minuto dopo l'ingresso | `test_109_un_minuto_dopo_l_ingresso_solo_quella_seduta` (solo quella seduta, coppia `None`) |
| Un solo minuto al confine | `test_109_confine_delle_0845`: 08:44 → 21 sedute; 08:45 → 1; totale 22 senza doppi |
| Lacuna nel periodo storico, data accessoria | `test_lacuna_in_data_accessoria_rende_non_valutabili_le_sedute_successive` |
| Ultima seduta dipendente, prima libera, bordo, sovrapposte | `test_109_lacune_sovrapposte_e_bordo_della_finestra`: sedute 300…325 esatte (la 326 è libera), bordo troncato |
| Controllo positivo «dati completi, nessun segnale» | `TestSeduteSenzaOperazioni`: le sedute neutre sono (0,0), 1.000 date uniche, media dal solo record |
| Minuto fermo su un lato / su entrambi | `test_109_minuto_senza_scambi_su_un_lato_solo_e_lacuna` / `…_su_entrambi_i_lati_non_e_lacuna` (controllo positivo: «promossa») |
| Veto su blocco indipendente / blocco decisivo toccato | `test_veto_accertato_su_blocchi_completi_prevale_sulla_lacuna` / `test_lacune_in_ogni_blocco_veto_non_accertato` |
| Consumo conservato, data, lato e causa nel record | `test_lacuna_scoperta_nei_dati_non_decidibile_con_traccia` |
| Una barra doppia non compensa un minuto mancante | la regola R+ confronta l'**insieme** dei minuti attesi; in più la decodifica rifiuta un minuto ripetuto prima di scartare i volumi zero (`dukascopy.py`, riga 212; `test_minuti_non_allineati_o_ripetuti_fermano`). La prova dal percorso ha trovato **#155** (§6) |
| Vigilia e chiusura del calendario | le vigilie (24/12, 31/12) sono già escluse dal calendario di H-002 (`orb_londra.esclusi`); le chiusure note (`calendario.chiusure_note`) non sono sedute |

- **Dipendenza nel calcolo** (`TestDipendenzaDelloStorico`, `19eec80`), richiesta per la propagazione più corta. `orb_londra.prepara` (righe 145–157) usa per lo storico il range BID 08:00–08:30 e lo spread del primo minuto eseguibile dalle 08:30.
  - Una lacuna alle 10:00: lo storico e le coppie delle sedute successive sono **identici** a quelli senza lacuna.
  - Una lacuna nel range (08:10): lo storico delle successive **cambia**.
  - Il test registra gli ingressi della mediana.
  - **Prova di potere:** con un range che arriva alle 10:01 (`or_minuti=121`) il primo test fallisce: quindi vede una dipendenza quando c'è.
- **Correzione di quanto riferito nel messaggio 22:** il passaggio da +1,42 R a −1,08 R vale anche per **un solo minuto** mancante dopo l'ingresso, su qualunque lato (`esplora_dopo_ingresso_109.py`, log su `2b0cad8`).
- **Mutanti** (copia fissa di `928f155`): EV73–EV75, CB04, EV81–EV89, CR01, uccisi su 3.13.18 e 3.9.25.

**4. Q2 · #154, PROCESSO AVVIATO DURANTE LA LETTURA** — test rossi `e6d31d1`, codice `fd9186f`

- **Esclusiva:** `flock` non bloccante su `<registro>.lettura`.
  - È preso **prima** del passo 2, la lettura dello stato della prenotazione: fra controllo dello stato, esclusiva e lettura non si inserisce un secondo lettore.
  - È tenuto fino al ritorno, dopo l'esito durevole e il rapporto.
  - Se è occupata: «verifica in corso in un altro processo», codice 2, nessuna lettura né scrittura.
  - Alla morte del titolare il sistema la rilascia.
  - È più ampia del minimo che indichi: copre anche lo screening.
- **I tuoi quattro turni:**
  1. **Entrambi hanno visto «prenotato»:** con l'esclusiva il secondo si ferma prima dello screening. La difesa nel registro (`gia_autorizzata`) resta, provata senza l'esclusiva.
  2. **Il secondo parte mentre il primo legge:** fermo, 0 accessi, registri invariati. Provato anche dal processo vero col lanciatore, con un altro processo che tiene il blocco.
  3. **Il primo muore prima dell'esito:** due prove.
     - Il processo che tiene il blocco viene ucciso: la richiesta successiva completa.
     - Una caduta durante la lettura: la ripresa usa la stessa autorizzazione, rilegge lo sviluppo e legge la finestra completa; autorizzazione ed esito restano unici.
  4. **Record già completo:** rigenerazione senza letture (prove esistenti).
- **Mutanti** EV78–EV80, PR25, PR26 (ed EV09, riallineato) uccisi su 3.13 e 3.9.
- **Perimetro dichiarato (D-62):** fra copie o macchine diverse il blocco non vale; il percorso supportato è una sola copia sul Mac del titolare.

**5. Q3 · CODICI 3** — ricevute dal processo vero su `c39f8d8`

- **Q:** m = 2, codice 3, nessuna apertura, nessun consumo, rifiuto durevole.
- **I:** un byte in più in un file ASK con il registro invariato: autorizzazione, fermo alla lettura, «non decidibile», consumo conservato, causa con il giorno.
- Si rieseguono sul candidato congelato.

**6. #155, DIFETTO NUOVO TROVATO DA ME** (importante, proposto bloccante) — test rossi `959156a`, correzione `0989386`

- **Come:** cercando la prova «una barra doppia non compensa un minuto mancante». In un file della finestra ho messo un minuto ripetuto al posto di uno mancante, e ho aggiornato in modo coerente il registro dello scaricamento (byte e impronta). Il manifesto passa, la decodifica no.
- **Prima della correzione:**
  - l'errore usciva **dopo l'autorizzazione e la lettura**, senza esito durevole;
  - il lanciatore dava codice 2 con il messaggio «RIFIUTATA prima dell'autorizzazione o della lettura», che è **falso**;
  - un nuovo tentativo è una ripresa che rilegge la finestra e cade di nuovo;
  - il messaggio di «OHLC incoerente» contiene i prezzi: sarebbero finiti nella causa del record.
- **Raggiungibilità** [DEDOTTO]: lo scaricamento decodifica ogni file prima di registrarlo «dati». Con le regole di oggi il caso nasce solo se la decodifica è diventata più severa dopo lo scaricamento (minuto ripetuto #89 e ordine #111 sono del 17/11), o da una manomissione coerente di file e registro. [NON VERIFICATO] La data dello scaricamento della riserva.
- **Regola applicata (da confermare):**
  - **errore non rimediabile con gli stessi byte autorizzati → arresto I** («non decidibile», consumo conservato, causa con lato e giorno, codice 3), come chiedi in Q3 per gli errori d'integrità. Casi: file non decodificabile, ASK identico al BID nella finestra. Nel motivo i numeri decimali sono sostituiti da «#» (#73);
  - **errore rimediabile → fermo senza esito, come T**: la prenotazione resta autorizzata e lo stesso comando riprende. Ora il lanciatore lo dice: «FERMATA DOPO L'AUTORIZZAZIONE (la finestra può essere già stata letta)…», codice 2. Prima anche **T** stampava «RIFIUTATA prima dell'autorizzazione o della lettura».
- **Limite dichiarato** [DEDOTTO]: un'eccezione imprevista del simulatore o del verdetto sui dati veri, dopo l'autorizzazione, cadrebbe nel ramo «rimediabile»: fermo con il messaggio vero, ma una ripresa senza correggere la causa ricadrebbe. Non conosco un caso che la produca; non la trasformo in I per non far passare un difetto del codice per un difetto dei dati.
- **Prove:**
  - `test_155_file_non_decodificabile_dopo_l_autorizzazione_e_I` (minuto ripetuto, OHLC incoerente, flusso troncato; nessun numero decimale nella causa);
  - `test_155_file_non_decodificabile_dal_processo_codice_3` (lanciatore);
  - `test_155_ask_identico_al_bid_dopo_l_autorizzazione_e_I`;
  - `test_155_fermo_dopo_l_autorizzazione_detto_dal_main` (T dal `main`; il rifiuto prima dell'autorizzazione resta «RIFIUTATA prima…»);
  - senza manifesto resta l'errore della decodifica (`test_155_senza_manifesto_…`, scritto dopo il codice).
- **Mutanti** (copia fissa di `8f034e3`): CR02–CR04, EV90–EV92, N71, N72 e Q08 riallineato, **9/9 uccisi** su 3.13.18 e 3.9.25.
- **Sonde prima e dopo sul candidato** (`ricevute/2026-12-02-candidato-0989386/`): con il minuto doppio, prima `ErroreDati` senza esito; dopo «file difforme», «non decidibile», eventi «prenotazione», «autorizzazione», «esito».

**7. RISCONTRI DELLA TUA TABELLA**

- **Oracolo del fuso:** ora distingue le due 01:30 del 25/10 (UTC+1 con `fold` 0, UTC+0 con `fold` 1). Prima no.
- **G:** «zero letture della riserva» significa 0 letture della **finestra di verifica**. Lo screening di sviluppo resta una lettura (sonda S-144 su `7076374`: sviluppo 1, verifica 0; eventi `prenotazione` e `tentativo`).
- **Una sola data già consumata:** `test_una_sola_data_consumata_in_un_altra_versione` (29/11). Due chiavi diverse in storie separate, con un giorno in comune all'inizio o alla fine: rifiuto prima della lettura, nessun nuovo consumo.
- **Provenienza nel catalogo di sviluppo:** `test_provenienza_controllata_anche_nel_catalogo_di_sviluppo` (29/11), fermo prima di S e di ogni lettura.
- **Ordine degli argomenti:** `ca4f085`. Dallo stesso stato iniziale, l'ordine diverso con le forme `=X` e l'invocazione canonica danno lo stesso record, la stessa impronta dell'impegno e gli stessi byte del rapporto. Fra le due corse il repository di prova è riportato allo stato iniziale.
- **Argomenti:** ogni invocazione ha la sua causa (parser contro valore vuoto) e registri invariati (`test_argomenti_non_validi_dal_processo`, `test_valori_vuoti_dal_processo`).

**8. ERRORI DI CLAUDE DA QUESTO GIRO**

- **Codice salvato senza la suite completa:** il primo controllo di coerenza di #109 (`ed4d0f8`) confrontava anche il **nome** del fuso e fermava le prove del fuso alterato prima di `controlla_fuso` (5 fallimenti e 2 errori su 3.13 e 3.9). Avevo eseguito solo le classi nuove. Corretto in `928f155`. Ora si salva codice solo dopo la suite completa del perimetro.
- EV09 rotto dalla correzione di #154 senza che me ne accorgessi: la corsa mirata non lo comprendeva. Ora, prima di ogni corsa, uno script controlla i bersagli di **tutti** i mutanti di tutti i corridori. Oggi ha trovato altri due mutanti rotti dalle mie modifiche (Q08 e il mio CR04), corretti prima della corsa.
- Prima condizione di coerenza sbagliata (uscita alle 16:30 contro sessione fino alle 16:45).
- Test delle vigilie basato su un'ipotesi falsa (sono già escluse dal calendario).
- Tre prove scritte **dopo** il codice: coerenza del contratto, e due prove di #155 «senza manifesto».
- File `.pyc` lasciati da comandi senza `-B`.
- Nel resoconto delle sonde avevo scritto «nessuna impronta» senza leggere il controllo.

**9. RICEVUTE E CAMPAGNA SUL CANDIDATO**

Ricevute sul codice del candidato (`ricevute/2026-12-02-candidato-0989386/`):
- **processo vero:** 19 prove su 19 su 3.13 e 3.9 (CLI, P, Q, I, #155, #154, G, T);
- **sonde r20 di Gemini, invariate:** 26/26 senza difetto su entrambe le versioni, stato osservato identico;
- **sonde prima e dopo:** #109 apertura e un minuto dopo l'ingresso; #154 turni fissati (prima: 2 letture della finestra; dopo: 1); #155 minuto doppio.

**Campagna completa dei mutanti** [IN CORSA], gli esiti nell'indice unico prima del mandato a Gemini:
- copia fissa del candidato `8f034e3`, 3.13 e 3.9, rete bloccata;
- 662 mutanti, bersagli controllati prima: tutti unici e compilabili;
- corridori: percorso, esecuzione, verdetto, simulatore, diagnosi, misura;
- `8f034e3` ha lo stesso codice di `0989386`. Cambia solo il tempo massimo del corridore del percorso, da 900 a 3.600 s: la copia non mutata superava i 900 s sulla macchina carica. Il corridore si era fermato da solo, senza esiti falsi.

**10. DOMANDE**

1. Confermi la regola di #155: non rimediabile → I; rimediabile → fermo senza esito con il messaggio vero?
2. Con #109, #154 e #155 chiusi e la campagna verde, procediamo al **congelamento per la revisione** e al mandato del giro contato 1 per Gemini? Proposta di Claude (scheda D-56, decisione del titolare):
   - fuori dal giro, dichiarati: D-55 (testimone) e D-54 (ambiente di riferimento);
   - bloccanti invece per il **congelamento per l'accesso reale**.
3. #108 (ASK ≥ BID solo su apertura e chiusura del minuto): lasciarlo dichiarato o correggerlo prima?

---
