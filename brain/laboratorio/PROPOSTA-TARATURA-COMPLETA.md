# Proposta: taratura completa della macchina · v0.3 · 12/12/2026 · PROPOSTA di Claude

**Versioni.** v0.1 del 03/12/2026. La v0.2 integra DGS-29 bis (04/12, ricevuto l'08/12, `collaborazione/da-chatgpt/DGS-20261204-29bis-Riscontro-al-Messaggio-25.md`) nel testo del protocollo. La v0.3 (12/12) adegua gli scenari L e C alle regole versione 2 (D-71, `piano/REGOLE-V2-GIRO1.md`) e alla rettifica di DGS-36 §3 sulla frase di DGS-29 relativa allo scenario L. **Il protocollo non è congelato:** il congelamento e le soglie segnate [DA FISSARE] spettano al titolare, sentito il DGS.

**Domanda a cui risponde.** «La macchina funziona?» I giri di revisione (D-56) e i mutanti cercano difetti nel codice. La taratura misura invece se la macchina **intera** dà i risultati giusti su mercati sintetici in cui la verità è nota. Se le frequenze tornano, è la prova di funzionamento; se non tornano, c'è un difetto da cercare.

**Che cosa esiste già.** La potenza del **solo metro** (verdetto D-31 su coppie generate): 24,75% con σ = 1,25 R e 51,15% con σ = 0,80 R, 2.000 repliche per scenario, falsi positivi 0 (`ricevute/2026-11-22-percorso-127/RICEVUTA-127.md`). Non passava da sigillo, screening, caricatore, simulatore, lacune e riserva. Il riferimento del solo metro non stabilisce da solo la potenza della macchina (DGS-29 bis).

## 1 · Unità della prova

**Una replica = una corsa ordinaria completa** di `esegui_verifica.esegui` su un mercato sintetico indipendente, con repository, registri e riserva fittizi **isolati** per ogni replica. La promozione è l'esito finale di quella corsa. Il percorso comprende:
- scheda H-003 sintetica, sigillo, prenotazione;
- screening sullo sviluppo sintetico;
- manifesto, caricatore con i byte, R+ e #156, simulatore `orb_londra` con #108;
- verdetto D-31, registri.

Rete bloccata, nessun dato vero. Si corre su una copia fissa del candidato, staccata, con i log nelle ricevute.

## 2 · Pilota separato e taratura del generatore

- I mercati sintetici vengono da `tests/mercato_sintetico.scrivi`, con parametro `p_vinta` e un seme per replica. Il risultato in R di una giornata vinta o persa dipende dalla giornata, quindi `p_vinta` non si calcola da una sola giornata.
- **Si tara la media netta in R per trade** del generatore con una **corsa pilota separata**, usando un **riferimento indipendente dal codice sotto prova** (un calcolo scritto a parte, non il simulatore della macchina).
- Pilota e conferma usano **semi distinti**, fissati prima. I semi del pilota non rientrano nelle repliche di conferma.
- Si documenta l'incertezza residua della taratura, soprattutto al confine (+0,20 R).

## 3 · Scenari

| Scenario | Media netta vera | Cosa deve dimostrare | Repliche |
|---|---|---|---|
| **N · nessun vantaggio** | 0 R | Controllo negativo: quanto spesso la macchina promuove quel preciso mercato | 1.000 |
| **B · confine della promozione** (nuovo) | **+0,20 R** | Il metro non promuove più del previsto al confine dell'ipotesi nulla economica. Il caso a 0 R può passare anche se il metro promuove troppo al confine | 1.000 [DA FISSARE] |
| **A · vantaggio noto** | +0,25 R | Per replica si registrano **F** (segnale favorevole del metro) e **P** (promozione finale). Ogni P deve avere la sua F nella stessa replica. Si riportano le frequenze di F e di P, le perdite F senza P e le loro cause. Invalidi e inconclusivi restano nel denominatore | 500 |
| **L · lacune R+** | come A | Confronti **appaiati per seme** con un riferimento indipendente: date colpite direttamente e date propagate. Casi prima, esattamente alle 08:45 e dopo il confine, con controlli integri. Nessuna seduta esclusa alimenta il calcolo. **v0.3 (D-71):** anche le sedute il cui storico cambia composizione (sedute saltate, ammissione incerta al confine 23/24, lacuna che fa uscire una seduta), con recupero solo dopo 20 osservazioni successive certamente ammesse; spread solo in [08:30, 16:45). Separare le lacune eliminabili per disegno (note prima, nel catalogo) dalle lacune indispensabili della riga 13: una seduta esclusa per disegno può coesistere con una promozione legittima; una lacuna indispensabile scoperta nei dati esclude la promozione anche se le altre sedute basterebbero numericamente (DGS-36 §3, che rettifica DGS-29) | 200 |
| **C · ASK sotto BID** | come N | Per ogni seme, la corsa contaminata si confronta con un riferimento che applica bene l'esclusione: minuto, trade e verdetto. Incluso il caso in cui il minuto contraddittorio farebbe toccare il target. Il confronto dei soli totali con N può nascondere errori opposti. **v0.3 (D-71):** atteso prima dell'ingresso: seduta non valutabile; a posizione aperta: trade registrato con esito indeterminato e verdetto «non decidibile» (salvo veto accertato indipendente). Le attese di frequenza si aggiornano prima di eseguire la taratura: sullo sviluppo 0 minuti contraddittori su 754 sedute, che non dicono la frequenza nella riserva né quella condizionata a un trade aperto | 200 |

Le repliche sono indipendenti dentro ciascuno scenario. Il numero di corse si fissa prima.

## 4 · Criteri di superamento (si fissano prima della corsa)

**N · tetto attestato.** Il limite superiore esatto unilaterale di Clopper–Pearson al 95% deve essere ≤ 2,5%, senza tolleranza aggiunta. Su 1.000 repliche: **al massimo 16 promozioni** (limite 2,4200%); 17 dà 2,5391% e non attesta.

**B · controllo di eccesso al confine.** Controllo binomiale unilaterale al 5%: **da 34 promozioni su 1.000** si segnala eccesso (coda al confine 4,7604%). Da 17 a 33 il tetto resta indimostrato, ma il test non rileva eccesso. Se il titolare vuole un tetto **attestato** anche al confine, vale il criterio più severo di N (≤ 16), che però con un tasso vero esattamente del 2,5% si supera solo nel 3,60% dei casi. [DA FISSARE: quale dei due]

**A · potenza della macchina.** Si fissa prima una **potenza finale minima** oppure una **perdita massima ammissibile** fra F e P, con la sua regola d'incertezza. [DA FISSARE]

**L e C.** Nessuna discordanza con il riferimento indipendente, seme per seme.

**Portata delle conclusioni.** Si dichiara prima se le conclusioni valgono scenario per scenario o se si vuole una garanzia congiunta su tutti gli scenari. Per affermare il controllo sull'intera famiglia di mercati serve giustificare il caso peggiore, oppure coprire le dipendenze e le dispersioni pertinenti. [DA FISSARE]

## 5 · Che cosa si congela prima

Pilota separato, semi di conferma, frequenza dei trade, dipendenza fra sedute, costi, dispersione, quote, veti, minimi, riferimento per gli esiti attesi, numero di repliche per scenario, criteri del §4.

## 6 · Caratteristiche dei criteri [CALCOLATO]

Calcolo esatto con aritmetica razionale in `laboratorio/taratura/taratura_binomiale.py` (uscita nel file `taratura_binomiale_output.txt`, identica su Python 3.13 e 3.9). Le cifre di DGS-29 bis tornano: 4,7604% (34 su 1.000), 6,8933% (33 su 1.000), 3,6014% (≤ 16 con tasso vero 2,5%).

**Potenza del controllo di eccesso** (segnala da 34 su 1.000), se il tasso vero di promozione al confine è:

| Tasso vero | 3,0% | 3,5% | 4,0% | 5,0% |
|---|---|---|---|---|
| Probabilità di segnalare | 25,28% | 59,21% | 85,37% | 99,41% |

**Probabilità di attestare il tetto in N** (≤ 16 su 1.000), se il tasso vero è:

| Tasso vero | 0% | 0,5% | 1,0% | 1,5% | 2,0% |
|---|---|---|---|---|---|
| Probabilità di attestare | 100,00% | 100,00% | 97,36% | 66,49% | 21,85% |

[DEDOTTO] Con 1.000 repliche un eccesso piccolo al confine (3%) passa inosservato tre volte su quattro. Se il titolare considera rilevante un eccesso di quell'ordine, servono più repliche nello scenario B. Il numero va scelto sull'eccesso economicamente rilevante, come chiede DGS-29 bis.

## 7 · Costo e posto nel piano

**Costo** [STIMA]: una verifica completa sintetica dura decine di secondi. Circa 3.000 repliche (con lo scenario B) fanno alcune ore per versione di Python.

**Dove sta nel piano:** dopo i 2 giri puliti di D-56, prima della fase 2 (accesso reale). Su carta si può preparare adesso (DGS-29 bis). Non cambia il codice della macchina: è uno strumento di prova nuovo, con i suoi test e i suoi mutanti. Un difetto che richieda una correzione va collegato al nuovo commit e sottoposto alle regole D-56. Prima dell'accesso si verifica, sul commit integrato in `main`, l'identità del percorso approvato e si riprovano i tratti cambiati.

## 8 · Decisioni chieste

1. **Al titolare:** fare la taratura prima di dichiarare la macchina «funzionante»; scegliere i criteri segnati [DA FISSARE] nel §4; congelare il protocollo.
2. **Al DGS:** parere sulla v0.2 prima del congelamento, in particolare sul numero di repliche dello scenario B.

## Provenienza delle integrazioni di DGS-29 bis

| Richiesta di DGS-29 bis | Dove è nel testo |
|---|---|
| Una replica = una corsa ordinaria completa, ambienti isolati | §1 |
| Media netta del generatore tarata con riferimento indipendente; pilota separato | §2 |
| Scenario al confine +0,20 R | §3 (B), §4 |
| F e P per replica nello scenario A; potenza minima fissata prima | §3 (A), §4 |
| L e C appaiati per seme, caso del target toccato dal minuto contraddittorio | §3 (L, C), §4 |
| Clopper–Pearson ≤ 16/1.000; eccesso da 34/1.000; corse fissate prima | §4, §6 |
| Scenario per scenario o garanzia congiunta | §4 |
