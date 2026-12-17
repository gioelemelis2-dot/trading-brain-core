#!/bin/bash
# Suite completa sul candidato 538a2a7, su Python 3.13 e 3.9 insieme, ognuna in un worktree staccato tutto suo,
# con la rete bloccata; come la CI: python -s -B .github/scripts/esegui_test.py dalla radice. Uscite in suite538_py<v>.txt.
export HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9 NO_PROXY= no_proxy=
P39=/root/.local/share/uv/python/cpython-3.9-linux-x86_64-gnu/bin/python3.9
S=/tmp/claude-0/s/344282799600/scratchpad
echo "inizio suite $(date -u +%H:%M:%S)"
for coppia in "313 python3.13" "39 $P39"; do
  set -- $coppia; v=$1; P=$2
  ( cd $S/suite538_$v && { echo "commit $(git rev-parse HEAD) albero $(git rev-parse HEAD^{tree}), $($P --version 2>&1)"; timeout 5400 $P -s -B .github/scripts/esegui_test.py; echo "rc=$?"; } > $S/suite538_py$v.txt 2>&1; echo "py$v finito $(date -u +%H:%M:%S)" ) &
done; wait
echo "fine suite $(date -u +%H:%M:%S)"
