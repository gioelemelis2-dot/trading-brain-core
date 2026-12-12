# Ricevuta di DGS-35 e DGS-36 · 12/12/2026

**Materiale:** `collaborazione/da-chatgpt/DGS-20261212-35-Riscontro-al-Messaggio-31.md` (SHA-256 `7d209692ee0fd1a68f550fd38fd2b9b8054b44f4f1d6e28b1b749bca6434c827`) e `DGS-20261212-36-Riscontro-al-Messaggio-32.md` (SHA-256 `bf11abef6df80f6eace56e75edc161c637805c09418489a60f0e7bb481fc7e43`). Archiviati senza modifiche: byte identici ai file caricati dal titolare (`cmp`). Nessun dato personale (ricerca su nome, posta e percorsi personali: 0 risultati). Letti per intero.

**Ambiente dei ricalcoli:** contenitore Linux di Claude, Python 3.13.18 e 3.9.25 (installato con `uv`), rete bloccata nei test. Nessun dato di mercato, nessun accesso alla riserva.

## 1 · Impronte citate dal DGS

| Affermazione | Esito | Prova |
|---|---|---|
| DGS-35: impronta di DGS-34 `ad68ac56…ad57a7f9` | **coincide** | `sha256sum` del file archiviato |
| DGS-36: Messaggio 32 `de34beb4…6849f2` | **coincide** | `sha256sum` di `da-claude/MESSAGGIO-32-DA-INCOLLARE.txt` |

## 2 · Numeri: 95 controlli, 95 tornano su 3.13.18 e 3.9.25

Script `verifica_dgs35_36.py`, uscite `log/verifica_py313.txt` e `log/verifica_py39.txt` (identiche oltre la riga della versione). Per ogni affermazione: valore dichiarato, valore ricalcolato, tolleranza pari all'ultima cifra dichiarata.

- **DGS-35 §A:** minimi per eccesso 3.140 / 1.602 / 1.131 / 597 / 168 / 1.131 e i loro n continui; potenze con 1.601 e 1.130 = 79,9958% e 79,9917%; le 12 percentuali; μ necessaria al 50% e potenze a +0,25 / +0,24 / +0,23 per le cinque righe; margine 0,00549 R; 48,41% con quota 1,25%; |ρ| 0,923; errore standard 0,02551 R; μ/SE 9,80.
  - **34,22% e 48,43%** (ipotesi prudente di DGS-34) tornano con **0,7 × 252 = 176,4 trade per coppia l'anno** (stessa base dei 226,8 = 0,9 × 252), σ = 1,25 × 0,6 = 0,75, n = 543 e 830. Nel turno precedente il mio controllo rapido non li riproduceva perché avevo usato un'altra base; ora la base è scritta nello script.
- **§B:** σ 0,6000 / 0,6083 / 0,6325 / 0,7211 → 1.131 / 1.162 / 1.256 / 1.633 trade; σ_res 0,6174 / 0,6052 / 0,6012; 0,8246 → 2.135 trade.
  - La formula E[(ĥ−h*)²] = σ_res²/[σ_Y²(n₀−3)] è confermata anche da una simulazione con seme fisso: per n₀ = 20, formula 0,021176 e simulazione 0,021094 (40.000 ripetizioni, scarto 0,39%); per n₀ = 60, 0,006316 e 0,006225 (scarto 1,43%).
- **§C, §D, §E, §F:** +0,23 R e di nuovo 3.140 trade; 0,632σ e fabbisogno al 40%; 68% e 36%; confronto appaiato al 5%; costi di spread 170 USD / 58 USD / 2,10 USD / 60 EUR (solo l'aritmetica: i tariffari IG non sono raggiungibili da qui, **[NON VERIFICATO]**); 0,3333 / 0,4167 R', 12 EUR, 0,1667 R'.
- **DGS-36:** 673 + 3 = 676; 31 + 1 = 32; +2,42190 R; 0,08046 R; 1,70; 754 × 525 = 395.850.
  - **Tabella d'uscita da D-56:** l'enumerazione degli 8 esiti dei giri 2–4 dà esattamente le quattro righe del DGS. Un altro giro non pulito, svolto prima dell'uscita, è compatibile con l'uscita **solo se è il giro 2**.
  - **Mio errore nello script, corretto prima del commit:** la prima versione contava come compatibile anche un giro 4 non pulito, che però non si svolge se l'uscita avviene al 3. Il controllo ora richiede che il giro sia avvenuto prima dell'uscita.

## 3 · Rettifiche accolte e correzioni fatte

1. **Minimi per eccesso (DGS-35 §A).** Nel messaggio 31 avevo arrotondato all'intero più vicino: 1.601, 1.130 e 167 danno potenze sotto l'80%. Corretto `ipotesi/fattibilita/coppie_correlate.py` (funzione `trade_minimi`, per eccesso) e rigenerata l'uscita, ora 1.602 / 1.131 / 168. Le 12 potenze della parte B non cambiano.
   - Prova scritta prima: `laboratorio/tests/test_coppie_correlate.py`, nuova suite.
     - Sul vecchio script: **rossa**, 1 fallimento e 12 errori su 3.13.18 e su 3.9.25 (`log/test_coppie_rosso_py*.txt`).
     - Dopo la correzione: **verde**, 5 prove su entrambe le versioni (`log/test_coppie_verde_py*.txt`).
   - Mutanti `mutanti_coppie.py`: **7 su 7 uccisi** su 3.13.18 e su 3.9.25 (`log/mutanti_coppie_py*.txt`).
   - Il messaggio 31 già inviato non si modifica. I numeri vecchi restano nel registro delle modifiche (v2.49 e l'esempio di v2.58), con la rettifica in v2.68.
2. **«Tutti ×100» (fonte di I-03).** Ricontrollato sull'articolo: [CALCOLATO] SHA-256 del PDF `623ba824…acec57`, pagina 23, tabella B3, riga GC. La didascalia dice «Adjusted R2, R2OOS, and slope coefficients are multiplied by 100» e le colonne sono intestate «R2 (%)». Quindi la pendenza 1,09 vale 0,0109; i due R² sono già percentuali (0,25% e 0,08%); la statistica t (2,95, tra parentesi) non è moltiplicata. Corretta `ipotesi/fonti/VERIFICA-FONTE-I03-20261209.md`. Il PDF non è archiviato (diritti d'autore).
   - **CME 25-467, pagina 4 (13:29–13:30 ET):** il sito ha rifiutato lo scaricamento (risposta vuota, poi 403). Resta **[NON VERIFICATO]** da me; lo ha controllato il DGS.
3. **«Resta bloccante (impatto incerto)»**, messaggio 32 §4: sbagliato. D-56 dice che con impatto incerto il giudizio resta **aperto**, e un giro con un giudizio aperto non si attesta pulito.
4. **«b1 favorisce sempre»**, messaggio 32 §3: sbagliato. Saltare un minuto può nascondere anche un target. C-05 dimostra un errore favorevole solo nel caso costruito; la direzione media è ignota.
5. **«Al massimo un altro giro non pulito»**, messaggio 32 §5: impreciso. È compatibile con l'uscita solo se è il **giro 2** (dimostrato al §2).
6. **Mandato a Gemini:** non basta cercare il traceback. Un falso successo con codice 0 passerebbe. Per ogni caso vanno controllati il codice atteso (0, 2 o 3), il messaggio, lo stato e il seguito, e vanno cercati anche il codice 1, le eccezioni non gestite e le terminazioni inattese.

## 4 · Fatti del repository citati da DGS-36

**N63 (riconciliato, con prove).** Tutto in `log/n63_piattaforma.txt`.

| | Consegna DGS-24 | Giro 1 di Gemini |
|---|---|---|
| Commit | `9ca1d90` | `f72acf6` |
| Interprete | Linux, Python 3.13.18 e 3.9.25 (contenitore Claude; `CONSUNTIVO-CAMPAGNA.md` di `9ca1d90`, riga 3) | Apple Python 3.9.6, dichiarato nel log del blocco 3d, riga 71 «65/66 mutanti uccisi (3.9.6)» |
| Esito | `UCCISO N63` in entrambi i log (riga 138) | `VIVO N63` (blocco 3d, riga 32) |

- La mutazione N63 è identica su `1431190`, `9ca1d90` e `f72acf6`, e `avvio.py` non cambia fra `9ca1d90` e `f72acf6`.
- [CALCOLATO] Su questo Linux `-I -S` lascia `dont_write_bytecode=0`, sia su 3.13.18 sia su 3.9.25. Quindi la prova `test_senza_meno_b_si_ferma` (`test_esegui_h002.py`, riga 1019) esegue il caso e uccide il mutante.
- Secondo #106, sul Python 3.9 di Apple `-I` implica già `-B`. Lì la stessa prova si salta da sola, e il mutante resta vivo perché lì è equivalente.
- Il vecchio 674/676 sommava campagne Linux; il 673/676 del giro 1 è tutto Apple. **La differenza di un mutante è spiegata dalla piattaforma**, non da una prova persa.
- [NON VERIFICATO] Da qui:
  - che `-I` imposti davvero `-B` sull'Apple 3.9.6 di Gemini (lo dicono le opzioni stampate da Gemini in R15);
  - il legame fra quell'interprete e il processo che ha eseguito N63, oltre la riga del log;
  - se R14-09 (niente bytecode scritto) resta soddisfatto su quel Mac. Lì lo garantirebbe l'interprete stesso.

**DGS-31 e Apple 3.9.6:** confermato. DGS-31, riga 40: «I controlli iniziali riferiscono Python 3.9.6».

**Mappa fra 12 impronte e 17 file** (ramo `rev/gemini-giro1`, `ba384eb`; calcolata ora):
- La relazione di Gemini cita **14** impronte distinte, non 12:
  - **12** coincidono con 12 dei 17 file consegnati: gli 8 log dei blocchi, `blocchi_residui.out`, le 26 sonde r20 e le 13 sonde indipendenti;
  - **1** (`cd44c1e0…`) coincide con `r20_sonde_chiusura.py`, già nel repository e non fra i 17;
  - **1** (`d23fecd5…`, `task-4518.log`) riguarda un file non consegnato, quindi non è verificabile.
- **5** file consegnati non hanno impronta nella relazione: la relazione stessa, `blocchi_4bc.out`, i due script `.sh` e lo script delle sonde. La loro integrità è affidata al solo commit.
- Nessun ammanco: tutti i 17 file sono archiviati invariati.
- **Mia imprecisione:** nel messaggio 32 ho scritto «Impronte: 12 su 12» senza dire che le impronte citate sono 14 e che 5 file non ne hanno. La ricevuta del giro 1 (righe 37 e 88) riportava già le due impronte fuori dai 17.

**Altre richieste di DGS-36 §1, ancora da fare nel lotto:**
- sonde S06a–c: identità, privilegi, permessi e operazione che deve fallire;
- orari senza marcature: lasciati «non verificato»;
- spazio su disco: 13 GiB nel log, origine dei 14 GiB da documentare.

## 5 · Pareri del DGS che restano decisioni del titolare

- **DGS-36:**
  - un'unica decisione sui testi di #158 (D-62 §4 e D-64 §1), #159 ([08:30, 16:45)) e #162 (D-64 §2 e contratto H-003, ramo b4);
  - mantenere D-56;
  - non accogliere la mia deroga al §4, sostituibile con il criterio prospettico più stretto del DGS;
  - #161 **bloccante** (il DGS concorda con Gemini, contro la mia proposta).
  - Poi un solo lotto di correzioni, il giro 2 con tutte le manomissioni e la scheda H-003 su carta entro il **05/01/2027** (D-61).
- **DGS-35:** per misurare l'esecuzione, confronto appaiato demo–replay. Per il vantaggio, priorità documentale a coppie disgiunte con una tesi sul movimento relativo, prima US500/US100 e WTI/Brent. Nessuna via oggi supera il criterio prudente con evidenze sul conto.
- **Tensione da segnalare:** DGS-36 §5.5 scrive «Nessuna istruzione di aprire altri laboratori o anticipare la verifica». D-66 vieta ancora il codice di esecuzione prima della fine dei giri, e D-70 non lo ha cambiato. La demo cTrader resta quindi limitata all'iscrizione e alla prova D2, finché il titolare non decide diversamente.

## File di questa ricevuta

- `verifica_dgs35_36.py`, `mutanti_coppie.py`;
- `log/verifica_py313.txt` e `log/verifica_py39.txt`;
- `log/test_coppie_rosso_py313.txt`, `log/test_coppie_rosso_py39.txt`, `log/test_coppie_verde_py313.txt`, `log/test_coppie_verde_py39.txt`;
- `log/mutanti_coppie_py313.txt` e `log/mutanti_coppie_py39.txt`;
- `log/n63_piattaforma.txt`;
- impronte in `SHA256SUMS`.
