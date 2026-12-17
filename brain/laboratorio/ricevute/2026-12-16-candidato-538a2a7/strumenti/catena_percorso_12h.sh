#!/bin/bash
# Fasi rimanenti del corridore del percorso, una dopo l'altra, ognuna con campagna_fase_12h.sh
# (limite esterno di 12 ore per corridore, opzione B decisa dal titolare il 16/12).
# Gira staccata dallo strumento delle sessioni, che ferma i comandi in sottofondo dopo 2 ore.
# Uso: catena_percorso_12h.sh "<fase> <prefissi>" ["<fase> <prefissi>"]...
# Per ogni fase: uscita in orari_<fase>.txt, progressi in progressi_<fase>.txt, una riga in catena_percorso.txt.
S=/tmp/claude-0/s/344282799600/scratchpad
FASE_SH=${FASE_SH:-$S/strumenti/campagna_fase_12h.sh}
CATENA=${CATENA:-$S/catena_percorso.txt}
R=brain/laboratorio/tests/mutazioni_percorso.py
echo $$ > $CATENA.pid
echo "catena partita $(date -u +%H:%M:%S) pid $$: $*" >> $CATENA
for voce in "$@"; do
  set -- $voce; F=$1; PREF=$2
  $S/strumenti/progressi.sh $F mutazioni_percorso $S/orari_$F.txt &
  $FASE_SH $F "$R 2 $PREF" > $S/orari_$F.txt 2>&1
  wait
  echo "$F fatta $(date -u +%H:%M:%S)" >> $CATENA
done
echo "catena finita $(date -u +%H:%M:%S)" >> $CATENA
