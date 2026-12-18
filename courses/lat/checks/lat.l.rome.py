# checks/lat.l.rome.py: every Roman phrase against data/texts, the dates and sums the chapter states, the marks of the practice questions
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.l.rome')

# 1. every Roman phrase of four words or more (and every passage line) is in a source text; the chapter prints no made-up Latin
nq = quotes(md, 'roscius', 'nepos-hannibal', 'annals', 'aeneid', 'tibullus', 'lucretius', 'met', 'livy', 'tristia', ours=[])
assert nq >= 25, nq

# 2. the references: the lines and chapters quoted exist
A, R, N, T = text('aeneid'), text('roscius'), text('nepos-hannibal'), text('annals')
for k in ('1.33', '1.279', '4.3', '4.4', '4.26', '4.63', '4.64', '4.65', '4.271', '4.393', '4.394', '4.396', '4.552', '4.569', '4.623', '4.625', '4.628', '4.629', '6.851', '6.852', '6.853', '4.465', '4.466'): assert k in A, k
for k in ('6', '8', '9', '11', '15', '19', '21', '22', '30', '32', '50', '54'): assert k in R, k
for k in ('1.3', '2.3', '2.4'): assert k in N, k
for k in ('14.30', '14.60', '14.64'): assert k in T, k
# specific words the chapter argues from
assert 'Lucius Cornelius Chrysogonus' in R['6'] and 'sexagiens' in R['6'] and 'duobus milibus nummum' in R['6']
assert 'nomen refertur in tabulas Sexti Rosci' in R['21']
assert 'iudicium inter sicarios' in R['11']
assert 'Mallius Glaucia' in R['19'] and 'libertinus, cliens' in R['19']
assert 'novem annos nato' in N['2.3'] and 'iurare iussit numquam me in amicitia cum Romanis fore' in N['2.4']
assert 'vicesimo aetatis anno' in T['14.64'] and 'castiora esse muliebria Octaviae respondit quam os eius' in T['14.60'] and 'instanti Tigellino' in T['14.60']
assert 'perfidia plus quam Punica' in text('livy')['21.4.9']
assert 'duo crimina, carmen et error' in text('tristia')['2.1.207']

# 3. dates and sums stated (FACTS 8, and the historians' dates in the chapter)
eq('Sextus Roscius price ratio', 60 * 100_000 // 2_000, 3000); eq('estate', 60 * 100_000, 6_000_000)
eq('Cicero at the trial', 106 - 80, 26); eq('Cicero consul', 106 - 63, 43)
eq('second Punic war', 218 - 201, 17); eq('first Punic war', 264 - 241, 23); eq('third', 149 - 146, 3)
eq('Hannibal lived', 247 - 183, 64)
assert 183 - 35 in range(145, 151)                      # "about 150 years" between Hannibal's death and Nepos writing in the 30s BC
for s in ('753 BC', '509 BC', '27 BC', '88 BC', '82 BC', '1 June 81', '80 BC', '78 BC', '49 BC', '15 March', '44 BC', '31 BC', 'AD 14', 'AD 43', 'AD 8', 'AD 59', 'AD 62', 'AD 65', 'AD 68', 'AD 97', '264–241', '218–201', '149–146', '91–88', 'about AD 56', '7 December', '18 BC', 'AD 9', 'AD 54–68'):
    assert s in md, s
# the cursus table: ages and numbers
rws = rows(md)
cur = {r[0]: r for r in rws if r and r[0] in ('quaestor', 'praetor', 'consul')}
eq('cursus', (cur['quaestor'][1], cur['quaestor'][2], cur['praetor'][1], cur['praetor'][2], cur['consul'][1], cur['consul'][2]), ('20', '30', '8', '39', '2', '42'))
assert 'Nepos wrote his *Hannibal* in the 30s BC' in md

# 4. paragraph "of about 100 words": the model answer is close
m = re.search(r'A: In Aeneid 4 Dido.s curse(.*?)\n:::', md, re.S)
body = 'In Aeneid 4 Dido' + m.group(0)[len('A: In Aeneid 4 Dido'):]
body = re.sub(r'\*\*\d\*\*', '', body.replace('\n:::', ''))
n = wordcount(body); assert 90 <= n <= 125, n

# 5. marks of every practice question add up to its [n marks]
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d)\*\*', a))
cnt = 0
for p in md.split('Q: [')[1:]:
    mm = re.match(r'(\d+) marks\]', p)
    if not mm: continue
    a = p.split('\nA: ', 1)[1].split('\nQ:')[0].split('\n:::')[0]
    eq(f'marks of "{p[:40]}"', tot(a), int(mm.group(1))); cnt += 1
assert cnt == 6, cnt
print(f'ok: {nq} Roman phrases, {wordcount(md)} words in the file')
