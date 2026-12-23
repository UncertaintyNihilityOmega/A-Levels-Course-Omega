# checks/lat.x.paper4.py: paper totals, time plans, grids, rehearsal marks, passages, scansion and quotations against data/texts
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.x.paper4'); R = rows(md)

# the paper: 27 + 28 + 20 = 75, split into AO2 and AO3
eq('section marks', 27 + 28 + 20, 75); has(md, '27 + 28 + 20 = 75')
eq('AO2', (27 - 15) + (28 - 15) + 10, 35); eq('AO3', 15 + 15 + 10, 40)
eq('short marks A', 27 - 5 - 15, 7); eq('short marks B', 28 - 5 - 15, 8); has(md, 'about 7 marks in Section A and 8 in Section B')
eq('by marks', [round(m * 120 / 75) for m in (27, 28, 20)], [43, 45, 32]); has(md, 'about 43 minutes, Section B 45 and the essay 32')
# June 2026 boundaries
has(md, 'A* 61, A 50, B 43, C 37, D 31 and E 24'); eq('A* per cent', round(61 / 75 * 100), 81)
# time plans add up
plan = {r[0]: r[1:] for r in R if len(r) >= 2 and r[0].startswith(('Section A: Group', 'Section B: Group', 'Section C: essay'))}
eq('paper plan rows', [int(v[0]) for v in plan.values()], [40, 45, 35]); eq('paper plan', sum(int(v[0]) for v in plan.values()), 120)
parts = [r for r in R if r[0] in ('5-mark translation', 'Short questions', '15-mark question (4 plan, the rest write and check)')]
eq('inside A', sum(int(r[1]) for r in parts), 40); eq('inside B', sum(int(r[2]) for r in parts), 45)
eq('essay minutes', 5 + 27 + 3, 35)
eq('clock', [f'{(14*60+t)//60}:{(14*60+t)%60:02d}' for t in (40, 85, 90, 120)], ['14:40', '15:25', '15:30', '16:00']); has(md, '14:40, 15:25, 15:30 and 16:00')
for t in ('13–15', '10–12', '7–9', '4–6', '1–3', '17–20', '13–16', '9–12', '5–8', '1–4'): has(md, t)
# rehearsal marks
names = ['Aeneid 4.20–30: translation', 'Tibullus 1.2.67–80: translation', 'Aeneid 4.441–449: translation', 'Lucretius 1.62–79: translation', 'Ovid 7.74–88: translation']
for n in names:
    a = md.index(':::try ' + n); b = md.index('\n:::', a + 5)
    m = [int(x) for x in re.findall(r'Q: \[(\d+) marks\]', md[a:b])]
    assert m[0] == 5 and 2 <= len(m) - 1 <= 3 and all(1 <= x <= 5 for x in m[1:]), (n, m)
eq('15-mark questions', md.count('**The 15-mark question.**'), 5)
eq('essay titles', len(re.findall(r'\*\*An essay title for', md)), 3)
# every line of every rehearsal passage is printed, and the line numbers exist
blocks = ' '.join(re.sub(r'<sup>.*?</sup>|^> |\\$', ' ', l) for l in md.splitlines() if l.startswith('> ') and not l.startswith('> **'))
B = _norm(blocks)
for src, pre, a, b in (('aeneid', '4.', 20, 30), ('tibullus', '1.2.', 67, 80), ('aeneid', '4.', 441, 449), ('lucretius', '1.', 62, 79), ('met', '7.', 74, 88)):
    T = text(src)
    for i in range(a, b + 1): assert _norm(T[f'{pre}{i}']) in B, f'{src} {pre}{i} not printed'
# metre claims
assert_scan('pallentēs umbrās Erebī noctemque profundam', 'SSDSD')
assert_scan('īnsideat celerī cōnspiciendus equō', 'DD|DD', 'pent')
n = quotes(md, 'aeneid', 'tibullus', 'lucretius', 'met')
print(f'ok: 27 + 28 + 20 = 75, 40 + 45 + 35 = 120, five rehearsals, two lines scanned, {n} Roman phrases checked, {wordcount(md)} words in the file')
# the English part of each Group 4 text is longer than its Latin part (lines)
latin = 138 + 88; aeneid_english = (722 - 613 + 1) + (705 - latin)
assert aeneid_english > latin and 796 - 224 > 224 and 865 - 227 > 227
