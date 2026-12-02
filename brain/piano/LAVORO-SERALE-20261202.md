# Lavoro della sera · 02/12/2026

**Dove siamo (14:10 UTC):**
- **#109 e #154 chiusi:** corsa mirata sulla copia fissa di `928f155`, 20/20 mutanti uccisi su 3.13 e 3.9, suite 344 verdi.
- **#155 trovato e corretto oggi** (difetto nuovo, mio): un file della riserva con i byte giusti ma non decodificabile lasciava la prenotazione autorizzata senza esito, con un messaggio falso. Test rossi `959156a`, correzione `0989386`, suite 377 verdi su 3.13 e 3.9.
- **Candidato: `8f034e3`** (codice identico a `0989386`; cambia solo il tempo massimo del corridore del percorso). In corsa, staccate:
  - su `0989386`: ricevute dal processo vero, sonde r20, sonde #109/#154/#155 prima e dopo (`scratchpad/ric_0989386/`, file `fatto` alla fine);
  - su `8f034e3`: campagna completa dei mutanti, 662, su 3.13 e 3.9: prima i 9 di #155, poi misura, diagnosi, simulatore, verdetto, esecuzione, percorso (`scratchpad/camp_<python>/`, file `fatto` alla fine). Durata stimata: tutta la notte.

## Passi, in ordine (Claude)

1. Raccogliere le ricevute sul candidato e copiarle in `ricevute/2026-12-02-candidato-0989386/`, con un resoconto.
2. Raccogliere i 9 mutanti di #155; se tutti uccisi, #155 nel registro con l'esito.
3. Costruire `collaborazione/da-claude/consegna-dgs23/consegna-dgs23.zip` (indice con i commit, `SHA256SUMS`, controllo dei dati personali) e chiudere il messaggio 23: la campagna completa resta «in corsa» nel messaggio.
4. Alla fine della campagna: riepilogo per corridore e per versione, ricevuta, indice unico del candidato.

## Che cosa si manda, e a chi

| A chi | Che cosa | Quando |
|---|---|---|
| **DGS (ChatGPT)** | testo del messaggio 23 (fra le due righe di trattini) + **un solo allegato**, `consegna-dgs23.zip` | stasera, appena pronto (te lo segnalo con il percorso esatto) |
| **Gemini** | **niente per ora.** Il mandato del giro contato parte solo dopo la risposta del DGS, la campagna verde e la tua decisione di congelare | dopo |
| **Titolare** | decidere, col parere del DGS: regola di #155, congelamento per la revisione con D-55 e D-54 dichiarati fuori dal giro, #108 | dopo la risposta del DGS |

## Che cosa NON si fa
- nessuna funzione nuova; niente D2;
- niente letture della riserva;
- nessuna modifica all'albero di lavoro mentre una corsa lo copia (le corse partono da copie fisse).
