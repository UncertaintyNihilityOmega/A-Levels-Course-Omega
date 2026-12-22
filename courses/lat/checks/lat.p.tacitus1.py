# checks/lat.p.tacitus1.py: Tacitus, Annals 14.29-37 (Group 2): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.tacitus1'); T = text('annals')

# the prescribed Latin: chapters 29 to 37, 1,086 words
keys = [f'14.{n}' for n in range(29, 38)]
want = [T[k] for k in keys]
eq('chapter sizes', [wordcount(w) for w in want], [115, 89, 156, 176, 134, 91, 105, 100, 120])
assert sum(wordcount(w) for w in want) == 1086, 'prescribed words'
has(md, '1,086 words of Latin', 'has 810')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 1086)

# 19 passages, each translated once; the nine chapter markers printed once and in order
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 19
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 19
marks = re.findall(r'<sup>(\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('chapter markers', marks, [str(n) for n in range(29, 38)])

# the words of each passage
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
passage_words = [sum(s) for s in sizes]
eq('passage sizes', passage_words, [60, 55, 40, 49, 64, 54, 38, 58, 56, 62, 77, 57, 91, 55, 50, 39, 61, 60, 60])
assert sum(passage_words) == 1086

# numbers and dates stated in the chapter come from the Latin
assert 'ducentos' in T['14.32'] and 'two hundred' in md
assert 'ad septuaginta milia' in T['14.33'] and 'seventy thousand' in md
assert 'decem ferme milia' in T['14.34'] and 'ten thousand' in md
assert 'paulo minus quam octoginta milia' in T['14.37'] and 'quadringentis ferme' in T['14.37']
assert 'eighty thousand' in md and 'four hundred' in md
assert 'biduo' in T['14.32'] and 'two days' in md
assert 'biennio proximo' in T['14.29'] and 'two years' in md
eq('Tacitus born about 56, Boudica 61', 61 - 56, 5); has(md, 'small child')
eq('Nero emperor at 16 in 54', 54 - 37, 17); has(md, 'at the age of sixteen')
has(md, 'AD 61', 'about AD 56 – about 120', 'consul', 'AD 97')
has(md, '(Group 2, read in Latin: Tacitus, *Annals* 14.29–37 and 14.59 (*et posito metu …*) – 65; read in English: *Annals* 14.14–15, 20–21, 38–39, 51–57)')

# the word parta runs through 29, 36 and 37
assert 'parta retinuerat' in T['14.29'] and 'parta victoria' in T['14.36'] and 'laus parta' in T['14.37']

# ours: Latin of ours (not Roman)
n = quotes(md, 'annals', ours=['milites mulieribus non pepercerunt'])
assert n >= 100, n
print(f'ok: {n} Roman phrases and lines checked, 1,086 words of Latin printed, {wordcount(md)} words in the file')
