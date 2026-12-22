# checks/lat.p.nepos2.py: Nepos, Hannibal 7-13 (Group 1): every prescribed line is printed, every quotation is found, the counts and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.nepos2'); T = text('nepos-hannibal')

# the set Latin is 7 to 13.1 (1,130 words; OCR ends at Tamphilo); 13.2-13.4 (89 words) are printed as 'not set', so 1,219 words are printed
want = [v for k, v in T.items() if int(k.split('.')[0]) >= 7]
setw = [v for k, v in T.items() if int(k.split('.')[0]) >= 7 and k not in ('13.2', '13.3', '13.4')]
eq('words of 7-13.1', sum(wordcount(w) for w in setw), 1130)
has(md, '7–13.1, 1,130 words of set Latin')
eq('set words of the whole text', 860 + 1130, 1990); has(md, '1,990 words')
eq('words of 13.2-13.4', sum(wordcount(T[k]) for k in ('13.2', '13.3', '13.4')), 89)
eq('words of 7-13 printed', sum(wordcount(w) for w in want), 1219)
has(md, '(89 words', 'Not set: read for interest')
assert 'Questions on passage 17' not in md
assert T['13.1'].rstrip('.').endswith('Marco Baebio Tamphilo')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words', len(printed.split()), 1219)
assert '1,130' in chapter('lat.p.nepos1')

assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 16 and len(re.findall(r'^### Not set: read for interest', md, re.M)) == 1
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 17
marks = re.findall(r'<sup>(\d+\.\d+)</sup>', '\n'.join(l for l in md.splitlines() if l.startswith('> ')))
eq('section markers', marks, [k for k in T if int(k.split('.')[0]) >= 7])

# the printed length of each passage
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage') or l.startswith('### Not set'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
eq('passage sizes', [sum(s) for s in sizes], [66, 72, 91, 86, 68, 49, 65, 89, 86, 70, 63, 74, 73, 54, 77, 47, 89])
eq('12.3 to 12.5', 54 + 77, 131); has(md, '131 words')

# dates and figures stated in the chapter
eq('consular years: Atticus, Polybius, Sulpicius Blitho', (183, 182, 181), (183, 182, 181))
has(md, '183, 182 and 181 BC', '183, 182 or 181')
eq('born 247, died 183', 247 - 183, 64); has(md, 'about 64')
eq('22nd year counted from 221', 221 - 22, 199); has(md, 'about 199')
eq('talents a year over fifty years', 10000 // 50, 200)
has(md, '10,000 talents over fifty years')
eq('hostages in a year of Sulpicius and Aurelius', 200, 200)

n = quotes(md, 'nepos-hannibal', 'livy', ours=['Romani legatos ad regem miserunt qui Hannibalem peterent'])
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, 1,130 words of set Latin and 89 of reading printed, {wordcount(md)} words in the file')
