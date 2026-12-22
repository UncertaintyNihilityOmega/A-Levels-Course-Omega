# checks/lat.p.apuleius3.py: Apuleius, Metamorphoses: the English parts (5.28-31, 6.1-6, 6.21 rest - 24) and the essay (Group 2)
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.p.apuleius3'); T = text('apuleius'); E = text('apuleius-en')

# the English parts: 4 + 6 + 3 chapters and the end of 6.21
english = ['5.28', '5.29', '5.30', '5.31'] + [f'6.{n}' for n in range(1, 7)] + ['6.22', '6.23', '6.24']
eq('thirteen chapters', len(english), 13); has(md, 'thirteen chapters and the end of a fourteenth')
for n in english + ['6.21']: assert n in E, f'{n} is not saved in apuleius-en.txt'
assert E['6.21'].split('dormiens cadaver')[1].lstrip('. ').startswith('sed Cupido iam cicatrice solida')
eq('4 + 6 + 3', 4 + 6 + 3, 13)
# the parts of the Latin are in the other file: 6.7-6.20 whole and 6.21 down to cadaver
assert all(f'6.{n}' in T for n in range(7, 22))

# facts from the English text
assert 'in poenam decem milium nummum' in E['6.23']; has(md, 'ten thousand sesterces')
assert 'quatuor candidae columbae' in E['6.6']; has(md, 'four white doves')
assert 'Sami' in E['6.4'] and 'Carthaginis' in E['6.4'] and 'Inachi' in E['6.4']; has(md, 'Samos', 'Carthage', 'Argos')
assert 'Zygiam' in E['6.4'] and 'Lucinam' in E['6.4']
assert 'avis peralba illa gavia' in E['5.28']; has(md, 'white gull')
assert 'sobrietas' in E['5.30'] or 'sobrietate' in E['5.30']
assert 'quam voluptatem nominamus' in E['6.24'] and 'convenit in manum Cupidinis' in E['6.24']
assert 'Vulcanus cenam coquebat' in E['6.24']
assert 'nuptias non impares sed legitimas' in E['6.23'] and 'impares enim nuptiae' in T['6.9']
assert 'praestare me pudor non sinit' in E['6.4'] and 'malam gratiam subire nequeo' in E['6.3']
assert 'masculum tandem sumis animum' in E['6.5']
assert 'Psychen innoxio punctulo sagittae suae suscitat' in E['6.21']
assert 'felix vero ego' in T['6.9'] and 'caerulum supercilium' in T['6.7']
# Psyche goes out to die three times in the Latin: 12, 14, 17
assert 'habitura' in T['6.12'] and 'inventura' in T['6.14'] and 'datura praecipitem' in T['6.17']

# the exam years line, exactly
has(md, '(Group 2, read in Latin: Apuleius, *Metamorphoses* 6.7–21 (*… cadaver*); read in English: *Metamorphoses* 5.28–31, 6.1–6 and 6.21 (rest) – 24)')

# the marking line of the essay: AO2 9 + AO3 9 = 18
eq('essay marks', 9 + 9, 18); has(md, 'Level 5, 18/20', 'AO2, 9/10', 'AO3, 9/10')
# the ceilings are the two in the mark scheme (FACTS 3)
has(md, 'Level 4 at most (16 marks)', 'Level 3 at most (12 marks)')
# the plan question: 1 + 2 + 2 + 2 + 1 + 1 = 9
eq('plan marks', 1 + 2 + 2 + 2 + 1 + 1, 9)
# 5 + 27 + 3 = 35 minutes
eq('35 minutes', 5 + 27 + 3, 35)

# the essay word count stated
m = re.search(r'A Level 5 essay, marked\n"(.*?)"\n\n\*\*Marking', md, re.S)
words = len(m.group(1).split())
says = re.search(r'Length: about (\d+) words, about (\d+) minutes', md)
assert says, 'the length line of the essay'
assert abs(words - int(says.group(1))) <= 15, f'essay is {words} words, chapter says {says.group(1)}'
eq('minutes at 30 words a minute', round(int(says.group(1)) / 30), int(says.group(2)))

# ours: none; every Latin phrase is Roman
n = quotes(md, 'apuleius', 'apuleius-en', ours=[])
assert n >= 100, n
print(f'ok: {n} Roman phrases checked, essay {words} words, {wordcount(md)} words in the file')
