#!/bin/zsh
# Blocchi residui dei corridori dei mutanti, 1 processo alla volta, df prima di ogni blocco, stop sotto 3 GB, copie temporanee cancellate a fine blocco.
cd "$(dirname "$0")/../../.." || exit 1
export HTTPS_PROXY=http://127.0.0.1:9 HTTP_PROXY=http://127.0.0.1:9 https_proxy=http://127.0.0.1:9 http_proxy=http://127.0.0.1:9 NO_PROXY="" no_proxy=""
L=brain/collaborazione/da-gemini
blocco() { # nome script prefissi
  df -h ~ | tee -a $L/mutazioni_$1_py39.log
  avail=$(df -k ~ | awk 'NR==2{print $4}')
  [ "$avail" -lt 3145728 ] && { echo "STOP sotto 3 GB" | tee -a $L/mutazioni_$1_py39.log; exit 2; }
  TD=$(mktemp -d)
  python3 -u -s -B brain/laboratorio/tests/$2 "$TD" 1 $3 2>&1 | tee -a $L/mutazioni_$1_py39.log
  echo "RC=${pipestatus[1]}" | tee -a $L/mutazioni_$1_py39.log
  rm -rf "$TD"
  df -h ~ | tee -a $L/mutazioni_$1_py39.log
}
: > $L/mutazioni_blocco3b_esecuzione_py39.log; : > $L/mutazioni_blocco3c_esecuzione_py39.log
: > $L/mutazioni_blocco3d_esecuzione_py39.log
: > $L/mutazioni_blocco4a_percorso_py39.log; : > $L/mutazioni_blocco4b_percorso_py39.log; : > $L/mutazioni_blocco4c_percorso_py39.log
blocco blocco3b_esecuzione mutazioni_esecuzione.py "IX,TA,V,P0,P1"
blocco blocco3c_esecuzione mutazioni_esecuzione.py "S,K,C0,E,MG,R,MR"
blocco blocco3d_esecuzione mutazioni_esecuzione.py "N"
blocco blocco4a_percorso mutazioni_percorso.py "PR,MF,CB,CR,AV"
blocco blocco4b_percorso mutazioni_percorso.py "EV0,EV1,EV2,EV3,EV4"
blocco blocco4c_percorso mutazioni_percorso.py "EV5,EV6,EV7,EV8,EV9"
echo FINITO
