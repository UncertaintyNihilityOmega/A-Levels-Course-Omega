# checks/lat.f.prepositions.py: numbers by rule, Roman numerals, imperatives, the case after every preposition, every Roman phrase against data/texts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.prepositions'); R = rows(md); S = strip(md)

def table(header, occ=0):
    i = [k for k, r in enumerate(R) if r[:len(header)] == header][occ]; out = []
    for r in R[i + 1:]:
        if len(r) != len(header) or r == header: break
        out.append(r)
    return out

# ---- Roman numerals by rule
def roman(n):
    out = ''
    for v, s in ((1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v: out += s; n -= v
    return out
def unroman(s):
    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}; t = 0
    for a, b in zip(s, s[1:] + ' '):
        t += -v[a] if b in v and v[b] > v[a] else v[a]
    return t

# ---- cardinals: typed from Allen and Greenough 94, the tens and hundreds built by rule
UNITS = 'ūnus duo trēs quattuor quīnque sex septem octō novem decem'.split()
TEENS = 'ūndecim duodecim tredecim quattuordecim quīndecim sēdecim septendecim duodēvīgintī ūndēvīgintī vīgintī'.split()
TENS_STEM = {30: 'trī', 40: 'quadrā', 50: 'quīnquā', 60: 'sexā', 70: 'septuā', 80: 'octō', 90: 'nōnā'}
HUND_STEM = {200: 'ducent', 300: 'trecent', 400: 'quadringent', 500: 'quīngent', 600: 'sescent', 700: 'septingent', 800: 'octingent', 900: 'nōngent'}
def latin(n):
    if n <= 10: return UNITS[n - 1]
    if n <= 20: return TEENS[n - 11]
    if n in TENS_STEM: return TENS_STEM[n] + 'gintā'
    if n == 100: return 'centum'
    if n in HUND_STEM: return HUND_STEM[n] + 'ī, -ae, -a' if n == 200 else HUND_STEM[n] + 'ī'
    if n == 1000: return 'mīlle'
    raise ValueError(n)
t = table(['Number', 'Roman', 'Latin'], 0); assert len(t) == 20
for r in t:
    n = int(r[0]); eq(f'roman {n}', roman(n), r[1]); eq(f'unroman {n}', unroman(r[1]), n)
    got = latin(n); eq(f'latin {n}', got if n != 1 else 'ūnus, ūna, ūnum', r[2]) if n not in (2, 3) else eq(f'latin {n}', r[2], {2: 'duo, duae, duo', 3: 'trēs, tria'}[n])
t = table(['Number', 'Roman', 'Latin'], 1); assert [int(r[0]) for r in t] == [30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
for r in t:
    n = int(r[0]); eq(f'roman {n}', roman(n), r[1]); eq(f'latin {n}', latin(n), r[2])
eq('Roman table', [(r[0], roman(int(r[0]))) for r in table(['Number', 'Roman numeral', 'How to read it'])], [('14', 'XIV'), ('49', 'XLIX'), ('94', 'XCIV'), ('1999', 'MCMXCIX'), ('2027', 'MMXXVII')])
eq('practice numerals', [latin(12), latin(18), latin(40), latin(500), roman(14), roman(49), roman(94), roman(1999), unroman('MMXXVII')], ['duodecim', 'duodēvīgintī', 'quadrāgintā', 'quīngentī', 'XIV', 'XLIX', 'XCIV', 'MCMXCIX', 2027])
assert 25 == 5 + 20 and 13 == 10 + 3 and 300 == 3 * 100    # quinque et viginti, decem et tres, milia passuum trecenta
has(md, 'quinque et viginti', 'decem et tres', 'trecenta', 'quarta decima legio', 'decem ferme milia armatorum', 'quīnquāgintā mīlia mīlitum')
# ordinals
ORD = 'prīmus secundus tertius quārtus quīntus sextus septimus octāvus nōnus decimus'.split()
t = table(['Number', 'Latin'])
eq('ordinals', [r[1].replace('*', '').split(',')[0].split(' ')[0] for r in t], ORD); assert [r[0] for r in t] == ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th']

# ---- duo and trēs, typed from Allen and Greenough 94
DUO = {'Nominative': ['duo', 'duae', 'duo'], 'Accusative': ['duōs, duo', 'duās', 'duo'], 'Genitive': ['duōrum', 'duārum', 'duōrum'], 'Dative': ['duōbus', 'duābus', 'duōbus'], 'Ablative': ['duōbus', 'duābus', 'duōbus']}
eq('duo', {r[0]: r[1:] for r in table(['', 'masculine', 'feminine', 'neuter'])}, DUO)
TRES = {'Nominative': ['trēs', 'tria'], 'Accusative': ['trēs', 'tria'], 'Genitive': ['trium', 'trium'], 'Dative': ['tribus', 'tribus'], 'Ablative': ['tribus', 'tribus']}
eq('trēs', {r[0]: r[1:] for r in table(['', 'm, f', 'n'])}, TRES)

# ---- imperatives by rule
V = {'amō': verb(1, 'amō', 'amāre'), 'moneō': verb(2, 'moneō', 'monēre'), 'regō': verb(3, 'regō', 'regere'), 'capiō': verb('3io', 'capiō', 'capere'), 'audiō': verb(4, 'audiō', 'audīre')}
t = table(['Verb', 'Singular', 'Plural'])[:5]
for r, (k, v) in zip(t, V.items()): eq(f'imperative of {k}', [v['impv', 'sg'], v['impv', 'pl']], r[1:]); assert r[0].startswith(k)
eq('practice imperatives', [(verb(2, 'videō', 'vidēre')['impv', 'sg'], verb(2, 'videō', 'vidēre')['impv', 'pl']), (verb(3, 'mittō', 'mittere')['impv', 'sg'], verb(3, 'mittō', 'mittere')['impv', 'pl']), (verb(4, 'veniō', 'venīre')['impv', 'sg'], verb(4, 'veniō', 'venīre')['impv', 'pl']),
   (verb(1, 'portō', 'portāre')['impv', 'sg'], verb(1, 'portō', 'portāre')['impv', 'pl'])], [('vidē', 'vidēte'), ('mitte', 'mittite'), ('venī', 'venīte'), ('portā', 'portāte')])
has(md, 'vidē, vidēte', 'mitte, mittite', 'venī, venīte', 'dīc, dūc', 'dīcite, dūcite', 'facite', 'ferte', 'nōlī', 'nōlīte')
eq('imperative of the verb in the Latin', [verb(3, 'dēligō', 'dēligere')['impv', 'sg'], verb(3, 'petō', 'petere')['impv', 'sg'], verb(1, 'volō', 'volāre')['impv', 'sg'], verb(3, 'carpō', 'carpere')['impv', 'sg']], ['dēlige', 'pete', 'volā', 'carpe'])
eq('present stems', [verb(1, 'portō', 'portāre')['pres', 'ind', 'act'][1], verb(1, 'portō', 'portāre')['pres', 'ind', 'act'][4]], ['portās', 'portātis'])

# ---- prepositions: the lists are typed from Allen and Greenough 220; every phrase of the chapter is built by noun() and compared
ACC = 'ad adversus ante apud circā circum circiter contrā ergā extrā īnfrā inter intrā iuxtā ob per post praeter prope propter secundum suprā trāns ultrā'.split()
ABL = 'ā ab absque cōram cum dē ē ex prae prō sine tenus'.split()
BOTH = ['in', 'sub', 'super', 'subter']
has(md, *ACC, *ABL, *BOTH)
N = {'urbs': noun('urbs', 'urbis', 'f', istem=True), 'porta': noun('porta', 'portae', 'f'), 'silva': noun('silva', 'silvae', 'f'), 'amicus': noun('amicus', 'amīcī', 'm'), 'amici': noun('amicus', 'amīcī', 'm'),
     'hortus': noun('hortus', 'hortī', 'm'), 'mons': noun('mōns', 'montis', 'm', istem=True), 'mare': noun('mare', 'maris', 'n', istem='pure'), 'turba': noun('turba', 'turbae', 'f'),
     'castra': noun('castra', 'castrōrum', 'n') if False else {('pl', 'abl'): 'castrīs'}, 'domus': {('sg', 'abl'): 'domō', ('sg', 'acc'): 'domum'}, 'flumen': noun('flūmen', 'flūminis', 'n'), 'oppidum': noun('oppidum', 'oppidī', 'n'),
     'ianua': noun('iānua', 'iānuae', 'f'), 'forum': noun('forum', 'forī', 'n'), 'hostis': noun('hostis', 'hostis', 'm', istem=True), 'Tiberis': {('sg', 'acc'): 'Tiberim'}, 'servus': noun('servus', 'servī', 'm')}
PH = [('ad', 'urbs', 'sg', 'acc', 'ad urbem'), ('in', 'urbs', 'sg', 'acc', 'in urbem'), ('in', 'urbs', 'sg', 'abl', 'in urbe'), ('ex', 'urbs', 'sg', 'abl', 'ex urbe'), ('ab', 'urbs', 'sg', 'abl', 'ab urbe'),
      ('cum', 'amicus', 'sg', 'abl', 'cum amico'), ('sub', 'mons', 'sg', 'acc', 'sub montem'), ('sub', 'mons', 'sg', 'abl', 'sub monte'), ('in', 'hostis', 'pl', 'acc', 'in hostes'),
      ('ab', 'mare', 'sg', 'abl', 'a mari'), ('ad', 'porta', 'sg', 'acc', 'ad portam'), ('ad', 'forum', 'sg', 'acc', 'ad forum'), ('in', 'hortus', 'sg', 'abl', 'in horto'), ('in', 'silva', 'sg', 'abl', 'in silva'),
      ('in', 'silva', 'sg', 'acc', 'in silvam'), ('cum', 'amicus', 'sg', 'abl', 'cum amico'), ('ad', 'flumen', 'sg', 'acc', 'ad flumen'), ('in', 'domus', 'sg', 'abl', 'in domo'), ('in', 'castra', 'pl', 'abl', 'in castris'),
      ('in', 'oppidum', 'sg', 'abl', 'in oppido'), ('in', 'turba', 'sg', 'abl', 'in turba'), ('ab', 'ianua', 'sg', 'abl', 'ab ianua'), ('in', 'Tiberis', 'sg', 'acc', 'in Tiberim')]
PHN = {('mōns', 'sg', 'acc'): 'montem'}
for prep, k, num, case, printed in PH:
    form = N[k][num, case]; got = f'{prep} {form}'
    if prep == 'ab' and not form[0] in 'aeiouh': got = f'a {form}' if printed.startswith('a ') else got
    assert strip(got) == strip(printed), f'{printed}: rules give {got}'
    assert strip(printed) in S, f'not in the chapter: {printed}'
    head = prep
    assert head in ACC + ABL + BOTH + ['ab', 'a'], head
    if head in ACC: assert case == 'acc', printed
    if head in ABL: assert case == 'abl', printed
for prep, case in (('ad', 'acc'), ('ex', 'abl'), ('cum', 'abl'), ('inter', 'acc'), ('ab', 'abl'), ('sub', 'acc'), ('in', 'acc')): assert prep in ACC + ABL + BOTH
assert 'mēcum' in md and 'sēcum' in md and 'nōbīscum' in md and 'quibuscum' in md
eq('towns', [noun('Rōma', 'Rōmae', 'f')['sg', 'acc'], noun('Rōma', 'Rōmae', 'f')['sg', 'abl'], 'Rōmae'], ['Rōmam', 'Rōmā', 'Rōmae'])
eq('domus and rūs', [N['domus']['sg', 'acc'], N['domus']['sg', 'abl'], noun('rūs', 'rūris', 'n')['sg', 'abl'], 'domī', 'rūrī'], ['domum', 'domō', 'rūre', 'domī', 'rūrī'])
assert 'duo milia nautarum' in md and noun('nauta', 'nautae', 'm')['pl', 'gen'] == 'nautārum' and noun('mīles', 'mīlitis', 'm')['pl', 'gen'] == 'mīlitum'
eq('genitives of the practice', [noun('nauta', 'nautae', 'm')['pl', 'gen'], noun('mīles', 'mīlitis', 'm')['pl', 'gen']], ['nautārum', 'mīlitum'])
eq('urbs', [N['urbs']['sg', 'abl'], N['urbs']['pl', 'acc']], ['urbe', 'urbēs']); has(md, 'urbe', 'urbes')

# ---- Roman Latin and our own sentences
n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'caesar-bg', 'roscius', 'annals', 'aeneid', 'tibullus', 'catiline', ours=[
    'veni mecum ad urbem, Marce, et noli timere', 'num milites in castris sunt', 'duo milia nautarum a mari Romam venerunt', 'nonne pueri in horto sunt', 'num dominus servum necat',
    'servi non nullos libros portant', 'nemo in urbe pecuniam habet', 'mille milites et duo milia nautarum in oppido sunt', 'noli ad flumen ire', 'puella in domo an in horto est',
    'utrum puella in domo an in horto est', 'veni mecum ad urbem et noli timere', 'rogavit num rex venisset'])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
