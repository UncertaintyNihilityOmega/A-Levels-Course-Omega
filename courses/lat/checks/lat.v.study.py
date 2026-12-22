# checks/lat.v.study.py: marks, minutes, line and word counts, forms, scansions, principal parts and the Roman phrases of the chapter
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
import p15_counts as pc
md = chapter('lat.v.study')

# Paper 4: marks, minutes, boundaries (FACTS 2, 3)
A, B, C = 27, 28, 20; eq('marks', A + B + C, 75); per = 120 / 75; eq('minutes a mark', per, 1.6)
eq('minutes', [round(A * per), round(B * per), round(C * per)], [43, 45, 32]); eq('minutes total', 43 + 45 + 32, 120)
eq('5-mark minutes', 5 * per, 8); eq('15-mark minutes', 15 * per, 24)
for s in ('| A | the Group 3 text | 27 |', '| B | the Group 4 text | 28 |', '| C | the Group 4 text | 20 |', '35 marks of AO2 and 40 of AO3'): assert s in md, s
eq('AO', 35 + 40, 75)
bd = {'A*': 61, 'A': 50, 'B': 43, 'C': 37}; pct = {k: round(100 * v / 75) for k, v in bd.items()}
eq('percent', pct, {'A*': 81, 'A': 67, 'B': 57, 'C': 49})
assert '| Marks out of 75 | 61 | 50 | 43 | 37 |' in md and '| Per cent | 81% | 67% | 57% | 49% |' in md
assert 'about four marks in every five' in md and 0.78 < 61 / 75 < 0.82

# the five texts: lines, words, forms (FACTS 5)
a = text('aeneid'); tb = text('tibullus'); lu = text('lucretius'); me = text('met')
def rng(t, lo, hi, pre=''): return [f'{pre}{i}' for i in range(lo, hi + 1) if f'{pre}{i}' in t]
g3 = rng(a, 1, 128, '4.') + rng(a, 529, 629, '4.'); g4 = rng(a, 259, 396, '4.') + rng(a, 416, 503, '4.')
eq('g3 lines', (128 - 1 + 1) + (629 - 529 + 1), 229); eq('g4 lines', (396 - 259 + 1) + (503 - 416 + 1), 226)
eq('g3 present', len(g3), 229); eq('g4 present', len(g4), 226)
sets = {'g3': ' '.join(a[k] for k in g3), 'g4': ' '.join(a[k] for k in g4), 'tib': ' '.join(tb.values()),
        'luc': ' '.join(lu.values()), 'ovid': ' '.join(me[f'7.{i}'] for i in range(1, 228))}
want = {'g3': (1484, 1098, 912), 'g4': (1495, 1041, 855), 'tib': (1539, 1013, 814), 'luc': (1433, 890, 683), 'ovid': (1466, 1094, 932)}
for k, s in sets.items():
    w, tok, d, once = pc.stats(s); eq('stats ' + k, (w, d, once), want[k])
eq('tibullus lines', len(tb), 235); eq('tibullus numbered', 100 + 76 + 60 - 1, 235); assert '1.2.26' not in tb
eq('lucretius lines', len(lu), 224); eq('ovid lines', len([k for k in me if re.fullmatch(r'7\.\d+', k) and int(k[2:]) <= 227]), 227)
ws = [v[0] for v in want.values()]; eq('gap', max(ws) - min(ws), 106); assert 106 / max(ws) < 0.07
eq('lines of book', 229 + 226, 455); assert max(int(k.split('.')[1]) for k in a if k.startswith('4.')) == 705
for s in ('1,484', '1,539', '1,495', '1,433', '1,466', '106 words', 'under 7 per cent', '455 lines of the 705', '| Tibullus | 1,539 | 1,013 | 814 |', '| Lucretius 1 | 1,433 | 890 | 683 |',
          '| Ovid, *Metamorphoses* 7 | 1,466 | 1,094 | 932 |', '| Virgil, *Aeneid* 4 (Group 3) | 1,484 | 1,098 | 912 |', '| Virgil, *Aeneid* 4 (Group 4) | 1,495 | 1,041 | 855 |'): assert s in md, s
assert round(932 / 1094, 2) >= 0.85 and 0.75 < 683 / 890 < 0.78   # six in seven; about three in four

# the plan: passages and hours
eq('passages', round(229 / 12), 19); eq('lines a week', round(229 / 8), 29); eq('hours', 19 * 150 / 60, 47.5); eq('hours a week', round(47.5 / 8, 1), 5.9)
eq('routine', 20 + 30 + 30 + 20 + 30 + 20, 150); eq('words a week', round(1500 / 9), 167)
eq('Q words', round(229 / 12, 1), 19.1); eq('Q lines', round(229 / 8, 1), 28.6)

# scansions argued from
assert_scan('vulnus alit vēnīs, et caecō carpitur ignī', 'DSSSD'); assert_scan('sed moriāmur ait: sīc, sīc iuvat īre sub umbrās', 'DDSDD')
for pat, n_s in (('DSSSD', 3), ('DDSDD', 1)): eq('spondees ' + pat, pat.count('S'), n_s)
eq('dactyls 4.660', 'DDSDD'.count('D'), 4)

# principal parts in the word lists
V = [(1, 'iuvō', 'iuvāre', 'iūv', 'iūt'), (3, 'ūrō', 'ūrere', 'uss', 'ust'), ('3io', 'coniciō', 'conicere', 'coniēc', 'coniect'), (3, 'fīgō', 'fīgere', 'fīx', 'fīx'),
     (3, 'agō', 'agere', 'ēg', 'āct'), ('3io', 'cupiō', 'cupere', 'cupīv', 'cupīt'), (3, 'āvertō', 'āvertere', 'āvert', 'āvers'), ('3io', 'labefaciō', 'labefacere', 'labefēc', 'labefact'),
     (3, 'exstruō', 'exstruere', 'exstrūx', 'exstrūct'), (3, 'premō', 'premere', 'press', 'press')]
for c, x, y, pf, pp in V:
    v = verb(c, x, y, pf, pp); has(md, f"{x}, {y}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}")

# the -es accusatives, the half lines and the facts about single lines
eq('4.59', 'omnes' in a['4.59'] and 'ante omnes' in a['4.59'], True); assert a['4.173'].endswith('urbes -') or 'per urbes' in a['4.173']
assert 'ocius omnes' in a['4.294'] and 'imperio laeti parent' in a['4.295']
assert 'est mollis flamma medullas' in a['4.66'] and 'olli' in a['4.105'] and 'accingier' in a['4.493'] and 'extinxem' in a['4.606']
assert 'imposuere' in a['4.418'] and 'divum' in a['4.396'] and 'ora' in a['4.499']
assert a['4.80'].startswith('post, ubi digressi') and a['4.83'].startswith('incubat')
assert a['4.74'].startswith('nunc media Aenean') and a['4.77'].startswith('nunc eadem')
eq('Medea speech', ('frustra, Medea, repugnas' in me['7.11']  or 'frustra' in me['7.11'], 'dixit' in me['7.72']), (True, True))
n = quotes(md, 'aeneid', 'tibullus', 'lucretius', 'met', ours=[])
assert n >= 40, n
assert not re.search(r'FACTS|COURSE|—', md), 'no file names or em dashes'
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
