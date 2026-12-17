# checks/lat.g.time.py: subjunctive forms against the rule, every Roman sentence against data/texts, principal parts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.time'); R = rows(md)

# every subjunctive in our own sentences and tables: (form without macrons, verb, tense, person index 0-5)
VID = (2, 'videō', 'vidēre', 'vīd', 'vīs'); MIT = (3, 'mittō', 'mittere', 'mīs', 'miss'); VINC = (3, 'vincō', 'vincere', 'vīc', 'vict'); AUD = (4, 'audiō', 'audīre', 'audīv', 'audīt')
VEN = (4, 'veniō', 'venīre', 'vēn', 'vent'); DEF = (3, 'defendō', 'defendere', 'defend', 'defens'); DIC = (3, 'dīcō', 'dīcere', 'dīx', 'dict'); PET = (3, 'petō', 'petere', 'petīv', 'petīt')
EXP = (3, 'expellō', 'expellere', 'expul', 'expuls'); CIRC = (3, 'circumagō', 'circumagere', 'circumēg', 'circumāct'); TIM = (2, 'timeō', 'timēre', 'timu', '')
OBI = ('3io', 'obiciō', 'obicere', 'obiēc', 'obiect'); PERV = (4, 'perveniō', 'pervenīre', 'pervēn', 'perventum'); ADV = (4, 'adveniō', 'advenīre', 'advēn', 'advent'); REL = (3, 'relinquō', 'relinquere', 'relīqu', 'relict')
IMP, PLU = ('imp', 'subj', 'act'), ('plup', 'subj', 'act')
CHECKS = [
    ('vidisset', VID, PLU, 2), ('misisset', MIT, PLU, 2), ('vinceret', VINC, IMP, 2), ('vicisset', VINC, PLU, 2), ('audiret', AUD, IMP, 2), ('audivisset', AUD, PLU, 2),
    ('venisset', VEN, PLU, 2), ('vidissent', VID, PLU, 5), ('defenderent', DEF, IMP, 5), ('dixisset', DIC, PLU, 2), ('peteret', PET, IMP, 2), ('expulisset', EXP, PLU, 2),
    ('circumagerent', CIRC, IMP, 5), ('timeret', TIM, IMP, 2), ('pervenirent', PERV, IMP, 5), ('advenirent', ADV, IMP, 5), ('relinqueretur', REL, ('imp', 'subj', 'pass'), 2),
    ('obicerentur', OBI, ('imp', 'subj', 'pass'), 5), ('audiret', AUD, IMP, 2)]
for form, spec, key, i in CHECKS:
    got = strip(verb(*spec)[key][i]); assert got == form, f'{spec[1]} {key} {i}: rule gives {got}, chapter says {form}'
# the Forms question: imperfect and pluperfect subjunctive, 3rd singular, of vincō and audiō
has(md, 'vinceret, vicisset', 'audiret, audivisset')
eq('vinceret, vicisset; audiret, audivisset', [verb(*VINC)['imp', 'subj', 'act'][2], verb(*VINC)['plup', 'subj', 'act'][2], verb(*AUD)['imp', 'subj', 'act'][2], verb(*AUD)['plup', 'subj', 'act'][2]],
   ['vincēret'.replace('ē', 'e'), 'vīcisset', 'audīret', 'audīvisset'])
eq('warm-up pluperfects', [verb(*VID)['plup', 'subj', 'act'][2], verb(*MIT)['plup', 'subj', 'act'][2]], ['vīdisset', 'mīsisset'])
has(md, 'vīdisset', 'mīsisset')

# principal parts printed in the chapter
for c, a, b, ps, ss in ((3, 'crēscō', 'crēscere', 'crēv', 'crēt'), (3, 'claudō', 'claudere', 'claus', 'claus'), (3, 'percellō', 'percellere', 'perculī'[:-1], 'perculs'),
                        (3, 'ēdūcō', 'ēdūcere', 'ēdūx', 'ēduct'), (3, 'vincō', 'vincere', 'vīc', 'vict'), (4, 'audiō', 'audīre', 'audīv', 'audīt'), (3, 'mittō', 'mittere', 'mīs', 'miss')):
    v = verb(c, a, b, ps, ss); got = f"{v['pres','ind','act'][0]}, {v['inf','pres','act']}, {v['perf','ind','act'][0]}, {v['part','perf']}"
    eq(f'principal parts of {a}', got, f'{a}, {b}, {ps}ī, {ss}us'); has(md, got)
has(md, 'videō, vidēre, vīdī, vīsus', 'orior, orīrī, ortus sum', 'proficīscor, proficīscī, profectus sum', 'concīdō, concīdere, concīdī', 'discēdō, discēdere, discessī', 'incingō, incingere, incīnxī')

# table of the cum clauses: same time = imperfect, earlier = pluperfect (the example sentences)
t = [r for r in R if len(r) == 4 and r[0] in ('same time', 'earlier')]
assert [r[1] for r in t] == ['imperfect', 'pluperfect'], t

# the time words and moods in the master table
for w in ('postquam', 'ubi', 'simul atque', 'dum', 'donec', 'quoad', 'antequam', 'priusquam', 'quod', 'quia', 'quoniam', 'quamquam', 'etsi', 'quamvis', 'licet'): assert w in md, w

OURS = [
    'urbe capta consul discessit', 'timebat ne hostes venirent.', 'postquam, ubi, ut, dum, cum', 'cum Caesar venit, Galli timent', 'vix ad flumen pervenerant, cum hostes impetum fecerunt.',
    'cum rex adesset, milites tacuerunt.', 'cum rex venisset, milites tacuerunt.', 'cum rex fortis sit, milites eum amant', 'consul exspectavit dum milites ad flumen pervenirent',
    'dum rex dormit, hostes venerunt', 'dum vixit, rex bonus fuit', 'quamquam rex aderat, milites non timebant.', 'quamvis rex adesset, milites non timebant.',
    'cum rex adesset, milites tamen non timebant.', 'coepit, prehendit, rogavit, promisit', 'cum rex hoc audivisset, discessit', 'postquam consul venit, hostes fugerunt',
    'priusquam hostes ad urbem pervenire possent', 'cum nuntius venisset, consul, quamquam timebat, exercitum eduxit priusquam hostes ad urbem pervenire possent.',
    'dum rex dormit, hostes venerunt.', 'cum rex fortis esset, milites eum amabant.', 'cum rex fortis esset, milites tamen eum non amabant.', 'postquam consul ad urbem pervenit, portas clausit.',
    'dum nautae dormiunt, tempestas coorta est.', 'rex, priusquam hostes advenerunt, urbem reliquit.', 'rex urbem reliquit priusquam hostes advenirent.',
    'nuntius, quod hostes timeret, in urbe mansit.', 'vix pontem transierant, cum hostes impetum fecerunt.', 'postquam rex mortuus est, populus timebat.',
    'cum rex mortuus esset, populus timebat', 'quamquam hostes multi erant, milites non fugerunt.', 'cum hostes multi essent, milites tamen non fugerunt.',
    'cum Caesar in Galliam venit, Galli timuerunt.', 'cum Caesar in Galliam venisset, Galli timuerunt.', 'cum Caesar in Gallia esset, Galli tamen non timuerunt.',
    'vix ad flumen pervenerant, cum hostes impetum fecerunt', 'cum fortis esset, tamen non pugnavit']
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'seneca-ep', 'ars', 'roscius', 'aeneid', 'annals', 'caesar-bg', 'amores', ours=OURS)
assert n >= 30, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
