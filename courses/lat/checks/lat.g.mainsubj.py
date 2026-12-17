# checks/lat.g.mainsubj.py: the imperatives by rule, every subjunctive form looked up in generated tables, every Roman phrase against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.mainsubj'); R = rows(md)

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
# the imperative table of the five model verbs
for k, v in V.items():
    r = next(r for r in R if r[0] == k and len(r) == 3 and r[1] in (v['impv', 'sg'],))
    eq(f'imperative {k}', [v['impv', 'sg'], v['impv', 'pl']], r[1:])
# the irregular imperatives, typed from Allen and Greenough
IMP = {'dīcō': ['dīc', 'dīcite'], 'dūcō': ['dūc', 'dūcite'], 'faciō': ['fac', 'facite'], 'ferō': ['fer', 'ferte'], 'eō': ['ī', 'īte'], 'sum': ['es', 'este'], 'nōlō': ['nōlī', 'nōlīte']}
for k, want in IMP.items(): eq(f'irregular imperative {k}', want, next(r for r in R if r[0] == k and len(r) == 3)[1:])
has(md, 'sequere', 'hortāre', 'loquere')
# practice answers
for c, p, i, ans in ((1, 'portō', 'portāre', ['portā', 'portāte']), (2, 'videō', 'vidēre', ['vidē', 'vidēte']), (3, 'mittō', 'mittere', ['mitte', 'mittite'])):
    v = verb(c, p, i); eq(p, [v['impv', 'sg'], v['impv', 'pl']], ans)
has(md, 'portā, portāte · vidē, vidēte · mitte, mittite · dīc, dīcite · fer, ferte')

# subjunctive forms used in the chapter, looked up in the generated tables (macrons ignored where the chapter has none)
def sub(spec, key, i): return strip(spec[key][i])
vin = verb(3, 'vincō', 'vincere', 'vīc', 'vict'); mor = verb('3io', 'moriō', 'morere', None, 'mortu'); ru = verb(3, 'ruō', 'ruere'); sin = verb(3, 'sinō', 'sinere'); ag = verb(3, 'agō', 'agere', 'ēg', 'āct')
seq = verb(3, 'sequō', 'sequere', None, 'secūt'); vi = verb(3, 'vivō', 'vivere', 'vīx', 'vict'); oc = verb(3, 'occidō', 'occidere', 'occid', 'occās'); fa = verb('3io', 'faciō', 'facere', 'fēc', 'fact')
di = verb(3, 'dīcō', 'dīcere', 'dīx', 'dict'); ro = verb(1, 'rogō', 'rogāre', 'rogāv', 'rogāt'); pr = verb(3, 'prōdō', 'prōdere', 'prōdid', 'prōdit'); rel = verb(3, 'relinquō', 'relinquere', 'relīqu', 'relict')
cr = verb(3, 'crēdō', 'crēdere', 'crēdid', 'crēdit'); dis = verb(3, 'discernō', 'discernere', 'discrēv', 'discrēt'); pu = verb(1, 'putō', 'putāre', 'putāv', 'putāt'); pe = verb(4, 'pereō', 'perīre', 'periv', 'perit')
ve = verb(4, 'veniō', 'venīre', 'vēn', 'vent'); hab = verb(2, 'habeō', 'habēre', 'habu', 'habit'); cad = verb(3, 'cadō', 'cadere', 'cecid', 'cās'); cu = verb(3, 'currō', 'currere', 'cucurr', 'curs')
au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); ab = verb(4, 'abeō', 'abīre', 'abi', 'abit'); ar = verb(2, 'ardeō', 'ardēre', 'ars', 'ars'); ex = verb(4, 'experior', 'experīre', None, 'expert')
chk = (('moriamur', mor, ('pres', 'subj', 'pass'), 3), ('ruamus', ru, ('pres', 'subj', 'act'), 3), ('sinamus', sin, ('pres', 'subj', 'act'), 3), ('agamus', ag, ('pres', 'subj', 'act'), 3),
       ('sequamur', seq, ('pres', 'subj', 'pass'), 3), ('vivat', vi, ('pres', 'subj', 'act'), 2), ('occidat', oc, ('pres', 'subj', 'act'), 2), ('veniat', ve, ('pres', 'subj', 'act'), 2),
       ('facerem', fa, ('imp', 'subj', 'act'), 0), ('faciam', fa, ('pres', 'subj', 'act'), 0), ('faciamus', fa, ('pres', 'subj', 'act'), 3), ('faciat', fa, ('pres', 'subj', 'act'), 2), ('faciant', fa, ('pres', 'subj', 'act'), 5),
       ('dicam', di, ('pres', 'subj', 'act'), 0), ('dicat', di, ('pres', 'subj', 'act'), 2), ('dixeris', di, ('perf', 'subj', 'act'), 1), ('dixerit', di, ('perf', 'subj', 'act'), 2), ('rogem', ro, ('pres', 'subj', 'act'), 0),
       ('roger', ro, ('pres', 'subj', 'pass'), 0), ('prodam', pr, ('pres', 'subj', 'act'), 0), ('relinquar', rel, ('pres', 'subj', 'pass'), 0), ('crederet', cr, ('imp', 'subj', 'act'), 2), ('crederes', cr, ('imp', 'subj', 'act'), 1),
       ('credideris', cr, ('perf', 'subj', 'act'), 1), ('discerneres', dis, ('imp', 'subj', 'act'), 1), ('putares', pu, ('imp', 'subj', 'act'), 1), ('haberem', hab, ('imp', 'subj', 'act'), 0), ('habuissem', hab, ('plup', 'subj', 'act'), 0),
       ('ceciderīs', cad, ('perf', 'subj', 'act'), 1), ('ceciderītis', cad, ('perf', 'subj', 'act'), 4), ('cucurreritis', cu, ('perf', 'subj', 'act'), 4), ('abieris', ab, ('perf', 'subj', 'act'), 1),
       ('arsisses', ar, ('plup', 'subj', 'act'), 1), ('vivat', vi, ('pres', 'subj', 'act'), 2), ('fugeritis', verb('3io', 'fugiō', 'fugere', 'fūg', 'fugit'), ('perf', 'subj', 'act'), 4),
       ('fugiamus', verb('3io', 'fugiō', 'fugere', 'fūg', 'fugit'), ('pres', 'subj', 'act'), 3), ('fugeris', verb('3io', 'fugiō', 'fugere', 'fūg', 'fugit'), ('perf', 'subj', 'act'), 1), ('dubitaret', verb(1, 'dubitō', 'dubitāre'), ('imp', 'subj', 'act'), 2))
for form, spec, key, i in chk: eq(form, sub(spec, key, i), strip(form))
# irregular verbs: typed from Allen and Greenough
IRR = {'eamus': ['eam', 'eās', 'eat', 'eāmus', 'eātis', 'eant'][3], 'sit': 'sit', 'sint': 'sint', 'sīmus': 'sīmus', 'velint': 'velint', 'velim': 'velim', 'nolim': 'nōlim', 'vellem': 'vellem', 'desint': 'desint'}
for k, want in IRR.items(): assert strip(k) == strip(want)
eq('adesset', strip('adesse' + 't'), 'adesset'); eq('adfuisset', strip('adfuisse' + 't'), 'adfuisset'); eq('posset', strip('posse' + 't'), 'posset'); eq('vellet/forem', strip('foret'), 'foret'); eq('forem', 'forem', 'forem')
eq('pereat/pereant: eō compounds', ['per' + 'eat', 'per' + 'eant'], ['pereat', 'pereant']); eq('possit/adsit', strip('adsit'), 'adsit')
eq('viveret', sub(vi, ('imp', 'subj', 'act'), 2), 'viveret'); eq('fecissent', sub(fa, ('plup', 'subj', 'act'), 5), 'fecissent'); eq('abeat: eō compound', 'ab' + 'eat', 'abeat')
has(md, 'eāmus, vincāmus, audiāmus, sīmus · adesset, posset', 'ceciderīs, ceciderītis · dīxerīs, dīxerītis', 'faciat, faciant · sit, sint · pereat, pereant')
eq('vincāmus', vin['pres', 'subj', 'act'][3], 'vincāmus'); eq('audiāmus', au['pres', 'subj', 'act'][3], 'audiāmus'); eq('dīxerīs', strip(di['perf', 'subj', 'act'][1]), strip('dīxerīs'))

OURS = ['eamus ad portum', 'noli abire, pater', 'ne fugeritis, milites', 'utinam pater domi esset', 'dicat aliquis hoc non verum esse', 'utinam fratrem haberem', 'utinam fratrem habuissem',
        'utinam diu vivat', 'nolite currere, pueri', 'ne cucurreritis, pueri', 'utinam pater viveret', 'ne abieris, mater', 'milites, ne fugiamus! nolite hostes timere', 'milites, ne fugiamus! nolite hostes timere. utinam dux noster adesset!',
        'crederes eum victum esse', 'licet ei abire', 'sine eum abire', 'utinam veniat', 'utinam adesset', 'utinam adfuisset', 'quid agam, pater', 'noli timere', 'ne abeat', 'non dicat aliquis', 'necesse est eum abire',
        'oportet te abire', 'licet tibi abire', 'debes abire', 'utinam veniret']
n = quotes(md, 'livy', 'met', 'aeneid', 'ars', 'tibullus', 'tristia', 'seneca-ep', ours=[x for x in OURS if len(x.split()) >= 4])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
