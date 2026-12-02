"""Verifica documentale offline. Uso: python3 verifica_consegna_dgs23.py consegna-dgs23.zip misura_lacune.json misura_lacune.txt"""
import argparse
import ast
import hashlib
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from zipfile import ZipFile


def verifica(condizione, errore):
    if not condizione:
        raise ValueError(errore)


def esempio_minuti(sfasati):
    # Indici di sedute ipotetiche in ordine, espressi per anno. Solo conteggi sintetici.
    casi = [(5, 2023, 1), (100, 2024, 1), (350, 2025, 2),
            (400, 2025, 3), (600, 2026, 15)]
    totali = Counter()
    fasce = Counter()
    anni = Counter()
    s_invalidi = set()
    rplus_invalidi = set()
    precoci = 0
    for seduta, anno, n in casi:
        inizio = 0 if anno == 2023 else 60
        bid = set(range(inizio, inizio + n))
        ask = {m + (n if sfasati else 0) for m in bid}
        for lato, minuti in [('BID', bid), ('ASK', ask)]:
            totali[lato] += len(minuti)
            fascia = '1' if n == 1 else '2-5' if n <= 5 else '6-30'
            fasce[fascia] += 1
        anni[str(anno)] += 1
        if min(bid | ask) < 45:
            precoci += 1
        for invalidi, mancanti in [(s_invalidi, bid | ask), (rplus_invalidi, bid ^ ask)]:
            if mancanti:
                ultima = seduta + (20 if min(mancanti) < 45 else 0)
                invalidi.update(range(seduta, ultima + 1))
    fasce['31+'] = 0
    return dict(totali), dict(fasce), dict(anni), precoci, len(s_invalidi), len(rplus_invalidi)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for nome in ('zip', 'json', 'txt'):
        parser.add_argument(nome, type=Path)
    opt = parser.parse_args()
    misura = json.loads(opt.json.read_text(encoding='utf-8'))
    with ZipFile(opt.zip) as z:
        prefix = 'consegna-dgs23/'
        nomi = z.namelist()
        verifica(len(nomi) == len(set(nomi)) and all(n.startswith(prefix) for n in nomi),
                 'Nome duplicato o cartella inattesa nello ZIP')
        files = {n[len(prefix):]: z.read(n) for n in nomi if not n.endswith('/')}

    def leggi(nome):
        return files[nome].decode('utf-8')

    def ricevuta(suffisso):
        scelte = [n for n in files if n.endswith('/' + suffisso)]
        verifica(len(scelte) == 1, 'File assente o ambiguo: ' + suffisso)
        return leggi(scelte[0])

    impronte = {}
    for linea in leggi('SHA256SUMS').splitlines():
        digest, nome = linea.split(maxsplit=1)
        verifica(nome not in impronte, 'Voce ripetuta nel manifesto')
        impronte[nome] = digest
    verifica(set(impronte) == set(files) - {'SHA256SUMS'}, 'Copertura manifesto')
    for nome, digest in impronte.items():
        verifica(hashlib.sha256(files[nome]).hexdigest() == digest, nome)
    righe = re.findall(r'\| `((?:documenti|ricevute)/[^`]+)` \| `([a-f0-9]{40})`', leggi('INDICE.md'))
    verifica(Counter(n for n, _ in righe) == Counter(n for n in impronte if n != 'INDICE.md'),
             'Copertura INDICE.md')
    print('SHA256 ZIP', hashlib.sha256(opt.zip.read_bytes()).hexdigest())
    print('File coperti dal manifesto:', len(impronte), 'righe-prova indicizzate:', len(righe))
    verifica(opt.txt.read_text(encoding='utf-8').strip() in ricevuta('MISURA-LACUNE-SVILUPPO.md'),
             'Trascrizione della misura diversa')
    d0, d1 = (date.fromisoformat(misura[k]) for k in ('inizio', 'fine'))
    feriali = sum((d0 + timedelta(days=i)).weekday() < 5 for i in range((d1-d0).days + 1))
    sedute = feriali - misura['feriali_esclusi']
    verifica(sedute == misura['sedute'] and sedute*525 == misura['minuti_attesi_per_lato'], 'Calendario')
    for lato in ('BID', 'ASK'):
        verifica(sum(misura['minuti'][lato].values()) == sedute*525, lato)
    s = misura['S']
    print('Sedute e minuti attesi per lato:', sedute, sedute*525)
    for sfasati in (False, True):
        totali, fasce, anni, precoci, s_tot, rplus_tot = esempio_minuti(sfasati)
        verifica(totali == {k:v['fermi'] for k,v in misura['minuti'].items()}
                 and fasce == s['fasce_minuti_per_lato'] and anni == s['dirette_per_anno']
                 and s['dirette'] == {'solo_BID':0, 'solo_ASK':0, 'entrambi':sum(anni.values())}
                 and precoci == s['prima_delle_0845'] and s_tot == s['totale_non_valutabili']
                 and s_tot-sum(anni.values()) == s['propagate'], 'Esempio incompatibile con gli aggregati')
        print('Esempio sintetico, minuti', 'sfalsati' if sfasati else 'coincidenti', 'S:', s_tot, 'R+:', rplus_tot)
    serie = []
    for env in ('313','39'):
        cli = ricevuta('processo_vero_py'+env+'.log')
        nomi_test = re.findall(r'^(test_\w+) .* \.\.\. ok$', cli, re.M)
        verifica(len(set(nomi_test)) == 19 and 'Ran 19 tests' in cli and 'OK' in cli, 'Esiti CLI')
        sonde = [json.loads(l) for l in ricevuta('sonde_r20_py'+env+'.jsonl').splitlines()]
        verifica(len({r['sonda'] for r in sonde}) == len(sonde) == 26 and
                 all(r['difetto_presente'] is False for r in sonde), 'Esiti r20')
        serie.append(sonde)
        print('Python', env, 'test nominativi ok:', len(nomi_test), 'sonde senza difetto:',len(sonde))
        for gruppo in ('mutanti_mirati_928f155', 'mutanti_mirati_155_su_8f034e3'):
            ids = re.findall(r'^UCCISO\s+(\w+)',ricevuta(gruppo+'_py'+env+'.log'),re.M)
            verifica(len(ids)==len(set(ids)), 'ID mutante duplicato')
            print(gruppo, len(ids), ','.join(ids))
    verifica(serie[0] == serie[1], 'Risultati r20 diversi')
    print('Confronto integrale JSON r20: identico')
    for lato in ('BID', 'ASK'):
        prima = ricevuta('dopo_ingresso_109_py313.log')
        dopo = ricevuta('dopo_ingresso_109_dopo_py313.log')
        for t, etichetta, atteso in ((prima, 'prima', 'promossa'), (dopo, 'dopo', 'non decidibile')):
            linea = next(l for l in t.splitlines() if ' '+lato+' senza il minuto' in l)
            coppia = ast.literal_eval(linea.split('coppia ')[1])[0]
            verifica('esito '+atteso+',' in linea, 'Esito #109')
            print('#109', lato, etichetta, atteso, coppia[1:])
    for nome in ('sonda_minuto_doppio_su_7c07b24_py313.jsonl', 'sonda_minuto_doppio_dopo_py313.log'):
        casi = [json.loads(l) for l in ricevuta(nome).splitlines() if l.startswith('{')]
        verifica({r['lato'] for r in casi} == {'BID','ASK'}, 'Lati sonda #155')
        for r in casi:
            print('#155', nome, r['lato'], r['eventi'], r['uscita'].get('esito', r['uscita'].get('eccezione')))
    for nome in sorted(files):
        if '/log/suite_' in nome:
            t=leggi(nome)
            print(nome.split('/')[-1], re.search(r'Ran \d+ tests?',t).group(),
                  re.search(r'^(?:OK|FAILED.*)$',t,re.M).group())
    for nome in ('turni_154_prima_c895574_py313.log','turni_154_dopo_py313.log'):
        t=ricevuta(nome).splitlines()
        for linea in t:
            if linea.startswith(('T1 aperture:', 'T2 chiamate totali:', 'T2 aperture:')):
                print(nome, linea)


if __name__ == '__main__':
    main()
