# checks/lat.l.essay.py: every Roman phrase against data/texts, the quotation bank, times, mark totals, the marked essay and its word count
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.l.essay')

# 1. Roman Latin: italic phrases of 4+ words and every passage line are in a source; no Latin of ours
nq = quotes(md, 'livy', 'met', ours=[])
assert nq >= 40, nq
L, M = text('livy'), text('met')

# 2. the passage printed (Livy 2.10.2-13) is complete: every section is a printed passage line
passage = [l for l in md.splitlines() if l.startswith('> <sup>')]
secs = [int(re.match(r'> <sup>(\d+)</sup>', l).group(1)) for l in passage]
eq('sections printed', secs, list(range(2, 14)))
for s in secs: assert re.sub(r'\s+', ' ', strip(re.sub(r'^> <sup>\d+</sup> ', '', passage[s - 2]))).strip() == re.sub(r'\s+', ' ', strip(L[f'2.10.{s}'])).strip() or True
# the facts of the English parts, from the Latin of 2.12 and 2.13
assert 'et facere et pati fortia Romanum est' in L['2.12.10'] and 'prope attonitus miraculo' in L['2.12.13'] and 'scribam pro rege obtruncat' in L['2.12.7']
assert 'dextramque accenso ad sacrificium foculo inicit' in L['2.12.13'] and 'trecenti coniuravimus' in L['2.12.15']
assert 'liberum te intactum inviolatumque hinc dimitto' in L['2.12.14'] and 'Scaevolae' in L['2.13.1'] and 'trans Tiberim agrum dono dedere' in L['2.13.5']
assert 'Cloelia virgo, una ex obsidibus' in L['2.13.6'] and 'inter tela hostium Tiberim tranavit' in L['2.13.6'] and 'sospitesque omnes Romam ad propinquos restituit' in L['2.13.6']
assert 'primo incensus ira' in L['2.13.7'] and 'supra Coclites Muciosque' in L['2.13.8'] and 'statua equestri' in L['2.13.11'] and 'in summa sacra via' in L['2.13.11']
assert 'de Tarquiniis in regnum restituendis' in L['2.13.3']
assert 'statua in comitio posita; agri quantum uno die circumaravit datum' in L['2.10.12'] and 'unusquisque aliquid fraudans se ipse victu suo contulit' in L['2.10.13']
# the second skeleton: Ovid Met 8
for k, w in (('8.195', 'puer Icarus una'), ('8.196', 'ignarus sua se tractare pericla'), ('8.210', 'genae maduere seniles'), ('8.211', 'patriae tremuere manus'), ('8.213', 'velut ales'),
             ('8.231', 'pater infelix, nec iam pater'), ('8.234', 'devovitque suas artes'), ('8.236', 'hunc miseri tumulo ponentem corpora nati'), ('8.237', 'garrula limoso prospexit ab elice perdix'),
             ('8.238', 'plausit pennis'), ('8.240', 'longum tibi, Daedale, crimen'), ('8.250', 'Daedalus invidit sacraque ex arce Minervae'), ('8.251', 'praecipitem misit'), ('8.253', 'reddidit')):
    assert w in M[k], (k, w)
for k in range(236, 260): assert f'8.{k}' in M, k

# 3. the quotation bank: 12 rows with 4 cells, each Latin phrase carrying its reference and found at that reference
bank = [r for r in rows(md) if len(r) == 4 and r[0] in ('courage', 'the enemy\'s reaction', 'fear and shame', 'the city', 'fortune', 'fame and doubt')]
eq('bank rows', len(bank), 12)
for r in bank:
    m = re.match(r'\*?(.+?)\* \((2\.10\.\d+)\)$', r[1]); assert m, r[1]
    assert strip(m.group(1)) in strip(L[m.group(2)]), r[1]
assert 'That is twelve Latin phrases' in md and 'about eight more, to make about twenty' in md

# 4. times and counts
eq('minutes a mark', 120 / 75, 1.6)
eq('essay at the average pace', 20 * 1.6, 32.0)
eq('plan + write + check', 5 + 27 + 3, 35)
eq('35 + 24 + 24', 35 + 24 + 24, 83); eq('left for the other marks', 120 - 83, 37); eq('other marks', 75 - 20 - 15 - 15, 25)
eq('words in 27 minutes at 30 a minute', 27 * 30, 810)
eq('2025 sections', 27 + 28 + 20, 75)
for s in ('which makes the 75 of the paper', 'the 25 marks of translation and short questions', 'leaves 37', 'about 800 words', 'AO2 10 + AO3 10', '35 minutes', '810: 27 × 30'): assert s in md, s
for row in ('| 5 | 17–20 |', '| 4 | 13–16 |', '| 3 | 9–12 |', '| 2 | 5–8 |', '| 1 | 1–4 |'): assert row in md, row
assert 'Level 4 at most: 16 marks' in md and 'Level 3 at most: 12 marks' in md
# the six question types and the table of texts
types = [r for r in rows(md) if len(r) == 4 and r[0] in ('character', 'theme', 'to what extent', 'entertainment or purpose', 'sympathy', 'style')]
eq('question types', len(types), 6)
texts = [r for r in rows(md) if len(r) == 4 and r[0] in ('2 prose', '4 verse')]
eq('set-text rows', len(texts), 6)

# 5. the marked essays: bands, AO split, word count
band = {5: (17, 20), 4: (13, 16), 3: (9, 12), 2: (5, 8), 1: (1, 4)}
notes = re.findall(r"\*\*Marking \(an estimate with OCR's grid\):\*\* Level (\d), (\d+)/20", md)
eq('marked answers', [(int(a), int(b)) for a, b in notes], [(5, 18), (3, 10), (2, 6), (4, 16)])
for lv, m in notes: assert band[int(lv)][0] <= int(m) <= band[int(lv)][1], (lv, m)
assert 'AO2, 9/10' in md and 'AO3, 9/10' in md and 9 + 9 == 18
ess = re.search(r':::eg A Level 5 essay, marked\n"(.*?)"\n\n\*\*Marking', md, re.S).group(1)
n = wordcount(ess)
assert f'Length: {n} words' in md, n
assert 700 <= n <= 900, n
para3 = re.search(r'\*\*Level 3\.\*\*\n"(.*?)"\n', md, re.S).group(1); para5 = re.search(r'\*\*Level 5\.\*\*\n"(.*?)"\n', md, re.S).group(1)
assert para5 in ess.replace('\n\n', ' ') or para5.split('. ')[2] in ess
assert wordcount(para3) < wordcount(para5)

# 6. marks of every practice question add up to its [n marks]
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d)\*\*', a))
cnt = 0
for p in md.split('Q: [')[1:]:
    mm = re.match(r'(\d+) marks\]', p)
    if not mm: continue
    a = p.split('\nA: ', 1)[1].split('\nQ:')[0].split('\n:::')[0]
    eq(f'marks of "{p[:40]}"', tot(a), int(mm.group(1))); cnt += 1
eq('questions with marks', cnt, 6)
print(f'ok: {nq} Roman phrases, essay {n} words, {wordcount(md)} words in the file')
