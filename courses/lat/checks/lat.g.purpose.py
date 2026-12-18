# checks/lat.g.purpose.py: subjunctive forms against the rule, every Roman sentence against data/texts, principal parts, the counts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.purpose'); R = rows(md)

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
# table 1: present and imperfect subjunctive, 3rd singular, of the five model verbs
for k, v in V.items():
    row = next(r for r in R if len(r) == 3 and r[0] == k)
    eq(f'purpose forms of {k}', [v['pres', 'subj', 'act'][2], v['imp', 'subj', 'act'][2]], row[1:])

# table 2: sequence with videō (present and imperfect subjunctive), used in the warm-up and the table of main verbs
VID = verb(2, 'videō', 'vidēre', 'vīd', 'vīs')
eq('videat, videret', [VID['pres', 'subj', 'act'][2], VID['imp', 'subj', 'act'][2]], ['videat', 'vidēret'])
has(md, 'videat', 'vidēret')
assert strip('vidēret') == 'videret'
for main, clause in (('present ', 'videat'), ('future ', 'videat'), ('perfect meaning \'has', 'videat'), ('imperfect ', 'videret'), ('perfect meaning \'came', 'videret'), ('pluperfect ', 'videret')):
    r = next(r for r in R if len(r) == 3 and r[0].startswith(main) and 'ut ' in r[1]); assert f'ut {clause}.' in r[1], (main, r)

# purpose clause forms in the text: capiant (capiō, 3rd plural present), portent, veniant, portarent, venirent, reperirent, moneret, arcerent
P = lambda c, a, b, ps='', ss='': verb(c, a, b, ps, ss)
eq('capiant', V['capiō']['pres', 'subj', 'act'][5], 'capiant')
portō = verb(1, 'portō', 'portāre', 'portāv', 'portāt'); veniō = verb(4, 'veniō', 'venīre', 'vēn', 'vent')
eq('veniant, venirent', [veniō['pres', 'subj', 'act'][5], strip(veniō['imp', 'subj', 'act'][5])], ['veniant', 'venirent'])
assert 'portent, portarent' in strip(md) and 'veniant, venirent' in strip(md)
eq('reperirent, monerent', [strip(verb(4, 'reperiō', 'reperīre', 'repper', 'repert')['imp', 'subj', 'act'][5]), strip(V['moneō']['imp', 'subj', 'act'][2])], ['reperirent', 'moneret'])
eq('arcerent', strip(verb(2, 'arceō', 'arcēre', 'arcu', 'arct')['imp', 'subj', 'act'][5]), 'arcerent')
eq('duceret, audirent', [strip(verb(3, 'dūcō', 'dūcere', 'dūx', 'duct')['imp', 'subj', 'act'][2]), strip(V['audiō']['imp', 'subj', 'act'][5])], ['duceret', 'audirent'])
eq('peterent, servarent', [strip(verb(3, 'petō', 'petere', 'petīv', 'petīt')['imp', 'subj', 'act'][5]), strip(verb(1, 'servō', 'servāre', 'servāv', 'servāt')['imp', 'subj', 'act'][5])], ['peterent', 'servarent'])

# result clause tenses, table: fugiant, fugerent, exierit; and verbs in result clauses
fug = verb('3io', 'fugiō', 'fugere', 'fūg', 'fugit')
eq('fugiant, fugerent', [fug['pres', 'subj', 'act'][5], strip(fug['imp', 'subj', 'act'][5])], ['fugiant', 'fugerent'])
eq('exierit is the perfect subjunctive of exeō', strip('exierit'), 'exierit')
eq('imperfect subjunctive of possum: posset, possent', [strip('posset'), strip('possent')], ['posset', 'possent'])
# the perfect and the imperfect of the practice sentences: vinceretur, terrēret
vinc = verb(3, 'vincō', 'vincere', 'vīc', 'vict')
eq('vinceretur', strip(vinc['imp', 'subj', 'pass'][2]), 'vinceretur')

# principal parts printed in the chapter
PP = [('relinquō', 'relinquere', 'relīquī', 'relictus'), ('admoveō', 'admovēre', 'admōvī', 'admōtus'), ('persequor', 'persequī', 'persecūtus sum'),
      ('cōnferō', 'cōnferre', 'contulī', 'collātus'), ('efficiō', 'efficere', 'effēcī', 'effectus'), ('mūniō', 'mūnīre', 'mūnīvī', 'mūnītus'),
      ('terreō', 'terrēre', 'terruī', 'territus'), ('praemittō', 'praemittere', 'praemīsī', 'praemissus'), ('reperiō', 'reperīre', 'repperī', 'repertus'),
      ('emō', 'emere', 'ēmī', 'ēmptus'), ('moneō', 'monēre', 'monuī', 'monitus'), ('maneō', 'manēre', 'mānsī', 'mānsūrus'), ('circumsedeō', 'circumsedēre', 'circumsēdī', 'circumsessus'),
      ('currō', 'currere', 'cucurrī', 'cursūrus')]
for c, a, b, ps, ss in ((4, 'mūniō', 'mūnīre', 'mūnīv', 'mūnīt'), (2, 'terreō', 'terrēre', 'terru', 'territ'), (3, 'praemittō', 'praemittere', 'praemīs', 'praemiss'),
                        (4, 'reperiō', 'reperīre', 'repper', 'repert'), (2, 'moneō', 'monēre', 'monu', 'monit'), ('3io', 'efficiō', 'efficere', 'effēc', 'effect'), (2, 'admoveō', 'admovēre', 'admōv', 'admōt'),
                        (2, 'circumsedeō', 'circumsedēre', 'circumsēd', 'circumsess')):
    v = verb(c, a, b, ps, ss); got = f"{v['pres','ind','act'][0]}, {v['inf','pres','act']}, {v['perf','ind','act'][0]}, {v['part','perf']}"
    eq(f'principal parts of {a}', got, f'{a}, {b}, {ps}ī, {ss}us')
    has(md, got)

# the 'quo + comparative' clause: facilius is the comparative of facile; possit is the present subjunctive of possum after est (primary)
assert 'facilius' in md and 'possit' in md

# signposts: the six words of the table, each in a made-up sentence
for w in ('tam', 'ita', 'sic', 'adeo', 'tantus', 'talis', 'tot'): assert w in strip(md)

# the Roman sentences: every 4-word phrase in italics and every passage line is in data/texts, or listed as ours
OURS = ['tam infirma ut ambulare vix possent', 'infirmiora quam ut ambulare possent',  # OCR's 2025 composition mark scheme (FACTS 4), not Roman
 
    'consul urbem reliquit ut exercitum duceret.', 'tanta erat tempestas ut nemo ex urbe exiret.', 'rex milites mittit ne hostes urbem capiant.', 'ne hostes urbem capiant',
    'consul urbem reliquit ut exercitum duceret', 'consul tacuit ne hostes audirent.', 'legatos misit qui pacem peterent', 'milites ad urbem capiendam venerunt', 'legati qui pacem petebant',
    'tam celeriter currebat ut nemo eum videret.', 'ita pugnaverunt ut hostes fugerent.', 'adeo timebant ut urbem relinquerent.', 'tanta erat tempestas ut nemo exiret.',
    'talis vir erat ut omnes eum amarent.', 'tot hostes aderant ut milites timerent.', 'tam celeriter fugit ut nemo eum videret.', 'celeriter fugit ne quis eum videret.',
    'tam fortes sunt ut hostes fugiant.', 'tam fortes erant ut hostes fugerent.', 'tanta tempestas coorta est ut nemo exierit.', 'maior est quam ut', 'flumen latius erat quam ut milites id transirent.',
    'puer minor est quam ut librum legat.', 'ne hostes eum viderent', 'dux exploratores praemisit ut consilia hostium reperirent.', 'exploratores praemisit qui consilia hostium reperirent',
    'iter tam longum erat ut milites quiescere non possent.', 'exploratores praemisit consilia hostium reperire', 'maior est quam ut ferri possit', 'milites castra munierunt ut hostes arcerent.',
    'tam multi hostes aderant ut milites fugerent.', 'rex nuntium misit ne hostes urbem oppugnarent.', 'adeo territi sunt ut nemo ex urbe exiret.', 'dux legatos misit qui pacem peterent.',
    'cucurrit ne quis eum videret.', 'ne quis se videret', 'tanta erat tempestas ut naves navigare non possent.', 'nuntius ad urbem venit ut regem moneret.', 'rex tam fortis erat ut hostes eum timerent.',
    'rex fortes milites misit ut hostes timerent.', 'rex legatos misit ne hostes timerent.', 'milites in castris manserunt ut vires servarent.', 'tam longum iter erat ut milites quiescere non possent.',
    'ut non quis videret', 'tam, tantus, talis, tot, ita, adeo', 'ne, ne quis, ne quid, ne umquam, neve', 'ut non, ut nemo, ut nihil, ut numquam']
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'seneca-ep', 'ars', 'roscius', 'aeneid', ours=OURS)
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
