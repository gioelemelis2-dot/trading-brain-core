# Revisione interna del diff `7076374` → `f72acf6` · 03/12/2026

**Perché:** DGS-27 chiede la revisione interna del tratto successivo a quello già rivisto (`7f35740` → `7076374`, in `ricevute/2026-12-02-revisione-interna/`).

**Perimetro letto** [CALCOLATO con `git diff --stat 7076374 f72acf6`], codice:

| File | Righe (aggiunte / tolte) | Commit che lo toccano |
|---|---|---|
| `esecuzione/esegui_verifica.py` | +117 / −17 | `fd9186f` (#154 esclusiva), `ed4d0f8` e `928f155` (#109 R+), `0989386` (#155), `9ca1d90` (#156) |
| `esecuzione/caricatore.py` | +43 / −6 | `ed4d0f8` (secondi dei record), `0989386` e `9ca1d90` (#155) |
| `simulatori/orb_londra.py` | +18 / −4 | `9ca1d90` (#108, minuto dello spread) |
| `studi/misura_lacune.py` | +209 / −0 | `39961bf`…`1116a10` (strumento di contorno, fuori dal perimetro) |

`riserva.py`, `manifesto.py`, `verdetto_d31.py`, `sigillo.py` e `dukascopy.py` non cambiano nel tratto. Fra `9ca1d90` e `f72acf6` cambiano solo una prova (`test_orb_londra.py`) e una sonda nelle ricevute.

**Come:** ho letto riga per riga ogni modifica del codice del perimetro, confrontandola con la regola decisa (D-62, D-63, D-64, DGS-26, DGS-27) e con le prove che la coprono.

## Esito

**Nessun difetto nuovo** [DEDOTTO dalla lettura]. Note:

1. **`lacune_nei_dati` ricalcola `minuto_dello_spread` per ogni lacuna** (dentro il ciclo dei lati). Il risultato è identico, costa un po' di tempo. Nota di forma, nessun effetto sugli esiti.
2. **`FermataDopoAutorizzazione` copre insieme T (rimediabile) e le eccezioni impreviste.** DGS-27 Q1 chiede, per l'imprevisto, «ripresa sospesa, nessun ritentativo automatico». Oggi non c'è ritentativo automatico: il lanciatore esce con codice 2 e il messaggio vero; la ripresa la avvia una persona. Il messaggio dice «rimossa la causa, lo stesso comando riprende»: per l'imprevisto conviene dire «capire la causa prima di rilanciare». **Proposta** di sola forma, da decidere col DGS.
3. **Due copie della regola «eseguibile».** `misura_lacune._eseguibile` (contorno) ripete la regola di `orb_londra.quote_eseguibili`. Sono uguali per lettura, ma nessuna prova le confronta. Lo strumento è fuori dal perimetro e non decide nulla. **Proposta:** una prova di uguaglianza, o l'uso diretto della funzione del simulatore.
4. **«ASK identico al BID» nella finestra → I.** L'oggetto confrontato è il giorno intero: un giorno in cui **ogni** minuto ASK ha i quattro prezzi uguali al BID (`_ask_diverso_dal_bid`). Un singolo prezzo uguale non basta. Questo risponde alla precisazione chiesta da DGS-27 Q1.

## Coperture verificate

| Regola | Prova | Mutanti |
|---|---|---|
| Esclusiva (#154) | `test_esclusiva_*`, `test_ripresa_dopo_la_caduta_del_primo_durante_la_lettura`, `test_stessa_chiave_*` | EV78–EV80, PR25, PR26 |
| R+ e propagazione (#109, #156) | `TestLacuneNeiDati` (`test_109_*`), `TestConfineDelloStorico`, `TestDipendenzaDelloStorico`, contratto | EV73–EV75, EV81–EV89, EV82, EV93–EV95, CB04, CR01 |
| Estremi contraddittori (#108) | `test_108_estremi_ask_sotto_bid_minuto_non_eseguibile` | O25, O41–O43 |
| Minuto dello spread dalle 08:30 compreso | `test_spread_dello_storico_dal_minuto_delle_0830_compreso` (scritta dopo il codice, per O44) | O34, O44 |
| File non decodificabile e ASK = BID → I (#155) | `test_155_*` (percorso, lanciatore, categorie) | CR02–CR05, N71, N72, Q08 |
| Fermo dopo l'autorizzazione detto dal lanciatore (#155) | `test_155_fermo_dopo_l_autorizzazione_detto_dal_main` | EV90–EV92 |

Esiti della campagna sul candidato: `log/campagna_9ca1d90_*` e `log/campagna_f72acf6_orb_*`.
