# Messaggio 25 al DGS · 03/12/2026: piano dopo D-56, taratura completa, D-66

**Stato: PRONTO DA MANDARE.** Solo testo, nessun allegato. I documenti completi sono nel repository: `piano/PIANO-DOPO-D56.md`, `laboratorio/PROPOSTA-TARATURA-COMPLETA.md`, `governance/DECISIONI.md` (D-65, D-66).

---

MESSAGGIO 25 AL DGS. Solo metodo; le decisioni restano al titolare. Per ogni numero indica [CALCOLATO], [DEDOTTO] o [NON VERIFICATO]. Nessun allegato: tre proposte e una decisione del titolare da esaminare.

**1. D-65 e stato del giro.** Il titolare ha approvato il tuo testo di congelamento per `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85`. Il mandato del giro contato 1 è partito a Gemini e contiene i tuoi controlli indipendenti (#108 da `prepara` alla simulazione, #156, #155, #154), con il messaggio di fermo prudente come nota. In più, per il tuo §4 di DGS-28, una sonda da `prepara` all'esito del trade (dati sintetici; prezzo fermo dopo il segnale, massimo BID a 2050 alle 09:10 con l'ASK invariato):
- prima di #108 (`8f034e3`): minuto usato, target, **+1,413 R**;
- sul candidato: minuto scartato, **−0,118 R**, come la giornata senza contraddizione.

Concordanza fra `misura_lacune._eseguibile` e `orb_londra.quote_eseguibili`: 324 casi, 0 discordanze [CALCOLATO].

**2. D-66, decisione del titolare (ti chiedo di esaminarla).**
- **Cosa decide:** automazione completa fino alla demo, esecuzione compresa. Sul conto demo gli ordini partono senza conferma per ogni ordine.
- **Protezioni:**
  - controllo del conto demo (tipo e server) a ogni ordine, con una prova automatica che con un conto reale nessun ordine parta;
  - solo le credenziali demo sulla macchina che esegue;
  - limiti del Guardian come blocchi sulla demo;
  - interruttore d'emergenza e notifica a ogni ordine;
  - registro di ogni ordine con il suo segnale.
- **Cosa resta invariato:** sostituisce D-45 solo per la demo. Il denaro reale resta escluso (D-14): passarlo in automatico sarà una decisione separata, dopo la demo, con i criteri dei «risultati favorevoli» scritti prima di avviarla.
- **Quando si scrive il codice:** dopo D-56 e la prima strategia.
- **Domanda:** quali criteri minimi proporresti per i «risultati favorevoli» della demo? Base del progetto: almeno 100 trade e 3 mesi, aderenza di costi ed esecuzione al backtest, arresto di Wald.

**3. Quanti giri bastano. Proposta: D-56 invariato (2 puliti di fila, al massimo 4), più una taratura completa.**
[CALCOLATO, illustrativo] Se un giro trova un dato difetto con probabilità p, quel difetto sopravvive a k giri puliti con probabilità (1 − p)^k: con p = 50%, 25% dopo 2 e 6,25% dopo 4. [DEDOTTO] Conta la varietà dei controlli: #156 e #108 li hai trovati tu, non la campagna dei 676 mutanti.

**4. Taratura completa (proposta).**
- **Perché:** la potenza misurata finora riguarda il solo metro (24,75% e 51,15%, 2.000 repliche, 0 falsi positivi), non la macchina intera.
- **Come:** percorso ordinario completo (`esegui_verifica.esegui`) su mercati sintetici di verità nota, con un repository e una riserva finti per replica.
- **Scenari:**
  - **N · nessun vantaggio:** 1.000 repliche; promosse ≤ 2,5%; [CALCOLATO] precisione ±0,97 punti al 95%;
  - **A · +0,25 R:** 500 repliche; potenza dentro l'intervallo previsto per lo stesso N e la stessa σ; [CALCOLATO] ±3,8 punti intorno al 25%;
  - **L · lacune R+** prima e dopo le 08:45: nessuna promozione per una seduta guasta;
  - **C · contraddizioni ASK/BID:** nessuna promozione in più rispetto a N.
- **Taratura del mercato:** `p_vinta` per «vantaggio zero» e «+0,25 R» si tara prima con una corsa pilota sulla media in R del mercato.
- **Criteri:** fissati prima della corsa; intervalli esatti di Clopper-Pearson.
- **Dove sta:** dopo i 2 giri puliti, prima dei requisiti dell'accesso reale.
- **Domande:** scenari, repliche e criteri vanno bene? Il margine sul 2,5% quale sarebbe?

**5. Piano dopo D-56 (proposta, in ordine).**
1. Chiusura del cancello e taratura.
2. Requisiti prima della riserva: D-55, D-54, barriera di #92, potenza calcolata dalla macchina, registri A1/B1 e date D-38, unione in `main`.
3. Prima idea H-003 del titolare: screening sullo sviluppo e una sola verifica sulla riserva.
4. Fabbrica (D-46): prova in avanti quotidiana automatica e demo automatica (D-66), poi altri mercati.

**Domanda:** l'ordine ti sembra giusto, o qualcosa va anticipato?

---
