# checks/lat.overview.py: paper and objective totals, June 2026 boundaries, every chapter linked, study hours
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.overview'); R = rows(md)
C = json.loads((ROOT / 'course.json').read_text(encoding='utf-8'))
def row(first): return next(r for r in R if r[0] == first)

# papers: 100 + 50 + 75 + 75 = 300; 1h45 + 1h15 + 2h + 2h = 7h
P = [r for r in R if len(r) == 5 and r[0][:1] in '1234' and r[0][1:2] == ' ']
eq('paper marks', [int(r[2]) for r in P], [100, 50, 75, 75]); eq('total', sum(int(r[2]) for r in P), int(row('Total')[2]))
eq('weights', [r[3] for r in P], ['33%', '17%', '25%', '25%']); eq('minutes', 105 + 75 + 120 + 120, 7 * 60)
ao = [int(row(k)[2]) for k in ('AO1', 'AO2', 'AO3')]; eq('objectives', ao, [150, 70, 80]); eq('objective total', sum(ao), 300)
# June 2026 boundaries (FACTS 2)
B = {'A*': (75, 37, 65, 61, 238), 'A': (60, 32, 51, 50, 193), 'B': (53, 28, 44, 43, 168), 'C': (46, 24, 37, 37, 144), 'D': (39, 20, 30, 31, 120), 'E': (32, 16, 24, 24, 96)}
table = [r for r in R if len(r) == 5 and r[1].isdigit() and r[0][:1] in 'ABCDE']
eq('boundary grades', [r[0] for r in table], ['A', 'A', 'B', 'C', 'D', 'E'])       # rows() strips the asterisk of A*
for r, k in zip(table, B): eq(k, tuple(int(x) for x in r[1:]), B[k][:4]); assert f'{k} {B[k][4]}' in md, k
assert 0.75 < 238 / 300 < 0.80
# 78 chapters, each linked, and no link to an id that is not in course.json (apart from the Italian course)
ids = [c['id'] for c in C['chapters']]; eq('chapter count', len(ids), 78)
linked = re.findall(r'\]\(#([a-z0-9.]+)\)', md)
assert not set(ids) - set(linked), set(ids) - set(linked)
eq('outside links', sorted(set(linked) - set(ids)), ['ita.f.words'])
# the lists use the chapter titles of course.json in the four unbroken groups
for c in C['chapters']:
    if c['group'] in ('Foundations', 'Grammar', 'Language skills', 'Literature skills'): assert f"[{c['title']}](#{c['id']})" in md, c['id']
# the study-hours claim: Foundations, Grammar, skills (with either Paper 2 section) and one text from each group
def hours(cid):
    t = re.search(r'^@time (.*)$', chapter(cid), re.M).group(1); n = [int(x) for x in re.findall(r'\d+', t)]
    return n[0], n[-1]
def add(ids_): return tuple(map(sum, zip(*(hours(i) for i in ids_))))
core = [c['id'] for c in C['chapters'] if c['group'] in ('Foundations', 'Grammar', 'Literature skills')] + ['lat.s.method', 'lat.s.unseenprose', 'lat.s.scansion', 'lat.s.unseenverse', 'lat.p.study', 'lat.v.study']
texts = ['lat.p.nepos1', 'lat.p.nepos2', 'lat.p.tacitus1', 'lat.p.tacitus2', 'lat.p.tacitus3', 'lat.v.tibullus1', 'lat.v.tibullus2', 'lat.v.lucretius1', 'lat.v.lucretius2', 'lat.v.lucretius3']
lo = add(core + texts + ['lat.s.comprehension'])[0]; hi = add(core + texts + ['lat.s.composition', 'lat.s.composition2'])[1]
assert 240 <= lo and hi <= 310, (lo, hi)
assert 3 <= lo / 78 and hi / 78 <= 4, (lo, hi)                 # class and study time; with practice papers, about four or five hours a week
print(f'ok: 78 chapters linked, 300 marks, {lo}-{hi} hours on a typical route, {wordcount(md)} words in the file')
