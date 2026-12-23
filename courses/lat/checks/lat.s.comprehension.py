# checks/lat.s.comprehension.py: the two passages against data/texts, the mark totals, the infinitives and the word counts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.s.comprehension'); R = rows(md)

# --- the shape of Section A (FACTS 3, 2): 25 + 10 + 15 = 50; the 2025 comprehension 5+2+6+5+6+1; grammar 4x2 + 3 + 2 + 2
eq('2025 comprehension', 5 + 2 + 6 + 5 + 6 + 1, 25); eq('2025 grammar', 4 * 2 + 3 * 1 + 2 * 1 + 2 * 1, 15); eq('section A', 25 + 10 + 15, 50)
eq('minutes', 5 + 25 + 15 + 15 + 15, 75); eq('minutes per mark', 75 / 50, 1.5)
for s in ('32 marks out of 50', 'the A* grade was 37', '75 minutes', 'June 2025'): assert s in md, s
assert 'Section A: comprehension and grammar' in md and 'Section B: prose composition' in md

# --- the passages: every printed part is in the text, the counts are right
def passage(ref_start):
    lines = md.splitlines(); i = next(k for k, l in enumerate(lines) if l.startswith('> **' + ref_start)); out = []
    for l in lines[i + 1:]:
        if not l.startswith('> '): break
        out.append(re.sub(r'^> <sup>\d+</sup>\s*', '', l))
    return out
def words(sec): return sum(len(re.sub(r'[()]', '', s).split()) for s in sec)
C = passage('Caesar, Gallic War 5.44.1–6'); eq('Caesar parts', len(C), 6); eq('Caesar words', words(C), 111); assert 'The passage has 111 words in six parts' in md
P = passage('Pliny, Letters 6.20.5–10'); eq('Pliny parts', len(P), 7); eq('Pliny words', words(P), 220); assert 'The passage has 220 words in seven parts' in md
eq('Caesar 5.44.1-6 is whole', _norm(' '.join(C)), _norm(' '.join(text('caesar-bg')[f'5.44.{i}'] for i in range(1, 7))))
eq('Pliny 6.20.5-10 is whole', _norm(' '.join(P)), _norm(' '.join(text('pliny')[f'6.20.{i}'] for i in range(5, 11))))
pt = passage('Caesar, Gallic War 5.44.7–11 (shortened)'); eq('short Caesar parts', len(pt), 4)

# --- the mark totals of the Pliny paper and the Caesar exercises (each Q: [n marks] is also summed by `check`)
eq('Pliny comprehension', 5 + 4 + 1 + 5 + 6 + 4, 25); eq('Pliny grammar', 8 + 3 + 2 + 2, 15); eq('Pliny paper', 25 + 10 + 15, 50)
for s in ('Pliny paper, comprehension (25 marks)', 'Pliny paper, translation (10 marks)', 'Pliny paper, grammar (15 marks)'): assert s in md, s

# --- infinitives given as answers, from the rule (regular verbs) and from Allen and Greenough (the rest, typed)
V = {'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'frangō': verb(3, 'frangō', 'frangere', 'frēg', 'frāct'), 'dispōnō': verb(3, 'dispōnō', 'dispōnere', 'disposu', 'disposit'),
     'audeō': verb(2, 'audeō', 'audēre'), 'rumpō': verb(3, 'rumpō', 'rumpere', 'rūp', 'rupt'), 'agō': verb(3, 'agō', 'agere', 'ēg', 'āct'),
     'faciō': verb('3io', 'faciō', 'facere', 'fēc', 'fact'), 'dūcō': verb(3, 'dūcō', 'dūcere', 'dūx', 'duct'), 'dēiciō': verb('3io', 'dēiciō', 'dēicere', 'dēiēc', 'dēiect'),
     'recipiō': verb('3io', 'recipiō', 'recipere', 'recēp', 'recept'), 'dīcō': verb(3, 'dīcō', 'dīcere', 'dīx', 'dict'), 'trāiciō': verb('3io', 'trāiciō', 'trāicere', 'trāiēc', 'trāiect')}
for k, inf in (('capiō', 'capere'), ('frangō', 'frangere'), ('dispōnō', 'dispōnere'), ('audeō', 'audēre'), ('rumpō', 'rumpere'), ('agō', 'agere'), ('faciō', 'facere'), ('dūcō', 'dūcere'),
               ('dēiciō', 'dēicere'), ('recipiō', 'recipere'), ('dīcō', 'dīcere'), ('trāiciō', 'trāicere')):
    eq(f'infinitive of {k}', V[k]['inf', 'pres', 'act'], inf); has(md, inf)
eq('ruptus', V['rumpō']['part', 'perf'], 'ruptus')
IRR = {'loquor': 'loquī', 'reor': 'rērī', 'patior': 'patī', 'sequor': 'sequī', 'subsequor': 'subsequī', 'egredior': 'egredī', 'possum': 'posse', 'ferō': 'ferre', 'eō': 'īre'}   # Allen and Greenough, typed
has(md, *IRR.values())
eq('perfect forms in the table', [V['frangō']['perf', 'ind', 'act'][5], V['capiō']['perf', 'ind', 'act'][2]], ['frēgērunt', 'cēpit'])
eq('gerund and gerundive', [verb(3, 'mittō', 'mittere', 'mīs', 'miss')['gerund'], verb(3, 'legō', 'legere', 'lēg', 'lect')['gerundive']], ['mittendum', 'legendus'])
eq('future participle', verb(3, 'mittō', 'mittere', 'mīs', 'miss')['part', 'fut'], 'missūrus'); has(md, 'missūrus', 'mittendī', 'legendus', 'monitus', 'ductū')
eq('vidēbāmus', verb(2, 'videō', 'vidēre', 'vīd', 'vis')['imp', 'ind', 'act'][3], 'vidēbāmus')
eq('present infinitive passive of resorbeō', verb(2, 'resorbeō', 'resorbēre')['inf', 'pres', 'pass'], 'resorbērī')
eq('quassātīs', 'quassāt' + 'īs', 'quassātīs')

# --- every Latin phrase of 4 or more words: Roman ones are in the texts, ours are listed
n = quotes(md, 'caesar-bg', 'pliny', 'livy', ours=[
    'ratus ante noctem agendum esse',  # OCR's adapted Sallust, June 2025 Paper 2 (FACTS 4)
    'urbe capta rex fugit', 'cum rex venisset, omnes tacebant', 'cum ad portum venissent, naves viderunt.',
    'cum Romani fortissime pugnarent, hostes tamen vicerunt.', 'cum nuntius non rediret, rex timebat.', 'eos monuit ut redirent', 'tam infirmi erant ut ambulare non possent', 'ut ambulare non possent'])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
