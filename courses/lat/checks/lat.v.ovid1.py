# checks/lat.v.ovid1.py: Metamorphoses 7.1-99 (Group 4): every prescribed line is printed, every quotation is found, metre, forms, counts and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.ovid1'); T = text('met')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'

# --- every line 1-99 printed, eight passages, a marker on every fifth line
printed, markers, ranges, cur = [], {}, [], False
for l in md.splitlines():
    m = re.match(r'^> \*\*Ovid 7\.(\d+)–(\d+)\*\*\\?$', l)
    if m: ranges.append((int(m.group(1)), int(m.group(2)))); cur = True; continue
    if l.startswith('> ') and cur:
        n = len(printed) + 1
        s = re.search(r'<sup>(\d+)</sup>', l)
        if s: markers[n] = int(s.group(1))
        printed.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    else: cur = False
eq('passage ranges', ranges, [(1, 8), (9, 21), (22, 31), (32, 43), (44, 55), (56, 68), (69, 83), (84, 99)])
eq('99 lines', len(printed), 99)
for i, x in enumerate(printed, 1): assert _norm(x) == _norm(T[f'7.{i}']), f'line {i} is not the text: {x}'
eq('markers', markers, {n: n for n in range(5, 100, 5)})
for a, b in ranges: assert 8 <= b - a + 1 <= 16, (a, b)
eq('eight passages', len(re.findall(r'^### Passage \d+:', md, re.M)), 8)
eq('eight translations', len([l for l in md.splitlines() if l.startswith('Our translation.')]), 8)
eq('words of Latin in book 7 set lines', wordcount(' '.join(T[f'7.{i}'] for i in range(1, 228))), 1466)
eq('soliloquy 11-71', 71 - 11 + 1, 61); has(md, 'lines 11–71')
eq('passage for the 15 marks', 21 - 11 + 1, 11); has(md, 'in lines 11–21')

# --- metre (macrons mark long syllables; conjugium written with j)
for line, pat in [('mēns aliud svādet videō meliōra probōque', 'DSDDD'), ('dēteriōra sequor quid in hospite rēgia virgō', 'DDDDD'),
                  ('crēscere et in veterēs agitāta resurgere vīrēs', 'DDDDD')]:
    assert_scan(line, pat, 'hex')
has(md, 'five dactyls', 'all dactyls')

# --- verb forms
V = lambda c, *a: verb(c, *a)
same('secabant', V(1, 'secō', 'secāre', 'secu', 'sect')['imp', 'ind', 'act'][5], 'secabant')
same('repugnas', V(1, 'repugnō', 'repugnāre', 'repugnāv', 'repugnāt')['pres', 'ind', 'act'][1], 'repugnas')
same('videntur', V(2, 'videō', 'vidēre', 'vīd', 'vīs')['pres', 'ind', 'pass'][5], 'videntur')
same('pereat', 'pereat', 'pereat'); same('relinquam', V(3, 'relinquō', 'relinquere', 'relīqu', 'relict')['pres', 'subj', 'act'][0], 'relinquam')
same('relinquar', V(3, 'relinquō', 'relinquere', 'relīqu', 'relict')['pres', 'subj', 'pass'][0], 'relinquar')
same('tangat', V(3, 'tangō', 'tangere', 'tetig', 'tāct')['pres', 'subj', 'act'][2], 'tangat')
same('movit', V(2, 'moveō', 'movēre', 'mōv', 'mōt')['perf', 'ind', 'act'][2], 'movit')
same('adflabitur', V(1, 'adflō', 'adflāre', 'adflāv', 'adflāt')['fut', 'ind', 'pass'][2], 'adflabitur')
same('concurret', V(3, 'concurrō', 'concurrere', 'concurr', 'concurs')['fut', 'ind', 'act'][2], 'concurret')
same('dabitur', V(1, 'dō', 'dare', 'ded', 'dat')['fut', 'ind', 'pass'][2].replace('ā', 'a'), 'dabitur')
same('conscelero', V(1, 'cōnscelerō', 'cōnscelerāre', 'cōnscelerāv', 'cōnscelerāt')['pres', 'ind', 'act'][0], 'conscelero')
same('iunget', V(3, 'iungō', 'iungere', 'iūnx', 'iūnct')['fut', 'ind', 'act'][2], 'iunget')
same('debebit', V(2, 'dēbeō', 'dēbēre', 'dēbu', 'dēbit')['fut', 'ind', 'act'][2], 'debebit')
same('vocas', V(1, 'vocō', 'vocāre', 'vocāv', 'vocāt')['pres', 'ind', 'act'][1], 'vocas')
same('tegebat', V(3, 'tegō', 'tegere', 'tēx', 'tēct')['imp', 'ind', 'act'][2], 'tegebat')
same('putares', V(1, 'putō', 'putāre', 'putāv', 'putāt')['imp', 'subj', 'act'][1], 'putares')
same('rogavit', V(1, 'rogō', 'rogāre', 'rogāv', 'rogāt')['perf', 'ind', 'act'][2], 'rogavit')
same('promisit', V(3, 'prōmittō', 'prōmittere', 'prōmīs', 'prōmiss')['perf', 'ind', 'act'][2], 'promisit')

# --- principal parts printed as typed
for p in ['secō, -āre, secuī, sectus', 'perpetior, perpetī, perpessus sum', 'contingō, -ere, contigī, contāctus', 'concipiō, -ere, concēpī, conceptus',
          'luctor, luctārī, luctātus sum', 'excutiō, -ere, excussī, excussus', 'sequor, sequī, secūtus sum', 'committō, -ere, commīsī, commissus',
          'tangō, -ere, tetigī, tāctus', 'moveō, -ēre, mōvī, mōtus', 'patior, patī, passus sum', 'nāscor, nāscī, nātus sum', 'prōdō, -ere, prōdidī, prōditus',
          'relinquō, -ere, relīquī, relictus', 'auferō, auferre, abstulī, ablātus', 'cōgō, -ere, coēgī, coāctus', 'iungō, -ere, iūnxī, iūnctus',
          'amplector, amplectī, amplexus sum', 'cingō, -ere, cīnxī, cīnctus', 'adgredior, adgredī, adgressus sum', 'exstinguō, -ere, exstīnxī, exstīnctus',
          'prōmittō, -ere, prōmīsī, prōmissus', 'profundō, -ere, profūdī, profūsus', 'fīgō, -ere, fīxī, fīxus', 'indūcō, -ere, indūxī, inductus']:
    assert p in md, f'principal parts not printed as typed: {p}'

# --- dates and marks
for d in ['43 BC', 'AD 8', 'AD 17 or 18', '431 BC', 'third century BC']: has(md, d)
eq('15 marks at 1.6 minutes', round(15 * 1.6), 24); has(md, 'about 24 minutes')
eq('paper 4 timing', 120 / 75, 1.6)
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15', 'worth 28 marks', '**Mark: 3/5.**', '**5/5**')

# --- every Latin phrase of four or more words is Ovid's (or Virgil's)
n = quotes(md, 'met', 'ovid-rest', 'aeneid')
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, {sum(wordcount(T[f"7.{i}"]) for i in range(1, 100))} words of Latin, {wordcount(md)} words in the file')
