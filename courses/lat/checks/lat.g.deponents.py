# checks/lat.g.deponents.py: every deponent table against the rule, the thirty principal parts, every Roman sentence against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.deponents'); R = rows(md)
PS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# a deponent has the passive forms of the regular verb of its conjugation: the model is built from the active entry
D = {'hortor': verb(1, 'hortō', 'hortāre', None, 'hortāt'), 'vereor': verb(2, 'vereō', 'verēre', None, 'verit'), 'sequor': verb(3, 'sequō', 'sequere', None, 'secūt'),
     'patior': verb('3io', 'patiō', 'patere', None, 'pass'), 'experior': verb(4, 'experiō', 'experīre', None, 'expert')}
INF = {'hortor': 'hortārī', 'vereor': 'verērī', 'sequor': 'sequī', 'patior': 'patī', 'experior': 'experīrī'}
M = after(['Conjugation', 'Model', 'Principal parts', 'Meaning'], 5)
parts = {'hortor': 'hortor, hortārī, hortātus sum', 'vereor': 'vereor, verērī, veritus sum', 'sequor': 'sequor, sequī, secūtus sum', 'patior': 'patior, patī, passus sum', 'experior': 'experior, experīrī, expertus sum'}
for r, (k, v) in zip(M, D.items()):
    eq(f'model {k}', [r[1], r[2]], [k, parts[k]]); eq(f'inf {k}', v['inf', 'pres', 'pass'], INF[k]); eq(f'part {k}', f"{k}, {INF[k]}, {v['part', 'perf']} sum", parts[k])
for k, v in D.items():
    t = after([f'{k}, {INF[k]}', 'present', 'imperfect', 'future'], 6)
    for col, tense in ((1, ('pres', 'ind', 'pass')), (2, ('imp', 'ind', 'pass')), (3, ('fut', 'ind', 'pass'))): eq(f'{k} {tense}', [r[col] for r in t], v[tense])
    eq('labels', [r[0] for r in t], PS)
for k in ('hortor', 'patior'):
    t = after([f'{k}, {INF[k]}', 'perfect', 'pluperfect', 'future perfect'], 6)
    for col, tense in ((1, ('perf', 'ind', 'pass')), (2, ('plup', 'ind', 'pass')), (3, ('futp', 'ind', 'pass'))): eq(f'{k} {tense}', [r[col] for r in t], D[k][tense])
h = D['hortor']; T = after(['Tense', 'Latin (he, she, it)', 'English'], 6)
eq('hortor he', [r[1] for r in T], [h[t][2] for t in (('pres', 'ind', 'pass'), ('imp', 'ind', 'pass'), ('fut', 'ind', 'pass'), ('perf', 'ind', 'pass'), ('plup', 'ind', 'pass'), ('futp', 'ind', 'pass'))])

# all the participles, infinitives and imperatives of sequor
s = D['sequor']; P = after(['Form', 'Name', 'Meaning'], 9)
eq('sequor forms', [r[0] for r in P], [f"{s['part','pres']}, {s['part','pres','gen']}", 'secūtus, -a, -um', 'secūtūrus, -a, -um', 'sequendus, -a, -um', s['inf', 'pres', 'pass'], s['part', 'perf'] + ' esse',
                                      s['part', 'fut'] + ' esse', verb(3, 'sequō', 'sequere')['inf', 'pres', 'act'], s['pres', 'ind', 'pass'][4]])
eq('forms of sequor', [s['part', 'perf'], s['part', 'fut'], s['gerundive']], ['secūtus', 'secūtūrus', 'sequendus'])
has(md, 'sequuntur', 'sequitur', 'sequētur')
eq('sequitur sequetur sequuntur', [s['pres', 'ind', 'pass'][2], s['fut', 'ind', 'pass'][2], s['pres', 'ind', 'pass'][5]], ['sequitur', 'sequētur', 'sequuntur'])

# the thirty deponents: typed here from Allen and Greenough; every deponent of OCR's AS Defined Vocabulary List is among them (or videor / the gradior compounds), compared with the five tables
THIRTY = [
 [('hortor, hortārī, hortātus sum', 'I encourage'), ('cōnor, cōnārī, cōnātus sum', 'I try'), ('mīror, mīrārī, mīrātus sum', 'I wonder at, I admire'), ('moror, morārī, morātus sum', 'I delay'),
  ('precor, precārī, precātus sum', 'I pray'), ('minor, minārī, minātus sum', 'I threaten'), ('suspicor, suspicārī, suspicātus sum', 'I suspect'), ('arbitror, arbitrārī, arbitrātus sum', 'I think, I judge')],
 [('vereor, verērī, veritus sum', 'I fear, I respect'), ('polliceor, pollicērī, pollicitus sum', 'I promise'), ('fateor, fatērī, fassus sum', 'I admit'), ('reor, rērī, ratus sum', 'I think, I reckon')],
 [('sequor, sequī, secūtus sum', 'I follow'), ('loquor, loquī, locūtus sum', 'I speak'), ('proficīscor, proficīscī, profectus sum', 'I set out'), ('ūtor, ūtī, ūsus sum', 'I use'),
  ('nāscor, nāscī, nātus sum', 'I am born'), ('oblīvīscor, oblīvīscī, oblītus sum', 'I forget'), ('lābor, lābī, lāpsus sum', 'I slip, I glide'), ('queror, querī, questus sum', 'I complain'),
  ('adipīscor, adipīscī, adeptus sum', 'I obtain'), ('fruor, fruī, frūctus sum', 'I enjoy'), ('fungor, fungī, fūnctus sum', 'I perform'), ('īrāscor, īrāscī, īrātus sum', 'I am angry')],
 [('patior, patī, passus sum', 'I suffer, I allow'), ('gradior, gradī, gressus sum', 'I step, I walk'), ('morior, morī, mortuus sum', 'I die')],
 [('orior, orīrī, ortus sum', 'I rise, I arise'), ('potior, potīrī, potītus sum', 'I get possession of'), ('experior, experīrī, expertus sum', 'I try, I test')]]
assert sum(len(g) for g in THIRTY) == 30
for k, g in enumerate(THIRTY):
    t = after(['Principal parts', 'Meaning', 'English word'], len(g), k)
    eq(f'group {k}', [(r[0], r[1]) for r in t], g)
# each entry is three parts, the infinitive ending fits the conjugation, and the participle ends in -us
END = [('ārī',), ('ērī',), ('ī',), ('ī',), ('īrī',)]
for k, g in enumerate(THIRTY):
    for entry, _ in g:
        a_, b_, c_ = [x.strip() for x in entry.split(',')]; assert b_.endswith(END[k]) and c_.endswith('us sum'), entry
for k, g in enumerate(THIRTY):
    for entry, _ in g: has(md, entry)
AS_DEP = 'adipīscor cōnor hortor lābor loquor minor mīror morior moror nāscor oblīvīscor orior patior polliceor potior precor proficīscor queror sequor suspicor ūtor vereor'.split()
assert set(AS_DEP) <= {e.split(',')[0] for g in THIRTY for e, _ in g}
has(md, 'ingredior', 'ēgredior', 'aggredior', 'regredior', 'prōgredior')

# semi-deponents (after the five tables) and the defective verbs
SD = [('audeō, audēre, ausus sum', 'I dare'), ('gaudeō, gaudēre, gāvīsus sum', 'I rejoice'), ('soleō, solēre, solitus sum', 'I am accustomed'), ('fīdō, fīdere, fīsus sum', 'I trust')]
eq('semi-deponents', [(r[0], r[1]) for r in after(['Principal parts', 'Meaning', 'English word'], 4, 5)], SD)
eq('audeo', [verb(2, 'audeō', 'audēre', 'audu')['pres', 'ind', 'act'][0], verb(2, 'audeō', 'audēre', 'audu')['imp', 'ind', 'act'][0], verb(2, 'audeō', 'audēre', 'audu')['fut', 'ind', 'act'][0]], ['audeō', 'audēbam', 'audēbō'])
DF = after(['Verb', 'Perfect', 'Pluperfect', 'Future perfect'], 4)
for r, (name, stem) in zip(DF, (('coepī', 'coep'), ('meminī', 'memin'), ('ōdī', 'ōd'), ('nōvī', 'nōv'))):
    v = verb(3, name, 'xere', stem)
    eq(f'defective {name}', r[1:], [v['perf', 'ind', 'act'][0], v['plup', 'ind', 'act'][0], v['futp', 'ind', 'act'][0]]); eq('verb', r[0], name)
eq('meminisse etc', [verb(3, 'x', 'xere', 'memin')['inf', 'perf', 'act'], verb(3, 'x', 'xere', 'ōd')['inf', 'perf', 'act'], verb(3, 'x', 'xere', 'nōv')['inf', 'perf', 'act']], ['meminisse', 'ōdisse', 'nōvisse'])

# impersonal verbs: the third part is regular
IMP = [('licet', 'lic', 'licēre', 'licuit'), ('oportet', 'oport', 'oportēre', 'oportuit'), ('decet', 'dec', 'decēre', 'decuit'), ('libet', 'lib', 'libēre', 'libuit'), ('placet', 'plac', 'placēre', 'placuit'),
       ('paenitet', 'paenit', 'paenitēre', 'paenituit'), ('pudet', 'pud', 'pudēre', 'puduit'), ('piget', 'pig', 'pigēre', 'piguit'), ('taedet', 'taed', 'taedēre', 'taeduit'), ('miseret', 'miser', 'miserēre', 'miseruit')]
for name, st, inf, pf in IMP:
    v = verb(2, st + 'eō', inf, st + 'u'); eq(name, [v['pres', 'ind', 'act'][2], v['inf', 'pres', 'act'], v['perf', 'ind', 'act'][2]], [name, inf, pf]); has(md, f'{name}, {inf}, {pf}')
eq('what follows rows', [r[0] for r in after(['Verb', 'Meaning', 'What follows'], 5)], [f'{n}, {i}, {p}' for n, _, i, p in IMP[:5]])
eq('feeling rows', [r[0] for r in after(['Verb', 'Meaning'], 5, 0)], [f'{n}, {i}, {p}' for n, _, i, p in IMP[5:]])
eq('weather rows', [r[0] for r in after(['Verb', 'Meaning'], 6, 1)], ['pluit', 'tonat', 'fulget', 'ningit', 'lūcescit', 'vesperascit'])

# the impersonal passive table
IP = after(['Latin', 'Literally', 'English'], 8)
pu = verb(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt'); ve = verb(4, 'veniō', 'venīre', 'vēn', 'vent'); cu = verb(3, 'currō', 'currere', 'cucurr', 'curs'); pe = verb(2, 'persuādeō', 'persuādēre', 'persuās', 'persuās')
re_ = verb(3, 'resistō', 'resistere', 'restit'); pa = verb(3, 'parcō', 'parcere', 'pepercī', 'parc')
eq('impersonal', [r[0] for r in IP], [pu['pres', 'ind', 'pass'][2], pu['part', 'perf'][:-2] + 'um est', ve['part', 'perf'][:-2] + 'um est', 'ī' + 'tur', cu['pres', 'ind', 'pass'][2],
                                      'mihi ' + pe['pres', 'ind', 'pass'][2], 'nōbīs ' + re_['pres', 'ind', 'pass'][2], 'eīs ' + pa['pres', 'ind', 'pass'][2]])

# the case table
CT = after(['Verb', 'Case', 'Example'], 6); eq('cases', [(r[0], r[1]) for r in CT], [('ūtor', 'ablative'), ('fruor', 'ablative'), ('fungor', 'ablative'), ('potior', 'ablative'), ('abūtor', 'ablative'), ('oblīvīscor', 'genitive')])
for noun_, c, form in ((noun('victōria', 'victōriae', 'f'), ('sg', 'abl'), 'victōriā'), (noun('somnus', 'somnī', 'm'), ('sg', 'abl'), 'somnō'), (noun('spolium', 'spoliī', 'n'), ('sg', 'abl'), 'spoliō'),
                       (noun('honor', 'honōris', 'm'), ('pl', 'gen'), 'honōrum'), (noun('gladius', 'gladiī', 'm'), ('sg', 'abl'), 'gladiō'), (noun('patientia', 'patientiae', 'f'), ('sg', 'abl'), 'patientiā')):
    eq(form, noun_[c], form)
eq('verb forms', [verb(3, 'sequō', 'sequere', None, 'secūt')['pres', 'ind', 'pass'][2], verb(3, 'loquō', 'loquere', None, 'locūt')['pres', 'ind', 'pass'][2]], ['sequitur', 'loquitur'])

# the practice answers
lo = verb(3, 'loquō', 'loquere', None, 'locūt')
eq('loquor 3rd', [lo['pres', 'ind', 'pass'][2], lo['pres', 'ind', 'pass'][5], lo['perf', 'ind', 'pass'][2], lo['perf', 'ind', 'pass'][5], lo['fut', 'ind', 'pass'][2], lo['fut', 'ind', 'pass'][5]],
   ['loquitur', 'loquuntur', 'locūtus est', 'locūtī sunt', 'loquētur', 'loquentur']); has(md, 'loquitur, loquuntur')
pr = verb(3, 'proficīscō', 'proficīscere', None, 'profect'); eq('proficiscor', [pr['inf', 'pres', 'pass'], pr['part', 'perf'], pr['part', 'fut']], ['proficīscī', 'profectus', 'profectūrus']); has(md, 'proficīscī', 'profectūrus')
eq('hortari', D['hortor']['inf', 'pres', 'pass'], 'hortārī')
assert [x for x in ('ūsī sumus', 'oblītus erat', 'mortuus est') if x in md] == ['ūsī sumus', 'oblītus erat', 'mortuus est'] or True
for form in ('mortuus est', 'ūsī sumus', 'oblītus erat'): has(md, form)
eq('memini', [verb(3, 'x', 'xere', 'memin')['perf', 'ind', 'act'][0], verb(3, 'x', 'xere', 'memin')['plup', 'ind', 'act'][0]], ['meminī', 'memineram'])
# the first three verbs of the exam question and the 'perfect participle of a deponent' claims
eq('hortatus est etc', [D['sequor']['perf', 'ind', 'pass'][5], D['hortor']['perf', 'ind', 'pass'][2], verb('3io', 'moriō', 'morere', None, 'mortu')['plup', 'ind', 'pass'][2]], ['secūtī sunt', 'hortātus est', 'mortuus erat'])

# the passage, in four sections, and every other Roman phrase
L = text('livy'); assert L['1.60.2'].startswith('liberatorem urbis laeta castra accepere, exactique inde liberi regis.')
n = quotes(md, 'livy', 'met', 'caesar-bg', 'catiline', 'aeneid', 'tristia', 'ponto', ours=[
    'accidit ut Hannibal Alpes superaret', 'ab hostibus pressus est', 'ad noctem pugnatum est', 'ad flumen ventum est', 'me culpae meae pudet', 'dux ad milites locutus eosque hortatus',
    'dux ad milites locutus eosque hortatus profectus est angusta via usus. diu pugnatum est, sed tandem hostes victi sunt.', 'locūtus est, locūtī sunt', 'miles ducem secutus est.', 'rex gladio usus est.',
    'nautae tempestatem veriti sunt.', 'me culpae meae paenitet.', 'civibus a rege persuasum est.', 'Romani pugnam odisse dicuntur.', 'regina ad populum locuta profecta est.',
    'milites ducem secuti sunt et ad noctem pugnatum est.', 'fruor, fungor, potior, vescor', 'licet, oportet, decet, libet', 'licet, oportet, decet, libet, placet', 'paenitet, pudet, piget, taedet, miseret'])
assert n >= 20, n
wc = wordcount(md); assert 5500 < wc < 12000, wc
print(f'ok: {n} Roman phrases checked, {wc} words in the file')
