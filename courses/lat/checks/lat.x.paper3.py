# checks/lat.x.paper3.py: paper totals, time plans, grids, rehearsal marks, passages and quotations against data/texts
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.x.paper3'); R = rows(md)
def section(start, end): return md[md.index(start):md.index(end)]

# the paper: 27 + 28 + 20 = 75, split into AO2 and AO3
eq('section marks', 27 + 28 + 20, 75); has(md, '27 + 28 + 20 = 75')
eq('AO2', (27 - 15) + (28 - 15) + 10, 35); eq('AO3', 15 + 15 + 10, 40)
eq('short marks A', 27 - 5 - 15, 7); eq('short marks B', 28 - 5 - 15, 8); has(md, 'about 7 marks in Section A and 8 in Section B')
# minutes by marks: 1.6 a mark
eq('by marks', [round(m * 120 / 75) for m in (27, 28, 20)], [43, 45, 32]); has(md, 'about 43 minutes, Section B 45 and the essay 32')
# June 2026 boundaries
has(md, 'A* 65, A 51, B 44, C 37, D 30 and E 24'); eq('A* per cent', round(65 / 75 * 100), 87)
# time plans add up
plan = {r[0]: r[1:] for r in R if len(r) >= 2 and r[0].startswith(('Section A: Group', 'Section B: Group', 'Section C: essay'))}
eq('paper plan', sum(int(v[0]) for v in plan.values()), 120); eq('paper plan rows', [int(v[0]) for v in plan.values()], [40, 45, 35])
parts = [r for r in R if r[0] in ('5-mark translation', 'Short questions', '15-mark question (4 plan, the rest write and check)')]
eq('inside A', sum(int(r[1]) for r in parts), 40); eq('inside B', sum(int(r[2]) for r in parts), 45)
eq('essay minutes', 5 + 27 + 3, 35)
eq('clock', [f'{(9*60+t)//60}:{(9*60+t)%60:02d}' for t in (40, 85, 90, 120)], ['9:40', '10:25', '10:30', '11:00']); has(md, '9:40, 10:25, 10:30 and 11:00')
# the grids
for t in ('13–15', '10–12', '7–9', '4–6', '1–3', '17–20', '13–16', '9–12', '5–8', '1–4'): has(md, t)
# rehearsal marks: every try has one 5-mark translation and 2 or 3 short questions of 1 to 5 marks
names = ['Cicero 9–10: translation', 'Nepos: translation', 'Cicero 30–31: translation', 'Tacitus 14.37: translation', 'Apuleius 6.12: translation']
for n in names:
    a = md.index(':::try ' + n); b = md.index('\n:::', a + 5)
    m = [int(x) for x in re.findall(r'Q: \[(\d+) marks\]', md[a:b])]
    assert m[0] == 5 and 2 <= len(m) - 1 <= 3 and all(1 <= x <= 5 for x in m[1:]), (n, m)
eq('15-mark questions', md.count('**The 15-mark question.**'), 5)
eq('essay titles', len(re.findall(r'\*\*An essay title for', md)), 3)
# every section of every rehearsal passage is printed whole
blocks = ' '.join(re.sub(r'<sup>.*?</sup>|^> |\\$', ' ', l) for l in md.splitlines() if l.startswith('> ') and not l.startswith('> **'))
B = _norm(blocks)
for src, keys in (('roscius', ['9', '10', '30', '31']), ('nepos-hannibal', ['9.2', '9.3', '9.4', '10.4', '10.5']), ('annals', ['14.37']), ('apuleius', ['6.12'])):
    T = text(src)
    for k in keys: assert _norm(T[k]) in B, f'{src} {k} not printed whole'
n = quotes(md, 'roscius', 'nepos-hannibal', 'annals', 'apuleius')
print(f'ok: 27 + 28 + 20 = 75, 40 + 45 + 35 = 120, five rehearsals, {n} Roman phrases checked, {wordcount(md)} words in the file')
