# Banco di prova della preparazione assistita · 04/12/2026 · PROPOSTA di Claude

**Domanda.** La preparazione assistita delle schede (doppia lettura, casi d'oro, elenco delle scelte non prese dalla fonte) conviene rispetto a quella manuale? Si misura **prima** di avere una strategia, senza aprire la riserva. Nasce dall'idea di ChatGPT delle due schede inventate, allargata perché due schede sono una prova di fumo, non una misura.

## Il banco

- **10 fonti inventate**, scritte come le scriverebbe un trader: testo, regole a parole, un esempio.
  - **7 con un'ambiguità** che cambia almeno un'operazione, una per tipo: soglia toccata o chiusa, orario e fuso, stop e target nello stesso minuto, lato BID o ASK, giorno di mezza seduta, costo incluso o escluso, regola d'uscita a fine sessione.
  - **3 senza ambiguità**, di controllo: servono a contare i falsi allarmi.
- **Chi scrive le fonti non partecipa alla preparazione** e consegna in busta chiusa (file con impronta pubblicata prima) l'elenco delle ambiguità inserite.
- **Chi prepara non sa** quali fonti contengono ambiguità.

## Che cosa si misura (scritto prima)

| Misura | Definizione |
|---|---|
| Ambiguità trovate | su 7 inserite, quante segnalate con un esempio che produce azioni diverse |
| Falsi allarmi | segnalazioni sulle 3 fonti pulite, e segnalazioni senza un esempio che cambi un'azione |
| Scelte silenziose | scelte interpretative non prese dalla fonte e non elencate |
| Errori che cambiano un'operazione | confronto con la «verità» della busta su un banco di giornate inventate |
| Minuti del titolare | tempo per rispondere alle domande e controllare l'elenco |

**Criteri di successo della preparazione assistita** (fissati dal titolare il 04/12, D-68, prima della prova):
- almeno 6 ambiguità su 7 trovate;
- al massimo 1 falso allarme sulle fonti pulite;
- 0 scelte silenziose;
- 0 errori che cambiano un'operazione;
- meno di 30 minuti del titolare in tutto.

**Confronto:** la stessa prova con la preparazione manuale (un solo lettore, senza banco di giornate), per sapere quanto guadagna l'assistenza.

## Quando

Prima della fase 3 (prima strategia), dopo l'approvazione delle aggiunte al modello H-003. Il primo strumento serve già adesso: il confronto automatico di due letture su giornate inventate (`laboratorio/studi/doppia_lettura.py`, in costruzione).
