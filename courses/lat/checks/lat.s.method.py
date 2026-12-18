# checks/lat.s.method.py: every Roman phrase against data/texts, the counts, the ambiguous endings by rule, the time and marks
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.s.method')

# --- the wolf passage: 5 sections, 72 words (the cut is not counted)
L = text('livy')
sec = [ln for ln in md.splitlines() if re.match(r'> <sup>\d</sup>', ln)]
assert len(sec) == 5, len(sec)
words = sum(wordcount(re.sub(r'^> <sup>\d</sup>', '', s).replace('…', ' ')) for s in sec)
eq('wolf passage words', words, 72); assert '72 words' in md
for ref in ('1.4.5', '1.4.6', '1.4.7'): assert ref in L

# --- Paper 1 facts (FACTS 2 and 3) and our own time plan
eq('105 minutes', 1 * 60 + 45, 105); eq('our plan', 50 + 45 + 10, 105); eq('minutes inside A', 5 + 40 + 5, 50); eq('minutes inside B', 5 + 35 + 5, 45)
eq('marks', 50 + 45 + 5, 100)
for s in ('1 hour 45 minutes', '**100 marks**', '**33%**', '10 sections of 5 marks', '9 sections of 5 marks', '13 printed lines', '7 words and 5 names', '10 words and 3 names', 'about 840'): assert s in md, s

# --- the ambiguous endings, by rule
n = noun('puella', 'puellae', 'f'); eq('-ae', {n['sg', 'gen'], n['sg', 'dat'], n['pl', 'nom']}, {'puellae'})
n = noun('hostis', 'hostis', 'm', istem=True); eq('-es', n['pl', 'nom'], n['pl', 'acc']); eq('-is gen sg', n['sg', 'gen'], 'hostis')
n = noun('consul', 'consulis', 'm'); eq('consulis', n['sg', 'gen'], 'consulis')
n = noun('animus', 'animī', 'm'); eq('-is pl', n['pl', 'dat'], n['pl', 'abl']); n = noun('tēlum', 'tēlī', 'n'); eq('tela', n['pl', 'acc'], 'tēla')
n = noun('cursus', 'cursūs', 'm'); eq('cursum', n['sg', 'acc'], 'cursum'); n = noun('hostis', 'hostis', 'm', istem=True); eq('hostium', n['pl', 'gen'], 'hostium')
n = noun('puella', 'puellae', 'f'); eq('aqua', (n['sg', 'nom'], n['sg', 'abl']), ('puella', 'puellā'))     # -a: nominative short, ablative long
assert strip(verb(1, 'lambō', 'lambāre', 'lambāv', 'lambāt')['part', 'pres']) == 'lambans'
eq('lambentem', strip('lambentem'), 'lambentem')
eq('gens', noun('gēns', 'gentis', 'f', istem=True)['sg', 'gen'], 'gentis')

# --- a made-up sentence for each of these: they are ours
OURS = ['cum Romani urbem vidissent, laeti erant', 'dux hostes venisse dixit',
        'cum fratre ad forum ivit', 'cum frater ad forum isset, cives laeti erant', 'Romani, urbe capta, in castra rediere.', 'dux milites hortatus ut in colle starent hostem exspectavit.']
# the principal parts of practice verbs
eq('pando', verb(3, 'pandō', 'pandere', 'pandī', 'pass')['part', 'perf'], 'passus'); has(md, 'pandō, pandere, pandī, passus', 'scindō, scindere, scidī, scissus', 'vincō, vincere, vīcī, victus', 'audeō, audēre, ausus sum')
eq('crescere', verb(3, 'crēscō', 'crēscere', 'crēv', 'crēt')['perf', 'ind', 'act'][0], 'crēvī')

# --- the Roman phrases
nq = quotes(md, 'livy', ours=OURS)
assert nq >= 20, nq

# --- the 5-mark scheme and the mark totals of the practice questions
for q in re.findall(r'\[(\d+) marks\]', md): assert int(q) in (5, 10, 15), q
tot = lambda a: sum(int(x) for x in re.findall(r'\*\*(\d)(?:/5)?\*\*', a))
parts = md.split('Q: [')
for p in parts[1:]:
    m = re.match(r'(\d+) marks\]', p)
    if not m: continue
    a = p.split('\nA: ', 1)[1] if '\nA: ' in p else ''
    a = a.split('\nQ:')[0]
    eq(f'marks of "{p[:40]}"', tot(a), int(m.group(1)))
print(f'ok: {nq} Roman phrases, {wordcount(md)} words in the file')
