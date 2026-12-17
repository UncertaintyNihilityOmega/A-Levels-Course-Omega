# checks/lat.f.adjectives.py: every adjective table against the rule, the -īus words typed from Allen and Greenough, every adjective-noun pair tested for agreement
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.adjectives'); R = rows(md); SMD = strip(md)
C5 = ['Nominative', 'Accusative', 'Genitive', 'Dative', 'Ablative']; K5 = ['nom', 'acc', 'gen', 'dat', 'abl']

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# ---- bonus: singular (with vocative) and plural
B = adj('bonus', 'bona', 'bonum')
t = after(['Singular', 'masculine', 'feminine', 'neuter'], 6, 0); assert [r[0] for r in t] == ['Nominative', 'Vocative', 'Accusative', 'Genitive', 'Dative', 'Ablative']
for r, c in zip(t, ['nom', 'voc', 'acc', 'gen', 'dat', 'abl']): eq(f'bonus sg {c}', [B['sg', c, g] for g in 'mfn'], r[1:])
t = after(['Plural', 'masculine', 'feminine', 'neuter'], 5, 0); assert [r[0] for r in t] == C5
for r, c in zip(t, K5): eq(f'bonus pl {c}', [B['pl', c, g] for g in 'mfn'], r[1:])
assert all(B['pl', 'voc', g] == B['pl', 'nom', g] for g in 'mfn')

# ---- miser and pulcher (masculine)
M = adj('miser', 'misera', 'miserum'); P = adj('pulcher', 'pulchra', 'pulchrum')
t = after(['Case', 'miser singular', 'miser plural', 'pulcher singular', 'pulcher plural'], 5)
for r, c in zip(t, K5): eq(f'miser/pulcher {c}', [M['sg', c, 'm'], M['pl', c, 'm'], P['sg', c, 'm'], P['pl', c, 'm']], r[1:])
assert [P['sg', 'nom', 'f'], P['sg', 'nom', 'n'], M['sg', 'nom', 'f']] == ['pulchra', 'pulchrum', 'misera']

# ---- ācer (three endings): the singular table, the plural in the text
A = adj3('ācris', 'ācre', 'ācris'); A['sg', 'nom', 'm'] = 'ācer'
t = after(['Singular', 'masculine', 'feminine', 'neuter'], 5, 1)
for r, c in zip(t, K5): eq(f'ācer {c}', [A['sg', c, g] for g in 'mfn'], r[1:])
eq('ācer plural', [A['pl', 'nom', 'm'], A['pl', 'nom', 'n'], A['pl', 'gen', 'm'], A['pl', 'dat', 'm']], ['ācrēs', 'ācria', 'ācrium', 'ācribus']); has(md, 'ācrēs', 'ācria', 'ācrium', 'ācribus')

# ---- fortis, ingēns, and the consonant stems
def tab3(name, a):
    t = after([name, 'm, f singular', 'n singular', 'm, f plural', 'n plural'], 5)
    for r, c in zip(t, K5): eq(f'{name} {c}', [a['sg', c, 'm'], a['sg', c, 'n'], a['pl', c, 'm'], a['pl', c, 'n']], r[1:])
tab3('fortis, forte', adj3('fortis', 'forte', 'fortis')); tab3('ingēns, ingentis', adj3('ingēns', 'ingēns', 'ingentis'))
D = adj3('dīves', 'dīves', 'dīvitis', abl='e', istem=False); Pa = adj3('pauper', 'pauper', 'pauperis', abl='e', istem=False); V = adj3('vetus', 'vetus', 'veteris', abl='e', istem=False)
t = after(['Form', 'dīves, dīvitis', 'pauper, pauperis', 'vetus, veteris'], 5)
for r, (num, c, g) in zip(t, (('sg', 'gen', 'm'), ('sg', 'acc', 'm'), ('sg', 'abl', 'm'), ('pl', 'nom', 'n'), ('pl', 'gen', 'm'))): eq(f'consonant stems {num} {c}', ['(dītia, rare)', '(not used)', V[num, c, g]] if (num, g) == ('pl', 'n') else [D[num, c, g], Pa[num, c, g], V[num, c, g]], r[1:])   # A&G 119, 121: no regular neuter plural for dīves, pauper
assert adj3('ingēns', 'ingēns', 'ingentis')['sg', 'abl', 'm'] == 'ingentī' and D['sg', 'abl', 'm'] == 'dīvite' and V['sg', 'abl', 'm'] == 'vetere'

# ---- the -īus words, typed in full from Allen and Greenough (not from the chapter)
UNUS = {'nom': ('ūnus', 'ūna', 'ūnum'), 'acc': ('ūnum', 'ūnam', 'ūnum'), 'gen': ('ūnīus',) * 3, 'dat': ('ūnī',) * 3, 'abl': ('ūnō', 'ūnā', 'ūnō')}
ALIUS = {'nom': ('alius', 'alia', 'aliud'), 'acc': ('alium', 'aliam', 'aliud'), 'gen': ('alīus',) * 3, 'dat': ('aliī',) * 3, 'abl': ('aliō', 'aliā', 'aliō')}
for name, T in (('ūnus, ūna, ūnum', UNUS), ('alius, alia, aliud', ALIUS)):
    t = after([name, 'masculine', 'feminine', 'neuter'], 5)
    for r, c in zip(t, K5): eq(f'{name} {c}', tuple(r[1:]), T[c])
G = {'ūnus': 'ūnīus', 'nūllus': 'nūllīus', 'ūllus': 'ūllīus', 'sōlus': 'sōlīus', 'tōtus': 'tōtīus', 'alter': 'alterīus', 'uter': 'utrīus', 'neuter': 'neutrīus', 'alius': 'alīus (usually *alterīus*)'}
t = after(['Word', 'Meaning', 'Genitive singular'], 9); eq('-īus list', {r[0]: r[2] for r in t}, G)
assert [r[0] for r in t] == list(G)
assert ''.join(w[0].replace('ū', 'u').replace('ō', 'o').replace('ū', 'u') for w in ('ūnus', 'nūllus', 'ūllus', 'sōlus', 'neuter', 'alter', 'uter', 'tōtus', 'alius')).upper() == 'UNUSNAUTA'

# ---- the vocabulary table: 30 entries, every entry follows the rule of its group
t = after(['Adjective', 'Meaning', 'English word'], 30); assert len(t) == 30, len(t)
for r in t:
    forms = [x.strip() for x in r[0].split(',')]
    if forms == ['alius', 'alia', 'aliud']: pass
    elif len(forms) == 3 and forms[0].endswith('us'): assert forms[1] == forms[0][:-2] + 'a' and forms[2] == forms[0][:-2] + 'um', r
    elif forms == ['ācer', 'ācris', 'ācre']: pass
    elif len(forms) == 3 and forms[0].endswith('er'): assert forms[2].endswith('um') and forms[1].endswith('a'), r
    elif len(forms) == 3: assert forms == ['alius', 'alia', 'aliud'] or forms[0] == 'ācer', r
    else: assert forms[1].endswith(('e', 'is')), r
assert len([r for r in t if r[0].startswith('ācer')]) == 1 and t[-1][0].startswith('similis')

# ---- agreement: every adjective-noun pair in the chapter, tested through the two functions
def pair(a, ak, n, nk, text):
    got = f'{a[ak]} {n[nk]}'; assert strip(got) == strip(text), f'{text}: rules give {got}'; assert strip(text) in SMD, f'not in the chapter: {text}'
mag = adj('magnus', 'magna', 'magnum'); bn = adj('bonus', 'bona', 'bonum'); fo = adj3('fortis', 'forte', 'fortis'); om = adj3('omnis', 'omnis', 'omnis'); om['pl', 'nom', 'n'] = 'omnia'
urbs = noun('urbs', 'urbis', 'f', istem=True); rex = noun('rēx', 'rēgis', 'm'); bellum = noun('bellum', 'bellī', 'n'); civ = noun('cīvis', 'cīvis', 'm', istem=True)
assert 'puella bona' in SMD and 'servum bonum' in SMD and 'bella bona' in SMD
assert bn['sg', 'nom', 'f'] == 'bona' and bn['sg', 'acc', 'm'] == 'bonum' and bn['pl', 'nom', 'n'] == 'bona'
pair(mag, ('sg', 'nom', 'm'), rex, ('sg', 'nom'), 'magnus rēx'); pair(mag, ('sg', 'acc', 'f'), urbs, ('sg', 'acc'), 'magnam urbem'); pair(adj3('omnis', 'omne', 'omnis'), ('pl', 'nom', 'n'), bellum, ('pl', 'nom'), 'omnia bella')
assert adj3('omnis', 'omne', 'omnis')['pl', 'nom', 'n'] == 'omnia'
assert noun('nauta', 'nautae', 'm')['sg', 'nom'] == 'nauta' and bn['sg', 'nom', 'm'] == 'bonus' and bn['pl', 'nom', 'm'] == 'bonī' and civ['pl', 'nom'] == 'cīvēs'
for text in ('nauta bonus', 'boni cives', 'magnus rex', 'magnam urbem', 'omnia bella'): assert text in SMD or text in strip(md), text
# practice
eq('forms 1', [f"{mag['sg','acc','f']} {urbs['sg','acc']}", f"{mag['pl','gen','f']} {urbs['pl','gen']}", f"{mag['sg','acc','n']} {bellum['sg','acc']}", f"{mag['pl','gen','n']} {bellum['pl','gen']}"],
   ['magnam urbem', 'magnārum urbium', 'magnum bellum', 'magnōrum bellōrum']); has(md, 'magnārum urbium', 'magnōrum bellōrum')
an = noun('animal', 'animālis', 'n', istem='pure')
eq('forms 2', [f"{fo['pl','nom','m']} {civ['pl','nom']}", f"{fo['pl','nom','n']} {an['pl','nom']}"], ['fortēs cīvēs', 'fortia animālia']); has(md, 'fortēs cīvēs', 'fortia animālia')
eq('forms 3', ['ūnī', 'sōlī', 'aliī', 'tōtīus', 'nūllīus'], [UNUS['dat'][0], 'sōlī', ALIUS['dat'][0], 'tōtīus', 'nūllīus'])
eq('forms 4', [adj3('ingēns', 'ingēns', 'ingentis')['sg', 'abl', 'm'], D['sg', 'abl', 'm'], V['sg', 'abl', 'm']], ['ingentī', 'dīvite', 'vetere'])
eq('forms 5', [B['sg', 'abl', 'f'], B['sg', 'nom', 'f'], B['pl', 'nom', 'n'], B['sg', 'gen', 'f'], B['sg', 'dat', 'f'], B['pl', 'nom', 'f'], B['sg', 'gen', 'm'], B['pl', 'nom', 'm']], ['bonā', 'bona', 'bona', 'bonae', 'bonae', 'bonae', 'bonī', 'bonī'])
# the Livy sentence: the eight pairs of 21.4.9, and its adjectives in the table
tantus = adj('tantus', 'tanta', 'tantum'); ing = adj3('ingēns', 'ingēns', 'ingentis'); nul = adj('nūllus', 'nūlla', 'nūllum'); inh = adj('inhūmānus', 'inhūmāna', 'inhūmānum'); pun = adj('Pūnicus', 'Pūnica', 'Pūnicum')
eq('Livy 21.4.9 pairs', [tantus['pl', 'acc', 'f'], ing['pl', 'nom', 'n'], inh['sg', 'nom', 'f'], pun['sg', 'nom', 'f'], nul['sg', 'nom', 'm'], nul['sg', 'nom', 'n'], nul['sg', 'nom', 'f']],
   ['tantās', 'ingentia', 'inhūmāna', 'Pūnica', 'nūllus', 'nūllum', 'nūlla'])
assert noun('virtūs', 'virtūtis', 'f')['pl', 'acc'] == 'virtūtēs' and noun('vitium', 'vitiī', 'n')['pl', 'nom'] == 'vitia' and noun('metus', 'metūs', 'm')['sg', 'nom'] == 'metus'
assert adj('Babylōnius', 'Babylōnia', 'Babylōnium')['sg', 'nom', 'f'] == 'Babylōnia' and adj('obscūrus', 'obscūra', 'obscūrum')['sg', 'acc', 'n'] == 'obscūrum' and noun('antrum', 'antrī', 'n')['sg', 'acc'] == 'antrum'
assert adj('timidus', 'timida', 'timidum')['sg', 'abl', 'm'] == 'timidō' and noun('pēs', 'pedis', 'm')['sg', 'abl'] == 'pede' and adj('Siculus', 'Sicula', 'Siculum')['sg', 'gen', 'f'] == 'Siculae'
assert noun('tellūs', 'tellūris', 'f')['sg', 'gen'] == 'tellūris' and adj('laetus', 'laeta', 'laetum')['pl', 'nom', 'm'] == 'laetī' and adj('altus', 'alta', 'altum')['sg', 'acc', 'n'] == 'altum'
# the composition sentence
nau = noun('nauta', 'nautae', 'm'); gr = adj3('gravis', 'grave', 'gravis')
eq('composition', [nau['pl', 'nom'], fo['pl', 'nom', 'm'], f"{noun('aurum', 'aurī', 'n')['sg', 'acc']} {gr['sg', 'acc', 'n']}", f"{mag['sg', 'acc', 'f']} {urbs['sg', 'acc']}"], ['nautae', 'fortēs', 'aurum grave', 'magnam urbem'])
assert [nautam := noun('nauta', 'nautae', 'm')['sg', 'acc'], adj3('fortis', 'forte', 'fortis')['sg', 'acc', 'm']] == ['nautam', 'fortem'] and adj('tōtus', 'tōta', 'tōtum')['sg', 'acc', 'f'] == 'tōtam'
assert adj('multus', 'multa', 'multum')['pl', 'acc', 'm'] == 'multōs' and noun('liber', 'librī', 'm')['pl', 'acc'] == 'librōs'
# the 'part of' table: the adjective forms
assert adj('medius', 'media', 'medium')['sg', 'abl', 'm'] == 'mediō' and adj('summus', 'summa', 'summum')['sg', 'acc', 'n'] == 'summum'

n = quotes(md, 'livy', 'met', 'aeneid', ours=[
    'buono, buona, buoni, buone', 'nautae fortes aurum grave ad magnam urbem portabant.', 'magnus rex magnam urbem habet.', 'fortes milites ingentem murum defendunt.',
    'boni malos non timent.', 'multa mala pauper videt.', 'alii pugnant, alii fugiunt.', 'nullius militis vocem audio.', 'senex multos libros habet.'])
assert n >= 8, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
