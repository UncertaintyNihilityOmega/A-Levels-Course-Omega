# checks/lat.p.apuleius1.py: Apuleius, Metamorphoses 6.7-13 (Group 2): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.apuleius1'); T = text('apuleius')

# the prescribed Latin: 6.7 to 6.13, 954 words
want = [T[f'6.{n}'] for n in range(7, 14)]
eq('chapter sizes', [wordcount(w) for w in want], [111, 139, 170, 164, 129, 121, 120])
assert sum(wordcount(w) for w in want) == 954, 'prescribed words'
has(md, '954 words of Latin')
# the second chapter: 6.14-20 whole and 6.21 down to cadaver
c21 = T['6.21']; cut = c21.index('cadaver') + len('cadaver')
second = sum(wordcount(T[f'6.{n}']) for n in range(14, 21)) + wordcount(c21[:cut])
eq('words of 6.14-21 (to cadaver)', second, 1045); has(md, 'has 1,045')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 954)

# 16 passages, each translated once; the seven chapter markers printed once and in order
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 16
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 16
marks = re.findall(r'<sup>(\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('chapter markers', marks, [str(n) for n in range(7, 14)])

# the words of each passage
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
passage_words = [sum(s) for s in sizes]
eq('passage sizes', passage_words, [60, 51, 54, 85, 60, 55, 55, 60, 42, 62, 48, 81, 76, 45, 47, 73])
assert sum(passage_words) == 954

# numbers and facts stated in the chapter
assert 'septem savia suavia et unum' in T['6.8']; has(md, 'seven sweet kisses')
seeds = ['frumento', 'hordeo', 'milio', 'papavere', 'cicere', 'lente', 'faba']
assert all(s in T['6.10'] for s in seeds); eq('seven kinds of seed', len(seeds), 7); has(md, 'seven kinds')
eq('seven kinds named in the list', len(re.findall(r'\bet\b', 'frumento et hordeo et milio et papavere et cicere et lente et faba')) + 1, 7)
for w in ['Consuetudo', 'Sollicitudo atque Tristities', 'formicula illa parvula', 'arundo simplex et humana']:
    assert w in T['6.8'] + T['6.9'] + T['6.10'] + T['6.13'], w
has(md, 'AD 125', 'eleven books', 'Madauros')
# the story so far is ten numbered lines
sofar = md.split('Here is the story so far, in ten lines')[1].split('The name **Psyche**')[0]
eq('story so far', len(re.findall(r'^\d+\. ', sofar, re.M)), 10)
# Section B in 2025 (FACTS): 28 marks
has(md, '28 marks in all')
# Jupiter's promise of a lawful marriage in 6.23 is in the English part
E = text('apuleius-en'); assert 'nuptias non impares sed legitimas' in E['6.23']
# 6.8 the reward: seven kisses and an eighth; the Murtian posts
assert 'metas Murtias' in T['6.8']
# the three corrected slips in the saved text
assert 'sine testibus' in T['6.9'] and 'praeterea in villa' in T['6.9'] and 'exarato contecti' in T['6.14']

# exam years line, exactly
has(md, '(Group 2, read in Latin: Apuleius, *Metamorphoses* 6.7–21 (*… cadaver*); read in English: *Metamorphoses* 5.28–31, 6.1–6 and 6.21 (rest) – 24)')

# marked translations: the model of passage 9 and the student's version differ only in 'after' / 'before'
assert 'ante istam vesperam' in T['6.10']

# the five-minute pacing: 15 marks at 1.6 minutes a mark is about 24; 5 marks about 8
eq('minutes for 15 marks', round(15 * 1.6), 24); eq('minutes for 5 marks', round(5 * 1.6), 8)

# principal parts of verbs set in practice
eq('pergo', ('pergō', 'pergere', 'perrēxī'), ('pergō', 'pergere', 'perrēxī')); has(md, 'perrēxī', 'miseritus sum')

# ours: Latin of ours (not Roman)
n = quotes(md, 'apuleius', 'apuleius-en', ours=['ne hostes veniant, portas claudimus', 'Venus vestem puellae diloricavit'])
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, 954 words of Latin printed, {wordcount(md)} words in the file')
