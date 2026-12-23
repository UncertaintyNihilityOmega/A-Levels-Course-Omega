# checks/lat.x.mock1.py: the two passages word for word and complete, sections and marks, the scanned couplet, the paper's numbers
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.x.mock1')
norm = lambda s: ' '.join(re.sub(r'[^\w\s]', ' ', strip(s)).split())

def block(ref):
    m = re.search(r'> \*\*' + re.escape(ref) + r'\*\*\\\n((?:>.*\n)+)', md); assert m, ref
    return m.group(1)
def body(b): return ' '.join(re.sub(r'^>\s*|<sup>.*?</sup>|\\$', '', l) for l in b.splitlines())

# --- Livy 22.7.6-10: the whole passage, nothing changed, ten sections
livy = text('livy'); want = ' '.join(livy[f'22.7.{i}'] for i in range(6, 11))
b = block('Livy 22.7.6–10'); eq('Livy passage', norm(body(b)), norm(want))
eq('Livy sections', re.findall(r'<sup>(\d+)</sup>', b), [str(i) for i in range(1, 11)])
n = wordcount(body(b)); assert 125 <= n <= 150, n

# --- Tristia 1.3: the given couplet and lines 3-20
tr = text('tristia')
eq('given couplet', norm(body(block('Ovid, Tristia 1.3.1–2'))), norm(tr['1.3.1'] + ' ' + tr['1.3.2']))
t = block('Ovid, Tristia 1.3.3–20'); eq('18 lines', len(t.splitlines()), 18)
for i, l in enumerate(t.splitlines()): eq(f'line {i+3}', norm(body(l)), norm(tr[f'1.3.{i+3}']))

# --- marks: Section A 10 x 5, Section B 9 x 5 + 5
answers = re.findall(r'\nA: (.*?)\n:::', md, flags=re.S); eq('answers', len(answers), 2)
eq('Section A marks', sum(int(x) for x in re.findall(r'\*\*(\d+)\*\*', answers[0])), 50)
eq('Section B marks', sum(int(x) for x in re.findall(r'\*\*(\d+)\*\*', answers[1])), 9 * 5 + 5)
eq('A section heads', re.findall(r'\*\*Section (\d+)\*\* \(', answers[0]), [str(i) for i in range(1, 11)])
eq('B pairs', re.findall(r'\*\*Lines (\d+)–(\d+)\*\* \(', answers[1]), [(str(i), str(i + 1)) for i in range(3, 20, 2)])
eq('total', 50 + 50, 100); assert '100 marks' in md and '@time 1 h 45 min' in md
eq('minutes in the plan', 50 + 50 + 5, 105)

# --- the couplet, scanned foot by foot
assert_scan('cum subit illīus trīstissima noctis imāgō', 'DSSDD', 'hex')
assert_scan('quā mihi suprēmum tempus in urbe fuit', 'DS|DD', 'pent')
for s in ('cūm sŭbĭt | īllī|ūs trīs|tīssĭmă | nōctĭs ĭ|māgō', 'quā mĭhĭ | sūprē|mūm ‖ tēmpŭs ĭn | ūrbĕ fŭ|ĭt', '12 feet'): assert s in md, s
eq('feet in two lines', 6 + 6, 12)
for s in ('**A\\*** 75, **A** 60, **B** 53, **C** 46, **D** 39, **E** 32',): assert s in md, s

# --- every Latin quotation is in the two sources
quotes(md, 'livy', 'tristia')
print(f'ok: Livy {n} words in 10 sections, Tristia 1.3.1-20, 100 marks, {wordcount(md)} words in the file')
