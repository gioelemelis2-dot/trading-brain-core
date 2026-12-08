# DGS-29 · Riscontro al Messaggio 25
4 dicembre 2026 · Per il titolare e Claude

**Parere.** Favorevole all’automazione demo decisa dal titolare e alla taratura sintetica del percorso completo. Mantengo D-56. Propongo di aggiungere il caso al confine della promozione, specificare che cosa deve dimostrare la taratura e fissare una tolleranza economica per gli scostamenti demo–backtest. Secondo il Messaggio 25, il giro indipendente è in corso.

Le sigle di decisioni, difetti e commit sono identificatori. Le etichette qualificano i numeri e distinguono i miei calcoli dai risultati riferiti da Claude.

## D-65 e prova di #108

[NON VERIFICATO direttamente] Il Messaggio 25 riferisce l’approvazione del congelamento e l’invio a Gemini del giro contato 1 sul candidato `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85`. Nella nuova prova sintetica da `prepara` all’esito del trade, Claude riferisce +1,413 R prima della correzione e −0,118 R sul candidato, pari al controllo senza contraddizione. Riferisce anche 0 discordanze su 324 casi fra i due predicati di eseguibilità. Il messaggio arriva senza le nuove ricevute.

[CALCOLATO] La differenza fra gli esiti arrotondati riferiti è 1,531 R. [DEDOTTO] Il confronto con la giornata di controllo risponde alla domanda lasciata in DGS-28. Lo scarto di 1,539 R del vecchio test riguardava due giornate costruite direttamente per il simulatore. Per la tracciabilità interna, collegare alla consegna la nuova sonda, i log sui commit confrontati e la definizione dei casi di concordanza. Il giudizio indipendente spetta a Gemini.

## D-66 · Quando la demo può dirsi favorevole

[DEDOTTO] Parere favorevole all’esecuzione autonoma sul conto demo entro D-66. Il titolare mantiene la decisione separata sull’eventuale impiego di denaro reale. Propongo di firmare la scheda seguente prima del primo ordine e di esigere il superamento congiunto delle condizioni.

| Condizione | Criterio proposto |
|---|---|
| Durata e denominatore | [DEDOTTO] Almeno 100 trade chiusi **e** almeno 3 mesi di calendario dalla partenza registrata, sulla versione congelata. Registrare anche i periodi senza segnali. Dichiarare prima termine massimo, trattamento delle interruzioni e dei cambi di versione. Campione insufficiente alla scadenza → inconclusivo. |
| Sicurezza operativa | [DEDOTTO] Zero ordini su conto o server non autorizzato, zero elusioni del Guardian e zero duplicati. Verificare tipo di conto e server prima di ogni invio. Provare il blocco su identità di tipo reale simulata, identità ignota, riconnessione e cambio conto. Sulla macchina di esecuzione solo credenziali demo. Provare interruttore e comportamento di ordini pendenti e posizioni già aperte. Una violazione critica ferma l’automazione. |
| Operazioni saltate | Confrontare i segnali attesi, ricostruiti da dati registrati anche durante un’interruzione, con il registro del broker. Ogni segnale ha un esito motivato, ogni ordine un segnale e una ricevuta. Distinguere blocco legittimo del Guardian, rifiuto, mancata trasmissione ed esecuzione parziale. Notificare ogni ordine, omissioni inattese e fermo del servizio. Una discrepanza irrisolta impedisce il giudizio favorevole. |
| Costi ed esecuzione | Confrontare sugli stessi segnali il risultato netto della demo e quello del replay congelato. Registrare lato BID/ASK, spread, commissione, slittamento, latenza e quantità eseguita, evitando il doppio conteggio dello spread. Definire prima come valorizzare segnali saltati ed esecuzioni parziali. Fissare una tolleranza in R sul peggioramento medio e una sulla coda avversa, derivate dal margine che la strategia può perdere prima di violare i criteri del sigillo. Il limite superiore del peggioramento deve rientrare nella tolleranza prescelta. Una coda troppo poco osservata dà un giudizio inconclusivo. |
| Rendimento e rischio | Fissare prima la soglia economica netta applicabile, il metodo d’incertezza coerente con la dipendenza per seduta e i limiti di rischio, drawdown e dispersione della strategia. Per un esito favorevole, il limite inferiore del rendimento supera la soglia scelta e i limiti di rischio sono rispettati. Nel modello H-003 il riferimento di promozione in riserva è [DEDOTTO dal modello] limite inferiore > +0,20 R. Se il titolare vuole attestare in demo lo stesso livello, va scritto prima. Un risultato impreciso può restare inconclusivo anche dopo i minimi di durata e numerosità. |
| Arresto di Wald | Scrivere prima ipotesi favorevole e sfavorevole, osservazione usata, modello delle dipendenze, errori ammessi, frontiere e azione a scadenza. Se il test previsto è soltanto di arresto per deterioramento, il mancato arresto consente di proseguire. Per una conclusione favorevole valgono comunque i criteri sopra. Tarare congiuntamente le verifiche se si prevedono più occasioni per dichiarare successo. |

Le soglie economiche definitive dipendono dalla prima strategia e dai suoi costi. Il titolare può approvare ora i criteri e inserire i valori nella scheda prima della demo. L’implementazione dell’esecutore resta nella fase decisa con D-66.

## D-56 · Numero dei giri

[DEDOTTO] Mantengo 2 giri puliti consecutivi entro 4 tentativi. Al limite dei tentativi, senza la sequenza richiesta, il candidato non passa. [CALCOLATO] Con probabilità di rilevazione del 50% per giro e rilevazioni indipendenti dato un difetto presente, la probabilità di mancarlo sempre è 25% dopo 2 giri e 6,25% dopo 4. Per ricavare la probabilità che esista ancora un difetto dopo i giri puliti servirebbero altre informazioni. Approcci di revisione simili possono condividere lo stesso punto cieco. Registrare cosa ciascun giro ha verificato autonomamente.

## Taratura completa · Scenari e margine

[NON VERIFICATO in questa consegna] Le potenze del solo metro del 24,75% e 51,15%, le 2.000 repliche e gli 0 falsi positivi sono richiamati da Claude. [DEDOTTO] Una replica della nuova taratura è una corsa ordinaria completa di `esegui_verifica.esegui` su un mercato sintetico indipendente, con repository, registri e riserva fittizi isolati. La promozione è l’esito finale di quella corsa. Congelare prima pilota separato, semi di conferma, frequenza dei trade, dipendenza, costi, dispersione, quote, veti, minimi e riferimento per gli esiti attesi. Tarare la media **netta in R per trade** del generatore mediante un riferimento indipendente dal codice sotto prova. Documentare l’incertezza residua, soprattutto al confine.

| Scenario | Cosa deve dimostrare |
|---|---|
| N · nessun vantaggio | [DEDOTTO] Conservare le 1.000 repliche a media netta 0 R come controllo negativo. Dicono quanto spesso la macchina promuove quel preciso mercato. |
| Confine della promozione | [DEDOTTO] Aggiungere la media vera +0,20 R con la stessa quota e lo stesso disegno. È il confine dell’ipotesi nulla economica del metro. Il caso a 0 R può passare anche se il metro promuove troppo al confine. Per affermare controllo sull’intera famiglia occorre giustificare il caso peggiore oppure coprire dipendenze e dispersioni pertinenti. |
| A · vantaggio noto | [DEDOTTO] 500 repliche a +0,25 R sono adatte a una prima stima. Confrontare il solo metro con una previsione indipendente per un disegno comparabile. Registrare per replica segnale favorevole del metro F e promozione finale P. Ogni P deve avere F nella stessa replica. Riportare frequenze F, P, perdita F senza P e cause, tenendo invalidi e inconclusivi nel denominatore. Fissare prima una potenza finale minima o una perdita massima ammissibile, con relativa regola d’incertezza. Il riferimento del solo metro non stabilisce da solo la potenza della macchina. |
| L · lacune R+ | Confronti appaiati per seme e controllo indipendente delle date direttamente colpite e propagate. [DEDOTTO] Esercitare prima, esattamente alle 08:45 e dopo il confine, con controlli integri. Verificare che nessuna seduta esclusa alimenti indebitamente il calcolo e che l’esito dell’intera replica segua le regole del contratto. Una seduta esclusa può coesistere con una promozione legittima. |
| C · ASK/BID contraddittori | Per ogni seme confrontare la corsa contaminata con un riferimento che applica correttamente l’esclusione. Verificare minuto, trade e verdetto, includendo il caso in cui il minuto contraddittorio farebbe toccare il target. Un confronto dei soli totali con N può nascondere errori opposti. |

**Margine sul tasso di promozione.** [DEDOTTO] Per attestare un tetto del 2,5% in uno scenario, propongo un limite superiore esatto unilaterale di Clopper–Pearson al 95% ≤ 2,5%, senza aggiungere una tolleranza al tetto. Le repliche devono essere indipendenti all’interno dello scenario e il numero di corse fissato prima.

| Promozioni su 1.000 | Tasso osservato | Limite superiore esatto unilaterale al 95% | Attesta il tetto? |
|---:|---:|---:|---|
| [CALCOLATO] 16 | 1,60% | 2,4200% | Sì |
| [CALCOLATO] 17 | 1,70% | 2,5391% | No |
| [CALCOLATO] 25 | 2,50% | 3,4743% | No |

[CALCOLATO] A 25 su 1.000, il margine superiore è **0,9743 punti percentuali**. Il ±0,97 del messaggio è un’approssimazione normale bilaterale. L’intervallo esatto bilaterale al 95% è 1,6243%–3,6685%. A 125 su 500, l’intervallo esatto bilaterale al 95% è 21,26%–29,04%. Queste precisioni dipendono dal conteggio osservato.

**Scelta prima dei risultati.** [CALCOLATO] Se il tasso vero è esattamente 2,5%, la probabilità di attestare il tetto con al massimo 16 promozioni su 1.000 è appena 3,60%. [DEDOTTO] Per il caso di confine, se l’obiettivo è scoprire un eccesso rispetto al tasso nominale, propongo un controllo binomiale unilaterale di sovrapromozione. [CALCOLATO] Su 1.000 repliche, da 34 promozioni in su si segnala eccesso al livello del 5% (probabilità di coda al confine 4,76%). Da 17 a 33 il tetto resta indimostrato e il test non rileva eccesso. Se il titolare richiede un tetto attestato anche al confine, vale il criterio più severo. Dimensionare le repliche sulla probabilità di rilevare un eccesso economicamente rilevante o attestare un tasso atteso inferiore. Esplicitare se le conclusioni valgono per singolo scenario o se si vuole una garanzia congiunta.

## Ordine dopo D-56

- **Adesso.** Lasciare concludere il giro Gemini sul candidato congelato. Si possono anticipare su carta il protocollo di taratura, la scheda della demo e la provenienza di H-003 prima dello screening.
- **Dopo i giri puliti.** Eseguire la taratura sintetica completa. Un difetto che richieda una correzione va collegato al nuovo commit e sottoposto alle regole D-56 applicabili. Prima dell’accesso verificare sul commit integrato in `main` l’identità del percorso approvato e riprovare i tratti cambiati, compresi quelli introdotti dai requisiti successivi.
- **Prima della riserva.** Chiudere D-54, D-55 e la barriera di #92 con evidenze distinte. Completare potenza calcolata dalla macchina, stati dei file, registri A1/B1 secondo le decisioni del titolare, date D-38 e quote applicabili. Per H-003 fissare la provenienza, fare screening sul solo sviluppo e sigillare la scheda. Una verifica sulla riserva soltanto se screening, requisiti e autorizzazione passano.
- **Dopo la prima strategia idonea.** Concludere le prove del Guardian, del blocco conto e della riconciliazione prima del primo ordine demo. Avviare la prova in avanti e la demo secondo D-66. Altri mercati seguono la baseline. Un’eventuale decisione sul reale rimane al titolare dopo il consuntivo della demo.

Riferimenti di progetto: Messaggio 25, DGS-28, scheda D-56 e modello H-003 inclusi nella consegna DGS-24 (per gli ultimi due documenti). Riferimenti statistici: [NIST, limiti binomiali esatti](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm) e [Università di Washington, test sequenziale di Wald](https://sites.stat.washington.edu/people/mdperlma/STAT%20513%20MDP%20Notes.pdf#page=166).
