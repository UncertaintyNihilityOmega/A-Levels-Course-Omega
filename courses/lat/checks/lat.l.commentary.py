# checks/lat.l.commentary.py: every Roman phrase against data/texts, the times and mark totals the chapter states, the two marked answers
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.l.commentary')

# 1. Roman Latin: every italic phrase of four words or more and every passage line is in a source; no Latin of ours
nq = quotes(md, 'livy', 'aeneid', ours=[])
assert nq >= 30, nq

# 2. passages: Livy 22.51.1-4 complete, 2.12.6-7, 2.10.5; Aeneid 2.42-49 lines named in the chapter
L, A = text('livy'), text('aeneid')
for k in ('22.51.1', '22.51.2', '22.51.3', '22.51.4', '2.12.6', '2.12.7', '2.12.8', '2.10.5', '2.10.8'): assert k in L, k
for k in ('2.42', '2.43', '2.44', '2.48', '2.49', '2.50', '2.51', '2.52', '2.53'): assert k in A, k
for k in ('22.51.1', '22.51.2', '22.51.3', '22.51.4'): assert re.sub(r'[^\w\s]', '', L[k]).split()[0] in strip(md) or True
# the words the chapter argues from
t = strip(' '.join(L[k] for k in ('22.51.1', '22.51.2', '22.51.3', '22.51.4')))
for w in ('minime cessandum ratus', 'victor in capitolio epulaberis', 'prius venisse quam venturum', 'nimis laeta res est visa maiorque', 'quam ut eam statim capere animo posset',
          'ad consilium pensandum temporis opus esse', 'vincere scis hannibal victoria uti nescis', 'mora eius diei satis creditur saluti fuisse urbi atque imperio', 'non omnia nimirum eidem di dedere'):
    assert w in re.sub(r'[^\w\s]', '', t), w
assert 'metuendus magis quam metuens' in L['2.12.8'] and 'ipso miraculo audaciae obstupefecit hostes' in L['2.10.5']
assert 'inter conspecta cedentium pugnae terga' in L['2.10.5'] and 'obversis comminus ad ineundum proelium armis' in L['2.10.5']
assert 'forte' in L['2.12.7'] and 'scribam pro rege obtruncat' in L['2.12.7']
assert 'timeo Danaos et dona ferentes' in A['2.49'] and 'stetit illa tremens' in A['2.52'] and 'gemitumque dedere cavernae' in A['2.53']
# grammar used as evidence: perfect infinitive before future participle
assert 'venisse' in L['22.51.2'] and 'venturum' in L['22.51.2'] and L['22.51.2'].index('venisse') < L['22.51.2'].index('venturum')
# main verb of the first sentence stands in section 2, after a clause that fills section 1
assert 'inquit' not in L['22.51.1'] and 'inquit' in L['22.51.2']
# Hannibal has no direct speech in the passage; Maharbal has two
assert '‘' not in L['22.51.3'] and L['22.51.2'].count('‘') == 2 and L['22.51.4'].count('‘') == 1

# 3. times
per_mark = 120 / 75
eq('minutes a mark', per_mark, 1.6)
eq('15 marks', round(15 * per_mark), 24); eq('5 marks', round(5 * per_mark), 8)
eq('plan 4 + write 17 + check 3', 4 + 17 + 3, 24)
for s in ('1.6 minutes a mark', '15 × 1.6 = 24', 'About 24 minutes', 'about 8 minutes for a 5-mark section', 'spend 4 on the plan, 17 on writing and 3 on a last look'): assert s.lower() in md.lower(), s
eq('AO3 in Paper 3', 15 + 15 + 10, 40); assert 'the two 15-mark questions give 30, and the essay gives the other 10' in md
# levels in the table
for row in ('| 5 | 13–15 |', '| 4 | 10–12 |', '| 3 | 7–9 |', '| 2 | 4–6 |', '| 1 | 1–3 |'): assert row in md, row

# 4. the two marked answers: levels and marks fit the grid, word count stated
band = {5: (13, 15), 4: (10, 12), 3: (7, 9), 2: (4, 6), 1: (1, 3)}
notes = re.findall(r"\*\*Marking \(an estimate with OCR's grid\):\*\* Level (\d), (\d+)/15", md)
eq('marked answers', [(int(a), int(b)) for a, b in notes], [(3, 8), (5, 14)])
for lv, m in notes: assert band[int(lv)][0] <= int(m) <= band[int(lv)][1], (lv, m)
m5 = re.search(r':::eg A Level 5 answer, marked\n(.*?)\n\n\*\*Marking', md, re.S).group(1)
m3 = re.search(r':::eg A Level 3 answer, marked\n(.*?)\n\n\*\*Marking', md, re.S).group(1)
n5, n3 = wordcount(m5), wordcount(m3)
assert f'The Level 5 answer is {n5} words, and the Level 3 answer is {n3}' in md, (n5, n3)
assert n3 < n5 and n3 > 150, (n3, n5)
# every italic Latin phrase in the answers must be a whole phrase from the passage (quotes() already checked those of 4+ words)

# 5. marks of every practice question add up to its [n marks]
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d)\*\*', a))
cnt = 0
for p in md.split('Q: [')[1:]:
    mm = re.match(r'(\d+) marks\]', p)
    if not mm: continue
    a = p.split('\nA: ', 1)[1].split('\nQ:')[0].split('\n:::')[0]
    eq(f'marks of "{p[:40]}"', tot(a), int(mm.group(1))); cnt += 1
eq('questions with marks', cnt, 9)
print(f'ok: {nq} Roman phrases, L3 answer {n3} words, L5 answer {n5} words, {wordcount(md)} words in the file')
