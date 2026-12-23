# checks/lat.howto.py: principal parts, the puella paradigm, word-list sums, hours and both study plans, the quotation
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.howto'); R = rows(md)
def section(start, end): return md[md.index(start):md.index(end)]

# the four papers and the June 2026 boundaries
eq('marks', 100 + 50 + 75 + 75, 300); has(md, 'A* 238 and A 193')
# AS list: 5 words a day, 6 days a week
eq('weeks for the list', 840 // (5 * 6), 28); eq('exact', 840 % 30, 0); has(md, 'about 840 entries', '28 weeks')
# principal parts, each built by the rule
for conj, p1, inf, perf, sup in ((1, 'amō', 'amāre', 'amāv', 'amāt'), (2, 'videō', 'vidēre', 'vīd', 'vīs'), (3, 'mittō', 'mittere', 'mīs', 'miss'),
                                  (3, 'pōnō', 'pōnere', 'posu', 'posit'), ('3io', 'capiō', 'capere', 'cēp', 'capt'), (4, 'audiō', 'audīre', 'audīv', 'audīt')):
    v = verb(conj, p1, inf, perf, sup)
    has(md, f'*{p1}, {inf}, {perf}ī, {sup}us*')
    assert v[('perf', 'ind', 'act')][0] == perf + 'ī', (p1, v[('perf', 'ind', 'act')])
has(md, '*ferō, ferre, tulī, lātus*', '*rēx, rēgis (m)*')   # ferō is irregular (Allen and Greenough 200)
# the paradigm table
n = noun('puella', 'puellae', 'f')
want = {r[0]: (r[1].strip('*'), r[2].strip('*')) for r in R if r[0] in ('Nominative', 'Accusative', 'Genitive', 'Dative', 'Ablative')}
for label, c in (('Nominative', 'nom'), ('Accusative', 'acc'), ('Genitive', 'gen'), ('Dative', 'dat'), ('Ablative', 'abl')):
    eq(label, (n[('sg', c)], n[('pl', c)]), want[label])
# hours: the block table adds to 325, and the course times it quotes come from the chapter headers
def top(*ids):
    t = 0
    for i in ids:
        s = re.search(r'^@time (.*)$', chapter(i), re.M).group(1); t += float(re.findall(r'\d+', s)[-1])
    return t
import json
C = json.loads((ROOT / 'course.json').read_text(encoding='utf-8'))['chapters']
grp = lambda g: [c['id'] for c in C if c['group'] == g]
eq('foundations hours', top(*grp('Foundations')), 52); eq('grammar hours', top(*grp('Grammar')), 76); eq('literature skills', top(*grp('Literature skills')), 21)
eq('unseen', top('lat.s.method', 'lat.s.unseenprose', 'lat.s.scansion', 'lat.s.unseenverse'), 22); eq('composition', top('lat.s.composition', 'lat.s.composition2'), 14)
pmax = top('lat.p.study', 'lat.p.roscius', 'lat.p.roscius1a', 'lat.p.roscius1b') , top('lat.p.apuleius1', 'lat.p.apuleius2', 'lat.p.apuleius3')
pmin = top('lat.p.study', 'lat.p.nepos1', 'lat.p.nepos2'), top('lat.p.tacitus1', 'lat.p.tacitus2', 'lat.p.tacitus3')
assert sum(pmin) <= 55 <= sum(pmax), (pmin, pmax)
vbase = top('lat.v.study', 'lat.v.dido')
g3 = (top('lat.v.aeneid1a', 'lat.v.aeneid1b'), top('lat.v.tibullus1', 'lat.v.tibullus2'))
g4 = (top('lat.v.aeneid2a', 'lat.v.aeneid2b', 'lat.v.aeneid3'), top('lat.v.lucretius1', 'lat.v.lucretius2', 'lat.v.lucretius3'), top('lat.v.ovid1', 'lat.v.ovid2', 'lat.v.ovid3'))
assert vbase + min(g3) + min(g4) <= 60 <= vbase + max(g3) + max(g4), (vbase, g3, g4)
eq('guides', top('lat.x.paper1', 'lat.x.paper2', 'lat.x.paper3', 'lat.x.paper4'), 12); eq('mocks', 1.75 + 1.25 + 2 + 2, 7); eq('exam block', 12 + 7 + 4, 23)
hours = [r for r in R if len(r) == 2 and r[1].isdigit()]
table = {a: int(b) for a, b in hours}
eq('total', sum(v for k, v in table.items() if k != 'Total'), table['Total']); eq('325', table['Total'], 325)
# the plans: week ranges join up, each row fits its weeks, linked chapters give the row's hours, and the totals agree
def plan(block, rate, first, last, spare=1):
    rs = [r for r in rows(block) if re.match(r'\d+(–\d+)?$', r[0])]
    nxt = first; tot = 0
    for r in rs:
        a, _, b = r[0].partition('–'); a = int(a); b = int(b or a); eq(f'weeks join at {r[0]}', a, nxt); nxt = b + 1
        h = int(r[-1]); tot += h
        assert h <= rate * (b - a + 1) + spare, (r, rate * (b - a + 1))
    eq('last week', nxt - 1, last); return tot, rs
def linked(rs):   # rows that name whole chapters by link: hours = the upper study times
    for r in rs:
        ids = re.findall(r'\(#(lat\.[a-z]+\.[a-z0-9]+)\)', r[1])
        if not ids: continue
        eq(f'hours in week {r[0]}', top(*ids) + (2 if 'Start here' in r[1] else 0), int(r[-1]))
f, rf = plan(section('**Year 1, weeks 1–11', '**Year 1, weeks 12–27'), 5, 1, 11, 2); linked(rf)
g, rg = plan(section('**Year 1, weeks 12–27', '**Year 1, weeks 28–36'), 5, 12, 27, 2); linked(rg)
u, ru = plan(section('**Year 1, weeks 28–36', '**Year 2: the texts'), 5, 28, 36); linked(ru)
y2, _ = plan(section('**Year 2: the texts', 'On top of these hours'), 5, 1, 31, 2)
eq('foundations weeks', f, 54); eq('grammar weeks', g, 76); eq('skills weeks', u, 22 + 21)
eq('two-year hours', f + g + u + y2, 325)
one, _ = plan(section('## A one-year plan', ':::tip A week that works'), 9, 1, 39, 1); eq('one-year hours', one, 325)
eq('session minutes', sum(int(r[0]) for r in rows(section('## A 45-minute session', 'If you only have')) if r[0].isdigit()), 45)
eq('unseen paper share', round(100 / 300 * 100), 33)
n_q = quotes(md, 'livy')
print(f'ok: principal parts and paradigm by rule, 325 hours in both plans, {n_q} Roman phrase checked, {wordcount(md)} words in the file')
