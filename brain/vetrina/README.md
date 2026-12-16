# Vetrina del Trading Brain (corsia 7)

**Bozza · 16/12/2026** · custode: la Regia. Mandato: [`../piano/MANDATO-REGIA-E-VETRINA.md`](../piano/MANDATO-REGIA-E-VETRINA.md) §9–§12.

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
| `prove/` | Pagine di prova dei due semi | bozza |
| `schermate/` | Schermate a 1.280 e 390 px | 16/12/2026 |

Da fare, in ordine: VET-2 tavola dell'ecosistema, VET-3 cammino di un'idea, VET-7 sala macchine, VET-4 dossier, VET-5 presentazione, VET-6 sintesi, VET-8 indice per la verifica esterna, VET-9 domande scomode.

## Come si aggiorna

1. Un numero cambia: si cambia solo in `dati/numeri.js` (valore, data, commit, controllo) e si annota qui sotto.
2. Le schermate si rifanno con Playwright a 1.280 e 390 px; l'esportazione PDF dal browser con «Stampa» (A4) usa già i fogli di stile per la stampa.
3. Ogni pagina porta «Bozza» e la data finché il titolare non la approva.

## Provato e scartato

- Seme A come direzione principale: i certificati affiancati diventano una fila di schede uguali (vedi `PIANO-IDENTITA.md` §7).
- Una linea guida tratteggiata attraverso la tavola: decorativa, confondeva le frecce.
- Il marchio «collaudata» su scheda e sigillo: non ha fonte finché i giri di verifica non sono puliti.
- Leggere i numeri da un file JSON con `fetch`: non funziona aprendo la pagina dal disco; il file dei numeri è uno script.

## Versioni

- 16/12/2026 · prima bozza: piano, token, caratteri, numeri, due pagine di prova.
- 16/12/2026 · correzioni della revisione a freddo (`PIANO-IDENTITA.md` §8).
