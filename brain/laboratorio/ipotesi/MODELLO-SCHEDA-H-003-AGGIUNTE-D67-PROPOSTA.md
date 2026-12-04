# Aggiunte proposte al modello di scheda H-003 · 04/12/2026 · **APPROVATE dal titolare (D-68) e applicate** a `MODELLO-SCHEDA-H-003.md`

**Perché.** La valutazione del 03/12 (`piano/VALUTAZIONE-IDEE-RICERCA-SPAZIO-AUTOMIGLIORAMENTO.md`) e D-67. Il modello ha già §0 «Origine e contaminazione» e §10 «Casi d'oro»: le aggiunte si innestano lì. Nulla di questo tocca il codice del candidato congelato.

## A. §0 · Famiglia di meccanismo (nuova voce obbligatoria)

Ogni scheda dichiara **una** famiglia da un elenco chiuso. L'elenco si scrive e si approva prima delle prime schede, e si allunga solo con una decisione:

| Codice | Famiglia | Esempi |
|---|---|---|
| F1 | rottura di un intervallo (d'apertura, di sessione, notturno) | I-01, I-02, I-07 |
| F2 | momento (intraday o di serie storica) | I-03, I-08 |
| F3 | ritorno alla media | I-06 |
| F4 | stagionalità oraria o di calendario | I-04 |
| F5 | microstruttura e aste | I-05 |
| F6 | notizie e annunci | I-09 |
| F7 | relazioni fra mercati | I-10 |

- **Chi assegna:** due modelli diversi, ciascuno senza vedere l'altro. Se non concordano, decide il titolare.
- **Conseguenza:** le varianti della stessa famiglia si contano insieme nel registro unico delle prove; una famiglia già provata rende il metro più severo per le nuove varianti.

## B. §0 · Che cosa ha visto chi propone (si allarga la voce esistente)

Oltre al periodo esatto guardato, si dichiarano:
- fonti lette;
- screening precedenti della stessa famiglia;
- grafici e risultati visti, e da chi;
- data.

Se chi propone ha visto risultati dello sviluppo per la stessa famiglia, lo sviluppo **non** conta come prova pulita: lo dice la scheda, e la potenza si calcola sulla sola riserva e sulla prova in avanti.

## C. §10 · Doppia lettura indipendente (nuovo passo obbligatorio prima del sigillo)

1. Due modelli diversi traducono la **stessa fonte** in regole eseguibili, ciascuno senza vedere l'altro.
2. Le due versioni girano su un **banco di giornate inventate** che contiene i casi limite tipici:
   - rottura toccata e poi rientrata (l'esempio «arriva a 101, chiude a 99»);
   - stop e target nello stesso minuto;
   - apertura con salto;
   - minuto senza scambi;
   - ASK sotto BID;
   - orari al cambio dell'ora legale;
   - mezza giornata.
3. Ogni giornata in cui le due versioni **agiscono diversamente** è un'ambiguità trovata, con il suo esempio minimo già pronto.
4. Per ogni ambiguità si cerca la risposta nella fonte. Se manca, va al titolare: una riga di domanda e l'esempio.
5. Ogni ambiguità decisa diventa un **caso d'oro** della scheda sigillata, eseguito a ogni versione futura.

**Limite dichiarato:** due letture che sbagliano nello stesso modo non si accorgono dell'errore. Per questo i due modelli devono essere diversi.

## D. §12 · Elenco delle scelte non prese dalla fonte (nuova voce del controllo prima del sigillo)

Ogni scelta interpretativa che non viene dalla fonte, né da una decisione del titolare, si registra con:
- che cosa si è scelto;
- perché;
- quale caso d'oro la fissa.

Il titolare vede sempre l'elenco completo, anche le scelte ritenute innocue. Una scheda con scelte non elencate non si sigilla.

## E. Stato «in attesa di banco» (nuovo stato della scheda)

Una scheda può fermarsi prima del sigillo con lo stato **«in attesa di banco»**, indicando che cosa manca:
- dati;
- precisione temporale;
- numero minimo di trade (D-37);
- altro mercato;
- strumenti del simulatore.

Non conta come prova e non entra nel registro delle prove finché non viene provata.

## F. Controllo di fattibilità (nuova voce prima di coinvolgere il titolare)

| Domanda | Risposta richiesta |
|---|---|
| Abbiamo i dati? | mercato, lati, periodo, risoluzione |
| La risoluzione basta? | per esempio: la regola dipende dall'ordine dei prezzi dentro un minuto? Con barre al minuto non è decidibile (#108) |
| Il numero di trade raggiunge i minimi di D-37 (300 trade, 200 sedute)? | stima e incertezza |
| I costi sono misurabili? | spread dai dati; slittamento solo dalla demo |
| Il simulatore lo sa fare? | se no, lavoro mancante |
| Regole del broker e di FTMO? | orari, notizie, weekend |

## Che cosa si chiede

- **Al titolare:** approvare le aggiunte A–F.
- **Al DGS:** un parere sull'elenco delle famiglie e sul banco di giornate inventate.
