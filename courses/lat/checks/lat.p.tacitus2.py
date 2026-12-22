# checks/lat.p.tacitus2.py: Tacitus, Annals 14.59 (from et posito metu) - 65 (Group 2): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.tacitus2'); T = text('annals')

# the prescribed Latin: 14.59 from "et posito metu", then 60 to 65: 810 words
s59 = T['14.59']; start = s59.index('et posito metu')
want = [s59[start:]] + [T[f'14.{n}'] for n in range(60, 66)]
eq('59 set part', wordcount(s59[start:]), 63)
eq('chapter sizes', [wordcount(w) for w in want], [63, 124, 196, 144, 104, 130, 49])
assert sum(wordcount(w) for w in want) == 810, 'prescribed words'
has(md, '810 words of Latin', 'has 1,086')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 810)

# 13 passages, each translated once; the seven chapter markers printed once and in order
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 13
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 13
marks = re.findall(r'<sup>(\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('chapter markers', marks, [str(n) for n in range(59, 66)])

# the words of each passage
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
passage_words = [sum(s) for s in sizes]
eq('passage sizes', passage_words, [63, 46, 78, 54, 60, 82, 63, 81, 64, 40, 67, 63, 49])
assert sum(passage_words) == 810

# dates and numbers stated in the chapter
eq('Nero was 24 in AD 62 (born December 37)', 62 - 37 - 1, 24); has(md, 'twenty-four')
eq('emperor for eight years by AD 62', 62 - 54, 8); has(md, 'eight years')
eq('Octavia married AD 53, Claudius died 54, Britannicus 55', (54 - 53, 55 - 54), (1, 1))
assert 'vicesimo aetatis anno' in T['14.64'] and 'twentieth year' in md
assert 'ex quibus una' in T['14.60'] and 'in Campaniam pulsa est' in T['14.60']
assert 'Pandateria' in T['14.63'] and 'Anicetus' in T['14.62']
has(md, '(Group 2, read in Latin: Tacitus, *Annals* 14.29–37 and 14.59 (*et posito metu …*) – 65; read in English: *Annals* 14.14–15, 20–21, 38–39, 51–57)')
# the damaged place just before the set text is in the part not printed
assert "inquit" in s59[:start] and 'sive nullam opem' in s59[:start]

# ours: Latin of ours (not Roman)
n = quotes(md, 'annals', ours=['puella in Campaniam pulsa est'])
assert n >= 100, n
print(f'ok: {n} Roman phrases and lines checked, 810 words of Latin printed, {wordcount(md)} words in the file')
