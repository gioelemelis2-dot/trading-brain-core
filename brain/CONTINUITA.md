# Documento di continuità

**Ultimo aggiornamento:** 16/12/2026. Leggere per primo (vale anche per Gemini, insieme a `collaborazione/HANDOFF-GEMINI.md`).

Questo file contiene solo **le regole fisse** e il modo di riprendere il lavoro. **Lo stato di oggi** è in [`governance/STATO-PROGETTO.md`](governance/STATO-PROGETTO.md); la mappa del progetto nel [`README.md`](README.md).
Le sezioni di stato scritte fino al 16/12 («LEGGERE PER PRIMO», dall'11/11 all'08/12) sono conservate intatte in [`archivio/CONTINUITA-FINO-AL-20261216.md`](archivio/CONTINUITA-FINO-AL-20261216.md).

## Dove si lavora
- Repository canonico: `<account-titolare>/trading-brain-core` (D-19). Il vecchio ramo `claude/vibrant-cannon-5uunho` del repository `l-Altro` è solo storico.
- Tutto il lavoro di oggi è sul ramo **`feat/esecutore-h002`**, non ancora unito a `main` (DA-39, protezione del ramo, prima dell'unione). `main` è fermo al 13/11. Dal 16/12 ogni sessione lavora su un ramo suo e arriva al ramo vivo con una richiesta di unione approvata dal titolare ([`collaborazione/COORDINAMENTO.md`](collaborazione/COORDINAMENTO.md) §5).
- I rami `rev/gemini-*` sono le consegne di Gemini, una per giro.

## Regole fisse del titolare
1. **Sempre in italiano** (23/11), in ogni messaggio, anche brevissimo o di stato: ogni frase in inglese costa token al titolare.
2. **A ogni compito, indicare quale modello usare** (21/11), per non sprecare token:
    - Claude Code: un modello leggero (Sonnet) per i lavori meccanici (leggere log e schermate, comandi per il terminale, inoltrare testi, aggiornare documenti); il più capace (Opus) per codice in TDD, verifica delle consegne di Gemini e del DGS, statistica e decisioni di metodo. Si cambia con `/model`;
    - ChatGPT (DGS): ragionamento esteso per i messaggi di metodo e statistica; modalità veloce per domande brevi;
    - Gemini: il modello più capace per le revisioni; quello veloce solo per lavori ripetitivi già collaudati.
3. **Risposte pronte** (08/12). In fondo a ogni messaggio Claude prepara 1–3 risposte da copiare e incollare, ciascuna in un blocco a sé:
    - le risposte di sola prosecuzione («procedi con…», «mostrami…») non contengono decisioni;
    - una risposta che contiene una decisione o un'approvazione è segnata **[DECISIONE]** e dice in chiaro che cosa si approva; non è mai la prima né l'unica;
    - mai risposte che autorizzino conti reali, l'apertura della riserva, credenziali in chat o azioni vietate dai vincoli;
    - il titolare può incollarle così come sono, modificarle o aggiungere domande e approvazioni.
4. **Nome del titolare** (D-58): nei file si scrive «il titolare», `~` per i percorsi locali, `<account-titolare>` per l'account GitHub.

## Vincoli che non cambiano
- **Denaro reale escluso** senza autorizzazione esplicita del titolare (D-14). Guardian solo consultivo fuori dalla demo (G0; per la demo vale D-66).
- **Nessuno analizza i dati storici prima che le ipotesi siano scritte e sigillate** (`collaborazione/LOCK.md`). TradingView: si guarda solo dal 15/11/2023; vietato lo Strategy Tester per provare idee.
- **La riserva di verifica non si legge** senza il percorso completo e l'autorizzazione (D-38, D-55, D-65).
- **Nessun codice di esecuzione in demo** prima della fine dei giri D-56 e della prima strategia (D-66, D-70).
- Lingua e rigore: mai segnare una fonte come V senza averla letta; mai una padronanza senza cancello superato dichiarato dal titolare; mai dati simulati presentati come reali.
- Gemini scrive solo in `collaborazione/da-gemini/` e nei suoi rami; Claude non modifica mai i materiali di Gemini (D-11).
- **Ciclo di ogni modifica al codice:** test rossi, codice, suite verdi su 3.13 e 3.9, mutanti, ricevuta con log e impronte, registri, revisione di Gemini e del DGS, unione solo con l'autorizzazione del titolare.

## Come si tengono i documenti (STANDARD §11)
- `governance/STATO-PROGETTO.md` si **riscrive per intero** a fine sessione, al massimo una pagina, **dalla Regia**; le altre sessioni scrivono il loro stato nella richiesta di unione. Qui non si aggiungono sezioni di stato.
- Ogni modifica va nel [registro delle modifiche](governance/REGISTRO-MODIFICHE.md) con la sua versione: la voce si scrive nella richiesta di unione e la Regia la copia nel registro dopo l'unione ([`collaborazione/COORDINAMENTO.md`](collaborazione/COORDINAMENTO.md) §6).
- Chi fa che cosa e dove scrive: [`collaborazione/LINE-UP.md`](collaborazione/LINE-UP.md).
- Un documento superato si elenca in [`ARCHIVIO.md`](ARCHIVIO.md) con «superato da».

## Ripresa dopo interruzioni
Prompt pronto in [`PROMPT-RIPRESA.md`](PROMPT-RIPRESA.md). Prima di un lavoro lungo, Claude programma un messaggio di ripresa con quel prompt; senza lavoro in corso non programma nulla.

## Correzioni note ancora da applicare (dopo il via libera)
- Contestazione, punto C-04: il rimando "(§3, C-05)" va corretto in "(§3, C-06)".
- Registri: seconda revisione e stato dello Studio 01 nel `REGISTRO-CONOSCENZE.md`; Q-01…Q-07 in `DOMANDE-APERTE.md`; conteggio della bibliografia (audit I-02, I-03, I-06).
