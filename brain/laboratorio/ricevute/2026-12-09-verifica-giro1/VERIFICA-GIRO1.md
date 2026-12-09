# Verifica di Claude del giro contato 1 di Gemini (D-56) · 09/12/2026

**Materiale verificato:** la relazione di Gemini `G-20261204-GIRO1.md` (220 righe, SHA-256 `ac3a0d0e…69511d6`) e i file che la accompagnano, sul ramo `rev/gemini-giro1` (`ba384eb`, figlio diretto del candidato `f72acf6`). Tutto letto per intero, tranne lo script delle sonde di Gemini: quello l'ho eseguito e letto solo in parte (§6). [CALCOLATO] Il ramo aggiunge 17 file, tutti in `brain/collaborazione/da-gemini/`; nessun file del progetto è toccato (`git diff --stat f72acf6 ba384eb`). Il candidato congelato non è stato modificato.

**Come:**
1. **Impronte:** i 12 SHA-256 citati nella relazione coincidono con i file consegnati.
2. **Mutanti:** riconteggio dai log di Gemini. Gli identificativi attesi sono estratti dai sei corridori di `f72acf6` con l'albero sintattico (`elenca_mutanti.py`, `conta_log.py`).
3. **Suite complete:** sul ramo di Gemini, qui, su Python 3.13.18 e 3.9.25.
4. **Sonde di Gemini** (`giro1_sonde_indipendenti.py`): rieseguite qui, da amministratore e da utente senza privilegi (`nobody`), su 3.13.18 e 3.9.25.
5. **Sonde r20 di Gemini:** rieseguite qui su 3.13.18 e 3.9.25.
6. **Sonde indipendenti di Claude** (`sonde_claude_giro1.py`, C-01…C-07), costruite in modo diverso da quelle di Gemini:
   - i mercati sono dizionari di minuti, non file `.bi5`;
   - gli errori del sistema vengono da una cartella al posto di un file, non dai permessi;
   - indici, ampiezze e direzioni sono diversi;
   - C-03, C-04 e C-07 passano dal lanciatore vero, in un repository git di prova con un remoto locale.

In tutte le corse: rete bloccata (`HTTPS_PROXY=http://127.0.0.1:9`), solo dati inventati, solo cartelle temporanee.

## Esito
- **Il giro 1 non è pulito.** I 7 difetti critici o importanti della relazione sono tutti riprodotti. Ognuno è confermato anche da una sonda di Claude costruita in modo indipendente.
- Quattro difetti cambiano in silenzio coppie del verdetto su sedute giudicate valutabili: G1-01, G1-02, G1-05 e G1-06. Nelle sonde di Claude, in tutti e tre i casi con il trade in vista (G1-01, G1-02, G1-05), **una perdita sparisce o diventa una vincita**: la strategia sembra migliore di quanto è.
- **Conseguenza per D-56:** 1 dei 4 tentativi consumato; 0 giri puliti. Il passo successivo (correzioni, nuovo candidato, giro 2) lo decide il titolare.
- **Dissensi con Gemini** (§3):
  - due sulla gravità: G1-04 e G1-07 b;
  - uno sull'etichetta: G1-05 punto 3 è «critica», non «importante».

  In più c'è una regola che manca, da chiedere al DGS. Nessuno di questi punti cambia l'esito del giro 1.

## 1. Che cosa regge della relazione

| Punto della relazione | Esito della verifica | Prova (in `log/`) |
|---|---|---|
| §1 candidato, ambiente, perimetro | **regge**: `ba384eb` ha per padre `f72acf6`; il ramo tocca solo `da-gemini/` | `git rev-parse`, `git diff --stat` |
| §2.1 suite: codice 1; 31 suite verdi su 32; rossi solo il controllo dell'elenco (`test_misura_lacune` non elencata) e `test_ci` | **regge**, stesso esito qui su 3.13.18 e su 3.9.25: 32 suite, 31 verdi con 858 prove, `test_ci` rossa, `test_misura_lacune` verde (17 prove). È anche l'esito dei controlli automatici su `f72acf6` (#157) | `suite_f72acf6_py313.log`, `suite_f72acf6_py39.log` |
| §2.2 `test_anti_frode_statico` verde con la relazione nel ramo | **regge**: verde (3 prove) sul ramo di Gemini, su entrambe le versioni | stessi log |
| §2.3 mutanti: 676 conclusi, 673 uccisi; vivi VD13 e MF09 (equivalenti dichiarati) e N63 (limite noto #106 su Apple Python 3.9.6) | **regge esattamente**, corridore per corridore (19, 17, 44, 136, 302, 158): 0 mancanti, 0 in più. I 10 doppioni IX dei blocchi 3a e 3b (frammento interrotto, poi ripetizione) hanno esiti uguali. Le due console coincidono con i log: `blocchi_residui.out` (293 esiti) e `blocchi_4bc.out` (95) | `riconta_mutanti.txt` |
| §4 sonde r20: 26 su 26 con «difetto_presente» falso | **regge** — vedi la riga sotto la tabella. Lo script è identico al byte a quello già archiviato (`0276f7c`, SHA-256 `cd44c1e0…`) | `r20_py313.jsonl`, `r20_py39.jsonl` |
| §5.2 verifiche conformi: S05a, S07 (nessun prezzo nelle cause), S08 (esclusiva, SIGKILL), S09 (codici P R F G Q I) | **reggono**: identiche qui, da utente senza privilegi | `confronto_sonde_gemini_*.txt` |
| §5.1 i sette difetti | **reggono tutti** (§2) | §2 |
| §2.1 attribuzione di #157 | **coerente**; l'orario non è verificabile (§4) | mandato, `git log` |

**Sonde r20 rieseguite qui** (stesso script, sul candidato `f72acf6`, con `--esigi-zero-difetti`): su 3.13.18 e su 3.9.25 codice 0 e 26 sonde su 26 con «difetto_presente» falso; i dati osservati coincidono chiave per chiave con quelli consegnati da Gemini su 3.9 (26 su 26 in entrambe le corse) [CALCOLATO]. File: `r20_py313.jsonl`, `r20_py39.jsonl`, `confronto_r20_py313.txt`, `confronto_r20_py39.txt`.

**Sonde di Gemini rieseguite qui (13 sonde):**

| Corsa | Uscita identica a quella di Gemini | Differenze |
|---|---|---|
| utente senza privilegi, 3.9.25 | 11 su 13 | S06b, S06c: solo le righe interne della libreria Python nel traceback (`pathlib` di Apple 3.9.6 contro 3.9.25) |
| utente senza privilegi, 3.13.18 | 10 su 13 | Le stesse due. In più S02: solo le ultime cifre di L e U. È compatibile con la somma dei decimali, che dalla 3.12 è compensata: `sum([0.1]*10)` dà 1.0 su 3.13.18 e 0.9999999999999999 su 3.9.25 |
| amministratore, 3.13.18 | 9 su 13 | S02 come sopra. **S06a, S06b, S06c danno l'esito opposto** perché l'amministratore legge anche un file `chmod 000` (§4, punto 5) |

## 2. Schede D-56, una per difetto

«Atteso» viene dalle regole già decise e dalle righe dell'accettazione (`piano/ACCETTAZIONE-ULTIMO-LOTTO.md`). Tutte le sonde di Claude danno uscite identiche su 3.13.18 e 3.9.25, a meno dei percorsi temporanei (`log/sonde_claude_py*.jsonl`).

| Rilievo · registro | Caso concreto (sonda di Claude) | Atteso → osservato | Proprietà D-56 toccata | Gravità: Gemini → proposta di Claude |
|---|---|---|---|---|
| **G1-01 · #158** | C-01: **lacuna** nella seduta 10 (manca il record BID delle 08:00, che porta l'ampiezza da 5,0 a 4,0). **Seduta «ferma»** nella 15: 7 minuti del range senza scambi su entrambi i lati; per R+ non è una lacuna, ma `prepara` la salta perché ha meno di 24 minuti del range. **Bersaglio** nella seduta 31 = 10 + 21, un acquisto che va allo stop | **Atteso:** la 31 non valutabile, oppure storico invariato. **Osservato:** non valutabili le sedute 10–30 (21); la 31 resta valutabile, ma il suo storico contiene ancora la 10: passa da «valido», stop −1,167 R, a «range oltre il tetto», coppia (0, 0). **Controllo:** senza la seduta ferma la 31 resta −1,167 R | verdetto | Gemini: critico. **Claude: critica, bloccante.** Le sonde di Gemini mostrano vincite che spariscono; C-01 mostra una perdita che sparisce. È quindi «critica» secondo la scala del registro |
| **G1-02 · #159** | C-02: seduta 25 con 08:30–16:44 senza scambi su entrambi i lati e due minuti serali: 16:45 (spread 0,30) e 16:46 (spread 2,00). Si toglie il record ASK delle 16:45 | **Atteso:** lacuna registrata, oppure storico invariato. **Osservato:** nessuna lacuna, perché le 16:45 sono fuori da 08:00–16:45. Il minuto dello spread passa alle 16:46. Il bersaglio passa da stop −1,21968 R a «range sotto il minimo dei costi», coppia (0, 0) | verdetto | Gemini: critico. **Claude: critica, bloccante**, per lo stesso motivo |
| **G1-03 · #160** | C-03: una cartella al posto del `.bi5` ASK del 22/02/2010, dentro la finestra di verifica | **Atteso:** «FERMATA DOPO L'AUTORIZZAZIONE», codice 2. **Osservato:** codice 1 con traceback (`IsADirectoryError`), nessun messaggio. La prenotazione resta autorizzata senza esito, con 1.489 giorni consumati. È il caso che il mandato chiedeva di cercare per #155 | autorizzazione e consumo; codici d'uscita pubblici (0, 2, 3) | Gemini: importante, bloccante. **Claude: d'accordo.** Non è un rifiuto prudenziale ma un'eccezione non gestita dopo l'autorizzazione. Fuori dalla tabella dei codici e senza avviso |
| **G1-04 · #161** | C-04: dopo C-03, lo stesso comando con un'anomalia nel manifesto (tolta dal registro dello scaricamento la riga ASK di quel giorno) | **Atteso:** il messaggio di fermo dopo l'autorizzazione. **Osservato:** codice 2 con «RIFIUTATA prima dell'autorizzazione o della lettura»; stato invariato (autorizzata, 1.489 giorni). **Recupero provato:** con la cache pulita lo stesso comando chiude con codice 0, «promossa», j = 1 | solo il messaggio: stato, codice e recupero sono corretti | Gemini: importante, bloccante. **Claude: rinviabile per D-56, punto 2:** rifiuto prudenziale circoscritto, stato corretto, recupero provato, percorso valido esercitabile. Da correggere comunque nel lotto: è il messaggio falso che #155 aveva tolto dal ramo T (accettazione, riga T) |
| **G1-05 · #162** | C-05: acquisto aperto. Alle 09:10 il BID scende sotto lo stop, e la barra ha **un solo** estremo ASK sotto quello BID. Due varianti: il massimo o il minimo | **Atteso:** stop (−0,99954 R), oppure seduta non valutabile. **Osservato:** il minuto è scartato (1 minuto scartato) e non c'è nessuna lacuna. `simula` salta lo stop e chiude a target, +1,42236 R. **Con la regola di prima di #108** (solo apertura e chiusura) resta stop: questo esito nasce dalla correzione di #108. `resoconto` conta 0 minuti con spread negativo (punto 4) | verdetto | Gemini: importante. **Claude: punto 3 critica, bloccante** (una perdita diventa vincita). **Punti 1–2** (barre contraddittorie nel range e nel segnale): il codice segue la lettera di D-64, punto 2, che parla solo di eseguibilità. È una regola che manca, da chiedere al DGS (§3). **Punto 4:** minore |
| **G1-06 · #163** | C-06: il contratto con `date_accessorie` 0, 10, 20 e 27. Dal lunedì 04/01/2010 questi giorni danno 0, 8, 15 e 20 sedute di storia | **Atteso:** rifiuto prima dell'autorizzazione, se le date accessorie non danno 20 sedute di storia. **Osservato:** tutte accettate. Una seduta senza storia esce «meno di 20 sessioni precedenti», nessuna lacuna, coppia (0, 0). La corsa completa con 0 date accessorie (consumo di 1.454 giorni, «promossa», prime sedute a (0, 0)) è la sonda S04 di Gemini, riprodotta qui identica | verdetto; consumo | Gemini: importante, bloccante. **Claude: d'accordo.** Contraddice la riga 13 dell'accettazione, segnata conforme: «Solo una seduta valutabile senza segnali dà (0,0)» (DGS-22) |
| **G1-07 · #164** | C-07 a: `--rapporto` in un percorso con un file come antenato. C-07 b: `<riserva>.lettura` sostituito da una cartella | **(a) Atteso** (riga 17 dell'accettazione): rifiuto prima dell'autorizzazione («genitore indisponibile», #148), o almeno codice 2 «rapporto non consegnato» (#152). **Osservato:** autorizzazione ed esito registrati, poi codice 1 con traceback (`NotADirectoryError` da `percorso.parent.mkdir`, fuori dal `try`). Il controllo di #148 guarda solo la cartella madre. **Recupero provato:** codice 0, «rapporto rigenerato», 0 letture. **(b)** Codice 1 (`IsADirectoryError`) prima di ogni lettura, stato invariato; tolta la cartella, codice 0, 0 letture | (a) consegna e codici d'uscita dopo un esito durevole; (b) solo il codice d'uscita | Gemini: importante, tipo E. **Claude: (a) importante, bloccante per l'accettazione del requisito 17**, come #152. **(b) tipo M** (manomissione del file di blocco): minore, rinviabile |
| G1-08 = #157 | già registrato | — | — | Gemini: minore. Classificato dal DGS (DGS-31 §3) come difetto del controllo d'inventario della CI |

## 3. Dissensi e punti per il DGS (D-56, punto 5)

Nessuno cambia l'esito del giro 1, che resta non pulito in ogni lettura.

1. **G1-04:** Gemini dice «bloccante», Claude «rinviabile». Conterebbe per il giro 2 solo se il difetto restasse. **Proposta:** correggerlo nel lotto, così il dissenso cade.
2. **G1-07 b:** per Claude è di tipo M e minore; per Gemini è di tipo E e importante. Stessa proposta.
3. **G1-05, regole che mancano:**
   - (a) un minuto contraddittorio dentro il range o al minuto del segnale;
   - (b) che cosa succede a un trade aperto su un minuto non eseguibile.

   **Proposta di Claude**, da far giudicare al DGS: seduta non valutabile in entrambi i casi, con la propagazione se il minuto tocca lo storico. Per un acquisto lo stop si controlla sul BID, che in C-05 è coerente: saltarlo è sbagliato comunque.
4. **Etichette «critica» o «importante»** (G1-01, G1-02, G1-05 punto 3): non cambiano l'uscita, perché sono bloccanti in entrambi i casi.

**Origine nelle regole, non solo nel codice:**
- **G1-01:** D-62 (4) e D-64 (1) contano le «20 sedute successive» sul calendario. Lo storico di `prepara` invece conta solo le sedute con almeno 24 minuti del range.
- **G1-02:** D-64 (1) definisce il minuto dello spread come «il primo eseguibile dalle 08:30», senza limite superiore. Le lacune però si cercano solo in 08:00–16:45.
- **G1-05 punto 3:** D-64 (2) non diceva che cosa fare dello stop su un minuto non eseguibile.

Le correzioni devono cambiare anche le regole scritte e il contratto H-003, non solo il codice.

## 4. Che cosa non si può verificare o non corrisponde
1. **Orari:** i log consegnati non hanno orari, e il log della corsa delle suite (`task-4518.log`, SHA-256 `d23fecd5…`) non è stato consegnato. Gli orari della relazione sono dichiarazioni di Gemini [NON VERIFICATO].
2. **#157, cronologia:** Gemini dichiara di averlo osservato il 03/12 alle ~23:46 (+0100) sulla propria corsa del candidato, prima di ogni comunicazione. [NON VERIFICATO] l'orario. È coerente con i fatti verificabili:
   - il mandato del giro 1 non cita #157;
   - il primo messaggio a Gemini che lo cita è in `fb09940` (08/12, 21:18 UTC);
   - su `f72acf6` il difetto si riproduce in qualunque corsa della suite.
3. **Disco:** la relazione dice «massimo 14 GiB» liberi. Nei log consegnati il massimo è 13 GiB e il minimo 8,1 GiB, sempre sopra la soglia di 3 GB. Differenza minore.
4. **Testo della sonda S05c:** i commenti e il campo «atteso» dicono «−1,08 R», ma il dato è −0,99954 R. La relazione usa il dato giusto (−0,99954, cioè «−1,00»).
5. **S06a, S06b e S06c dipendono dai permessi.** Da amministratore danno l'esito opposto. S06c segna «difetto» anche con codice 0, perché il suo criterio è «codice diverso da 2». Valgono da utente normale, com'erano state eseguite da Gemini, e da `nobody` coincidono. **Suggerimento per i prossimi giri:** la sonda dichiari l'utente e cerchi «codice 1 con traceback», non «codice diverso da 2».

## 5. Conseguenza e proposta (da decidere)
- **Giro 1:** non pulito. Tentativi usati: 1 su 4. Giri puliti: 0. Per uscire servono due giri puliti di fila, uno dei quali su tutte le manomissioni (D-56, punto 4).
- **Proposta di Claude**, nell'ordine:
  1. parere del DGS sui punti del §3;
  2. correzioni con i test rossi prima, nel lotto anche G1-04 e G1-07 b;
  3. regole aggiornate (D-64 e il contratto H-003);
  4. nuovo candidato, con la campagna dei mutanti su 3.13 e 3.9 e il congelamento;
  5. giro 2 (secondo tentativo).
- **Direzione delle correzioni** (proposta, non applicata):

  | Rilievo | Correzione proposta |
  |---|---|
  | G1-01 | propagare la lacuna sulle sedute che entrano davvero nello storico di `prepara`, non su 20 sedute di calendario |
  | G1-02 | limitare il minuto dello spread alla seduta (fino alle 16:44), oppure cercare le lacune in tutti i minuti che alimentano lo storico |
  | G1-03 | dopo l'autorizzazione, un errore del sistema operativo diventa un fermo con codice 2 e il testo approvato da DGS-28 |
  | G1-04 | lo stato «autorizzata» visto all'inizio decide il messaggio |
  | G1-05 | la regola del §3, punto 3 |
  | G1-06 | rifiutare prima dell'autorizzazione le date accessorie che non danno `sessioni_rif` sedute di storia |
  | G1-07 a | la creazione della cartella dentro la gestione di «rapporto non consegnato», e il controllo di #148 sull'antenato più vicino che esiste |
  | G1-07 b | un errore nell'apertura di `.lettura` diventa un rifiuto con codice 2, prima di ogni lettura |

## 6. Copertura di lettura e autocritica
- **Letti per intero:**
  - la relazione;
  - i log dei mutanti (contati da script);
  - le uscite JSONL delle sonde di Gemini (confrontate chiave per chiave);
  - il mandato;
  - le righe 13, 17, T e I dell'accettazione;
  - D-56 e D-62…D-66.
- **Letti nel codice del candidato:**
  - `orb_londra.py`: `quote_eseguibili`, `minuto_dello_spread`, `prepara`, `simula`, `resoconto`;
  - `esegui_verifica.py`: `leggi_contratto`, `lacune_nei_dati`, `non_valutabili`, `_scrivi_rapporto`, `_esclusiva`, `esegui`, `_esegui`, `main`;
  - `caricatore.py:111`;
  - i riferimenti di riga della relazione, controllati a campione su `f72acf6`: 9 su 9 corrispondono (`esegui_verifica.py` 127, 233, 349, 368, 448, 503; `caricatore.py` 111; `orb_londra.py` 125, 360).
- **Script delle sonde di Gemini:** eseguito e confrontato per intero, letto solo in parte. I suoi risultati sono verificati rieseguendolo e con sonde indipendenti, non leggendolo.
- **Autocritica:**
  - Le sonde di Claude sono state scritte dopo aver letto la relazione: confermano i rilievi con un'altra costruzione, ma non sono una ricerca alla cieca. Nessuno ha fatto una seconda ricerca indipendente su tutto il perimetro.
  - C-06 non mostra il verso dell'effetto: non dice se le sedute perse sarebbero state vincenti o perdenti.
  - La variante di G1-04 con N cresciuto è solo riprodotta con lo script di Gemini.
- **Errore di Claude, autore del codice e delle regole:** la campagna sul candidato (674 mutanti uccisi) e le sonde di #156 e #108 non hanno visto questi casi:
  - le sedute ferme fra una lacuna e il bersaglio (G1-01);
  - i minuti dopo le 16:45 (G1-02);
  - lo stop su un minuto scartato (G1-05);
  - le date accessorie insufficienti (G1-06);
  - gli errori del sistema operativo dopo l'autorizzazione (G1-03, G1-07).

  I mutanti uccisi non bastavano: nessun test chiedeva queste proprietà.

## 7. File di questa ricevuta
- `sonde_claude_giro1.py`: le sonde C-01…C-07. Uso: `python3 -I -B sonde_claude_giro1.py <radice del candidato>`, con la rete bloccata.
- `elenca_mutanti.py`, `attesi.json`, `conta_log.py`: riconteggio dei mutanti.
- `confronta_sonde.py`: confronto chiave per chiave delle uscite JSONL (sonde del giro 1 e sonde r20).
- `log/`:
  - `riconta_mutanti.txt`;
  - suite: `suite_f72acf6_py313.log`, `suite_f72acf6_py39.log`;
  - sonde di Claude: `sonde_claude_py313.jsonl`, `sonde_claude_py39.jsonl` e i `.err`;
  - sonde di Gemini rieseguite: `sonde_gemini_amministratore_py313.jsonl`, `sonde_gemini_senza_privilegi_py313.jsonl`, `sonde_gemini_senza_privilegi_py39.jsonl`;
  - confronti: `confronto_sonde_gemini_*.txt`;
  - r20: `r20_py313.jsonl`, `r20_py39.jsonl` (con i `.err`) e i confronti `confronto_r20_py313.txt`, `confronto_r20_py39.txt`.

  Percorsi temporanei e locali sostituiti con `<tmp>`, `<scratch>` e `<cartella-senza-privilegi>`.
- Impronte: `SHA256SUMS`.
