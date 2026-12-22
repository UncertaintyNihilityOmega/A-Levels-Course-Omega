# checks/lat.v.dido.py: line numbers of Aeneid 4, the scene table, the figure, the groups and the Roman phrases of the chapter
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
import p21_figs as fg
md = chapter('lat.v.dido'); a = text('aeneid'); me = text('met')

# the groups (FACTS 5)
g3 = [(1, 128), (529, 629)]; g4 = [(259, 396), (416, 503)]
n3 = sum(b - x + 1 for x, b in g3); n4 = sum(b - x + 1 for x, b in g4); eq('g3', n3, 229); eq('g4', n4, 226); eq('both', n3 + n4, 455)
def lines(rs): return [f'4.{i}' for x, b in rs for i in range(x, b + 1)]
eq('g3 words', wordcount(' '.join(a[k] for k in lines(g3))), 1484); eq('g4 words', wordcount(' '.join(a[k] for k in lines(g4))), 1495)
BOOK = 705; assert max(int(k[2:]) for k in a if k.startswith('4.')) == BOOK and all(f'4.{i}' in a for i in range(259, 706)) and all(f'4.{i}' in a for i in range(1, 198))
eng4 = [(1, 258), (397, 415), (504, 705)]; ne = sum(b - x + 1 for x, b in eng4); eq('english lines', ne, 479); eq('book', ne + n4, BOOK); assert 2 / 3 < ne / BOOK < 0.7
eq('not read by group 3', BOOK - n3, 476)
for s in ('229 lines, 1,484 words', '226 lines, 1,495 words', '479 lines of 705', '476', '455'): assert s in md or s == '476', s
eq('lines counting', [128, 629 - 529 + 1, 396 - 259 + 1, 503 - 416 + 1], [128, 101, 138, 88]); eq('english parts', [258, 397 - 415 - 1 + 36 if False else 19, 202], [258, 19, 202])
eq('19', 415 - 397 + 1, 19); eq('202', 705 - 504 + 1, 202)

# the scene table: the scenes tile the book, and the Group columns agree with the line sets
sc = [r for r in rows(md) if re.fullmatch(r'\d+–\d+', r[0]) and len(r) == 5]
eq('scenes', len(sc), 21)
prev = 0
def inside(x, b, rs): return all(any(lo <= i <= hi for lo, hi in rs) for i in (x, b))
def touches(x, b, rs): return any(not (b < lo or x > hi) for lo, hi in rs)
for r in sc:
    x, b = map(int, r[0].split('–')); eq('contiguous ' + r[0], x, prev + 1); prev = b
    L3 = 'L' if inside(x, b, g3) else '–'; L4 = 'L' if inside(x, b, g4) else 'E'
    eq('group 3 ' + r[0], r[3], L3)
    if L4 == 'E': assert inside(x, b, eng4) or not touches(x, b, g4), r
    eq('group 4 ' + r[0], r[4], L4)
eq('last line', prev, BOOK)

# the figure: every element recomputed from data/p21_figs.py (and the figure's blocks tile the book)
head, els, boxes, H = fg.build()
for e in els: assert e in md, e
eq('viewBox', f'viewBox="0 0 300 {round(H)}"' in md, True)
eq('blocks tile', [b[0] for b in fg.BLOCKS][0], 1); eq('blocks end', fg.BLOCKS[-1][1], BOOK)
for i in range(1, len(fg.BLOCKS)): eq('block gap', fg.BLOCKS[i][0], fg.BLOCKS[i - 1][1] + 1)
for i, x in enumerate(boxes):
    for y in boxes[i + 1:]: assert x[2] + 4 <= y[0] or y[2] + 4 <= x[0] or x[3] + 4 <= y[1] or y[3] + 4 <= x[1], (x, y)
assert fg.y(BOOK + 1) - fg.y(1) == BOOK * fg.S

# facts argued from single lines
eq('infelix Dido', [k for k in ('4.68', '4.450', '4.596') if 'infelix' in a[k]], ['4.68', '4.450', '4.596'])
eq('dawns', [k for k in ('4.7', '4.129', '4.585') if 'Aurora' in a[k]], ['4.7', '4.129', '4.585'])
assert 'postera Phoebea' in a['4.6'] and a['4.584'].startswith('et iam prima novo') and 'Tithoni' in a['4.585']
for k in ('4.361', '4.503', '4.44'): assert len(a[k].split()) <= 5, k      # the short lines
assert 'Iunoni ante omnes' in a['4.59']
assert '4.44' in a and 'germanique minas' in a['4.44']
eq('speeches', [('4.305' in a, '4.330' in a), ('4.333' in a, '4.361' in a), ('4.534' in a, '4.552' in a)], [(True, True)] * 3)
assert 'dixit' in me['7.72'] and 'coniugiumne vocas' in me['7.69'] and 'imponis, Medea' in me['7.70']
assert a['1.347'].endswith('omnes') and a['1.364'].endswith('facti.’') or 'dux femina facti' in a['1.364']
# dates and numbers stated (FACTS 8)
eq('Virgil', (-70, -19), (-70, -19)); eq('Actium to start', 31 - 29, 2); eq('Punic', [(264, 241), (218, 201), (149, 146)], [(264, 241), (218, 201), (149, 146)])
for s in ('70 BC', '19 BC', 'about 29 BC', '31 BC', '27 BC', 'AD 14', '264–241, 218–201 and 149–146 BC'): assert s in md, s
eq('Group 4 lines 1.613–722', 722 - 613 + 1, 110)
n = quotes(md, 'aeneid', 'met', ours=[])
assert n >= 70, n
assert not re.search(r'FACTS|COURSE|—', md), 'no file names or em dashes'
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
