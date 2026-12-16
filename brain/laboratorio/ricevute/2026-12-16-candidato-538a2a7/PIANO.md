# Piano della campagna completa dei mutanti · candidato `538a2a7` (codice di `1ead557`) · 16/12/2026

**Chi:** [Officina] · **Compito:** CT-11 · **Corsia:** 4.

**Stato del file:** questo è il piano, scritto all'apertura della richiesta e da non modificare. Il consuntivo, i log e le impronte arriveranno in questa cartella come file nuovi, a campagna finita. Lo stato giorno per giorno sta nella descrizione della richiesta di unione.

## Che cosa

Sono 777 mutanti, cioè sabotaggi controllati del codice, distribuiti in sette corridori. Girano sul codice del nuovo candidato della macchina che giudica, prima del congelamento e del giro 2 di Gemini (CT-10). Un mutante «ucciso» è un sabotaggio che almeno una prova scopre; uno «vivo» è un buco nelle prove, salvo che sia dichiarato equivalente (non cambia il comportamento).

## Come

- **Copia fissa del commit `538a2a7`:** fatta con `git archive` in una cartella di lavoro fuori dal repository. Il file `.albero_di_lavoro` della copia riporta commit e albero: `538a2a7a6e82cc753200816de3617428faf698f6` e `38415a9061ae41ee9aa4c4f2d0633141b76d401f`. L'albero coincide con quello calcolato nel repository con `git rev-parse 538a2a7^{tree}`.
- **Interpreti:** Python 3.13.18 e 3.9.25 insieme, due processi per versione.
- **Rete bloccata:** proxy verso 127.0.0.1:9.
- **Durata:** ogni fase sta sotto le due ore, con un timeout di 6.600 secondi per corridore. Ogni fase produce un log per corridore e versione.
- **Trasferibilità** [CALCOLATO con `git diff --stat 538a2a7 <ramo> -- '*.py' '*.sh' '*.yml' '*.txt'`]: nessun file di codice cambia fra `538a2a7` e il ramo vivo (`1091510`), né fra `538a2a7` e il ramo della Regia (`a52a19f`). Dopo `538a2a7` ci sono solo documenti.

## Fasi

| Fase | Corridore | Prefissi dei mutanti | Mutanti |
|---|---|---|---|
| c1 | misura_lacune, diagnosi_manifesto, orb, verdetto | tutti | 19 + 17 + 68 + 136 = 240 |
| e1 | esecuzione | C0, CO0, CO1, E0, E1, IX0, IX1, K0, K1, K2, MG0, MR0, N0–N7 | 160 |
| e2 | esecuzione | P0, P1, PI0, PI1, PI2, PR0, PR1, PR2, Q0, Q1, R0, R1, S0, S1, TA0, V0–V3 | 142 |
| p1 | percorso | AV0, CB0, CR0, EV0, EV1 (EV1 comprende EV100) | 35 |
| p2 | percorso | EV2, EV3, EV4, EV5 | 40 |
| p3 | percorso | EV6, EV7, EV8, EV9 | 39 |
| p4 | percorso | LG0, LG1, LG2, LG3 | 39 |
| p5 | percorso | LG4, LG5, LG6, LG7 | 34 |
| p6 | percorso | MF0, MF1, MF2, PR0, PR1, PR2 | 48 |
| **Totale** | | | **777** |

I corridori stanno in `brain/laboratorio/tests/mutazioni_<nome>.py`.

Le righe di comando delle fasi già partite all'apertura della richiesta sono copiate dalla prima riga dei loro log:

- `brain/laboratorio/tests/mutazioni_diagnosi_manifesto.py`
- `brain/laboratorio/tests/mutazioni_misura_lacune.py`
- `brain/laboratorio/tests/mutazioni_orb.py`
- `brain/laboratorio/tests/mutazioni_verdetto.py 2`
- `brain/laboratorio/tests/mutazioni_esecuzione.py 2 C0,CO0,CO1,E0,E1,IX0,IX1,K0,K1,K2,MG0,MR0,N0,N1,N2,N3,N4,N5,N6,N7`

## Lo script delle fasi

```bash
#!/bin/bash
# Campagna sul candidato (copia fissa camp538): campagna_fase.sh <nome> "<runner> [processi] [prefissi]" ["<runner> ..."]...
# Ogni runner gira sui due interpreti insieme; log <nome>_<runner>_py313.txt e _py39.txt; timeout 6600 s per runner
export HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9
P39=/root/.local/share/uv/python/cpython-3.9-linux-x86_64-gnu/bin/python3.9
S=/tmp/claude-0/s/344282799600/scratchpad
COPIA=$S/camp538
NOME=$1; shift
echo "inizio $NOME $(date -u +%H:%M:%S)"
for voce in "$@"; do
  set -- $voce; R=$1; shift; ARGS="$*"; base=$(basename $R .py)
  for P in python3.13 $P39; do
    v=$($P -c 'import sys;print("py%d%d"%sys.version_info[:2])')
    ( cd $COPIA && { echo "albero $(cat .albero_di_lavoro), $($P --version 2>&1), $R $ARGS"; timeout 6600 $P -s -B $R $S/mut_${NOME}_${base}_$v $ARGS; echo "rc=$?"; } > $S/${NOME}_${base}_$v.txt 2>&1; echo "$base $v finito $(date -u +%H:%M:%S)" ) &
  done; wait
done
echo "fine $NOME $(date -u +%H:%M:%S)"
```
