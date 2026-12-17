/* Il solo file degli stati delle macchine. Lo leggono la tavola dell'ecosistema e la sala macchine.
   Scala di maturità: idea, progetto, costruzione (in costruzione), collaudata, operativa (operativa in demo).
   Ogni stato ha fonte, data e commit. Nessun risultato di strategia. */
window.MACCHINE = {
  aggiornate: "16/12/2026",
  livelli: {
    idea: "idea", progetto: "progetto", costruzione: "in costruzione",
    collaudata: "collaudata", operativa: "operativa in demo"
  },
  voci: {
    macro: {
      adesso: "Niente: ferma per scelta, per non disperdere il lavoro", aspetta: "Il primo verdetto, o la scelta del titolare di riattivarla con i collaboratori", chi: "nessuno",
      nome: "Formazione e macro", cosa: "Studia come funzionano i mercati, da più discipline, per far nascere idee con un perché economico",
      stato: "costruzione", nota: "in costruzione, ferma dal 18/11 fino al primo verdetto",
      fonte: "governance/STATO-PROGETTO.md, cantiere 2", data: "16/12/2026", commit: "a38415e"
    },
    osservatorio: {
      adesso: "Niente: parcheggiata", aspetta: "Il primo giudizio sigillato della macchina", chi: "nessuno",
      nome: "Osservatorio del ragionamento", cosa: "Registra le letture del grafico prima dell'esito e misura quanto sono affidabili",
      stato: "idea", nota: "parcheggiata: parte solo dopo il primo giudizio sigillato",
      fonte: "piano/IDEA-OSSERVATORIO-RAGIONAMENTO.md, §4", data: "16/11/2026", commit: "79e8be5"
    },
    ricerca: {
      adesso: "La scheda della prima candidata (momento intraday) è in bozza", aspetta: "Le scelte del titolare elencate nella scheda", chi: "Claude propone le idee (D-67), il titolare sceglie",
      nome: "Ricerca delle idee", cosa: "Scrive ogni idea come scheda verificabile, con le regole fissate prima di vedere i dati",
      stato: "costruzione", nota: "10 idee scritte; la prima scheda candidata è in bozza",
      fonte: "governance/STATO-PROGETTO.md, cantiere 3; laboratorio/ipotesi/CATALOGO-IDEE-D67.md", data: "16/12/2026", commit: "a38415e"
    },
    dati: {
      adesso: "Niente di nuovo: i controlli sono pronti per il nuovo candidato", aspetta: "Il congelamento del nuovo candidato", chi: "Officina",
      nome: "Dati", cosa: "Prepara la storia dei prezzi con controlli di qualità; i dati veri restano sul computer del titolare",
      stato: "costruzione", nota: "primo impianto: l'oro",
      fonte: "dati/README.md; governance/STATO-PROGETTO.md, cantiere 4", data: "16/12/2026", commit: "a38415e"
    },
    giudizio: {
      adesso: "Sta subendo una campagna di sabotaggi controllati del suo codice, per vedere se le prove li scoprono tutti", aspetta: "La fine della campagna, poi il secondo giro di verifica di Gemini", chi: "Officina; Gemini e DGS come revisori",
      nome: "Macchina che giudica", cosa: "Giudica una strategia con regole fissate prima: screening, riserva, verdetto",
      stato: "costruzione", nota: "primo impianto, sull'oro; 0 giri di verifica puliti su 2",
      fonte: "governance/STATO-PROGETTO.md, cantiere 4", data: "16/12/2026", commit: "a38415e"
    },
    riserva: {
      adesso: "È chiusa e resta chiusa", aspetta: "Due giri di verifica puliti, una scheda sigillata e l'autorizzazione del titolare", chi: "nessuno: è chiusa (protezioni contro gli errori, difetto #92 aperto)",
      nome: "Riserva di verifica", cosa: "Una parte della storia non ancora usata per nessuna verifica, con date da fissare prima del sigillo; ogni strategia vi si giudica una volta sola, e in tutto basta per circa quattro verifiche",
      stato: "costruzione", nota: "mai letta",
      fonte: "governance/STATO-PROGETTO.md, contatori; decisioni D-36 (circa quattro verifiche, stima), D-38 (date da fissare) e D-65", data: "16/12/2026", commit: "5dc7957"
    },
    futuro: {
      adesso: "Il progetto del giudice completo aspetta le decisioni del titolare e il parere del DGS", aspetta: "Le decisioni del titolare sul banco di prova", chi: "proposta nella richiesta 2; decide il titolare, parere del DGS",
      nome: "Prova sul futuro", cosa: "Giudica una strategia sui dati che arrivano domani, in demo, senza consumare la storia",
      stato: "progetto", nota: "proposta del giudice completo, in attesa di decisioni",
      fonte: "piano/BANCO-PROVA-FUTURO-PROPOSTA.md; piano/REGOLE-PROVA-FUTURO-BOZZA-20261209.md", data: "16/12/2026", commit: "8b6c1ce"
    },
    esecuzione: {
      adesso: "Niente codice per regola, finché non c'è una prima strategia", aspetta: "La fine dei giri di verifica e la prima strategia", chi: "Officina, quando sarà il momento",
      nome: "Esecuzione in demo", cosa: "Manda gli ordini al conto demo, senza denaro reale, con controlli a ogni ordine",
      stato: "progetto", nota: "decisa; nessun codice prima della prima strategia",
      fonte: "governance/DECISIONI.md, D-66 e D-70; governance/STATO-PROGETTO.md, cantiere 5", data: "16/12/2026", commit: "a38415e"
    },
    rischio: {
      adesso: "Calcola e avvisa; non è ancora autorizzato per decidere", aspetta: "La riconciliazione con il conto demo", chi: "Officina; il titolare per la demo",
      nome: "Guardian, il rischio", cosa: "Calcola, avvisa e registra il rischio di ogni operazione; oggi è solo consultivo, sulla demo i suoi limiti saranno blocchi (D-66)",
      stato: "costruzione", nota: "consultivo; manca la riconciliazione con la demo",
      fonte: "governance/STATO-PROGETTO.md, cantiere 5; guardian/LEGGIMI.md", data: "16/12/2026", commit: "a38415e"
    },
    fabbrica: {
      adesso: "Niente: è la visione", aspetta: "Il primo verdetto", chi: "nessuno",
      nome: "Fabbrica multi-mercato e portafoglio", cosa: "La stessa linea per tanti mercati e tante idee; i pochi sopravvissuti insieme in un portafoglio",
      stato: "idea", nota: "visione: dopo il primo verdetto",
      fonte: "piano/VISIONE-FABBRICA-MULTIMERCATO.md", data: "21/11/2026", commit: "5eac695"
    }
  }
};
