# checks/lat.g.gerund.py: the gerund, gerundive and supine tables by rule, every Roman sentence against data/texts, the counts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.gerund'); R = rows(md)

# the five model verbs: infinitive, genitive, dative and ablative, accusative of the gerund
M = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
for k, v in M.items():
    row = next(r for r in R if len(r) == 5 and r[0] == k and r[1] == v['inf', 'pres', 'act'])
    g = v['gerund']; eq(f'gerund of {k}', [v['inf', 'pres', 'act'], g[:-2] + 'ī', g[:-2] + 'ō', g], row[1:])
    assert g.endswith('ndum') and v['gerundive'].endswith('ndus')

# the twelve-verb table: present participle, gerund (accusative), gerundive; eo is typed from Allen and Greenough
T = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt'), 'faciō': verb('3io', 'faciō', 'facere', 'fēc', 'fact'),
     'dō': verb(1, 'dō', 'dare', 'ded', 'dat'), 'sequor': verb(3, 'sequō', 'sequere'), 'hortor': verb(1, 'hortō', 'hortāre'), 'patior': verb('3io', 'patiō', 'patere'),
     'vincō': verb(3, 'vincō', 'vincere', 'vīc', 'vict')}
twelve = [r for r in R if len(r) == 5 and r[0] in list(T) + ['eō'] and r[4].startswith(('to be', '(it must'))]
eq('twelve verbs', [r[0] for r in twelve], list(T)[:7] + ['eō'] + list(T)[7:])
for r in twelve:
    if r[0] == 'eō': eq('eō', r[1:4], ['iēns', 'eundum', '(eundum, impersonal)'])
    else: eq(r[0], r[1:4], [T[r[0]]['part', 'pres'], T[r[0]]['gerund'], T[r[0]]['gerundive']])
assert len(twelve) == 12

# the supine: the fourth part with -um, and with -ū
for k, v in M.items():
    row = next(r for r in R if len(r) == 3 and r[0] == k and r[1].endswith('um'))
    eq(f'supine of {k}', [v['supine'], v['supine'][:-2] + 'ū'], row[1:])

# forms used in the practice answers and the composition
for p1, inf, conj, perf, sup in (('laudō', 'laudāre', 1, 'laudāv', 'laudāt'), ('videō', 'vidēre', 2, 'vīd', 'vīs'), ('mittō', 'mittere', 3, 'mīs', 'miss'),
                                  ('faciō', 'facere', '3io', 'fēc', 'fact'), ('audiō', 'audīre', 4, 'audīv', 'audīt')):
    v = verb(conj, p1, inf, perf, sup); has(md, v['gerund'][:-2] + 'ī', v['gerund'], v['gerundive'])
has(md, 'eundī', 'eundum')
for p1, inf, conj in (('ūtō', 'ūtere', 3), ('loquō', 'loquere', 3)):
    v = verb(conj, p1, inf); has(md, v['part', 'pres'] + ', ' + v['gerund'] + ', ' + v['gerundive'])
vv = verb(2, 'videō', 'vidēre', 'vīd', 'vīs'); has(md, vv['supine'] + ', ' + vv['supine'][:-2] + 'ū')
au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); has(md, au['supine'] + ', ' + au['supine'][:-2] + 'ū')
mo = verb(2, 'moneō', 'monēre', 'monu', 'monit'); eq('monens', [mo['part', 'pres'], mo['gerundive'], mo['part', 'pres', 'gen']], ['monēns', 'monendus', 'monentis'])
cap = verb('3io', 'capiō', 'capere', 'cēp', 'capt')
eq('capiendam', cap['gerundive'][:-2] + 'am', 'capiendam'); eq('capiendae', cap['gerundive'][:-2] + 'ae', 'capiendae'); eq('captum', cap['supine'], 'captum')
eq('caperent', strip(cap['imp', 'subj', 'act'][5]), 'caperent'); eq('capturi', cap['part', 'fut'][:-2] + 'ī', 'captūrī')
dirv = verb(3, 'diruō', 'diruere', 'dirū', 'dirut'); assert dirv['gerundive'] == 'diruendus' and dirv['gerund'] == 'diruendum'
pet = verb(3, 'petō', 'petere', 'petīv', 'petīt'); eq('petitum', pet['supine'], 'petītum')
cus = verb(4, 'custōdiō', 'custōdīre', 'custōdīv', 'custōdīt'); eq('custodiendos', cus['gerundive'][:-2] + 'os', 'custōdiendos')
dfd = verb(3, 'dēfendō', 'dēfendere', 'dēfend', 'dēfēns'); eq('defendenda', dfd['gerundive'][:-2] + 'a', 'dēfendenda')
dis = verb(3, 'discēdō', 'discēdere', 'discess', 'discess'); eq('discedendum', dis['gerund'], 'discēdendum')
sup = verb(1, 'supplicō', 'supplicāre', 'supplicāv', 'supplicāt'); eq('supplicatum', sup['supine'], 'supplicātum')
vincv = verb(3, 'vincō', 'vincere', 'vīc', 'vict'); eq('vincendi', vincv['gerundive'][:-2] + 'ī', 'vincendī')

# the Roman Latin, word for word; our own sentences are listed
n = quotes(md, 'livy', 'met', 'ars', 'seneca-ep', 'nepos-hannibal', 'annals', 'roscius', 'aeneid', ours=['ratus ante noctem agendum esse',  # OCR's adapted Sallust, June 2025 Paper 2 (FACTS 4)
 
    'milites ad pugnandum parati erant', 'tempus ad pugnandum idoneum', 'a nobis fortunae non credendum est', 'mihi hostes vincendi sunt',
    'hostes vincendos esse putat', 'milites venerunt ut urbem caperent', 'milites ad urbem capiendam venerunt', 'milites urbis capiendae causa venerunt',
    'milites urbem captum venerunt', 'milites urbem capturi venerunt', 'milites missi sunt qui urbem caperent', 'dux nuntios pacem petitum misit',
    'urbs nobis defendenda est', 'consuli statim Roma discedendum erat', 'captivos militibus custodiendos tradidit', 'facile est dictu, difficile factu',
    'milites venerunt urbem capere', 'urbs nobis defendendum est', 'a nobis civibus parendum est', 'nobis civibus parendum est', 'mihi domum redeundum est',
    'dux pacis petendae causa legatos misit', 'urbs a militibus diu defendenda erat', 'rex captivos in carcerem custodiendos misit',
    'legendo et scribendo multa didicit', 'liberi regem visum venerunt', 'militibus muri defendendi erant ut urbem servarent',
    'militibus ad urbem servandam muri defendendi erant', 'milites muros defendere debebant'])
assert n >= 40, n

# counts stated in the chapter
assert wordcount(md) > 5500, wordcount(md)
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
