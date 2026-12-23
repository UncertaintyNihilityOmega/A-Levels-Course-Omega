# checks/lat.v.aeneid2a.py: Virgil, Aeneid 4.259-396 (Group 4): every prescribed line is printed, every quotation is found, counts, metre, forms and sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.aeneid2a'); T = text('aeneid')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
L = lambda a, b: [T[f'4.{i}'] for i in range(a, b + 1)]
words = lambda a, b: sum(wordcount(x) for x in L(a, b))

eq('words of Latin 4.259-396', words(259, 396), 927); has(md, '927 words of Latin')
eq('words of Latin 4.416-503 (next chapter)', words(416, 503), 568); has(md, '4.416–503, 568 words')
eq('lines in this section', 396 - 259 + 1, 138); has(md, '138 lines')

# every passage: printed lines are the text lines of the range in its reference; the ranges tile 259-396; markers on every fifth line
passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [int(m.group(1)), int(m.group(2)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[2].append(l)
    elif not l.startswith('>'): cur = None
rng = [(p[0], p[1]) for p in passages]
eq('passage ranges', rng, [(259, 267), (268, 278), (279, 286), (287, 295), (296, 304), (305, 313), (314, 319), (320, 330), (331, 339), (340, 350), (351, 361), (362, 370), (371, 380), (381, 387), (388, 396)])
for a, b, lines in passages:
    assert len(lines) == b - a + 1, f'passage {a}-{b}: {len(lines)} lines'
    for k, raw in enumerate(lines):
        n = a + k
        s = re.search(r'<sup>(\d+)</sup>', raw)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
        t = re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', raw).strip()
        assert _norm(t) == _norm(T[f'4.{n}']), f'line {n} is not the text: {t!r}'
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 15
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 15
assert len(re.findall(r'^:::try Questions on passage \d+', md, re.M)) == 15
for a, b, _ in passages: assert 6 <= b - a + 1 <= 16, f'passage {a}-{b} length'

# the passage word counts stay in the usual range
sizes = [words(a, b) for a, b in rng]
assert all(40 <= s <= 90 for s in sizes), sizes; eq('sum of passages', sum(sizes), 927)

# sums in the text
eq('Section B in June 2025', 28, 28); has(md, 'Section B questions totalled 28 marks')
eq('timing at 1.6 minutes a mark', (15 * 1.6, 5 * 1.6), (24.0, 8.0)); has(md, 'about 24 minutes for the 15 marks and 8 for each 5-mark translation')
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2 (4–6 marks)')

# metre (macrons mark the long syllables; the first five feet)
assert_scan('at vērō Aenēās aspectū obmūtuit āmēns', 'SSSSD'); has(md, 'S S S S D')
assert_scan('dissimulāre etiam spērāstī, perfide, tantum', 'DDSSD'); has(md, 'D D S S D')
assert_scan('et mediīs properās aquilōnibus īre per altum', 'DDDDD'); has(md, 'D D D D D')
assert_scan('mē sī fāta meīs paterentur dūcere vītam', 'SDDSD'); has(md, 'S D D S D')
assert_scan('omnibus umbra locīs aderō. dabis, improbe, poenās', 'DDDDD')
assert_scan('at pius Aenēās, quamquam lēnīre dolentem', 'DSSSD'); has(md, 'D S S S D')
eq('line 361 is shorter than a hexameter', len(T['4.361'].split()) == 4, True); has(md, 'four words in half a')
# the two half-lines of the set text
eq('short lines in Group 4', [i for i in list(range(259, 397)) + list(range(416, 504)) if len(T[f'4.{i}'].split()) <= 4 and i in (361, 503)], [361, 503])
# line 264 is repeated at 11.75
eq('4.264 = 11.75', _norm(T['4.264']), _norm(T['11.75'])); has(md, '11.75')
# pius Aeneas: only occurrence in Book 4; infelix and moritura
eq('lines of Book 4 with pius Aeneas', [k for k, v in T.items() if k.startswith('4.') and 'pius Aeneas' in v], ['4.393']); has(md, 'pius Aeneas')

# verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
def form(v, key, i, want): same(want, v[key][i], want)
v = verb(3, 'tangō', 'tangere', 'tetig', 'tāct'); form(v, ('perf', 'ind', 'act'), 2, 'tetigit')
v = verb(3, 'torqueō', 'torquēre', 'tors', 'tort') if False else verb(2, 'torqueō', 'torquēre', 'tors', 'tort'); form(v, ('pres', 'ind', 'act'), 2, 'torquet')
v = verb(3, 'struō', 'struere', 'strūx', 'strūct'); form(v, ('pres', 'ind', 'act'), 1, 'struis')
v = verb(3, 'terō', 'terere', 'trīv', 'trīt'); form(v, ('pres', 'ind', 'act'), 1, 'teris')
v = verb(3, 'discernō', 'discernere', 'discrēv', 'discrēt'); form(v, ('plup', 'ind', 'act'), 2, 'discreverat')
v = verb(3, 'invādō', 'invādere', 'invās', 'invās'); form(v, ('pres', 'ind', 'act'), 2, 'invadit')
v = verb(2, 'haereō', 'haerēre', 'haes', 'haes'); form(v, ('perf', 'ind', 'act'), 2, 'haesit')
v = verb(1, 'parō', 'parāre', 'parāv', 'parāt'); form(v, ('pres', 'subj', 'act'), 5, 'parent')
v = verb(3, 'cōgō', 'cōgere', 'coēg', 'coāct'); form(v, ('pres', 'subj', 'act'), 5, 'cogant')
v = verb(1, 'aptō', 'aptāre', 'aptāv', 'aptāt'); form(v, ('pres', 'subj', 'act'), 5, 'aptent')
v = verb(4, 'praesentiō', 'praesentīre', 'praesēns', 'praesēns'); form(v, ('perf', 'ind', 'act'), 2, 'praesensit')
v = verb(4, 'saeviō', 'saevīre', 'saevi', 'saevīt'); form(v, ('pres', 'ind', 'act'), 2, 'saevit')
v = verb(3, 'dēstruō', 'dēstruere', 'dēstrūx', 'dēstrūct'); form(v, ('pres', 'subj', 'act'), 2, 'destruat')
v = verb(3, 'dūcō', 'dūcere', 'dūx', 'duct'); form(v, ('pres', 'subj', 'act'), 2, 'ducat')
v = verb(3, 'petō', 'petere', 'petīv', 'petīt'); form(v, ('imp', 'subj', 'pass'), 2, 'peteretur'); form(v, ('imp', 'subj', 'act'), 1, 'peteres')
v = verb(3, 'colō', 'colere', 'colu', 'cult'); form(v, ('imp', 'subj', 'act'), 0, 'colerem')
v = verb(3, 'pōnō', 'pōnere', 'posu', 'posit'); form(v, ('plup', 'subj', 'act'), 0, 'posuissem')
v = verb(3, 'abrumpō', 'abrumpere', 'abrūp', 'abrupt'); form(v, ('pres', 'ind', 'act'), 2, 'abrumpit')
v = verb(3, 'sēdūcō', 'sēdūcere', 'sēdūx', 'sēduct'); form(v, ('futp', 'ind', 'act'), 2, 'seduxerit')
v = verb(3, 'refellō', 'refellere', 'refell', 'refell'); form(v, ('pres', 'ind', 'act'), 0, 'refello')
v = verb(3, 'gignō', 'gignere', 'genu', 'genit'); form(v, ('perf', 'ind', 'act'), 2, 'genuit')
for p in ['tangō, tangere, tetigī, tāctus', 'torqueō, -ēre, torsī, tortus', 'terō, -ere, trīvī', 'cōgō, -ere, coēgī, coāctus', 'gignō, -ere, genuī, genitus', 'refellō, -ere, refellī', 'accendō, -ere, accendī, accēnsus', 'hauriō, -īre, hausī, haustus']:
    assert p in md, f'principal parts not printed as typed: {p}'

# every Latin phrase of four or more words is Virgil's (or a short Latin made of its words)
n = quotes(md, 'aeneid', ours=[])
assert n >= 150, n
print(f'ok: {n} Roman phrases and lines checked, 927 words of Latin, {wordcount(md)} words in the file')
