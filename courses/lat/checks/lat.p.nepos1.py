# checks/lat.p.nepos1.py: Nepos, Hannibal 1-6 (Group 1): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.nepos1'); T = text('nepos-hannibal')

# the prescribed Latin: chapters 1 to 6, 860 words
want = [v for k, v in T.items() if int(k.split('.')[0]) <= 6]
assert sum(wordcount(w) for w in want) == 860, 'prescribed words'
has(md, '860 words of Latin')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 860)

# 14 passages, each translated once; every section marker from 1.1 to 6.4 printed once and in order
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 14
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 14
marks = re.findall(r'<sup>(\d+\.\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('section markers', marks, [k for k in T if int(k.split('.')[0]) <= 6])

# numbers and dates stated in the chapter
eq('born 247, general 221', 247 - 221, 26); has(md, 'Hannibal was 26 in 221 BC')
eq('three hundred Roman miles in km', round(300 * 1.48, -1), 440); has(md, 'about 440 km')
eq('Second Punic War', 218 - 201, 17)
has(md, '(218–201 BC)')

# the words of each passage (the printed lengths used in the plan)
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
passage_words = [sum(s) for s in sizes]
eq('passage sizes', passage_words, [62, 64, 82, 57, 50, 61, 90, 47, 44, 37, 80, 81, 45, 60])
assert sum(passage_words) == 860

# ours: Latin of ours (not Roman)
n = quotes(md, 'nepos-hannibal', 'livy', ours=['nemo ex castris egredi ausus est', 'tantus terror ut nemo exiret'])
assert n >= 100, n
print(f'ok: {n} Roman phrases and lines checked, 860 words of Latin printed, {wordcount(md)} words in the file')
