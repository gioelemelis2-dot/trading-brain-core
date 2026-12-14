# Lotto unico di correzioni del giro contato 1 · D-71 · aperto il 12/12/2026

**Regole:** `piano/REGOLE-V2-GIRO1.md`. **Casi d'accettazione:** `piano/ACCETTAZIONE-ULTIMO-LOTTO.md` §5.

**Metodo (DGS-36 §5.2):**
- per ogni difetto, prima una prova che fallisce sul vecchio codice, poi la correzione e i controlli positivi;
- mutanti su Python 3.13 e 3.9;
- nessun giro indipendente informale;
- questa tabella si riusa per il resoconto.

Il candidato congelato `f72acf6` non si tocca: il lavoro è sul ramo `feat/esecutore-h002`, e il nuovo candidato si congela alla fine.

## Tabella per difetto

| Difetto | Ingresso | Evento | Oracolo indipendente | Uscita attesa | Registri | Letture | Ripresa | Codice |
|---|---|---|---|---|---|---|---|---|
| #159 | seduta con primo minuto eseguibile dopo le 16:44, o nessuno in sessione | ricerca del minuto dello spread | minuti attesi costruiti a mano: 08:29, 08:30, 16:44, 16:45, 16:46 | spread solo in [08:30, 16:45); altrimenti «spread indisponibile», seduta non valutabile, storico secondo #158 | invariati | nessuna in più | — | `orb_londra.minuto_dello_spread`, `esegui_verifica.lacune_nei_dati` |
| #158 | lacuna che tocca lo storico; sedute saltate (meno di 24 minuti del range) nelle 20 successive; ammissione incerta 23/24 | calcolo delle sedute non valutabili | riferimento autonomo da `prepara`: date attese a mano con 19, 20 e 21 osservazioni, lacune sovrapposte, data accessoria | non valutabili fino a 20 osservazioni successive certamente ammesse; nessuna catena | invariati | nessuna in più | — | `esegui_verifica.non_valutabili` (con l'ammissione di `prepara`) |
| #162 | minuto con ASK sotto il BID prima dell'ingresso o a posizione aperta (C-05, #108) | simulazione e verdetto | costruttore sintetico che conosce il prezzo vero, tenuto separato dall'esecutore | prima dell'ingresso: seduta non valutabile; a posizione aperta: trade registrato con esito indeterminato e verdetto «non decidibile» salvo veto accertato indipendente | data, causa, stato della posizione e consumo conservati | nessuna in più | — | `orb_londra.prepara`, `simula`, `resoconto`; `esegui_verifica` (verdetto) |
| #163 | contratto con date accessorie insufficienti (0, 10, 20) | lettura del contratto | conteggio delle sedute del calendario impegnato, fatto a parte | F prima di scritture e letture; insufficienza solo nei dati: riga 13 | nessuna scrittura (F) / consumo conservato (riga 13) | zero (F) | — | `esegui_verifica.leggi_contratto` |
| #160 | errore del sistema operativo su un file della finestra dopo l'autorizzazione | apertura e lettura | stato atteso scritto prima della prova | codice 2, avviso DGS-28, nessun esito definitivo; dati difformi (I): codice 3 | eventi già avvenuti conservati | quelle già fatte | ripresa possibile dopo la riparazione | `caricatore._leggi_cache`, `esegui_verifica.esegui` e `main` |
| #161 | ripresa di una prenotazione già autorizzata; arresto prima di acquisire lo stato; avvio concorrente | fermo prima della lettura | stato iniziale ed eventi durevoli del lancio | «Ripresa interrotta…» oppure «Stato dell'autorizzazione non verificabile…»; nessuna ripetizione automatica | invariati | zero nel lancio corrente | dopo verifica dello stato | `esegui_verifica` (`traccia`), lanciatore |
| #164 a | cartella del rapporto non creabile, rilevabile prima o sopravvenuta dopo l'esito | consegna del rapporto | antenato esistente più vicino controllato a parte | F prima / codice 2 «rapporto non consegnato» dopo; nessun residuo | esito e consumo intatti | zero in più | R con byte identici, senza letture | `esegui_verifica._scrivi_rapporto`, controllo di #148 |
| #164 b | `.lettura` sostituito da una cartella | acquisizione dell'esclusiva | stato del file system prima e dopo | codice 2 prima della lettura, nessuna cancellazione automatica | invariati | zero | dopo ripristino controllato | `esegui_verifica._esclusiva` |

## Ordine di lavoro

1. #159 e #158: stesso punto, cioè storico e dipendenze.
2. #162: simulatore e verdetto.
3. #163.
4. #160, #161, #164 a e b: fermi e riprese.
5. **Prima del congelamento:**
   - #157 chiuso sul nuovo candidato;
   - ~~campo `storia` del contratto H-003 (`dati_indispensabili`) che distingue la versione 2 dalla 1~~ fatto il 14/12 (D-72, `1ead557`, v2.76): `versione_regole` 2, `osservazioni_certe` e `finestra_dello_spread` dichiarate e controllate; una scheda della versione 1 è rifiutata. Resta il testo della scheda H-002 (voce seguente);
   - testo della scheda H-002 sul minuto contraddittorio (righe 24–25, 61 e 79–80: «eseguibile» con la regola di prima di #108, «non si usa e si conta») allineato al §3 delle regole versione 2, nella stessa scheda versione 2;
   - da decidere con il DGS (v2.72): misura dei minuti contraddittori sullo sviluppo, solo sviluppo (D-29), perché un solo minuto a posizione aperta ferma sviluppo e screening;
   - N63 riconciliato (fatto il 12/12, `ricevute/2026-12-12-dgs35-36/log/n63_piattaforma.txt`);
   - suite, accettazione §5 e campagna completa dei mutanti su 3.13 e 3.9;
   - indice con impronte, privilegi e differenze dal candidato `f72acf6`.

## Avanzamento

| Passo | Stato | Commit | Prove |
|---|---|---|---|
| Regole versione 2, D-71, accettazione §5, taratura v0.3 | fatto (12/12) | questo commit | — |
| #159 spread in [08:30, 16:45) e «spread indisponibile» | fatto (12/12) | `a5ed367` (v2.70) | `TestFinestraDelloSpread159`: rossa prima, verde dopo; suite 36/926 verdi; mutanti LG01–LG06 6/6 su 3.13.18 e 3.9.25 |
| #158 storico a 20 osservazioni certe (D-71 (1)) | fatto (12/12) | `71e888a` (v2.71) | `TestStoricoIncerto158` e `test_158_seduta_saltata_e_ammissione_incerta`: rosse prima, anche su `f72acf6`; verdi dopo; suite 36/36 e 936 prove per versione, in locale e su GitHub; mutanti del percorso 10/11 (LG08 equivalente dichiarato), orb 44/44, su 3.13.18 e 3.9.25 |
| #162 minuto contraddittorio (D-71 (3)) | fatto (12/12) | `4f5c461` (v2.72) | `TestMinutoContraddittorio162` (16), `TestContraddittorio162` (5), `TestCriterioContraddittorio162` (5), 2 prove riviste e 4 con i dati corretti: rosse prima, anche su `f72acf6`; verdi dopo; suite 36/36 e 962 prove per versione, in locale e su GitHub; mutanti del percorso 14/14, orb 66/66, su 3.13.18 e 3.9.25 |
| #163 storia impegnata (D-71, §4) | fatto (12/12) | `2003277` (v2.73) | `TestStoriaImpegnata163` (4), `test_163_storia_insufficiente_scoperta_nei_dati` e `test_163_storia_impegnata_insufficiente_dal_processo_F`: rosse prima, anche su `f72acf6`; verdi dopo; suite 36/36 e 968 prove per versione in locale; su GitHub 3.9 verde, 3.13 annullata al tempo massimo dopo 28 suite verdi; mutanti del percorso 16/16 su 3.13.18 e 3.9.25 |
| #160, #161 fermo con stato provato; #164 a e b destinazione del rapporto ed esclusiva | fatto (13/12) | `de46999` e `42843c3` (v2.74) | 21 prove nuove (8 dal processo vero) e 4 riviste: rosse prima, anche su `f72acf6`; verdi dopo; suite 36/36 e 989 prove per versione; mutanti del percorso 39/39 uccisi su 3.13.18 e 3.9.25 |
| Contratto H-003 versione 2 (D-72) | fatto (14/12) | `1ead557` (v2.76) | 4 prove nuove e 7 sotto-casi: rosse prima, anche su `f72acf6`; verdi dopo; suite 36/36 e 993 prove per versione; mutanti del percorso 9/9 e del simulatore 68/68 uccisi su 3.13.18 e 3.9.25 |
