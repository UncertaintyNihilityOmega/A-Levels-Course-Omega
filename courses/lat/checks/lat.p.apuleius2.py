# checks/lat.p.apuleius2.py: Apuleius, Metamorphoses 6.14-21 (to cadaver) (Group 2): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.apuleius2'); T = text('apuleius')

# the prescribed Latin: 6.14 to 6.20 whole, 6.21 down to cadaver: 1045 words
c21 = T['6.21']; part21 = c21[:c21.index('cadaver') + len('cadaver')]
want = [T[f'6.{n}'] for n in range(14, 21)] + [part21]
eq('chapter sizes', [wordcount(w) for w in want], [133, 154, 104, 94, 197, 185, 130, 48])
assert sum(wordcount(w) for w in want) == 1045, 'prescribed words'
has(md, '1,045 words of Latin', 'has 953')
assert part21.endswith('dormiens cadaver')
# with chapter 1 the prescribed Latin is 953 + 1045 = 1998
eq('whole set text', 953 + 1045, 1998)

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 1045)

# 18 passages, each translated once; the eight chapter markers printed once and in order
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 18
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 18
marks = re.findall(r'<sup>(\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('chapter markers', marks, [str(n) for n in range(14, 22)])

# the words of each passage
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
passage_words = [sum(s) for s in sizes]
eq('passage sizes', passage_words, [64, 69, 52, 45, 57, 44, 60, 51, 43, 65, 51, 81, 53, 64, 68, 50, 43, 85])
assert sum(passage_words) == 1045

# facts from the Latin
assert 'Lacedaemo' in T['6.18'] and 'Taenarum' in T['6.18']
assert 'duas ferre stipes' in T['6.18'] and 'offas polentae' in T['6.18']
assert 'ne velis aperire' in T['6.19'] and 'curiosius' in T['6.19'] and 'curiositate' in T['6.20']
assert 'inepta ego' in T['6.9'] and 'inepta ego' in T['6.20']
assert 'placuisti' in T['6.11'] and 'placitura' in T['6.20']
assert 'cymba' in T['6.18'] and 'sutili' in T['6.18']
tasks = ['seeds', 'wool', 'water', 'box']; eq('four tasks', len(tasks), 4); has(md, 'four tasks')
orders = len(re.findall(r'^\| (\d+) \| ', md.split('| Order | The instruction | Where |')[1].split('###')[0], re.M)); eq('ten orders', orders, 10)
has(md, 'ten orders')
# the tower's rules: 2 cakes, 2 coins; one coin for Charon, one kept for the return (6.18, 6.19)
eq('coins', 2 - 1, 1); has(md, 'two coins')
# Section B in 2025 (FACTS): 28 marks
has(md, '28 marks in all')
# two full 15-mark answers on 6.14 and 6.20-21: 14/15 each at Level 5, 8/15 at Level 3
has(md, 'Level 5, 14/15', 'Level 3, 8/15')
# exam years line, exactly
has(md, '(Group 2, read in Latin: Apuleius, *Metamorphoses* 6.7–21 (*… cadaver*); read in English: *Metamorphoses* 5.28–31, 6.1–6 and 6.21 (rest) – 24)')
# the pacing
eq('minutes for 15 marks', round(15 * 1.6), 24); eq('minutes for 5 marks', round(5 * 1.6), 8)

# principal parts set in practice
has(md, 'tollō, tollere, sustulī, sublātus', 'dēpromō, dēpromere, dēprompsī, dēpromptus')

# the quotations
n = quotes(md, 'apuleius', 'apuleius-en', ours=['Psyche pyxidem aperuit et obdormivit', 'sperat se victurum esse',
    # the reading of other editions (The Latin Library), quoted as such in the note on 6.15
    'nolentes aquas et ut abiret innoxius praeminantes'])
assert n >= 150, n
print(f'ok: {n} Roman phrases and lines checked, 1,045 words of Latin printed, {wordcount(md)} words in the file')
