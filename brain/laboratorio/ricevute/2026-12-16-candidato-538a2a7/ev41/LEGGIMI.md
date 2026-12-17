# EV41: mutante sopravvissuto nella fase p2 (17/12/2026)

**Che cosa.** Nella campagna CT-11 sul candidato `538a2a7`, il mutante EV41 del corridore del percorso («cartella del rapporto che è un file accettata (#148)») è VIVO su Python 3.13.18 e su 3.9.25: `log/p2_mutazioni_percorso_py313.txt` e `_py39.txt`, riga 22. Nella campagna del 03/12 su `9ca1d90` era ucciso (`ricevute/2026-12-03-candidato-9ca1d90/log/campagna_9ca1d90_percorso_py313.log` e `_py39.log`, riga 64).

**Perché.** EV41 spegne il controllo di #148 (`esegui_verifica.py`, riga 611 del candidato). Il controllo di #164a (D-71) sta subito sotto (righe 613–618) e in `9ca1d90` non c'era (`git show`). Ferma lo stesso caso nello stesso punto, senza effetti in mezzo, con il messaggio «la cartella del rapporto … è un file, non una cartella». La regex del test di #148 (`test_esegui_verifica.py`, riga 355: `"cartella del rapporto .* è un file"`) accetta anche questo messaggio. Il test quindi non distingue più i due controlli.

**Prova.** Copie a parte di `538a2a7` fatte con `git archive`, non la copia fissa della campagna. Gira solo il test `TestRifiutiPrimaDellaLettura.test_rapporto_cartella_rifiutato_prima_di_ogni_lettura`, con la rete bloccata e `-s -B -W error`.

| Copia | Test | 3.13.18 | 3.9.25 |
|---|---|---|---|
| non mutata (`base`) | attuale | verde | verde |
| con EV41 (`mut`) | attuale | verde: il mutante sopravvive | verde |
| non mutata (`base_ancorato`) | messaggio ancorato | verde | verde |
| con EV41 (`mut_ancorato`) | messaggio ancorato | rosso: il mutante muore | rosso |

- **Modifiche:**
  - `mutante_ev41.diff`: la sostituzione del corridore, una riga;
  - `test_ancorato.diff`: un carattere, `$` in fondo alla regex.
- **Comando:** `matrice.sh`.
- **Esiti:** `matrice_esiti.txt` e `log_<copia>_<versione>.txt`.

**Nota.** Nella prima corsa della matrice lo script registrava male i codici di uscita: leggeva `rc` dopo `--version`. I log dei test erano giusti. Lo script è stato corretto e tutte le 8 corse sono state rifatte; i file qui vengono dalla seconda corsa.

**Non è ancora una correzione.** Il test ancorato è stato provato da solo, non dentro le suite complete né con gli altri mutanti. Se il titolare la approva, la correzione segue il ciclo completo. Il difetto è il #166 in `laboratorio/REGISTRO-DIFETTI.md`.
