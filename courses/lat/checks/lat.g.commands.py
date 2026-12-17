# checks/lat.g.commands.py: subjunctive forms against the rule, every Roman sentence against data/texts, principal parts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.commands'); R = rows(md)

# every subjunctive in a table or sentence of ours: (form without macrons, verb, tense, person index 0-5)
VEN = (4, 'veniō', 'venīre', 'vēn', 'vent'); REL = (3, 'relinquō', 'relinquere', 'relīqu', 'relict'); MUN = (4, 'mūniō', 'mūnīre', 'mūnīv', 'mūnīt')
POR = (1, 'portō', 'portāre', 'portāv', 'portāt'); SCR = (3, 'scrībō', 'scrībere', 'scrīps', 'scrīpt'); EXS = (1, 'exspectō', 'exspectāre', 'exspectāv', 'exspectāt')
FUG = ('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); GER = (3, 'gerō', 'gerere', 'gess', 'gest'); CAD = (3, 'cadō', 'cadere', 'cecid', 'cās'); VID = (2, 'videō', 'vidēre', 'vīd', 'vīs')
PERG = (3, 'pergō', 'pergere', 'perrēx', 'perrēct'); MIT = (3, 'mittō', 'mittere', 'mīs', 'miss'); SAE = (2, 'saeviō', 'saevīre', 'saeviv', 'saevit')
CAP = ('3io', 'capiō', 'capere', 'cēp', 'capt'); MON = (2, 'moneō', 'monēre', 'monu', 'monit'); FAC = ('3io', 'faciō', 'facere', 'fēc', 'fact')
IMP, PRS, PER, PLU = ('imp', 'subj', 'act'), ('pres', 'subj', 'act'), ('perf', 'subj', 'act'), ('plup', 'subj', 'act')
CHECKS = [
    ('veniat', VEN, PRS, 2), ('veniret', VEN, IMP, 2), ('venerit', VEN, PER, 2), ('venisset', VEN, PLU, 2), ('venirent', VEN, IMP, 5), ('veniant', VEN, PRS, 5),
    ('relinqueret', REL, IMP, 2), ('relinquerent', REL, IMP, 5), ('munirent', MUN, IMP, 5), ('portaret', POR, IMP, 2), ('portarent', POR, IMP, 5),
    ('scriberent', SCR, IMP, 5), ('exspectarent', EXS, IMP, 5), ('fugerent', FUG, IMP, 5), ('gereret', GER, IMP, 2), ('caderet', CAD, IMP, 2), ('pergat', PERG, PRS, 2),
    ('caperet', CAP, IMP, 2), ('moneret', MON, IMP, 2), ('mitterent', MIT, IMP, 5), ('misisset', MIT, PLU, 2), ('faceret', FAC, IMP, 2),
    ('fecisset', FAC, PLU, 2), ('vidisset', VID, PLU, 2)]
for form, spec, key, i in CHECKS:
    got = strip(verb(*spec)[key][i]); assert got == form, f'{spec[1]} {key} {i}: rule gives {got}, chapter says {form}'
assert strip(SAE[2][:-2] + 'ant') == 'saeviant'      # saevīre, present subjunctive 3rd plural: saeviant (4th conjugation)
eq('saeviant', strip(verb(4, 'saeviō', 'saevīre', 'saeviv', 'saevit')['pres', 'subj', 'act'][5]), 'saeviant')

# table: the tense of an indirect question (veniō): same time, earlier, later, after a primary and after a historic verb
V4 = verb(*VEN)
t = next(r for r in R if r[0] == 'same time'); eq('same time', [strip(V4['pres', 'subj', 'act'][2]), strip(V4['imp', 'subj', 'act'][2])], [strip(x).replace('*', '').split()[1] for x in t[1:]])
t = next(r for r in R if r[0] == 'earlier'); eq('earlier', [strip(V4['perf', 'subj', 'act'][2]), strip(V4['plup', 'subj', 'act'][2])], [strip(x).replace('*', '').split()[1] for x in t[1:]])
t = next(r for r in R if r[0] == 'later')
fut = strip(V4['part', 'fut'])
eq('later', [f'{fut[:-2]}us sit', f'{fut[:-2]}us esset'] if fut.endswith('us') else [], [' '.join(strip(x).replace('*', '').split()[1:3]) for x in t[1:]])
has(md, 'venturus sit', 'venturus esset', 'venturi essent', 'oppugnaturi essent')
assert strip(verb(1, 'oppugnō', 'oppugnāre', 'oppugnāv', 'oppugnāt')['part', 'fut']) == 'oppugnaturus'

# principal parts printed in the chapter
for c, a, b, ps, ss in ((3, 'ērigō', 'ērigere', 'ērēx', 'ērēct'), (4, 'reperiō', 'reperīre', 'repper', 'repert'), (3, 'vincō', 'vincere', 'vīc', 'vict'), (2, 'cieō', 'ciēre', 'cīv', 'cit')):
    v = verb(c, a, b, ps, ss); got = f"{v['pres','ind','act'][0]}, {v['inf','pres','act']}, {v['perf','ind','act'][0]}, {v['part','perf']}"
    eq(f'principal parts of {a}', got, f'{a}, {b}, {ps}ī, {ss}us'); has(md, got)
has(md, 'audeō, audēre, ausus sum', 'orior, orīrī, ortus sum')

# the verbs named in the tables
for w in ('imperō', 'persuādeō', 'suādeō', 'praecipiō', 'rogō', 'ōrō', 'moneō', 'hortor', 'obtestor', 'petō', 'postulō', 'iubeō', 'vetō', 'sinō', 'cōgō', 'prohibeō', 'impediō', 'dēterreō', 'obstō', 'recūsō', 'dēprecor', 'caveō'):
    assert w in md, w

OURS = [
    'ne quis eum videret.', 'imperavit ut urbem relinqueret.', 'imperavit ne urbem relinquerent.', 'dux militibus imperavit ut castra munirent.', 'regina nuntium rogavit ut epistulam portaret.',
    'a rege petierunt ut pacem daret.', 'senatus decrevit ut consules exercitum scriberent.', 'dux milites castra munire iussit.', 'rex eos abire vetuit.', 'rex eos abire passus est.',
    'imperavit militibus ut munirent', 'persuasit eis ut abirent', 'persuasit eis Romanos abisse', 'quis, quid, cur, ubi, quo modo, num, utrum', 'rogavit num rex venisset',
    'rogavit utrum rex venisset an abisset', 'rogavit utrum rex adesset necne', 'rogavit si rex venisset', 'conatus est si posset', 'rogavit eos qui venerant', 'timeo ne non veniat.',
    'timebam ne non veniret.', 'impediebat quominus hostes flumen transirent', 'facere non possum quin rideam', 'nihil obstat quin discedas', 'operam dedit ut hostes fugerent',
    'non dubitabat quin veniret', 'militibus imperavit ut exspectarent', 'regem rogavit ut auxilium ferret', 'eos oravit ne fugerent', 'timebant ne pons caderet',
    'non dubitabat quin hostes venturi essent', 'rex legatis imperavit ne urbem relinquerent.', 'eos rogavit quis eos misisset et timebat ne hostes essent.',
    'iussit legatos urbem non relinquere', 'timeo ne non veniat', 'neque deprecor quo minus pergat', 'regem rogaverunt ne bellum gereret.', 'rogavit nuntium ubi hostes essent.',
    'timebant ne pons caderet.', 'timeo ut amicus veniat.', 'nemo dubitabat quin hostes in castra venturi essent.', 'regina nuntium rogavit quis eum misisset.',
    'dux milites monuit ne castra relinquerent.', 'rex militibus imperavit ne castra relinquerent.', 'haud dubium erat quin hostes castra oppugnaturi essent.',
    'morte prohibitus est quominus bellum ultra proferret', 'rogavit ut quis veniret', 'iussit milites castra munire', 'imperavit militibus ut castra munirent', 'eos vidi qui fugiebant']
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'seneca-ep', 'ars', 'roscius', 'aeneid', 'annals', 'caesar-bg', 'pliny', ours=OURS)
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
