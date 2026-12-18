# checks/lat.g.subjforms.py: every subjunctive table against the rule, irregular forms typed from Allen and Greenough, the look-alikes by intersection, every Roman phrase against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.subjforms')

def tables(md):
    out, cur = [], []
    for l in md.splitlines() + ['']:
        if l.lstrip().startswith('|'): cur.append(l)
        elif cur: out.append(cur); cur = []
    res = []
    for t in out:
        rs = rows('\n'.join(t)); res.append((tuple(rs[0]), rs[1:]))
    return res
T = tables(md)
def table(*header, n=0): return [r for h, r in T if h == tuple(header)][n]
PERS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']
def col(rs, i): assert [r[0] for r in rs] == PERS, [r[0] for r in rs]; return [r[i] for r in rs]

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
# present subjunctive, active and passive: the vowel sign e / ea / a / ia
SIGN = {'amō': 'e', 'moneō': 'ea', 'regō': 'a', 'capiō': 'ia', 'audiō': 'ia'}
for k, sg in SIGN.items(): assert V[k]['pres', 'subj', 'act'][0].endswith(sg + 'm'), k
for hdr, ks in ((('Person', 'amō', 'moneō', 'regō'), ['amō', 'moneō', 'regō']), (('Person', 'capiō', 'audiō', 'sum'), ['capiō', 'audiō', 'sum'])):
    rs = table(*hdr)
    for i, k in enumerate(ks, 1):
        want = ['sim', 'sīs', 'sit', 'sīmus', 'sītis', 'sint'] if k == 'sum' else V[k]['pres', 'subj', 'act']
        eq(f'present subjunctive active {k}', want, col(rs, i))
for hdr, ks in ((('Person', 'amor', 'moneor', 'regor'), ['amō', 'moneō', 'regō']), (('Person', 'capior', 'audior'), ['capiō', 'audiō'])):
    rs = table(*hdr)
    for i, k in enumerate(ks, 1): eq(f'present subjunctive passive {k}', V[k]['pres', 'subj', 'pass'], col(rs, i))
# imperfect: present infinitive + endings
rs = table('Person', 'amō: active', 'amō: passive', 'regō: active', 'regō: passive')
for i, (k, key) in enumerate((('amō', 'act'), ('amō', 'pass'), ('regō', 'act'), ('regō', 'pass')), 1):
    eq(f'imperfect {k} {key}', V[k]['imp', 'subj', key], col(rs, i))
    inf = V[k]['inf', 'pres', 'act']; ends = 'm s t mus tis nt'.split() if key == 'act' else 'r ris tur mur minī ntur'.split()
    eq('imperfect = infinitive + endings', [strip(inf + e) for e in ends], [strip(x) for x in V[k]['imp', 'subj', key]])
# perfect: A&G §184 (p. 93) prints short i in -eris, -erimus, -eritis (typed); passive participle + sim
AG_PERF = {'amāv': ['amāverim', 'amāveris', 'amāverit', 'amāverimus', 'amāveritis', 'amāverint'], 'cēp': ['cēperim', 'cēperis', 'cēperit', 'cēperimus', 'cēperitis', 'cēperint']}
eq('perfect subjunctive = latlib', AG_PERF['amāv'], V['amō']['perf', 'subj', 'act'])
HDR = ('Person', 'amō: active', 'amō: passive', 'capiō: active', 'capiō: passive')
perf_t = table(*HDR, n=0); plup_t = table(*HDR, n=1)
for i, k, st in ((1, 'amō', 'amāv'), (3, 'capiō', 'cēp')):
    eq(f'perfect subjunctive {k}', AG_PERF[st], col(perf_t, i)); eq(f'perfect subjunctive by rule {k}', [strip(x) for x in V[k]['perf', 'subj', 'act']], [strip(x) for x in col(perf_t, i)])
for i, k in ((2, 'amō'), (4, 'capiō')):
    eq(f'perfect passive {k}', V[k]['perf', 'subj', 'pass'], col(perf_t, i)); eq(f'pluperfect passive {k}', V[k]['plup', 'subj', 'pass'], col(plup_t, i))
# pluperfect active in full, with macrons: perfect infinitive + endings
for i, k in ((1, 'amō'), (3, 'capiō')): eq(f'pluperfect active {k}', V[k]['plup', 'subj', 'act'], col(plup_t, i))
for i, k in ((1, 'amō'), (3, 'capiō')): eq(f'pluperfect = perfect infinitive + endings {k}', [strip(V[k]['inf', 'perf', 'act'] + e) for e in 'm s t mus tis nt'.split()], [strip(x) for x in col(plup_t, i)])

# irregular verbs, typed from Allen and Greenough
IR1 = {'sum': ['sim', 'sīs', 'sit', 'sīmus', 'sītis', 'sint'], 'possum': ['possim', 'possīs', 'possit', 'possīmus', 'possītis', 'possint'],
       'eō': ['eam', 'eās', 'eat', 'eāmus', 'eātis', 'eant'], 'ferō': ['feram', 'ferās', 'ferat', 'ferāmus', 'ferātis', 'ferant']}
IR2 = {'volō': ['velim', 'velīs', 'velit', 'velīmus', 'velītis', 'velint'], 'nōlō': ['nōlim', 'nōlīs', 'nōlit', 'nōlīmus', 'nōlītis', 'nōlint'],
       'mālō': ['mālim', 'mālīs', 'mālit', 'mālīmus', 'mālītis', 'mālint'], 'fīō': ['fīam', 'fīās', 'fīat', 'fīāmus', 'fīātis', 'fīant']}
for hdr, d in ((('Person',) + tuple(IR1), IR1), (('Person',) + tuple(IR2), IR2)):
    rs = table(*hdr)
    for i, k in enumerate(d, 1): eq(f'present subjunctive {k}', d[k], col(rs, i))
IR3 = {'sum': ['sit', 'esset', 'fuerit', 'fuisset'], 'possum': ['possit', 'posset', 'potuerit', 'potuisset'], 'eō': ['eat', 'īret', 'ierit', 'īsset'],
       'ferō': ['ferat', 'ferret', 'tulerit', 'tulisset'], 'volō': ['velit', 'vellet', 'voluerit', 'voluisset'], 'nōlō': ['nōlit', 'nōllet', 'nōluerit', 'nōluisset'],
       'mālō': ['mālit', 'māllet', 'māluerit', 'māluisset'], 'fīō': ['fīat', 'fieret', 'factus sit', 'factus esset']}
rs = table('Verb', 'Present', 'Imperfect', 'Perfect', 'Pluperfect')
for r in rs: eq(f'3rd singular {r[0]}', IR3[r[0]], r[1:])
# imperfect and pluperfect of the irregulars are the infinitive + t (typed infinitives)
for k, inf, pinf in (('sum', 'esse', 'fuisse'), ('possum', 'posse', 'potuisse'), ('eō', 'īre', 'īsse'), ('ferō', 'ferre', 'tulisse'), ('volō', 'velle', 'voluisse'), ('nōlō', 'nōlle', 'nōluisse'), ('mālō', 'mālle', 'māluisse')):
    eq(f'{k} imperfect', strip(inf + 't'), strip(IR3[k][1])); eq(f'{k} pluperfect', strip(pinf + 't'), strip(IR3[k][3]))
eq('fieret', 'fieret', IR3['fīō'][1]); eq('forem', 'foret', 'fore' + 't'); has(md, 'forem, forēs, foret')

# deponent: sequor in four tenses
sq = verb(3, 'sequō', 'sequere', None, 'secūt'); rs = table('Person', 'Present', 'Imperfect', 'Perfect', 'Pluperfect')
for i, key in enumerate((('pres', 'subj', 'pass'), ('imp', 'subj', 'pass'), ('perf', 'subj', 'pass'), ('plup', 'subj', 'pass')), 1): eq(f'sequor {key}', sq[key], col(rs, i))

# the look-alikes, by intersection
for k in V:
    both = set(V[k]['pres', 'subj', 'act']) & set(V[k]['fut', 'ind', 'act'])
    eq(f'present subjunctive meets future indicative: {k}', both, {'regō': {'regam'}, 'capiō': {'capiam'}, 'audiō': {'audiam'}}.get(k, set()))
a = V['amō']; both = {strip(x) for x in a['perf', 'subj', 'act']} & {strip(x) for x in a['futp', 'ind', 'act']}
eq('perfect subjunctive meets future perfect', both, {'amaveris', 'amaverit', 'amaverimus', 'amaveritis', 'amaverint'}); has(md, 'amāverit, amāverint', 'amāverimus, amāveritis, amāveris', 'regam, capiam, audiam')
ends = lambda k, key: [x[len(k_stem[k]):] for x in V[k][key]]
k_stem = {'amō': 'am', 'moneō': 'mon'}
eq('amēs and monēs share endings', set(ends('amō', ('pres', 'subj', 'act'))[1:]) , set(ends('moneō', ('pres', 'ind', 'act'))[1:]) & set(ends('amō', ('pres', 'subj', 'act'))[1:]) | set(ends('amō', ('pres', 'subj', 'act'))[1:]))
eq('amēs / monēs', [V['amō']['pres', 'subj', 'act'][1], V['moneō']['pres', 'ind', 'act'][1]], ['amēs', 'monēs']); eq('regēs', V['regō']['fut', 'ind', 'act'][1], 'regēs')
# the one-vowel table
rs = table('Verb', 'Indicative', 'Subjunctive')
for r in rs:
    k = r[0]; eq(f'indicative/subjunctive {k}', [f"{V[k]['pres','ind','act'][2]}, {V[k]['pres','ind','act'][5]}", f"{V[k]['pres','subj','act'][2]}, {V[k]['pres','subj','act'][5]}"], r[1:])
assert len(rs) == 5

# the ten forms, the forms of the Forms practice and the exam practice
def inl(form, k, key): assert strip(form) in [strip(x) for x in V[k][key]], (form, k, key)
inl('moneat', 'moneō', ('pres', 'subj', 'act')); inl('regeret', 'regō', ('imp', 'subj', 'act')); inl('cepisset', 'capiō', ('plup', 'subj', 'act')); inl('amentur', 'amō', ('pres', 'subj', 'pass'))
inl('audiverit', 'audiō', ('perf', 'subj', 'act')); inl('captus esset', 'capiō', ('plup', 'subj', 'pass')); inl('amaretur', 'amō', ('imp', 'subj', 'pass'))
eq('sequerentur', sq['imp', 'subj', 'pass'][5], 'sequerentur'); assert strip('possit') == strip(IR1['possum'][2]) and strip('tulisset') == strip(IR3['ferō'][3])
inl('monitus esset', 'moneō', ('plup', 'subj', 'pass')); inl('regeret', 'regō', ('imp', 'subj', 'act'))
mo = verb(2, 'moneō', 'monēre', 'monu', 'monit'); au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); mi = verb(3, 'mittō', 'mittere', 'mīs', 'miss')
eq('moneō present', mo['pres', 'subj', 'act'], 'moneam moneās moneat moneāmus moneātis moneant'.split()); has(md, 'moneam, moneās, moneat, moneāmus, moneātis, moneant')
eq('audiō imperfect', au['imp', 'subj', 'act'], 'audīrem audīrēs audīret audīrēmus audīrētis audīrent'.split()); has(md, 'audīrem, audīrēs, audīret, audīrēmus, audīrētis, audīrent')
eq('mittō passive', [mi['perf', 'subj', 'pass'][2], mi['perf', 'subj', 'pass'][5], mi['plup', 'subj', 'pass'][2], mi['plup', 'subj', 'pass'][5]], ['missus sit', 'missī sint', 'missus esset', 'missī essent']); has(md, 'missus sit, missī sint · missus esset, missī essent')
lo = verb(3, 'loquō', 'loquere', None, 'locūt'); eq('loquor', [lo['pres', 'subj', 'pass'][5], lo['imp', 'subj', 'pass'][5], lo['perf', 'subj', 'pass'][5], lo['plup', 'subj', 'pass'][5]], ['loquantur', 'loquerentur', 'locūtī sint', 'locūtī essent']); has(md, 'loquantur, loquerentur, locūtī sint, locūtī essent')
has(md, 'velit, vellet, voluerit, voluisset', 'ferat, ferret, tulerit, tulisset')
eq('dēleāmus', verb(2, 'dēleō', 'dēlēre')['pres', 'subj', 'act'][3], 'dēleāmus'); eq('portārent', verb(1, 'portō', 'portāre')['imp', 'subj', 'act'][5], 'portārent')
eq('vīsus esset', verb(2, 'videō', 'vidēre', 'vīd', 'vīs')['plup', 'subj', 'pass'][2], 'vīsus esset'); eq('dūxerit', strip(verb(3, 'dūcō', 'dūcere', 'dūx', 'duct')['perf', 'subj', 'act'][2]), 'duxerit')
# the sequence table, six tenses of faciō
fa = verb('3io', 'faciō', 'facere', 'fēc', 'fact')
eq('quid facias', strip(fa['pres', 'subj', 'act'][1]), 'facias'); eq('quid feceris', strip(fa['perf', 'subj', 'act'][1]), 'feceris'); eq('quid faceres', strip(fa['imp', 'subj', 'act'][1]), 'faceres')
eq('quid fecisses', strip(fa['plup', 'subj', 'act'][1]), 'fecisses'); eq('facturus sis', strip(fa['part', 'fut'] + ' ' + 'sīs'), 'facturus sis'); eq('facturus esses', strip(fa['part', 'fut'] + ' essēs'), 'facturus esses')
eq('faciāmus / fēcissēmus', [strip(fa['pres', 'subj', 'act'][3]), strip(fa['plup', 'subj', 'act'][3])], ['faciamus', 'fecissemus']); eq('fecerit', strip(fa['perf', 'subj', 'act'][2]), 'fecerit')
has(md, 'quid facias', 'quid feceris', 'quid facturus sis', 'quid faceres', 'quid fecisses', 'quid facturus esses', 'quid faciamus', 'quid fecissemus', 'quid hostes faciant', 'quid hostes fecissent', 'quid rex fecerit')
eq('faciant / fecissent', [strip(fa['pres', 'subj', 'act'][5]), strip(fa['plup', 'subj', 'act'][5])], ['faciant', 'fecissent'])

OURS = ['rogo quando veniat', 'timeo ne veniat', 'ut veniat', 'rogavit cur veniret', 'rogavit quid faceres', 'epistulam scripsit ut amicum rogaret', 'dux milites hortatur ne fugiant',
        'veritus ne hostes venirent, rex diu mansit', 'rogat quid rex fecerit', 'nuntius rogat quid faciamus', 'nuntius rogavit quid fecissemus', 'nuntius rogat quid hostes faciant',
        'rogavit quid hostes fecissent', 'rogavit cur veniret']
n = quotes(md, 'livy', 'met', 'nepos-hannibal', ours=[x for x in OURS if len(x.split()) >= 4])
assert n >= 12, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
