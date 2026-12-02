# Lavoro della sera · 02/12/2026

**Dove siamo (11:30 UTC):**
- #154 chiuso nel codice (`fd9186f`): suite verdi su 3.13 e 3.9 (266).
- #109 con la regola R+ nel codice (`ed4d0f8`).
- Mutanti riallineati (`22d3c5b`).
- In corso, staccata: corsa mirata su una copia fissa di `22d3c5b`:
  - suite su 3.13 e 3.9;
  - 20 mutanti: EV09, EV73–EV75, CB04, EV78–EV89, PR25, PR26, CR01.
  - Log in `scratchpad/c22_<python>/`; ognuno finisce con il file `fatto`.

## Passi, in ordine (Claude)

1. **Raccogliere la corsa su `22d3c5b`.**
   - Se tutto è verde e ucciso: #109 e #154 CORRETTO nel registro dei difetti; tabella d'accettazione (requisiti 13 e 14); registro delle modifiche; ricevute in `ricevute/2026-12-02-misura-lacune/log/`.
   - Se qualcosa sopravvive o fallisce: si guarda la causa prima di ogni altra cosa.
2. **Due prove che il DGS-26 chiede e che mancano** (test prima, poi codice solo se serve):
   - **dipendenza nel calcolo:** con una lacuna alle 10:00 le coppie delle 20 sedute successive restano identiche a quelle senza lacuna; con una alle 08:10 lo storico cambia (giustifica la propagazione di D-62);
   - **ordine degli argomenti:** confronto con l'invocazione canonica sugli stessi ingressi e sullo stesso stato iniziale (stesso record, stessa impronta dell'impegno, stessi byte del rapporto).
3. **Campagna completa dei mutanti** su una copia fissa del candidato, 3.13 e 3.9, lanciata staccata (`setsid`) perché dura più di due ore:
   - corridori: percorso (148), esecuzione (300), verdetto (136), simulatore (40), diagnosi (17), misura (13);
   - prima della corsa, controllo dei bersagli di tutti i mutanti.
4. **Sonde r20 di Gemini** sul candidato, invariate, su 3.13 e 3.9.
5. **Pacchetto per il DGS** `consegna-dgs23.zip` con `SHA256SUMS`, poi completare il **messaggio 23** (`collaborazione/da-claude/MESSAGGIO-23-DGS.md`) togliendo tutti i «[DA …]».
6. **Scheda D-56 per difetto** e **indice unico** del candidato (commit, prove, ricevute).
7. **Bozza del mandato a Gemini** per il giro contato 1. Si manda solo dopo il parere del DGS sul messaggio 23 e la decisione del titolare di congelare.

## Che cosa si manda, e a chi

| A chi | Che cosa | Quando |
|---|---|---|
| **DGS (ChatGPT)** | Messaggio 23 completo + `consegna-dgs23.zip` | Dopo i passi 1–5 |
| **Gemini** | **Niente per ora.** Il mandato per il giro contato (D-56) parte solo a candidato congelato, dopo il parere del DGS | Dopo il passo 7 e la tua decisione |
| **Titolare** | Riepilogo serale; decisione sul congelamento | Stasera |

## Che cosa NON si fa
- nessuna funzione nuova; niente D2;
- niente letture della riserva;
- nessuna modifica all'albero di lavoro mentre una corsa di mutanti lo copia (le corse partono da copie fisse).
