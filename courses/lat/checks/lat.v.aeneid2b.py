# checks/lat.v.aeneid2b.py: Virgil, Aeneid 4.416-503 (Group 4): every prescribed line is printed, every quotation is found, counts, metre, forms and sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.aeneid2b'); T = text('aeneid')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
words = lambda a, b: sum(wordcount(T[f'4.{i}']) for i in range(a, b + 1))

eq('words of Latin 4.416-503', words(416, 503), 568); has(md, '568 words')
eq('lines in this section', 503 - 416 + 1, 88); has(md, '88 lines')
eq('lines 397-415 read in English', 415 - 397 + 1, 19); has(md, '19 lines')

passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [int(m.group(1)), int(m.group(2)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[2].append(l)
    elif not l.startswith('>'): cur = None
rng = [(p[0], p[1]) for p in passages]
eq('passage ranges', rng, [(416, 423), (424, 436), (437, 449), (450, 463), (464, 473), (474, 479), (480, 491), (492, 503)])
for a, b, lines in passages:
    assert len(lines) == b - a + 1, f'passage {a}-{b}: {len(lines)} lines'
    for k, raw in enumerate(lines):
        n = a + k
        s = re.search(r'<sup>(\d+)</sup>', raw)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
        assert raw.endswith('\\') == (n != b), f'line break at {n}'
        t = re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', raw).strip()
        assert _norm(t) == _norm(T[f'4.{n}']), f'line {n} is not the text: {t!r}'
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 8
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 8
assert len(re.findall(r'^:::try Questions on passage \d+', md, re.M)) == 8
sizes = [words(a, b) for a, b in rng]
assert all(40 <= s <= 115 for s in sizes), sizes; eq('sum of passages', sum(sizes), 568)

# sums in the text
eq('timing at 1.6 minutes a mark', (15 * 1.6, 5 * 1.6), (24.0, 8.0)); has(md, 'about 24 minutes for the 15 marks and 8 for each 5-mark translation')
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2 (4–6 marks)', 'City of God* 9.4')

# metre
assert_scan('mēns immōta manet; lacrimae volvuntur inānēs', 'SDDSD'); has(md, 'S D D S D')
assert_scan('mortem ōrat; taedet caelī convexa tuērī', 'SSSSD'); has(md, 'S S S S D')
assert_scan('in somnīs ferus Aenēās; semperque relinquī', 'SDSSD'); has(md, 'S D S S D')
eq('line 503 is a half-line', len(T['4.503'].split()), 3); has(md, 'half-line *ergo iussa parat*')

def form(v, key, i, want): same(want, v[key][i], want)
v = verb(1, 'properō', 'properāre', 'properāv', 'properāt'); same('properari', v['inf', 'pres', 'pass'], 'properari')
v = verb(1, 'iūrō', 'iūrāre', 'iūrāv', 'iūrāt'); form(v, ('perf', 'ind', 'act'), 0, 'iuravi')
v = verb(3, 'revellō', 'revellere', 'revell', 'revuls'); form(v, ('perf', 'ind', 'act'), 0, 'revelli')
v = verb(3, 'prōdō', 'prōdere', 'prōdid', 'prōdit'); form(v, ('perf', 'ind', 'act'), 2, 'prodidit')
v = verb(2, 'careō', 'carēre', 'caru', 'carit'); form(v, ('pres', 'subj', 'act'), 2, 'careat')
v = verb(2, 'doceō', 'docēre', 'docu', 'doct'); form(v, ('pres', 'subj', 'act'), 2, 'doceat')
v = verb(3, 'remittō', 'remittere', 'remīs', 'remiss'); form(v, ('fut', 'ind', 'act'), 0, 'remittam')
v = verb(3, 'peragō', 'peragere', 'perēg', 'perāct'); form(v, ('pres', 'subj', 'act'), 2, 'peragat')
v = verb(3, 'relinquō', 'relinquere', 'relīqu', 'relict'); form(v, ('pres', 'subj', 'act'), 2, 'relinquat'); form(v, ('perf', 'ind', 'act'), 2, 'reliquit')
v = verb(3, 'dēcernō', 'dēcernere', 'dēcrēv', 'dēcrēt'); form(v, ('perf', 'ind', 'act'), 2, 'decrevit')
v = verb(3, 'tegō', 'tegere', 'tēx', 'tēct'); form(v, ('pres', 'ind', 'act'), 2, 'tegit')
v = verb(3, 'reddō', 'reddere', 'reddid', 'reddit'); form(v, ('pres', 'subj', 'act'), 2, 'reddat')
v = verb(1, 'superimpōnō', 'superimpōnere', 'superimposu', 'superimposit') if False else verb(3, 'superimpōnō', 'superimpōnere', 'superimposu', 'superimposit'); form(v, ('pres', 'subj', 'act'), 1, 'superimponas')
v = verb(3, 'ērigō', 'ērigere', 'ērēx', 'ērēct'); same('erige', v['impv', 'sg'], 'erige')
for p in ['revellō, -ere, revellī', 'prōdō, -ere, prōdidī', 'dēcernō, -ere, dēcrēvī', 'exsequor, exsequī, exsecūtus sum', 'exterreō, -ēre, exterruī, exterritus', 'concutiō, -ere, concussī, concussus']:
    assert p in md, f'principal parts not printed as typed: {p}'

n = quotes(md, 'aeneid', ours=[])
assert n >= 100, n
print(f'ok: {n} Roman phrases and lines checked, 568 words of Latin, {wordcount(md)} words in the file')
