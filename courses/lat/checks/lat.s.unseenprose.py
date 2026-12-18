# checks/lat.s.unseenprose.py: the three passages against data/texts, their section counts and word counts, the 80 words, the marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.s.unseenprose')
L = text('livy')

# --- Livy's life and books (FACTS 8)
eq('books that survive', len(range(1, 11)) + len(range(21, 46)), 35)
for s in ('59 BC – AD 17', '142 books', 'Thirty-five books survive', 'books 1–10 and 21–45'): assert s in md, s

# --- the three passages: reference lines, section counts, word counts (the cut mark is not a word)
def passage(ref_start):
    lines = md.splitlines(); i = next(k for k, l in enumerate(lines) if l.startswith('> **' + ref_start))
    out = []
    for l in lines[i + 1:]:
        if not l.startswith('> '): break
        out.append(l)
    return out
def words(sec): return sum(wordcount(re.sub(r'^> <sup>\d+</sup>', '', s).replace('…', ' ').replace('\\', ' ')) for s in sec)
H = passage('Livy 2.10.2–6 (shortened)'); eq('Horatius sections', len(H), 8); eq('Horatius words', words(H), 103); assert 'The passage has 103 words' in md
M = passage('Livy 7.10.9–12 (shortened)'); eq('Manlius sections', len(M), 8); eq('Manlius words', words(M), 100); assert 'The passage has 100 words' in md
C = passage('Livy 22.49.6–11'); eq('Cannae sections', len(C), 10); eq('Cannae words', words(C), 130); assert 'The passage has 130 words in 10 sections' in md
eq('Cannae marks', 10 * 5, 50)
# every Manlius and Cannae word is in the lines of Livy they claim
def norm_words(sec): return strip(' '.join(re.sub(r'^> <sup>\d+</sup>', '', s).replace('…', ' ') for s in sec))
src = lambda *refs: _norm(' '.join(L[r] for r in refs))
def inside(sec, refs):
    s = ' ' + src(*refs) + ' '
    for l in sec:
        w = _norm(re.sub(r'^> <sup>\d+</sup>', '', l).replace('…', ' '))
        assert f' {w} ' in s or all(f' {p} ' in s for p in re.split(r' (?=ut |quem |cum )', w)), w
inside(M, [f'7.10.{i}' for i in (9, 10, 11, 12)])
inside(C, [f'22.49.{i}' for i in range(6, 12)])
# the Horatius passage is cut in two places: each section is a piece of 2.10.2-2.10.6, in order
hs = ' '.join(_norm(re.sub(r'^> <sup>\d+</sup>', '', l).replace('…', ' ')) for l in H)
pos = 0
for r in ('2.10.2', '2.10.3', '2.10.4', '2.10.5', '2.10.6'): pass
big = _norm(' '.join(L[f'2.10.{i}'] for i in range(2, 7)))
for l in H:
    w = _norm(re.sub(r'^> <sup>\d+</sup>', '', l).replace('…', ' '))
    k = big.find(w); assert k >= pos, w; pos = k + len(w)

# --- 80 words in 10 families of 8
fam = md.split('## Livy\'s word families: 80 words', 1)[1].split('## Passage 1', 1)[0]
heads = re.findall(r'^\*\*([^*]+)\.\*\* (.*)$', fam, re.M)
eq('families', len(heads), 10)
total = 0
for name, body in heads:
    items = body.split(' English:')[0].split(' · ')
    eq(f'words in {name}', len(items), 8); total += len(items)
eq('words', total, 80)

# --- principal parts and forms
eq('accipio', verb('3io', 'accipiō', 'accipere', 'accēp', 'accept')['perf', 'ind', 'act'][5], 'accēpērunt')
eq('perfect 3pl', verb(1, 'necō', 'necāre', 'necāv', 'necāt')['perf', 'ind', 'act'][5], 'necāvērunt')
eq('opprimo', verb(3, 'opprimō', 'opprimere', 'oppress', 'oppress')['perf', 'ind', 'act'][5], 'oppressērunt')
has(md, 'accipiō, accipere, accēpī, acceptus', 'necō, necāre, necāvī, necātus', 'opprimō, opprimere, oppressī, oppressus')
for t in ('conveniō, convenīre, convēnī', 'crēscō'): pass
eq('pello', verb(3, 'pellō', 'pellere', 'pepul', 'puls')['part', 'perf'], 'pulsus')
eq('iubeo', verb(2, 'iubeō', 'iubēre', 'iuss', 'iuss')['part', 'perf'], 'iussus')

# --- Roman phrases and our own practice sentences
OURS = ['signo dato iuventus discurrit']
nq = quotes(md, 'livy', ours=OURS)
assert nq >= 40, nq

# --- the marks of every question add up
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d+)(?:/5)?\*\*', a))
n = 0
for p in md.split('Q: [')[1:]:
    m = re.match(r'(\d+) marks\]', p)
    a = p.split('\nA: ', 1)[1].split('\nQ:')[0].split('\n:::')[0] if '\nA: ' in p else ''
    eq(f'marks of "{p[:40]}"', tot(a), int(m.group(1))); n += 1
assert n >= 12, n
print(f'ok: {nq} Roman phrases, {n} marked questions, {wordcount(md)} words in the file')
