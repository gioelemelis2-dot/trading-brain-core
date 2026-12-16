/* La sala macchine: bacheca e decisioni in attesa. La Regia la aggiorna a fine sessione,
   con data e commit. È una fotografia: la verità viva è nelle richieste di unione su GitHub. */
window.SALA = {
  aggiornata: "16/12/2026, 10:30 (ora italiana)", commit: "bb79428 (ramo vetrina/identita), ramo vivo 1091510",
  bacheca: [
    { chi: "Regia", corsia: "Ingresso e governo", cosa: "Line-up, regole di coordinamento, schede di decisione", stato: "in bozza", rif: "richiesta 4" },
    { chi: "Regia", corsia: "Vetrina", cosa: "Identità visiva, tavola dell'ecosistema, cammino di un'idea, sala macchine", stato: "in bozza", rif: "richiesta 5" },
    { chi: "Officina", corsia: "Macchina", cosa: "Campagna dei sabotaggi controllati sul nuovo candidato", stato: "in corso", rif: "compito CT-11; registro, voce v2.77" },
    { chi: "Titolare", corsia: "Ingresso", cosa: "Unire le richieste 3, 1 e 2, in quest'ordine", stato: "da fare", rif: "richieste 3, 1, 2" }
  ],
  arretrato: [
    { codice: "CT-6", cosa: "Rileggere la legenda delle sigle e segnalare quelle oscure", corsia: "Governo", per: "chiunque, anche appena arrivato", dim: "piccolo" },
    { codice: "CT-7", cosa: "Due idee di strategia scritte, con il perché economico", corsia: "Ricerca", per: "Collaboratore A (finanza)", dim: "medio" },
    { codice: "CT-8", cosa: "Proteggere rami ed etichette prima dell'ingresso dei collaboratori", corsia: "Ingresso", per: "il titolare (servono i suoi permessi)", dim: "piccolo" },
    { codice: "CT-9", cosa: "Lettura di credibilità finanziaria della vetrina", corsia: "Vetrina", per: "Collaboratore A (finanza)", dim: "medio" },
    { codice: "CT-10", cosa: "Secondo giro di verifica di Gemini sul nuovo candidato", corsia: "Revisioni", per: "Gemini, su messaggio del titolare", dim: "grande" }
  ],
  decisioni: [
    { domanda: "Il repository resta pubblico?", consiglio: "Sì, con le protezioni dei rami subito: sono gratuite solo sui repository pubblici", scheda: "SD-02" },
    { domanda: "Che cosa chiediamo alle aziende?", consiglio: "Collaborazione, in italiano per ora", scheda: "SD-03" },
    { domanda: "Ratificare le scelte del 16/12 come decisione D-73?", consiglio: "Sì, tutte insieme", scheda: "SD-04" }
  ]
};
