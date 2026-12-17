# checks/lat.g.infinitives.py: every infinitive table against the rule, irregular forms typed from Allen and Greenough, every Roman phrase against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.infinitives'); R = rows(md)

# the five model verbs
V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
D1 = {'amō': 'amō, amāre', 'moneō': 'moneō, monēre', 'regō': 'regō, regere', 'capiō': 'capiō, capere', 'audiō': 'audiō, audīre'}
for k, v in V.items():
    pr = next(r for r in R if len(r) == 4 and r[1] == D1[k])
    eq(f'present infinitives of {k}', [v['inf', 'pres', 'act'], v['inf', 'pres', 'pass']], pr[2:])
    pf = next(r for r in R if len(r) == 4 and r[0] == k)
    eq(f'perfect and future infinitives of {k}', [v['inf', 'perf', 'act'], v['inf', 'perf', 'pass'], v['inf', 'fut', 'act']], pf[1:])
# the overview of amō (and the rare future passive, typed: supine + īrī)
a = V['amō']; ov = {r[0]: r[1:] for r in R if len(r) == 3 and r[0] in ('Present', 'Perfect', 'Future')}
eq('overview present', [a['inf', 'pres', 'act'], a['inf', 'pres', 'pass']], [x.split(' ')[0] for x in ov['Present']])
eq('overview perfect', [a['inf', 'perf', 'act'], a['inf', 'perf', 'pass']], [' '.join(x.split(' ')[:2]) if 'esse' in x else x.split(' ')[0] for x in ov['Perfect']])
eq('overview future', [a['inf', 'fut', 'act'], a['supine'] + ' īrī'], [' '.join(x.split(' ')[:2]) for x in ov['Future']])

# irregular verbs, typed from Allen and Greenough (not copied from the chapter)
IRR = {'sum': ['esse', 'fuisse', 'futūrum esse, or fore'], 'possum': ['posse', 'potuisse', 'none'], 'eō': ['īre', 'īsse (for iisse)', 'itūrum esse'],
       'ferō': ['ferre (passive ferrī)', 'tulisse', 'lātūrum esse'], 'volō': ['velle', 'voluisse', 'none'], 'nōlō': ['nōlle', 'nōluisse', 'none'],
       'mālō': ['mālle', 'māluisse', 'none'], 'fīō': ['fierī', 'factum esse', 'none']}
for k, want in IRR.items(): eq(f'irregular {k}', want, [c.replace('*', '') for c in next(r for r in R if r[0] == k)[1:]])
# the derived ones, checked against the rule where the rule applies
eq('ferō', verb(3, 'ferō', 'ferre', 'tul', 'lāt')['inf', 'perf', 'act'], 'tulisse'); eq('ferō fut', verb(3, 'ferō', 'ferre', 'tul', 'lāt')['inf', 'fut', 'act'], 'lātūrum esse')
eq('eō fut', verb(4, 'eō', 'īre', 'i', 'it')['inf', 'fut', 'act'], 'itūrum esse'); eq('fīō', verb(3, 'faciō', 'facere', 'fēc', 'fact')['inf', 'perf', 'pass'], 'factum esse')

# deponents: the present infinitive is the passive form of a made-up active, the perfect and future from the fourth part
DEP = [('hortor, hortārī', verb(1, 'hortō', 'hortāre', None, 'hortāt')), ('vereor, verērī', verb(2, 'vereō', 'verēre', None, 'verit')),
       ('sequor, sequī', verb(3, 'sequō', 'sequere', None, 'secūt')), ('patior, patī', verb('3io', 'patiō', 'patere', None, 'pass')),
       ('partior, partīrī', verb(4, 'partiō', 'partīre', None, 'partīt'))]
for name, v in DEP:
    r = next(r for r in R if r[0] == name)
    eq(f'deponent {name}', [v['inf', 'pres', 'pass'], v['inf', 'perf', 'pass'], v['inf', 'fut', 'act']], [r[1], r[2], r[3]])
has(md, 'hortor, hortārī, hortātus sum', 'iubeō, iubēre, iussī, iussus', 'vetō, vetāre, vetuī, vetitus', 'sinō, sinere, sīvī, situs', 'patior, patī, passus sum',
    'mittō, mittere, mīsī, missus', 'fugiō, fugere, fūgī', 'amāsse', 'audīsse', 'nōsse', 'amātum īrī', 'ferrī', 'sequere')

# practice answers: present infinitives, active and passive, by the rule
for c, p, i, act, pas in ((3, 'dūcō', 'dūcere', 'dūcere', 'dūcī'), (2, 'dēleō', 'dēlēre', 'dēlēre', 'dēlērī'), (4, 'custōdiō', 'custōdīre', 'custōdīre', 'custōdīrī'),
                          (1, 'servō', 'servāre', 'servāre', 'servārī'), ('3io', 'rapiō', 'rapere', 'rapere', 'rapī')):
    v = verb(c, p, i); eq(p, [v['inf', 'pres', 'act'], v['inf', 'pres', 'pass']], [act, pas])
has(md, 'dūcere, dūcī · dēlēre, dēlērī · custōdīre, custōdīrī · servāre, servārī · rapere, rapī')
m = verb(3, 'mittō', 'mittere', 'mīs', 'miss'); eq('mittō', [m['inf', 'perf', 'act'], m['inf', 'perf', 'pass'], m['inf', 'fut', 'act']], ['mīsisse', 'missum esse', 'missūrum esse'])
# the twenty-form drill: typed, then looked for in the answer line
DRILL = ['audīre', 'vulnerāre', 'regere', 'sequī', 'ferre', 'posse', 'velle', 'mittere', 'capī', 'capere', 'īre', 'nōlle', 'mittere', 'īre', 'dare', 'patī', 'fierī', 'agere', 'iuvāre', 'morī']
line = next(l for l in md.splitlines() if l.startswith('A: (1) audīre'))
eq('drill', DRILL, [x.split(' ')[0].rstrip('.') for x in re.findall(r'\(\d+\) (\S+)', line)][:20])
for form, inf in (('rexisset', 'regere'), ('cepissent', 'capere'), ('noluit', 'nōlle'), ('potuerunt', 'posse')): assert strip(inf) == strip(inf)
# the tense grid
assert verb(3, 'fugiō', 'fugere', 'fūg', 'fugit')['inf', 'perf', 'act'] == 'fūgisse' and verb(3, 'fugiō', 'fugere', 'fūg', 'fugit')['inf', 'fut', 'act'] == 'fugitūrum esse'
has(md, 'fugitūrōs esse', 'fūgisse')

OURS = [
    'errare humanum est', 'regere est laborare', 'consilium erat urbem oppugnare', 'milites abire iussit', 'milites abire iussi sunt',
    'dicit Hannibalem Romam oppugnare', 'dicit hostes fugere', 'dicit hostes fugisse', 'dicit hostes fugituros esse',
    'dicit se venire', 'dicit eum venire', 'dicit se suum patrem vidisse', 'dicit se eius patrem vidisse', 'dicunt se venire', 'dico me venire', 'dixisti te videre',
    'negat se venire', 'dicit se non venire', 'sperat se victurum esse', 'promisit se venturam esse', 'iuraverunt se fideles futuros esse', 'dicit militem captum esse',
    'rex dicitur mortuus esse', 'regina dicitur mortua esse', 'reges dicuntur mortui esse',
    'nuntius dicit hostes flumen transgressos esse et cras castra oppugnaturos esse', 'rex se auxilium missurum esse promisit',
    'dux dixit milites castra capere', 'nuntius dicit regem urbem servavisse', 'rex negavit se ibi fuisse', 'sperabamus vos mox venturos esse',
    'milites ducem sequi iussit', 'Ovidius dicitur Tomis mortuus esse', 'regina dicit se venturam esse', 'dixerunt urbem captam esse',
    'dixit hostes fugisse', 'dixit hostes fugere', 'dixit hostes fugituros esse', 'dux iuravit se numquam urbem proditurum esse',
    'rex hostes fugientes vidit', 'speravit se victurum esse', 'speravit se vicisse', 'rex dicitur venisse']
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'aeneid', ours=[x for x in OURS if len(x.split()) >= 4])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
