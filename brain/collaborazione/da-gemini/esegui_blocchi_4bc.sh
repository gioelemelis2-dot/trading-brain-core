#!/bin/zsh
# Blocchi 4b e 4c di mutazioni_percorso.py, rifatti da capo, 1 processo alla volta, df prima di ogni blocco, stop sotto 3 GB.
cd "$(dirname "$0")/../../.." || exit 1
export HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9 NO_PROXY="" no_proxy=""
L=brain/collaborazione/da-gemini
blocco() { # nome prefissi
  : > $L/mutazioni_$1_py39.log
  df -h ~ | tee -a $L/mutazioni_$1_py39.log
  avail=$(df -k ~ | awk 'NR==2{print $4}')
  [ "$avail" -lt 3145728 ] && { echo "STOP sotto 3 GB" | tee -a $L/mutazioni_$1_py39.log; exit 2; }
  TD=$(mktemp -d)
  python3 -u -s -B brain/laboratorio/tests/mutazioni_percorso.py "$TD" 1 "$2" 2>&1 | tee -a $L/mutazioni_$1_py39.log
  echo "RC=${pipestatus[1]}" | tee -a $L/mutazioni_$1_py39.log
  rm -rf "$TD"
  df -h ~ | tee -a $L/mutazioni_$1_py39.log
}
blocco blocco4b_percorso "EV0,EV1,EV2,EV3,EV4"
blocco blocco4c_percorso "EV5,EV6,EV7,EV8,EV9"
echo FINITO_4BC
