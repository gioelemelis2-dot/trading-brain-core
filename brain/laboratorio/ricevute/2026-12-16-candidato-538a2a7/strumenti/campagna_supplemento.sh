#!/bin/bash
# Supplemento della campagna sul candidato (copia fissa camp538), su UN solo interprete:
#   campagna_supplemento.sh <nome> <interprete> "<runner> [processi] [prefissi]" ["<runner> ..."]...
# Serve solo per i mutanti non raggiunti quando un corridore è fermato dal timeout (rc=124).
# Stessa copia, stessi comandi, stesso timeout di 6600 s e stesso formato di log di campagna_fase.sh;
# l'unica differenza è che gira su un interprete solo. Log <nome>_<runner>_py39.txt (o _py313.txt).
export HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9
S=/tmp/claude-0/s/344282799600/scratchpad
COPIA=$S/camp538
NOME=$1; P=$2; shift 2
echo "inizio $NOME $(date -u +%H:%M:%S)"
for voce in "$@"; do
  set -- $voce; R=$1; shift; ARGS="$*"; base=$(basename $R .py)
  v=$($P -c 'import sys;print("py%d%d"%sys.version_info[:2])')
  ( cd $COPIA && { echo "albero $(cat .albero_di_lavoro), $($P --version 2>&1), $R $ARGS"; timeout 6600 $P -s -B $R $S/mut_${NOME}_${base}_$v $ARGS; echo "rc=$?"; } > $S/${NOME}_${base}_$v.txt 2>&1; echo "$base $v finito $(date -u +%H:%M:%S)" )
done
echo "fine $NOME $(date -u +%H:%M:%S)"
