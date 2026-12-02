# Scheda D-56 per difetto e requisito aperto · BOZZA del 02/12/2026

**Che cosa è.** D-56 chiede, prima del giro contato di Gemini, di dire per ogni punto aperto se blocca il congelamento o se si può rinviare, e perché. Qui c'è la **proposta di Claude**: le classificazioni le decide il titolare, con il parere del DGS (messaggio 23).

**Due congelamenti distinti (DGS-26):**
- **per la revisione:** il codice che Gemini esamina nel giro contato;
- **per l'accesso reale:** il permesso di leggere la riserva.

Un punto può non bloccare il primo e bloccare il secondo.

## Difetti

| Difetto | Stato | Proposta per la revisione | Proposta per l'accesso reale | Motivo |
|---|---|---|---|---|
| #109 lacune nei minuti | corretto (R+, D-63); 20/20 mutanti mirati uccisi su 3.13 e 3.9 | chiuso; conferma nella campagna completa sul candidato | bloccante | cambiava l'esito in silenzio |
| #144 sedute senza dati | corretto (02/12) | chiuso | chiuso | — |
| #154 stessa prenotazione, due processi | corretto (esclusiva, D-62); mutanti mirati uccisi su 3.13 e 3.9 | chiuso; conferma nella campagna completa sul candidato | bloccante | letture doppie della riserva |
| #155 file non decodificabile dopo l'autorizzazione; messaggio falso del lanciatore | trovato e corretto il 02/12 (regola I/T da confermare col DGS); 9/9 mutanti mirati uccisi su 3.13 e 3.9 | chiuso, se il DGS conferma la regola; conferma nella campagna completa | bloccante | autorizzazione senza esito, ripresa che rilegge, possibile fuga di prezzi nella causa |
| #92 nessuna barriera fisica alla lettura | aperto, da dichiarare | rinviabile, **dichiarato** nel mandato | coperto da D-55 | è il tema del testimone |
| #108 ASK ≥ BID solo su apertura e chiusura | aperto, «da decidere» | rinviabile | da decidere prima | cambia quali minuti sono eseguibili: è una scelta di metodo |
| #116 limiti bootstrap a filo (protocollo IA-02) | aperto, contorno | fuori dal perimetro | fuori dal perimetro | strumento di contorno |
| #121 robustezza degli input (protocollo IA-02) | aperto, contorno | fuori dal perimetro | fuori dal perimetro | strumento di contorno |

## Requisiti dell'ultimo lotto ancora aperti

| Requisito | Stato | Proposta per la revisione | Proposta per l'accesso reale |
|---|---|---|---|
| 1 · D-55, lettura solo dopo l'autorizzazione pubblicata (testimone; riprese A/W/C/R) | deciso dal titolare (`c611217`), **non implementato** | rinviabile, **dichiarato** | **bloccante** |
| 2 · D-54, ambiente di riferimento unico | deciso (`c611217`), non implementato | rinviabile, dichiarato | bloccante |
| 3 · procedura di potenza nel contratto H-003 | aperto | rinviabile (oggi «dichiarata, non ricalcolata», #141) | bloccante per una scheda vera |
| 6 · stati dei file | in parte (#144, #109) | da verificare punto per punto | bloccante |
| 7 · B1, inventario attestato | aperto, serve il sì del titolare | rinviabile | da decidere |
| 11 · collaudo delle quote successive | aperto | rinviabile (oggi solo la prima quota, 2,5%, è ammessa) | serve solo per una seconda apertura |

## Da decidere (titolare, con il DGS)
1. Se il giro contato si fa sul codice di oggi, con D-55 e D-54 **dichiarati come fuori dal giro**, oppure dopo averli implementati.
2. #108: lasciarlo com'è, dichiarato, o correggerlo prima.
