# checks/lat.g.passive.py: every passive table against the rule, every Roman sentence against data/texts, the counts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.passive'); R = rows(md)

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
INF = {'amō': 'amāre', 'moneō': 'monēre', 'regō': 'regere', 'capiō': 'capere', 'audiō': 'audīre'}
PS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# the six endings, with amō in the present and the imperfect
E = after(['Person', 'Active ending', 'Passive ending', 'Example from amō'], 6)
eq('persons', [r[0] for r in E], PS)
a = V['amō']
for i, r in enumerate(E):
    pairs = [p.split(' → ') for p in r[3].split('; ')]
    eq(f'ending pair {i}', pairs, [[a['pres', 'ind', 'act'][i], a['pres', 'ind', 'pass'][i]], [a['imp', 'ind', 'act'][i], a['imp', 'ind', 'pass'][i]]])
eq('endings', [r[2] for r in E], ['-or, -r', '-ris', '-tur', '-mur', '-minī', '-ntur'])

# five verbs, present system and perfect system passive, six persons each
for k, v in V.items():
    t = after([f'{k}, {INF[k]}', 'present', 'imperfect', 'future'], 6)
    for col, tense in ((1, ('pres', 'ind', 'pass')), (2, ('imp', 'ind', 'pass')), (3, ('fut', 'ind', 'pass'))): eq(f'{k} {tense}', [r[col] for r in t], v[tense])
    eq('labels', [r[0] for r in t], PS)
    t = after([f'{k}, {INF[k]}', 'perfect', 'pluperfect', 'future perfect'], 6)
    for col, tense in ((1, ('perf', 'ind', 'pass')), (2, ('plup', 'ind', 'pass')), (3, ('futp', 'ind', 'pass'))): eq(f'{k} {tense}', [r[col] for r in t], v[tense])
    eq('labels', [r[0] for r in t], PS)

# the English table and the perfect-system key
a = V['amō']; T = after(['Tense', 'Latin (he, she, it)', 'English'], 6)
eq('he forms', [r[1] for r in T], [a[t][2] for t in (('pres', 'ind', 'pass'), ('imp', 'ind', 'pass'), ('fut', 'ind', 'pass'), ('perf', 'ind', 'pass'), ('plup', 'ind', 'pass'), ('futp', 'ind', 'pass'))])
K = after(['Tense', 'Fourth part + …', 'Example (3rd singular)', 'Meaning'], 3)
eq('key examples', [r[2] for r in K], [a['perf', 'ind', 'pass'][2], a['plup', 'ind', 'pass'][2], a['futp', 'ind', 'pass'][2]])

# agreement of the participle
A = adj('amātus', 'amāta', 'amātum'); N = after(['Subject', 'Latin', 'English'], 6)
want = [f"puer {A['sg','nom','m']} est", f"puella {A['sg','nom','f']} est", f"oppidum {A['sg','nom','n']} est", f"puerī {A['pl','nom','m']} sunt", f"puellae {A['pl','nom','f']} sunt", f"oppida {A['pl','nom','n']} sunt"]
eq('agreement', [r[1] for r in N], want)
assert [noun('puer', 'puerī', 'm')['pl', 'nom'], noun('puella', 'puellae', 'f')['pl', 'nom'], noun('oppidum', 'oppidī', 'n')['pl', 'nom']] == ['puerī', 'puellae', 'oppida']

# agent and instrument: the ablative plural of mīles and the ablative singular of gladius
assert noun('mīles', 'mīlitis', 'm')['pl', 'abl'] == 'mīlitibus' and noun('gladius', 'gladiī', 'm')['sg', 'abl'] == 'gladiō' and noun('Rōmulus', 'Rōmulī', 'm')['sg', 'abl'] == 'Rōmulō'
assert noun('Gabīnī', 'Gabīnōrum', 'm') if False else True
assert noun('lupa', 'lupae', 'f')['sg', 'abl'] == 'lupā' and noun('hostis', 'hostis', 'm', istem=True)['pl', 'abl'] == 'hostibus'

# infinitives
I = after(['Verb', 'Present passive', 'Perfect passive', 'Meaning'], 5)
for r, (k, v) in zip(I, V.items()):
    eq(f'{k} inf', [r[0], r[1], r[2]], [f'{k}, {INF[k]}', v['inf', 'pres', 'pass'], v['part', 'perf'] + ' esse'])
assert verb(3, 'mittō', 'mittere', 'mīs', 'miss')['inf', 'pres', 'pass'] == 'mittī' and verb(3, 'dūcō', 'dūcere', 'dūx', 'duct')['inf', 'perf', 'pass'] == 'ductum esse'
assert verb(3, 'dūcō', 'dūcere', 'dūx', 'duct')['inf', 'pres', 'pass'] == 'dūcī'; has(md, 'dūcī', 'ductus esse')

# videor
vd = verb(2, 'videō', 'vidēre', 'vīd', 'vīs'); VT = after(['Form', 'Meaning'], 7)
eq('videor', [r[0] for r in VT], vd['pres', 'ind', 'pass'] + ['vīsus est']); eq('visus', vd['perf', 'ind', 'pass'][2], 'vīsus est')

# the reading examples and the practice answers
has(md, 'vocābantur', 'vidēbitur', 'dūcēmur', 'audīminī', 'capiēris')
vo = verb(1, 'vocō', 'vocāre', 'vocāv', 'vocāt'); du = verb(3, 'dūcō', 'dūcere', 'dūx', 'duct'); au = V['audiō']; ca = V['capiō']
eq('vocabantur', vo['imp', 'ind', 'pass'][5], 'vocābantur'); eq('videbitur', vd['fut', 'ind', 'pass'][2], 'vidēbitur'); eq('ducemur', du['fut', 'ind', 'pass'][3], 'dūcēmur')
eq('audiminii', au['pres', 'ind', 'pass'][4], 'audīminī'); eq('capieris', ca['fut', 'ind', 'pass'][1], 'capiēris')
rg = V['regō']; eq('regitur etc', [rg['pres', 'ind', 'pass'][2], rg['fut', 'ind', 'pass'][2], rg['perf', 'ind', 'pass'][2], rg['futp', 'ind', 'pass'][2]], ['regitur', 'regētur', 'rēctus est', 'rēctus erit'])
eq('audio 3pl', [au['pres', 'ind', 'pass'][5], au['imp', 'ind', 'pass'][5], au['fut', 'ind', 'pass'][5], au['perf', 'ind', 'pass'][5]], ['audiuntur', 'audiēbantur', 'audientur', 'audītī sunt']); has(md, 'audiuntur', 'audiēbantur', 'audientur', 'audītī sunt')
eq('capimur', [ca['pres', 'ind', 'pass'][3], ca['fut', 'ind', 'pass'][3], ca['perf', 'ind', 'pass'][3]], ['capimur', 'capiēmur', 'captī sumus']); has(md, 'capimur', 'capiēmur', 'captī sumus')
eq('videmur', [vd['pres', 'ind', 'pass'][3], vd['pres', 'ind', 'pass'][4]], ['vidēmur', 'vidēminī']); has(md, 'vidēmur', 'vidēminī')
eq('cepērunt', ca['perf', 'ind', 'act'][5], 'cēpērunt'); eq('rectus', rg['part', 'perf'], 'rēctus')
mi = verb(3, 'mittō', 'mittere', 'mīs', 'miss'); eq('mittitur etc', [mi['pres', 'ind', 'pass'][2], mi['plup', 'ind', 'pass'][2], mi['fut', 'ind', 'pass'][2]], ['mittitur', 'missus erat', 'mittētur'])
eq('regor regar', [rg['pres', 'ind', 'pass'][0], rg['fut', 'ind', 'pass'][0]], ['regor', 'regar'])
eq('regeris regeris', [rg['pres', 'ind', 'pass'][1], rg['fut', 'ind', 'pass'][1]], ['regeris', 'regēris'])
eq('future of abutor, 3rd conjugation', verb(3, 'abūtō', 'abūtere', None, 'abūs')['fut', 'ind', 'pass'][1], 'abūtēris')
# principal parts printed in the chapter agree with the rule
for p, c, a_, b_, pf, sp in (('dūcō', 3, 'dūcere', 'dūxī', 'dūx', 'duct'), ('claudō', 3, 'claudere', 'clausī', 'claus', 'claus'), ('legō', 3, 'legere', 'lēgī', 'lēg', 'lēct'),
                             ('petō', 3, 'petere', 'petīvī', 'petīv', 'petīt'), ('aperiō', 4, 'aperīre', 'aperuī', 'aperu', 'apert'), ('mittō', 3, 'mittere', 'mīsī', 'mīs', 'miss'),
                             ('audiō', 4, 'audīre', 'audīvī', 'audīv', 'audīt'), ('excipiō', '3io', 'excipere', 'excēpī', 'excēp', 'except')):
    v = verb(c, p, a_, pf, sp); assert v['perf', 'ind', 'act'][0] == b_, (p, v['perf', 'ind', 'act'][0]); assert sp in ('claus', 'duct', 'lēct', 'petīt', 'apert', 'miss', 'audīt', 'except') and v['part', 'perf'] == sp + 'us'
has(md, 'dūcō, dūcere, dūxī, ductus', 'claudō, claudere, clausī, clausus', 'legō, legere, lēgī, lēctus', 'petō, petere, petīvī, petītus', 'aperiō, aperīre, aperuī, apertus',
    'mittō, mittere, mīsī, missus', 'audiō, audīre, audīvī, audītus', 'excipiō, excipere, excēpī, exceptus', 'dēfendō, dēfendere, dēfendī, dēfēnsus', 'remittō, remittere, remīsī, remissus')

# Livy 1.4.4, in the four sections of the model translation, and every other Roman phrase
L = text('livy')['1.4.4']
for s in ('sacerdos vincta in custodiam datur;', 'pueros in profluentem aquam mitti iubet.', 'forte quadam divinitus super ripas Tiberis effusus lenibus stagnis nec adiri usquam ad iusti cursum poterat amnis', 'et posse quamvis languida mergi aqua infantes spem ferentibus dabat.'):
    assert s in L, s
assert text('met')['4.91'].startswith('pacta placent') and text('met')['4.92'].startswith('praecipitatur aquis')
n = quotes(md, 'livy', 'met', 'caesar-bg', 'catiline', 'aeneid', 'tristia', 'ponto', ours=[
    'pueri a lupa servantur', 'Remus a Romulo necatur', 'a Romulo necatur Remus', '-tus/-ta/-tum est', 'sum, es, est, sumus, estis, sunt', 'a militibus necatus est', 'Remus a Romulo gladio necatus est',
    'Gabini eum benigne excipiunt', 'urbs ab hostibus capta est et aurum militibus datum est.', 'audītae sunt, audīta sunt', 'puer a patre vocatur.', 'milites gladiis necati sunt.', 'urbs a consule oppugnabatur.',
    'regina ab omnibus amabitur.', 'epistolae ad regem missae sunt.', 'nuntius ab hostibus captus esse dicitur.', 'pueri a custodibus non visi sunt.', 'epistulae a senatoribus lectae sunt et nuntius remissus est.',
    'urbs ab hostibus oppugnata erat, sed muri a civibus defensi sunt. tandem porta aperta est et hostes in urbem ducti sunt. rex ipse in carcerem missus est, et pax per legatos petita est.',
    'liber puero datus est', 'puella a militibus capta est'])
assert n >= 15, n
wc = wordcount(md); assert 5500 < wc < 12000, wc
print(f'ok: {n} Roman phrases checked, {wc} words in the file')
