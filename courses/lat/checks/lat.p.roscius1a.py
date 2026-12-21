# checks/lat.p.roscius1a.py: Cicero, pro Roscio 5-14 (Group 1): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.roscius1a'); T = text('roscius')

# the prescribed Latin: 5 (from forsitan quaeratis) to 14, 828 words
want = [T[str(k)] for k in range(5, 15)]
want[0] = want[0][want[0].index('forsitan'):]
assert sum(wordcount(w) for w in want) == 828, 'prescribed words'

# every passage line of the chapter, in order
lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
assert len(printed.split()) == 828, len(printed.split())

# 13 passages, each passage number translated once
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 13
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 13

# section lengths quoted for section 13 (the four pairs)
s13 = [l for l in md.splitlines() if l.startswith('> ') and 'accusant ei' in l][0]
secs = re.split(r'<sup>\d</sup>', s13[2:])[1:]
eq('section 13 pairs', [wordcount(re.sub(r'\\$', '', p)) for p in secs], [11, 15, 22, 27, 17])
has(md, '15, 22 and 27 words')

# sexagiens
eq('six million', 60 * 100000, 6000000); eq('one three-thousandth', 6000000 // 2000, 3000); has(md, '6,000,000 ÷ 2,000 = 3,000')

# ours: Latin phrases of ours (not Roman)
n = quotes(md, 'roscius', ours=['sexagiens centena milia sestertium', 'peto ut me audiatis'])
assert n >= 90, n
print(f'ok: {n} Roman phrases and lines checked, 828 words of Latin printed, {wordcount(md)} words in the file')
