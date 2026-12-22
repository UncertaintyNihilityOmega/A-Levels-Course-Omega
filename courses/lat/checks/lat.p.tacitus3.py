# checks/lat.p.tacitus3.py: Tacitus, Annals 14: the English parts (14-15, 20-21, 38-39, 51-57) and the essay (Group 2)
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.p.tacitus3'); T = text('annals')

# the English parts: 13 chapters in 4 groups
english = [14, 15, 20, 21, 38, 39, 51, 52, 53, 54, 55, 56, 57]
eq('chapters read in English', len(english), 13); has(md, 'thirteen chapters')
for n in english: assert f'14.{n}' in T, f'14.{n} is not saved in annals.txt'
eq('2 + 2 + 2 + 7', 2 + 2 + 2 + 7, 13)

# years: the consuls of 14.29 give AD 61; Nero's fourth consulship is AD 60 (14.20); Burrus and Octavia AD 62; 14-15 AD 59 (Agrippina murdered 59)
assert 'Nerone quartum Cornelio Cosso consulibus' in T['14.20'] and 'Caesennio Paeto et Petronio Turpiliano consulibus' in T['14.29']
has(md, 'AD 59', 'AD 60', 'AD 61', 'AD 62')
eq('Nero fourth consul in 60: 54 + 6', 54 + 6, 60)

# numbers from the Latin
assert 'duobus legionariorum milibus, octo auxiliarium cohortibus ac mille equitibus' in T['14.38']
has(md, '2,000 legionaries', '8 cohorts', '1,000 cavalry')
eq('Mummius 145 BC to AD 60 is about two hundred years', round(145 + 60, -2), 200)
assert 'ducentis iam annis' in T['14.21']; has(md, 'two hundred years', '145 BC')
assert 'quartus decimus annus' in T['14.53'] and 'octavus ut imperium obtines' in T['14.53']
has(md, 'fourteenth year', 'the eighth')
assert 'ad septuaginta milia' in T['14.33'] and 'octoginta milia' in T['14.37']
has(md, '70,000', '80,000')

# the marking line of the essay: AO2 9 + AO3 9 = 18
eq('essay marks', 9 + 9, 18); has(md, 'Level 5, 18/20', 'AO2, 9/10', 'AO3, 9/10')
# the ceilings are the two in the mark scheme (FACTS 3)
has(md, 'Level 4 at most (16 marks)', 'Level 3 at most (12 marks)')

# the essay word count stated
m = re.search(r'A Level 5 essay, marked\n"(.*?)"\n\n\*\*Marking', md, re.S)
words = len(m.group(1).split())
says = re.search(r'Length: about (\d+) words, about (\d+) minutes', md)
assert says, 'the length line of the essay'
assert abs(words - int(says.group(1))) <= 15, f'essay is {words} words, chapter says {says.group(1)}'
eq('minutes at 30 words a minute', round(int(says.group(1)) / 30), int(says.group(2)))

# ours: none; every Latin phrase is Roman
n = quotes(md, 'annals', ours=[])
assert n >= 100, n
print(f'ok: {n} Roman phrases checked, essay {words} words, {wordcount(md)} words in the file')
