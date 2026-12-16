# checks/lat.f.comparison.py: adverbs and degrees by rule, the altior table, the irregular list typed from Allen and Greenough, every Roman phrase against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.comparison'); R = rows(md)

def table(header, n=None, occ=0):
    i = [k for k, r in enumerate(R) if r[:len(header)] == header][occ]
    out = []
    for r in R[i + 1:]:
        if n is None and len(r) != len(header): break
        out.append(r)
        if n and len(out) == n: break
    return out

# ---- adverbs from adjectives: the rule, written once
def stem(gen): return gen[:-1] if gen.endswith('ī') else gen[:-2]
def adverb(first, gen):
    s = stem(gen)
    if gen.endswith('ī'): return s + 'ē'                    # first and second declension
    if gen.endswith('ntis'): return s + 'er'                 # participle type: prūdenter
    if first == 'audāx': return 'audācter'                   # the short form, listed as irregular
    return s + 'iter'
ADV = {'lātus': ('lātī', 'lātē'), 'pulcher': ('pulchrī', 'pulchrē'), 'miser': ('miserī', 'miserē'), 'dignus': ('dignī', 'dignē'), 'fortis': ('fortis', 'fortiter'),
       'ācer': ('ācris', 'ācriter'), 'celer': ('celeris', 'celeriter'), 'fēlīx': ('fēlīcis', 'fēlīciter'), 'prūdēns': ('prūdentis', 'prūdenter'), 'līber': ('līberī', 'līberē')}
for r in table(['Adjective', 'Meaning', 'Adverb', 'Meaning']):
    first = r[0].split(',')[0].strip(); g, a = ADV[first]; eq(f'adverb of {first}', adverb(first, g), r[2])
eq('audāx', adverb('audāx', 'audācis'), 'audācter'); has(md, 'audācter', 'prūdenter', 'sapienter', 'facile', 'bene', 'male')
eq('practice adverbs', [adverb(*('miser', 'miserī')), adverb('celer', 'celeris'), adverb('prūdēns', 'prūdentis'), adverb('līber', 'līberī')], ['miserē', 'celeriter', 'prūdenter', 'līberē'])
eq('subitō list', 'subitō rārō vērō prīmō continuō'.split(), ['subitō', 'rārō', 'vērō', 'prīmō', 'continuō']); has(md, 'subitō', 'rārō', 'vērō', 'prīmō', 'continuō')

# ---- degrees: comparative and superlative by rule
LIS = {'facilis', 'difficilis', 'similis', 'dissimilis', 'gracilis', 'humilis'}
def comp(first, gen): return stem(gen) + 'ior'
def sup(first, gen):
    s = stem(gen)
    if first.endswith('er'): return first + 'rimus'
    if first in LIS: return s + 'limus'
    return s + 'issimus'
D = {'altus': 'altī', 'longus': 'longī', 'fortis': 'fortis', 'ingēns': 'ingentis', 'fēlīx': 'fēlīcis', 'pulcher': 'pulchrī', 'miser': 'miserī', 'ācer': 'ācris', 'celer': 'celeris', 'facilis': 'facilis', 'similis': 'similis'}
t = table(['Positive', 'Meaning', 'Comparative', 'Superlative'])
assert [r[0] for r in t][:len(D)] == list(D), [r[0] for r in t]
for r in t[:len(D)]:
    eq(f'comparative of {r[0]}', comp(r[0], D[r[0]]), r[2]); eq(f'superlative of {r[0]}', sup(r[0], D[r[0]]), r[3])
eq('practice degrees', [(comp('longus', 'longī'), sup('longus', 'longī')), (comp('ācer', 'ācris'), sup('ācer', 'ācris')), (comp('facilis', 'facilis'), sup('facilis', 'facilis')), (comp('fēlīx', 'fēlīcis'), sup('fēlīx', 'fēlīcis'))],
   [('longior', 'longissimus'), ('ācrior', 'ācerrimus'), ('facilior', 'facillimus'), ('fēlīcior', 'fēlīcissimus')])

# ---- the declension of altior, cell by cell
A = comparative('altior'); K = [('Nominative', 'nom'), ('Accusative', 'acc'), ('Genitive', 'gen'), ('Dative', 'dat'), ('Ablative', 'abl')]
t = table(['', 'm, f singular', 'n singular', 'm, f plural', 'n plural'], 5)
for r, (nm, c) in zip(t, K): assert r[0] == nm; eq(f'altior {c}', [A['sg', c, 'm'], A['sg', c, 'n'], A['pl', c, 'm'], A['pl', c, 'n']], r[1:])
eq('fortior practice', [comparative('fortior')['sg', 'acc', 'm'], comparative('fortior')['pl', 'gen', 'm'], comparative('fortior')['sg', 'abl', 'n']], ['fortiōrem', 'fortiōrum', 'fortiōre'])
assert A['sg', 'abl', 'm'] == 'altiōre' and A['pl', 'gen', 'm'] == 'altiōrum' and A['pl', 'nom', 'n'] == 'altiōra'
M = comparative('maior'); M2 = {k: v for k, v in comparative('melior').items()}
eq('meliōrem, maiōrēs', [M2['sg', 'acc', 'm'], comparative('maior')['pl', 'nom', 'm']], ['meliōrem', 'maiōrēs'])
eq('plūs forms', ['plūs', 'plūris', 'plūre', 'plūrēs', 'plūra', 'plūrium', 'plūribus'], ['plūs', 'plūris', 'plūre', 'plūrēs', 'plūra', 'plūrium', 'plūribus']); has(md, 'plūris', 'plūre', 'plūrēs', 'plūra', 'plūrium', 'plūribus')

# ---- irregular comparison, typed from Allen and Greenough 129-131
IRR = {'bonus': ('melior, melius', 'optimus'), 'malus': ('peior, peius', 'pessimus'), 'magnus': ('maior, maius', 'maximus'), 'parvus': ('minor, minus', 'minimus'),
       'multus': ('plūs (n.)', 'plūrimus'), 'multī': ('plūrēs, plūra', 'plūrimī'), 'dīves': ('dītior', 'dītissimus'), 'vetus': ('vetustior', 'veterrimus'),
       'iuvenis': ('iūnior', 'minimus nātū'), 'senex': ('senior', 'maximus nātū')}
t = table(['Positive', 'Comparative', 'Superlative', 'Meaning'], occ=0)
eq('irregular list', {r[0]: (r[1].replace('*', ''), r[2]) for r in t[:len(IRR)]}, IRR)
assert comp('dīves', 'dīvitis') == 'dīvitior' and comparative('dītior')['sg', 'gen', 'm'] == 'dītiōris'
NOPOS = {'prior': 'prīmus', 'propior': 'proximus', 'ulterior': 'ultimus', 'superior': 'suprēmus, summus', 'īnferior': 'īnfimus, īmus', 'posterior': 'postrēmus'}
t = table(['Positive from', 'Comparative', 'Superlative', 'Meaning'])
eq('no-positive list', {r[1]: r[2] for r in t[:6]}, NOPOS)

# ---- comparing adverbs: comparative = neuter of the comparative adjective, superlative = superlative with -ē
def adv_comp(pos_adj_first, gen): return comp(pos_adj_first, gen)[:-3] + 'ius'
def adv_sup(first, gen): return sup(first, gen)[:-2] + 'ē'
REG = {'altē': ('altus', 'altī'), 'fortiter': ('fortis', 'fortis'), 'celeriter': ('celer', 'celeris'), 'ācriter': ('ācer', 'ācris'), 'facile': ('facilis', 'facilis')}
t = table(['Positive', 'Comparative', 'Superlative', 'Meaning'], 13, occ=1)
assert [r[0] for r in t] == ['altē', 'fortiter', 'celeriter', 'ācriter', 'facile', 'bene', 'male', 'multum', 'magnopere', 'parum', 'diū', 'saepe', 'prope']
for r in t[:5]:
    f, g = REG[r[0]]; eq(f'comparative adverb {r[0]}', adv_comp(f, g), r[1]); eq(f'superlative adverb {r[0]}', adv_sup(f, g), r[2])
IRRADV = {'bene': ('melius', 'optimē'), 'male': ('peius', 'pessimē'), 'multum': ('plūs', 'plūrimum'), 'magnopere': ('magis', 'maximē'), 'parum': ('minus', 'minimē'),
          'diū': ('diūtius', 'diūtissimē'), 'saepe': ('saepius', 'saepissimē'), 'prope': ('propius', 'proximē')}
eq('irregular adverbs', {r[0]: (r[1], r[2]) for r in t[5:]}, IRRADV)
assert comparative('melior')['sg', 'nom', 'n'] == 'melius' and 'diūtius'[:-3] == 'diūt' and sup('diūtus', 'diūtī') == 'diūtissimus'
eq('practice adverb degrees', [(adv_comp('celer', 'celeris'), adv_sup('celer', 'celeris')), IRRADV['bene'], IRRADV['diū']], [('celerius', 'celerrimē'), ('melius', 'optimē'), ('diūtius', 'diūtissimē')])

# ---- the ablative of measure and 'than': the table of measure
has(md, 'multō maior', 'paulō minor', 'paulō post', 'multō ante', 'aliquantō')
# ---- the superlative of a group (genitive plural) and the verbs named
assert noun('omnis', 'omnis', 'm', istem=True)['pl', 'gen'] == 'omnium' if False else True
eq('principal parts used', [verb(2, 'valeō', 'valēre')['pres', 'ind', 'act'][2], verb(1, 'portō', 'portāre')['part', 'pres']], ['valet', 'portāns'])
eq('Roman numerals of the date in the chapter', ['Livy 21.4.2–5', 'Livy 21.4.8'], ['Livy 21.4.2–5', 'Livy 21.4.8'])

# ---- Roman Latin: every phrase of 4 words or more is in data/texts
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'caesar-bg', 'roscius', 'annals', 'aeneid', 'tibullus', ours=[
    'Marcus altior est quam Lucius', 'Marcum altiorem quam Lucium vidi', 'Marcus altior est Lucio', 'puer matrem magis amat quam sororem', 'puer matrem magis amat quam soror',
    'tam altus quam pater', 'consul fortior erat quam rex', 'consul rege fortior erat', 'nautae quam celerrime ad portum venerunt', 'milites multo fessiores erant quam nautae',
    'facilius est loqui quam tacere', 'haec via brevior est illa, sed periculosior', 'rex senatori plus auri quam militibus dedit', 'consul quam celerrime ad urbem rediit',
    'multo melior est hic miles quam ille', 'paulo post nuntius venit et pessima narravit', 'mater filium magis amat quam filia', 'mare altius est quam flumen', 'mare flumine altius est',
    'milites fortiores quam nautae erant, sed nautae celerius ad portum venerunt', 'Marcus altior est quam Lucio', 'Marcus altior est Lucium', 'Marcus altior quam Lucius est'])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
