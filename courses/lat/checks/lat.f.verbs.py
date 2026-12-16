# checks/lat.f.verbs.py: every verb table against the rule, the practice answers, every Roman sentence against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.verbs'); R = rows(md)

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
PS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# the dictionary entries and the infinitive endings of the conjugation table
END = {1: 'āre', 2: 'ēre', 3: 'ere', '3io': 'ere', 4: 'īre'}
for (k, v), c in zip(V.items(), (1, 2, 3, '3io', 4)):
    assert v['inf', 'pres', 'act'].endswith(END[c]) and v['pres', 'ind', 'act'][0] == k
    has(md, f"{k}, {v['inf', 'pres', 'act']}")

# the three tables of amō with English: present, imperfect, future, in that order
for k, tense in enumerate((('pres', 'ind', 'act'), ('imp', 'ind', 'act'), ('fut', 'ind', 'act'))):
    t = after(['Person', 'Latin', 'English'], 6, k)
    eq(f'amō {tense}', [r[1] for r in t], V['amō'][tense]); eq('person labels', [r[0] for r in t], PS)

# the four other verbs, three tenses each (15 columns in all with amō)
for name in ('moneō', 'regō', 'capiō', 'audiō'):
    t = after([f"{name}, {V[name]['inf', 'pres', 'act']}", 'present', 'imperfect', 'future'], 6)
    eq(f'{name} present', [r[1] for r in t], V[name]['pres', 'ind', 'act']); eq(f'{name} imperfect', [r[2] for r in t], V[name]['imp', 'ind', 'act'])
    eq(f'{name} future', [r[3] for r in t], V[name]['fut', 'ind', 'act']); eq('person labels', [r[0] for r in t], PS)

# 3rd person recognition table
t = after(['Conjugation', 'he, she, it', 'they'], 5)
for r, (k, v) in zip(t, V.items()):
    eq(f'3rd person of {k}', [v['pres', 'ind', 'act'][2], v['pres', 'ind', 'act'][5]], r[1:]); assert r[0].endswith(k)

# the tense-sign table (1st and 3rd conjugation, 1st person plural)
t = after(['Tense', 'Sign', '1st conjugation', '3rd conjugation'], 3)
for r, tense in zip(t, (('pres', 'ind', 'act'), ('imp', 'ind', 'act'), ('fut', 'ind', 'act'))):
    eq(f'sign table {tense}', [V['amō'][tense][3], V['regō'][tense][3]], r[2:])

# the person endings: every form quoted in the chapter ends as the table says
E = after(['Person', 'Ending', 'Example', 'Meaning'], 6)
eq('endings of amō', [V['amō']['pres', 'ind', 'act'][i] for i in range(6)], [e[2] for e in E])
assert [e[1].replace('*', '') for e in E] == ['-ō or -m', '-s', '-t', '-mus', '-tis', '-nt']

# the vocabulary table: conjugation by the infinitive, and the practice forms
W = [(1, 'portō', 'portāre'), (1, 'vocō', 'vocāre'), (1, 'laudō', 'laudāre'), (2, 'habeō', 'habēre'), (2, 'videō', 'vidēre'), (2, 'teneō', 'tenēre'),
     (3, 'dūcō', 'dūcere'), (3, 'mittō', 'mittere'), (3, 'scrībō', 'scrībere'), ('3io', 'faciō', 'facere'), (4, 'dormiō', 'dormīre'), (4, 'sentiō', 'sentīre')]
vt = after(['Verb', 'Meaning', 'An English word from it'], len(W))
for r, (c, a, b) in zip(vt, W):
    v = verb(c, a, b); eq(f'entry {a}', f"{v['pres', 'ind', 'act'][0]}, {v['inf', 'pres', 'act']}", r[0]); assert v['inf', 'pres', 'act'].endswith(END[c])

# practice answers
def F(c, a, b, tense, i): return verb(c, a, b)[tense][i]
ans = [F(1, 'portō', 'portāre', ('pres', 'ind', 'act'), 3), F(1, 'vocō', 'vocāre', ('pres', 'ind', 'act'), 4), F(2, 'videō', 'vidēre', ('pres', 'ind', 'act'), 2),
       F(3, 'dūcō', 'dūcere', ('pres', 'ind', 'act'), 5), F(4, 'audiō', 'audīre', ('pres', 'ind', 'act'), 1), F('3io', 'faciō', 'facere', ('pres', 'ind', 'act'), 0)]
eq('forms q1', ans, ['portāmus', 'vocātis', 'videt', 'dūcunt', 'audīs', 'faciō']); has(md, *ans)
imp = [F(2, 'habeō', 'habēre', ('imp', 'ind', 'act'), 5), F(3, 'dūcō', 'dūcere', ('imp', 'ind', 'act'), 5), F('3io', 'faciō', 'facere', ('imp', 'ind', 'act'), 5), F(4, 'sentiō', 'sentīre', ('imp', 'ind', 'act'), 5)]
eq('imperfect q2', imp, ['habēbant', 'dūcēbant', 'faciēbant', 'sentiēbant']); has(md, *imp)
fut = [F(1, 'portō', 'portāre', ('fut', 'ind', 'act'), 0), F(2, 'videō', 'vidēre', ('fut', 'ind', 'act'), 0), F(3, 'mittō', 'mittere', ('fut', 'ind', 'act'), 0), F(4, 'veniō', 'venīre', ('fut', 'ind', 'act'), 0)]
eq('future q3', fut, ['portābō', 'vidēbō', 'mittam', 'veniam']); has(md, *fut)
assert F(3, 'regō', 'regere', ('pres', 'ind', 'act'), 5) == 'regunt' and F(4, 'audiō', 'audīre', ('pres', 'ind', 'act'), 5) == 'audiunt'
infs = [verb(c, a, b)['inf', 'pres', 'act'] for c, a, b in ((2, 'teneō', 'tenēre'), (3, 'dūcō', 'dūcere'), ('3io', 'faciō', 'facere'), (4, 'sentiō', 'sentīre'), (1, 'portō', 'portāre'))]
eq('infinitives q4', infs, ['tenēre', 'dūcere', 'facere', 'sentīre', 'portāre']); has(md, *infs)
# tenses named in the quiz and the exam practice
assert F(1, 'amō', 'amāre', ('fut', 'ind', 'act'), 5) == 'amābunt' and F(1, 'amō', 'amāre', ('imp', 'ind', 'act'), 5) == 'amābant' and F(1, 'amō', 'amāre', ('pres', 'ind', 'act'), 5) == 'amant'
assert F(1, 'amō', 'amāre', ('fut', 'ind', 'act'), 3) == 'amābimus' and F(2, 'moneō', 'monēre', ('fut', 'ind', 'act'), 3) == 'monēbimus' and F(3, 'regō', 'regere', ('fut', 'ind', 'act'), 5) == 'regent'
assert F('3io', 'capiō', 'capere', ('imp', 'ind', 'act'), 5) == 'capiēbant' and F(1, 'portō', 'portāre', ('fut', 'ind', 'act'), 1) == 'portābis' and F(1, 'amō', 'amāre', ('fut', 'ind', 'act'), 3) == 'amābimus'
assert F(3, 'bibō', 'bibere', ('imp', 'ind', 'act'), 5) == 'bibēbant' and F(4, 'audiō', 'audīre', ('fut', 'ind', 'act'), 3) == 'audiēmus'
assert F(2, 'moneō', 'monēre', ('pres', 'ind', 'act'), 1) == 'monēs' and F(3, 'regō', 'regere', ('fut', 'ind', 'act'), 1) == 'regēs'
for i in (1, 2, 3, 4, 5):   # the stretch: without macrons the present of moneō equals the future of regō from the 2nd person on
    assert strip(V['moneō']['pres', 'ind', 'act'][i]).replace('mon', 'reg') == strip(V['regō']['fut', 'ind', 'act'][i])
assert F('3io', 'capiō', 'capere', ('pres', 'ind', 'act'), 5) == 'capiunt'; assert F(1, 'amō', 'amāre', ('pres', 'ind', 'act'), 2) == 'amat'
has(md, 'moneō, monēre', 'bibēbant', 'faciēbat')
assert F('3io', 'faciō', 'facere', ('imp', 'ind', 'act'), 2) == 'faciēbat'

# the Roman Latin, word for word
n = quotes(md, 'livy', 'amores', 'caesar-bg', 'met', ours=[
    'ego amo, tu non amas', 'pueri lupum spectant, sed lupus pueros non timet.', 'agricola in agro laborabat.', 'servi dominum exspectabant, et equi aquam bibebant.',
    'olim poeta in urbe habitabat.', 'amo, ami, ama, amiamo, amate, amano', 'servi agricolae aquam ad agrum portabant.', 'nauta lupum non timebat.',
    'servus dominum audiet, sed puer dormiet.', 'amat, monet, regit, capit, audit', 'amant, monent, regunt, capiunt, audiunt'])
assert n >= 8, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
