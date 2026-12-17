# Vetrina del Trading Brain (corsia 7)

**Candidata · 16/12/2026** · custode: la Regia. Mandato: [`../piano/MANDATO-REGIA-E-VETRINA.md`](../piano/MANDATO-REGIA-E-VETRINA.md) §9–§12.

I materiali per presentare il progetto a chi deve capire in 30 secondi che cosa fa e perché è credibile, e reggere 30 minuti di domande. Ne fa parte la sala macchine, la pagina da cui i membri vedono le macchine lavorare.

**Regole della cartella:** solo testi, HTML, CSS e SVG; gli script servono solo a mostrare le pagine e non leggono dati di mercato; nessun rendimento, backtest, proiezione o promessa; ogni numero dal file dei numeri; nessuna risorsa scaricata all'apertura; nessun nome di persona né marchio altrui.

## Contenuto

| Percorso | Che cos'è | Stato |
|---|---|---|
| `PIANO-IDENTITA.md` | Piano dei token, i due semi, la scelta, i contrasti (VET-1) | bozza |
| `stile/token.css` | Il solo file dei token | bozza |
| `stile/base.css`, `stile/prova.js` | Caratteri, stampa, prova incorporata dei numeri | bozza |
| `dati/numeri.js` | Il solo file dei numeri, con classe, fonte, data e commit | 16/12/2026 |
| `caratteri/` | IBM Plex, licenza OFL 1.1 | — |
| `dati/macchine.js`, `dati/sala.js` | Stati delle dieci macchine; bacheca, arretrato e decisioni per la sala macchine | 16/12/2026 |
| `stile/macchine-vista.js`, `stile/simboli.html` | Simboli di maturità e tabella delle macchine | bozza |
| `index.html` | Ingresso della vetrina: da qui si apre tutto | bozza |
| `pagine/uso.html` | Come si usa l'identità, con esempi giusti e sbagliati (VET-1) | bozza |
| `pagine/ecosistema.html` | Tavola dell'ecosistema (VET-2) | bozza |
| `pagine/cammino.html` | Il cammino di un'idea (VET-3) | bozza |
| `pagine/dossier.html` | Dossier A4 (VET-4) | bozza |
| `pagine/presentazione.html` | Presentazione 16:9 con note (VET-5); stampa a 13 pagine 16:9 | bozza |
| `pagine/sintesi.html` | Sintesi di una pagina A4 (VET-6) | bozza |
| `pagine/sala-macchine.html` | Sala macchine (VET-7) | 16/12/2026 |
| `pagine/verifica-esterna.html` | Indice per la verifica esterna (VET-8) | bozza |
| `pagine/domande-scomode.html` | Domande scomode (VET-9) | bozza |
| `prove/` | Pagine di prova dei due semi | archivio della scelta |
| `schermate/` | Schermate a 1.280 e 390 px | 16/12/2026 |

Stato «candidata» dal 16/12/2026: tre prove del lettore, sette letture del risk manager (l'ultima senza rilievi importanti), due revisioni a freddo, controllo automatico da tastiera. Non fatto: una prova con un vero lettore di schermo. Prossimi passi, umani: lettura del collaboratore A (CT-9), parere del DGS (messaggio 34), approvazione del titolare.

## Come si aggiorna

1. Un numero cambia: si cambia solo in `dati/numeri.js` (valore, data, commit, controllo) e si annota qui sotto.
2. Le pagine si aprono dal disco (`index.html`), senza rete. Le schermate si rifanno con Playwright a 1.280 e 390 px; l'esportazione PDF dal browser con «Stampa» (A4) usa già i fogli di stile per la stampa.
3. Ogni pagina porta lo stato («Bozza», «Candidata») e la data finché il titolare non la approva.

## Provato e scartato

- Seme A come direzione principale: i certificati affiancati diventano una fila di schede uguali (vedi `PIANO-IDENTITA.md` §7).
- Una linea guida tratteggiata attraverso la tavola: decorativa, confondeva le frecce.
- Il marchio «collaudata» su scheda e sigillo: non ha fonte finché i giri di verifica non sono puliti.
- Leggere i numeri da un file JSON con `fetch`: non funziona aprendo la pagina dal disco; il file dei numeri è uno script.

## Versioni

- 16/12/2026 · prima bozza: piano, token, caratteri, numeri, due pagine di prova.
- 16/12/2026 · correzioni della revisione a freddo (`PIANO-IDENTITA.md` §8).
- 16/12/2026 · tavola, cammino, sala macchine, dossier, sintesi, presentazione, indice per la verifica esterna, domande scomode, pagina d'uso, ingresso. Numero aggiunto: `macchine` (10).
