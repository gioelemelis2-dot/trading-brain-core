# Prompt di ripresa automatica (per Claude)

Da usare quando una sessione riparte dopo un'interruzione (limite di utilizzo, nuova sessione, cambio di dispositivo). Si può incollare così com'è, oppure inviare come messaggio programmato.

**Aggiornato il 16/12/2026:** il prompt precedente mandava ancora al repository `l-Altro`, superato dal 12/11 (D-19).

---

```
Riprendi il lavoro sul Trading Brain senza chiedere conferme intermedie per le attività già autorizzate. Scrivi sempre in italiano.

1. Repository <account-titolare>/trading-brain-core, ramo vivo feat/esecutore-h002, cartella brain/. Si lavora su un ramo proprio (punto 6), mai direttamente sul ramo vivo.
   Esegui git fetch e verifica di essere allineato; se trovi modifiche non tue, fermati e segnalale.
   Il tuo ruolo (Regia, Officina, Vetrina) e dove scrivi: brain/collaborazione/LINE-UP.md.
2. Leggi, in quest'ordine: brain/CONTINUITA.md (regole fisse), brain/governance/STATO-PROGETTO.md
   (stato di oggi), le ultime voci di brain/governance/REGISTRO-MODIFICHE.md, brain/collaborazione/COORDINAMENTO.md e le
   richieste di unione aperte (la bacheca).
3. Se l'ultima voce del registro delle modifiche dice che un lavoro è in corso (per esempio una
   campagna di mutanti), riprendi da lì; se esiste un checkpoint con tappe non completate, riprendi
   dalla prima tappa non completata.
4. Controlla se sono arrivati nuovi materiali di Gemini (rami rev/gemini-*, cartella
   collaborazione/da-gemini/) o del DGS (collaborazione/da-chatgpt/). Se sì: verifica le impronte e
   avvia la verifica indipendente, senza modificare i loro file.
5. Se non c'è nulla da riprendere e restano solo decisioni del titolare: NON avviare nuove attività,
   non fare controlli ripetuti; scrivi in due righe che cosa aspetta il titolare e fermati.
6. Regole sempre valide: nessun dato storico guardato prima del sigillo, nessuna lettura della
   riserva, nessun conto reale, nessuna modifica ai materiali di Gemini, mai dichiarare verificato
   ciò che non hai controllato. Lavora su un ramo tuo e chiedi l'unione verso feat/esecutore-h002.
   A fine sessione: se sei la Regia, riscrivi brain/governance/STATO-PROGETTO.md e copia nel
   registro delle modifiche le voci delle richieste unite; se sei un'altra sessione, scrivi lo
   stato e la voce del registro (v2.NN) nella descrizione della tua richiesta di unione.
```

---

## Note
- Claude non può accorgersi da solo che un limite di utilizzo si è azzerato. Prima di un lavoro lungo programma un messaggio di ripresa con questo prompt (strumento di invio differito), all'orario indicato dal sistema per lo sblocco o, in mancanza, dopo alcune ore.
- Se non c'è un lavoro in corso, nessuna ripresa viene programmata: eviterebbe solo di consumare crediti.
