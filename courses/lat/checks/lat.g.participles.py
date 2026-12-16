# checks/lat.g.participles.py: every form against the rule, every Roman sentence against data/texts, the counts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.participles'); R = rows(md)

# the five model verbs: present, genitive, perfect, future, each in its own table row
V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
P1 = {'amō': 'amō, amāre', 'moneō': 'moneō, monēre', 'regō': 'regō, regere', 'capiō': 'capiō, capere', 'audiō': 'audiō, audīre'}
for k, v in V.items():
    pres = next(r for r in R if len(r) == 5 and r[1] == P1[k]); eq(f'present participle of {k}', [v['part', 'pres'], v['part', 'pres', 'gen']], pres[2:4])
    perf = next(r for r in R if len(r) == 4 and r[1].startswith(P1[k] + ', ')); eq(f'perfect participle of {k}', v['part', 'perf'] + ', -a, -um', perf[2])
    eq(f'principal parts of {k}', f"{P1[k]}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}", perf[1])
eq('future participles', [V[k]['part', 'fut'] for k in V], next(r for r in R if r[0] == 'amātūrus'))

# the declension table of amāns
A = adj3('amāns', 'amāns', 'amantis', abl='e')
for case, c in (('Nominative', 'nom'), ('Accusative', 'acc'), ('Genitive', 'gen'), ('Dative', 'dat'), ('Ablative', 'abl')):
    row = next(r for r in R if r[0] == case and len(r) == 5)
    eq(case, [A['sg', c, 'm'], A['sg', c, 'n'], A['pl', c, 'm'], A['pl', c, 'n']], [x.replace(' (-ī)', '') for x in row[1:]])

# practice answers
for c, a, b, ans in ((1, 'portō', 'portāre', 'portāns, portantis'), (2, 'habeō', 'habēre', 'habēns, habentis'), (3, 'mittō', 'mittere', 'mittēns, mittentis'), (4, 'veniō', 'venīre', 'veniēns, venientis')):
    v = verb(c, a, b); eq(a, f"{v['part', 'pres']}, {v['part', 'pres', 'gen']}", ans); has(md, ans)
eq('missurus', verb(3, 'mittō', 'mittere', 'mīs', 'miss')['part', 'fut'], 'missūrus'); has(md, 'missūrus, -a, -um', 'iēns, euntis', 'absēns, absentis', 'sequēns, sequentis')

# eight participles in the Livy passage, and they are all there
P = strip(text('livy')['5.47.4'] + ' ' + text('livy')['5.47.5'])
eight = ['excitus', 'arreptis', 'ciens', 'ictum', 'prolapsi', 'trepidantes', 'omissis', 'amplexos']
assert all(re.search(rf'\b{w}\b', P) for w in eight)
eq('rows of the participle table', [r[0] for r in R if r[0] in eight], eight)

# the long final vowel of caeruleā is proved by the metre
assert_scan('ōraque caeruleā patrium clāmantia nōmen', 'DDDSD'); assert not scansions('ōraque caerulea patrium clāmantia nōmen')

n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'annals', ours=[
    'puer magnam urbem videt', 'custodes militem fugientem viderunt', 'puer patrem dormiens vidit', 'puer patrem dormientem vidit', 'milites vulnerati domum redierunt',
    'servi custodes necaverunt et effugerunt. dominus eos diu secutus est et in silva invenit.', 'servi custodibus necatis effugerunt. quos dominus diu secutus in silva invenit.',
    'militibus captis eos necaverunt', 'captivi vincti ad consulem ducti sunt.', 'regem dormientem servus necavit.', 'his verbis dictis senatores tacebant.',
    'nautae tempestatem veriti in portu manebant.', 'morientes fortius pugnabant quam victuri.', 'epistula missa regina exspectabat',
    'consul urbe capta aurum militibus dedit et Romam rediit.', 'urbe capta atque auro militibus dato consul Romam rediit.', 'servus dominum fugientem vidit', 'Cicerone et Antonio consulibus'])
assert n >= 20, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
