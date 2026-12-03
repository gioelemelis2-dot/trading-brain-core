"""Audit dei log dello ZIP del Messaggio 24. Usa solo la libreria standard."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from zipfile import ZipFile


def verifica(condizione, motivo):
    if not condizione:
        raise ValueError(motivo)


def controlla(percorso):
    prefisso = 'consegna-dgs24/'
    with ZipFile(percorso) as z:
        nomi = z.namelist()
        verifica(len(nomi) == len(set(nomi)) and all(n.startswith(prefisso) for n in nomi),
                 'Nomi inattesi o duplicati')
        files = {n[len(prefisso):]: z.read(n) for n in nomi if not n.endswith('/')}
    def leggi(nome):
        return files[nome].decode('utf-8')
    def cerca(nome):
        voci = [n for n in files if n.endswith('/' + nome)]
        verifica(len(voci) == 1, nome)
        return leggi(voci[0])
    righe = [l.split(maxsplit=1) for l in leggi('SHA256SUMS').splitlines()]
    verifica(Counter(n for h,n in righe) == Counter(n for n in files if n != 'SHA256SUMS'), 'Manifesto')
    for h,n in righe:
        verifica(hashlib.sha256(files[n]).hexdigest() == h,n)
    indice = re.findall(r'\| `((?:documenti|ricevute)/[^`]+)` \| `[a-f0-9]{40}`',leggi('INDICE.md'))
    verifica(Counter(indice) == Counter(n for h,n in righe if n != 'INDICE.md'), 'Copertura indice')
    print('SHA256 ZIP', hashlib.sha256(percorso.read_bytes()).hexdigest())
    print('Impronte e righe-prova',len(righe),len(indice))
    def campagna(commit, gruppo, env):
        t = cerca(f'campagna_{commit}_{gruppo}_py{env}.log')
        esiti = re.findall(r'^(UCCISO|VIVO)\s+(\w+)\b',t,re.M)
        verifica(len(esiti) == len({ident for _,ident in esiti}), 'ID duplicato '+gruppo)
        codici = re.findall(r'^rc=(\d+)$',t,re.M)
        verifica(codici == (['1'] if (commit,gruppo)==('9ca1d90','orb') else ['0']), 'rc '+gruppo)
        return {ident:stato for stato,ident in esiti}
    gruppi = ['misura_lacune','diagnosi_manifesto','orb','verdetto','esecuzione','percorso']
    ambienti = []
    sonde = []
    for env in ['313','39']:
        risultati = {}
        for g in gruppi:
            commit = 'f72acf6' if g=='orb' else '9ca1d90'
            esiti = campagna(commit,g,env)
            risultati.update({(g,i):stato for i,stato in esiti.items()})
            print(env,commit,g,dict(Counter(esiti.values())))
        for gruppo in ['mirati_esecuzione','mirati_percorso']:
            mirati = campagna('9ca1d90',gruppo,env)
            verifica(all(stato == risultati[(gruppo.removeprefix('mirati_'),i)] == 'UCCISO' for i,stato in mirati.items()),gruppo)
        precedente = campagna('9ca1d90','orb',env)
        nuovo = campagna('f72acf6','orb',env)
        verifica(precedente.keys()==nuovo.keys() and
                 {i for i in nuovo if precedente[i]!=nuovo[i]}=={'O44'} and
                 precedente['O44']=='VIVO' and nuovo['O44']=='UCCISO','O44')
        vivi = sorted(i for (_,i),s in risultati.items() if s=='VIVO')
        verifica(vivi==['MF09','VD13'] and len(risultati)==676,'Totali finali')
        ambienti.append(risultati)
        log=cerca(f'processo_vero_py{env}.log')
        test=re.findall(r'^(test_\w+) .* \.\.\. ok$',log,re.M)
        verifica(len(set(test))==len(test)==19 and 'Ran 19 tests' in log,'Gruppo processo')
        altre=cerca(f'suite_correzioni_dgs27_py{env}.log')
        verifica('Ran 439 tests' in altre and 'OK' in altre,'Suite correzioni')
        r=[json.loads(l) for l in cerca(f'sonde_r20_py{env}.jsonl').splitlines()]
        verifica(len({v['sonda'] for v in r})==len(r)==26 and
                 all(v['difetto_presente'] is False for v in r),'Sonde')
        sonde.append(r)
        print(env,'vivi dichiarati equivalenti',vivi,'test del gruppo',len(test),'sonde',len(r))
    verifica(ambienti[0]==ambienti[1] and sonde[0]==sonde[1],'Confronto fra interpreti')
    for difetto,nome in [('156','confine_spread_109'),('108','estremi_108')]:
        for tag in ('su_8f034e3','dopo'):
            t=cerca(f'sonda_{nome}_{tag}_py313.log')
            r=next(json.loads(l) for l in t.splitlines() if l.startswith('{'))
            if difetto=='156':
                d=r['sedute_non_valutabili']
                verifica(len(set(d))==len(d) and r['seduta_k'] in d,'Sedute')
                print(difetto,tag,'sedute non valutabili',len(d),'mediane diverse',r['mediane_diverse'])
            else:
                print(difetto,tag,'ammesso',r['contraddittorio']['minuto_3_eseguibile_per_il_codice'],
                      'scarto R del simulatore diretto',round(r['contraddittorio']['esito']['r']-r['coerente']['esito']['r'],6))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip',type=Path)
    controlla(parser.parse_args().zip)
