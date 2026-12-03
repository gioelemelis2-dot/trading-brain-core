# DGS-28 · Congelamento per la revisione indipendente
3 dicembre 2026 · Risposta al Messaggio 24 · Per il titolare, Claude e Gemini

**Q1 · [DEDOTTO] Sì. Il candidato `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85` è tecnicamente pronto per il congelamento destinato alla revisione indipendente.** La campagna completa e la revisione interna del tratto mancante, che in DGS-27 erano pendenti, hanno ora ricevute. La scelta che rimane al titolare è approvare il perimetro D-56 prima di affidare il primo tentativo a Gemini. La scheda allegata si presenta ancora come bozza. La misura integrativa sul Mac può procedere sul proprio binario. Il suo risultato non è un prerequisito per la revisione sintetica.

**Q2 · [DEDOTTO] Per un’eccezione imprevista approvo la correzione di forma.** Testo proposto per l’operatore:

> Verifica interrotta dopo l’autorizzazione. La finestra potrebbe essere già stata letta. Nessun nuovo tentativo è stato avviato. Conservare la ricevuta e identificare la causa prima di rilanciare.

Usare questo testo nel ramo che conosce la fase raggiunta. Se lo stesso ramo copre anche impedimenti rimediabili, la stessa formulazione prudente è utilizzabile in entrambi i casi. Mostrare soltanto stato durevole e causa pubblicabile effettivamente disponibili. Il codice di processo riferito per il fermo è [NON VERIFICATO per ogni possibile eccezione] 2. Un file di integrità compromessa riconosciuto dal decoder continua a produrre I con esito durevole e consumo conservato. Per un imprevisto, eventuali modifiche di codice richiedono i controlli sul sigillo prima di riprendere. La frase proposta può essere inserita nel mandato come nota. Se Claude modifica il lanciatore, il nuovo commit va identificato e la prova CLI interessata va collegata a quel commit.

## Consuntivo ricalcolato

[CALCOLATO] L’archivio ha impronta SHA-256 `9ae950fc276c7486c0c0eeaaf37ba4d277c3055c39cf74531e11f22d370eaf16`. Ho ricalcolato tutte le 48 impronte del manifesto. Le 47 righe dell’indice coprono una volta ciascun file di documentazione o prova; il manifesto copre anche l’indice. Lo ZIP contiene inoltre il manifesto stesso. Il commit di ultima modifica di un log e il commit su cui è stata eseguita la prova hanno funzioni diverse.

[CALCOLATO dai log nominali] Ogni colonna di esiti vale separatamente per Python 3.13.18 e 3.9.25. Ho confrontato la coppia (corridore, identificatore) fra gli ambienti. La sigla PR01, per esempio, identifica mutazioni diverse in esecuzione e percorso.

| Corridore | Commit eseguito | Uccisi | Vivi dichiarati equivalenti |
|---|---|---:|---|
| Misura | `9ca1d90` | 19/19 | — |
| Diagnosi | `9ca1d90` | 17/17 | — |
| Simulatore | `f72acf6` | 44/44 | — |
| Verdetto | `9ca1d90` | 135/136 | VD13 |
| Esecuzione | `9ca1d90` | 302/302 | — |
| Percorso | `9ca1d90` | 157/158 | MF09 |
| **Consuntivo attribuito al candidato** | | **674/676** | **2** |

[CALCOLATO] Su `9ca1d90` il simulatore aveva 43/44, con O44 vivo e uscita 1. Sul candidato l’unico cambio di esito nella lista del simulatore è O44, ora ucciso. I mirati 6/6 e 2/2 sono già compresi nei rispettivi corridori. I log finali contabilizzano tutti gli identificatori senza un ulteriore sopravvissuto o un esito di timeout. I due equivalenti sono effettivamente vivi nei log; le motivazioni scritte restano attribuite a Claude. Nel gruppo di accettazione ho contato 19 test «ok» per interprete, comprese prove dal processo vero. I JSONL delle 26 sonde r20 sono identici fra i due ambienti, con tutti i flag di difetto falsi. La suite delle correzioni DGS-27 riporta 439 test verdi per interprete. Queste esecuzioni sono di Claude.

[DEDOTTO] Accetto il trasferimento degli altri corridori per questo congelamento sulla base di `DIFF-9ca1d90-f72acf6.txt` e del consuntivo. Il diff-stat allegato elenca come soli Python cambiati la prova del simulatore e la sonda di #108. La prima è stata esercitata sul candidato. La revisione interna documenta anche il tratto `7076374 → f72acf6`. [NON VERIFICATO] Non ho confrontato i due alberi Git, rieseguito il motore o osservato la rete e la macchina delle corse. Gemini potrà verificare l’identità della propria copia prima di iniziare. Non occorre ripetere l’intera campagna per giustificare la sola consegna.

## Riscontro alle sezioni del Messaggio 24

| Sezione | Evidenza e giudizio |
|---|---|
| §1 · D-64 | [DEDOTTO dall’estratto delle decisioni] Il titolare ha scelto propagazione fino al minuto dello spread incluso, filtro sugli estremi e integrazione sul medesimo sviluppo. L’integrazione autorizza il confronto interno dei prezzi interi con uscita a soli conteggi. L’apertura della riserva resta separata. |
| §2 · R+ | [CALCOLATO] I log della misura riportano 19/19 mutanti uccisi per interprete. [NON VERIFICATO] Il nuovo conteggio sul Mac manca. Conservare gli originali della prima misura e il commit effettivamente usato per la seconda. Scrivere «record a volume zero» quando si descrive il campo osservato. |
| §3 · #156 | [CALCOLATO] Nella sonda del record ASK mancante alle 08:45, prima è marcata 1 seduta, dopo sono marcate 21 date distinte; le mediane diverse restano 20. Il log riporta che in questa fixture i trade successivi non cambiano. La correzione protegge la valutabilità delle sedute dipendenti. Il caso senza minuti eseguibili e il controllo positivo sono collegati ai test indicati da Claude. |
| §4 · #108 | [CALCOLATO] Per lo stesso minuto contraddittorio l’indicatore di eseguibilità passa da vero a falso. I due scenari forniti direttamente a `simula` differiscono di 1,539 R sia prima sia dopo: la sonda costruisce a mano la giornata e salta `prepara`. [DEDOTTO] Il filtro ha una prova diretta; per attestare l’esito ordinario usare la prova di preparazione citata e seguire il minuto escluso fino alla simulazione. La barra al minuto lascia ignoto l’ordine dei movimenti al suo interno. Il nuovo filtro può cambiare i minuti utilizzabili e quindi i risultati anche se le regole del segnale restano le stesse. |
| §5 · #155 | [CALCOLATO dai record] Per il minuto doppio su ciascun lato il record riporta una causa con lato, data e categoria «minuto ripetuto», esito «non decidibile» e consumo già impegnato. [NON VERIFICATO] L’esaustività delle categorie riferite e l’assenza di testo sensibile in ogni canale non si deducono dai soli due esempi. L’identità ASK/BID riferita riguarda l’intera giornata. |
| §6 · #154 | [CALCOLATO dai log T1/T2] Nel T1 corretto risultano 0 aperture. Nel T2 corretto si osserva 1 lettura della finestra, 1 apertura e 1 esito. Per blocco fra processi e recupero dopo la morte la ricevuta identifica ora i test distinti. T1 rimane una sonda di arresto nello stesso processo. |
| §7 · Condizioni | [DEDOTTO] Campagna, sorgente del trasferimento e revisione interna hanno riscontri nominati. Formalizzare nel mandato la scelta sul perimetro e distinguere #92, D-54 e D-55. Il requisito sugli stati dei file resta «in parte» nella scheda D-56: i casi implementati sono materia della revisione; le parti aperte vanno dichiarate prima di conoscere i risultati. |
| §8 · Cronologia degli errori | [CALCOLATO] La sopravvivenza di O44 e la successiva uccisione sono osservabili nei due log. [NON VERIFICATO] L’ordine di scrittura degli altri test e le ragioni dei primi rossi sono dichiarazioni dell’autore. Conservare il fatto che le prove delle categorie e dell’inclusione delle 08:30 sono state aggiunte dopo il codice. |
| §9 · Decisioni richieste | [DEDOTTO] Parere favorevole sul candidato per revisione e formulazione del fermo indicata sopra. Il risultato della misura sullo sviluppo resta da ricevere. Nessun credito indipendente assegnato alle sonde preparatorie. |

**Due correzioni documentali per Claude.** Nel modello H-003, accanto a R+, è rimasta la frase «il prezzo è fermo e non nasconde tocchi». Sostituirla con «se entrambi i record del minuto hanno volume riportato zero, R+ considera il minuto privo di lacuna». Nell’estratto D-63 resta l’affermazione storica «sempre su entrambi i lati». Aggiungere una rettifica datata che richiami D-64 e il conteggio congiunto pendente, conservando il testo della decisione originale. Per la misura di contorno, la revisione interna segnala che `_eseguibile` replica la regola del simulatore. È sufficiente documentarne la concordanza sui casi rilevanti prima di usare quei conteggi per una decisione sulla qualità dei dati. Questi punti non impediscono di sottoporre il candidato a Gemini.

## Testo pronto per il titolare e per Gemini

**Decisione proposta al titolare.** «Approvo il congelamento di `f72acf6ad2bd0daa32b2536780aba8c4b98b4e85` per il primo tentativo di revisione indipendente D-56 sul perimetro dichiarato e su dati sintetici. D-54, D-55 e la barriera di #92 restano aperti per l’accesso reale. Mantengo tracciati la procedura di potenza, gli stati dei file, la provenienza B1 e le quote successive secondo la loro applicabilità. La riserva resta chiusa.»

**Mandato a Gemini dopo la decisione.** Verifica il commit nella tua copia fissa; registra ambiente e perimetro prima del giro. Controlla in modo indipendente il passaggio da `prepara` alla simulazione per #108, la propagazione dello storico per #156, le cause pubblicabili per #155 e l’esclusiva di #154 nel perimetro deciso. Per ciascun rilievo indica prova sintetica, osservato, atteso, impatto e gravità D-56. Distingui difetti del candidato, limiti noti e condizioni fuori perimetro. Il giro diventa «pulito» solo dopo averne valutato la ricevuta secondo D-56.

**Verifica riproducibile.** Il file `verifica_consegna_dgs24.py` accetta come unico argomento il percorso dello ZIP. Legge gli allegati senza eseguirne il codice e riproduce impronte, conteggi per corridore, confronto r20 e casi #108/#156.
