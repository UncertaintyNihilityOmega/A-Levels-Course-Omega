# checks/lat.v.ovid3.py: Metamorphoses 7.228-865 (read in English) and the essay: quotations, line ranges, counts and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.ovid3'); R = text('ovid-rest'); T = text('met')
assert [n for n in range(228, 866) if f'7.{n}' not in R] == [762], 'Magnus omits only line 762'
eq('rows of the one-page table cover 228-865', [(228, 296), (297, 349), (350, 403), (404, 452), (453, 522), (523, 660), (661, 865)],
   [tuple(map(int, m)) for m in re.findall(r'^\| (\d+)–(\d+) \|', md.split('## 228–296')[0], re.M)])
# the four Corinth lines are printed whole and in order
for n in range(394, 398): assert _norm(R[f'7.{n}']) in _norm(md), f'7.{n} not printed'
eq('Corinth lines', 397 - 394 + 1, 4); has(md, 'in four lines')
eq('soliloquy 11-71', 71 - 11 + 1, 61); has(md, 'a soliloquy of 61 lines')
eq('English reading is nearly three quarters of the book', round((865 - 227) / 865, 2), 0.74); has(md, 'three quarters of the book'); eq('plague lines', 613 - 523 + 1, 91)
has(md, 'the plague gets about ninety')
eq('paper 4: 1.6 minutes a mark', 120 / 75, 1.6); eq('20 marks', round(20 * 1.6), 32); has(md, 'about 32 minutes', 'plan for 5 minutes, write for 27 and check for 3'); eq('essay advice', 5 + 27 + 3, 35)
eq('AO split', 10 + 10, 20)
has(md, 'Level 5, 18/20', 'Level 2 (5–8 marks)', '17–20', '12 marks', '16 marks')
eq('five titles', len(re.findall(r'^\| [^|]+\| (?:agree or disagree|how|judgement) \|$', md, re.M)), 5)
n = quotes(md, 'met', 'ovid-rest')
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
