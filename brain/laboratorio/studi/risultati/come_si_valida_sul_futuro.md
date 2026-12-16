# Come si valida una strategia sui dati del futuro · 16/12/2026 · ANALISI di Claude

**Domanda del titolare (16/12/2026, testo integrale):** «non ho capito come lavorerai sui dati del futuro e come fai a validare una strategia su quei dati. inoltre hai già preso in conisderazione tutti gli strumenti psicometrici che ci faciliteranno il lavoro e ci faranno risparmiare tempo?»

**Che cosa non è.** Non è una decisione. Le regole della prova sul futuro si fissano per iscritto prima della prima prova confermativa (D-69, punto 2). Il tabellone del §1 è un esempio: σ = 1 R, 8 mercati effettivi, approssimazione normale. Quello vero userà la σ misurata e il bootstrap di D-31. Nessun dato di mercato usato (D-29, D-33).

**Lettura di «psicometrici».** La parola compare qui per la prima volta: zero occorrenze nel repository e nei messaggi precedenti. La leggo in due modi e rispondo a entrambi nel §5:
- strumenti statistici che misurano e decidono;
- strumenti che misurano il giudizio umano: calibrazione, distorsioni, decisioni.

## Il percorso, passo per passo

1. **Sigillo.** Prima che esistano i dati, la scheda fissa per iscritto, in un commit con impronta e data:
   - regole della strategia e mercati;
   - rischio per trade;
   - date e soglie delle letture.

   Dopo il sigillo non si tocca nulla. Una modifica fa ripartire la prova da zero.
2. **Ogni giorno, in automatico** (piano, fase 4):
   - scarico e controllo d'integrità dei dati nuovi;
   - simulazione di tutte le strategie attive;
   - registro delle previsioni a sola aggiunta;
   - rapporto del giorno.

   Il titolare non fa nulla (D-46).
3. **Ogni 3 mesi, lettura programmata:** media in R dei trade accumulati contro il tabellone del §1. Tre esiti possibili:
   - promossa;
   - fermata, perché non può più arrivare alla promozione;
   - si continua.
4. **A 24 mesi, verdetto:**
   - promossa;
   - bocciata, se il limite alto è sotto +0,10 R;
   - inconclusiva.
5. **Dopo la promozione, demo automatica** (D-66). Misura esecuzione e costi, separati dall'evidenza del vantaggio (D-69, punto 3). Il denaro reale resta escluso (D-14) ed è una decisione separata.

**Perché è una validazione:**
- i dati non esistevano quando la strategia è stata sigillata, quindi non si può averla adattata a quei dati;
- la soglia di D-31 è +0,20 R, non zero;
- le soglie fissate prima tengono al 2,5% circa la probabilità di promuovere per caso una strategia che non supera il confine (§2 e v2.79).

## Risultati [CALCOLATO]

### 1. Tabellone delle letture (esempio: S24, 8 mercati effettivi, 151,2 trade al mese, σ = 1 R)

| Mese | Trade | Promossa se la media supera | Fermata se la media è sotto |
|---|---|---|---|
| 3 | 454 | +0,475 R | nessun fermo |
| 6 | 907 | +0,338 R | +0,114 R |
| 9 | 1.361 | +0,292 R | +0,164 R |
| 12 | 1.814 | +0,269 R | +0,189 R |
| 15 | 2.268 | +0,255 R | +0,204 R |
| 18 | 2.722 | +0,246 R | +0,215 R |
| 21 | 3.175 | +0,239 R | +0,224 R |
| 24 | 3.629 | +0,234 R | bocciata sotto +0,067 R; fra le due soglie, inconclusiva |

Le soglie scendono perché, con più trade, il rumore della media cala. Prova a mano, mese 12: 0,20 + 2,0734 × √(8/4) / √1814 = 0,20 + 0,0688 = 0,2688 R.

Con questo tabellone (v2.79), a +0,25 R la strategia è promossa nell'83,79% dei casi e la prova dura in media 17,50 mesi. Senza vantaggio si ferma a 6 mesi. Le promozioni false al confine sono il 2,44%.

### 2. Decidere spesso con la soglia di una lettura sola (z > 1,96), strategia al confine +0,20 R, 24 mesi

| Quando si decide | Simulazione, seme 20261216 | Simulazione, seme 777 | Calcolo esatto, griglia 0,05 |
|---|---|---|---|
| una volta, alla fine | 2,41% | 2,55% | 2,50% (formula chiusa 2,50%) |
| ogni 3 mesi | 8,70% | 8,69% | 8,83% |
| ogni mese | 12,97% | 13,04% | 13,19% |
| ogni settimana | 18,62% | 18,95% | 19,06% |
| ogni giorno | 25,22% | 25,48% | 25,42% |

Le simulazioni usano 40.000 percorsi ciascuna (errore circa 0,2 punti). Il calcolo esatto non usa numeri casuali: ricorsione su griglia di Armitage, McPherson e Rowe (1969). Il passo 0,1 e il passo 0,05 differiscono al più di 0,033 punti.

Il tabellone del §1 riporta l'errore al 2,4–2,6% con letture ogni 3 mesi (§3, riga +0,20 R).

### 3. Intervallo valido in ogni momento («e-value»), guardato ogni giorno, contro il tabellone ogni 3 mesi (senza futilità)

| Media vera | Ogni giorno, valido sempre | Ogni 3 mesi, O'Brien-Fleming |
|---|---|---|
| +0,20 R (falsa) | 0,80% / 0,86% | 2,40% / 2,56% |
| +0,25 R | 61,59% / 61,58%, mese medio 13,6 / 13,5 | 84,24% / 84,21%, mese medio 16,7 |
| +0,30 R | 99,94%, mese medio 6,8 | 100%, mese medio 10,1 |

Le coppie di cifre vengono dai due semi. Il «mese medio» è il mese della promozione, fra le strategie promosse.

Come è costruito l'intervallo:
- miscela normale di Robbins, due code al 5%, σ nota;
- tarata sui 3.629 trade finali, dove equivale a z = 3,035 contro 2,0734;
- per tornare alla stessa potenza servono circa 1,77 volte i trade (stima con la sola soglia finale).

### 4. Confronto con la proposta d5 di Claude in chat (09/12, `collaborazione/da-claude-chat/CLAUDE-CHAT-20261209-ACCELERARE.md`)

d5 stimava «in media 10–30% di dati in meno quando il vantaggio è grande, nessun guadagno vicino alla soglia». Esito: **REGGE IN PARTE.**
- **Vantaggio grande:** a +0,30 R la promozione arriva il 33% prima (6,8 mesi contro 10,1).
- **Vicino alla soglia:** a +0,25 R non è «nessun guadagno» ma una perdita: la potenza cala di 22,6 punti (84,2% contro 61,6%).
- **Non misurato qui:** la somma delle prove fra mercati, l'altro vantaggio citato da d5.

## 5. Strumenti: che cosa c'è già e che cosa manca

### Già nel progetto

- **Metro di D-31:** bootstrap a blocchi (`laboratorio/verdetto/verdetto_d31.py`).
- **Sigillo, congelamento e assegnazione cieca.**
- **Disegno della prova:** potenza, futilità e durata (`laboratorio/prova_futuro/disegno.py`).
- **Letture con O'Brien-Fleming:** `laboratorio/prova_futuro/sei_mesi.py` e v2.79.
- **Sharpe deflazionato (DSR) di Bailey e López de Prado,** con il numero di prove preso dal registro delle prove:
  - codice in `laboratorio/backtester/dsr.py`;
  - usato fra i criteri della verifica in `laboratorio/esecuzione/criteri.py` (riga 137);
  - vettori di prova indipendenti di Gemini in G-20261113-02.
- **Spesa dell'errore:** D-38 e la quota α/m di DGS-32.
- **Panieri e variabili di controllo:** `laboratorio/prova_futuro/leve_tempo.py`.
- **Mutanti e taratura.**
- **Journal del Guardian** (D-16, D-20, D-23; `guardian/journal/journal.py`). Registri a sola aggiunta con catena di hash, fra cui:
  - previsioni probabilistiche del titolare, di Claude e di Gemini, con Brier score per autore (`brier()`, riga 505): calibrazione del giudizio;
  - decisioni, cioè raccomandazione del G0, decisione dell'utente, eventuale deroga e motivo: diario delle decisioni;
  - stato: sonno e stato emotivo, facoltativo, dato personale sensibile.

  Sono gli strumenti psicometrici veri e propri, e ci sono già.

### Proposti da Claude in chat il 09/12 e mai valutati con un conto

- **d4, la parte nuova:** controllo delle false scoperte lungo il flusso (alpha-investing, LORD) e Holm. Lo Sharpe «sgonfiato» di d4 c'è già (sopra).
- **d5:** e-value. Misurato qui, §3–4.
- **d6:** media delle varianti e stime «ristrette» fra mercati.
- **g1:** analisi cieca. Durante la prova il guadagno resta nascosto; si vedono solo costi, esecuzioni ed errori.

Il criterio a due livelli (d1) e il caveau a 1 bit (d3) sono proposte in attesa di decisione dal 09/12 (v2.62).

### Assenti dal progetto

Prima di questa nota, nessuna occorrenza nel repository per:
- pre-mortem;
- stima «cattura-ricattura» dei difetti residui dopo le revisioni (Lincoln-Petersen). Il registro dei difetti ha già la colonna «Trovato da», ma serve che due revisori esaminino lo stesso oggetto senza vedersi.

## Proposta di Claude (da decidere dal titolare)

1. **Regola principale:** letture ogni 3 mesi con il tabellone, non l'intervallo valido ogni giorno, che costa 22,6 punti di potenza a +0,25 R.
2. **Analisi cieca (g1) nelle regole della prova sul futuro.** Guardare senza decidere non altera la statistica; il danno nasce quando dopo lo sguardo si promuove prima, si ferma o si ritocca. Il cieco toglie la tentazione e non costa nulla.
3. **Usare subito il registro delle previsioni del journal:** prima di ogni sigillo, titolare, Claude e Gemini scrivono la probabilità che la strategia passi.
4. **Cattura-ricattura nel prossimo giro di revisione,** per decidere con un numero quando i giri bastano.
5. **La parte nuova di d4 e d6 sul banco di taratura** prima di decidere.

## Limiti

- σ = 1 R nota, trade indipendenti e normali, 151,2 trade al mese costanti.
- L'intervallo valido sempre è quello per σ nota. Con σ stimata e code grasse servirebbe una versione più larga, quindi costerebbe di più.
- Il tabellone è un esempio. Le soglie vere dipendono da σ, dal numero di mercati effettivi e dalla quota d'errore decisa (D-69, punto 2).
- Nel §3 nessuno dei due disegni ha il fermo per futilità. Con la futilità, S24 dà 83,79% (v2.79).

## Script e uscite

Impronte SHA-256 dei file come sono girati (copie integrali qui sotto):

- `come_si_valida.py`: `524062ef45b535674bee8a9645d7983f1c96f94c28ecfac2d28192ad76a036ab`
- `csv_313.txt`: `59df200ac650ca12484b959779923801e58ab6d021dbd795fffe2d9a76c17254`
- `csv_313_seme777.txt`: `b041ad39bf99bd6d92ef525fe716ee869f2faf6aebeecb7b5a177785afc57aad`
- `verifica_sbirciate.py`: `b3150ad43184e49fc72abaed9febbd3bbc1e19d9981cb0182a0ede3ac9d75fc9`
- `vs_313.txt`: `23f035f746079087cb8e73268590806d61989238d7ce4d576dbbdd4ddf924286`

Comandi, dalla cartella degli script:
- `python3 -I -B come_si_valida.py 40000`: uscita identica su 3.13.18 e 3.9.25;
- `python3 -I -B come_si_valida.py 40000 777`: replica con un altro seme, su 3.13.18;
- `python3 -I -B verifica_sbirciate.py`: uscita identica su 3.13.18 e 3.9.25.

### come_si_valida.py

```python
"""Come si valida sul futuro: tabellone delle letture, danno del guardare ogni giorno, intervalli validi in ogni momento.
16/12/2026 · ANALISI di Claude. Solo aritmetica e simulazione con seme fisso, nessun dato di mercato. sigma = 1 R,
trade indipendenti, approssimazione normale. Esempio: 8 mercati effettivi, 151,2 trade al mese, 21 sedute al mese.
Uso: python3 -I -B come_si_valida.py <percorsi> [seme, di norma 20261216]"""
import math
import random
import sys
from statistics import NormalDist

N = NormalDist()
CONFINE, BOCC, RIF = 0.20, 0.10, 0.25
Z975, Z10 = N.inv_cdf(0.975), N.inv_cdf(0.10)
C_OBF, K = 2.0734, 8                     # tarato in prova_futuro_due_anni.py (2.000.000 di percorsi)
R_MESE, SEDUTE_MESE, MESI = 151.2, 21, 24
PERCORSI = int(sys.argv[1])
SEME = int(sys.argv[2]) if len(sys.argv) > 2 else 20261216

print("=== 1 · Tabellone delle letture (S24, 8 mercati effettivi, esempio con sigma = 1 R) ===")
n = [round(R_MESE * 3 * k) for k in range(1, K + 1)]
nK = n[-1]
soglia_fin = CONFINE + C_OBF / math.sqrt(nK)
for k in range(1, K + 1):
    promo = CONFINE + C_OBF * math.sqrt(K / k) / math.sqrt(n[k - 1])
    if 2 <= k < K:
        resto = nK - n[k - 1]
        fut = f"ferma se la media e' sotto {(nK * soglia_fin - resto * RIF + Z10 * math.sqrt(resto)) / n[k - 1]:+.3f} R"
    elif k == K:
        fut = f"bocciata se la media e' sotto {BOCC - Z975 / math.sqrt(nK):+.3f} R, altrimenti inconclusiva"
    else:
        fut = "nessun fermo"
    print(f"mese {3 * k:2d}: {n[k - 1]:4d} trade | promossa se la media supera {promo:+.3f} R | {fut}")

print("\n=== 2 · Guardare spesso con la soglia normale (z > 1,96): strategia al confine +0,20 R, 24 mesi ===")
giorni = MESI * SEDUTE_MESE
rng = random.Random(SEME)
letture = {"una volta, alla fine": {giorni}, "ogni 3 mesi": set(range(63, giorni + 1, 63)),
           "ogni mese": set(range(21, giorni + 1, 21)), "ogni settimana": set(range(5, giorni + 1, 5)) | {giorni},
           "ogni giorno": set(range(1, giorni + 1))}
passate = {k: 0 for k in letture}
for _ in range(PERCORSI):
    w, visto = 0.0, {k: False for k in letture}
    for d in range(1, giorni + 1):
        w += rng.gauss(0.0, 1.0)
        z = w / math.sqrt(d)
        if z > Z975:
            for nome, gg in letture.items():
                if not visto[nome] and d in gg:
                    visto[nome] = True
    for nome in letture:
        passate[nome] += visto[nome]
for nome in letture:
    print(f"{nome:22s}: promossa per errore {passate[nome] / PERCORSI:6.2%}")

print("\n=== 3 · Intervallo valido in ogni momento (miscela normale, due code al 5%) contro letture ogni 3 mesi ===")
ALFA_CS = 0.05
def b(nn, a2):
    return math.sqrt((1 + a2 * nn) / a2 * (2 * math.log(1 / ALFA_CS) + math.log(1 + a2 * nn)))
migliore = min((b(nK, c / nK) / math.sqrt(nK), c) for c in [x / 10 for x in range(5, 400)])
a2 = migliore[1] / nK
print(f"miscela tarata sui {nK} trade finali: z equivalente alla fine {migliore[0]:.3f} (letture ogni 3 mesi: {C_OBF})")
print(f"trade in piu' per la stessa potenza dell'80% alla fine: x{((migliore[0] + N.inv_cdf(0.8)) / (C_OBF + N.inv_cdf(0.8))) ** 2:.2f}")
tpg = R_MESE / SEDUTE_MESE
nd = [round(tpg * d) for d in range(1, giorni + 1)]
for mu in (0.20, 0.25, 0.30):
    cs_si, cs_t, ob_si, ob_t = 0, 0.0, 0, 0.0
    for _ in range(PERCORSI):
        s, prima, cs_fatto, ob_fatto = 0.0, 0, False, False
        for d in range(1, giorni + 1):
            dn = nd[d - 1] - prima
            if dn > 0:
                s += rng.gauss(dn * mu, math.sqrt(dn))
            prima = nd[d - 1]
            if prima == 0:
                continue
            m = s / prima
            if not cs_fatto and m - b(prima, a2) / prima > CONFINE:
                cs_fatto, cs_si, cs_t = True, cs_si + 1, cs_t + d / SEDUTE_MESE
            if not ob_fatto and d % 63 == 0:
                k = d // 63
                if (m - CONFINE) * math.sqrt(prima) > C_OBF * math.sqrt(K / k):
                    ob_fatto, ob_si, ob_t = True, ob_si + 1, ob_t + d / SEDUTE_MESE
            if cs_fatto and ob_fatto:
                break
    print(f"media {mu:+.2f}: ogni giorno con l'intervallo valido sempre: promossa {cs_si / PERCORSI:6.2%}"
          f" (mese medio {cs_t / max(cs_si, 1):5.2f}) | ogni 3 mesi, O'Brien-Fleming: promossa {ob_si / PERCORSI:6.2%}"
          f" (mese medio {ob_t / max(ob_si, 1):5.2f}) · entrambi senza fermo per futilita'")
```

### come_si_valida_out.txt (seme 20261216)

```text
=== 1 · Tabellone delle letture (S24, 8 mercati effettivi, esempio con sigma = 1 R) ===
mese  3:  454 trade | promossa se la media supera +0.475 R | nessun fermo
mese  6:  907 trade | promossa se la media supera +0.338 R | ferma se la media e' sotto +0.114 R
mese  9: 1361 trade | promossa se la media supera +0.292 R | ferma se la media e' sotto +0.164 R
mese 12: 1814 trade | promossa se la media supera +0.269 R | ferma se la media e' sotto +0.189 R
mese 15: 2268 trade | promossa se la media supera +0.255 R | ferma se la media e' sotto +0.204 R
mese 18: 2722 trade | promossa se la media supera +0.246 R | ferma se la media e' sotto +0.215 R
mese 21: 3175 trade | promossa se la media supera +0.239 R | ferma se la media e' sotto +0.224 R
mese 24: 3629 trade | promossa se la media supera +0.234 R | bocciata se la media e' sotto +0.067 R, altrimenti inconclusiva

=== 2 · Guardare spesso con la soglia normale (z > 1,96): strategia al confine +0,20 R, 24 mesi ===
una volta, alla fine  : promossa per errore  2.41%
ogni 3 mesi           : promossa per errore  8.70%
ogni mese             : promossa per errore 12.97%
ogni settimana        : promossa per errore 18.62%
ogni giorno           : promossa per errore 25.22%

=== 3 · Intervallo valido in ogni momento (miscela normale, due code al 5%) contro letture ogni 3 mesi ===
miscela tarata sui 3629 trade finali: z equivalente alla fine 3.035 (letture ogni 3 mesi: 2.0734)
trade in piu' per la stessa potenza dell'80% alla fine: x1.77
media +0.20: ogni giorno con l'intervallo valido sempre: promossa  0.80% (mese medio 11.28) | ogni 3 mesi, O'Brien-Fleming: promossa  2.40% (mese medio 20.03) · entrambi senza fermo per futilita'
media +0.25: ogni giorno con l'intervallo valido sempre: promossa 61.59% (mese medio 13.56) | ogni 3 mesi, O'Brien-Fleming: promossa 84.24% (mese medio 16.72) · entrambi senza fermo per futilita'
media +0.30: ogni giorno con l'intervallo valido sempre: promossa 99.94% (mese medio  6.77) | ogni 3 mesi, O'Brien-Fleming: promossa 100.00% (mese medio 10.06) · entrambi senza fermo per futilita'
```

### come_si_valida_out_seme777.txt

```text
=== 1 · Tabellone delle letture (S24, 8 mercati effettivi, esempio con sigma = 1 R) ===
mese  3:  454 trade | promossa se la media supera +0.475 R | nessun fermo
mese  6:  907 trade | promossa se la media supera +0.338 R | ferma se la media e' sotto +0.114 R
mese  9: 1361 trade | promossa se la media supera +0.292 R | ferma se la media e' sotto +0.164 R
mese 12: 1814 trade | promossa se la media supera +0.269 R | ferma se la media e' sotto +0.189 R
mese 15: 2268 trade | promossa se la media supera +0.255 R | ferma se la media e' sotto +0.204 R
mese 18: 2722 trade | promossa se la media supera +0.246 R | ferma se la media e' sotto +0.215 R
mese 21: 3175 trade | promossa se la media supera +0.239 R | ferma se la media e' sotto +0.224 R
mese 24: 3629 trade | promossa se la media supera +0.234 R | bocciata se la media e' sotto +0.067 R, altrimenti inconclusiva

=== 2 · Guardare spesso con la soglia normale (z > 1,96): strategia al confine +0,20 R, 24 mesi ===
una volta, alla fine  : promossa per errore  2.55%
ogni 3 mesi           : promossa per errore  8.69%
ogni mese             : promossa per errore 13.04%
ogni settimana        : promossa per errore 18.95%
ogni giorno           : promossa per errore 25.48%

=== 3 · Intervallo valido in ogni momento (miscela normale, due code al 5%) contro letture ogni 3 mesi ===
miscela tarata sui 3629 trade finali: z equivalente alla fine 3.035 (letture ogni 3 mesi: 2.0734)
trade in piu' per la stessa potenza dell'80% alla fine: x1.77
media +0.20: ogni giorno con l'intervallo valido sempre: promossa  0.86% (mese medio 11.02) | ogni 3 mesi, O'Brien-Fleming: promossa  2.56% (mese medio 19.99) · entrambi senza fermo per futilita'
media +0.25: ogni giorno con l'intervallo valido sempre: promossa 61.58% (mese medio 13.53) | ogni 3 mesi, O'Brien-Fleming: promossa 84.21% (mese medio 16.72) · entrambi senza fermo per futilita'
media +0.30: ogni giorno con l'intervallo valido sempre: promossa 99.94% (mese medio  6.81) | ogni 3 mesi, O'Brien-Fleming: promossa 100.00% (mese medio 10.09) · entrambi senza fermo per futilita'
```

### verifica_sbirciate.py

```python
"""Verifica senza simulazione: quante strategie al confine (+0,20 R) si promuovono per errore guardando spesso con la soglia fissa z > 1,96.
16/12/2026 · ANALISI di Claude. Ricorsione numerica su griglia (Armitage, McPherson e Rowe 1969): si porta avanti la distribuzione della
somma e a ogni lettura si toglie la parte sopra la soglia 1,96 per la radice dell'informazione accumulata. Nessun numero casuale,
nessun dato di mercato. Unita': un giorno di trade = varianza 1 (7,2 trade al giorno, 21 sedute al mese, 24 mesi = 504 giorni).
Ogni caso gira con due passi di griglia: se le due cifre coincidono, la griglia non sposta il risultato.
Uso: python3 -I -B verifica_sbirciate.py"""
import math
from statistics import NormalDist

N = NormalDist()
Z = N.inv_cdf(0.975)
GIORNI = 24 * 21


def errore(salti, f):
    """salti: varianza aggiunta prima di ogni lettura; f: passo della griglia in deviazioni standard del salto piu' piccolo."""
    tot, smin, smax = sum(salti), min(salti), max(salti)
    h = f * math.sqrt(smin)
    lo = -7.0 * math.sqrt(tot)
    hi = Z * math.sqrt(tot) + 9.0 * math.sqrt(smax) + h
    n = int(math.ceil((hi - lo) / h)) + 1
    x = [lo + i * h for i in range(n)]
    nuclei, p, t, tolta = {}, None, 0.0, 0.0
    for g in salti:
        if p is None:
            s = math.sqrt(g)
            p = [N.cdf((xi + h / 2) / s) - N.cdf((xi - h / 2) / s) for xi in x]
        else:
            if g not in nuclei:
                s = math.sqrt(g)
                m = int(math.ceil(9.0 * s / h))
                nuclei[g] = (m, [N.cdf((j + 0.5) * h / s) - N.cdf((j - 0.5) * h / s) for j in range(-m, m + 1)])
            m, ker = nuclei[g]
            nuovo = [0.0] * n
            for j, pj in enumerate(p):
                if pj < 1e-16:
                    continue
                a = j - m
                k0, k1 = max(0, -a), min(len(ker), n - a)
                nuovo[a + k0:a + k1] = [u + pj * w for u, w in zip(nuovo[a + k0:a + k1], ker[k0:k1])]
            p = nuovo
        t += g
        b = Z * math.sqrt(t)
        i = int(math.floor((b - lo) / h + 0.5))
        frazione = (x[i] + h / 2 - b) / h
        tolta += p[i] * frazione
        p[i] *= 1.0 - frazione
        for j in range(i + 1, n):
            tolta += p[j]
            p[j] = 0.0
    return tolta


casi = [("una volta, alla fine", [GIORNI]), ("ogni 3 mesi", [63] * 8), ("ogni mese", [21] * 24),
        ("ogni settimana", [5] * 100 + [4]), ("ogni giorno", [1] * GIORNI)]
print(f"controllo: una lettura sola, formula chiusa {1 - N.cdf(Z):.4%}")
for nome, salti in casi:
    print(f"{nome:22s}: promossa per errore {errore(salti, 0.1):.4%} (griglia 0,1) | {errore(salti, 0.05):.4%} (griglia 0,05)")
```

### verifica_sbirciate_out.txt

```text
controllo: una lettura sola, formula chiusa 2.5000%
una volta, alla fine  : promossa per errore 2.5049% (griglia 0,1) | 2.5030% (griglia 0,05)
ogni 3 mesi           : promossa per errore 8.8424% (griglia 0,1) | 8.8267% (griglia 0,05)
ogni mese             : promossa per errore 13.2122% (griglia 0,1) | 13.1942% (griglia 0,05)
ogni settimana        : promossa per errore 19.0829% (griglia 0,1) | 19.0617% (griglia 0,05)
ogni giorno           : promossa per errore 25.4539% (griglia 0,1) | 25.4210% (griglia 0,05)
```
