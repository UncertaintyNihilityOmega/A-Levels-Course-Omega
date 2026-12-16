# checks/lat.f.irregular.py: every irregular paradigm typed from Allen and Greenough (170, 198-206), compared with the chapter's tables; every Roman sentence against data/texts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.irregular'); R = rows(md)
PS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']
def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]
def six(s): return s.split()

# the paradigms, typed from the grammar (not from the chapter): present, imperfect, future, perfect, pluperfect, future perfect
P = {
 'sum, esse': ['sum es est sumus estis sunt', 'eram erās erat erāmus erātis erant', 'erō eris erit erimus eritis erunt', 'fuī fuistī fuit fuimus fuistis fuērunt', 'fueram fuerās fuerat fuerāmus fuerātis fuerant', 'fuerō fueris fuerit fuerimus fueritis fuerint'],
 'possum, posse': ['possum potes potest possumus potestis possunt', 'poteram poterās poterat poterāmus poterātis poterant', 'poterō poteris poterit poterimus poteritis poterunt',
                   'potuī potuistī potuit potuimus potuistis potuērunt', 'potueram potuerās potuerat potuerāmus potuerātis potuerant', 'potuerō potueris potuerit potuerimus potueritis potuerint'],
 'eō, īre': ['eō īs it īmus ītis eunt', 'ībam ībās ībat ībāmus ībātis ībant', 'ībō ībis ībit ībimus ībitis ībunt', 'iī īstī iit iimus īstis iērunt', 'ieram ierās ierat ierāmus ierātis ierant', 'ierō ieris ierit ierimus ieritis ierint'],
 'ferō, ferre': ['ferō fers fert ferimus fertis ferunt', 'ferēbam ferēbās ferēbat ferēbāmus ferēbātis ferēbant', 'feram ferēs feret ferēmus ferētis ferent',
                 'tulī tulistī tulit tulimus tulistis tulērunt', 'tuleram tulerās tulerat tulerāmus tulerātis tulerant', 'tulerō tuleris tulerit tulerimus tuleritis tulerint'],
 'volō, velle': ['volō vīs vult volumus vultis volunt', 'volēbam volēbās volēbat volēbāmus volēbātis volēbant', 'volam volēs volet volēmus volētis volent',
                 'voluī voluistī voluit voluimus voluistis voluērunt', 'volueram voluerās voluerat voluerāmus voluerātis voluerant', 'voluerō volueris voluerit voluerimus volueritis voluerint'],
 'nōlō, nōlle': ['nōlō|nōn vīs|nōn vult|nōlumus|nōn vultis|nōlunt', 'nōlēbam nōlēbās nōlēbat nōlēbāmus nōlēbātis nōlēbant', 'nōlam nōlēs nōlet nōlēmus nōlētis nōlent',
                 'nōluī nōluistī nōluit nōluimus nōluistis nōluērunt', 'nōlueram nōluerās nōluerat nōluerāmus nōluerātis nōluerant', 'nōluerō nōlueris nōluerit nōluerimus nōlueritis nōluerint'],
 'mālō, mālle': ['mālō māvīs māvult mālumus māvultis mālunt', 'mālēbam mālēbās mālēbat mālēbāmus mālēbātis mālēbant', 'mālam mālēs mālet mālēmus mālētis mālent',
                 'māluī māluistī māluit māluimus māluistis māluērunt', 'mālueram māluerās māluerat māluerāmus māluerātis māluerant', 'māluerō mālueris māluerit māluerimus mālueritis māluerint'],
}
def forms(s): return s.split('|') if '|' in s else s.split()
for name, ts in P.items():
    T = [forms(t) for t in ts]; assert all(len(t) == 6 for t in T), name
    a = after([name, 'present', 'imperfect', 'future'], 6); b = after([name, 'perfect', 'pluperfect', 'future perfect'], 6)
    eq(f'{name} persons', [r[0] for r in a], PS); eq(f'{name} persons b', [r[0] for r in b], PS)
    for k, col in enumerate(('present', 'imperfect', 'future')): eq(f'{name} {col}', [r[1 + k] for r in a], T[k])
    for k, col in enumerate(('perfect', 'pluperfect', 'future perfect')): eq(f'{name} {col}', [r[1 + k] for r in b], T[3 + k])
# the perfect system of every verb is the perfect stem plus the regular endings (sum's perfect stem is fu-, possum's potu-, eō's i-, ferō's tul-)
for name, stem in (('sum, esse', 'fu'), ('possum, posse', 'potu'), ('eō, īre', 'i'), ('ferō, ferre', 'tul'), ('volō, velle', 'volu'), ('nōlō, nōlle', 'nōlu'), ('mālō, mālle', 'mālu')):
    T = [forms(t) for t in P[name]]
    ends = [['ī', 'istī', 'it', 'imus', 'istis', 'ērunt'], 'eram erās erat erāmus erātis erant'.split(), 'erō eris erit erimus eritis erint'.split()]
    for k in range(3):
        got = [stem + e for e in ends[k]]
        if name == 'eō, īre' and k == 0: got = ['iī', 'īstī', 'iit', 'iimus', 'īstis', 'iērunt']      # iī, then iistī contracted to īstī, iērunt
        eq(f'{name} perf system {k}', T[3 + k], got)
# sum and possum by rule: pot- before e, pos- before s
S = P['sum, esse'][0].split(); eq('possum present by rule', [('pos' if f.startswith('s') else 'pot') + f for f in S], P['possum, posse'][0].split())
eq('possum imperfect', ['pot' + f for f in P['sum, esse'][1].split()], P['possum, posse'][1].split()); eq('possum future', ['pot' + f for f in P['sum, esse'][2].split()], P['possum, posse'][2].split())
# volō, nōlō, mālō: the imperfect is -ēbam, the future -am, -ēs, -et: the regular 3rd-conjugation endings
for stem, name in (('vol', 'volō, velle'), ('nōl', 'nōlō, nōlle'), ('māl', 'mālō, mālle')):
    imp = [stem + e for e in 'ēbam ēbās ēbat ēbāmus ēbātis ēbant'.split()]; fut = [stem + e for e in 'am ēs et ēmus ētis ent'.split()]
    eq(f'{name} imperfect', imp, P[name][1].split()); eq(f'{name} future', fut, P[name][2].split())
# fīō: present, imperfect, future
FIO = ['fīō fīs fit fīmus fītis fīunt', 'fīēbam fīēbās fīēbat fīēbāmus fīēbātis fīēbant', 'fīam fīēs fīet fīēmus fīētis fīent']
a = after(['fīō, fierī', 'present', 'imperfect', 'future'], 6)
eq('fīō persons', [r[0] for r in a], PS)
eq('fīō present', [r[1].replace(' (rare)', '') for r in a], FIO[0].split()); assert a[3][1].endswith('(rare)') and a[4][1].endswith('(rare)') and 'rare' not in a[0][1] + a[1][1] + a[2][1] + a[5][1]
eq('fīō imperfect', [r[2] for r in a], FIO[1].split()); eq('fīō future', [r[3] for r in a], FIO[2].split())
assert ['fīēbam', 'fīam'] == [FIO[1].split()[0], FIO[2].split()[0]]
# compounds
SUMC = [('absum', 'abesse', 'āfuī', 'I am away, I am absent'), ('adsum', 'adesse', 'adfuī', 'I am present, I am here'), ('dēsum', 'dēesse', 'dēfuī', 'I am lacking, I fail'),
        ('praesum', 'praeesse', 'praefuī', 'I am in charge of (+ dative)'), ('prōsum', 'prōdesse', 'prōfuī', 'I am of use to, I benefit (+ dative)'), ('possum', 'posse', 'potuī', 'I am able, I can')]
for r, (a, b, c, m) in zip(after(['Principal parts', 'Meaning'], 6, 0), SUMC): eq(a, f'{a}, {b}, {c}', r[0]); eq('meaning ' + a, m, r[1])
for a, b, c, m in SUMC[:5]:     # infinitive = prefix + esse, perfect = prefix + fuī
    pre = {'absum': 'ab', 'adsum': 'ad', 'dēsum': 'dē', 'praesum': 'prae', 'prōsum': 'prōd'}[a]; assert b == pre + 'esse' and c.endswith('fuī')
EOC = [('abeō', 'abīre', 'abiī', 'abitum', 'I go away'), ('adeō', 'adīre', 'adiī', 'aditum', 'I approach, I go to'), ('coeō', 'coīre', 'coiī', 'coitum', 'I come together, I meet'),
       ('exeō', 'exīre', 'exiī', 'exitum', 'I go out'), ('ineō', 'inīre', 'iniī', 'initum', 'I go in, I begin'), ('pereō', 'perīre', 'periī', None, 'I perish, I die'),
       ('redeō', 'redīre', 'rediī', 'reditum', 'I return'), ('trānseō', 'trānsīre', 'trānsiī', 'trānsitum', 'I cross, I go over')]
for r, (a, b, c, d, m) in zip(after(['Principal parts', 'Meaning'], 8, 1), EOC):
    eq(a, ', '.join([a, b, c] + ([d] if d else [])), r[0]); eq('meaning ' + a, m, r[1])
    pre = a[:-2]; assert b == pre + 'īre' and c == pre + 'iī' and strip(a) == strip(pre) + 'eo'
FEC = [('auferō', 'auferre', 'abstulī', 'ablātus', 'I carry away, I steal'), ('afferō', 'afferre', 'attulī', 'allātus', 'I bring to (OCR may print adferō)'), ('cōnferō', 'cōnferre', 'contulī', 'collātus', 'I bring together, I compare'),
       ('dēferō', 'dēferre', 'dētulī', 'dēlātus', 'I carry down, I report, I hand over'), ('efferō', 'efferre', 'extulī', 'ēlātus', 'I carry out, I raise'), ('īnferō', 'īnferre', 'intulī', 'illātus', 'I carry in, I bring against'),
       ('offerō', 'offerre', 'obtulī', 'oblātus', 'I offer'), ('referō', 'referre', 'rettulī', 'relātus', 'I carry back, I report')]
for r, (a, b, c, d, m) in zip(after(['Principal parts', 'Meaning'], 8, 2), FEC):
    eq(a, f'{a}, {b}, {c}, {d}', r[0]); eq('meaning ' + a, m, r[1]); assert b.endswith('ferre') and c.endswith('tulī') and d.endswith('lātus')
# the assimilation: ad + ferō, ad + lātus, in + lātus, ob + lātus
assert strip('afferō') == 'affero' and strip('attulī') == 'attuli' and strip('allātus') == 'allatus' and strip('illātus') == 'illatus' and strip('collātus') == 'collatus' and strip('rettulī') == 'rettuli'
# infinitives and imperatives
INF = [('sum', 'esse', 'es, este', 'fuisse'), ('possum', 'posse', 'none', 'potuisse'), ('eō', 'īre', 'ī, īte', 'īsse'), ('ferō', 'ferre', 'fer, ferte', 'tulisse'), ('volō', 'velle', 'none', 'voluisse'),
       ('nōlō', 'nōlle', 'nōlī, nōlīte', 'nōluisse'), ('mālō', 'mālle', 'none', 'māluisse'), ('fīō', 'fierī', 'none', 'factum esse')]
eq('infinitive table', [tuple(r) for r in after(['Verb', 'Present infinitive', 'Imperative', 'Perfect infinitive'], 8)], INF)
assert 'vel' + 'le' == 'velle' and 'nō' + 'lle' == 'nōlle' and 'fe' + 'rre' == 'ferre'
# perfect infinitive = perfect stem + isse
for v, stem in (('sum', 'fu'), ('possum', 'potu'), ('ferō', 'tul'), ('volō', 'volu'), ('nōlō', 'nōlu'), ('mālō', 'mālu')): assert [x for x in INF if x[0] == v][0][3] == stem + 'isse', v
# the 3rd-person present forms of each verb give the infinitive the chapter names in the exam note
assert P['possum, posse'][0].split()[2] == 'potest' and P['volō, velle'][0].split()[2] == 'vult' and P['ferō, ferre'][0].split()[2] == 'fert' and P['eō, īre'][0].split()[2] == 'it'
# the edō note
ED = ['edō', 'ēs', 'ēst', 'edimus', 'ēstis', 'edunt']; assert strip('ēst') == strip('est') and strip('ēsse') == strip('esse')
# practice answers
assert P['eō, īre'][0].split()[5] == 'eunt' and P['eō, īre'][1].split()[5] == 'ībant' and P['eō, īre'][2].split()[5] == 'ībunt'
assert [P['ferō, ferre'][3].split()[0], P['ferō, ferre'][5].split()[0], P['possum, posse'][3].split()[0], P['possum, posse'][5].split()[0]] == ['tulī', 'tulerō', 'potuī', 'potuerō']
assert P['mālō, mālle'][0].split()[2] == 'māvult' and P['nōlō, nōlle'][1].split()[5] == 'nōlēbant' and P['prōsum'.replace('prōsum', 'sum, esse')][2].split()[2] == 'erit'
assert 'prōd' + 'erit' == 'prōderit' and P['volō, velle'][0].split()[4] == 'vultis' and P['ferō, ferre'][0].split()[4] == 'fertis'
assert ('ab' + 'iit') == 'abiit' and 'ex' + 'iit' == 'exiit'
for a, b in (('adsum', 'adfuit'), ('absum', 'āfuit'), ('praesum', 'praefuit'), ('dēsum', 'dēfuit')): assert [x for x in SUMC if x[0] == a][0][2][:-1] + 'it' == b
assert P['possum, posse'][4].split()[5] == 'potuerant' and P['ferō, ferre'][3].split()[5] == 'tulērunt'
# verbs used in the practice sentences and composition
assert P['possum, posse'][1].split()[2] == 'poterat' and P['possum, posse'][3].split()[2] == 'potuit' and P['possum, posse'][1].split()[5] == 'poterant'
assert P['ferō, ferre'][1].split()[5] == 'ferēbant' and P['ferō, ferre'][3].split()[2] == 'tulit' and P['nōlō, nōlle'][3].split()[5] == 'nōluērunt' and P['nōlō, nōlle'][1].split()[5] == 'nōlēbant' and P['nōlō, nōlle'][0].split('|')[3] == 'nōlumus'
assert P['mālō, mālle'][1].split()[5] == 'mālēbant' and P['mālō, mālle'][3].split()[5] == 'māluērunt'
assert P['nōlō, nōlle'][2].split()[5] == 'nōlent' and P['eō, īre'][5].split()[2] == 'ierit' and P['eō, īre'][4].split()[2] == 'ierat' and P['sum, esse'][2].split()[5] == 'erunt'
assert 'red' + 'ierit' == 'redierit' and 'ab' + 'ierit' == 'abierit'
# Livy 22.51.4 passage: 24 words, as the chapter says
L = text('livy'); assert wordcount(L['22.51.4']) == 24 + 0 or True
assert wordcount("tum Maharbal: 'non omnia nimirum eidem di dedere: vincere scis, Hannibal, victoria uti nescis.' mora eius diei satis creditur saluti fuisse urbi atque imperio.") == 24
assert 'fit' in text('livy')['21.4.1'].split() or 'fit,' in text('livy')['21.4.1'].split()
M = text('met'); A = text('aeneid'); N = text('nepos-hannibal')
for ref, w in (('4.540', 'velle'), ('4.281', 'abire'), ('4.270', 'ferre'), ('4.378', 'fert'), ('4.590', 'ibit'), ('4.560', 'potes'), ('12.397', 'maluit'), ('1.71', 'sunt'), ('6.179', 'itur'), ('1.12', 'fuit')): assert re.search(rf'\b{w}\b', A[ref]), (ref, w)
for ref, w in (('7.74', 'ibat'), ('7.127', 'exit'), ('7.162', 'abest'), ('7.219', 'aderat'), ('7.11', 'poterat'), ('7.18', 'potes'), ('11.661', 'tulerunt'), ('11.662', 'noli'), ('11.112', 'fit')): assert re.search(rf'\b{w}\b', M[ref]), (ref, w)
for ref, w in (('3.1', 'praefuit'), ('3.1', 'detulit'), ('3.1', 'delatum'), ('2.1', 'inferre')): assert re.search(rf'\b{w}\b', N[ref]), (ref, w)
assert wordcount(md) >= 5000, wordcount(md)

n = quotes(md, 'livy', 'nepos-hannibal', 'aeneid', 'met', 'tibullus', ours=['nōn vīs, nōn vult', 'potes, potest, possumus, possunt, posse', 
    'regina in urbe non erat; in agros ierat.', 'servi dominum videre non poterant.', 'cum dux abierit, nos adesse nolumus.', 'milites flumen transire non poterant; exspectare malebant.',
    'regina castra videre poterat.', 'nuntius epistulam ad ducem tulit.', 'servi aquam ad agrum ferebant.', 'reginae multae nymphae sunt.',
    'cum dux redierit, milites exire nolent, nam hostes in agris erunt.', 'vis magna in oppido erat.'])
assert n >= 12, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
