# Piano dopo il cancello D-56 · 03/12/2026 · PROPOSTA di Claude

**Che cos'è.** Le tappe dal giro contato 1 (in corso con Gemini) fino alla demo automatica. Segue le decisioni già prese (D-14, D-33, D-38, D-46, D-54, D-55, D-56, D-65, D-66) e il progetto generale del 23/11. L'ordine e i criteri li decide il titolare, con il parere del DGS.

## Fase 1 · Chiudere il cancello D-56 (giorni)

- **Rapporto di Gemini:** Claude verifica ogni rilievo con una prova. Un difetto critico o importante si corregge in TDD, poi nuova campagna e nuovo giro.
- **Uscita:** 2 giri contati puliti di fila, al massimo 4 (D-56).
- **In più, prima di dire «la macchina funziona», la taratura completa** (`laboratorio/PROPOSTA-TARATURA-COMPLETA.md`). I giri di revisione cercano difetti; la taratura misura se la macchina intera dà i risultati giusti dove la verità è nota. [CALCOLATO, illustrativo] Con una probabilità p che un giro trovi un dato difetto, quel difetto sopravvive a k giri puliti con probabilità (1 − p)^k: con p = 50%, 25% dopo 2 giri e 6,25% dopo 4. Conta la varietà dei controlli più del numero di giri: #156 e #108 li ha trovati il DGS, non la campagna dei mutanti.

## Fase 2 · Requisiti prima del primo accesso alla riserva (settimane)

Fuori dal giro per D-65, e bloccanti per l'accesso reale. Ognuno in TDD, con revisione:
1. **D-55:** lettura della finestra solo dopo l'autorizzazione pubblicata su GitHub (testimone; riprese A/W/C/R).
2. **D-54:** un solo ambiente riproducibile e qualificato calcola il risultato ufficiale.
3. **#92:** una barriera contro la lettura diretta della riserva dalla shell, distinta da D-55 (DGS-27, DGS-28).
4. **Potenza calcolata dalla macchina** e controllata prima dell'autorizzazione, non dichiarata dalla scheda.
5. **Registri dello scaricamento** (A1, B1), poi date della riserva, embargo e quarantena (D-38).
6. **Unione in `main`** con la protezione del ramo (DA-39, bloccata dal piano Free di GitHub).

## Fase 3 · Avvio del laboratorio: la prima strategia

- La **prima idea H-003 del titolare**: qui finisce la regola «prima la macchina» (D-33).
- Scheda, sigillo, screening sullo **sviluppo**.
- Se passa, **una sola verifica sulla riserva**: irreversibile, autorizzata dal titolare, quota 2,5%.
- La riserva è un filtro scarso (oggi una verifica; potenza fra il 10% e il 50% circa per +0,25 R). La prova vera è la fase 4.

## Fase 4 · La fabbrica: prova in avanti e demo automatica (D-46, D-66)

**Ogni giorno, in automatico:**
- scarico dei dati nuovi e controllo d'integrità (manifesto, R+, contraddizioni);
- simulazione in parallelo di tutte le strategie attive, registro delle previsioni, rapporto del giorno;
- avvisi del Guardian sul telefono;
- prove automatiche e mutanti a ogni modifica del codice.

**Demo automatica (D-66):** gli ordini partono sul conto **demo** senza conferma per ogni ordine, con le cinque protezioni:
1. controllo del conto demo a ogni ordine, con una prova automatica che con un conto reale nessun ordine parta;
2. solo le credenziali demo sulla macchina che esegue;
3. il Guardian blocca sulla demo;
4. interruttore d'emergenza e notifica a ogni ordine;
5. registro di ogni ordine con il suo segnale.

**Prima di avviare la demo:** si scrivono i criteri dei «risultati favorevoli»:
- almeno 100 trade e 3 mesi (progetto generale, gate 5);
- risultato medio e intervallo;
- perdita massima;
- aderenza di costi ed esecuzione al backtest (proposta del 16/12, non decisa: misurarla segnale per segnale, `laboratorio/studi/risultati/disegni_sperimentali.md`);
- arresto di Wald.

**Denaro reale:** escluso (D-14). Passare all'automatico sul reale è una decisione separata del titolare, dopo la demo, sui criteri scritti prima. Prima della sfida si controllano le regole di FTMO e del broker sui sistemi automatici.

**Poi:** altri mercati con lo stesso motore (D-46).

## Che cosa non si automatizza
- L'apertura della riserva, le decisioni di metodo e quelle sul capitale: sempre del titolare.
- L'esecuzione sul denaro reale, finché il titolare non decide altrimenti dopo la demo.
- Claude scrive e prova il codice; non opera sui conti.
