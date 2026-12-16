# Piano dell'identità visiva (VET-1)

**Bozza · 16/12/2026** · Regia. Processo del [mandato](../piano/MANDATO-REGIA-E-VETRINA.md) §9: piano prima del codice, revisione del piano contro il brief, costruzione, critica con le schermate.

## 1. I due semi

| | Seme A · Ufficio del saggio | Seme B · Tavola d'impianto |
|---|---|---|
| Idea | Il progetto come un ufficio che saggia le strategie e le marca solo quando superano la prova | Il progetto come un impianto disegnato in tavola tecnica: stazioni, cancelli, un serbatoio piombato, una linea nel tempo |
| Elemento memorabile (l'unico audace) | Il sistema dei marchi: un punzone ottagonale che si riempie con la maturità; gli stati impaginati come certificati | La tavola dell'ecosistema: zone di riferimento del foglio, cartiglio, legenda dei simboli, riserva campita come un serbatoio piombato |
| Titoli | IBM Plex Serif 600 | IBM Plex Sans Condensed 600 |
| Testo | IBM Plex Sans 400/500 | IBM Plex Sans 400/500 |
| Accento | Punzone `#1D4F61`, acciaio brunito | Nessun colore d'accento: il carbone; il giallo «segnale» solo come campitura di revisione |
| Pagina di prova | [`prove/seme-a-ufficio-del-saggio.html`](prove/seme-a-ufficio-del-saggio.html) | [`prove/seme-b-tavola-d-impianto.html`](prove/seme-b-tavola-d-impianto.html) |

**Scelta della Regia: seme B, Tavola d'impianto.** *Perché:* racconta l'ecosistema (VET-2) e la sala macchine (VET-7) con lo stesso linguaggio, e il disegno tecnico è un metodo, non un costume; il seme A funziona per un certificato ma su ogni altra pagina diventa una fila di schede. La scala dei marchi del seme A sopravvive come simbolo di legenda (quadrato che si riempie), non come elemento a sé. Il titolare l'ha confermata il 16/12 (scheda SD-05).

## 2. Colori, con i contrasti calcolati

Formula WCAG 2.2 della luminanza relativa [CALCOLATO: script in Python, valori arrotondati al centesimo].

| Nome | Codice | Ruolo | Contrasto |
|---|---|---|---|
| Foglio | `#FAFAF8` | Fondo, bianco neutro (non crema) | — |
| Carbone | `#17191C` | Testo e linee che portano significato | 16,85:1 sul foglio |
| Grafite | `#4B525A` | Testo secondario | 7,57:1 sul foglio |
| Quota | `#6B737C` | Note, quote, zone del foglio (solo ≥ 14 px o grafica) | 4,60:1 sul foglio |
| Traccia | `#C5CBD1` | Griglia e filetti decorativi | 1,57:1: mai unico portatore di significato |
| Segnale (B) | `#F0C23B` | Campitura sotto testo carbone | carbone sopra: 10,47:1; mai usato come testo (1,61:1) |
| Punzone (A) | `#1D4F61` | Marchi e stati | 8,58:1 sul foglio; 7,38:1 sul velo |
| Velo (A) | `#E4EAED` | Fondo dei certificati | carbone sopra: 14,50:1 |

Nessun significato affidato al solo colore: la maturità si legge dal riempimento del simbolo e dalla parola accanto; il giallo evidenzia, non classifica. Leggibile da chi non distingue rosso e verde: non ci sono né rosso né verde.

## 3. Caratteri

IBM Plex Sans, Sans Condensed, Serif e Mono, licenza SIL Open Font License 1.1 ([`caratteri/OFL.txt`](caratteri/OFL.txt)), file del sottoinsieme latino nella cartella [`caratteri/`](caratteri/), nessuno scaricato all'apertura. Controlli [CALCOLATO: lettura dei file con fontTools]: tutte le lettere accentate italiane, «», €, ’ presenti; cifre a larghezza fissa in tutti i pesi (le cifre sono già tabulari di base). Il monospazio solo per impronte e commit.

## 4. Griglia

Unità di 8 px; testo al massimo 66 caratteri per riga; pagina fino a 1.180 px; tavola a tutta larghezza con cartiglio in basso a destra.

```
+--------------------------------------------------------------+
| Trading Brain                                  [Bozza · data]|
| nota di pagina                                               |
|                                                              |
| Frase che basta da sola (30 secondi)                         |
| sottotitolo, 2–3 righe                                       |
|                                                              |
| +----------------------------------------------------------+ |
| | A        1          2          3          4          5   | |
| |                                                          | |
| | B   [stazione] --> [stazione] --> [stazione] --> ----    | |
| |                                                          | |
| | C                                                        | |
| +-------------------------------------+--------------------+ |
| | legenda dei simboli                 | cartiglio          | |
| +-------------------------------------+--------------------+ |
|                                                              |
| La tavola in parole (dettaglio, 30 minuti)                   |
| misure con provenienza   |   |   |                           |
| fonti dei numeri                                             |
+--------------------------------------------------------------+
```

## 5. Principi

1. Ogni numero viene dal [file dei numeri](dati/numeri.js) e apre la sua provenienza (classe, fonte, data, commit); in stampa diventa una nota.
2. Ogni pagina ha una frase che basta da sola e il dettaglio per chi verifica.
3. Lo stesso simbolo di maturità per tutto, da «idea» a «operativa in demo».
4. Un solo elemento audace per pagina; il resto quieto.
5. Nessun movimento, per ora: il solo momento orchestrato si deciderà sulla sala macchine.

## 6. Revisione del piano contro il brief

Che cosa avrei fatto uguale per qualunque progetto finanziario, e che cosa ho cambiato:
- **Fila di quattro numeri grandi in schede** (il «cruscotto» di sempre): sostituita da misure su un filetto, ciascuna con la provenienza, e il primo numero è uno zero (strategie promosse).
- **Blu scuro e oro:** scartati entrambi; l'oro avrebbe anche ridotto il progetto al suo primo impianto.
- **Un grafico in alto:** al suo posto «il grafico che manca».
- **Icone generiche (scudo, lucchetto, ingranaggio):** sostituite da simboli disegnati per il soggetto (punzone, serbatoio piombato, metro).
- **Serif ad alto contrasto con sfondo crema:** IBM Plex Serif ha contrasto basso e il fondo è un bianco neutro; nel seme B il serif sparisce.

## 7. Critica con le schermate (16/12)

Schermate in [`schermate/`](schermate/) a 1.280 px e 390 px, più un'esportazione A4 di prova [VERIFICATO: guardate dalla Regia].
- Seme B: la riserva copriva la didascalia della macchina; spostata in basso a destra.
- Seme B, telefono: la tavola scorre di lato (larghezza minima 820 px); aggiunta una riga che lo dice. Per VET-2 servirà una versione verticale.
- Seme A: i tre certificati affiancati sono uguali per forma e peso; è il motivo principale per cui la Regia non lo raccomanda.
- Tolto prima di consegnare: la linea tratteggiata grigia che attraversava la tavola del seme B all'altezza delle stazioni; era decorativa e confondeva le frecce.

Non ancora fatto: prova da tastiera e lettore di schermo completa, esportazione PDF controllata nell'ordine di lettura, misura 16:9.

## 8. Revisione indipendente a freddo (16/12)

Un sotto-agente che non aveva visto il lavoro ha letto materiali, brief e controlli di uscita. Rilievi corretti:
- l'etichetta dei 164 difetti diceva «trovati dalla macchina su sé stessa»: il registro indica soprattutto Gemini, il DGS e altri revisori; corretta;
- scheda e sigillo portavano il marchio «collaudata» senza fonte (giri puliti 0 su 2): ora «in costruzione», come la macchina;
- «ogni 3 mesi una lettura» era una proposta del banco, non un fatto: ora «letture periodiche (proposta)»;
- frasi che facevano attendere una curva dei guadagni: ora «solo se un verdetto la giustifica»;
- colori scritti in esadecimale nel disegno: ora leggono i token; zone del foglio portate a 14 px;
- provenienza collegata al numero con `aria-describedby`; avviso per chi apre la pagina senza script; legenda con ruolo di gruppo.
