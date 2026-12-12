"""G1-S04 di Gemini (giro contato 1, `brain/collaborazione/da-gemini/giro1_sonde_indipendenti.py`) sul codice di una
copia, senza modificarla. Uso: python3 -s -B sonda_s04.py <radice della copia>"""
import hashlib
import importlib.util
import sys
import tempfile
from pathlib import Path

radice = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(radice))
f = radice / "brain/collaborazione/da-gemini/giro1_sonde_indipendenti.py"
spec = importlib.util.spec_from_file_location("sonde_g1", f)
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)
ev = radice / "brain/laboratorio/esecuzione/esegui_verifica.py"
print(f"interprete {sys.version.split()[0]}; esegui_verifica.py {hashlib.sha256(ev.read_bytes()).hexdigest()[:16]}; "
      f"sonda {hashlib.sha256(f.read_bytes()).hexdigest()[:16]}", flush=True)
with tempfile.TemporaryDirectory() as td:
    base = Path(td)
    G.M.scrivi(base / "cache_ver", G.LETTURA, G.FINE, 0.6, 11)
    G.M.scrivi(base / "cache_sv", *G.SVILUPPO, 0.6, 13)
    try:
        G.sonda_s04_date_accessorie_insufficienti(base / "cache_ver", base / "cache_sv")
    except ValueError as e:
        print(f"G1-S04: ValueError, fermo F: {e}")
