# checks/lat.f.nouns3.py: every declension table against the rule, the i-stem rule, the irregular nouns typed from Allen and Greenough
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.nouns3'); R = rows(md)
CASE5 = ['Nominative', 'Accusative', 'Genitive', 'Dative', 'Ablative']; CK = ['nom', 'acc', 'gen', 'dat', 'abl']

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]
def table(header, nouns, what):
    """a table with a Case column and one singular and one plural column per noun: header = ['Case', 'rēx singular', ...]"""
    t = after(header, 5); assert [r[0] for r in t] == CASE5, what
    cols = [(n, num) for n in nouns for num in ('sg', 'pl')]
    for j, (n, num) in enumerate(cols):
        eq(f'{what} {n} {num}', [noun_forms[n][num, c] for c in CK], [r[j + 1] for r in t])

# ---- rules (Allen and Greenough): the nouns of the five tables
N = {'rēx': noun('rēx', 'rēgis', 'm'), 'nōmen': noun('nōmen', 'nōminis', 'n'), 'cīvis': noun('cīvis', 'cīvis', 'm', istem=True), 'urbs': noun('urbs', 'urbis', 'f', istem=True),
     'mare': noun('mare', 'maris', 'n', istem='pure'), 'animal': noun('animal', 'animālis', 'n', istem='pure'), 'manus': noun('manus', 'manūs', 'f'),
     'cornū': noun('cornū', 'cornūs', 'n'), 'diēs': noun('diēs', 'diēī', 'm'), 'rēs': noun('rēs', 'reī', 'f')}
noun_forms = N
table(['Case', 'rēx singular', 'rēx plural', 'nōmen singular', 'nōmen plural'], ['rēx', 'nōmen'], 'consonant stems')
table(['Case', 'cīvis singular', 'cīvis plural', 'urbs singular', 'urbs plural'], ['cīvis', 'urbs'], 'i-stems')
table(['Case', 'mare singular', 'mare plural', 'animal singular', 'animal plural'], ['mare', 'animal'], 'neuter i-stems')
table(['Case', 'manus singular', 'manus plural', 'cornū singular', 'cornū plural'], ['manus', 'cornū'], '4th declension')
table(['Case', 'diēs singular', 'diēs plural', 'rēs singular', 'rēs plural'], ['diēs', 'rēs'], '5th declension')
assert N['rēs']['sg', 'gen'] == 'reī' and N['diēs']['sg', 'gen'] == 'diēī'    # short e after a consonant, long after i

# ---- the irregular nouns, typed in full from Allen and Greenough (not from the chapter)
DOMUS = {'nom': ('domus', 'domūs'), 'acc': ('domum', 'domōs or domūs'), 'gen': ('domūs', 'domuum or domōrum'), 'dat': ('domuī (or domō)', 'domibus'), 'abl': ('domō (or domū)', 'domibus')}
t = after(['Case', 'domus singular', 'domus plural'], 5); eq('domus', [tuple(r[1:]) for r in t], [DOMUS[c] for c in CK])
BOS = {'nom': ('bōs', 'bovēs'), 'acc': ('bovem', 'bovēs'), 'gen': ('bovis', 'boum'), 'dat': ('bovī', 'bōbus (būbus)'), 'abl': ('bove', 'bōbus (būbus)')}
VIS = {'nom': ('vīs', 'vīrēs'), 'acc': ('vim', 'vīrēs'), 'gen': ('(vīs)', 'vīrium'), 'dat': ('(vī)', 'vīribus'), 'abl': ('vī', 'vīribus')}
t = after(['Case', 'bōs singular', 'bōs plural', 'vīs singular', 'vīs plural'], 5); eq('bōs and vīs', [tuple(r[1:]) for r in t], [BOS[c] + VIS[c] for c in CK])
t = after(['Case', 'Iuppiter'], 6); eq('Iuppiter', [r for r in t], [['Nominative', 'Iuppiter'], ['Vocative', 'Iuppiter'], ['Accusative', 'Iovem'], ['Genitive', 'Iovis'], ['Dative', 'Iovī'], ['Ablative', 'Iove']])

# ---- the master tables: every cell is the ending of the model noun
M = {'1': noun('puella', 'puellae', 'f'), '2': noun('servus', 'servī', 'm'), '3': noun('rēx', 'rēgis', 'm'), '4': noun('manus', 'manūs', 'f'), '5': noun('diēs', 'diēī', 'm')}
ST = {'1': 'puell', '2': 'serv', '3': 'rēg', '4': 'man', '5': 'di'}
def end(d, num, c):
    return '-' + M[d][num, c][len(ST[d]):]
for num, head in (('sg', 'Singular'), ('pl', 'Plural')):
    t = after([head, '1st', '2nd', '3rd', '4th', '5th'], 5)
    for r, c in zip(t, CK):
        got = r[1:]
        want = [end(d, num, c) for d in '12345']
        if num == 'sg' and c == 'nom': want[2] = '(varies)'
        if c in ('gen', 'dat') and num == 'sg': want[4] = f"-{noun('diēs','diēī','m')['sg','gen'][2:]} or -{noun('rēs','reī','f')['sg','gen'][1:]}"
        if num == 'pl' and c == 'gen': want[2] = '-um (-ium)'
        eq(f'master {num} {c}', got, want)

# ---- declension by genitive: the five endings
t = after(['Declension', 'Genitive singular', 'Example', 'Meaning'], 5)
GEN = ['-ae', '-ī', '-is', '-ūs', '-ēī or -eī']
eq('genitive endings', [r[1] for r in t], GEN)
for r, (a, g) in zip(t, (('puella', 'puellae'), ('servus', 'servī'), ('rēx', 'rēgis'), ('manus', 'manūs'), ('diēs', 'diēī'))): assert r[2].startswith(f'{a}, {g}'), r[2]

# ---- stems from the genitive
t = after(['Entry', 'Stem', 'What the nominative hid'], 10)
for r in t:
    nom, gen = r[0].split(' (')[0].split(', '); assert gen.endswith('is') and r[1] == gen[:-2] + '-', r

# ---- the i-stem rule, computed
EXC = {'pater', 'māter', 'frāter', 'canis', 'iuvenis', 'senex'}
def syl(w):
    w = strip(w).replace('qu', 'q'); w = re.sub(r'^i(?=[aeiou])', 'j', w); w = re.sub(r'ae|au|oe', 'A', w); return sum(c in 'aeiouyA' for c in w)
def cons_before(gen):
    stem = strip(gen)[:-2]; m = re.search(r'[^aeiouy]+$', stem); return len(m.group(0)) if m else 0
def gen_pl(nom, gen, neuter=False):
    s = gen[:-2]
    if nom in EXC: return s + 'um'
    if neuter and nom.endswith(('e', 'al', 'ar')): return s + 'ium'
    if syl(nom) == syl(gen) or (syl(nom) == 1 and cons_before(gen) >= 2): return s + 'ium'
    return s + 'um'
t = after(['Noun', 'Entry', 'Why', 'Genitive plural'], 12)
for r in t:
    nom, rest = r[1].split(', ', 1); gen = rest.split(' (')[0]; neuter = '(n)' in rest
    eq(f'genitive plural of {nom}', gen_pl(nom, gen, neuter), r[3])
assert gen_pl('tempus', 'temporis', True) == 'temporum' and gen_pl('virtūs', 'virtūtis') == 'virtūtum' and gen_pl('mōns', 'montis') == 'montium'
# the four exceptions in the exercise and the quiz
eq('practice gen pl', [gen_pl(a, b, n) for a, b, n in (('hostis', 'hostis', 0), ('mīles', 'mīlitis', 0), ('nox', 'noctis', 0), ('pater', 'patris', 0), ('mōns', 'montis', 0), ('tempus', 'temporis', 1), ('mare', 'maris', 1), ('senex', 'senis', 0))],
   ['hostium', 'mīlitum', 'noctium', 'patrum', 'montium', 'temporum', 'marium', 'senum']); has(md, 'hostium', 'mīlitum', 'noctium', 'patrum', 'montium', 'temporum', 'marium', 'senum')

# ---- the vocabulary table: 31 entries, genitives in the 3rd, 4th or 5th declension
t = after(['Noun', 'Gender', 'Meaning', 'English word'], 31); assert len(t) == 31 and t[-1][0].startswith('spēs'), len(t)
for r in t:
    nom, gen = r[0].split(', '); assert gen.endswith(('is', 'ūs', 'ēī', 'eī')), r; assert r[1] in ('m', 'f', 'n', 'm, f')
assert not [r for r in R if r and r[0].startswith('aciēs')]

# ---- the Livy table
t = after(['Word', 'Entry', 'Case', 'Why'], 7)
eq('Livy words', [r[0] for r in t], ['nuntium', 'cladis', 'terrore', 'tumultu', 'concursus', 'forum', 'populi'])
assert noun('terror', 'terrōris', 'm')['sg', 'abl'] == 'terrōre' and noun('tumultus', 'tumultūs', 'm')['sg', 'abl'] == 'tumultū' and noun('concursus', 'concursūs', 'm')['sg', 'nom'] == 'concursus'
assert noun('clādēs', 'clādis', 'f', istem=True)['sg', 'gen'] == 'clādis' and noun('populus', 'populī', 'm')['sg', 'gen'] == 'populī' and noun('forum', 'forī', 'n')['sg', 'acc'] == 'forum'

# ---- practice answers
def f(a, g, gd, num, c, **k): return noun(a, g, gd, **k)[num, c]
eq('forms: genitive plurals and cases', [f('rēx', 'rēgis', 'm', 'pl', 'gen'), f('manus', 'manūs', 'f', 'sg', 'abl'), f('cīvis', 'cīvis', 'm', 'pl', 'dat'), f('diēs', 'diēī', 'm', 'pl', 'acc'), f('urbs', 'urbis', 'f', 'sg', 'gen', istem=True)],
   ['rēgum', 'manū', 'cīvibus', 'diēs', 'urbis']); has(md, 'rēgum', 'manū', 'cīvibus', 'diēs', 'urbis')
eq('diēs and rēs, plural', [N['diēs']['pl', 'gen'], N['diēs']['pl', 'abl'], N['rēs']['pl', 'gen'], N['rēs']['pl', 'abl']], ['diērum', 'diēbus', 'rērum', 'rēbus'])
assert N['rēs']['pl', 'nom'] == N['rēs']['pl', 'acc'] == 'rēs'
assert noun('pāx', 'pācis', 'f', istem=True)['pl', 'nom'] == 'pācēs'; assert noun('mīles', 'mīlitis', 'm')['pl', 'nom'] == 'mīlitēs' and noun('pōns', 'pontis', 'm', istem=True)['sg', 'acc'] == 'pontem'
assert noun('vōx', 'vōcis', 'f')['sg', 'acc'] == 'vōcem' and noun('cōnsul', 'cōnsulis', 'm')['sg', 'gen'] == 'cōnsulis' and noun('cīvis', 'cīvis', 'm', istem=True)['pl', 'nom'] == 'cīvēs'
assert noun('mōs', 'mōris', 'm')['sg', 'acc'] == 'mōrem' and noun('ars', 'artis', 'f', istem=True)['pl', 'nom'] == 'artēs' and noun('pāx', 'pācis', 'f')['sg', 'gen'] == 'pācis'
assert noun('dēns', 'dentis', 'm', istem=True)['pl', 'abl'] == 'dentibus' and noun('mors', 'mortis', 'f', istem=True)['sg', 'abl'] == 'morte' and noun('aevum', 'aevī', 'n')['sg', 'gen'] == 'aevī'
assert noun('vetustās', 'vetustātis', 'f')['sg', 'nom'] == 'vetustās' and noun('rēs', 'reī', 'f')['pl', 'gen'] == 'rērum'
has(md, 'manūs', 'nōmina', 'cornua', 'bōbus', 'Iovem', 'domī', 'domum', 'domō')

# ---- Roman Latin word for word
n = quotes(md, 'livy', 'met', 'aeneid', ours=[
    'milites regis pontem tenebant', 'cives vocem consulis audient', 'senex puerum manu tenet.',
    'regina cives in urbe vocabat.', 'cives urbem noctu relinquent.', 'urbem et mare videbimus.', 'rex rem bene gerit'])
assert n >= 5, n

# June 2025 nouns: accusative and ablative singular of day, night, summer, winter; pecora; vires
eq('diem, diē ...', [(noun(a, g, gd)['sg', 'acc'], noun(a, g, gd)['sg', 'abl']) for a, g, gd in (('diēs', 'diēī', 'm'), ('nox', 'noctis', 'f'), ('aestās', 'aestātis', 'f'), ('hiems', 'hiemis', 'f'))],
   [('diem', 'diē'), ('noctem', 'nocte'), ('aestātem', 'aestāte'), ('hiemem', 'hieme')])
has(md, 'diem, diē', 'noctem, nocte', 'aestātem, aestāte', 'hiemem, hieme', 'pecora', 'vīrēs')
assert noun('pecus', 'pecoris', 'n')['pl', 'nom'] == 'pecora'
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
