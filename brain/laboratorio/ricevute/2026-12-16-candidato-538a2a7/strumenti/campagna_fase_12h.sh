#!/bin/bash
# Campagna sul candidato (copia fissa camp538): campagna_fase.sh <nome> "<runner> [processi] [prefissi]" ["<runner> ..."]...
# Ogni runner gira sui due interpreti insieme; log <nome>_<runner>_py313.txt e _py39.txt; timeout 43200 s (12 ore) per runner, decisione del titolare del 16/12 (opzione B)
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
    ( cd $COPIA && { echo "albero $(cat .albero_di_lavoro), $($P --version 2>&1), $R $ARGS"; timeout 43200 $P -s -B $R $S/mut_${NOME}_${base}_$v $ARGS; echo "rc=$?"; } > $S/${NOME}_${base}_$v.txt 2>&1; echo "$base $v finito $(date -u +%H:%M:%S)" ) &
  done; wait
done
echo "fine $NOME $(date -u +%H:%M:%S)"
