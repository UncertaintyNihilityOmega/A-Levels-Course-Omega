# checks/lat.x.mock3.py: paper totals, part marks, passages whole against data/texts, point lists and quotations
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.x.mock3')

for head in ('@level mock', '@time 2 h', '@total 75', '@answer 3'):
    assert head in md.splitlines(), head

# --- questions: parts add to the question, section totals, one from each section = 75
tries = re.findall(r'^:::try\n(.*?)^:::$', md, re.S | re.M)
eq('questions', len(tries), 8)
totals = [int(re.match(r'Q: \[(\d+) marks\]', t).group(1)) for t in tries]
eq('question totals', totals, [27, 27, 28, 28, 28, 20, 20, 20])
eq('one from each section', totals[0] + totals[2] + totals[5], 75)
words = {2: 'Two', 3: 'Three', 5: 'Five', 15: 'Fifteen'}
for n, t in enumerate(tries[:5], 1):
    q, a = t.split('\nA: ', 1)
    parts = [(p, int(m)) for p, m in re.findall(r'^\(([a-e])\) .*\*\*\[(\d+)\]\*\*$', q, re.M)]
    eq(f'Q{n} parts', ''.join(p for p, _ in parts), 'abcde')
    eq(f'Q{n} sum', sum(m for _, m in parts), totals[n - 1])
    eq(f'Q{n} short marks', sum(m for _, m in parts[:3]), totals[n - 1] - 5 - 15)
    eq(f'Q{n} translation and long', [m for _, m in parts[3:]], [5, 15])
    for p, m in parts:
        eq(f'Q{n}({p}) scheme heading', bool(re.search(rf'\*\*\({p}\) {words[m]} marks', a)), True)
    assert '**5/5**' in a, f'Q{n}: no marked translation'
    pts = [int(x) for x in re.findall(r'^(\d+)\. ', a, re.M)]
    eq(f'Q{n} points numbered', pts, list(range(1, len(pts) + 1)))
    assert 8 <= len(pts) <= 12, (n, len(pts))
    for lv in ('Level 3 (7–9)', 'Level 4 (10–12)', 'Level 5 (13–15)'):
        assert lv in a, (n, lv)
for n, t in enumerate(tries[5:], 6):
    assert 'AO2 10' in t and 'AO3 10' in t, n
    for s in ('12 marks', '16 marks', 'Level 5 (17–20)', 'Level 3 (9–12)'):
        assert s in t, (n, s)
eq('essay AO', 10 + 10, 20)
eq('AO2 over the paper', (27 - 15) + (28 - 15) + 10, 35); eq('AO3 over the paper', 15 + 15 + 10, 40)
# the model answers stand inside the mark schemes (A:), so the page hides them until Finish
eq('model answers', [sum('**A Level 5 answer to part (e).**' in t.split('\nA: ', 1)[1] for t in tries), sum('**A Level 5 essay on this title.**' in t.split('\nA: ', 1)[1] for t in tries)], [1, 1]); assert ':::eg' not in md
boundary = {'mock3': '**A\\*** 65, **A** 51, **B** 44, **C** 37, **D** 30, **E** 24', 'mock4': '**A\\*** 61, **A** 50, **B** 43, **C** 37, **D** 31, **E** 24'}
assert boundary[Path(__file__).stem[-5:]] in md
eq('time plan', 40 + 45 + 35, 120); has(md, '40 minutes on Section A, 45 on Section B and 35 on the essay')
eq('marks of model 1(e)', int(re.search(r'Level 5, (\d+)/15', md).group(1)), 14)
eq('marks of model essay', int(re.search(r'Level 5, (\d+)/20', md).group(1)), 18)

# --- passages printed whole and nothing added
blocks, cur = [], None
for l in md.splitlines():
    if l.startswith('> **'): cur = []; blocks.append(cur)
    elif l.startswith('> ') and cur is not None: cur.append(re.sub(r'^> |<sup>.*?</sup>|\\$', '', l))
    else: cur = None
got = [_norm(' '.join(b)) for b in blocks]
R, N, T, A = text('roscius'), text('nepos-hannibal'), text('annals'), text('apuleius')
start = N['2.3'].index('tempore dato')
ap = A['6.18'] + ' ' + A['6.19']
ap = ap[ap.index('nec mora, cum ad flumen'):ap.index('contingere fas est') + len('contingere fas est')]
want = [R['18'] + ' ' + R['19'], ' '.join([N['2.3'][start:], N['2.4'], N['2.5'], N['2.6']]), R['50'] + ' ' + R['51'], T['14.32'], ap]
eq('passages', len(got), 5)
for i, (g, w) in enumerate(zip(got, want), 1):
    assert g == _norm(w), f'passage {i} is not the text'
assert 100 < len(ap.split()) < 150, len(ap.split())     # the package asks for about 130 words
n = quotes(md, 'roscius', 'roscius-en', 'nepos-hannibal', 'annals', 'apuleius', 'apuleius-en')
print(f'ok: 27 + 28 + 20 = 75, five passages whole, {n} Roman phrases checked, {wordcount(md)} words in the file')
