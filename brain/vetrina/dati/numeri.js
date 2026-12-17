/* Il solo file di numeri della vetrina. Ogni materiale legge da qui.
   Ogni numero ha: valore, testo, classe di contenuto, fonte, data, commit e come è stato controllato.
   Regole: nessun rendimento, nessun risultato di strategia, nessun dato di mercato.
   Aggiornare: cambiare il valore, la data e il commit; annotare il cambio nel README della vetrina. */
window.NUMERI = {
  aggiornati: "16/12/2026",
  voci: {
    potenza_riserva: {
      valore: "22–32%", testo: "probabilità che la verifica sulla riserva riconosca il vantaggio minimo pianificato, con le regole di oggi",
      classe: "IN VERIFICA", fonte: "brain/governance/REGISTRO-MODIFICHE.md, voce v2.78 (studio laboratorio/studi/risultati/potenza_50_80_due_anni.md)",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella voce; calcolo dell'Officina, approssimazione normale, non ricontrollato dalla Regia"
    },
    potenza_candidata: {
      valore: "32%", testo: "potenza della verifica per la prima candidata a +0,25 R, contro il 50% richiesto da D-36",
      classe: "IN VERIFICA", fonte: "brain/governance/REGISTRO-MODIFICHE.md, voce v2.77; decisione D-36",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella voce (900 operazioni, σ = 1 R); la non ammissibilità è una deduzione della Regia da D-36"
    },
    priori_candidata: {
      valore: "4%", testo: "probabilità a priori della prima candidata, stimata dal DGS",
      classe: "VERIFICATO", fonte: "brain/governance/REGISTRO-MODIFICHE.md, voce v2.39 (riscontro del DGS sulla bozza della scheda I-03)",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella voce v2.39; è una stima del DGS, non una misura"
    },
    mesi_futuro: {
      valore: "81", testo: "mesi di prova sul futuro per il 50% di probabilità di promuovere la prima candidata, se il suo vantaggio vero fosse +0,25 R",
      classe: "IN VERIFICA", fonte: "brain/piano/BANCO-PROVA-FUTURO-PROPOSTA.md, §2 e tabella del §3 (σ = 1 R; 18,9 operazioni al mese, frequenza della scheda in bozza)",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella proposta, approssimazione normale; non ricontrollato dalla Regia"
    },
    prob_12_mesi: {
      valore: "11%", testo: "probabilità di promuovere la prima candidata in 12 mesi di prova sul futuro, alle stesse ipotesi",
      classe: "IN VERIFICA", fonte: "brain/piano/BANCO-PROVA-FUTURO-PROPOSTA.md, §2",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella proposta; non ricontrollato dalla Regia"
    },
    obiettivo_mensile: {
      valore: "1–2%", testo: "rendimento mensile che per il titolare «va benissimo» su un futuro conto di trading proprietario: un desiderio registrato, non una previsione",
      classe: "VERIFICATO", fonte: "brain/governance/DECISIONI.md, D-30; scheda SD-11 (opzione A)",
      data: "16/12/2026", commit: "5dc7957",
      controllo: "letto nella riga D-30"
    },
    macchine: {
      valore: "10", testo: "macchine nell'ecosistema, dall'idea all'esecuzione",
      classe: "CALCOLATO", fonte: "brain/vetrina/dati/macchine.js (dalla tavola dell'ecosistema)",
      data: "16/12/2026", commit: "c5f82c9",
      controllo: "contate le voci del file degli stati: 10"
    },
    schede_sigillate: {
      valore: "0", testo: "schede di strategia sigillate",
      classe: "VERIFICATO", fonte: "brain/governance/STATO-PROGETTO.md, «Contatori» («nessuna oltre la scheda») e «Cosa manca», punto 4",
      data: "16/12/2026", commit: "a38415e",
      controllo: "la scheda della prima candidata è in bozza; il sigillo è fra i passi che mancano"
    },
    strategie_promosse: {
      valore: "0", testo: "strategie che hanno superato lo screening",
      classe: "VERIFICATO", fonte: "brain/governance/STATO-PROGETTO.md, «Dove siamo»",
      data: "16/12/2026", commit: "a38415e",
      controllo: "letto nella scheda di stato del 16/12"
    },
    riserva_letture: {
      valore: "0", testo: "letture della riserva di verifica",
      classe: "VERIFICATO", fonte: "brain/governance/STATO-PROGETTO.md, «Contatori»; decisioni D-38 e D-65",
      data: "16/12/2026", commit: "a38415e",
      controllo: "letto nella scheda di stato del 16/12"
    },
    decisioni: {
      valore: "72", testo: "decisioni registrate (D-01…D-72)",
      classe: "CALCOLATO", fonte: "brain/governance/DECISIONI.md",
      data: "16/12/2026", commit: "1091510",
      controllo: "contate le righe che iniziano con D-nn: 72, l'ultima D-72 del 14/12"
    },
    difetti: {
      valore: "164", testo: "difetti trovati nella macchina e registrati, circa 2 su 3 da revisori di altri modelli di IA",
      classe: "CALCOLATO", fonte: "brain/laboratorio/REGISTRO-DIFETTI.md",
      data: "16/12/2026", commit: "1091510",
      controllo: "righe da #1 a #164 senza buchi; nella colonna «Trovato da» primo nome Gemini 94, DGS 8, DeepSeek 3 (105 su 164, circa 2 su 3); Claude, che scrive il codice, 28; revisori «notturni» o «del laboratorio» non identificati nei documenti 23; titolare 3; prove automatiche 2 (CALCOLATO, 16/12); circa 28 righe hanno gravità critica; alcuni difetti restano aperti, fra cui il #92"
    },
    giri_puliti: {
      valore: "0 su 2", testo: "giri di verifica puliti (D-56), sui due richiesti",
      classe: "VERIFICATO", fonte: "brain/governance/STATO-PROGETTO.md, «Contatori»; decisione D-56",
      data: "16/12/2026", commit: "a38415e",
      controllo: "letto nella scheda di stato del 16/12"
    },
    idee: {
      valore: "10", testo: "idee scritte nel catalogo; nessuna giudicata come scheda, due famiglie con esplorazioni già registrate",
      classe: "CALCOLATO", fonte: "brain/laboratorio/ipotesi/CATALOGO-IDEE-D67.md",
      data: "16/12/2026", commit: "1091510",
      controllo: "contati i codici I-nn distinti del catalogo: 10"
    },
    prove_automatiche: {
      valore: "993", testo: "prove automatiche per versione di Python, in 36 gruppi, tutte verdi al commit 538a2a7",
      classe: "VERIFICATO", fonte: "brain/governance/REGISTRO-MODIFICHE.md, voce v2.77 (CI del commit 538a2a7)",
      data: "16/12/2026", commit: "1091510",
      controllo: "letto nella voce v2.77, che li ricava dai log della CI; la Regia non ha rieseguito i test"
    },
    mutanti: {
      valore: "777", testo: "sabotaggi controllati preparati nella campagna in corso, esiti non ancora pubblicati",
      classe: "VERIFICATO", fonte: "brain/governance/REGISTRO-MODIFICHE.md, voce v2.77",
      data: "16/12/2026", commit: "1091510",
      controllo: "letto nella voce v2.77; esiti non ancora pubblicati"
    }
  }
};
