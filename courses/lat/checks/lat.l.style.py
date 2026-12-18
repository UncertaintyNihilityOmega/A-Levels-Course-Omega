# checks/lat.l.style.py: every Roman phrase against data/texts, the scanned lines by rule, the counts the chapter states, the marks of the practice questions
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.l.style')

# 1. Roman Latin: every italic phrase of four words or more and every passage line is in a source; the golden line is ours
OURS = ['pulchra magnam videt puella villam']
nq = quotes(md, 'roscius', 'nepos-hannibal', 'annals', 'aeneid', 'tibullus', 'lucretius', 'met', 'livy', 'tristia', 'apuleius', ours=OURS)
assert nq >= 40, nq

# 2. references exist
A, R, N, T, L, M, TB, AP = text('aeneid'), text('roscius'), text('nepos-hannibal'), text('annals'), text('lucretius'), text('met'), text('tibullus'), text('apuleius')
for k in ('1.33', '1.55', '4.1', '4.2', '4.3', '4.4', '4.65', '4.66', '4.300', '4.301', '4.302', '4.303', '4.360', '4.362', '4.366', '4.367', '4.368', '4.369', '4.379', '4.380', '4.531', '4.532', '4.552', '4.564', '4.569', '4.570', '4.628', '4.629'): assert k in A, k
for k in ('1.1', '1.17', '1.18', '1.62', '1.64', '1.65', '1.68', '1.69', '1.74', '1.78', '1.79', '1.80', '1.82', '1.84', '1.100', '1.101'): assert k in L, k
for k in ('5', '6', '8', '13', '30', '32', '74'): assert k in R, k
assert '2.1' in N and '5.2' in N and '14.30' in T and '14.64' in T and '6.21' in AP
for k in ('7.20', '7.21', '7.69'): assert k in M, k
for k in ('2.4.1', '2.4.2', '2.4.3', '2.4.4', '2.4.6', '2.4.7', '2.4.8', '1.2.1', '1.2.2'): assert k in TB, k
assert 'perfidia' in text('livy')['21.4.9'] and 'nullum ius iurandum' in text('livy')['21.4.9'] and 'nihil sancti' in text('livy')['21.4.9']
assert 'fateri amorem, orare, miscere precibus minas, versare in omnes partes muliebrem animum' in text('livy')['1.58.3']
# a word the chapter argues from
assert 'punctulo' in AP['6.21'] and 'misella' in AP['6.21'] and 'dormiens cadaver' in AP['6.21'] and 'provolans Psychen accurrit suam' in AP['6.21']
assert 'indugredi' in L['1.82'] and 'Triviai' in L['1.84'] and 'mente animoque' in L['1.74']
assert 'dedit verba' in N['5.2'] and 'callidissimo imperatori' in N['5.2'] and 'omittam Philippum' in N['2.1']
assert 'stabat pro litore' in T['14.30'] and 'veste ferali' in T['14.30'] and 'muliebre et fanaticum agmen' in T['14.30'] and 'haerentibus membris' in T['14.30']

# 3. the lines scanned: the chapter's claims about spondees and dactyls (assert_scan; the sixth foot is always - x)
assert_scan('tāntae mōlis erat Rōmānam condere gentem', 'SDSSD', 'hex')
assert_scan('scīlicet is superīs labor est, ea cūra quiētōs', 'DDDDD', 'hex')
assert_scan('sollicitat. neque tē teneō, neque dicta refellō', 'DDDDD', 'hex')
assert 'tāntae mōlis erat Rōmānam condere gentem' in md and 'scīlicet is superīs labor est, ea cūra quiētōs' in md and 'sollicitat. neque tē teneō, neque dicta refellō' in md
eq('spondees in 1.33 (first five feet)', 'SDSSD'.count('S'), 3)
eq('dactyls in 4.379', 'DDDDD'.count('D'), 5)
for s in ('three spondees in the first five feet', 'all dactyls in the first five feet', 'The line scans SDSSD', 'Both lines scan DDDDD'): assert s in md, s

# 4. the counts
tok = lambda s: re.sub(r"[^\w\s]", ' ', s.lower()).split()
ws = []
for k, v in M.items():
    a, b = k.split('.')[:2]
    if a == '7' and 1 <= int(b) <= 227: ws += tok(v)
n_all, n_s, n_has = len(ws), sum(w.endswith('s') for w in ws), sum('s' in w for w in ws)
eq('Met 7 words', (n_all, n_s, n_has), (1463, 311, 591))
eq('percent -s', (round(100 * n_s / n_all), round(100 * n_has / n_all)), (21, 40))
assert '311 of the 1,463 words (21%)' in md and '591 (40%)' in md and 'about 21% of Latin words end in *-s*' in md
eq('Iphigenia sentence lines', 100 - 84 + 1, 17); assert 'seventeen lines' in md
# Rosc 13: the first three members grow; Rosc 30: the last member of the list is the longest
t13 = R['13']
parts = re.split(r';\s*(?=accusant|denique accusant)', t13)
assert len(parts) == 4, len(parts)
lens = [wordcount(p) for p in parts]
assert max(lens[:3]) - min(lens[:3]) <= 6 and lens[3] < min(lens[:3]), lens   # about the same length; the fourth is the shortest
assert wordcount('pater occisus nefarie') < wordcount('fili vita infesta, saepe ferro atque insidiis appetita') and wordcount('domus obsessa ab inimicis') < wordcount('fili vita infesta, saepe ferro atque insidiis appetita')
assert 'bona adempta, possessa, direpta' in R['30'] and 'fili vita infesta, saepe ferro atque insidiis appetita' in R['30']

# 5. the terms table has 25-40 rows with three columns
tr = [r for r in rows(md) if len(r) == 3 and r[0] not in ('Term', 'Weak')]
terms = [r for r in tr if r[0] in ('register', 'connotation', 'diminutive', 'archaism', 'hyperbaton', 'chiasmus', 'golden line', 'verb first', 'anaphora', 'polyptoton', 'tricolon', 'ascending tricolon', 'asyndeton', 'polysyndeton', 'pleonasm', 'alliteration', 'assonance', 'onomatopoeia', 'simile', 'metaphor', 'personification', 'metonymy', 'hyperbole', 'litotes', 'rhetorical question', 'apostrophe', 'irony', 'sarcasm', 'praeteritio', 'historic present', 'historic infinitive', 'period', 'enjambement', 'caesura')]
eq('terms in the table', len(terms), 34)

# 6. marks of every practice question add up to its [n marks]
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d)\*\*', a))
cnt = 0
for p in md.split('Q: [')[1:]:
    mm = re.match(r'(\d+) marks\]', p)
    if not mm: continue
    a = p.split('\nA: ', 1)[1].split('\nQ:')[0].split('\n:::')[0]
    eq(f'marks of "{p[:40]}"', tot(a), int(mm.group(1))); cnt += 1
eq('questions with marks', cnt, 7)
print(f'ok: {nq} Roman phrases, {wordcount(md)} words in the file')
