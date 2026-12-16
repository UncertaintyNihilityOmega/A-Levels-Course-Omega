"""data/lat_endings_build.py: builds data/lat-endings.json and widgets/lat-endings.js (template data/lat-endings.tpl.js) with data/latlib.py.
Run:  py data/lat_endings_build.py      Every form comes from latlib.noun / adj / adj3; special nouns are typed here from Allen and Greenough."""
import sys, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *

def rec(nom, gen, g, en, **kw):
    cells = noun(nom, gen, g, **kw)
    return nom, gen, g, en, cells

def pack(nom, gen, g, en, cells, entry=None):
    return {'entry': entry or f'{nom}, {gen} ({g})', 'en': en, 'g': g, 'f': {f'{n}|{c}': v for (n, c), v in cells.items()}}

def noun_rec(nom, gen, g, en, entry=None, fix=None, **kw):
    cells = dict(noun(nom, gen, g, **kw))
    for k, v in (fix or {}).items(): cells[k] = v
    return pack(nom, gen, g, en, cells, entry)

S = {}
# first declension (dea, filia: -ābus from Allen and Greenough 43.d)
S['1'] = [noun_rec('puella', 'puellae', 'f', 'girl|girls'), noun_rec('rēgīna', 'rēgīnae', 'f', 'queen|queens'), noun_rec('nauta', 'nautae', 'f', 'sailor|sailors', entry='nauta, nautae (m)'),
          noun_rec('terra', 'terrae', 'f', 'land|lands'), noun_rec('agricola', 'agricolae', 'f', 'farmer|farmers', entry='agricola, agricolae (m)'),
          noun_rec('dea', 'deae', 'f', 'goddess|goddesses', fix={('pl', 'dat'): 'deābus', ('pl', 'abl'): 'deābus'}),
          noun_rec('fīlia', 'fīliae', 'f', 'daughter|daughters', fix={('pl', 'dat'): 'fīliābus', ('pl', 'abl'): 'fīliābus'})]
# second declension (deus: the short plural forms; fīlius: contracted genitive and vocative fīlī)
deus = dict(noun('servus', 'servī', 'm'))
for k, v in {('sg', 'nom'): 'deus', ('sg', 'voc'): 'deus', ('sg', 'acc'): 'deum', ('sg', 'gen'): 'deī', ('sg', 'dat'): 'deō', ('sg', 'abl'): 'deō',
             ('pl', 'nom'): 'dī', ('pl', 'voc'): 'dī', ('pl', 'acc'): 'deōs', ('pl', 'gen'): 'deōrum', ('pl', 'dat'): 'dīs', ('pl', 'abl'): 'dīs'}.items(): deus[k] = v
S['2'] = [noun_rec('servus', 'servī', 'm', 'slave|slaves'), noun_rec('dominus', 'dominī', 'm', 'master|masters'), noun_rec('amīcus', 'amīcī', 'm', 'friend|friends'),
          noun_rec('puer', 'puerī', 'm', 'boy|boys'), noun_rec('ager', 'agrī', 'm', 'field|fields'), noun_rec('vir', 'virī', 'm', 'man|men'), noun_rec('bellum', 'bellī', 'n', 'war|wars'),
          noun_rec('dōnum', 'dōnī', 'n', 'gift|gifts'), noun_rec('equus', 'equī', 'm', 'horse|horses'), noun_rec('perīculum', 'perīculī', 'n', 'danger|dangers'),
          noun_rec('fīlius', 'fīliī', 'm', 'son|sons', entry='fīlius, fīlī (m)', fix={('sg', 'gen'): 'fīlī', ('sg', 'voc'): 'fīlī'}),
          pack('deus', 'deī', 'm', 'god|gods', deus, entry='deus, deī (m)')]
# third declension: consonant stems
S['3'] = [noun_rec('rēx', 'rēgis', 'm', 'king|kings'), noun_rec('mīles', 'mīlitis', 'm', 'soldier|soldiers'), noun_rec('homō', 'hominis', 'm', 'man, human being|men, human beings'),
          noun_rec('pater', 'patris', 'm', 'father|fathers'), noun_rec('māter', 'mātris', 'f', 'mother|mothers'), noun_rec('virtūs', 'virtūtis', 'f', 'courage|courages'),
          noun_rec('lēx', 'lēgis', 'f', 'law|laws'), noun_rec('dux', 'ducis', 'm', 'leader|leaders'),
          noun_rec('nōmen', 'nōminis', 'n', 'name|names'), noun_rec('tempus', 'temporis', 'n', 'time|times'), noun_rec('corpus', 'corporis', 'n', 'body|bodies'), noun_rec('caput', 'capitis', 'n', 'head|heads')]
# third declension: i-stems (mare, animal: pure i-stem neuters)
S['3i'] = [noun_rec('cīvis', 'cīvis', 'm', 'citizen|citizens', istem=True), noun_rec('hostis', 'hostis', 'm', 'enemy|enemies', istem=True), noun_rec('nāvis', 'nāvis', 'f', 'ship|ships', istem=True),
           noun_rec('urbs', 'urbis', 'f', 'city|cities', istem=True), noun_rec('mōns', 'montis', 'm', 'mountain|mountains', istem=True), noun_rec('nox', 'noctis', 'f', 'night|nights', istem=True),
           noun_rec('pars', 'partis', 'f', 'part|parts', istem=True), noun_rec('mare', 'maris', 'n', 'sea|seas', istem='pure'), noun_rec('animal', 'animālis', 'n', 'animal|animals', istem='pure')]
# fourth and fifth declensions
S['4'] = [noun_rec('manus', 'manūs', 'f', 'hand|hands'), noun_rec('exercitus', 'exercitūs', 'm', 'army|armies'), noun_rec('senātus', 'senātūs', 'm', 'senate|senates'),
          noun_rec('metus', 'metūs', 'm', 'fear|fears'), noun_rec('adventus', 'adventūs', 'm', 'arrival|arrivals'), noun_rec('cornū', 'cornūs', 'n', 'horn|horns')]
S['5'] = [noun_rec('diēs', 'diēī', 'm', 'day|days'), noun_rec('rēs', 'reī', 'f', 'thing|things'), noun_rec('aciēs', 'aciēī', 'f', 'battle line|battle lines')]

def by(nom):
    for lst in S.values():
        for r in lst:
            if r['entry'].startswith(nom + ','): return r
    raise KeyError(nom)

def adj_rec(entry, en, cells): return {'entry': entry, 'en': en, 'f': {f'{n}|{c}|{g}': v for (n, c, g), v in cells.items()}}
A_BONUS = adj_rec('bonus, bona, bonum', 'good', adj('bonus', 'bona', 'bonum'))
A_MISER = adj_rec('miser, misera, miserum', 'wretched', adj('miser', 'misera', 'miserum'))
A_PULCHER = adj_rec('pulcher, pulchra, pulchrum', 'beautiful', adj('pulcher', 'pulchra', 'pulchrum'))
A_FORTIS = adj_rec('fortis, forte', 'brave', adj3('fortis', 'forte', 'fortis'))
A_INGENS = adj_rec('ingēns, ingentis', 'huge', adj3('ingēns', 'ingēns', 'ingentis'))
PAIRS = [(A_BONUS, 'servus', 'm'), (A_BONUS, 'puella', 'f'), (A_BONUS, 'bellum', 'n'), (A_MISER, 'puer', 'm'), (A_MISER, 'rēgīna', 'f'), (A_PULCHER, 'ager', 'm'), (A_PULCHER, 'terra', 'f'),
         (A_FORTIS, 'cīvis', 'm'), (A_FORTIS, 'nāvis', 'f'), (A_FORTIS, 'animal', 'n'), (A_INGENS, 'urbs', 'f'), (A_INGENS, 'mōns', 'm'), (A_INGENS, 'corpus', 'n'), (A_BONUS, 'amīcus', 'm')]
ADJ = [{'adj': a, 'noun': by(n), 'g': g} for a, n, g in PAIRS]

# every record must have all twelve cells, and every pair all twelve
for k, lst in S.items():
    for r in lst: assert len(r['f']) == 12, (k, r['entry'])
for p in ADJ:
    assert len(p['adj']['f']) == 36 and p['noun']['g'] == p['g'], p['noun']['entry']
    for n in ('sg', 'pl'):
        for c in CASES: assert f"{n}|{c}|{p['g']}" in p['adj']['f']

data = {'sets': S, 'adj': ADJ}
(ROOT / 'data' / 'lat-endings.json').write_text(json.dumps(data, ensure_ascii=False, indent=0), encoding='utf-8')
tpl = (ROOT / 'data' / 'lat-endings.tpl.js').read_text(encoding='utf-8')
assert '/*DATA*/null' in tpl
(ROOT / 'widgets').mkdir(exist_ok=True)
out = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
(ROOT / 'widgets' / 'lat-endings.js').write_text(out, encoding='utf-8')
print('built widgets/lat-endings.js:', {k: len(v) for k, v in S.items()}, 'pairs', len(ADJ), len(out), 'bytes')
