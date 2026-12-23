# checks/lat.p.study.py: marks, minutes, word counts, the Roman phrases and the verbs of the chapter
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
import p15_counts as pc
md = chapter('lat.p.study')

# Paper 3: marks and minutes (FACTS 3)
A, B, C = 27, 28, 20; eq('marks', A + B + C, 75); per = 120 / 75; eq('minutes a mark', per, 1.6)
eq('minutes', [round(A * per), round(B * per), round(C * per)], [43, 45, 32]); eq('minutes total', 43 + 45 + 32, 120)
eq('short marks A', A - 5 - 15, 7); eq('short marks B', B - 5 - 15, 8)
eq('A inside', 8 + 11 + 24, 43); eq('15-mark minutes', 15 * per, 24); eq('5-mark minutes', 5 * per, 8)
eq('B short minutes', round(8 * per), 13); eq('A short minutes', round(7 * per), 11)
for s in ('| A | the Group 1 text | 27 |', '| B | the Group 2 text | 28 |', '| C | the Group 2 text | 20 |'): has(md, s)

# the texts: prescribed words (FACTS 5) and the gaps
W = {'cicero1': 2021, 'nepos': 2079, 'cicero2': 2001, 'tacitus': 1896, 'apuleius': 1998}
eq('cicero1 split', 828 + 1193, W['cicero1']); eq('nepos split', 860 + 1219, W['nepos']); eq('cicero2 split', 844 + 1157, W['cicero2'])
eq('tacitus split', 1086 + 810, W['tacitus']); eq('apuleius split', 953 + 1045, W['apuleius'])
g1 = pc.roscius_g1(); t1 = ' '.join(g1.values()); t1 = t1[t1.index('forsitan quaeratis'):]
eq('G1 words', wordcount(t1), W['cicero1'])
g2 = pc.roscius_g2(); eq('G2 words', wordcount(' '.join(g2.values())), W['cicero2'])
nep = pc.nepos(1, 13); eq('Nepos words', wordcount(' '.join(nep.values())), W['nepos'])
eq('gap', max(W.values()) - min(W.values()), 183); assert 183 / max(W.values()) < 0.09
for s in ('2,021', '2,079', '2,001', '1,896', '1,998', '183 words', 'under 9 per cent'): has(md, s)
# different forms
w, tok, d, once = pc.stats(' '.join(nep.values())); eq('nepos forms', (w, d, once), (2079, 1219, 921)); has(md, '| Nepos, *Hannibal* 1–13 | 2,079 | 1,219 | 921 |')
assert round(once / d, 2) >= 0.75, once / d     # three in four
w, tok, d, once = pc.stats(t1); assert abs(d - 1060) <= 15 and abs(once - 780) <= 20, (d, once)
has(md, 'about 1,060', 'about 780')

# a distance and the two small calculations
eq('56 miles', round(56 * 1.48), 83)
eq('weeks', round(2021 / 10), 202); eq('passages', round(2021 / 80, 1), 25.3); eq('plan words', round(2000 / 9), 222)
eq('nepos 2.4 length', wordcount(text('nepos-hannibal')['2.4']), 57)
# the spaced tests: day numbers fall on these weekdays
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def after(d0, n, w0): i = days.index(d0) + n; return days[i % 7], w0 + i // 7
eq('mon', [after('Monday', n, 1) for n in (1, 3, 7, 21)], [('Tuesday', 1), ('Thursday', 1), ('Monday', 2), ('Monday', 4)])
eq('wed', [after('Wednesday', n, 3) for n in (1, 3, 7, 21)], [('Thursday', 3), ('Saturday', 3), ('Wednesday', 4), ('Wednesday', 6)])
eq('thu', [after('Thursday', n, 5) for n in (1, 3, 7, 21)], [('Friday', 5), ('Sunday', 5), ('Thursday', 6), ('Thursday', 8)])
eq('routine minutes', 20 + 30 + 30 + 20 + 30 + 15, 145); has(md, '145 minutes'); eq('hours', round(25 * 145 / 60), 60)

# principal parts in the word lists
V = [('3io', 'cōnficiō', 'cōnficere', 'cōnfēc', 'cōnfect'), (3, 'quaerō', 'quaerere', 'quaesīv', 'quaesīt'), ('3io', 'accipiō', 'accipere', 'accēp', 'accept'),
     (3, 'petō', 'petere', 'petīv', 'petīt'), (3, 'dūcō', 'dūcere', 'dūx', 'duct'), (3, 'īnstituō', 'īnstituere', 'īnstitu', 'īnstitūt'), (2, 'removeō', 'removēre', 'remōv', 'remōt'),
     (2, 'iubeō', 'iubēre', 'iuss', 'iuss'), (3, 'occīdō', 'occīdere', 'occīd', 'occīs'), (3, 'extrahō', 'extrahere', 'extrāx', 'extract')]
for c, a, b, pf, pp in V:
    v = verb(c, a, b, pf, pp); has(md, f"{a}, {b}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}")

# Nepos 2.4 and the Cicero phrases are real; counts of the first person forms the chapter argues from
t = text('nepos-hannibal')['2.4']; fp = re.findall(r'\b(?:me|mihi)\b', strip(t)); eq('first-person oblique forms', len(fp), 4)
assert 'inquit' in t and t.count('iussit') == 1
eq('main verbs of 2.4', [w for w in ('quaesivit', 'faciam', 'adduxit', 'iussit') if w in t], ['quaesivit', 'faciam', 'adduxit', 'iussit'])
n = quotes(md, 'nepos-hannibal', 'roscius', ours=[])
assert n >= 25, n
assert not re.search(r'FACTS|COURSE|—', md), 'no file names or em dashes'
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
