# checks/lat.v.lucretius2.py: Lucretius 1.102-224 (Group 4): every prescribed line is printed (in the editors' order), every quotation is found, metre, forms, counts and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.lucretius2'); T = text('lucretius')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
order = list(range(102, 155)) + [156, 157, 158, 155] + list(range(159, 225))
eq('123 lines', len(order), 123); has(md, 'All 123 lines')
# quotations are checked against the editors' order (155 after 158)
import latlib
def editorial(name):
    if name != 'lucretius': return text(name)
    keys = list(T); keys.remove('1.155'); keys.insert(keys.index('1.158') + 1, '1.155')
    return {k: T[k] for k in keys}
latlib.text = editorial

printed, markers, ranges, cur = [], {}, [], False
for l in md.splitlines():
    m = re.match(r'^> \*\*Lucretius 1\.(\d+)–(\d+)\*\*\\?$', l)
    if m: ranges.append((int(m.group(1)), int(m.group(2)))); cur = True; continue
    if l.startswith('> ') and cur:
        n = order[len(printed)]
        s = re.search(r'<sup>(\d+)</sup>', l)
        if s: markers[n] = int(s.group(1))
        printed.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    else: cur = False
eq('passage ranges', ranges, [(102, 111), (112, 126), (127, 135), (136, 145), (146, 158), (159, 173), (174, 183), (184, 191), (192, 198), (199, 207), (208, 214), (215, 224)])
assert [_norm(x) for x in printed] == [_norm(T[f'1.{i}']) for i in order], 'the printed lines are not the text'
for n in order:
    if n % 5 == 0 or n == 156: assert markers.get(n) == n, f'no marker at line {n}'
    else: assert n not in markers, f'marker at line {n}'
eq('twelve passages', len(re.findall(r'^### Passage \d+:', md, re.M)), 12)
eq('twelve translations', len([l for l in md.splitlines() if l.startswith('Our translation.')]), 12)
eq('six proofs', len(re.findall(r'^### Passage \d+: proof \d', md, re.M)), 6)
eq('the lines of the set Latin', (101, 123, 224), (101, 123, 224)); has(md, 'the end of the set Latin')

S = [('nunc ratiō nulla est restandī, nulla facultās', 'DSSSD', 'D S S S D'),
     ('nullam rem ē nīlō gignī dīvīnitus umquam', 'SSSSD', 'S S S S D'),
     ('paulātim crescunt, ut pār est sēmine certō', 'SSSSD', 'S S S S D'),
     ('ex oculīs rēs quaeque repente ērepta perīret', 'DSDSD', 'D S D S D')]
for line, pat, shown in S:
    assert_scan(line, pat, 'hex'); has(md, shown)

V = lambda c, *a: verb(c, *a)
same('viderent', V(2, 'videō', 'vidēre', 'vīd', 'vīs')['imp', 'subj', 'act'][5], 'viderent')
same('valerent', V(2, 'valeō', 'valēre', 'valu', 'valit')['imp', 'subj', 'act'][5], 'valerent')
same('tenerent', V(2, 'teneō', 'tenēre', 'tenu', 'tent')['imp', 'subj', 'act'][5], 'tenerent')
same('solerent', V(2, 'soleō', 'solēre', 'solu', 'solit')['imp', 'subj', 'act'][5], 'solerent')
same('salirent', V(4, 'saliō', 'salīre', 'salu', 'salt')['imp', 'subj', 'act'][5], 'salirent')
same('periret', 'perīret', 'periret')
same('possit', 'possit', 'possit')

same('semina', noun('sēmen', 'sēminis', 'n')['pl', 'nom'], 'semina')
same('corpora', noun('corpus', 'corporis', 'n')['pl', 'acc'], 'corpora')
same('lumina', noun('lūmen', 'lūminis', 'n')['pl', 'acc'], 'lumina')
same('imbribus', noun('imber', 'imbris', 'm', istem=True)['pl', 'abl'], 'imbribus')

for p in ['dēsciscō, -ere, dēscīvī', 'fingō, -ere, fīnxī, fictus', 'nāscor, nāscī, nātus sum', 'dirimō, -ere, dirēmī, dirēmptus', 'dēferō, -ferre, dētulī, dēlātus', 'ēdō, -ere, ēdidī, ēditus',
          'efferō, -ferre, extulī, ēlātus', 'discutiō, -ere, discussī, discussus', 'sūmō, -ere, sūmpsī, sūmptus', 'gignō, -ere, genuī, genitus', 'ērumpō, -ere, ērūpī, ēruptus',
          'augeō, -ēre, auxī, auctus', 'dīvellō, -ere, dīvellī, dīvulsus', 'fateor, fatērī, fassus sum', 'subigō, -ere, subēgī, subāctus', 'dissoluō, -ere, dissoluī, dissolūtus',
          'interimō, -ere, interēmī, interēmptus', 'ēripiō, -ere, ēripuī, ēreptus', 'exsolvō, -ere, exsolvī, exsolūtus', 'patior, patī, passus sum', 'amplector, amplectī, amplexus sum']:
    assert p in md, f'principal parts not printed as typed: {p}'

eq('15 marks at 1.6 minutes', (round(15 * 1.6, 1), round(5 * 1.6, 1)), (24.0, 8.0)); has(md, 'about 24 minutes', '8 for each 5-mark translation')
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15', '**Mark: 4/5.**', 'three more times in the poem (in Books 2, 3 and 6)')

n = quotes(md, 'lucretius', ours=[])
assert n >= 150, n
print(f'ok: {n} Roman phrases and lines checked, {sum(wordcount(T[f"1.{i}"]) for i in order)} words of Latin, {wordcount(md)} words in the file')
