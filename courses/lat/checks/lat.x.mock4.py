# checks/lat.x.mock4.py: paper totals, part marks, passages whole against data/texts (editors' order), line markers, quotations
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
import latlib
from latlib import *
from latlib import _norm
md = chapter('lat.x.mock4')
_text = latlib.text
def editorial(name):                     # editors print Lucretius 1.15 before 1.14
    d = _text(name)
    if name != 'lucretius': return d
    keys = list(d); i = keys.index('1.14'); keys[i], keys[i + 1] = keys[i + 1], keys[i]
    return {k: d[k] for k in keys}
latlib.text = editorial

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
# the model answers stand inside the mark schemes (A:), so the page hides them until Finish
eq('model answers', [sum('**A Level 5 answer to part (e).**' in t.split('\nA: ', 1)[1] for t in tries), sum('**A Level 5 essay on this title.**' in t.split('\nA: ', 1)[1] for t in tries)], [1, 1]); assert ':::eg' not in md
boundary = {'mock3': '**A\\*** 65, **A** 51, **B** 44, **C** 37, **D** 30, **E** 24', 'mock4': '**A\\*** 61, **A** 50, **B** 43, **C** 37, **D** 31, **E** 24'}
assert boundary[Path(__file__).stem[-5:]] in md
eq('time plan', 40 + 45 + 35, 120); has(md, '40 minutes on Section A, 45 on Section B and 35 on the essay')
eq('marks of model 3(e)', int(re.search(r'Level 5, (\d+)/15', md).group(1)), 14)
eq('marks of model essay', int(re.search(r'Level 5, (\d+)/20', md).group(1)), 18)

# --- passages printed whole, in the editors' order, with line markers
passages, cur = [], None
for l in md.splitlines():
    if l.startswith('> **'): cur = []; passages.append(cur)
    elif l.startswith('> ') and cur is not None: cur.append(l)
    else: cur = None
spec = [('aeneid', [f'4.{i}' for i in range(534, 553)]),
        ('tibullus', [f'2.4.{i}' for i in range(39, 55)]),
        ('aeneid', [f'4.{i}' for i in range(365, 388)]),
        ('lucretius', [f'1.{i}' for i in list(range(1, 14)) + [15, 14] + list(range(16, 21))]),
        ('met', [f'7.{i}' for i in range(179, 192)])]
eq('passages', len(passages), len(spec))
for n, (lines, (src, keys)) in enumerate(zip(passages, spec), 1):
    T = _text(src)
    eq(f'passage {n} lines', len(lines), len(keys))
    for l, k in zip(lines, keys):
        got = _norm(re.sub(r'^> |<sup>.*?</sup>|…|\\$', '', l))
        assert got == _norm(T[k]), f'passage {n}, line {k} is not the text: {got!r}'
        num = int(k.rsplit('.', 1)[1]); m = re.search(r'<sup>(\d+)</sup>', l)
        if num % 5 == 0 or (src == 'lucretius' and num in (14, 16)): assert m and int(m.group(1)) == num, f'no marker {k}'
        else: assert not m, f'marker at {k}'
n = quotes(md, 'aeneid', 'tibullus', 'lucretius', 'met', 'ovid-rest')
print(f'ok: 27 + 28 + 20 = 75, five passages whole, {n} Roman phrases checked, {wordcount(md)} words in the file')
