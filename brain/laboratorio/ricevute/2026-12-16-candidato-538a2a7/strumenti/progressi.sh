#!/bin/bash
# Registro dei progressi di una fase della campagna: ogni 60 s scrive l'ora UTC e il numero di esiti per versione
# in progressi_<fase>.txt. Si ferma quando l'uscita della fase contiene «fine <fase>».
# Uso: progressi.sh <fase> <corridore senza .py> <file di uscita della fase>
S=/tmp/claude-0/s/344282799600/scratchpad
FASE=$1; CORR=$2; USCITA=$3
while true; do
  a=$(grep -cE '^(UCCISO|VIVO)' $S/${FASE}_${CORR}_py313.txt 2>/dev/null)
  b=$(grep -cE '^(UCCISO|VIVO)' $S/${FASE}_${CORR}_py39.txt 2>/dev/null)
  m=$(cat $S/${FASE}_${CORR}_py313.txt $S/${FASE}_${CORR}_py39.txt 2>/dev/null | grep -c '^M00')
  echo "$(date -u +%H:%M:%S) M00 ${m:-0}/2 3.13 ${a:-0} 3.9 ${b:-0}" >> $S/progressi_${FASE}.txt
  grep -q "^fine $FASE" "$USCITA" 2>/dev/null && break
  sleep 60
done
