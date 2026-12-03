# Proposta: taratura completa della macchina · 03/12/2026 · PROPOSTA di Claude

**Domanda a cui risponde.** «La macchina funziona?» I giri di revisione (D-56) e i mutanti cercano difetti nel codice. La taratura misura invece se la macchina **intera** dà i risultati giusti su mercati sintetici in cui la verità è nota. Se le frequenze tornano, è la prova di funzionamento; se non tornano, c'è un difetto da cercare.

**Che cosa esiste già.** La potenza del **solo metro** (verdetto D-31 su coppie generate): 24,75% con σ = 1,25 R e 51,15% con σ = 0,80 R, 2.000 repliche per scenario, falsi positivi 0 (`ricevute/2026-11-22-percorso-127/RICEVUTA-127.md`). Non passava da sigillo, screening, caricatore, simulatore, lacune e riserva.

## Disegno proposto

**Percorso:** quello ordinario completo, `esegui_verifica.esegui`, su un repository e una riserva finti per ogni replica:
- scheda H-003 sintetica, sigillo, prenotazione;
- screening sullo sviluppo sintetico;
- manifesto, caricatore con i byte, R+ e #156, simulatore `orb_londra` con #108;
- verdetto D-31, registri.

Rete bloccata, nessun dato vero.

**Mercati sintetici** (`tests/mercato_sintetico.scrivi`, parametro `p_vinta` e seme per replica). Il risultato in R di una giornata vinta o persa dipende dalla giornata. Quindi `p_vinta` per «vantaggio zero» e per «+0,25 R» **si tara prima con una corsa pilota** che misura la media in R sul mercato stesso; non si calcola da una sola giornata.

| Scenario | Vero | Atteso | Repliche | Precisione [CALCOLATO, normale] |
|---|---|---|---|---|
| **N · nessun vantaggio** | media 0 | promosse ≤ 2,5% (quota della prima apertura) | 1.000 | ±0,97 punti al 95% intorno al 2,5% |
| **A · +0,25 R** | media +0,25 R, σ del mercato | promosse come la potenza prevista per quel numero di trade e quella σ | 500 | ±3,8 punti al 95% intorno al 25% |
| **L · lacune** | come A, con lacune R+ prima e dopo le 08:45 | «non decidibile» quando le sedute non valutabili lo impongono, mai una promozione per una seduta guasta | 200 | — |
| **C · contraddizioni** | come N, con minuti ASK sotto BID | nessuna promozione in più rispetto a N | 200 | — |

**Criterio di superamento**, da fissare **prima** della corsa:
- N: il limite superiore dell'intervallo esatto (Clopper-Pearson) dei falsi positivi ≤ 2,5% + margine deciso prima;
- A: la potenza osservata dentro l'intervallo previsto dalla simulazione del metro per lo stesso N e la stessa σ;
- L e C: nessun caso contrario all'atteso.

**Costo** [STIMA]: una verifica completa sintetica dura decine di secondi; circa 2.000 repliche fanno alcune ore per versione di Python. Si corre su una copia fissa del candidato, staccata, con i log nelle ricevute.

**Dove sta nel piano:** dopo i 2 giri puliti di D-56, prima della fase 2 (accesso reale). Non cambia il codice della macchina: è uno strumento di prova nuovo, con i suoi test e i suoi mutanti.

## Decisioni chieste
1. **Al titolare:** fare la taratura prima di dichiarare la macchina «funzionante».
2. **Al DGS:** gli scenari, il numero di repliche e i criteri, prima di correrla.
