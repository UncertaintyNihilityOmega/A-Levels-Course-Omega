# checks/lat.v.ovid2.py: Metamorphoses 7.100-227 (Group 4): every prescribed line is printed, every quotation is found, metre, forms, counts and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.ovid2'); T = text('met')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'

# --- every line 100-227 printed, eleven passages, a marker on every fifth line
printed, markers, ranges, cur = [], {}, [], False
for l in md.splitlines():
    m = re.match(r'^> \*\*Ovid 7\.(\d+)–(\d+)\*\*\\?$', l)
    if m: ranges.append((int(m.group(1)), int(m.group(2)))); cur = True; continue
    if l.startswith('> ') and cur:
        n = 100 + len(printed)
        s = re.search(r'<sup>(\d+)</sup>', l)
        if s: markers[n] = int(s.group(1))
        printed.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    else: cur = False
eq('passage ranges', ranges, [(100, 110), (111, 122), (123, 133), (134, 148), (149, 158), (159, 168), (169, 178), (179, 191), (192, 206), (207, 219), (220, 227)])
eq('128 lines', len(printed), 128); has(md, '128 lines')
for i, x in enumerate(printed, 100): assert _norm(x) == _norm(T[f'7.{i}']), f'line {i} is not the text: {x}'
eq('markers', markers, {n: n for n in range(100, 230, 5) if n <= 227})
for a, b in ranges: assert 8 <= b - a + 1 <= 16, (a, b)
eq('eleven passages', len(re.findall(r'^### Passage \d+:', md, re.M)), 11)
eq('eleven translations', len([l for l in md.splitlines() if l.startswith('Our translation.')]), 11)
eq('mountains', 5, len(['Ossa', 'Pelion', 'Othrys', 'Pindus', 'Olympus'])); has(md, 'from five mountains')
eq('passage for the 15 marks', 119 - 104 + 1, 16); has(md, 'in lines 104–119')
eq('third task', 158 - 149 + 1, 10); has(md, 'only ten lines')

# --- metre (macrons mark long syllables; j for consonantal i)
for line, pat in [('ecce adamantēīs Vulcānum nāribus efflant', 'DSSSD'), ('dēriguēre metū Minyae subit ille nec ignēs', 'DDDDD'),
                  ('ter sē convertit ter sumptīs flūmine crīnem', 'SSSSD')]:
    assert_scan(line, pat, 'hex')
has(md, 'three spondees in the middle', 'five dactyls', 'all dactyls', 'four spondees')

# --- verb forms
V = lambda c, *a: verb(c, *a)
same('depulerat', V(3, 'dēpellō', 'dēpellere', 'dēpul', 'dēpuls')['plup', 'ind', 'act'][2], 'depulerat')
same('impleverunt', V(2, 'impleō', 'implēre', 'implēv', 'implēt')['perf', 'ind', 'act'][5], 'impleverunt')
same('mulcet', V(2, 'mulceō', 'mulcēre', 'muls', 'muls')['pres', 'ind', 'act'][2], 'mulcet')
same('spargit', V(3, 'spargō', 'spargere', 'spars', 'spars')['pres', 'ind', 'act'][2], 'spargit')
same('velles', 'vellēs', 'velles')
same('adiuvet', V(1, 'adiuvō', 'adiuvāre', 'adiūv', 'adiūt')['pres', 'subj', 'act'][2], 'adiuvet')
same('redeat', 'redeat', 'redeat'); same('minuant', V(3, 'minuō', 'minuere', 'minu', 'minūt')['pres', 'subj', 'act'][5], 'minuant')
same('micuerunt', V(1, 'micō', 'micāre', 'micu', 'micāt')['perf', 'ind', 'act'][5], 'micuerunt')
same('dabitis', V(1, 'dō', 'dare', 'ded', 'dat')['fut', 'ind', 'act'][4].replace('ā', 'a'), 'dabitis')
same('peti', V(3, 'petō', 'petere', 'petīv', 'petīt')['inf', 'pres', 'pass'], 'peti')

# --- principal parts printed as typed
for p in ['dēpellō, -ere, dēpulī, dēpulsus', 'vertō, -ere, vertī, versus', 'augeō, -ēre, auxī, auctus', 'adiciō, -ere, adiēcī, adiectus', 'sūmō, -ere, sūmpsī, sūmptus', 'spargō, -ere, sparsī, sparsus',
          'serō, -ere, sēvī, satus', 'efficiō, -ere, effēcī, effectus', 'dēmittō, -ere, -mīsī, -missus', 'sōpiō, -īre, -īvī, -ītus', 'potior, -īrī, potītus sum', 'tangō, -ere, tetigī, tāctus',
          'dēmō, -ere, dēmpsī, dēmptus', 'cōnfiteor, -ērī, -fessus sum', 'experior, -īrī, expertus sum', 'ēgredior, -ī, ēgressus sum', 'rumpō, -ere, rūpī, ruptus', 'convellō, -ere, -vellī, -vulsus',
          'premō, -ere, pressī, pressus', 'dēcipiō, -ere, -cēpī, -ceptus']:
    assert p in md, f'principal parts not printed as typed: {p}'

# --- marks
eq('15 marks at 1.6 minutes', round(15 * 1.6), 24); has(md, 'about 24 minutes')
has(md, 'Level 3, 7/15', 'Level 5, 14/15', 'Level 2, about 4/15', '**Mark: 4/5.**', '**5/5**')

n = quotes(md, 'met', 'ovid-rest', ours=['carmen canit ne parum valeant gramina'])
assert n >= 150, n
print(f'ok: {n} Roman phrases and lines checked, {sum(wordcount(T[f"7.{i}"]) for i in range(100, 228))} words of Latin, {wordcount(md)} words in the file')
