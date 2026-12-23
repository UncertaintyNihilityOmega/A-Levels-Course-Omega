# checks/lat.x.paper1.py: table totals, time plan, rehearsal marks, scansion, passages against data/texts
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from lat_scan_lib import scan_line
md = chapter('lat.x.paper1'); R = rows(md)

def section(start, end): return md[md.index(start):md.index(end)]
# the paper: 10 x 5, 9 x 5 and 5 make 100
eq('paper marks', 10 * 5 + 9 * 5 + 5, 100); has(md, '50 (10 sections of 5)', '45 (9 sections of 5)')
# time plan
plan = {r[0]: r[1:] for r in R if r[0].startswith(('Section A, Livy', 'Section B, Ovid', 'Last look', 'Total'))}
mins = [int(v[0]) for k, v in plan.items() if k != 'Total']
eq('time plan minutes', sum(mins), int(plan['Total'][0])); eq('105 minutes', sum(mins), 105)
for k, v in plan.items():
    if k.startswith('Section'): eq(k, sum(int(x) for x in re.findall(r' (\d+)', k)), int(v[0]))
# June 2026 boundaries (FACTS 2)
has(md, 'A* 75, A 60, B 53, C 46, D 39 and E 32')
# rehearsal marks: 25 + 20 + 5 = 50
A = section('### Section A: Livy', '### Section B: Ovid'); B = section(':::try Section B (a)', ':::try Section B (b)'); S = section(':::try Section B (b)', 'Add up your marks')
ma = [int(x) for x in re.findall(r'Q: \[(\d+) marks\]', A)]; mb = [int(x) for x in re.findall(r'Q: \[(\d+) marks\]', B)]; ms = [int(x) for x in re.findall(r'Q: \[(\d+) marks\]', S)]
eq('Livy sections', ma, [5] * 5); eq('Ovid sections', mb, [5] * 4); eq('scansion', ms, [5]); eq('half paper', sum(ma + mb + ms), 50)
# the Latin of the rehearsal is the text's, and the five sections are all there
livy = ' '.join(text('livy')[k] for k in ('1.7.5', '1.7.6', '1.7.7'))
passage = section('> **Livy 1.7.5–7', '**Words.** Section 1')
eq('Livy section numbers', re.findall(r'<sup>(\d)</sup>', passage), list('12345'))
body = re.sub(r'<sup>\d</sup>|> \*\*[^\n]*\n|^> ', '', passage, flags=re.M)
n_livy = wordcount(body.replace('…', ' ')); assert 70 <= n_livy <= 100, n_livy
# the Ovid: lines 50-52 given, 53-63 to translate, each line word for word
met = text('met')
def lines(block): return [re.sub(r'^> (<sup>\d+</sup> )?|\\$', '', l) for l in block.strip().split('\n')[1:]]
g = lines(section('> **Ovid, Metamorphoses 10.50–52**', "'Orpheus of Rhodope"))
t = lines(section('> **Ovid, Metamorphoses 10.53–63**', '**Words.** Lines 53'))
assert [strip(x) for x in g] == [strip(met[f'10.{i}']) for i in range(50, 53)], g
eq('lines 53-63', [strip(x) for x in t], [strip(met[f'10.{i}']) for i in range(53, 64)])
eq('line number marks', re.findall(r'<sup>(\d\d)</sup>', md), ['55', '60'])
# scansion of lines 50 and 51. The engine needs y for the vocalic i of Rhodopeius and one long vowel for eu in Orpheus
l50 = scan_line('hānc simul et lēgem Rhodopēyus accipit Orphūs', 'hex'); l51 = scan_line('nē flectat retrō sua lūmina, dōnec Avernās', 'hex')
eq('line 50 feet', l50.pattern, 'DSDDD'); eq('line 51 feet', l51.pattern, 'SSDDD')
has(md, l50.marked.replace('pēy̆ŭs', 'pēĭŭs').replace('Ōrphus', 'Ōrpheus'), l51.marked)
eq('syllables', [len(l50.syl), len(l51.syl)], [16, 15])
n = quotes(md, 'livy', 'met', ours=[])
print(f'ok: rehearsal 25 + 20 + 5 = 50, Livy {n_livy} words, {n} Roman phrases checked, {wordcount(md)} words in the file')
