# Casi d'accettazione dell'ultimo lotto · DGS-21 con le rettifiche di DGS-22 · 27/11/2026

**Fonti:**
- `collaborazione/da-chatgpt/DGS-20261126-21-casi-accettazione-e-tolleranze-D2.md` (casi e lettere di risposta);
- `DGS-20261127-22-riscontro-Gemini-per-Claude.md` (rettifiche).

La revisione preparatoria di Gemini, a cui DGS-22 risponde, **non è nel repository**: la conosco solo attraverso DGS-22.

**Come leggere la colonna «Codice attuale».** Indica il commit, la prova disponibile e lo stato:
- **conforme:** l'atteso è osservato da un test o da una sonda;
- **scarto:** il comportamento è diverso dall'atteso, ed è provato;
- **da provare:** manca la prova;
- **aperto:** non è implementato.

«Sonde r20» indica le sonde di chiusura di Gemini rieseguite da me sul codice `0c28299` (`ricevute/2026-11-26-verifica-r19/VERIFICA-SONDE-CHIUSURA.md`). **Nulla qui sostituisce la ricevuta sul candidato congelato**, che deve osservare ogni riga dal processo reale.

## 0. Rettifica numerica di DGS-22, da applicare subito

- Per la prima apertura di P1 con una variante, la spesa è **0,025 = 1/40**, non 0,05: l'atteso `alfa_speso = 0.05` riferito a Gemini è **sbagliato**.
- Le 1.489 date consumate sono i giorni di calendario dal 04/01/2010 al 31/01/2014 inclusi.

[CALCOLATO qui] `(date(2014,1,31) − date(2010,1,4)).days + 1 = 1489`. La quota dal registro, `RV.quota(0.05, 1, 1)`, vale `0.025`: test `TestQuotaEsatta` (`29750b5`) e V-149 delle sonde r20.

## 1. Lettere di risposta (DGS-21) e codici d'uscita attuali

**DGS-22 ritira** la proposta di codice 0 per I e Q: si congela l'interfaccia esistente, dopo averla verificata. Il codice attuale si legge da `esegui_verifica.main`:
- `ValueError` o `NonSigillata` → **2**;
- esito tecnico «completata» o «rapporto rigenerato» → **0**;
- ogni altro esito tecnico («file difforme», «rifiutata per quota») → **3**.

| Lettera | Atteso (DGS-21, con le rettifiche di DGS-22) | Codice attuale | Stato |
|---|---|---|---|
| P | 0, completata, promossa; S, V, E; letture (1,1) | 0 | **conforme** (`test_percorso_ordinario_promossa`; V-143…V-149) |
| F | 2, fermo preliminare con causa; niente scritto; (0,0) | 2 | **conforme** nei casi provati (righe sotto) |
| G | 2, tentativo con causa e istantanea; S; (1,0); P1 aperta | 2 | **conforme** (`test_giorno_omesso_nel_registro_dello_scaricamento`, `23eab88`; S-147a/b) |
| A, W, C | attesa di conferma / ripresa sospesa / conferma | — | **aperto** (D-55 non è implementato) |
| I | errore nei dati, verdetto «non decidibile», consumo conservato | **3** («file difforme») | **ricevuta dal processo vero fatta il 01/12** (`test_file_difforme_dal_processo_codice_3`: un byte in più in un file ASK della finestra, registro dello scaricamento invariato; manifesto passato, autorizzazione, fermo alla lettura; codice 3, «non decidibile», consumo conservato, causa col giorno, rapporto scritto). Pronto da congelare col candidato **Esteso il 02/12 (#155):** anche un file con i byte del manifesto ma non decodificabile (minuto ripetuto, OHLC incoerente, troncato) e l'ASK identico al BID nella finestra danno I, senza prezzi nella causa (`test_155_*`, anche dal processo vero); prima uscivano con codice 2 e senza esito |
| T | 2, fermo per ambiente dopo la lettura e prima dell'esito; S e V, nessuna E; (1,1) | 2 | **conforme** (`test_ambiente_ricontrollato_prima_dell_esito`, `096de07`; S-146b). Dal 02/12 il lanciatore dice «FERMATA DOPO L'AUTORIZZAZIONE…» invece di «RIFIUTATA prima dell'autorizzazione o della lettura» (#155, `test_155_fermo_dopo_l_autorizzazione_detto_dal_main`) |
| R | 0, rapporto rigenerato con byte identici; (0,0) | 0 | **conforme** (`test_ripresa_dopo_il_verdetto_senza_rileggere`; V-145, V-146) |
| Q | rifiuto durevole per quota, nessuna apertura | **3** («rifiutata per quota») | **ricevuta dal processo vero fatta il 01/12** (`test_rifiutata_per_quota_dal_processo_codice_3`: scheda con m = 2; codice 3, nessuna apertura, nessun consumo, rifiuto durevole). Pronto da congelare col candidato |

Il nome di uno stato, da solo, non prova la compatibilità della riga di comando (DGS-22). Per ogni esito serve una ricevuta dal processo reale, con codice, stato tecnico e verdetto.

## 2. Requisito 1 · D-55, pubblicazione e testimone

**Opzione proposta: (ii).** È una decisione del titolare (D-55), ancora da prendere.

**Rettifiche di DGS-22:**
- la conferma persa va separata dalla storia divergente;
- nella sequenza valida, l'autorizzazione è già pubblicata quando il testimone la conferma;
- un testimone più avanti del remoto è un'incoerenza da riconciliare;
- l'istante originale dell'autorizzazione si conserva, e il tempo del nuovo tentativo si registra a parte.

| Caso | Atteso | Codice attuale |
|---|---|---|
| Conferma persa e ripresa A → C → R | Una sola autorizzazione per P1, una spesa di 0,025, la stessa impronta, un solo esito. Incrementi del caricatore: A (1,0), C (0,1), R (0,0). Per C da una copia nuova serve uno screening completo, durevole e legato all'impegno. Osservare gli accessi effettivi ai dati: una chiamata al caricatore può aprire più file | **aperto** |
| Storia incompatibile | Nessuna lettura né nuova spesa, anche da copia nuova e con un'altra prenotazione: W per la vecchia P1, F per una richiesta nuova | In parte: il rifiuto per storia divergente c'è già (#145, `7edaa2a`; S-145). Il testimone è **aperto** |
| Conferme concorrenti a turni fissati | Il secondo lavoratore trova il record completo e rigenera il rapporto senza accedere ai dati | **aperto** (manca il testimone). Per la rigenerazione senza letture vedi R |

## 3. Requisiti 12–18

| Req. | Caso (DGS-21, con le rettifiche di DGS-22) | Atteso | Codice attuale |
|---|---|---|---|
| 12 · #143 | `--scheda PERCORSO` e `--scheda=PERCORSO`, anche con gli argomenti in ordine diverso | P, stesso oggetto logico | **conforme** per le due forme (`test_forma_con_uguale_accettata`, `test_positivo_completo_dal_lanciatore`, `f38f938`; S-143 c, V-143). L'ordine diverso, con le forme `=X` mescolate, dal processo vero: **conforme, provato il 01/12** (`test_ordine_diverso_e_forme_con_uguale_dal_lanciatore`: codice 0, «completata», rapporto identico al record); **confronto con l'invocazione canonica dallo stesso stato iniziale, 02/12** (`ca4f085`): stesso record, stessa impronta dell'impegno, stessi byte del rapporto |
| 12 | `--scheda` ripetuta, anche con lo stesso valore; opzione abbreviata | F «argomenti» | **conforme** (`test_doppia_scheda…`, `test_abbreviazione…`, `TestOpzioniDellEsecutore`; S-143 a) |
| 12 | **Un'altra opzione ripetuta** (`--registro`, `--ora`, …) | F «argomenti» | **conforme dal 29/11** (#153 corretto: `test_opzione_ripetuta_rifiutata_prima_di_eseguire`; mutanti EV63–EV64). Prima: scarto, l'esecutore usava l'ultimo valore |
| 12 | Argomento posizionale inatteso; opzione obbligatoria assente o vuota | F | **conforme, provato dal processo il 01/12.** Posizionale, `--ora` assente, opzione sconosciuta: errore di `argparse`, codice 2, registro invariato, nessuna riserva (`test_argomenti_non_validi_dal_processo`). Vuote, in un repository pronto: `--ora ""` → «non è nel formato», `--prenotazione ""` → «prenotazione '' sconosciuta», codice 2, registri invariati, nessun rapporto (`test_valori_vuoti_dal_processo`) |
| 12 | Sigillo senza uno dei moduli obbligatori; identità della scheda diversa | F «sigillo incompleto» / «identità difforme», codice applicativo non avviato | **conforme** (`test_sigillo_senza_esegui_verifica…`, `TestIdentitaDellaScheda`; S-143 b). Per attestare il lanciatore stesso serve una base di fiducia esterna: **aperto**, D-54 |
| 13 · #144 | Anomalia già nel catalogo (feriale vuoto, assente o incompleto; 20 feriali vuoti) | G, nessuna coppia di verifica | **conforme dal 02/12** (#144, `c95a08e`): «seduta attesa senza dati» → G, tentativo, nessun consumo, anche per venti sedute e per una data accessoria (`test_seduta_attesa_senza_dati_nel_catalogo_e_G`); mutanti EV70, EV71 uccisi su 3.13 e 3.9. Prima: S-144 «promossa» |
| 13 | Lacuna vista solo nei dati, dopo il consumo | Data e causa registrate, consumo conservato. **Rettifica DGS-22:** senza un veto accertato, «non decidibile»; con un veto accertato e indipendente dalla lacuna, «bocciata per veto» (precedenza di D-35), con la lacuna nel rapporto. Se la lacuna tocca il blocco decisivo, il veto non è accertato | **conforme dal 02/12** per le lacune di sessione (file vuoto o incompleto): «non decidibile» con data, lato e causa, consumo conservato; veto su blocchi completi → «bocciata»; lacune in ogni blocco → veto non accertato (`TestLacuneNeiDati`); mutanti EV72–EV77, VD135–VD136 uccisi su 3.13 e 3.9 |
| 13 | Sedute davvero senza operazioni (**rettifica DGS-22**) | Congelare il calendario e i dati indispensabili (due lati, date accessorie). Provare separatamente: lacuna nell'intervallo d'apertura, su un solo lato, nel periodo storico del segnale. Una data accessoria difettosa identifica anche le sedute che rende non valutabili. Solo una seduta valutabile senza segnali dà (0,0), allineata con l'elenco impegnato | **conforme dal 02/12 con la regola R+** (#109 corretto, D-62, D-63; `ed4d0f8`, `928f155`): lacuna nell'intervallo d'apertura, un solo minuto dopo l'ingresso, un lato solo, confine 08:44/08:45, sovrapposte, bordo, data accessoria; un minuto senza scambi su entrambi i lati non è lacuna; una lacuna dalle 08:45 lascia identici lo storico e le sedute successive, una nel range li cambia (`TestDipendenzaDelloStorico`, `19eec80`). Mutanti EV73–EV75, CB04, EV81–EV89, CR01 uccisi su 3.13 e 3.9. Prima: conformi un solo lato, data accessoria, storico del segnale; **non conforme: lacuna nel solo intervallo d'apertura** (prova del 02/12): BID → la seduta diventa (0, 0); **ASK → la seduta diventa una perdita (−1,08 R invece di +1,42 R)**, nessuna lacuna registrata. È #109, riaperto: serve una soglia per gli intervalli usati dalla strategia (domanda al DGS) |
| 14 · #145 | Ipotesi/variante già verificata nella storia; budget diverso da D-38; testa incompatibile; date già consumate altrove; storia non riconciliabile | F, prima della quota, dello screening e della spesa | **conforme** (`TestAncoraEStoria`, `TestAlfaTotale`, `7edaa2a`; S-145 a/b) |
| 14 | **Una sola data** già consumata nella finestra proposta, anche con un'altra prenotazione (DGS-22) | F | **conforme, provato il 29/11:** `test_una_sola_data_consumata_in_un_altra_versione`, con un giorno in comune all'inizio e alla fine e il controllo adiacente. Mutanti EV68 ed EV69 (confronti stretti) uccisi su 3.13 e 3.9; il test vecchio non li vedeva |
| 14 | Concorrenza sulla stessa chiave, a turni fissati | Un solo vincitore; il perdente ha codice 2, nessuna nuova autorizzazione, nessuna V né E, nessuna lettura dal ricontrollo | **Scarto trovato il 01/12 e corretto (#154).** Turni fissati, stessa prenotazione, entrambe dopo lo screening: se la seconda arriva al ricontrollo **mentre la prima legge**, il codice di prima le dava l'autorizzazione della prima come «ripetizione tecnica» e la seconda leggeva (2 letture). Ora il registro riceve lo stato visto all'inizio e rifiuta: «verifica già autorizzata», codice 2, nessuna scrittura, nessuna lettura; la prima finisce; totale una A, un consumo, un esito, una S, una V, una E, una lettura (`test_stessa_chiave_*`, `TestStessaChiaveConcorrente`). Chiavi diverse, finestra sovrapposta in storie separate: «date già consumate» prima della lettura (`TestAncoraEStoria`, `test_una_sola_data_consumata_in_un_altra_versione`). **Residuo chiuso il 02/12** (`fd9186f`, D-62): esclusiva di lettura della riserva; un secondo processo che parte mentre il primo legge si ferma, «verifica in corso in un altro processo», codice 2, nessuna lettura, registri invariati, anche dal processo vero; alla morte del primo il blocco è rilasciato e la ripresa completa con un'autorizzazione e un esito. Mutanti EV78–EV80, PR25, PR26 (ed EV09, riallineato) uccisi su 3.13 e 3.9. Perimetro: una copia, una macchina. Prima: residuo dichiarato, indistinguibile da una ripresa, rinvio a D-55 |
| 15 · #146 | Ora impossibile; soglia non finita; ipotesi vuota o fatta di spazi | F, nessuna scrittura di sviluppo | **conforme** (`TestRegressioniR1906`, `096de07`; S-146c/d/e) |
| 15 | Ambiente cambiato dopo la lettura / ripresa in ambiente incompatibile | T / F senza rigenerare; ripristinato l'ambiente, R | **conforme** (`test_ambiente_ricontrollato_prima_dell_esito`, `…alla_ripresa`; S-146b) |
| 15 | Fuso (**rettifica DGS-22**): fuso locale del processo e calendario di Londra sono due proprietà distinte. Per il calendario serve un oracolo indipendente sugli istanti UTC e sulle date di seduta ai confini dell'ora legale | Profilo ammesso: stessi istanti, seduta giusta. Profilo errato: fermo prima dell'autorizzazione | Fermo con tzdata errato: **conforme** (`test_fuso_alterato_*`; S-146a). Fuso locale del processo (`TZ=America/New_York`) senza effetto: **osservato** (S-146a). Oracolo esplicito: **conforme, aggiunto il 01/12** (`test_oracolo_indipendente_del_fuso_ai_confini_dell_ora_legale`: 27/03/2026 08:00 UTC e 30/03 07:00 UTC = 08:00 locali; 29/03 23:30 UTC = 30/03 locale; 25/10 00:30 e 01:30 UTC = 01:xx locali, prima e dopo il cambio) |
| 15 | Inversione del verdetto in S-146a ([NON VERIFICATO] per DGS-22) | — | **Riprodotta da me** sul commit `7f35740`: stessa impronta dell'impegno, «promossa» +0,5363 contro «bocciata» −0,2796. Log: `ricevute/2026-11-26-verifica-r19/log/sonde_chiusura_gemini_su_7f35740_py313.jsonl`, commit `b906018` |
| 16 · #147 | Nel catalogo di verifica: dominio estraneo, data dell'URL diversa, impronta vuota, di lunghezza errata o non esadecimale, ciascuno da solo | G | **conforme** (`test_manifesto`, `898b0aa`; S-147a/b) |
| 16 | **Controlli di provenienza su entrambi i cataloghi** (DGS-22): un catalogo di sviluppo invalido ferma prima di S e delle letture | F prima di S | La funzione è la stessa per i due cataloghi. Il fermo dello sviluppo prima di S per anomalie è provato (`test_registro_dello_scaricamento_dello_sviluppo_con_anomalie`). **conforme, provato il 29/11:** `test_provenienza_controllata_anche_nel_catalogo_di_sviluppo` (dominio e impronta), fermo prima di S, nessuna lettura |
| 16 | Convenzione delle date nell'URL (mese contato da 0) | Verificata sulla specifica della fonte | [NON VERIFICATO] sulla fonte. **Provato solo** che l'uscita di `url_giorno` è identica in tutte le versioni dal 15/11 (v2.18) |
| 16 | Digest valido ma byte difformi alla lettura | I, «file difforme» | **conforme** nel comportamento (`test_file_difforme_dopo_l_autorizzazione`). Codice 3 dal processo vero: provato il 01/12 (§1) |
| 17 · #148 | Destinazione già cartella o genitore indisponibile | F | **conforme** (`test_rapporto_cartella…`, `29750b5`; S-148) |
| 17 | **Errore tardivo di consegna**, dopo record ed esito durevoli | 2 «rapporto non consegnato», consumo ed esito conservati, nessun rapporto parziale; riparata la destinazione, R | **conforme dal 29/11** (#152 corretto: `TestConsegnaTardivaDelRapporto`; mutanti EV65–EV67). Prima: scarto: record, esito, S, V ed E sono durevoli e la ripresa dà R con byte identici, ma il processo esce con **codice 1 e traceback** (`OSError` non catturato) e lascia un **file temporaneo orfano**. Prova: `ricevute/2026-11-27-accettazione/` |
| 18 · #149 | Budget D-38, prima apertura, una variante | P | **conforme** (V-149) |
| 18 | Prima apertura con due varianti | Q | Quota 1/80 ≠ 2,5% → «rifiutata per quota», codice 3 (`test_quota_non_collaudata…`). Codice 3 dal processo vero: provato il 01/12 (§1) |
| 18 | Budget fuori da D-38, anche con la quota che coinciderebbe | F «budget invalido» | **conforme** (`TestAlfaTotale`; S-149: «α 0,15 diverso da D-38») |

## 4. Che cosa ne segue per il lotto

**Scarti trovati il 27/11 e corretti il 29/11** (test rossi prima; mutanti EV63–EV67 5/5 su 3.13 e 3.9; log `ricevute/2026-11-27-accettazione/log/chiusura_152_153.log`):
- **#152:** errore tardivo di consegna del rapporto. Ora dà codice 2, senza file orfani, e la ripresa R ha byte identici;
- **#153:** un'opzione ripetuta ora dà un fermo F con codice 2.

Per il congelamento servono gli esiti sul commit candidato (DGS-25).

**Prove aggiunte il 29/11:**
- una sola data in comune, all'inizio e alla fine, con il controllo adiacente;
- la provenienza nel catalogo di sviluppo.

**Prove aggiunte il 01/12** (verdi su 3.13 e 3.9):
- l'oracolo del fuso;
- l'ordine diverso degli argomenti;
- gli argomenti assenti, posizionali, sconosciuti e vuoti dal processo;
- la concorrenza a turni fissati, che ha trovato **#154** (corretto, test rossi prima).

- le ricevute dal processo vero per i codici 3 di I e Q.

Nessuna riga resta «da provare».

**Aperti:**
- (chiusi il 02/12: #109 con la regola R+; il residuo di #154 con l'esclusiva di lettura);
- D-55, cioè A, W, C e il testimone;
- l'attestazione del lanciatore (D-54).

**Interfaccia:** ricevuta dal processo vero fatta per i codici 3 di I e Q (01/12); si congelano col candidato.

## 5. Casi del giro contato 1 (D-71, 12/12/2026)

Regole: `piano/REGOLE-V2-GIRO1.md`. Ogni caso si prova prima sul vecchio candidato (prova rossa) e poi sul nuovo. Il codice d'uscita si controlla insieme a messaggio, stato e seguito.

| Difetto | Caso | Atteso | Stato |
|---|---|---|---|
| #158 | Storico con sedute saltate (meno di 24 minuti del range) dentro le 20 successive alla lacuna | Non valutabile fino a 20 osservazioni successive certamente ammesse (sonda C-01: la seduta 10 + 21 non è valutabile) | provato sul ramo (12/12, `71e888a`): rosso sul codice di prima e su `f72acf6`, verde dopo (`test_158_seduta_saltata_e_ammissione_incerta`, casi A e C); da riprovare sul candidato da congelare |
| #158 | La lacuna cambia la selezione (24 → 23 minuti) | Copertura delle 20 successive conservata; nessun falso via libera | provato sul ramo (12/12, `71e888a`): caso B, verde prima e dopo (controllo: la copertura delle 20 successive c'era già); caso C rosso prima, verde dopo; da riprovare sul candidato da congelare |
| #158 | 19, 20 e 21 osservazioni intermedie; ammissione incerta al confine 23/24; lacune sovrapposte; data accessoria | Date, storico e primo giorno recuperato uguali al riferimento autonomo da `prepara` | provato sul ramo (12/12, `71e888a`): `TestStoricoIncerto158`, rosso prima (funzioni mancanti), verde dopo; storico e primo giorno recuperato confrontati con lo storico effettivo di `prepara`; da riprovare sul candidato da congelare |
| #159 | Spread ai minuti 08:29, 08:30, 16:44, 16:45, 16:46; quotazioni esterne alla sessione cambiate | Spread solo in [08:30, 16:45); storico ed esiti invariati; senza spread «spread indisponibile», seduta non valutabile (C-02) | provato sul ramo (12/12, `a5ed367`): `TestFinestraDelloSpread159`, 3 prove rosse prima (5 sotto-casi), verdi dopo; codice di prima identico a `f72acf6`; da riprovare sul candidato da congelare |
| #159 | Cambiano solo dati successivi alla decisione | Decisione della seduta invariata | provato sul ramo (12/12, `a5ed367`): verde prima e dopo (controllo: la proprietà valeva già); da riprovare sul candidato da congelare |
| #160 | Errore del sistema operativo all'apertura e durante la lettura, dopo l'autorizzazione | Codice 2, avviso DGS-28, nessun esito definitivo; ripresa possibile. Dati difformi (I): codice 3 | provato sul ramo (13/12, `de46999` e `42843c3`): guasto all'apertura e a metà lettura, poi ripresa, anche con il guasto persistente; dal processo vero e dal `main`; caso I invariato (codice 3); rosse sul codice di prima e su `f72acf6`, verdi dopo; da riprovare sul candidato da congelare |
| #161 | Ripresa già autorizzata fermata prima della lettura; arresto prima di acquisire lo stato; avvio concorrente | Messaggio «Ripresa interrotta…» o «Stato dell'autorizzazione non verificabile…»; nessuna ripetizione automatica | provato sul ramo (13/12, `de46999` e `42843c3`): ripresa fermata prima della lettura, arresto prima di acquisire lo stato, avvio concorrente, registro illeggibile, registro della riserva non canonico; nessuna ripetizione automatica; rosse sul codice di prima e su `f72acf6`, verdi dopo; da riprovare sul candidato da congelare |
| #162 | Minuto contraddittorio prima dell'ingresso (range, spread, segnale, ingresso) | Seduta non valutabile, nessun ordine, ingresso non spostato | provato sul ramo (12/12, `4f5c461`): `test_prima_dell_ingresso_seduta_non_valutabile_senza_ordine` (range 08:10, spread 08:30, chiusura del segnale 08:44, ingresso 08:45; acquisto e vendita), `test_s05b_picco_falso_nel_range_e_falso_segnale`, `test_giornata_senza_segnale_con_chiusura_contraddittoria`, `test_seduta_non_valida_con_minuto_contraddittorio_prima_dell_ingresso`; dal processo intero `test_prima_dell_ingresso_disciplina_della_lacuna` (08:10: la seduta e le 20 successive; 08:45: solo la seduta) e `TestCriterioContraddittorio162`; rosse sul codice di prima e su `f72acf6`, verdi dopo; da riprovare sul candidato da congelare |
| #162 | Minuto contraddittorio a posizione aperta (C-05 e #108, due direzioni, solo stop, solo target, entrambi, nessuno, apertura oltre il livello, due estremi errati) | Posizione registrata, esito indeterminato, verdetto «non decidibile» salvo veto accertato indipendente; respinti +1,42236 R e lo stop imputato | provato sul ramo (12/12, `4f5c461`): `test_a_posizione_aperta_esito_indeterminato_nelle_due_direzioni` (2 direzioni × 5 casi, ogni componente e massimo e minimo insieme), `test_c05_lo_stop_non_diventa_target_e_non_si_imputa`, `test_minuto_dell_uscita_contraddittorio`; dal processo intero `test_c05_a_posizione_aperta_esito_indeterminato_non_decidibile` (C-05, massimo e minimo: «non decidibile», coppia ignota, record, rapporto, consumo) e `test_veto_accertato_o_no_con_esiti_indeterminati`; rosse sul codice di prima e su `f72acf6`, verdi dopo; da riprovare sul candidato da congelare |
| #162 | Anomalia dopo l'uscita; chiusura ordinaria su dati integri | Uscita accertata conservata; esito normale | provato sul ramo (12/12, `4f5c461`): `test_controllo_dopo_l_uscita_nessun_effetto` e `test_controllo_minuti_non_usati_prima_dell_ingresso` verdi prima e dopo (controlli: la proprietà valeva già); dati integri di C-05: −0,99954 R e «promossa» (`test_c05_controllo_dati_integri_e_minuto_dopo_l_uscita`: le voci esistenti erano giuste anche prima, quelle nuove del record mancavano); da riprovare sul candidato da congelare |
| #163 | Date accessorie che danno meno di 20 osservazioni (C-06: 0, 10, 20) | F prima di scritture e letture; insufficienza solo nei dati → riga 13 con consumo conservato | provato sul ramo (12/12, `2003277`): C-06 con 0, 10, 20 e 25 date accessorie e sviluppo con 19 sedute in F, nessuna scrittura né lettura; 26 e 27 accettate, letture dalle sole date impegnate; 19 sedute ammesse nei dati → «non decidibile» con consumo conservato, veto accertato conservato; dal processo vero codice 2; rosse sul codice di prima e su `f72acf6`, verdi dopo; da riprovare sul candidato da congelare |
| #164 a | Destinazione del rapporto non creabile: rilevabile prima / sopravvenuta dopo l'esito | F con controllo dell'antenato / codice 2 «rapporto non consegnato», nessun residuo, rigenerazione R identica | provato sul ramo (13/12, `de46999`): antenato file e cartella non scrivibile in F; caduta in creazione, file temporaneo, scrittura e sostituzione dopo l'esito, senza residui, R identica senza letture; rosse prima, verdi dopo; da riprovare sul candidato da congelare |
| #164 b | `.lettura` sostituito da una cartella | Codice 2 prima della lettura, nessuna cancellazione automatica, registri invariati | provato sul ramo (13/12, `de46999`): cartella con un altro processo che tiene l'esclusiva, coda, apertura che non riesce; registri invariati, nessuna cancellazione, ripristino controllato e completamento; rosse prima, verdi dopo; da riprovare sul candidato da congelare |
