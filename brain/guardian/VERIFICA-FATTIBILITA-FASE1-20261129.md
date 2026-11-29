# Guardian in sola lettura sulla demo D2 · verifica di compatibilità (fase 1 di DGS-24) · 29/11/2026

**Mandato del titolare:** verificare solo la fattibilità, sulla stessa demo FP Markets della D2. L'autorizzazione copre la verifica di compatibilità e nient'altro: niente costruzione del pannello, niente installazioni, nessuna credenziale.

## 1. Che app è sul Mac: [DEDOTTO con forza dalle schermate; manca la conferma da un comando]

Indizi dalle foto del 27/11, tutti tipici dell'**app per iPhone/iPad** di MetaQuotes eseguita su un Mac con processore Apple, e assenti nella versione desktop:

| Indizio | Dove |
|---|---|
| Barra delle icone verticale a sinistra; schede in basso «Trade · Storico · Mailbox · News · Journal · Impostazioni» | tutte le foto |
| Biglietto con i pulsanti «−0,1 −0,01 · +0,01 +0,1» e «Sell by Market / Buy by Market» | foto del biglietto |
| Quotazioni con l'interruttore «Semplice / Avanzato»; finestra «Ti piace MetaTrader 4? No / Sì» | foto delle 17:33 |
| Barra dei menu del Mac con solo «MetaTrader 4 · Modifica · Vista · Finestra · Aiuto». La versione desktop (Wine) ha i suoi menu «File, Visualizza, Inserisci, Grafici, Strumenti, Finestra, Aiuto», il Navigatore e il Terminale | foto delle 17:33 |
| Nell'elenco dei conti, il conto predefinito «MetaTrader 4 iOS Demo» (MetaQuotes-Demo) | foto dei conti |

**Conseguenza:**
- [FATTO · forum MQL5 e recensioni App Store, datati] l'app mobile non ospita indicatori personalizzati né EA;
- [FATTO · MetaQuotes] gli indicatori e la cartella dei file MQL4 esistono nella versione desktop.

**Il pannello della fase 1 non può girare nell'app attuale.** Servirebbe la versione desktop di MetaQuotes per Mac, che installa Wine; i suoi dati stanno in `~/Library/Application Support/net.metaquotes.wine.metatrader4`.

**Conferma con due comandi di sola lettura** (Terminale, una cartella qualunque ma non `tb-riconta`):
- `ls "/Applications/MetaTrader 4.app"`: se compaiono **`Wrapper`** e **`WrappedBundle`** è l'app per iPad; se compare `Contents` è un'app per Mac.
- `ls ~/Library/Application\ Support | grep -i metaquotes`: se non stampa niente, la versione desktop con Wine non è installata.

**Aggiornamento del 29/11, dal Terminale del titolare** (foto): `ls ~/Library/Application Support | grep -i metaquotes` → **`net.metaquotes.wine.metatrader4`**.

[FATTO] **La versione desktop MetaQuotes con Wine è stata installata sul Mac**: la sua cartella dati esiste. Le schermate però mostrano l'interfaccia iPad.

[DEDOTTO] Sul Mac ci sono probabilmente due MetaTrader 4, e la demo è stata usata con quella per iPad. Il primo comando del §1 non è ancora stato eseguito.

Prossimi controlli, di sola lettura:
- `ls -d /Applications/*etaTrader* /Applications/*MT4*`
- `ls "/Applications/MetaTrader 4.app"`

**Conseguenza per la fattibilità:** se la versione desktop si apre, il pannello diventa **tecnicamente possibile** sullo stesso Mac, previo login investor alla stessa demo. Resta da verificare che la versione desktop parta, che sia firmata MetaQuotes, e che il login investor a FirstPrudentialMarketsCY-Demo mostri ticket, stop e margine.

**Secondo aggiornamento del 29/11** (foto del Terminale):

`ls -d /Applications/*etaTrader* /Applications/*MT4*` → `FP Markets MT4.app`, `MetaTrader 4.app`, `MetaTrader 4 2.app`, `MetaTrader 5.app`.

`ls "/Applications/MetaTrader 4.app"` → **`Contents`**:
- [FATTO] è un'app per Mac, non l'involucro di un'app iPad;
- [DEDOTTO] con la cartella Wine presente è la versione desktop MetaQuotes; conferma attesa dalla firma (`codesign`).

`MetaTrader 4 2.app` è una seconda copia; [DEDOTTO] probabilmente è quella con l'interfaccia iPad usata per la D2. Da verificare.

`FP Markets MT4.app`, l'app non firmata che macOS segnalava come «danneggiata», **è ancora in Applicazioni**. Raccomandazione al titolare: non aprirla.

Prossimi controlli, di sola lettura: `ls "/Applications/MetaTrader 4 2.app"` e `codesign -dv` sulle due MT4.

**Terzo aggiornamento del 29/11: identità delle app chiusa** (foto del Terminale):

| App | Contenuto | Firma (`codesign`) | Esito |
|---|---|---|---|
| `MetaTrader 4.app` | `Contents` | `net.metaquotes.wine.MetaTrader4`; Developer ID Application: **MetaQuotes Software Corp. (4LK8F7J843)**; Developer ID Certification Authority; Apple Root CA | [FATTO] **MT4 desktop ufficiale MetaQuotes, con Wine** |
| `MetaTrader 4 2.app` | `WrappedBundle`, `Wrapper` | `net.metaquotes.MetaTrader4Terminal`; Apple iPhone OS Application Signing; team 4LK8F7J843 | [FATTO] **app iPad ufficiale MetaQuotes**; [DEDOTTO] è quella usata per la D2 |

**Conclusione sul punto 1 del mandato:**
- la D2 è stata fatta con la versione iPad;
- sullo stesso Mac c'è anche la **versione desktop firmata MetaQuotes**, l'unica in cui un indicatore MQL4 può girare;
- il pannello è quindi **tecnicamente possibile** su questo Mac, se la versione desktop si avvia e il login investor alla stessa demo mostra ticket, stop e margine.

**Quarto aggiornamento del 29/11: la versione desktop si avvia** (foto delle 23:30 ora del Mac):
- [FATTO] Si apre la finestra Windows di MT4 in Wine: menu File, Visualizza, Inserisci, Grafici, Strumenti, Finestra, Aiuto; la barra del Mac indica «terminal».
- [FATTO] Il Navigatore contiene **Indicatori, Consiglieri esperti e Programmi**: qui gli indicatori MQL4 possono girare, ed è il prerequisito tecnico del pannello.
- La barra di stato dice «Connessione asse…» (probabilmente «assente»); le quotazioni sono vecchie. Nessun conto collegato.
- Era aperta la finestra di login con il server predefinito MetaQuotes-Demo e «Salva informazioni conto» spuntato. Indicazione al titolare: «Annulla», nessun accesso in questa verifica.

**Per una prova successiva, da autorizzare a parte:**
- login **investor** al server FirstPrudentialMarketsCY-Demo (il nome del server va scritto nel campo «Server», perché la versione MetaQuotes conosce solo il suo);
- **senza** salvare la password principale;
- osservare se compaiono ticket, S/L e margine.

## 2. Che cosa si legge con l'accesso investor

| Grandezza | Stato | Fonte |
|---|---|---|
| Accesso investor = sola lettura, nessuna operazione di trading | [FATTO] | [MetaTrader 4 Help · Server](https://www.metatrader4.com/en/trading-platform/help/setup/setup_server) |
| Stato del conto (saldo, equity, **margine usato**), quotazioni BID/ASK, grafici | [FATTO] l'aiuto MetaQuotes parla di «stato del conto» e di analisi dei prezzi; il margine è nello stato del conto | come sopra; DGS-24 (`AccountMargin`) |
| **Posizioni aperte con lo stop** visibili in modalità investor | [DEDOTTO, forte] i forum lo danno per scontato, perché chi ha la password investor può copiare le operazioni. Non ho trovato una frase ufficiale esplicita | forum MQL5 |
| La password investor esiste per questa demo | [NON VERIFICATO] spesso è nell'email d'apertura; si può anche impostare dal desktop (Strumenti → Opzioni → Server → Cambia), con la password principale | forum MQL5 |
| Sessione investor sul desktop **mentre** il titolare opera con l'app iPad sullo stesso conto | [NON VERIFICATO] |  |
| Un indicatore MQL4 senza trading, che scrive un file letto da G0 | [FATTO · MetaQuotes, citato da DGS-24] solo sul desktop. Il percorso dentro Wine e la latenza sono [NON VERIFICATI] | DGS-24 |
| Commissione | discordante nella D2 (0,00 osservato) e tipo di conto ignoto: il pannello potrebbe solo mostrarla «non confermata» | D2, S1 |

## 3. Che cosa serve dal titolare, senza credenziali

1. L'output dei **due comandi** del §1 (foto del Terminale).
2. Nell'**email di FP Markets** della demo: **c'è o non c'è** una voce «Investor password»? Basta sì o no; la password non va mandata.
3. Nella stessa email o nell'area clienti: il conto demo è **Raw o Standard**? Serve anche alla D2.

## 4. Vale la pena costruire il pannello? Giudizio di Claude

**Oggi no.** Si fa prima solo la verifica di compatibilità, perché:
- con l'app attuale il pannello **non è tecnicamente possibile**: servirebbe la versione desktop, cioè un'altra installazione con Wine, che va autorizzata a parte e di cui va controllata la firma;
- la D2 non è finita: manca O1, la commissione è discordante e il tipo di conto non è noto. Un pannello che mostra numeri non ancora riconciliati aiuterebbe poco;
- **l'obiezione di DGS-24 regge con D-61** (2 ore a settimana). Se mentre lavori non sei davanti al Mac, un pannello sul Mac non ti aiuta proprio quando servirebbe. Il bisogno vero potrebbe essere uno stop protetto dal server, che è un'altra cosa (fase 3, con le sue condizioni).

**Quando varrebbe la pena:**
1. la D2 è chiusa, con O1 e il tipo di conto;
2. la versione desktop si installa, firmata MetaQuotes, ed entra in investor sulla stessa demo vedendo ticket, stop e margine;
3. sai indicare **una decisione concreta** che quel dato in tempo reale ti farebbe prendere in demo.

Senza il terzo punto, fermarsi alla D2 è un esito utile.

Fonti consultate il 29/11:
- [MetaTrader 4 Help · Server](https://www.metatrader4.com/en/trading-platform/help/setup/setup_server)
- [MetaTrader 4 Help · Install on Mac](https://www.metatrader4.com/en/trading-platform/help/userguide/install_mac)
- [MetaTrader 4 Help · Navigator](https://www.metatrader4.com/en/trading-platform/help/overview/navigator)
- [MetaTrader 4 App · App Store (iPad)](https://apps.apple.com/gb/app/metatrader-4/id496212596?platform=ipad)
- [MQL5 forum · indicatori personalizzati su iPad](https://www.mql5.com/en/forum/155361)
- [MQL5 forum · investor password](https://www.mql5.com/en/forum/314304)
- [MQL5 forum · Investor Mode](https://www.mql5.com/en/forum/120375)
