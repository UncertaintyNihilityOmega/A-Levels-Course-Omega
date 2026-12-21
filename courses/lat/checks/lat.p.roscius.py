# checks/lat.p.roscius.py: dates, money, distances, the Roman phrases and the word list of the chapter
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.p.roscius'); R = text('roscius')

# the money (FACTS 8): sexagiens = 60 x 100,000; price 2,000
value = 60 * 100_000; price = 2_000
eq('value', value, 6_000_000); eq('ratio', value // price, 3_000); has(md, '6,000,000', '3,000', '2,000')
# the messenger (section 19): 56 Roman miles, 1.48 km each; ten hours
km = 56 * 1.48; eq('km', round(km), 83); eq('km an hour', round(km / 10, 1), 8.3); eq('miles an hour', 56 / 10, 5.6); has(md, '5.6 miles an hour', '8.3 km an hour')
# ages and years (Cicero born 106 BC, trial 80 BC, consul 63 BC)
eq('age at trial', 106 - 80, 26); eq('years to consulship', 80 - 63, 17)
eq('farms left', 13 - 3, 10)
# the speech: the parts tile sections 1-154 exactly
parts = [(1, 14), (15, 29), (30, 36), (37, 82), (83, 121), (122, 142), (143, 154)]
for (a, b), (c, d) in zip(parts, parts[1:]): eq(f'{b}+1', b + 1, c)
eq('first', parts[0][0], 1); eq('last', parts[-1][1], 154); has(md, '154 sections')
# the bars of the figure: the x positions of the parts follow section numbers (scale 220/154 from x = 112)
K = 220 / 154; xs = lambda a: round(112 + (a - 1) * K, 1); xe = lambda b: round(112 + b * K, 1)
eq('E', (xs(1), round(xe(14) - xs(1), 1)), (112.0, 20.0)); eq('A1', (xs(37), round(xe(82) - xs(37), 1)), (163.4, 65.7)); eq('P', (xs(143), round(xe(154) - xs(143), 1)), (314.9, 17.1))
eq('G1 Latin', (xs(5), round(xe(29) - xs(5), 1)), (117.7, 35.7)); eq('G2 Latin a', (xs(29), round(xe(32) - xs(29), 1)), (152.0, 5.7)); eq('G2 Latin b', (xs(37), round(xe(57) - xs(37), 1)), (163.4, 30.0))
eq('English b', (xs(58), round(xe(78) - xs(58), 1)), (193.4, 30.0))
for s in ('x="117.7" y="74" width="35.7"', 'x="163.4" y="28" width="65.7"', 'x="193.4" y="126" width="30.0"'): has(md, s)

# the four references in the exam years line and the prescribed sections are all present in the data
for k in [str(i) for i in range(5, 30)] + [str(i) for i in list(range(29, 33)) + list(range(37, 58))]: assert k in R, k
# real names in the speech
t = strip(' '.join(R.values()))
for w in ('chrysogon', 'erucius', 'fanni', 'capito', 'magnus', 'glaucia', 'volaterras', 'caeciliam', 'ameri'): assert w in t, w

# the word list: forty entries, four groups of ten, verbs with the right principal parts
W = md[md.index('## Words: forty for the speech'):md.index('English has inherited many')]
groups = re.findall(r'^\*\*(Law and court|Crime|Politics and people|Property and money)\.\*\* (.+)$', W, flags=re.M)
eq('groups', [g[0] for g in groups], ['Law and court', 'Crime', 'Politics and people', 'Property and money'])
counts = [len(g[1].split(' · ')) for g in groups]; eq('entries', counts, [10, 10, 10, 10]); eq('forty', sum(counts), 40)
V = [(3, 'occīdō', 'occīdere', 'occīd', 'occīs'), (1, 'iugulō', 'iugulāre', 'iugulāv', 'iugulāt'), (3, 'prōscrībō', 'prōscrībere', 'prōscrīps', 'prōscrīpt'),
     (3, 'vendō', 'vendere', 'vendid', 'vendit'), (2, 'possideō', 'possidēre', 'possēd', 'possess')]
for c, a, b, pf, pp in V:
    v = verb(c, a, b, pf, pp); has(md, f"{a}, {b}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}")
# section 20 words list: verbs
for c, a, b, pf, pp in ((3, 'gerō', 'gerere', 'gess', 'gest'), (3, 'tangō', 'tangere', 'tetig', 'tāct')):
    v = verb(c, a, b, pf, pp); has(md, f"{a}, {b}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}")
# the passage of section 20 is printed whole, and every prescribed line quoted is real
has(md, 'perfacile hunc hominem incautum et rusticum et Romae ignotum de medio tolli posse')
n = quotes(md, 'roscius', ours=[])
assert n >= 30, n
assert not re.search(r'FACTS|COURSE|—', md), 'no file names or em dashes'
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
