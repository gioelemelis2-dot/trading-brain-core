#!/bin/bash
# EV41: un solo test (#148) su copia non mutata e mutata, test originale e test con il messaggio ancorato, 3.13 e 3.9
W=/tmp/claude-0/s/344282799600/scratchpad/ev41_prova
P39=/root/.local/share/uv/python/cpython-3.9-linux-x86_64-gnu/bin/python3.9
TEST=brain.laboratorio.tests.test_esegui_verifica.TestRifiutiPrimaDellaLettura.test_rapporto_cartella_rifiutato_prima_di_ogni_lettura
for P in python3.13 $P39; do
  for d in base mut base_ancorato mut_ancorato; do
    ( cd $W/$d && HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 $P -s -B -W error -m unittest $TEST > $W/log_${d}_$($P -c 'import sys;print("py%d%d"%sys.version_info[:2])').txt 2>&1; rc=$?; echo "$($P --version 2>&1) $d rc=$rc" )
  done
done
echo fine
