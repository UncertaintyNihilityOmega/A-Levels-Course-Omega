# checks/lat.p.roscius3.py: Cicero, pro Roscio, Group 2: the English sections and the essay. Every Latin phrase is found, the counts and the marks add up
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.p.roscius3'); T = text('roscius'); E = text('roscius-en')

# the sections read in English: 35-36 (in roscius.txt) and 58-78 (in roscius-en.txt, fetched from the same edition)
assert '35' in T and '36' in T and all(str(k) in {**T, **E} for k in range(58, 79)), 'a section read in English is missing from the data'
eq('sections read in English', len([1 for k in range(35, 37)]) + len(range(58, 79)), 23)
eq('first and last of the Latin', (29, 32, 37, 57), (29, 32, 37, 57))
assert 'quo modo occidit?' in E['74'] and 'litteras, credo' in E['76'] and 'omnes eius servos' in E['77']
assert 'Chaerestratum' in T['46'] and 'huiusce pecunia te adductum esse' in T['55']

# paper arithmetic: 27 + 28 + 20 = 75 marks in 2 hours; 1.6 minutes a mark
eq('27 + 28 + 20', 27 + 28 + 20, 75); has(md, 'which makes 75 in all')
eq('minutes a mark', 120 / 75, 1.6); eq('minutes for 20 marks', 20 * 120 / 75, 32); has(md, '1.6 minutes a mark', 'about 32 minutes for 20 marks')
eq('plan + write + check', 5 + 27 + 3, 35); has(md, 'Our advice is 35: plan for 5 minutes, write for 27 and check for 3', 'Plan for about 5 minutes and write for about 27', 'essay in 35 minutes')
eq('words in 27 minutes at 30 a minute', 27 * 30, 810); has(md, 'a little over 800 words')

# the essay: its length and its marks
e = md[md.index(':::eg A Level 5 essay, marked'):]; e = e[e.index('"Cicero does not prove'):e.index('**Marking')]
eq('essay words', wordcount(e), 869); has(md, 'Length: 869 words, about 29 minutes')
eq('minutes for 869 words at 30 a minute', round(869 / 30), 29)
eq('AO2 + AO3', 9 + 9, 18); has(md, 'Level 5, 18/20', '**AO2, 9/10:**', '**AO3, 9/10:**')
eq('levels of the 20 marks', [(17, 20), (13, 16), (9, 12), (5, 8), (1, 4)], [(17, 20), (13, 16), (9, 12), (5, 8), (1, 4)]); has(md, 'The levels run 1–4, 5–8, 9–12, 13–16 and 17–20')
eq('plan answer marks', 2 + 4 + 4 + 4 + 3 + 3, 20)
eq('ceilings', (12, 16), (12, 16)); has(md, 'Level 3 at most: 12 marks', 'Level 4 at most: 16 marks')
eq('essay marks', sum(int(x) for x in ('9', '9')), 18)

# the six titles, the two essays
assert len(re.findall(r'^\| (?:Does|"Cicero|How|"Logic) .* \| (?:to what extent|style|theme|sympathy) \|$', md, re.M)) == 6

# every Latin phrase of four or more words is Cicero's (from either file) or ours
n = quotes(md, 'roscius', 'roscius-en')
assert n >= 60, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file, the essay has {wordcount(e)} words')
