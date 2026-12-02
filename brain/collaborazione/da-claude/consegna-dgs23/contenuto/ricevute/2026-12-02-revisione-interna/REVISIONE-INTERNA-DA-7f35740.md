# Revisione interna del codice cambiato da `7f35740` a `7076374` · 02/12/2026

**Chi e con quale limite.** L'ha fatta Claude, cioè l'autore del codice. Non è una revisione indipendente: serve a trovare prima del congelamento quello che l'autore può ancora vedere. La revisione indipendente resta il giro contato di Gemini (D-56).

**Perimetro letto per intero, riga per riga del diff** (`git diff 7f35740 7076374`):

| File | Righe cambiate | Che cosa porta |
|---|---|---|
| `esecuzione/avvio.py` | 39 | #143: una sola `--scheda`, sigillo che contiene esecutore e lanciatore |
| `esecuzione/esegui_verifica.py` | 174 | #143, #144, #145, #146, #148, #152, #153, #154, D-59 |
| `esecuzione/manifesto.py` | 43 | #147, D-59 |
| `esecuzione/riserva.py` | 18 | #149, #150, #154 |
| `esecuzione/esegui_h002.py` | 15 | #146 a (fuso per periodi), #151 |
| `verdetto/verdetto_d31.py` | 5 | #144 (sedute non valutabili nel veto) |

Fuori dal perimetro e non rivisti qui: i test, gli script dei mutanti, lo strumento di diagnosi (contorno, con test e mutanti propri), il Guardian D2.

## Che cosa ho controllato, e con quale prova

1. **Il verdetto con sedute non valutabili.** L'esecutore passa le coppie (None, None) sia al veto sia al verdetto e poi cambia solo la causa. L'esito «non decidibile» viene dal verdetto stesso: senza `ignote`, `controlla_coppie` rifiuta (None, None), quindi i dati risultano inidonei e l'esito è «non decidibile». Il veto viene controllato prima: un veto fallito dà «bocciata» (D-35). Prova: `verdetto_d31.py` righe 196–225; test `test_lacuna_scoperta_nei_dati_non_decidibile_con_traccia` e `test_veto_accertato_su_blocchi_completi_prevale_sulla_lacuna`; mutanti VD135, VD136.
2. **#154 nel registro.** `gia_autorizzata=True` su una prenotazione non autorizzata non può capitare: lo stato non torna da «autorizzato» a «prenotato». `None` lascia la regola di prima per chi chiama senza l'argomento (le sonde di Gemini). Prova: `TestStessaChiaveConcorrente`, mutanti PR25, PR26.
3. **Lanciatore ed esecutore leggono la stessa scheda.** `scheda_indicata` e `argparse` divergono solo nei casi d'errore (per esempio `--rapporto --scheda`), dove si fermano entrambi con codice 2.
4. **#153.** Un valore che comincia con `--` viene contato come nome d'opzione: al più produce un rifiuto in più (codice 2), mai un'esecuzione con un valore diverso. Nessun percorso valido comincia con `--`.
5. **Ambiente prima dell'esito.** In tutti i percorsi che arrivano all'esito la variabile `sigillo` è definita (passo 3, prima del ramo di ripresa con autorizzazione e senza record).
6. **Manifesto, D-59.** «dati» e «in-cache-non-registrato» con la stessa identità diventano una voce con stato «dati»; «404», «vuoto-200» e «vuoto-204» restano classi distinte, quindi discordanti e bloccanti.
7. **`testa` della riserva** letta fuori dal blocco: serve solo al confronto con le versioni della storia e con D-38. L'autorizzazione rilegge tutto sotto il blocco.

## Esito

- **Nessun difetto nuovo nel diff**, oltre a quello già trovato oggi con una prova: **#109** (lacuna nel solo intervallo d'apertura non vista dalla soglia di sessione), riaperto il 02/12.
- **Osservazione, non difetto:** in `lacune_nei_dati` la completezza è la stessa del caricatore (`_completo`, soglie provvisorie #49, #63). Ogni decisione su #109 cambierà anche qui.
- Le sonde r20 di Gemini rieseguite sul codice attuale sono riportate a parte in questa cartella.
