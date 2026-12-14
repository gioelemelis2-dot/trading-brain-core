"""Mutation testing del percorso ordinario di verifica (#127, DGS-15): riserva/2, manifesto, byte nel caricatore,
esecutore ordinario. 22/11/2026.
Stesso meccanismo di mutazioni_esecuzione.py: ogni mutante è una copia di brain/ con UN difetto; la copia non mutata deve
superare i test; ogni sostituzione deve comparire una sola volta; una sintassi rotta non conta come ucciso.
Uso (dalla radice del repository): python3 -s -B brain/laboratorio/tests/mutazioni_percorso.py <cartella> [processi] [prefissi]
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if len(sys.argv) not in (2, 3, 4):
    sys.exit(__doc__)
BRAIN, OUT = Path(__file__).resolve().parents[2], Path(sys.argv[1]).resolve()
PROCESSI = int(sys.argv[2]) if len(sys.argv) >= 3 else 2
PREFISSI = tuple(sys.argv[3].split(",")) if len(sys.argv) == 4 else ("",)
SUITE = ["brain.laboratorio.tests.test_riserva", "brain.laboratorio.tests.test_manifesto",
         "brain.laboratorio.tests.test_esegui_verifica"]
RV = "laboratorio/esecuzione/riserva.py"
MF = "laboratorio/esecuzione/manifesto.py"
C = "laboratorio/esecuzione/caricatore.py"
EV = "laboratorio/esecuzione/esegui_verifica.py"
O = "laboratorio/simulatori/orb_londra.py"
M = {
    # riserva/2
    "PR01 rifiuto che non libera le date": [(RV, "            for g in _giorni(a, b):\n                del self.giorni[g]\n            p[\"stato\"], p[\"rifiuto\"]", "            p[\"stato\"], p[\"rifiuto\"]")],
    "PR02 rifiuto con j previsto non controllato": [(RV, "e.get(\"j_previsto\") != self.j + 1:", "False:")],
    "PR03 rifiuto con quota calcolata non controllata": [(RV, "abs(qc - quota(self.alfa_tot, self.j + 1, m)) > 1e-15:", "False:")],
    "PR04 rifiuto senza motivo ammesso": [(RV, "for campo in (\"motivo\", \"fase\", \"impronta_scheda\"):", "for campo in (\"fase\", \"impronta_scheda\"):")],
    "PR05 rifiuto dopo l'autorizzazione": [(RV, "                raise ValueError(f\"rifiuto di {id_!r} impossibile: è {p['stato']}\")\n", "                pass\n")],
    "PR06 quota attesa non ricontrollata": [(RV, "if quota_attesa is not None and alfa != quota_attesa:", "if False:")],
    "PR07 impegno non legato all'impronta": [(RV, "impronta_impegno(e[\"impegno\"]) != h)", "False)")],
    "PR08 ripetizione tecnica senza l'impegno": [(RV, "(hash_dati, n_globale, m, impegno)", "(hash_dati, n_globale, m, a.get(\"impegno\"))")],
    "PR09 record incoerente con l'esito": [(RV, "r.get(\"esito\") != e[\"esito\"])", "False)")],
    "PR10 impronta dell'impegno senza ordine delle chiavi": [(RV, "json.dumps(impegno, sort_keys=True,", "json.dumps(impegno, sort_keys=False,")],
    "PR11 vecchio schema accettato": [(RV, 'SCHEMA = "riserva/2"', 'SCHEMA = "riserva/1"')],
    "PR12 due autorizzazioni della stessa domanda": [(RV, "            if gia:                                                            # #139: unicità al consumo", "            if False:")],
    "PR13 unicità senza l'impronta della domanda": [(RV, "                   and q[\"evento\"][\"hash_domanda\"] == p[\"evento\"][\"hash_domanda\"]]", "]")],
    "PR14 unicità solo fra le verifiche senza esito": [(RV, 'if q["stato"] == "autorizzato" and i != id_', 'if q["stato"] == "autorizzato" and q["esito"] is None and i != id_')],
    "PR19 quota in virgola mobile (#149)": [(RV, "    return float(Fraction(repr(alfa_tot)) / (j * (j + 1)) / m)", "    return alfa_tot / (j * (j + 1)) / m")],
    "PR15 rilascio senza autore né motivo accettato": [(RV, '            if not all(isinstance(e.get(k), str) and e[k].strip() for k in ("chi", "motivo")):   # DGS-19, caso B', '            if False:')],
    "PR16 tentativo anche dopo l'autorizzazione": [(RV, "            if p[\"stato\"] != \"prenotato\":\n                raise ValueError(f\"tentativo di {id_!r} impossibile", "            if False:\n                raise ValueError(f\"tentativo di {id_!r} impossibile")],
    "PR17 ritentativo identico duplicato": [(RV, "                return None\n        e = {\"tipo\": \"tentativo\"", "                pass\n        e = {\"tipo\": \"tentativo\"")],
    "PR18 tentativo senza snapshot dei registri": [(RV, "and isinstance(reg, list) and reg\n", "and isinstance(reg, list)\n")],
    # manifesto
    "MF01 date accessorie ignorate": [(MF, "inizio - timedelta(days=accessorie)", "inizio")],
    "MF02 voce doppia non vista": [(MF, "if len(righe) > 1:", "if False:")],
    "MF03 giorno omesso non visto": [(MF, "        if not righe:\n            anomalie.append", "        if False:\n            anomalie.append")],
    "MF04 riga dell'altro lato accettata": [(MF, "if r.get(\"lato\") != lato:", "if False:")],
    "MF05 indirizzo dell'altro lato accettato": [(MF, "if _lato_dell_indirizzo(url) != lato:", "if False:")],
    "MF06 altro mercato accettato": [(MF, "if f\"/{simbolo}/\" not in url:", "if False:")],
    "MF07 esiti http accettati come dati": [(MF, "if r.get(\"esito\") not in VALIDI:", "if not r.get(\"esito\"):")],
    "MF08 quarantena ignorata": [(MF, "\"quarantena\" if giorno in quarantena else ", "")],
    "MF09 insieme atteso senza ordinamento (atteso EQUIVALENTE: lati e giorni sono già generati in ordine)": [(MF, "return sorted((simbolo, lato, x)", "return list((simbolo, lato, x)")],
    "MF10 indirizzo non confrontato con quello atteso (#147)": [(MF, "            if url != atteso_url:", "            if False:")],
    "MF11 impronta della riga non controllata (#147)": [(MF, '            if not re.fullmatch(r"[0-9a-f]{64}", r.get("sha256") or ""):       # #147 (R19-07b)', '            if False:')],
    "MF12 impronta controllata solo se non vuota (#147)": [(MF, 'if not re.fullmatch(r"[0-9a-f]{64}", r.get("sha256") or ""):', 'if r.get("sha256") and not re.fullmatch(r"[0-9a-f]{64}", r.get("sha256")):')],
    "MF13 impronta senza distinzione di maiuscole (#147)": [(MF, 'r"[0-9a-f]{64}"', 'r"[0-9a-fA-F]{64}"')],
    # caricatore
    "CB01 byte non confrontati": [(C, "hashlib.sha256(dati).hexdigest() != atteso:", "False:")],
    "CB02 giorno fuori dal manifesto letto": [(C, "if attese is not None and atteso is None:", "if False:")],
    "CB03 file sparito contato come mancante": [(C, "            if atteso is not None:\n                raise FileDifforme", "            if False:\n                raise FileDifforme")],
    "CB04 lato scambiato nel controllo": [(C, "impronta, \"ASK\", attese, registrati", "impronta, \"BID\", attese, registrati")],   # riallineato il 02/12 (#109)
    # esecutore ordinario
    "EV01 contratto senza modello H-003": [(EV, "if c[\"modello\"] != \"H-003\":", "if False:")],
    "EV02 metro non controllato": [(EV, "if c[\"metro\"] != \"D-31\":", "if False:")],
    "EV03 prenotazione di un'altra scheda": [(EV, "or p[\"evento\"][\"hash_domanda\"] != sha_scheda", "")],
    "EV04 ripresa senza controllo d'identità": [(EV, "if p[\"record\"][\"identita\"] != _json(identita):", "if False:")],
    "EV05 sigillo non controllato": [(EV, "    sigillo = S.controlla_sigillo(registro, c[\"ipotesi\"], scheda, codice=identita[\"codice\"])", "    sigillo = {\"varianti\": [c[\"variante\"]]}")],
    "EV17 variante non controllata prima di leggere": [(EV, "if c[\"variante\"] not in sigillo[\"varianti\"]:", "if False:")],
    "EV18 sedute fuori dall'impegno": [(EV, "               \"sedute\": [g.isoformat() for g in giorni_verifica],", "")],
    "EV20 sviluppo letto senza i byte attesi": [(EV, "\"sviluppo\", MF.attese(man_sv))", "\"sviluppo\")")],
    "EV21 manifesto dello sviluppo con anomalie accettato": [(EV, "    if man_sv[\"anomalie\"]:", "    if False:")],
    "EV22 impronta dello sviluppo non confrontata": [(EV, "for chiave in (\"impronta_impegno\", \"impronta_sviluppo\"):", "for chiave in (\"impronta_impegno\",):")],
    "EV23 ancora spenta nel codice": [(EV, "ANCORA_GIT = True              # PIANO-D51", "ANCORA_GIT = False             # PIANO-D51")],
    "EV24 registro della riserva non canonico accettato": [(EV, "        if Path(f).resolve() != (Path(RADICE) / rel).resolve():", "        if False:")],
    "EV25 riserva non ancorata a GitHub": [(EV, "    RV.controlla_ancora(riserva, RADICE)\n", "")],
    "EV26 prenotazione consumata altrove accettata": [(EV, "if q is not None and q[\"stato\"] == \"autorizzato\" and stato_attuale != \"autorizzato\":", "if False:")],
    "EV27 N della sola versione corrente": [(EV, "ctx = dict(ctx, n_prove=max([ctx[\"n_prove\"]] + [S.n_prove(d) for d in storia]))", "pass")],
    "EV28 aperture perse rispetto a un'altra versione": [(EV, "        if s.j > j_attuale:", "        if False:")],
    "EV29 seconda verifica della stessa variante ammessa": [(EV, "    if altre:                                                                            # PIANO-D51 §3.4", "    if False:")],
    "EV30 esecutore senza lanciatore": [(EV, "    if CONTROLLO_AMBIENTE and not getattr(sys, \"_tb_avvio_controllato\", False):", "    if False:")],
    "EV31 ambiente non ricontrollato prima di leggere": [(EV, '    if CONTROLLO_AMBIENTE:                                                               # PIANO-D51 §3.3\n        controlla_ambiente(sigillo["codice"])\n', '    if CONTROLLO_AMBIENTE:                                                               # PIANO-D51 §3.3\n        pass\n')],   # univoco dopo #146 (b)
    "EV32 controllo dell'ambiente spento nel codice": [(EV, "CONTROLLO_AMBIENTE = True      # PIANO-D51 §3.3", "CONTROLLO_AMBIENTE = False     # PIANO-D51 §3.3")],
    "EV33 ripresa senza riconciliare il registro delle prove": [(EV, "            _registra_una_volta(registro, c[\"ipotesi\"], voce, ora)\n        _scrivi_rapporto(rapporto, rapporto_da_record(p[\"record\"]))", "            pass\n        _scrivi_rapporto(rapporto, rapporto_da_record(p[\"record\"]))")],
    "EV34 lanciatore fuori dal codice sigillato": [(EV, "    file = list(moduli_brain(radice, PARTENZA)) + [AVVIO]", "    file = list(moduli_brain(radice, PARTENZA))")],
    "EV35 metriche descrittive di H-002 etichettate MISURA (#141)": [(EV, '" [DERIVATO]")             # #141 (b)', '" [MISURA]")             # #141 (b)')],
    "EV36 tentativo rifiutato non registrato": [(EV, '            RV.tentativo(riserva, id_, "manifesto", "; ".join(anomalie[:10]), man["registri"], ora)', '            pass')],
    "EV37 impegno senza i tentativi precedenti": [(EV, '               "tentativi_precedenti": p["tentativi"]}', '               "tentativi_precedenti": []}')],
    "EV40 rapporto cartella accettato (#148)": [(EV, "    if rapporto.is_dir() or (rapporto.exists() and not rapporto.is_file()):", "    if False:")],
    "EV41 cartella del rapporto che è un file accettata (#148)": [(EV, "    if rapporto.parent.exists() and not rapporto.parent.is_dir():", "    if False:")],
    "EV42 una sola verifica senza la storia del registro delle prove (#145)": [(EV, "for d in [S.leggi(registro)] + versioni_prove for e in", "for d in [S.leggi(registro)] for e in")],
    "EV43 α totale non controllato (#145)": [(EV, '    if testa.get("alfa_tot") != ALFA_TOTALE:', '    if False:')],
    "EV44 testa della riserva non confrontata fra le versioni (#145)": [(EV, '        if testa is not None and dati.get("riserva") != testa:', '        if False:')],
    "EV45 date consumate altrove non controllate (#145)": [(EV, "        if finestra is not None:\n", "        if False:\n")],
    "EV46 sovrapposizione anche con la stessa prenotazione (#145)": [(EV, '                if i != id_ and q["stato"] == "autorizzato" and', '                if q["stato"] == "autorizzato" and')],
    'EV47 fuso non controllato nel percorso ordinario (#146 a)': [(EV, '    controlla_fuso([lettura, (sv[0], sv[1])])                                            # #146 (a), #94 (d)\n', '')],
    'EV48 fuso controllato solo sulla finestra di lettura (#146 a)': [(EV, 'controlla_fuso([lettura, (sv[0], sv[1])])', 'controlla_fuso([lettura])')],
    "EV49 ambiente non ricontrollato prima dell'esito (#146 b)": [(EV, '    if CONTROLLO_AMBIENTE:                                                   # #146 (b), #61, #91: prima dell\'esito\n        controlla_ambiente(sigillo["codice"])\n', '')],
    'EV50 ambiente non ricontrollato alla ripresa (#146 b)': [(EV, '        if CONTROLLO_AMBIENTE:                                                           # #146 (b): anche alla ripresa\n            controlla_ambiente(identita["codice"])\n', '')],
    "EV51 formato dell'ora non controllato (#146 c)": [(EV, '    if type(ora) is not str or not ORA_REGISTRO.fullmatch(ora):', '    if False:')],
    'EV52 data e ora impossibili accettate (#146 c)': [(EV, '        datetime.strptime(ora, "%Y-%m-%dT%H:%M:%SZ")\n', '        pass\n')],
    'EV53 ora con cifre non ASCII (#146 c)': [(EV, 'r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z"', 'r"\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z"')],
    'EV54 soglia del veto non finita accettata (#146 d)': [(EV, '            or not (type(vb["soglia"]) is int or math.isfinite(vb["soglia"])) \\\n', '')],
    'EV55 ipotesi non controllata (#146 e)': [(EV, '    if type(ip) is not str or not ip or ip != ip.strip() or not ip.isprintable():', '    if False:')],
    'EV56 ipotesi vuota accettata (#146 e)': [(EV, 'if type(ip) is not str or not ip or ', 'if type(ip) is not str or ')],
    'EV57 ipotesi con spazi ai bordi accettata (#146 e)': [(EV, ' or ip != ip.strip() or ', ' or ')],
    'EV58 ipotesi con caratteri di controllo accettata (#146 e)': [(EV, ' or not ip.isprintable():', ':')],
    "EV59 tipo dell'ipotesi non controllato (#146 e)": [(EV, 'if type(ip) is not str or not ip', 'if not ip')],
    'EV60 periodi del fuso ignorati: sempre quelli di H-002 (#146 a)': [('laboratorio/esecuzione/esegui_h002.py', '    periodi = [PERIODO_VERIFICA, PERIODO_SVILUPPO] if periodi is None else list(periodi)\n', '    periodi = [PERIODO_VERIFICA, PERIODO_SVILUPPO]\n')],
    'PR20 ipotesi della prenotazione non controllata (#150)': [(RV, '            if type(ip) is not str or not ip or ip != ip.strip() or not ip.isprintable():   # #150 (come #146 e)', '            if False:')],
    'PR21 prenotazione con ipotesi vuota (#150)': [(RV, '            if type(ip) is not str or not ip or ip != ip.strip()', '            if type(ip) is not str or ip != ip.strip()')],
    'PR22 prenotazione con spazi ai bordi (#150)': [(RV, 'or not ip or ip != ip.strip() or not ip.isprintable():   # #150', 'or not ip or not ip.isprintable():   # #150')],
    'PR23 prenotazione con caratteri di controllo (#150)': [(RV, 'or ip != ip.strip() or not ip.isprintable():   # #150', 'or ip != ip.strip():   # #150')],
    "PR24 tipo dell'ipotesi della prenotazione non controllato (#150)": [(RV, '            if type(ip) is not str or not ip or ip != ip.strip() or not ip.isprintable():   # #150', '            if not ip or ip != ip.strip() or not ip.isprintable():   # #150')],
    'MF14 doppioni discordanti accettati (D-59)': [(MF, '            if len({_identita(r) for r in righe}) > 1:', '            if False:')],
    'MF15 identità senza impronta (D-59)': [(MF, '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256")', '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte"))')],
    'MF16 identità senza byte (D-59)': [(MF, '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256")', '    return r.get("url"), _classe(r.get("esito")), r.get("sha256")')],
    'MF17 identità senza classe del contenuto (D-59)': [(MF, '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256")', '    return r.get("url"), str(r.get("byte")), r.get("sha256")')],
    "MF18 identità con l'esito esatto invece della classe (D-59)": [(MF, '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256")', '    return r.get("url"), r.get("esito"), str(r.get("byte")), r.get("sha256")')],
    "MF19 ora del tentativo nell'identità (D-59)": [(MF, '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256")', '    return r.get("url"), _classe(r.get("esito")), str(r.get("byte")), r.get("sha256"), r.get("ora_utc")')],
    'MF20 passaggio vuoto → dati senza il suo motivo (D-59)': [(MF, 'if "contenuto" in classi and classi & set(SENZA_DATI) else "discordanti")', 'if False else "discordanti")')],
    'MF21 doppioni non tracciati (D-59)': [(MF, '            "doppioni": doppioni,\n', '            "doppioni": [],\n')],
    "EV61 doppioni della lettura fuori dall'impegno (D-59)": [(EV, '"doppioni": man["doppioni"],          # D-59: traccia', '          # D-59: traccia')],
    "EV62 doppioni dello sviluppo fuori dall'impegno (D-59)": [(EV, ', "doppioni": man_sv["doppioni"]},', '},')],
    'EV63 opzione ripetuta non controllata (#153)': [(EV, '    if ripetute:\n', '    if False:\n')],
    'EV64 forma =X non contata come ripetizione (#153)': [(EV, 'nomi = [s.split("=", 1)[0] for s in argv if s.startswith("--")]', 'nomi = [s for s in argv if s.startswith("--")]')],
    'EV65 file temporaneo non rimosso (#152)': [(EV, '            os.unlink(tmp)\n', '            pass\n')],
    'EV66 consegna mancata non gestita da main (#152)': [(EV, '    except RapportoNonConsegnato as e:', '    except ZeroDivisionError as e:')],
    'EV67 errore di scrittura non convertito (#152)': [(EV, '    except OSError as e:\n        try:\n            os.unlink(tmp)', '    except ZeroDivisionError as e:\n        try:\n            os.unlink(tmp)')],
    "EV68 date in comune: confronto stretto sull'inizio (#145, DGS-22)": [(EV, 'date.fromisoformat(q["evento"]["inizio"]) <= finestra[1]', 'date.fromisoformat(q["evento"]["inizio"]) < finestra[1]')],
    'EV69 date in comune: confronto stretto sulla fine (#145, DGS-22)': [(EV, 'date.fromisoformat(q["evento"]["fine"]) >= finestra[0]', 'date.fromisoformat(q["evento"]["fine"]) > finestra[0]')],
    'MF22 osservazioni dei doppioni non conservate (DGS-25)': [(MF, '"osservazioni": [{k: r.get(k) or "" for k in ("esito", "ora_utc", "http", "tentativi")}\n                                              for r in righe]})', '"osservazioni": []})')],
    'EV70 seduta attesa senza dati non vista nel catalogo (#144)': [(EV, 'if stati.get((lato, g.isoformat())) == "nessun dato"]', 'if False]')],
    'EV71 catalogo e lacune solo sulla finestra di verifica (#144)': [(EV, '    tutte = sedute(*lettura)', '    tutte = sedute(*verifica)')],
    'EV72 lacune ignorate nel verdetto (#144)': [(EV, '        nv = set(non_valutabili(lacune, tutte, giorni_verifica, par.sessioni_rif, ammesse))', '        nv = set()')],   # riallineato il 12/12 (#158, #162, #163)
    'EV73 storico del segnale non esteso dopo la lacuna (#144)': [(EV, 'for g in tutte[i + 1:] if x["tocca_lo_storico"] else []:', 'for g in tutte[i + 1:i + 1] if x["tocca_lo_storico"] else []:')],   # riallineato il 02/12 (#109) e il 12/12 (#158)
    'EV74 lacune cercate solo sul BID (#144)': [(EV, 'for lato, altro in (("BID", "ASK"), ("ASK", "BID")):', 'for lato, altro in (("BID", "ASK"),):')],   # riallineato il 02/12 (#109)
    'EV75 seduta vuota non distinta (#144)': [(EV, '            if len(mancanti) == len(attesi):', '            if False:')],   # riallineato il 02/12 (#109): «incompleto» è ora «record mancante» (EV89)
    'EV76 causa non dichiarata per le sedute non valutabili (#144)': [(EV, '        if ignote and v["esito"] != "bocciata":', '        if False:')],
    'EV77 la lacuna sovrascrive la causa del veto (#144)': [(EV, '        if ignote and v["esito"] != "bocciata":', '        if ignote:')],
    'EV78 lo stato visto all inizio non arriva al registro (#154)': [(EV, '                     gia_autorizzata=autorizzata)', '                     gia_autorizzata=None)')],
    'EV79 nessuna esclusiva di lettura (#154 residuo)': [(EV, '    with _esclusiva(riserva):', '    with contextlib.nullcontext():')],
    'EV80 esclusiva occupata non trasformata in rifiuto (#154 residuo)': [(EV, '        except BlockingIOError:', '        except ZeroDivisionError:')],
    'EV81 lacuna alle 08:45 contata come precedente (#109, D-62)': [(EV, '"prima_delle_0845": min(toccati) < confine', '"prima_delle_0845": min(toccati) <= confine')],
    'EV82 propagazione sempre di 20 sedute (#109, D-62)': [(EV, 'for g in tutte[i + 1:] if x["tocca_lo_storico"] else []:', 'for g in tutte[i + 1:] if True else []:')],   # riallineato il 12/12 (#158)
    'EV83 minuto fermo su un solo lato ignorato (#109, D-63)': [(EV, '            elif soli:', '            elif False:')],
    'EV84 minuto fermo su entrambi i lati contato come lacuna (#109, D-63)': [(EV, '\n                    and mezzanotte + timedelta(seconds=s) in scambi[altro]]', ']')],
    'EV85 regola dei dati indispensabili non confrontata (#109, D-63)': [(EV, '    if c["dati_indispensabili"] != DATI_INDISPENSABILI:', '    if False:')],
    'EV86 storia della variante non confrontata (#109, DGS-26)': [(EV, ' or par.sessioni_rif != di["storia"]["osservazioni_certe"]', '')],   # riallineato il 14/12 (D-72)
    'EV87 uscita del simulatore non confrontata (#109, DGS-26)': [(EV, '                or not C.SESSIONE[0] <= par.fine_sessione < C.SESSIONE[1] \\\n', '')],
    'EV88 confine delle 08:45 non confrontato (#109, DGS-26)': [(EV, '                or CONFINE_STORIA.strftime("%H:%M") != di["storia"]["lacune_prima_delle"]:', '                or False:')],
    'EV89 record mancante non visto (#109, D-63)': [(EV, '            elif mancanti:', '            elif False:')],
    'CR01 record senza scambi trattati come mancanti (#109, D-63)': [(C, 'return frozenset(r[0] for r in DK.RECORD.iter_unpack(grezzo))', 'return frozenset(r[0] for r in DK.RECORD.iter_unpack(grezzo) if r[5] > 0)')],
    'CR02 file non decodificabile non convertito in I (#155)': [(C, "                if atteso is None:\n                    raise\n", "                raise\n")],
    'CR03 testo libero dell eccezione nella causa (#155, DGS-27)': [(C, '({categoria_decodifica(str(e))})', '({str(e)})')],
    'CR05 categoria sempre di riserva (#155, DGS-27)': [(C, 'return next((c for k, c in CATEGORIE_DECODIFICA if k in messaggio), "formato non riconosciuto")', 'return "formato non riconosciuto"')],
    'CR04 ASK identico al BID dopo l autorizzazione non convertito in I (#155)': [(C, "raise FileDifforme(str(e)) from None", "raise")],
    'EV93 lacuna fino al minuto dello spread non propagata (#156)': [(EV, 'min(toccati) < confine or spread is None or min(toccati) <= spread', 'min(toccati) < confine or spread is None')],
    'EV94 seduta senza minuto dello spread non propagata (#156)': [(EV, 'min(toccati) < confine or spread is None or min(toccati) <= spread', 'min(toccati) < confine or (spread is not None and min(toccati) <= spread)')],
    'EV95 propagazione ancora dal solo confine delle 08:45 (#156)': [(EV, 'for g in tutte[i + 1:] if x["tocca_lo_storico"] else []:', 'for g in tutte[i + 1:] if x["prima_delle_0845"] else []:')],   # riallineato il 12/12 (#158)
    'EV90 fermata dopo l autorizzazione non segnata (#155)': [(EV, 'traccia["autorizzata"] = True ', 'pass ')],
    'EV91 fermata segnata anche prima dell autorizzazione (#155)': [(EV, 'traccia = {"stato": None, "autorizzata": False,', 'traccia = {"stato": None, "autorizzata": True,')],   # riallineato il 12/12 (#160, #161)
    'EV92 fermata dopo l autorizzazione detta come rifiuto (#155)': [(EV, '        return "dopo l\'autorizzazione"              # la lettura', '        return "rifiuto"              # la lettura')],   # riallineato il 12/12 (#160, #161): la classe del #155 non c'è più
    'PR25 secondo lavoratore trattato come ripresa (#154)': [(RV, 'if p is not None and p["stato"] == "autorizzato" and gia_autorizzata is False:', 'if False:')],
    'PR26 anche la ripresa vera rifiutata (#154)': [(RV, 'and gia_autorizzata is False:', 'and not gia_autorizzata:')],
    "AV01 verifica senza leggere il contratto": [("laboratorio/esecuzione/avvio.py", "        problemi = [problema] if problema else controlla(RADICE, ipotesi, RICHIESTI_VERIFICA)", "        problemi = []")],
    "AV02 codice sigillato di H-002 per ogni verifica": [("laboratorio/esecuzione/avvio.py", "controlla(RADICE, ipotesi, RICHIESTI_VERIFICA)", "controlla(RADICE, IPOTESI, RICHIESTI_VERIFICA)")],
    "AV03 doppia --scheda accettata (#143)": [("laboratorio/esecuzione/avvio.py", "    if len(trovate) != 1:\n", "    if not trovate:\n")],
    "AV04 sigillo senza esegui_verifica.py accettato (#143)": [("laboratorio/esecuzione/avvio.py", "        if mancanti:\n", "        if False:\n")],
    "AV05 forma --scheda=X ignorata (#143)": [("laboratorio/esecuzione/avvio.py", '        if a.startswith("--scheda="):', '        if False:')],
    "AV06 nessuna scheda controllata registrata (#143)": [("laboratorio/esecuzione/avvio.py", "        sys._tb_scheda_controllata = os.path.realpath(scheda_indicata(argv)[0])", "        pass")],
    "EV38 esecutore senza controllo dell'identità della scheda (#143)": [(EV, '    if CONTROLLO_AMBIENTE and getattr(sys, "_tb_scheda_controllata", None) != os.path.realpath(x.scheda):', '    if False:')],
    "EV39 abbreviazioni delle opzioni accettate (#143)": [(EV, "allow_abbrev=False)", "allow_abbrev=True)")],
    "EV19 coppie del record senza le sedute in ordine": [(EV, "for g, (s, k) in zip(giorni_verifica, cp)]", "for g, (s, k) in zip(sorted(giorni_verifica, reverse=True), cp)]")],
    "EV06 sedute non controllate": [(EV, "if len(giorni_verifica) != c[\"sedute\"]:", "if False:")],
    "EV07 quota non controllata prima della lettura": [(EV, "        if q != V.QUOTA:", "        if False:")],
    "EV08 manifesto con anomalie accettato": [(EV, "    if anomalie:\n        if not autorizzata:", "    if False:\n        if not autorizzata:")],   # riallineato dopo #144
    "EV09 autorizzazione senza quota attesa": [(EV, "impegno=impegno, quota_attesa=q,", "impegno=impegno,")],   # riallineato il 02/12 (rotto da #154)
    "EV10 lettura senza i byte attesi": [(EV, "\"verifica\", MF.attese(man))", "\"verifica\")")],
    "EV11 date accessorie dentro le coppie": [(EV, "dentro = [x for x in tr if verifica[0] <= x[\"data\"] <= verifica[1]]", "dentro = tr")],
    "EV12 verdetto senza veto per blocchi": [(EV, "v = V.verdetto(cp, c[\"seme\"], [veto], contesto=ctx)", "v = V.verdetto(cp, c[\"seme\"], [], contesto=ctx)")],
    "EV13 esito senza record": [(EV, "RV.rendiconta(riserva, id_, rec[\"esito\"], ora, record=rec)", "RV.rendiconta(riserva, id_, rec[\"esito\"], ora)")],
    "EV14 screening non bloccante": [(EV, "    if not scr[\"ammessa\"]:", "    if False:")],
    "EV15 rifiuto non scritto al ricontrollo": [(EV, "        RV.rifiuta(riserva, id_, c[\"m\"], V.QUOTA, f\"quota {q2!r}", "        (lambda *a: None)(riserva, id_, c[\"m\"], V.QUOTA, f\"quota {q2!r}")],
    "EV16 file difforme non registrato": [(EV, "    except C.FileDifforme as e:", "    except ZeroDivisionError as e:")],
    # --- lotto del giro 1 (D-71, 12/12/2026) · #159: spread solo in [08:30, 16:45) di Londra ---
    'LG01 minuto dello spread senza limite superiore (#159)': [(O, 'if dalle <= t < fino and t in ask', 'if dalle <= t and t in ask')],
    'LG02 minuto delle 16:45 ammesso (#159)': [(O, 'if dalle <= t < fino and t in ask', 'if dalle <= t <= fino and t in ask')],
    'LG03 limite delle 16:45 in UTC invece che a Londra (#159)': [(O, 'dalle, fino = _utc(g, INIZIO_SPREAD), _utc(g, FINE_SPREAD)', 'dalle, fino = _utc(g, INIZIO_SPREAD), datetime(g.year, g.month, g.day, 16, 45, tzinfo=timezone.utc)')],   # riallineato il 14/12 (D-72)
    'LG04 spread indisponibile non registrato (#159)': [(EV, '        if spread is None and len(out) == prima:', '        if False:')],
    'LG05 spread indisponibile che non tocca lo storico (#159)': [(EV, '"prima_delle_0845": False, "tocca_lo_storico": True})', '"prima_delle_0845": False, "tocca_lo_storico": False})')],
    'LG06 spread indisponibile aggiunto anche con altre lacune (#159)': [(EV, 'if spread is None and len(out) == prima:', 'if spread is None:')],
    'LG07 sedute escluse con certezza contate fra le 20 (#158)': [(EV, 'certe += (ammesse is None or g in ammesse) and g not in incerte', 'certe += g not in incerte')],
    'LG08 sedute con storico incerto contate fra le 20 (#158) (atteso EQUIVALENTE: la catena della seduta incerta più tarda arriva almeno altrettanto lontano; ricevute/2026-12-12-lotto-giro1/equivalenza_lg08.py)': [(EV, 'certe += (ammesse is None or g in ammesse) and g not in incerte', 'certe += ammesse is None or g in ammesse')],
    'LG09 catena: sedute già colpite non contano (#158)': [(EV, '            colpite.add(g)\n            certe += (ammesse is None or g in ammesse) and g not in incerte', '            certe += (ammesse is None or g in ammesse) and g not in incerte and g not in colpite\n            colpite.add(g)')],
    'LG10 ammissione non passata nel percorso ordinario (#158)': [(EV, 'par.sessioni_rif, ammesse))', 'par.sessioni_rif, None))')],   # riallineato il 12/12 (#162, #163)
    'LG11 ammissione dell esecutore diversa da prepara (#158)': [(EV, 'return {g for g in tutte if O.ammessa_allo_storico(g, minuti_bid.get(g, []), par)}', 'return {g for g in tutte if minuti_bid.get(g)}')],
    'LG12 minuto delle 08:30 nel range (#158)': [(O, 'return [t for t in minuti_bid if inizio <= t < inizio + timedelta(minutes=par.or_minuti)]', 'return [t for t in minuti_bid if inizio <= t <= inizio + timedelta(minutes=par.or_minuti)]')],
    'LG13 effetto esaurito dopo 21 osservazioni certe invece di 20 (#158)': [(EV, '        if certe == storia:\n                break', '        if certe == storia + 1:\n                break')],
    # --- #162, D-71 (3): minuto contraddittorio ---
    'LG14 minuti contraddittori prima dell ingresso non passati alle lacune (#162)': [(EV, '                                 contraddittori_prima_dell_ingresso(giorni_sim))', '                                 None)')],
    'LG15 minuto contraddittorio: criterio senza il minuto dello spread (#162)': [(EV, '"tocca_lo_storico": s0 < confine or spread is None or s0 <= spread})', '"tocca_lo_storico": s0 < confine})')],
    'LG16 minuto contraddittorio: spread indisponibile che non tocca lo storico (#162)': [(EV, 's0 < confine or spread is None or s0 <= spread})', 's0 < confine or (spread is not None and s0 <= spread)})')],
    'LG17 esito indeterminato non fra le sedute ignote (#162)': [(EV, '        ignote = nv | set(senza_storia) | {x["data"] for x in indeterminati}', '        ignote = nv | set(senza_storia)')],   # riallineato il 12/12 (#163)
    'LG18 coppie senza il rifiuto dell esito indeterminato (#162)': [(EV, '        if x["data"] in chieste and x["r"] is None:', '        if False:')],
    'LG19 primo minuto contraddittorio preso dal più tardo (#162)': [(EV, 's0 = int((min(contraddittori[g]) - mezzanotte).total_seconds())', 's0 = int((max(contraddittori[g]) - mezzanotte).total_seconds())')],
    'LG20 criteri di H-002 sui soli esiti noti (#162)': [(EV, 'descrizione_h002=None if indeterminati else O.metriche(dentro),', 'descrizione_h002=O.metriche(noti),')],
    'LG21 screening senza il fermo esplicito (#162)': [(EV, '    except ValueError as e:                    # #162', '    except ZeroDivisionError as e:                    # #162')],
    'LG22 minuto della posizione aperta non segnato (#162)': [(EV, ' + (["posizione"] if (g, t) in posizione else [])', '')],
    'LG23 censimento con il minuto delle 16:45 (#162)': [(EV, '            if inizio <= t < fine:\n                out.append({"giorno": g.isoformat(), "minuto": _ora_di_londra(t),', '            if inizio <= t <= fine:\n                out.append({"giorno": g.isoformat(), "minuto": _ora_di_londra(t),')],
    'LG24 rapporto senza la riga dei trade indeterminati (#162)': [(EV, '    if rec.get("trade_indeterminati"):', '    if False:')],
    'LG25 causa senza l esito indeterminato (#162)': [(EV, '            if indeterminati:\n                x = indeterminati[0]', '            if False:\n                x = indeterminati[0]')],
    # #163 (G1-06), D-71: storia impegnata (F prima di scritture e letture) e storia scoperta insufficiente nei dati
    'LG26 storia impegnata della lettura non controllata (#163)': [(EV, 'storia_impegnata(lettura[0], verifica[0], par.sessioni_rif, "la finestra di lettura")', 'None')],
    'LG27 storia impegnata dello sviluppo non controllata (#163)': [(EV, 'storia_impegnata(sv[0], sv[0] + timedelta(days=c["date_accessorie"]), par.sessioni_rif, "il periodo di sviluppo")', 'None')],
    'LG28 storia impegnata di 20 sedute rifiutata (#163)': [(EV, '    if n < storia:\n        raise ValueError(f"storia impegnata', '    if n <= storia:\n        raise ValueError(f"storia impegnata')],
    'LG29 storia impegnata con la prima seduta valutata (#163)': [(EV, 'n = len(sedute(inizio, primo - timedelta(days=1)))', 'n = len(sedute(inizio, primo))')],
    'LG30 storia impegnata controllata dopo lo screening (#163)': [(EV, '    storia_impegnata(lettura[0], verifica[0], par.sessioni_rif, "la finestra di lettura")                # #163, D-71\n    storia_impegnata(sv[0], sv[0] + timedelta(days=c["date_accessorie"]), par.sessioni_rif, "il periodo di sviluppo")\n', ''), (EV, '    man = MF.manifesto(cache, c["mercato"], lettura[0], lettura[1])                       # 7\n', '    storia_impegnata(lettura[0], verifica[0], par.sessioni_rif, "la finestra di lettura")\n    storia_impegnata(sv[0], sv[0] + timedelta(days=c["date_accessorie"]), par.sessioni_rif, "il periodo di sviluppo")\n    man = MF.manifesto(cache, c["mercato"], lettura[0], lettura[1])                       # 7\n')],
    'LG31 sedute senza storia non fra le ignote (#163)': [(EV, '        ignote = nv | set(senza_storia) | {x["data"] for x in indeterminati}', '        ignote = nv | {x["data"] for x in indeterminati}')],
    'LG32 storia nei dati contata con la seduta stessa (#163)': [(EV, 'bisect.bisect_left(ordinate, g) < storia', 'bisect.bisect_right(ordinate, g) < storia')],
    'LG33 storia nei dati con il confine <= (#163)': [(EV, 'bisect.bisect_left(ordinate, g) < storia]', 'bisect.bisect_left(ordinate, g) <= storia]')],
    'LG34 storia nei dati sul calendario invece che sulle ammesse (#163)': [(EV, 'senza_storia = senza_storia_nei_dati(ammesse, giorni_verifica, par.sessioni_rif)', 'senza_storia = senza_storia_nei_dati(set(tutte), giorni_verifica, par.sessioni_rif)')],
    'LG35 causa senza la storia insufficiente (#163)': [(EV, '            if senza_storia:\n                parti.append(', '            if False:\n                parti.append(')],
    'LG36 record senza le sedute senza storia (#163)': [(EV, 'sedute_senza_storia=[g.isoformat() for g in senza_storia],', 'sedute_senza_storia=[],')],
    'LG37 rapporto senza la riga della storia (#163)': [(EV, '    if rec.get("sedute_senza_storia"):', '    if False:')],
    'LG38 lettura della verifica estesa a ritroso (#163)': [(EV, 'bid, ask, info = leggi(cache, lettura[0], lettura[1], "verifica", MF.attese(man))', 'bid, ask, info = leggi(cache, lettura[0] - timedelta(days=7), lettura[1], "verifica", MF.attese(man))')],
    'LG39 guasto del sistema operativo non gestito dal main (#160)': [(EV, '    except (ValueError, OSError, S.NonSigillata) as e:                                      # #155, #160, #161', '    except (ValueError, S.NonSigillata) as e:')],
    'LG40 guasto del sistema operativo riletto dopo il rilascio (#160)': [(EV, '            except (ValueError, OSError, S.NonSigillata) as e:          # #160, #161: riletto prima del rilascio', '            except (ValueError, S.NonSigillata) as e:')],
    'LG41 stato al fermo non riletto: sempre rifiuto (#161)': [(EV, '                e.stato_al_fermo = stato_al_fermo(riserva, id_, traccia)', '                e.stato_al_fermo = "rifiuto"')],
    'LG42 lettura della finestra non segnata (#160)': [(EV, 'traccia["letture"] = chiamate["verifica"]', 'pass')],
    'LG43 stato iniziale non segnato (#161)': [(EV, '    traccia["stato"] = p["stato"]', '    pass')],
    'LG44 esclusiva presa non segnata (#161)': [(EV, '            traccia["esclusiva"] = True', '            pass')],
    'LG45 ancora fallita non segnata (#161)': [(EV, '        traccia["ancora_fallita"] = True', '        pass')],
    'LG46 registro illeggibile detto rifiuto (#161)': [(EV, 'nulla di provato\n        return "non verificabile"', 'nulla di provato\n        return "rifiuto"')],
    'LG47 registro che smentisce l esecuzione ignorato (#161)': [(EV, 'if iniziale == "autorizzato" or traccia.get("autorizzata") or traccia.get("ancora_fallita"):', 'if traccia.get("ancora_fallita"):')],
    'LG48 registri non canonici ignorati (#161)': [(EV, 'if iniziale == "autorizzato" or traccia.get("autorizzata") or traccia.get("ancora_fallita"):', 'if iniziale == "autorizzato" or traccia.get("autorizzata"):')],
    'LG49 prenotata senza esclusiva detta rifiuto (#161)': [(EV, 'if stato == "prenotato" and not traccia.get("esclusiva"):', 'if False:')],
    'LG50 esito registrato non detto (#161)': [(EV, '    if esito is not None and traccia.get("letture"):', '    if False:')],
    'LG51 esito di un altro detto di questa esecuzione (#161)': [(EV, '    if esito is not None and traccia.get("letture"):', '    if esito is not None:')],
    'LG52 lettura cominciata ignorata: niente DGS-28 (#160)': [(EV, '    if traccia.get("letture"):\n', '    if False:\n')],
    'LG53 autorizzata da questa esecuzione detta ripresa (#160)': [(EV, '    if iniziale == "prenotato":', '    if False:')],
    'LG54 ripresa detta autorizzata da questa esecuzione (#161)': [(EV, '    if iniziale == "prenotato":', '    if True:')],
    'LG55 antenato esistente non cercato (#164a)': [(EV, '    while not os.path.lexists(antenato) and antenato != antenato.parent:', '    while False:')],
    'LG56 antenato che è un file non fermato in F (#164a)': [(EV, '    if not antenato.is_dir():', '    if False:')],
    'LG57 antenato non scrivibile non fermato in F (#164a)': [(EV, '    if not os.access(antenato, os.W_OK | os.X_OK):', '    if False:')],
    'LG58 causa in F senza l antenato (#164a)': [(EV, '("" if antenato == rapporto.parent else', '("" if True else')],
    'LG59 cartelle create lasciate se la consegna cade (#164a)': [(EV, '        for c in nuove:', '        for c in []:')],
    'LG60 cartelle lasciate se il file temporaneo non si crea (#164a)': [(EV, '        senza_residui()\n        raise RapportoNonConsegnato(f"{percorso}: {e}") from None\n    try:', '        raise RapportoNonConsegnato(f"{percorso}: {e}") from None\n    try:')],
    'LG61 cartelle lasciate se scrittura o sostituzione cadono (#164a)': [(EV, '            pass\n        senza_residui()\n', '            pass\n')],
    'LG62 creazione della cartella fuori dalla consegna (#164a)': [(EV, '    try:                                                         # #164a: creazione e file temporaneo\n        percorso.parent.mkdir(parents=True, exist_ok=True)\n', '    percorso.parent.mkdir(parents=True, exist_ok=True)\n    try:\n')],
    'LG63 lettura che non è un file aperta lo stesso (#164b)': [(EV, '    if os.path.lexists(lettura) and not stat.S_ISREG(os.lstat(lettura).st_mode):', '    if False:')],
    'LG64 lettura fermata solo se cartella (#164b)': [(EV, 'not stat.S_ISREG(os.lstat(lettura).st_mode)', 'stat.S_ISDIR(os.lstat(lettura).st_mode)')],
    'LG65 stato al fermo riletto di nuovo dopo il rilascio (#161)': [(EV, '        if not hasattr(e, "stato_al_fermo"):', '        if True:')],
    'LG66 fermo all ingresso dell esclusiva senza stato (#161)': [(EV, '        if not hasattr(e, "stato_al_fermo"):', '        if False:')],
    'LG67 guasto all apertura dell esclusiva senza stato al fermo (#160)': [(EV, '    except (ValueError, OSError, S.NonSigillata) as e:                                    # #160, #161', '    except (ValueError, S.NonSigillata) as e:')],
    'LG68 riserva non canonica letta come quella vera (#161)': [(EV, '        if ANCORA_GIT and Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():', '        if False:')],
    'LG69 riserva non canonica anche senza ancoraggio (#161)': [(EV, '        if ANCORA_GIT and Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():', '        if Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():')],
    'LG70 riserva canonica confrontata senza risolvere il percorso (#161)': [(EV, '        if ANCORA_GIT and Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():', '        if ANCORA_GIT and Path(riserva) != Path(RADICE) / REL_RISERVA:')],
    'LG71 riserva canonica scambiata con quella non canonica (#161)': [(EV, '        if ANCORA_GIT and Path(riserva).resolve() != (Path(RADICE) / REL_RISERVA).resolve():', '        if ANCORA_GIT and Path(riserva).resolve() == (Path(RADICE) / REL_RISERVA).resolve():')],
    'LG72 riserva non canonica detta rifiuto (#161)': [(EV, '            return "non verificabile"               # #161: --riserva non canonico, la prenotazione vera non è letta', '            return "rifiuto"')],
    # D-72 (14/12/2026): contratto della versione 2, la finestra dello spread dichiarata è quella del simulatore
    'EV97 finestra dello spread non confrontata (D-72)': [(EV, '                != di["storia"]["finestra_dello_spread"] \\', '                != [x.strftime("%H:%M") for x in (O.INIZIO_SPREAD, O.FINE_SPREAD)] \\')],
    'EV98 inizio della finestra dello spread non confrontato (D-72)': [(EV, 'for x in (O.INIZIO_SPREAD, O.FINE_SPREAD)] \\', 'for x in (time(8, 30), O.FINE_SPREAD)] \\')],
    'EV99 fine della finestra dello spread non confrontata (D-72)': [(EV, 'for x in (O.INIZIO_SPREAD, O.FINE_SPREAD)] \\', 'for x in (O.INIZIO_SPREAD, time(16, 45))] \\')],
    'EV100 versione delle regole tolta dal codice (D-72)': [(EV, 'DATI_INDISPENSABILI = {"versione_regole": 2, "fuso"', 'DATI_INDISPENSABILI = {"fuso"')],
    'LG73 inizio dello spread alle 08:31 nel simulatore (D-72)': [(O, 'INIZIO_SPREAD = time(8, 30)  ', 'INIZIO_SPREAD = time(8, 31)  ')],
}

def copia(dest):
    if dest.exists():
        shutil.rmtree(dest)
    for parte in ("dati", "laboratorio", "guardian"):
        shutil.copytree(BRAIN / parte, dest / "brain" / parte,
                        ignore=shutil.ignore_patterns("__pycache__", "cache_dukascopy", "partizioni", "*.csv", "*.secret"))


def suite(radice):
    """Suite sul mutante, con la RETE BLOCCATA (#66: un mutante che esce in rete deve fallire subito, non scaricare né
    aspettare 20 minuti). Tempo scaduto: contato come ucciso, ma segnalato da guardare. Tempo massimo 3600 s dal
    02/12 (#155): con le prove dal processo vero la copia non mutata supera i 900 s sulla macchina carica."""
    senza_rete = dict(os.environ, HTTPS_PROXY="http://127.0.0.1:9", HTTP_PROXY="http://127.0.0.1:9",
                      https_proxy="http://127.0.0.1:9", http_proxy="http://127.0.0.1:9", NO_PROXY="", no_proxy="")
    try:
        return subprocess.run([sys.executable, "-s", "-B", "-W", "error", "-m", "unittest", "-f", *SUITE], cwd=radice,
                              capture_output=True, text=True, timeout=3600, env=senza_rete).returncode == 0
    except subprocess.TimeoutExpired:
        print(f"ATTENZIONE: tempo scaduto in {Path(radice).name}: contato come ucciso, da guardare", flush=True)
        return False


def mutante(i, nome, sost):
    dest = OUT / f"M{i:02d}"
    copia(dest)
    for f, vecchio, nuovo in sost:
        testo = (dest / "brain" / f).read_text(encoding="utf-8")
        if testo.count(vecchio) != 1:
            shutil.rmtree(dest)
            return nome, f"ERRORE: la sostituzione compare {testo.count(vecchio)} volte in {f}"
        (dest / "brain" / f).write_text(testo.replace(vecchio, nuovo), encoding="utf-8")
        try:                                               # #59: una sintassi rotta non è un mutante ucciso
            compile((dest / "brain" / f).read_text(encoding="utf-8"), str(f), "exec")
        except SyntaxError:
            shutil.rmtree(dest)
            return nome, "NON VALIDO: sintassi rotta"
    vivo = suite(dest)
    shutil.rmtree(dest)
    return nome, "VIVO" if vivo else "UCCISO"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    copia(OUT / "M00")
    if not suite(OUT / "M00"):
        sys.exit("M00 NON supera la suite: fermo")
    shutil.rmtree(OUT / "M00")
    print("M00 copia non mutata: suite verde", flush=True)
    with ThreadPoolExecutor(PROCESSI) as ex:
        esiti = []
        for nome, esito in ex.map(lambda a: mutante(*a), [(i, n, s) for i, (n, s) in enumerate(M.items(), 1) if n.startswith(PREFISSI)]):
            esiti.append((nome, esito))                    # R17: ogni esito si stampa appena è pronto
            print(f"{esito:6} {nome}", flush=True)
    uccisi = sum(1 for _, e in esiti if e == "UCCISO")
    equivalenti = [n for n, e in esiti if e == "VIVO" and "atteso EQUIVALENTE" in n]   # dichiarati, non nascosti
    print(f"\n{uccisi}/{len(esiti)} mutanti uccisi ({sys.version.split()[0]}); "
          f"equivalenti dichiarati vivi: {len(equivalenti)}")
    return 0 if uccisi + len(equivalenti) == len(esiti) else 1


if __name__ == "__main__":
    sys.exit(main())
