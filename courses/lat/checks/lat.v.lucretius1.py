# checks/lat.v.lucretius1.py: Lucretius 1.1-101 (Group 4): every prescribed line is printed (in the editors' order), every quotation is found, metre, forms, counts and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.lucretius1'); T = text('lucretius')
# the saved file lists lines by number; editors print 15 before 14, so quotations are checked against that order
import latlib
def editorial(name):
    d = dict(T) if name == 'lucretius' else text(name)
    if name != 'lucretius': return d
    keys = list(d); i = keys.index('1.14'); keys[i], keys[i + 1] = keys[i + 1], keys[i]
    return {k: d[k] for k in keys}
latlib.text = editorial
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'

# --- every line 1-101 printed, ten passages, editors print 15 before 14
order = list(range(1, 14)) + [15, 14] + list(range(16, 102))
eq('101 lines', len(order), 101)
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
eq('passage ranges', ranges, [(1, 9), (10, 20), (21, 28), (29, 37), (38, 49), (50, 61), (62, 71), (72, 79), (80, 92), (93, 101)])
assert [_norm(x) for x in printed] == [_norm(T[f'1.{i}']) for i in order], 'the printed lines are not the text'
for n in order:
    if n % 5 == 0 or n == 14: assert markers.get(n) == n, f'no marker at line {n}'
    else: assert n not in markers, f'marker at line {n}'
eq('ten passages', len(re.findall(r'^### Passage \d+:', md, re.M)), 10)
eq('ten translations', len([l for l in md.splitlines() if l.startswith('Our translation.')]), 10)
eq('ten passages in ten lines', 10, len(ranges)); has(md, 'Ten passages, ten lines')
eq('all lines of the Latin set', len(T), 224); has(md, '224 Latin lines')
eq('the passage for the 15 marks is eighteen lines', 101 - 84 + 1, 18); has(md, 'all eighteen lines, 84 to 101')
eq('Venus passage uses ten lines before the request', 28 - 21 + 1, 8); has(md, 'after eight lines of praise')

# --- metre (macrons mark long syllables)
S = [('effice ut intereā fera moenera mīlitiāī', 'DDDDD', 'D D D D D'),
     ('in terrīs oppressa gravī sub rēligiōne', 'SSDSD', 'S S D S D'),
     ('quae caput ā caelī regiōnibus ostendēbat', 'DSDDS', 'D S D D S'),
     ('ergō vīvida vīs animī pervīcit et extrā', 'SDDSD', 'S D D S D'),
     ('mūta metū terram genibus summissa petēbat', 'DSDSD', 'D S D S D'),
     ('sed casta incestē nūbendī tempore in ipsō', 'SSSSD', 'S S S S D'),
     ('tantum rēligiō potuit svādēre malōrum', 'SDDSD', 'S D D S D')]
for line, pat, shown in S:
    assert_scan(line, pat, 'hex'); has(md, shown)

# --- verb forms (person order 1sg 2sg 3sg 1pl 2pl 3pl)
V = lambda c, *a: verb(c, *a)
same('gubernas', V(1, 'gubernō', 'gubernāre', 'gubernāv', 'gubernāt')['pres', 'ind', 'act'][1], 'gubernas')
same('iaceret', V(2, 'iaceō', 'iacēre', 'iacu', 'iacit')['imp', 'subj', 'act'][2], 'iaceret')
same('relinquas', V(3, 'relinquō', 'relinquere', 'relīqu', 'relict')['pres', 'subj', 'act'][1], 'relinquas')
same('quiescant', V(3, 'quiēscō', 'quiēscere', 'quiēv', 'quiēt')['pres', 'subj', 'act'][5], 'quiescant')
same('propagent', V(1, 'propāgō', 'propāgāre', 'propāgāv', 'propāgāt')['pres', 'subj', 'act'][5], 'propagent')
same('concideret', V(3, 'concidō', 'concidere', 'concid', 'concis')['imp', 'subj', 'act'][2], 'concideret')
same('dissere inf', V(3, 'disserō', 'disserere', 'disseru', 'dissert')['inf', 'pres', 'act'], 'disserere')
same('petebat', V(3, 'petō', 'petere', 'petīv', 'petīt')['imp', 'ind', 'act'][2], 'petebat')
same('compressit', V(3, 'comprimō', 'comprimere', 'compress', 'compress')['perf', 'ind', 'act'][2], 'compressit')
same('pervicit', V(3, 'pervincō', 'pervincere', 'pervīc', 'pervict')['perf', 'ind', 'act'][2], 'pervicit')
same('processit', V(3, 'prōcēdō', 'prōcēdere', 'prōcess', 'prōcess')['perf', 'ind', 'act'][2], 'processit')

# --- nouns
same('voluptas', noun('voluptās', 'voluptātis', 'f')['sg', 'nom'], 'voluptas')
same('vulnere', noun('vulnus', 'vulneris', 'n')['sg', 'abl'], 'vulnere')
same('fulmina', noun('fulmen', 'fulminis', 'n')['pl', 'nom'], 'fulmina')
same('pectora', noun('pectus', 'pectoris', 'n')['pl', 'acc'], 'pectora')
same('semina', noun('sēmen', 'sēminis', 'n')['pl', 'acc'], 'semina')
same('corpora', noun('corpus', 'corporis', 'n')['pl', 'acc'], 'corpora')

# --- principal parts printed as typed
for p in ['exorior, exorīrī, exortus sum', 'summittō, -ere, summīsī, summissus', 'patefaciō, -ere, patefēcī, patefactus', 'percellō, -ere, perculī, perculsus',
          'sequor, sequī, secūtus sum', 'efficiō, -ere, effēcī, effectus', 'dēvincō, -ere, dēvīcī, dēvictus', 'sōpiō, -īre, sōpīvī, sōpītus', 'pāscō, -ere, pāvī, pāstus',
          'circumfundō, -ere, circumfūdī, circumfūsus', 'fundō, -ere, fūdī, fūsus', 'sēiungō, -ere, sēiūnxī, sēiūnctus', 'disserō, -ere, disseruī', 'contemnō, -ere, contempsī, contemptus',
          'opprimō, -ere, oppressī, oppressus', 'audeō, -ēre, ausus sum', 'comprimō, -ere, compressī, compressus', 'effringō, -ere, effrēgī, effrāctus', 'pervincō, -ere, pervīcī, pervictus',
          'pariō, -ere, peperī, partus', 'profundō, -ere, profūdī, profūsus', 'effundō, -ere, effūdī, effūsus', 'dēdūcō, -ere, dēdūxī, dēductus', 'nūbō, -ere, nūpsī, nūptum', 'perimō, -ere, perēmī, perēmptus']:
    assert p in md, f'principal parts not printed as typed: {p}'

# --- dates, ceilings and marks
for d in ['about 99 to about 55 BC', '341–270 BC', 'praetor in 58 BC', 'Bithynia in 57', 'In 51 BC', 'February 54 BC', 'broke out in 49', '2.646–651']: has(md, d)
eq('15 marks at 1.6 minutes', (round(15 * 1.6, 1), round(5 * 1.6, 1)), (24.0, 8.0)); has(md, 'about 24 minutes', '8 for each 5-mark translation')
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15', 'worth 28 marks', '**Mark: 4/5.**')

# --- every Latin phrase of four or more words is Lucretius's
n = quotes(md, 'lucretius', 'lucretius-rest', ours=['tantum laboravit ut fessus esset'])
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, {sum(wordcount(T[f"1.{i}"]) for i in order)} words of Latin, {wordcount(md)} words in the file')
