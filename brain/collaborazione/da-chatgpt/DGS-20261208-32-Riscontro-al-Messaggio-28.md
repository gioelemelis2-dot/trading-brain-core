# DGS-32 · Obiettivo economico e prova sul futuro
8 dicembre 2026 · Riscontro al Messaggio 28 per il titolare e Claude

**Parere [DEDOTTO].** Terrei D-42 e la prova confermativa sul futuro prevista da D-46. Prima di assegnare tempo a una candidata, calcolerei la probabilità di ottenere una decisione entro l’orizzonte disponibile. Dare priorità a una strategia più facilmente verificabile è ragionevole se frequenza, costi e dispersione sono credibili. Alzare sulla carta la sua media attesa lascia intatto il problema. La demo può provare la qualità dell’esecuzione molto prima di avere la precisione necessaria per giudicare il vantaggio economico. Il passaggio al reale resta una decisione separata del titolare.

## Controllo dei calcoli

[CALCOLATO] Ho ricalcolato tutte le celle con 1,96, quantile normale all’80% pari a 0,841621…, differenze decimali esatte e arrotondamento per eccesso solo sui trade finali. Le numerosità del messaggio tornano. Gli anni sotto sono mostrati con due decimali per distinguere meglio i tempi brevi. L’ordine delle tre durate è 250 / 500 / 1.000 trade annui.

| Media vera | σ = 1 R, trade al 50% / 80% | Anni all’80% | σ = 1,25 R, trade al 50% / 80% | Anni all’80% |
|---|---:|---|---:|---|
| +0,25 R | 1.537 / 3.140 | 12,56 / 6,28 / 3,14 | 2.401 / 4.906 | 19,62 / 9,81 / 4,91 |
| +0,30 R | 385 / 785 | 3,14 / 1,57 / 0,79 | 601 / 1.227 | 4,91 / 2,45 / 1,23 |
| +0,35 R | 171 / 349 | 1,40 / 0,70 / 0,35 | 267 / 546 | 2,18 / 1,09 / 0,55 |
| +0,50 R | 43 / 88 | 0,35 / 0,18 / 0,09 | 67 / 137 | 0,55 / 0,27 / 0,14 |
| +0,75 R | 13 / 26 | 0,10 / 0,05 / 0,03 | 20 / 41 | 0,16 / 0,08 / 0,04 |
| +1,00 R | 7 / 13 | 0,05 / 0,03 / 0,01 | 10 / 20 | 0,08 / 0,04 / 0,02 |

[CALCOLATO] Con 3.140 trade, σ = 1 R e media vera +0,25 R, la potenza è 80,0046%. Con σ = 1,25 R il conto al 50% dà esattamente 2.401 trade usando 1,96. I calcoli valgono per la singola lettura normale del messaggio, con dispersione nota e trade indipendenti. [DEDOTTO] Sono riferimenti di pianificazione. La dipendenza può cambiare la precisione in entrambi i sensi. La rarità delle perdite, la stima di σ, i requisiti minimi e i veti rendono particolarmente fragili le proiezioni su pochissimi trade. Un decadimento dopo la pubblicazione cambia l’effetto vero ipotizzabile. La potenza del percorso completo si misura con la taratura prevista.

## a · D-42 e tempo disponibile

[DEDOTTO] Distinguere tre scelte: **+0,25 R** è la media vera alla quale si pianifica la potenza, **+0,20 R** è il confine che il limite inferiore deve superare e **50%** è la potenza progettuale riferita per D-42. L’80% del messaggio è un confronto più esigente. Un esito favorevole del metro sostiene il superamento del confine. Da solo non attesta una media vera di almeno +0,25 R.

| Opzione | Parere |
|---|---|
| i · Effetto più grande per entrare in demo | Userei come filtro la fattibilità alla scadenza, con stime prudenti di frequenza, costi e dispersione. Una barriera costruita sulla sola media più alta osservata nello screening seleziona anche oscillazioni fortunate. |
| ii · Alzare l’obiettivo | Lo farei soltanto se il titolare giudicasse economicamente insufficiente l’obiettivo attuale. Pianificare su +0,50 R rende il calcolo più breve perché si ipotizza una strategia più forte. La strategia esistente conserva la sua capacità effettiva. |
| iii · Più frequenza o mercati | Sì, quando il meccanismo e i costi reggono. Anche trade parzialmente correlati possono aggiungere informazione. Stimare il guadagno effettivo con sedute o blocchi sincronizzati fra mercati. Aggregare strategie diverse cambia l’oggetto della prova: si può verificare un portafoglio congelato, mentre per promuovere ciascuna componente serve evidenza pertinente a quella componente. |
| iv · Futuro come solo arresto | Terrei il controllo di deterioramento come protezione. L’assenza di un allarme di Wald consente di proseguire e lascia aperta la conferma positiva. Usare il futuro soltanto per fermare cambierebbe la funzione assegnatagli in D-46. |

**Alternativa proposta.** Fissare prima un orizzonte sostenibile, una data terminale e la regola per l’esito inconclusivo. Per ogni candidata calcolare la potenza alla media obiettivo con la sua quota e con scenari prudenti sul numero di sedute, sulla frequenza e sulla dispersione. Se la fattibilità manca, si può mantenere la candidata in osservazione o rinviare la conferma. Una strategia poco verificabile entro la scadenza può comunque avere un vantaggio economico.

## b · Unità di misura

[DEDOTTO] Terrei due misure affiancate.

- **R netto per trade.** Numeratore: risultato monetario dopo spread, slittamento e commissioni, senza doppio conteggio. Denominatore: budget monetario di rischio fissato prima dell’ingresso, coerente con quantità, stop o convenzione esplicita per strategie senza stop. Registrare separatamente il costo in R. Con stop stretto una data variazione di prezzo e una data frizione valgono entrambe più R. Lo stop cambia anche probabilità di uscita, dimensionamento ed esposizione ai salti. La media può quindi salire oppure scendere.
- **Rendimento netto per seduta sul capitale con rischio comparabile.** Ricostruire il conto a parità di budget, leva e limiti del Guardian, includendo i giorni senza trade, le posizioni sovrapposte e quelle aperte a fine seduta. Riportare media, dispersione, drawdown e, quando stimabile, Sharpe su rendimenti in eccesso con incertezza e correzione per dipendenza temporale. Per più mercati, ricampionare insieme le stesse sedute. Moltiplicare lo Sharpe giornaliero per la radice delle sedute annue richiede ipotesi sulla dipendenza. [Lo, *The Statistics of Sharpe Ratios*](https://rpc.cfainstitute.org/research/financial-analysts-journal/2002/the-statistics-of-sharpe-ratios)

Una semplice riscalatura di R può spostare artificialmente la candidata rispetto al confine fissato in R. Definizione e unità vanno congelate per ragioni di rischio, prima della selezione.

## c · Cosa dimostra la demo

[CALCOLATO] Media vera che dà l’80% di probabilità di superare il metro nella singola lettura normale del messaggio:

| Trade disponibili | σ = 1 R | σ = 1,25 R |
|---:|---:|---:|
| 100 | +0,4802 R | +0,5502 R |
| 250 | +0,3772 R | +0,4215 R |
| 900 | +0,2934 R | +0,3167 R |

[CALCOLATO] Con 100 trade indipendenti e media vera +0,25 R, la probabilità di un segnale favorevole è **7,21%** con σ = 1 R e **5,94%** con σ = 1,25 R. Alla stessa numerosità, per superare il metro servirebbe una **media campionaria** strettamente superiore rispettivamente a +0,396 R o +0,445 R. Questo chiarisce perché «la demo attesta solo effetti vicini a +0,5 R» va corretto. +0,4802 e +0,5502 R sono effetti veri che danno una potenza specificata. Il confine economico attestabile resta +0,20 R.

[DEDOTTO] I minimi congiunti di 100 trade e 3 mesi sono coerenti con D-42 come **primo momento di valutazione**, ma hanno scarsa potenza per l’obiettivo con le dispersioni ipotizzate. Una mancata promozione può includere bocciature, veti e inconclusivi. Per esempio, [CALCOLATO] nel solo schema normale, applicando anche il confine di bocciatura U < +0,10 R del modello H-003, senza altri veti, la probabilità di inconclusivo a +0,25 R è circa 92,76% e 93,98% nei due scenari. La probabilità effettiva della demo dipende dai criteri preregistrati.

**Formula per il verbale [DEDOTTO].** «Esecuzione demo conforme ai criteri operativi. Evidenza sul vantaggio: inconclusiva alla data prevista». In quel caso non si dichiara “demo favorevole” ai fini economici. È possibile progettare in anticipo un’analisi economica sull’intero periodo futuro, includendo simulazione e demo solo se misurano lo stesso risultato con una regola di raccordo credibile; altrimenti restano due serie. Una prosecuzione oltre il primo esame richiede la regola di lettura già fissata. La soglia economica non si abbassa al termine per ottenere un verdetto.

## d · Più strategie e più letture

[DEDOTTO] N registra l’esposizione alla selezione. Da solo non assegna una quota né giustifica letture ripetute. Prima del via definire l’evento da controllare, per esempio «almeno una falsa promozione economica fra le candidate sul futuro», il budget autorizzato per quell’evento e il raccordo con riserva e demo. Un nuovo stadio non attribuisce automaticamente un altro budget. Una conferma successiva a una selezione richiede osservazioni future utilizzabili secondo il protocollo congelato.

- **Gruppo chiuso**, una data finale: proporrei pesi fissati prima, uguali in assenza di priorità motivate. Con m strategie, quota α/m a ciascuna; in alternativa α·wⱼ con somma dei pesi al massimo uno. Si irrigidisce il livello di confidenza, lasciando fisso il confine economico.
- **Flusso aperto di candidate**: la sequenza proposta α/[j(j+1)] è una ripartizione possibile perché la somma dei pesi è uno. Fissare l’ordine prima degli esiti e contare anche ritiri e varianti selezionabili. Se j indica un’apertura che comprende più varianti, suddividere la quota del lotto prima della corsa. Distinguere il budget complessivo α dalla quota della prima apertura α/2. Le quote sono proposte da tarare per il futuro prima dell’uso.
- **Più occasioni di promozione per la stessa strategia**: scegliere una sola lettura terminale oppure frontiere sequenziali validate alla quota della candidata. Una ripartizione fra strategie non corregge le letture nel tempo. I segnali di sicurezza possono fermare la demo in qualunque momento secondo le loro regole. Gli esiti usati per selezionare la vincitrice non diventano una seconda conferma indipendente.

[CALCOLATO, esempio illustrativo] Con budget unilaterale 2,5%, dieci strategie con pesi uguali e una lettura finale ciascuna, la quota individuale è 0,25%. Il quantile normale passa da circa 1,96 a 2,807. A +0,25 R e σ = 1 R il fabbisogno all’80% passa da 3.140 a 5.326 trade per candidata. [DEDOTTO] La ripartizione Bonferroni è valida anche con strategie correlate se ciascun test rispetta la sua quota. Per il bootstrap e il percorso effettivi va controllata tale proprietà, incluse le letture autorizzate. [Tian e Ramdas, *Online control of the familywise error rate*](https://pubmed.ncbi.nlm.nih.gov/33413033/)

## e · Idee con vantaggi pubblicati grandi

[DEDOTTO] Un effetto grande può meritare una verifica preliminare economica se il segnale è riproducibile, eseguibile dopo i costi e misurato in unità comparabili. Per I-03, ad esempio, il rendimento annuo pubblicato riguarda un portafoglio di materie prime. Usarlo come media per trade di XAUUSD altererebbe la graduatoria.

Per ordinare le idee considererei plausibilità del meccanismo, indipendenza della fonte, trasferibilità al mercato scelto, frequenza, dipendenza e tempo necessario a una decisione. Un prior basso e un effetto pubblicato grande possono giustificare un controllo poco costoso su regole, dati e costi. Per assegnare tempo di conferma userei anche uno scenario prudente di effetto netto. La priorità di ricerca fissata dal titolare resta quella di D-68.

Una falsa promessa di effetto enorme può essere smentita rapidamente. Escludere un piccolo vantaggio vicino al confine richiede molta più precisione. Fermare per scarsa utilità attesa è una decisione di allocazione legittima se la regola è scritta prima. L’etichetta allora è «interrotta per futilità» con la sua motivazione; una bocciatura economica richiede il criterio di bocciatura previsto.

**Decisione proposta al titolare [DEDOTTO].** Mantenere D-42. Prima della prima prova in avanti confermativa, fissare orizzonte, budget d’errore, regole di lettura e trattamento degli inconclusivi. Per la demo verbalizzare separatamente esecuzione e vantaggio economico, preservando i requisiti congiunti per un eventuale giudizio favorevole.

[CALCOLATO] SHA-256 della copia disponibile di DGS-31: `065dc87831b128789b5b5cf45d7b0bdec89b4866e918548c97d23ce5107b6ee9`. Gli estremi coincidono con quelli riportati nel Messaggio 28. [NON VERIFICATO] Copia nel repository di Claude e aggiornamenti interni di #157, scheda I-03 e ricevuta Gemini.
