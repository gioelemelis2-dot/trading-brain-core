#!/bin/bash
# Aspetta al massimo <secondi> una riga nuova in catena_percorso.txt, oppure che il processo della catena muoia.
# Uso: attendi_catena.sh <secondi>
S=/tmp/claude-0/s/344282799600/scratchpad; C=${CATENA:-$S/catena_percorso.txt}; MAX=$1
PID=$(cat $C.pid); n0=$(wc -l < $C); fine=$(( $(date +%s) + MAX ))
while [ $(date +%s) -lt $fine ]; do
  [ "$(wc -l < $C)" -gt "$n0" ] && { echo "riga nuova nella catena"; break; }
  kill -0 $PID 2>/dev/null || { [ "$(wc -l < $C)" -gt "$n0" ] && echo "riga nuova nella catena" || echo "ATTENZIONE: il processo della catena $PID non è più vivo"; break; }
  sleep 30
done
[ $(date +%s) -ge $fine ] && echo "tempo di attesa finito, la catena continua"
date -u +%H:%M:%S; cat $C
for f in $(ls -t $S/progressi_p*.txt | head -n 2); do echo "$(basename $f): $(tail -n 1 $f)"; done
