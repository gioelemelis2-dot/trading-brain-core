/* La sala macchine: bacheca e decisioni in attesa. La Regia la aggiorna a fine sessione,
   con data e commit. È una fotografia: la verità viva è nelle richieste di unione su GitHub. */
window.SALA = {
  aggiornata: "17/12/2026, 09:15 (ora italiana)", commit: "ramo vivo c2bf5af (richieste 1, 2, 3, 4 unite)",
  bacheca: [
    { chi: "Regia", corsia: "Ingresso e governo", cosa: "Line-up, regole di coordinamento, schede di decisione", stato: "unita il 17/12", rif: "richiesta 4" },
    { chi: "Regia", corsia: "Vetrina", cosa: "Identità visiva, tavola dell'ecosistema, cammino di un'idea, sala macchine", stato: "in bozza", rif: "richiesta 5" },
    { chi: "Officina", corsia: "Macchina", cosa: "Campagna dei sabotaggi controllati sul nuovo candidato", stato: "in corso", rif: "compito CT-11; registro, voce v2.77" },
    { chi: "Titolare", corsia: "Ingresso", cosa: "Leggere e unire la richiesta 5 (vetrina)", stato: "unita il 17/12", rif: "richiesta 5" }
  ],
  arretrato: [
    { codice: "CT-6", cosa: "Rileggere la legenda delle sigle e segnalare quelle oscure", corsia: "Governo", per: "chiunque, anche appena arrivato", dim: "piccolo" },
    { codice: "CT-7", cosa: "Due idee di strategia scritte, con il perché economico", corsia: "Ricerca", per: "Collaboratore A (finanza)", dim: "piccolo" },
    { codice: "CT-8", cosa: "Passare a privato con GitHub Pro, poi proteggere rami ed etichette", corsia: "Ingresso", per: "il titolare (servono i suoi permessi)", dim: "piccolo" },
    { codice: "CT-9", cosa: "Lettura di credibilità finanziaria della vetrina", corsia: "Vetrina", per: "Collaboratore A (finanza)", dim: "medio" },
    { codice: "CT-10", cosa: "Secondo giro di verifica di Gemini sul nuovo candidato", corsia: "Revisioni", per: "Gemini, su messaggio del titolare", dim: "medio" }
  ],
  decisioni: [
    { domanda: "Passare il repository a privato con GitHub Pro e attivare le protezioni", consiglio: "Deciso il 16/12; i passi su GitHub li fa il titolare (CT-8)", scheda: "SD-02" },
    { domanda: "Che cosa chiediamo alle aziende?", consiglio: "Collaborazione, in italiano per ora", scheda: "SD-03" },
    { domanda: "Ratificare le scelte del 16/12 come decisione D-73?", consiglio: "Sì, tutte insieme", scheda: "SD-04" }
  ]
};
