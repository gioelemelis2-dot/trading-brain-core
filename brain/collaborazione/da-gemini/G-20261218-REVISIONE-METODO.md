# Revisione indipendente di metodo sui tre lavori dell'Officina (17–18/12/2026)

**Data:** 18/12/2026  
**Revisore:** Gemini (Antigravity)  
**Mandato:** `MANDATO-GEMINI-REVISIONE-METODO-DA-INCOLLARE.txt` (18/12/2026)  
**Oggetto:** Revisione indipendente dei tre lavori di metodo dell'Officina:
1. `1-selezione/PROPOSTA-SELEZIONE-IDEE-20261217.md` (17/12/2026, cantiere 3);
2. `2-orizzonte/NOTA-ORIZZONTE-PROVA-FUTURO-20261218.md` (18/12/2026, cantiere 3);
3. `3-fondamenta/NOTA-FONDAMENTA-v2-20261217.md` (17/12/2026, cantiere 4).

---

## 0 · Registrazione prima della revisione e verifica d'integrità

- **Commit del repository analizzato:** `273eab50ef3842285cb8fd63ec1d33ebddfd082d` (`273eab5`, da `origin/feat/esecutore-h002`) [LETTO].
- **Worktree e ramo di consegna:** `~/Downloads/tb-revisione-metodo`, ramo `rev/gemini-revisione-metodo` [LETTO].
- **Ambiente di esecuzione:** macOS `14.8.9` (`Darwin 23.6.0 arm64`), `Python 3.9.6` (`/usr/bin/python3`, sola libreria standard; `python3.13` non installato su questa macchina), spazio disco libero verificato prima di ogni blocco: `9,2–9,3 GiB` (`≥ 3 GB`) [LETTO].
- **Isolamento:** tutti gli script di ricalcolo indipendente sono stati eseguiti con `python3 -s -B`, in singolo processo, con rete bloccata (`HTTP_PROXY=http://127.0.0.1:9 HTTPS_PROXY=http://127.0.0.1:9`), senza aprire dati di mercato, riserva o registri delle prove, senza modificare codice di progetto e senza importare alcun modulo `brain.*` [LETTO].
- **Verifica del pacchetto ricevuto:**
  - `PACCHETTO-GEMINI-REVISIONE-METODO-20261218.zip` SHA-256: `1ca8af8bbea0018f6d0318b1bbbe647cb6a3abeaacabb21df54c2f3da5e65714` — **coincide** con l'impronta del mandato [CALCOLATO].
  - Estratto fuori dal repository in `~/tb-revisione-metodo-materiali/PACCHETTO-GEMINI-REVISIONE-METODO-20261218/`.
  - `MANIFEST.sha256`: **54 file su 54 OK** [CALCOLATO].
  - Confronto contro `riferimenti/MANIFEST-PACCHETTO-DGS.sha256`: **37 file su 37 identici byte per byte** tra la copia inviata al DGS (`parte-A-orizzonte/`, `parte-B-selezione/`) e la copia ricevuta da Gemini (`2-orizzonte/`, `1-selezione/`) [CALCOLATO].
- **Disciplina «prima ricalcola, poi confronta»:** nessuno script dell'Officina è stato eseguito. I nostri tre script indipendenti (`rev_metodo_orizzonte.py`, `rev_metodo_selezione.py`, `rev_metodo_fondamenta.py`) sono stati scritti da zero e lanciati **prima** di aprire le uscite (`*_313.txt`, `*_39.txt`, `*.json`, `*.tsv`, `perimetro_verifica.txt`, `senza_h002.txt`, `inventario_voci.md`) e gli script dell'Officina [LETTO]. Uno script supplementare (`rev_metodo_controlli_extra.py`) è stato poi usato per quantificare i casi di disallineamento emersi dal confronto.

### Sintesi dei verdetti (Compito E)

1. **`1-selezione/PROPOSTA-SELEZIONE-IDEE-20261217.md`: «regge con correzioni»** — vedi elenco in §E.1.
2. **`2-orizzonte/NOTA-ORIZZONTE-PROVA-FUTURO-20261218.md`: «regge con correzioni»** — vedi elenco in §E.2.
3. **`3-fondamenta/NOTA-FONDAMENTA-v2-20261217.md`: «regge con correzioni»** — vedi elenco in §E.3.

---

## Compito A · Revisione di `2-orizzonte/NOTA-ORIZZONTE-PROVA-FUTURO-20261218.md`

### A.1 · Ricalcolo indipendente e confronto

**Metodo indipendente usato (`rev_metodo_orizzonte.py` → `rev_metodo_orizzonte_py39.json`):**
1. **Quadratura di Gauss-Legendre composita con finestra sparsa** (`bisect`) sulla densità della somma cumulata in scala d'informazione $I_k = n_k / \sigma^2$, usando trade equivalenti continui $n_k = k \cdot m_{\text{eff}}$ (senza arrotondare mese per mese), con controllo di convergenza tra 6 e 8 nodi/pannello: scarto massimo sulle costanti $c$ pari a $3{,}4 \times 10^{-8}$ (su tutti i $K \in \{8, 12, 24, 36, 48\}$) [CALCOLATO].
2. **Verifica incrociata con Monte Carlo indipendente da 200.000 percorsi** su 5 disegni chiave (`M36` a $\mu \in \{0, +0{,}20, +0{,}25\}$ per $\sigma=1$ e $\sigma=1{,}25$, e `G12` a $+0{,}25$ R): tutti i valori cadono entro $1{,}1$ errori standard dalla quadratura [CALCOLATO].

#### 1. Costanti $c$ di O'Brien-Fleming e Wang-Tsiatis ($\alpha = 2{,}5\%$ e $1{,}25\%$) [CALCOLATO]

| Disegno / Letture $K$ | Quota $\alpha$ | Gemini (GL composita) | Nota Officina | Esito |
|---|---:|---:|---:|---|
| 1 lettura (fisso) | 2,50% | `1,959964` | `1,9600` | Coincide |
| OBF 8 letture (`S24`) | 2,50% | `2,072207` | `2,072207` | Coincide (6ª cifra) |
| OBF 12 letture (`Q36`) | 2,50% | `2,097601` | `2,0976` | Coincide |
| OBF 24 letture (`M24`) | 2,50% | `2,134552` | `2,1346` | Coincide |
| **OBF 36 letture (`M36`)** | 2,50% | **`2,152310`** | **`2,1523`** | **Coincide** |
| OBF 48 letture (`M48`) | 2,50% | `2,163298` | `2,1633` | Coincide |
| WT $\Delta=0{,}10 / 0{,}25 / 0{,}40$ ($K=36$) | 2,50% | `2,1908 / 2,2807 / 2,4675` | `2,1908 / 2,2807 / 2,4675` | Coincide |
| OBF 36 / 48 letture (quota divisa) | 1,25% | `2,409564` / `2,420309` | `2,4096` / `2,4203` | Coincide |

#### 2. Tabella «In breve» sul paniere pianificato (`88,9412` trade eq./mese) + confronto lettura unica `F36` [CALCOLATO]

| Metrica | G12 (12m) Gem / Off | M24 (24m) Gem / Off | **M36 (36m) Gem / Off** | M48 (48m) Gem / Off | **F36 (lettura unica, assente in «In breve»)** |
|---|---:|---:|---:|---:|---:|
| $+0{,}25$ R promossa, $\sigma=1$ | 36,28% / 36,27% | 58,96% / 58,98% | **77,40% / 77,41%** | 88,32% / 88,31% | **80,77%** (+3,36 pp su M36) |
| $+0{,}25$ R promossa, $\sigma=1{,}25$ | 24,30% / 24,29% | 39,28% / 39,29% | **56,44% / 56,44%** | 69,90% / 69,89% | **61,92%** (+5,48 pp su M36) |
| $+0{,}30$ R promossa, $\sigma=1$ | 89,67% / 89,66% | 99,24% / 99,25% | **99,98% / 99,98%** | 100,00% / 100,00% | 99,99% |
| Mesi medi, $\mu=0$ ($\sigma=1$) | 6,0 / 6,0 | 6,0 / 6,0 | **6,1 / 6,1** | 7,3 / 7,3 | 36,0 |
| Mesi medi, $+0{,}30$ R ($\sigma=1$) | 11,9 / 11,9 | 11,9 / 11,9 | **14,6 / 14,6** | 16,8 / 16,8 | 36,0 |
| Mesi medi, $+0{,}25$ R ($\sigma=1$) | 10,8 / 10,8 | 17,2 / 17,2 | **25,2 / 25,2** | 31,3 / 31,3 | 36,0 |
| False al confine $+0{,}20$ R ($\sigma=1$) | 2,41% / 2,41% | 2,32% / 2,32% | **2,38% / 2,38%** | 2,41% / 2,41% | 2,50% |
| Candidate/conferma ($+0{,}25$ R, $\sigma=1$) | 2,76 / 2,76 | 1,70 / 1,70 | **1,29 / 1,29** | 1,13 / 1,13 | 1,24 |

*Causa del micro-scarto di `0,002–0,015 pp` tra Gemini e Officina [CALCOLATO]:* `motore.py:137` e `analisi_lib.py:60` arrotondano all'intero i trade cumulati a ogni mese (`round(ritmo * m)` → `1.067` a 12m invece di `1.067,29`, `2.135` a 24m invece di `2.134,59`, `3.202` a 36m invece di `3.201,88`). A parte questo arrotondamento di convenzione, **tutti i calcoli tornano**.

#### 3. Altre tabelle verificate (§2, §3, §4, §5, §7, soglie fini) [CALCOLATO]

- **`G12` ripetuto (§2):** Gemini `51,92%` a $+0{,}25$ R e `3,24%` al confine $+0{,}20$ R (continuo) contro Officina `51,90%` e `3,23%` (`n=1.067` arrotondato). Conferma che due G12 in sequenza sono peggio di `M24` su entrambi i fronti.
- **Tabella mercati (§3):** confermate **tutte** le terne di 12m G12 (`7·10·20` e `11·22·impossibile`), 24m (`4·5·6`, `8·12·27`, `7·9·14`, `12·27·...`), 36m (`3·3·4`, `6·7·10`, `5·5·7`, `8·13·33`), 48m (`2·3·3`, `4·5·6`, `4·4·5`, `6·8·13`). **Eccezione trovata:** per `24 mesi, σ = 1,25, 80%, ρ = 0,10` la nota scrive **`oltre 60`** perché `mercati_per_scadenza.py:16` tronca a `kmax = 60`, ma il limite asintotico per $k \to \infty$ è $18{,}9 / 0{,}10 = 189$ trade/mese = $4.536$ trade in 24 mesi, inferiore ai $4.905{,}5$ necessari già per la lettura unica: **è matematicamente `impossibile`**, non «oltre 60»! (Per completezza, a 12m G12 per l'80% — non calcolato nella nota — otteniamo `14·43·impossibile` con $\sigma=1$ e `22·impossibile·impossibile` con $\sigma=1{,}25$.)
- **Tabella frontiere (§4, 36m):** OBF (`77,40% / 56,44%`; entro 12m a $+0{,}30$ R: `33,22% / 13,90%`; mesi medi `14,6`), WT $\Delta=0{,}10$ (`76,73% / 55,59%`; `46,45% / 23,04%`; `13,4`), $\Delta=0{,}25$ (`74,95% / 53,37%`; `63,58% / 38,36%`; `11,6`), $\Delta=0{,}40$ (`70,36% / 47,90%`; `74,36% / 50,88%`; `9,8`). **Tutte confermate.**
- **Tabella regime (§5):** $\varphi = 0{,}25\% \implies 72{,}91$ trade eq./mese (`31,95% / 47,24% / 60,33%` a $\sigma=1{,}25$); $\varphi = 0{,}50\% \implies 61{,}78$ trade eq./mese (`26,64% / 40,12% / 52,40%` a $\sigma=1{,}25$; `42,60% / 60,35% / 73,72%` a $\sigma=1$). Falsa promozione se $\varphi=0{,}5\%$ ignorato in lettura unica: `5,12%` (esatto `5,1185%`). **Tutto confermato**, ma vedi rilievo A-04 sull'inflazione sequenziale (`5,95%`).
- **Quota divisa al 1,25% (§7):** G12 `25,84% / 15,81%`; M36 `68,06% / 44,60%`; M48 `81,94% / 59,22%`. Riproduzione DGS C.3.7 (20 mercati, `n=1.564`, G12 a 1,25%): `38,7566%` (`0.3875655`). **Tutto confermato.**
- **Primo mese $\ge 50\%$ con $\sigma = 1{,}25$:** mese **`32`** (`51,1046%`, contro mese 31 `49,71%`). Primo mese $\ge 80\%$ con $\sigma = 1$: mese **`39`** (`80,7379%`, contro mese 38 `79,68%`). **Confermato.**

---

### A.2 · Analisi del modello (futilità, bocciatura, regime, bootstrap a blocchi, frequenza variabile)

1. **Formula di futilità e `σ` non specificata in esecuzione (`motore.py:92`, §6 punto 4) [CALCOLATO, DEDOTTO]:**
   - In `motore.py:92`, quando si simula $\sigma = 1{,}25$, la soglia di futilità usa automaticamente la stessa $\sigma_{\text{vera}} = 1{,}25$ come se fosse nota al mese 6. Nella realtà operativa, al mese $k$ la $\sigma$ vera non è nota: occorre dichiarare se la potenza condizionale usa $\sigma_{\text{plan}} = 1{,}0$, $\sigma_{\text{plan}} = 1{,}25$ o una stima empirica $\hat{\sigma}_k$.
   - Il nostro controllo `rev_metodo_controlli_extra.py` (`A1_sigma_mismatch_M36`) rivela un effetto controintuitivo **importante**: se si imposta cautelativamente $\sigma_{\text{plan}} = 1{,}25$ nella formula di futilità ma la strategia vera ha $\sigma_{\text{vera}} = 1{,}00$, **la potenza a $+0{,}25$ R crolla dal `77,40%` al `70,61%` (−6,79 punti percentuali!)** perché un $\sigma_{\text{plan}}$ più grande alza la soglia minima di $\bar{R}_k$ sotto cui scatta lo stop (aumentando i falsi stop per futilità dal `19,99%` al `29,41%`). Viceversa, fissare $\sigma_{\text{plan}} = 1{,}00$ quando $\sigma_{\text{vera}} = 1{,}25$ **aumenta** la potenza dal `56,44%` al `58,95%` (+2,51 pp) lasciando la durata attesa a $\mu=0$ quasi invariata (`6,22` mesi contro `6,09`). La nota omette completamente questa scelta operativa.
2. **Bug/incongruenza nella regione di bocciatura finale (`motore.py:78, 94`, §6 punto 5) [LETTO, CALCOLATO]:**
   - `motore.costruisci` usa `z_boccia = Z975` (`1,96`) fisso di default, e `analisi_lib.periodico` non lo aggiorna mai né a `c = 2,1523` (disegno sequenziale) né a `z = 2,2414` (quota divisa 1,25%).
   - Ancora più rilevante sul piano metodologico: con la futilità mensile dal mese 6, **per $\mu = 0$ la probabilità di raggiungere la lettura finale e risultare «bocciata» è `0,00%`** (`fut = 99,999995%`, `rej_final = 0,0`) [CALCOLATO]. La regola §6 punto 5 («Bocciata se il limite superiore è sotto +0,10 R alla lettura finale») è quindi un **ramo morto** per le idee senza vantaggio, che escono quasi al 100% come «fermate per futilità» (che §6 punto 4 dichiara esplicitamente **non** essere «bocciata»). Resta irrisolta la questione aperta da `REGOLE-PROVA-FUTURO-BOZZA §2 punto 4`.
3. **Lettura finale a `c` vs `1,96` (§5) [CALCOLATO]:**
   - La nota cita solo la controprova del DGS per `S24` (`2,8648%` con futilità; `2,9533%` senza futilità). Nel proprio disegno `M36` (36 letture), usare `1,96` all'ultima lettura porterebbe le false promozioni al **`3,0574%`** (senza futilità) — ulteriore conferma della necessità di mantenere `c` all'ultima lettura.
4. **Modello di regime `φ` e verifica empirica col metro vero (bootstrap a blocchi da 10 sedute) [CALCOLATO, DEDOTTO]:**
   - Verifica algebrica della formula `1 / (phi + (1 - phi)/m)` (`regime_potenza.py:12`): in un modello gerarchico con fattore mensile di quota $\varphi$ e correlazione giornaliera cross-market $\rho$ sulla componente residua $(1-\varphi)$, la formula è **algebricamente esatta**.
   - **Omissione importante (§5 riga 133):** la nota calcola l'inflazione dei falsi positivi ignorando $\varphi = 0{,}5\%$ solo per la **lettura unica** (`5,12%`), tacendo che nel disegno **sequenziale `M36`** da lei proposto le false promozioni salgono al **`5,95%`** (`0.05954`, $2{,}38\times$ la quota nominale!).
   - **Esperimento sintetico col bootstrap a blocchi da 10 sedute (`rev_metodo_orizzonte.py`, `exp_block_bootstrap_phi005`):** simulando 1.500 traiettorie da 36 mesi (756 sedute, 88,94 trade eq./mese, $\mu = +0{,}20$ R, $\varphi = 0{,}5\%$, $B = 399$), il tasso empirico di falsi positivi risulta:
     - test normale naive: **`4,80%`** (teorico `5,12%`, SE `0,55%`);
     - **bootstrap circolare a blocchi da 10 sedute (metro D-31): `3,60%`** (SE `0,48%`, $> 2{,}5\%$);
     - bootstrap circolare a blocchi da 21 sedute (1 mese): **`3,67%`** (su soli 36 mesi, blocchi lunghi 1 mese lasciano solo 36 blocchi non sovrapposti e soffrono di bias da campione finito + sfasamento circolare dei confini mensili!).
   - **Conclusione [DEDOTTO]:** il problema segnalato in §5 è reale e **non** si risolve semplicemente allungando i blocchi a 21 sedute senza una taratura dedicata su 36 mesi (D-69).
5. **Frequenza non costante dei trade (§10) [CALCOLATO]:**
   - Nel nostro esperimento `exp_variable_frequency` (`M36` a $\mu = +0{,}20$ R, frontiere classiche $c\sqrt{36/k}$):
     - profilo decrescente (`1,5x → 1,0x → 0,5x`): FP = `2,04%` (conservativo);
     - **profilo crescente (`0,5x → 1,0x → 1,5x`): FP = `2,99%`** (`0.02993`, **viola il 2,5%!**);
     - conteggi casuali mensili Gamma con CV 40% stazionari: FP = `2,46%` (200.000 percorsi).
   - **Conclusione [DEDOTTO]:** finché non si passa alla **funzione di spesa dell'errore** (Lan-DeMets in frazione d'informazione $t_k = I_k / I_{\max}$), una variazione di regime nella frequenza dei trade rompe la garanzia del 2,5%.

---

### A.3 · Analisi del ragionamento e confronti mancanti

1. **Confronto mancante con la lettura unica (`F36`) e con disegni a minor numero di letture (`Q36`, `S36`, `G36`) [CALCOLATO, DEDOTTO]:**
   La tabella «In breve» mette a confronto solo `G12`, `M24`, `M36`, `M48`, nascondendo il prezzo delle **36 letture mensili** (`c = 2,1523` richiede $(2{,}1523/1{,}96)^2 = +20{,}6\%$ di informazione alla soglia finale rispetto a `1,96`):

| Disegno a 36 mesi (paniere pianificato) | Soglia finale $c$ | $+0{,}25$ R, $\sigma=1$ | $+0{,}25$ R, $\sigma=1{,}25$ | Mesi medi ($\mu=0$) | Mesi medi ($+0{,}30$ R) | $+0{,}25$ R a quota 1,25% ($\sigma=1 / 1{,}25$) |
|---|---:|---:|---:|---:|---:|---:|
| **`M36` (proposta: 36 letture OBF)** | 2,1523 | 77,40% | **56,44%** | 6,1 | 14,6 | 68,06% / 44,60% |
| `Q36` (12 letture trimestrali OBF) | 2,0976 | 78,41% | **58,14%** (+1,70 pp) | 6,4 | 15,4 | — |
| **`S36` (6 letture semestrali OBF)** | **2,0528** | **79,16%** | **59,34%** (+2,90 pp) | **6,9** | **16,6** | **70,35% / 48,01%** (+3,41 pp) |
| `G36` (futilità trim., finale 1,96) | 1,9600 | 80,22% | **60,45%** (+4,01 pp) | 6,7 | 36,0 | 71,24% / 48,69% |
| `F36` (lettura unica) | 1,9600 | 80,77% | **61,92%** (+5,48 pp) | 36,0 | 36,0 | — |

   La nota in §4 minimizza la differenza tra mensile e trimestrale citando solo $\sigma = 1$ (`77,41%` vs `78,42%`), ma omette che nello scenario prudente ($\sigma = 1{,}25$) `Q36` guadagna **+1,70 pp** e `S36` **+2,90 pp** (quasi metà dell'intero margine di `6,44 pp` vantato da `M36`!). Inoltre, nei primi 12 mesi `M36` con OBF ha soglie proibitive ($z_6 = 5{,}27$, $z_{12} = 3{,}73$) e promuove solo l'`1,97%` delle idee da $+0{,}25$ R (e il `13,90%` di quelle da $+0{,}30$ R con $\sigma=1{,}25$): quindi le prime 11 letture mensili per efficacia servono quasi a nulla ma gonfiano $c$ da `2,0528` (6 letture) a `2,1523` (36 letture)!
2. **Etichette incomplete nella tabella «In breve» [LETTO, CALCOLATO]:** le righe sui mesi medi, false promozioni e candidate consumate sono calcolate solo per $\sigma = 1$ senza dichiararlo. Con $\sigma = 1{,}25$ (`analisi_313.txt:246`), a 36 mesi le candidate consumate salgono da `1,29` a **`1,77`**, e i mesi medi per un'idea forte ($+0{,}30$ R) salgono da `14,6` a **`18,0`**.
3. **Fragilità del margine a 36 mesi [DEDOTTO]:** il margine di `+6,44 pp` sopra il 50% (`56,44%`) con `M36` si azzera non appena subentra *una sola* tra queste perturbazioni: $\varphi = 0{,}25\%$ (`47,24%`), quota divisa `1,25%` (`44,60%`), oppure una frequenza effettiva leggermente inferiore (da 18,9 a ~16 trade/mese). Con `S36` (`59,34%`) o `Q36` (`58,14%`) il margine resiste molto meglio.

---

### A.4 · Raccomandazione indipendente di Gemini sull'orizzonte [DEDOTTO, CALCOLATO]

1. **Orizzonte: 36 mesi come tetto ordinario, con regola di ripiego pre-avvio a 48 mesi** (mai oltre; stop se non basta 48), riaprendo `SD-14` (e `SD-10`).
   - **Perché non 12 mesi:** sul paniere pianificato non raggiunge il 50% nemmeno nello scenario ottimista (`36,28%` a $\sigma=1$, `24,30%` a $\sigma=1{,}25$); con $\sigma=1{,}25$ e $\rho=0{,}10$ è impossibile per qualunque numero di mercati.
   - **Perché non 24 mesi:** resta sotto il 50% nello scenario prudente (`39,28%`), e richiederebbe 14 mercati a $\rho=0{,}10$ spingendo proprio ad allargare il paniere (il rischio segnalato da DGS-37 C.3.7).
   - **Perché non 48 mesi fissi:** allunga inutilmente il tetto (fino al 2031) quando il paniere pianificato a $\varphi \approx 0$ supera già il 50% al mese 32; tenerlo come regola di sicurezza pre-avvio (per $\varphi > 0$ o quota divisa al 1,25%, dove 48m dà `59,22%`) è la scelta più equilibrata.
2. **Modifica raccomandata rispetto alla proposta dell'Officina — NON 36 letture mensili, ma `Q36` (trimestrale, 12 letture) o meglio ancora `S36` (promozione semestrale OBF in 6 letture, `c = 2,0528`, eventualmente con futilità trimestrale dal mese 6):**
   - Recupera **+1,70 pp (`Q36`: `58,14%`) fino a +2,90 pp (`S36`: `59,34%`)** nello scenario prudente $\sigma=1{,}25$ (e +3,41 pp a quota divisa 1,25%), perdendo solo `0,3–0,8` mesi in media sulle idee senza vantaggio (`6,4–6,9` vs `6,1` mesi).
   - Riduce drasticamente la complessità e il rischio di errore della validazione bootstrap sequenziale (6–12 letture contro 36) e dell'implementazione della funzione di spesa di Lan-DeMets.
3. **Tre condizioni obbligatorie prima di deliberare la regola:**
   - adottare una **funzione di spesa dell'errore** in frazione d'informazione $t_k$ (non le soglie fisse $c\sqrt{K/k}$);
   - specificare operativamente quale $\sigma$ entra nella regola di futilità (non $\sigma_{\text{plan}}=1{,}25$ statico che costa −6,8 pp se $\sigma_{\text{vera}}=1$);
   - chiarire la soglia di bocciatura (`z_boccia`) e il rapporto tra «fermata per futilità» e «bocciata».

---

## Compito B · Revisione di `1-selezione/PROPOSTA-SELEZIONE-IDEE-20261217.md`

### B.1 · Ricalcolo indipendente e confronto

Tutti i calcoli indipendenti sono stati eseguiti in `rev_metodo_selezione.py` (`rev_metodo_selezione_py39.json`) prima di aprire gli script e le uscite dell'Officina.

| Blocco | Valore Gemini (indipendente) | Valore Officina | Esito |
|---|---|---|---|
| **Tabella A** ($j=1\dots 5$, $n_{50}$, $n_{80}$, pot. I-03 / Paniere) | `1537/2293/2785/3152/3447`; Paniere `90,2/80,5/73,1/67,2/62,5%` | Identico | **Confermato** |
| **Cancelli C6 e C7 (§3.1)** — 9 unità | C6: solo Paniere (`90,2%`); C7: Paniere (`2,7%`) e I-03 8% (`7,2%`); I-03 4% DGS no (`4% < 7,2%`) | Identico | **Confermato** |
| **Punteggio E e PPV (§3.2–§3.3)** | Paniere 8%: `7,22%` (PPV `75,8%`); I-03: `2,58%` (`52,9%`); I-04: `1,76%`; I-01: `1,65%`; I-05: `1,4719%`; I-02: `1,4689%`; I-06: `0,76%`; $\sigma_{\max}$ I-03 = `0,7653 R` | Identico | **Confermato** |
| **Banda MC (§3.4, 100.000 casi, seme diverso)** | Catalogo (`lognormal`): I-03 prima `40,21%` (q10 `1,07%`, q90 `5,89%`), VOI `+37,65%`; DGS: 5 su 6 in banda, I-04 `26,41%`, VOI `+66,12%`; Paniere: `77,49%`, VOI `+5,76%`; solo $n,\sigma$: I-03 `85,34%` (`lognormal`) / `84,61%` (`normal`) | `40,2%`, `+37,5%`, `26,7%`, `+65,8%`, `77,7%`, `+5,6%`, `85,3%` | **Confermato** (entro errore MC; vedi rilievi B-01 e B-02!) |
| **Paniere 8/7/6/4 su 8 (§3.6)** | Prova sola: `90,2% / 23,0% (22,97%) / 0,3% (0,28%) / 0,0%`; singolo a 2,5%/8: `10,9%` (`10,85%`); attesi `0,87 / 0,76 / 0,65 / 0,43`; pareggio prior: `1,43% / 2,86% / 1,95%` | Identico | **Confermato** |
| **Ordine aperture (§3.7)** | A→B: `9,88%` (`7,22%` con cancello); B→A: `10,44%`; identità verificata a `1,7e-18`; perdite `9,7 / 16,8 / 13,7` pp; soglie **`85,03%`** (senza cancello) e **`49,94%`** (con cancello) | `9,88%`, `7,22%`, `10,44%`, `9,7 / 16,8 / 13,7`, `85,0%`, `49,9%` | **Confermato** |
| **Pareri (§4.4) e Scala (§5.4)** | `d=0,5, k=1→5`: `8,9% → 14,5%` ($c=0$), `11,2%` ($c=0,3$), `9,8%` ($c=0,6$); Scala: `174/35/349/70`, `62/12/125/25`, `147/29/294/59`, `53/11/105/21`, `69/14/138/28`, `25/5/50/10` | Identico | **Confermato** |
| **Screening (§5.2) e Futuro V7 (§5.3)** | 675 trade a $+0{,}25$ R: `50,0%`, congiunta `16,1%`; V7 $K=1..16$ FWER(a) `2,5..33,3%`, (b) e (c) trade e anni identici; bocciatura 1 anno $\mu=0$: `90,4%` / `32,5%` | Identico | **Confermato** |
| **Due soluzioni di $\sigma$ (§7, App. A V8)** | Equazione $\bar{X}^2 - (b-1)\bar{X} + (\sigma_{\text{pop}}^2 - b) = 0$: per $b=2, 1, 3$ con $\sigma_{\text{pop}}$ (`1,4451`, `0,9928`, `1,8419`) si ricostruiscono esatte le coppie `(0,0979; 0,9021)`, `(-0,1198; +0,1198)`, `(0,2206; 1,7794)` (al 4° decimale della tabella con $\sigma$ non arrotondata) | `(0,0978; 0,9022)`, `(-0,1200; 0,1200)`, `(0,2207; 1,7793)` | **Confermato** (vedi nota su `/n` vs `/(n-1)`) |

**Osservazioni numeriche critiche emerse dal nostro ricalcolo:**
1. **Bias di Jensen non dichiarato nel VOI (§3.4 e App. A V1) [CALCOLATO]:** nella tabella «Quanto vale stimare meglio», `E medio della scelta` è `3,123%` per I-03 (contro `E con le stime = 2,58%`, **+21%!**), `2,184%` per I-04 (contro `1,76%`, **+24%!**) e `8,438%` per il Paniere (contro `7,22%`, **+17%!**). La causa è la convessità di $\text{sigmoid}(x)$ per $p < 0{,}5$: aggiungendo rumore simmetrico $\mathcal{N}(0, (\ln 2)^2)$ nei log-odds, il nostro MC mostra che la media dell'a priori sale sistematicamente (`8,00% → 9,51%`, `5,00% → 6,05%`, `3,00% → 3,70%`). Il guadagno relativo VOI (`+37,5% / +65,8% / +5,6%`) resta sensato, ma pubblicare `E medio = 3,123%` senza spiegare il bias di Jensen induce a sovrastimare il rendimento atteso assoluto della scelta fissa.
2. **Distribuzione del rumore non dichiarata in prosa (§3.4) [LETTO, CALCOLATO]:** la prosa dice «$\sigma \pm 10\%$, $n \pm 15\%$», ma `selezione.py:232–233` usa una **log-normale** (`s * exp(N(0, 0.10))`, `n * exp(N(0, 0.15))`), non una distribuzione uniforme o normale additiva.
3. **Soglia di disaccordo «fattore 4 sulle quote» (§4.3 punto 4) troppo sensibile al rumore ipotizzato [CALCOLATO]:** in `rev_metodo_controlli_extra.py` (`B1`), se 3 stimatori hanno ciascuno errore indipendente $\mathcal{N}(0, (\ln 2)^2)$ nei log-odds (lo stesso modello assunto in §3.4), la distanza $\max - \min$ supera $\ln 4$ per puro rumore nel **`33,5%` dei casi** (1 idea su 3; e nel **`61,8%`** con 5 stimatori!). Questo fa scattare continuamente il secondo giro di discussione, che a sua volta introduce correlazione tra i pareri e invalida la Tabella E (§4.4).
4. **Tabella H (§5.2) incompleta rispetto a D-36 [LETTO, DEDOTTO]:** `selezione.py:70–72` modella solo la prima condizione di D-36 (`media > +0,25 R`), omettendo `L > 0` e applicando l'esempio a `900` trade sulla riserva (I-03 sull'oro), che in realtà verrebbe bloccata dalla terza condizione di D-36 (potenza `32,3% < 50%`).
5. **V8 e varianza di popolazione vs campionaria [LETTO, CALCOLATO]:** `verifiche_proposta.py:200` usa `/ n` (varianza di popolazione), mentre `orb_londra.metriche:396` usa `stdev` campionaria (`/ (n - 1)`). La formula di inversione con `s^2 * (n-1)/n` ricostruisce comunque la media esatta: la regola d'integrità 2 del §7 è quindi **pienamente valida e un ottimo contributo** della proposta.

---

### B.2 · Contraddizioni con decisioni vigenti e `DGS-37` **oltre** i 6 punti già dichiarati in `§B.2`

Nel messaggio al DGS (`§B.2.1–§B.2.6`), l'Officina ha già dichiarato 6 scostamenti (budget futuro `a` vs `b/c`, interpretazione di `E` vs C.2.5, tempi futuri vs SD-14/futilità, paniere come ipotesi unica vs C.3.1, filiera vs SP-2, C6 e arrotondamento $\sigma$ vs C.2.3–4). Il nostro controllo contro `DECISIONI.md`, `DECISIONI-APERTE.md`, `MODELLO-SCHEDA-H-003.md` e `caricatore.py` rileva **cinque contraddizioni/tensioni ulteriori non dichiarate**:

1. **Conteggio degli ingressi sullo sviluppo prima del sigillo (§6 riga 401 e §7 regola 1) vs `caricatore.py:166–170` (`#41`) e `DA-19` [LETTO, DEDOTTO — IMPORTANTE]:**
   - La proposta ammette «uno script che stampa solo conteggi» sullo sviluppo *prima del sigillo* per stimare `n` (e valutare C6).
   - **Contraddizione:** dopo l'incidente del 14/11 (`#41`), `caricatore.py:166–170` impone `S.controlla_sigillo(...)` **anche in modalità sviluppo** (`NonSigillata`). Eseguire uno script esterno sullo sviluppo prima del sigillo aggira questa difesa. Inoltre, se il conteggio `n` dipende da filtri sui prezzi/volatilità (come in H-002 dove `6 × costi` e `tetto` scartano il 39,5% delle sedute) e viene usato per decidere se sigillare o scartare l'idea (tramite C6), si tratta di un'esplorazione sui dati che orienta una scelta e per `DA-19` **deve entrare in `N`** (o restare vietata fino al sigillo, usando solo `n` teorico/da fonte prima del sigillo).
2. **Pianificazione congiunta di $j=1$ e $j=2$ (§3.7) vs `D-38` («riesame dopo la prima verifica») e `D-31`/`D-50` [LETTO, DEDOTTO — IMPORTANTE]:**
   - `D-38` (`DECISIONI.md:44`) prescrive esplicitamente **«riesame dopo la prima verifica»**, e `D-31`/`D-50` (`verdetto_d31.py:182–183`) rifiutano qualsiasi apertura a quota diversa dal `2,5%` finché non esiste un collaudo specifico.
   - Pianificare di mandare *prima* un'unità debole B (potenza 50%) a $j=1$ riservando $j=2$ (`0,833%`, non collaudata) al paniere A (potenza 90,2%) assume anche una probabilità $q$ della seconda apertura **esogena e indipendente dall'esito della prima**, ignorando sia il riesame `D-38` sia il rischio di consumare l'unica quota collaudata su un'unità al 50% (e potenzialmente esaurire finestre di calendario della riserva per `riserva.py:6–7`).
3. **Assenza del cancello `D-32` («stato della finestra»: `vista / esposizione incerta / ammissibile`) in `C1–C8` (§3.1) [LETTO, DEDOTTO — IMPORTANTE]:**
   - `D-32` (che ratifica `DGS-10 §3 H`, `MODELLO-SCHEDA-H-003 §2`) impone di classificare lo stato della coppia domanda–finestra rispetto anche all'esposizione **tramite la fonte esterna**. `DGS-37 C.3.2` ribadisce che una pubblicazione (es. Baltussen et al. 2021, campione 1984–2020) può aver già studiato gli anni della riserva 2005–2023.
   - Nei cancelli `C1–C8` (§3.1), `C1` controlla solo «fonte pubblica con data» e `C2` solo ciò che ha visto il proponente, **omettendo** la classificazione `D-32` della finestra prima della classifica!
4. **«Stime sigillate» (§4.3 punto 1) vs `DA-07`/`DA-22` e intercambiabilità di Gemini vs `D-15` [LETTO, DEDOTTO — MINORE/IMPORTANTE]:**
   - `§4.3 punto 1` definisce le stime sigillate come «scritte con data prima di vedere le altre», senza il **sale/nonce casuale da 256 bit** richiesto da `DA-07` e `DA-22` (un hash senza sale di una probabilità come `4%` è immediatamente reversibile).
   - `§2` e `§4.3` trattano «Gemini o un critico Claude a freddo» come equivalenti; questo è in tensione con `D-15` (simmetria e indipendenza tra fornitori di modelli) e con la stessa `§4.4` della proposta («Tre modelli linguistici tendono a sbagliare insieme»).
5. **Ambiguità su «gli screening contano in `N`» (§1.2 e §5.2) vs `sigillo.py:6–7` (`DA-19`) [LETTO — MINORE]:**
   - In `sigillo.py`, `N` conta le varianti dichiarate al sigillo (`prove` con ruolo `selezionabile`), **non** le esecuzioni di screening (`esecuzioni`). La proposta non chiarisce la distinzione: una scheda sigillata con `m` varianti incrementa `N` di `m` al sigillo indipendentemente dal numero di screening eseguiti, e va escluso qualsiasi doppio conteggio.

---

### B.3 · Che cosa manca alla filiera per non alzare l'asticella senza volerlo (`N`, varianti, screening) [DEDOTTO]

1. **Disciplina esplicita su `m > 1` varianti per scheda:** `D-38` divide $\alpha_j$ per $m$. Oggi `m = 2` a $j=1$ dà quota `1,25%` (rifiutata da `verdetto_d31.py:182`!) e cambia C6 e C7. La filiera dovrebbe fissare come regola predefinita **`m = 1` variante per scheda** finché non esiste un collaudo a quote minori, e includere `m` nella formula della pagina di classifica (§3.8).
2. **Tetto cumulativo per famiglia (non solo «1 in parallelo»):** il limite «al massimo 1 in screening per famiglia nello stesso momento» (§5.2) **non impedisce** di sottoporre 5 varianti della stessa famiglia F1–F7 in sequenza sullo sviluppo: ciascuna incrementa `N` (e genera selezione implicita sullo sviluppo). Serve un tetto cumulativo annuo per famiglia e una regola che tratti ogni modifica dopo uno screening negativo come prova nuova contata in `N`.
3. **Divieto di selezione a posteriori dei mercati del paniere:** se il paniere è l'unica unità che supera C6, manca un cancello anti-cherry-picking che congeli i mercati del paniere **prima** di qualsiasi misura (in linea con `DGS-37 C.3.1` e `C.3.7`) e definisca come gestire il caso in cui un mercato del paniere manchi di storico dal 2005.
4. **Raccordo tra `C6` e la perdita di screening (§5.2):** se lo screening a `+0,25 R` lascia passare solo il 50% delle idee vere da `+0,25 R`, la probabilità complessiva di scoprire un'idea vera con il paniere (90,2% sulla riserva) scende al `45,1%`! Questo è già sollevato come domanda al DGS (`B6`), ma la classifica `E = a priori × potenza` ignora del tutto il fattore di screening sullo sviluppo quando confronta idee con diversi numeri di trade sullo sviluppo (es. sviluppo pulito vs già visto, come I-01/I-03!).

---

## Compito C · Revisione di `3-fondamenta/NOTA-FONDAMENTA-v2-20261217.md`

### C.1 · Riproduzione indipendente puramente statica su `273eab5`

Tramite `rev_metodo_fondamenta.py` (`rev_metodo_fondamenta_py39.json`), parser AST puro che **non importa alcun modulo `brain.*`**, abbiamo riprodotto da zero sul worktree `273eab5`:

| Elemento | Gemini (AST puro) | Nota v2 Officina | Esito |
|---|---:|---:|---|
| Perimetro sigillato (`esegui_verifica` + `avvio.py`) | **32 file, 6.733 righe** (31 chiusura + `avvio.py`) | 32 file, 6.733 righe | **Coincide 100%** |
| Gruppo `Generale` | 9 file, 2.079 righe (30,9%) | 9 file, 2.079 righe (30,9%) | **Coincide** |
| Gruppo `Misti` | 4 file, 1.896 righe (28,2%) | 4 file, 1.896 righe (28,2%) | **Coincide** |
| Gruppo `Eredità` | 8 file, 1.693 righe (25,1%) | 8 file, 1.693 righe (25,1%) | **Coincide** |
| Gruppo `Contorno` | 9 file, 581 righe (8,6%) | 9 file, 581 righe (8,6%) | **Coincide** |
| Gruppo `Adattatore puro` | 2 file, 484 righe (7,2%) | 2 file, 484 righe (7,2%) | **Coincide** |
| Porta laterale `esegui_h002` (file rimossi senza quell'import) | **8 file, 1.894 righe** | 8 file, 1.894 righe | **Coincide 100%** |
| Usi di `criteri` (`K`) in `esegui_h002.py` | Righe `133, 139, 146, 149, 153, 207, 380` (0 nei 6 nomi importati) | Righe `133–153, 207, 380` (0 nei 6 nomi) | **Coincide 100%** |
| Rifiuti espliciti in `esegui_verifica.py` | **2** (riga `187` `orb_londra`/varianti, riga `191` `XAUUSD`) | 2 (`:187`, `:191`) | **Coincide 100%** |
| Nomi presi dai 3 moduli in `esegui_verifica.py` | **24** (`orb_londra` 14, `caricatore` 4, `esegui_h002` 6) | 24 (14, 4, 6) | **Coincide 100%** |

---

### C.2 · Verifica riga per riga dell'inventario (Appendice A, 69 voci) su `273eab5`

Abbiamo verificato **27 voci su 69** direttamente sui sorgenti di `273eab5`, **includendo tutte e 2 le voci `X` e tutte e 3 le voci `ML`**:

| Voce (Classe) | File verificato su `273eab5` | Esito della verifica riga per riga |
|---|---|---|
| **EV-08 (X)** | `esegui_verifica.py:187` | **Confermata:** `c["simulatore"] != "orb_londra" or c["variante"] not in VARIANTI` |
| **EV-10 (X)** | `esegui_verifica.py:191` | **Confermata:** `c["mercato"] != "XAUUSD"` |
| **OL-08 (ML)** | `orb_londra.py:138–139` | **Confermata:** `INIZIO_SPREAD = time(8, 30)`, `FINE_SPREAD = time(16, 45)` |
| **EV-03 (ML)** | `esegui_verifica.py:64–68` | **Confermata:** `DATI_INDISPENSABILI` mescola 4 chiavi generali `M` (`versione_regole`, `lati`, `regola`, `tolleranza_minuti`) con 5 valori di Londra/H-002 |
| **EV-05 (ML)** | `esegui_verifica.py:72` | **Confermata:** `CONFINE_STORIA = time(8, 45)` (e si accoppia alla chiave hardcodata `"prima_delle_0845"` a righe 352, 356, 360!) |
| OL-01 (AS) | `orb_londra.py:20` | **Confermata:** `LONDRA = ZoneInfo("Europe/London")` |
| OL-03 (AH) | `orb_londra.py:26–35, 41` | **Parziale (mancano i `15'`):** le candele di segnale da 15' (`timedelta(minutes=15)`, righe `240, 244, 252, 266`) sono **assenti** dall'inventario! |
| OL-04 (AM) | `orb_londra.py:36–40` | **Confermata:** `commissione`, `slip_ingresso`, `slip_uscita`, `stress`, `rischio_usd = 500.0` |
| OL-05 (AH) | `orb_londra.py:45–46` | **Confermata:** `V_T`, `V_S` |
| OL-06 (AS) | `orb_londra.py:66–113` | **Confermata:** `SPOSTATI`, `AGGIUNTI`, `festivi_inglesi`, `esclusi` |
| OL-07 (M) | `orb_londra.py:128–129` | **Confermata:** `PRIMA_DELL_INGRESSO`, `INDETERMINATO` |
| OL-09 (AS) | `orb_londra.py:153, 206, 216, 433` | **Confermata:** `time(8, 0)` scritto 4 volte come letterale |
| EV-11 (AS) | `esegui_verifica.py:224, 786` | **Confermata:** `sedute` filtra con `O.esclusi` |
| EH-04 (AM) | `esegui_h002.py:44` | **Confermata:** `SIMBOLO = "XAUUSD"` |
| EH-07 (AS) | `esegui_h002.py:232–247` | **Confermata:** `controlla_fuso` verifica `O.LONDRA` con regola UE dal 1996 |
| CA-01 (M) | `caricatore.py:20–21` | **Confermata:** `INIZIO_SVILUPPO = 2023-11-15`, `FINE_VERIFICA = 2023-10-31` |
| CA-04/05 (AS) | `caricatore.py:26–29` | **Confermata** (ma nota: `_leggi_cache:127–131` esegue comunque `chiusure_note`, `giorni_corti` e `_completo` su `SESSIONE` anche se `esegui_verifica` legge solo `info["registrati"]`) |
| CA-06 (AM) | `caricatore.py:159–161` | **Confermata** (`def carica` a 159, `simbolo: str = "XAUUSD"` a 161; confermato che `esegui_verifica.py:593–594` non passa `simbolo`) |
| AV-01/02 (N/AH) | `avvio.py:32–36, 141–143` | **Incompleta:** omette che `avvio.py:143` importa `esegui_h002.main` (accoppiamento residuo con il vecchio esecutore!) |
| VD-01..07 (M) | `verdetto_d31.py:31–47` | **Confermate** (tutte e 7 le voci verificate) |
| IA-01 (M) | `pilota_ia02.py:37–48, 72–74` | **Confermata** (incluse perdite rare `≈ −12,3 R` a $q = 1\%$) |
| **IA-02 (M)** | `collaudo_ia02.py:1–70` | **Classificazione di gruppo discutibile (§2):** il verdetto D-31 non chiama mai nulla di questo file (`177` righe, trascinato solo da `pilota_ia02.py:35` `import clopper_pearson`); per coerenza col criterio di §2 appartiene al gruppo **`Eredità`**, non `Generale` |
| **DK-02/03 (AM)** | `dukascopy.py:51, 57, 255–275, 417` | **Incompleta:** manca riga `417` (`add_argument("--simbolo", default="XAUUSD")`); in §3.2 manca anche `:275`; righe `255, 257, 259` (`timedelta(days=4)`, `timedelta(hours=2)`) invisibili a `scansione.py` |
| CL-01 (AM) | `calendario.py:19–44` | **Confermata** |
| **G0-02 (E)** | `guardian/g0/strumenti.py:31, 45, 51` | **Descrizione imprecisa:** gestisce `"fx"`, `"future"` **e `"cfd"`** (non solo fx e future) |
| **BT-01 (E)** | `backtester/events.py:14–17, 42–115` | **Incongruenza scansione:** descrive `MARKET, STOP_LOSS, TAKE_PROFIT`, ma righe 15–17 (`Enum`) non sono nelle 19 righe catturate da `scansione.py` |
| BT-04 (E) | `backtester/engine.py:36–45` | **Incompleta:** `scansione.py` vede solo `valuta_conto="USD"`, saltando i 4 default `Decimal(...)` (capitale, spread, commissione, slippage) |

**Tre difetti strutturali e fattuali scoperti in `NOTA-FONDAMENTA-v2` (non visti dall'Officina):**
1. **Assunzione nascosta «sessione dentro un singolo giorno UTC» in `esegui_verifica.py:331–342` [VERIFICATO — IMPORTANTE]:** `lacune_nei_dati` calcola `a, b = _secondi(g, C.SESSIONE[0]), _secondi(g, C.SESSIONE[1])`, `attesi = range(a, b, 60)` e guarda il solo `registrati[lato].get(g)`. Questo funziona per Londra (`08:00–16:45`), ma **si rompe strutturalmente** per qualunque strategia la cui finestra di dati attraversi la mezzanotte UTC: **I-02** (range asiatico), **I-03** (predittore dalle 13:30 NY del giorno prima alle 13:00 di oggi!), **I-04** (Asia–Europa) e i panieri multi-fuso! Non è un semplice parametro da rendere configurabile: richiede di riscrivere la logica di indicizzazione delle lacune su finestre UTC multi-giorno.
2. **Bug di copertura di `scansione.py:37` e `argparse` [VERIFICATO — IMPORTANTE]:** `scansione.py:37` controlla `if nome in ('time', 'date', 'timedelta', 'ZoneInfo') and n.args and all(costante(a) for a in n.args):`. Poiché in Python `timedelta(minutes=15)` usa un argomento *keyword*, `n.args` è vuoto `[]` e la condizione fallisce sempre! Risultato: **13 chiamate in `orb_londra.py`** (tra cui le candele di segnale da **15 minuti** hardcodate 4 volte a righe 240, 244, 252, 266, fuori da `Parametri`!) e **12 in `dukascopy.py`** (`timedelta(hours=2)`, `timedelta(days=4)`) sono sfuggite all'inventario, così come `--simbolo default="XAUUSD"` in `dukascopy.py:417` e la chiave `"prima_delle_0845"` in `esegui_verifica.py:352, 356, 360`.
3. **Due errori puntuali nel testo del §3.3 [VERIFICATO — MINORE]:**
   - Riga 159: dice «Le cause di lacuna sono **quattro**», ma in `esegui_verifica.py:344–361` sono **cinque** — manca **`"spread indisponibile"`** (riga 355, `#159, D-71 (2)`).
   - Riga 157: dice «Il simulatore di I-03 **le** importa da lì (`momento_intraday.py:21`)» riferendosi a `quote_eseguibili` e `componenti_contraddittorie`. In `momento_intraday.py` l'import è a **riga 22** (non 21) e importa **solo `quote_eseguibili`**, non `componenti_contraddittorie`.

---

### C.3 · Prova di adattamento (§4) e conclusioni (§5–§6) [DEDOTTO, LETTO]

1. **Riserva multi-mercato in `riserva.py:6–7`:** il codice attuale della riserva consuma le date **per calendario sull'intero universo**, senza campo `mercato`. Se il passo 4 decidesse una riserva per mercato (anziché condivisa), occorrerebbe cambiare lo schema `riserva/2 → riserva/3` e il perimetro del nucleo — modifica non prevista nelle 4 mosse del §6.
2. **Accoppiamento residuo di `avvio.py:143`:** chiudere la porta laterale di `esegui_verifica.py` (Mossa 1 del §6) rimuove i 1.894 byte/righe da `moduli_brain(esegui_verifica)`, ma **`avvio.py:143` continua a importare `esegui_h002.main`** (e a tenere `IPOTESI = "H-002"` a riga 34). Va chiarito esplicitamente nella Mossa 1 se il percorso di sviluppo di H-002 resta in `avvio.py` o viene separato.
3. **Allineamento sul futuro (§0 pt 6 e §4.2):** la nota riporta ancora «37,2% sul futuro a 12 mesi» (lettura unica senza futilità, pre-Nota Orizzonte del 18/12); prima del passo 5 va aggiornata coerentemente con il disegno scelto nella Parte A.
4. **Raccomandazione «passi 3 e 4 insieme» (§0 pt 7 e §6):** utile avviare in parallelo la bozza architetturale delle parti indipendenti dal metodo (chiusura porta laterale `esegui_h002`, spostamento `quote_eseguibili`/`componenti_contraddittorie`, separazione `collaudo_ia02` e `avvio.py`), **ma** le interfacce di `riserva`, `lacune_nei_dati` (cross-mezzanotte UTC) e unità `R` di portafoglio **non vanno congelate prima delle risposte del DGS al passo 4**, pena doverle riscrivere.
5. **Appendice B (righe 376–408):** i percorsi `/tmp/claude-0/...` puntano a uno scratchpad effimero esterno al pacchetto e non riproducono i percorsi del pacchetto distribuito (`3-fondamenta/strumenti/...`), indebolendo il criterio Q4.

---

## Compito D · Rilievi strutturati, classificazione e criteri Q1–Q8

Legenda tipo: **Errore** (fatto o codice smentito dalla verifica), **Omissione** (elemento mancante che incide su comprensione/decisione), **Conclusione non dimostrata** (salto logico non coperto dai calcoli), **Limite dichiarato** (già riconosciuto dall'autore, ma con impatto quantificato qui).  
Gravità: **`importante`** se cambia una conclusione, una regola o una raccomandazione; **`minore`** altrimenti.

### Tabella dei rilievi (Parti A, B, C)

| ID | Doc · Paragrafo | Tipo | Gravità | Osservato vs Atteso | Prova | Correzione proposta |
|---|---|---|---|---|---|---|
| **A-01** | Orizzonte · §"In breve", §4 | Omissione | **importante** | Confronta solo `G12/M24/M36/M48`, tacendo `F36` (`80,77% / 61,92%`), `Q36` (`78,41% / 58,14%`) e `S36` (`79,16% / 59,34%`); in §4 cita `Q36` solo per $\sigma=1$ | `rev_metodo_orizzonte_py39.json`, `rev_metodo_controlli_extra_py39.json` (`A2`), `analisi_313.txt:72,76,148,152` | Aggiungere `F36`, `Q36` e `S36` al confronto; valutare `Q36` o `S36` invece di 36 letture mensili (+1,7/+2,9 pp a $\sigma=1{,}25$) |
| **A-02** | Orizzonte · §6 pt 4 (`motore.py:92`) | Omissione / Errore di modello | **importante** | La futilità nel codice conosce $\sigma_{\text{vera}}$; nessuna regola su quale $\sigma$ usare operativamente. Usare $\sigma_{\text{plan}}=1{,}25$ quando $\sigma_{\text{vera}}=1$ fa crollare la potenza da `77,40%` a `70,61%` (−6,79 pp) | `rev_metodo_controlli_extra_py39.json` (`A1_sigma_mismatch_M36`) | Fissare prima del via la procedura operativa per $\sigma$ nella futilità (es. $\sigma_{\text{plan}}$ conservativa verso il basso o stima dopo un minimo alto di trade) e verificarla nel collaudo D-69 |
| **A-03** | Orizzonte · §6 pt 5 (`motore.py:78, 94`) | Errore di codice / Omissione | **importante** | `z_boccia` resta fisso a `1,96` anche in disegni sequenziali (`c=2,1523`) e a quota `1,25%`; inoltre con la futilità mensile la bocciatura finale scatta lo `0,00%` delle volte a $\mu=0$ (ramo morto) | `motore.py:78, 94`; `rev_metodo_orizzonte_py39.json` (`rej_final_000_s1_at_c = 0.0`) | Allineare `z_boccia` alla quota/frontiera e decidere con il DGS il raccordo fra «fermata per futilità» e «bocciata» |
| **A-04** | Orizzonte · §5 (riga 133) | Omissione / Limite quantificato | **importante** | Riporta FP ignorando $\varphi=0{,}5\%$ solo per lettura unica (`5,12%`), omettendo `5,95%` per `M36`; il nostro test sul bootstrap a blocchi da 10 sedute dà FP = `3,60%` (e `3,67%` con blocchi da 21 sedute su 36 mesi) | `rev_metodo_orizzonte_py39.json` (`tabella_regime`, `exp_block_bootstrap_phi005`) | Riportare `5,95%` sequenziale e inserire la taratura su 36 mesi con $\varphi > 0$ nei requisiti vincolanti prima del via |
| **A-05** | Orizzonte · §10 (riga 221) | Limite dichiarato (quantificato) | **importante** | Usa frontiere a incrementi uguali; con frequenza crescente (`0,5x→1,0x→1,5x`) i FP salgono a **`2,99%`** ($> 2{,}5\%$) | `rev_metodo_orizzonte_py39.json` (`exp_variable_frequency`) | Rendere obbligatoria la funzione di spesa di Lan-DeMets nella regola finale prima della deliberazione |
| **A-06** | Orizzonte · §3 (riga 82) | Errore | minore | Per `24m, σ=1,25, 80%, ρ=0,10` scrive «oltre 60» invece di «impossibile» (per `kmax=60` in `mercati_per_scadenza.py:16`) | Limite $k\to\infty$: $4.536 < 4.905{,}5$ trade necessari; `rev_metodo_orizzonte_py39.json` (`tabella_mercati`) | Correggere «oltre 60» in «impossibile» |
| **A-07** | Orizzonte · §"In breve", §5 (riga 118) | Omissione | minore | In «In breve» mesi medi e candidate/conferma non dichiarano di valere solo per $\sigma=1$ (a $\sigma=1{,}25$: `1,77` candidate e `18,0` mesi a $+0{,}30$ R); in §5 manca il FP di `M36` con finale a `1,96` (`3,06%`) | `analisi_313.txt:246`; `rev_metodo_orizzonte_py39.json` (`varianti_36m`) | Specificare `(σ = 1)` nelle righe di «In breve» (o affiancare $\sigma=1{,}25$) e riportare `3,06%` |
| **B-01** | Selezione · §6 (riga 401), §7 reg. 1 | Contraddizione (non in §B.2) | **importante** | Ammette script di conteggio sullo sviluppo *prima del sigillo* per stimare `n` e valutare `C6`, in contrasto con `caricatore.py:166–170` (`#41`, sigillo richiesto anche in sviluppo) e `DA-19` | `caricatore.py:166–170`; `DECISIONI-APERTE.md` DA-19 | Vietare letture dello sviluppo prima del sigillo (usare solo `n` da fonte/regole in C6), oppure richiedere decisione esplicita e registrazione in `N` |
| **B-02** | Selezione · §3.1 (C1–C8) | Omissione / Contraddizione (non in §B.2) | **importante** | Manca il cancello `D-32` sullo stato della finestra (`vista / esposizione incerta / ammissibile`) rispetto agli anni studiati dalla fonte pubblica (es. I-03, campione 1984–2020 dentro riserva 2005–2023) | `DECISIONI.md` D-32; `MODELLO-SCHEDA-H-003.md §2`; `DGS-37 C.3.2` | Aggiungere lo stato della finestra `D-32` dentro `C1`/`C2` o come cancello dedicato prima della classifica |
| **B-03** | Selezione · §3.7 | Contraddizione / Conclusione non dimostrata | **importante** | Pianifica $j=1$ e $j=2$ insieme (possibile mandare prima un'unità al 50% del paniere al 90,2%), in tensione con `D-38` («riesame dopo la prima verifica») e `D-31`/`D-50` (`j=2` non collaudata), assumendo $q$ esogena e indipendente | `DECISIONI.md` D-38, D-31; `verdetto_d31.py:182` | Limitare §3.7 a nota teorica per quando $j=2$ sarà collaudata; fino al riesame `D-38`, assegnare $j=1$ all'unità con `E` massimo che passa i cancelli |
| **B-04** | Selezione · §3.4 e App. A V1 | Omissione | **importante** | `E medio della scelta` (`3,123%`, `2,184%`, `8,438%`) supera `E con le stime` (`2,58%`, `1,76%`, `7,22%`) del +17–24% per bias di Jensen (`sigmoid` convessa), non spiegato; distribuzione `lognormal` di $n,\sigma$ non dichiarata in prosa | `rev_metodo_selezione_py39.json` (`prior_mean_mc` `9,51%` vs `8,00%`); `selezione.py:232–233` | Dichiarare esplicitamente la distribuzione log-normale e il bias di Jensen (o centrare la perturbazione sulla media di $p$ invece che sui log-odds per il VOI assoluto) |
| **B-05** | Selezione · §4.3 pt 1 e pt 4 | Contraddizione / Difetto di disegno | **importante** | (a) «Stime sigillate» senza sale da 256 bit (`DA-07`/`DA-22`) e «Gemini o critico Claude a freddo» in tensione con `D-15`; (b) la soglia «fattore 4» scatta per puro rumore sul **33,5%** delle idee ($k=3$, e **61,8%** per $k=5$), compromettendo l'indipendenza del modello §4.4 | `DECISIONI.md` D-15; `DA-07`/`DA-22`; `rev_metodo_controlli_extra_py39.json` (`B1`) | Imporre commitment con nonce 256 bit, distinguere fornitori di modello (D-15), e ritarare la soglia di disaccordo (es. fattore 6–8 o separare discussione dalla stima aggregata) |
| **B-06** | Selezione · §1.2, §5.2 (Tab. H) | Omissione / Incoerenza | minore | (a) Ambiguità «screening conta in N» vs `sigillo.py` (che conta le varianti al sigillo); (b) Tabella H modella solo `media > +0,25 R` (omettendo `L > 0` e potenza $\ge 50\%$ di D-36); (c) manca tetto cumulativo per famiglia e gestione di `m > 1` varianti | `sigillo.py:6–7`; `verdetto_d31.py:250–261`; `selezione.py:70–72` | Chiarire che `N` cresce al sigillo di `m` varianti, imporre `m=1` finché non collaudate altre quote e aggiungere un tetto cumulativo per famiglia |
| **B-07** | Selezione · App. A V8 | Imprecisione minore | minore | `verifiche_proposta.py:200` usa varianza di popolazione (`/n`) mentre `orb_londra.metriche:396` usa campionaria (`/(n-1)`) | `verifiche_proposta.py:200`; `orb_londra.py:396`; `rev_metodo_selezione_py39.json` | Specificare la formula esatta con fattore $(n-1)/n$ per la `stdev` campionaria (il principio resta intatto) |
| **C-01** | Fondamenta · §3.3, §4.1 | Omissione | **importante** | Non rileva che `esegui_verifica.py:331–342` (`lacune_nei_dati`) assume una sessione contenuta in **un singolo giorno UTC** (`registrati[lato].get(g)` e `range(a, b, 60)`), incompatibile con I-02, I-03, I-04 e panieri multi-fuso | `esegui_verifica.py:331–342` (letto su `273eab5`) | Aggiungere il refactoring di `lacune_nei_dati` su finestre UTC multi-giorno come requisito esplicito del passo 3 (Mossa 4) |
| **C-02** | Fondamenta · §3.1, App. A (`scansione.py:37`) | Errore di strumento / Omissione | **importante** | `scansione.py:37` fallisce su chiamate `timedelta(...)` con soli argomenti keyword e su `argparse(default=...)`: sfuggono all'inventario le candele da **15 minuti** hardcodate 4 volte in `orb_londra.py:240,244,252,266`, `--simbolo default="XAUUSD"` in `dukascopy.py:417`, `timedelta(hours=2)/(days=4)` in `dukascopy.py:255–259`, `"prima_delle_0845"` in `esegui_verifica.py:352,356,360` | `scansione.py:37`; `rev_metodo_controlli_extra_py39.json` (`C1`) | Correggere `scansione.py` (includere `n.keywords`, `add_argument`, enum `ast.Assign`) e aggiornare l'inventario delle voci |
| **C-03** | Fondamenta · §2, §6 Mossa 1 (`avvio.py`, `collaudo_ia02.py`) | Omissione / Classificazione | **importante** | (a) `avvio.py:143` importa `esegui_h002.main` (non scollegato dalla Mossa 1); (b) `collaudo_ia02.py` (`177` righe, `IA-02`) è classificato in `Generale` ma il verdetto D-31 non lo chiama mai (seconda porta laterale via `pilota_ia02.py:35`); (c) `riserva.py:6–7` consuma date globalmente senza campo mercato | `avvio.py:143`; `pilota_ia02.py:35`; `riserva.py:6–7` | Esplicitare `avvio.py:143` e `collaudo_ia02.py` nella Mossa 1 / §2; subordinare lo schema riserva del passo 3 alle risposte del DGS del passo 4 |
| **C-04** | Fondamenta · §3.3 (righe 157, 159) | Errore | minore | (a) Riga 159 conta «quattro» cause di lacuna invece di **cinque** (manca `"spread indisponibile"`, riga 355); (b) riga 157 scrive che `momento_intraday.py:21` importa entrambe le funzioni neutre, ma è riga **22** e importa **solo `quote_eseguibili`** | `esegui_verifica.py:344–361`; `momento_intraday.py:22`; `rev_metodo_controlli_extra_py39.json` (`C1`) | Correggere «cinque cause» (includendo `"spread indisponibile"`) e «`quote_eseguibili` (`momento_intraday.py:22`)» |
| **C-05** | Fondamenta · §3.2, App. A (`G0-02`, `BT-01`, `DK-02`), App. B | Errore / Omissione | minore | `G0-02` omette `"cfd"`; `BT-01` descrive righe 15–17 non catturate; `DK-02` in §3.2 omette `:275`; App. B riporta percorsi `/tmp/claude-0/...` esterni al pacchetto; §0/§4.2 riporta ancora «37,2% a 12 mesi» | `strumenti.py:31,45,51`; `events.py:14–17`; `NOTA-FONDAMENTA-v2` App. B | Correggere descrizioni, sostituire i percorsi `/tmp/...` con i percorsi del pacchetto e riallineare i numeri sul futuro |

---

### Controllo dei criteri di qualità Q1–Q8 (`PROTOCOLLO-OPERATIVO.md §5–§6`) [DEDOTTO]

| Criterio | Lavoro 1 · Selezione | Lavoro 2 · Orizzonte | Lavoro 3 · Fondamenta v2 |
|---|---|---|---|
| **Q1 · Fonti primarie** | Buono (verifica codice `verdetto_d31.py`; dichiara non letti gli articoli integrali HXZ/MP) | Buono (cita DGS-37, SD-14, `verdetto_d31.py`) | Parziale: due citazioni inesatte su `esegui_verifica.py` e `momento_intraday.py` (C-04) |
| **Q2 · Limiti e assunzioni dichiarati** | Parziale: omette distribuzione log-normale di $n,\sigma$ e bias di Jensen nel VOI (B-04) | Parziale: omette $\sigma$ operativa nella futilità (A-02) e `σ=1` nelle etichette di «In breve» (A-07) | Parziale: non vede il limite di `scansione.py` sui keyword arg (C-02) né la sessione single-day UTC (C-01) |
| **Q3 · Controprove e casi limite** | Buono (58 + 14 controlli interni; ma manca il test della soglia 4x sul rumore ipotizzato, B-05) | Buono (36/36 controlli e MC 200k; ma manca il test di disallineamento $\sigma_{\text{plan}}\neq\sigma_{\text{vera}}$, A-02) | Discreto (controlla partizione completa delle righe scansionate, ma non testa la completezza dello scanner AST stesso, C-02) |
| **Q4 · Riproducibilità** | Ottima (script + JSON/TXT Python 3.13/3.9 identici, SHA-256 verificati) | Ottima (script + TXT 3.13/3.9 identici, SHA-256 verificati) | Parziale: App. B cita percorsi effimeri `/tmp/claude-0/...` anziché i percorsi del pacchetto (C-05) |
| **Q5 · Coerenza con decisioni vigenti** | Parziale: 5 tensioni ulteriori oltre i 6 punti di §B.2 (`caricatore.py`, `D-32`, `D-38`, `D-15`/`DA-07`, `sigillo.py`, B-01..B-06) | Buona (dichiara esplicitamente la riapertura di SD-14 e SD-10; resta aperta l'etichetta futilità/bocciatura, A-03) | Buona (non modifica nulla; manca solo l'impatto su `riserva.py` multi-mercato e `avvio.py`, C-03) |
| **Q6 · Separazione fatti/stimi/proposte** | Buona (etichette sistematiche; unica sbavatura l'uso di `E medio` nel VOI senza nota su Jensen) | Buona (etichette chiare; manca solo il confronto con `F36`/`Q36`/`S36` in «In breve», A-01) | Buona (corregge con trasparenza gli errori della v1 nel §1) |
| **Q7 · Tracciabilità artefatti** | Ottima (54/54 e 37/37 manifest OK) | Ottima | Buona nel pacchetto, debole in App. B (C-05) |
| **Q8 · Assenza di scorciatoie/complacenza** | Molto buona (scopre e documenta il rischio `σ` rivela la media, V8) | Buona (segnala $\varphi$ e blocchi 10 sedute, ma sottovaluta il costo delle 36 letture mensili, A-01) | Buona (scopre la porta laterale di `esegui_h002` da 1.894 righe) |

---

## Compito E · Verdetto finale per ciascuno dei tre lavori

### E.1 · `1-selezione/PROPOSTA-SELEZIONE-IDEE-20261217.md`
**Verdetto: «regge con correzioni».** [DEDOTTO]  
L'impianto numerico (cancelli, `E`, banda, paniere 7/8, identità dell'ordine, scala, scoperta d'integrità su $\sigma$ che rivela la media) è confermato dal ricalcolo indipendente. Prima di trasformarla in processo vincolante, servono le seguenti correzioni (in aggiunta ai 6 punti già dichiarati al DGS in `§B.2`):
1. vietare lo script di conteggio su dati di sviluppo prima del sigillo (o portarlo a decisione esplicita con conteggio in `N`, `B-01`);
2. inserire il controllo `D-32` sullo stato della finestra rispetto alle fonti pubbliche nei cancelli `C1–C8` (`B-02`);
3. subordinare §3.7 (ordine delle aperture) al riesame `D-38` e al collaudo della quota $j=2$ (`B-03`);
4. dichiarare la distribuzione log-normale di $n,\sigma$ e il bias di Jensen nel VOI (`B-04`);
5. prescrivere commitment con nonce 256 bit (`DA-07`/`DA-22`), separazione fra fornitori (`D-15`) e ritaratura della soglia di disaccordo «fattore 4» (`B-05`);
6. fissare `m = 1` variante finché non sono collaudate altre quote, chiarire il conteggio di `N` al sigillo e aggiungere un tetto cumulativo per famiglia (`B-06`), oltre alla precisazione sulla varianza campionaria in V8 (`B-07`).

### E.2 · `2-orizzonte/NOTA-ORIZZONTE-PROVA-FUTURO-20261218.md`
**Verdetto: «regge con correzioni».** [DEDOTTO]  
La diagnosi centrale (12 mesi e 24 mesi non bastano sullo scenario prudente con il paniere pianificato; 36 mesi con regola di sicurezza a 48 è l'orizzonte minimo credibile) e i calcoli principali sono confermati dal nostro motore indipendente e dal Monte Carlo. Prima della decisione del titolare su `SD-14`, servono le seguenti correzioni:
1. inserire il confronto con la lettura unica `F36` (`80,77% / 61,92%`) e con disegni a meno letture (`Q36` trimestrale `58,14%`, `S36` semestrale `59,34%`), valutando di sostituire le 36 letture mensili con 6–12 letture (`A-01`);
2. specificare operativamente quale $\sigma$ entra nella regola di futilità ai mesi intermedi (evitando $\sigma_{\text{plan}}=1{,}25$ statico che costa −6,79 pp se $\sigma_{\text{vera}}=1$, `A-02`);
3. correggere `z_boccia` in `motore.py:78, 94` e definire il rapporto tra «fermata per futilità» e «bocciata» (`A-03`);
4. integrare il rischio sequenziale da regime $\varphi$ (`5,95%` di FP se ignorato; `3,60%` col bootstrap a blocchi da 10 sedute) e rendere vincolante la funzione di spesa di Lan-DeMets per frequenza non costante (`2,99%` di FP con profilo crescente, `A-04`, `A-05`);
5. correggere «oltre 60» in «impossibile» nella tabella mercati §3 (`A-06`) e precisare `σ = 1` nelle righe di durata/candidate della tabella «In breve» (`A-07`).

### E.3 · `3-fondamenta/NOTA-FONDAMENTA-v2-20261217.md`
**Verdetto: «regge con correzioni».** [DEDOTTO]  
La misurazione del perimetro sigillato (`32` file, `6.733` righe), dei 5 gruppi, della porta laterale di `esegui_h002` (`8` file, `1.894` righe), dei 2 rifiuti espliciti e dei 24 nomi di confine è riprodotta al 100% in analisi statica indipendente. Prima di usare la nota come base per il passo 3 (architettura), servono le seguenti correzioni:
1. aggiungere l'assunzione strutturale nascosta «sessione dentro un singolo giorno UTC» di `esegui_verifica.py:331–342`, bloccante per I-02, I-03, I-04 e panieri (`C-01`);
2. correggere il bug di `scansione.py:37` (keyword arg in `timedelta(...)`, `argparse(default=...)`, `Enum`) e integrare nell'inventario le candele da 15 minuti hardcodate in `orb_londra.py:240,244,252,266`, `--simbolo default="XAUUSD"` in `dukascopy.py:417` e `"prima_delle_0845"` (`C-02`);
3. includere `avvio.py:143` (import residuo di `esegui_h002.main`), riclassificare o segnalare `collaudo_ia02.py` (`177` righe non chiamate dal verdetto) e subordinare la forma definitiva del passo 3 su `riserva.py` (oggi globale per date) e `lacune_nei_dati` alle risposte del DGS nel passo 4 (`C-03`);
4. correggere i due errori puntuali di §3.3 (5 cause di lacuna con `"spread indisponibile"`, non 4; `momento_intraday.py:22` importa solo `quote_eseguibili`, non riga 21 né entrambe, `C-04`) e ripulire le voci minori (`G0-02`, `BT-01`, `DK-02`, percorsi `/tmp/...` in App. B e numero sul futuro a 12 mesi, `C-05`).

---

## Appendice · Script indipendenti e artefatti consegnati in `brain/collaborazione/da-gemini/`

Tutti gli script sono stati eseguiti con `python3 -s -B` (Python `3.9.6`, rete bloccata, sola libreria standard, zero import di moduli `brain.*`):
- `rev_metodo_orizzonte.py` → `rev_metodo_orizzonte_py39.json` (quadratura Gauss-Legendre composita + MC 200.000 percorsi + esperimenti bootstrap a blocchi e frequenza variabile);
- `rev_metodo_selezione.py` → `rev_metodo_selezione_py39.json` (formule analitiche + MC indipendente 100.000 casi con sensibilità normale/log-normale/uniforme + analisi bias di Jensen);
- `rev_metodo_fondamenta.py` → `rev_metodo_fondamenta_py39.json` (parser AST puro su `273eab5`, perimetro, gruppi, porta laterale `esegui_h002`, 24 nomi e 2 rifiuti);
- `rev_metodo_controlli_extra.py` → `rev_metodo_controlli_extra_py39.json` (disallineamento $\sigma_{\text{plan}}/\sigma_{\text{vera}}$, confronto `M36/Q36/S36/G36`, probabilità soglia 4x su 3–5 stimatori, verifica statica AST delle voci sfuggite a `scansione.py`).
