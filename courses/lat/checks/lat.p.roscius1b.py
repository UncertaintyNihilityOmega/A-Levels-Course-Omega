# checks/lat.p.roscius1b.py: Cicero, pro Roscio 15-29 (Group 1): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.roscius1b'); T = text('roscius')

# the prescribed Latin: 15 to 28, and 29 as far as tradiderunt
want = [T[str(k)] for k in range(15, 29)]
s29 = T['29'].split(); want.append(' '.join(s29[:s29.index('tradiderunt.') + 1]))
total = sum(wordcount(w) for w in want)
eq('words of Latin in our text file', total, 1193)
has(md, '1,193 words of Latin')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words, space-separated (the two dashes of 20 count)', sum(wordcount(l.replace('\\', '')) for l in lines), 1193)

# 16 passages, each translated once
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 16
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 16

# numbers in the story
eq('Glaucia: miles in km', round(56 * 1.48), 83); eq('miles an hour of night', 56 / 10, 5.6); eq('km an hour', round(56 * 1.48 / 10), 8)
has(md, '56 × 1.48 km, about 83 km', '5.6 Roman miles an hour', 'about 8 km an hour')
eq('thirteen estates', 10 + 3, 13); eq('left after Capito', 13 - 3, 10); has(md, '10 + 3 = 13', '13 − 3 = 10')

# the decree heading is in the text and printed
assert 'dECRETVM DECVRIONVM' in T['25']; has(md, 'DECRETVM DECVRIONVM')

n = quotes(md, 'roscius', ours=['dixit se venturum esse'])
assert n >= 100, n
print(f'ok: {n} Roman phrases and lines checked, {len(printed.split())} words of Latin printed, {wordcount(md)} words in the file')
