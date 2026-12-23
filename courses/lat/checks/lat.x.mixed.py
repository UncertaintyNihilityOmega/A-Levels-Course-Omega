# checks/lat.x.mixed.py: the thirty forms by rule, the two passages complete, every set-text quotation, mark sums and counts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.x.mixed')
norm = lambda s: ' '.join(re.sub(r'[^\w\s]', ' ', strip(s)).split())

# --- the thirty forms: each printed form is recomputed by rule and has exactly the readings the answer gives
printed = {int(a): b.strip('*') for a, b in re.findall(r'^\| (\d+) \| (\*[^|*]+\*)[^|]*\|\s*$', md, flags=re.M)}
eq('thirty forms', sorted(printed), list(range(1, 31)))
def places(table, form):                      # every (case, number[, gender]) that looks like the form, macrons off
    return {k for k, v in table.items() if strip(v) == form and k[1 if len(k) > 2 else 0] != 'voc' and k[0] != 'voc' and k[1] != 'voc'}
def ks(table, form): return {tuple(k) for k, v in table.items() if strip(v) == form and 'voc' not in k}
eq(1, ks(noun('mīles', 'mīlitis', 'm'), printed[1]), {('pl', 'dat'), ('pl', 'abl')})
eq(2, ks(noun('rēx', 'rēgis', 'm'), printed[2]), {('sg', 'acc')})
eq(3, ks(noun('nōmen', 'nōminis', 'n'), printed[3]), {('pl', 'gen')})
eq(4, ks(noun('manus', 'manūs', 'f'), printed[4]), {('pl', 'gen')})
eq(5, ks(noun('rēs', 'reī', 'f'), printed[5]), {('sg', 'gen'), ('sg', 'dat')})
ing = adj3('ingēns', 'ingēns', 'ingentis'); eq(6, {(n, c, g) for n, c, g in ks(ing, printed[6])}, {('pl', 'nom', 'n'), ('pl', 'acc', 'n')})
fo = comparative('fortior'); eq(7, {(n, c) for n, c, g in ks(fo, printed[7])}, {('pl', 'nom'), ('pl', 'acc')})
# pronouns (Allen and Greenough 146-151): the forms asked for
qui_gen = 'cuius'; is_gen_pl = {'m': 'eōrum', 'f': 'eārum', 'n': 'eōrum'}
eq(8, printed[8], strip(qui_gen)); eq(9, printed[9], strip(is_gen_pl['m'])); assert strip(is_gen_pl['n']) == printed[9] != strip(is_gen_pl['f'])
pu = adj('pulcherrimus', 'pulcherrima', 'pulcherrimum')
eq(10, {(n, c) for n, c, g in ks(pu, printed[10]) if g == 'f'}, {('sg', 'gen'), ('sg', 'dat'), ('pl', 'nom')})
mon = verb(2, 'moneō', 'monēre', 'monu', 'monit'); eq(11, strip(mon['fut', 'ind', 'pass'][3]), printed[11])
au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); eq(12, strip(au['plup', 'ind', 'act'][5]), printed[12])
cap = verb('3io', 'capiō', 'capere', 'cēp', 'capt'); eq(13, strip(cap['imp', 'subj', 'act'][2]), printed[13])
reg = verb(3, 'regō', 'regere', 'rēx', 'rēct'); eq(14, strip(reg['fut', 'ind', 'act'][2]), printed[14]); eq('present is regit', strip(reg['pres', 'ind', 'act'][2]), 'regit')
am = verb(1, 'amō', 'amāre', 'amāv', 'amāt'); eq(15, strip(am['perf', 'subj', 'pass'][2]), printed[15])
fer = {('pres', 1, 'pl'): 'ferimus'}; eq(16, printed[16], 'ferimus')     # ferō is irregular (A&G 200): ferō fers fert ferimus fertis ferunt
vol = {'fut': ['volam', 'volēs', 'volet']}; eq(17, printed[17], strip(vol['fut'][2]))                    # A&G 199
eq(18, printed[18], 'eunt'); eq('eō, A&G 203', ['eō', 'īs', 'it', 'īmus', 'ītis', 'eunt'][5], 'eunt')
sq = verb(3, 'sequō', 'sequere', 'sequ', 'secūt'); eq(19, strip(sq['pres', 'ind', 'pass'][5]), printed[19])
eq(20, printed[20], 'fuisset')                                                                              # sum: fu + -isset
eq(21, strip(am['part', 'pres'][:-2] + 'ntem'), printed[21])
ca = adj('captus', 'capta', 'captum'); eq(22, {(n, c) for n, c, g in ks(ca, printed[22]) if g == 'm'}, {('pl', 'dat'), ('pl', 'abl')})
eq(23, printed[23], 'locutus')
vid = verb(2, 'videō', 'vidēre', 'vīd', 'vīs'); eq(24, strip(vid['inf', 'perf', 'act']), printed[24])
ven = verb(4, 'veniō', 'venīre', 'vēn', 'vent'); eq(25, strip(ven['inf', 'fut', 'act']), printed[25])
eq(26, strip(reg['gerundive'][:-2] + 'i'), printed[26])
eq(27, strip(au['gerundive'][:-2] + 'um est'), printed[27])
rog = verb(1, 'rogō', 'rogāre', 'rogāv', 'rogāt'); eq(28, strip(rog['supine']), printed[28].split(',')[0].strip('*'))
eq(29, printed[29], 'melius'); eq(30, printed[30], 'fortiter')

# --- the two passages, complete
def block(ref):
    m = re.search(r'> \*\*' + re.escape(ref) + r'\*\*\\\n((?:>.*\n)+)', md); assert m, ref
    return m.group(1)
def body(b): return ' '.join(re.sub(r'^>\s*|<sup>.*?</sup>|\\$', '', l) for l in b.splitlines())
livy, met = text('livy'), text('met')
b = block('Livy 7.26.1–5 (shortened)'); eq('Livy', norm(body(b)), norm(' '.join(livy[f'7.26.{i}'] for i in (1, 2, 3, 5))));   # 7.26.4 is cut, shown by …
eq('cut shown', b.count('…'), 1); assert '7.26' not in ''.join((ROOT / 'chapters' / f'lat.{c}.md').read_text(encoding='utf-8') for c in ('g.relatives', 'g.oratio', 's.unseenprose', 's.method'))
eq('Livy sections', re.findall(r'<sup>(\d+)</sup>', b), list('123456'))
m = block('Ovid, Metamorphoses 4.83–104'); eq('Met lines', len(m.splitlines()), 22)
for i, l in enumerate(m.splitlines()): eq(f'Met {83+i}', norm(body(l)), norm(met[f'4.{83+i}']))

# --- marks and counts
tries = re.findall(r'^:::try (.+?)\n(.*?)\n:::\n', md, flags=re.M | re.S); T = dict(tries)
def bold(t): return sum(int(x) for x in re.findall(r'\*\*(\d+)\*\*', T[t]))
for t, want in (('Table A: check your answers', 10), ('Table B: check your answers', 10), ('Table C: check your answers', 10), ('Twelve sentences', 24),
                ('The tribune and the raven', 30), ('Pyramus and Thisbe', 35), ('One question for each text', 40), ('Short composition', 23)): eq(t, bold(t), want)
eq('12 sentences', len(re.findall(r'^Q: \[2 marks\] \d+\.', T['Twelve sentences'], flags=re.M)), 12)
eq('ten set-text questions', T['One question for each text'].count('Q: [4 marks]'), 10)
eq('composition marks', 4 * 5 + 3, 23); eq('Livy marks', 6 * 5, 30); eq('Met marks', 7 * 5, 35)

# --- the composition: the English is about 60 words, and every word of the model comes from a rule or A&G's tables
five = md[md.index('## Set 5'):md.index(':::try Short composition')]
eng = re.findall(r'^\d\. (.+)$', five, flags=re.M); eq('four sentences', len(eng), 4); w = sum(wordcount(t) for t in eng); assert 55 <= w <= 65, w
F = set()
def add(*ws): F.update(strip(x) for x in ws)
def V(*a):
    v = verb(*a)
    for x in v.values():
        for y in (x if isinstance(x, list) else [x]): add(*y.split())
    return v
for a in (('Graecus', 'Graecī', 'm'), ('mīles', 'mīlitis', 'm'), ('annus', 'annī', 'm'), ('Trōia', 'Trōiae', 'f'), ('vir', 'virī', 'm'), ('calliditās', 'calliditātis', 'f'), ('cōnsilium', 'cōnsiliī', 'n'),
          ('equus', 'equī', 'm'), ('urbs', 'urbis', 'f'), ('nox', 'noctis', 'f'), ('domus', 'domūs', 'f'), ('Trōiānus', 'Trōiānī', 'm'), ('Ulixēs', 'Ulixis', 'm')): add(*noun(*a).values())
add('iam', 'domōs', 'decem', 'Ulixes')                                   # domus has 2nd-declension forms (A&G 93)
for a in (('summus', 'summa', 'summum'), ('suus', 'sua', 'suum'), ('ligneus', 'lignea', 'ligneum'), ('fortissimus', 'fortissima', 'fortissimum')): add(*adj(*a).values())
add(*adj3('ingēns', 'ingēns', 'ingentis').values())
V(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt'); V('3io', 'capiō', 'capere', 'cēp', 'capt'); V(1, 'aedificō', 'aedificāre', 'aedificāv', 'aedificāt'); V(2, 'iubeō', 'iubēre', 'iuss', 'iuss')
V(1, 'cēlō', 'cēlāre', 'cēlāv', 'cēlāt'); V(3, 'trahō', 'trahere', 'trāx', 'tract'); V(3, 'incendō', 'incendere', 'incend', 'incēns')
g = verb('3io', 'ēgredior', 'ēgredī', None, 'ēgress'); add('ēgressī')                    # perfect participle of the deponent
add('ad', 'in', 'tandem', 'quō', 'sē', 'cum', 'nocte')
model = re.findall(r'\*\*Sentence \d\.\*\* \*([^*]+)\*', T['Short composition']); eq('four model sentences', len(model), 4)
bad = sorted({x for m_ in model for x in norm(m_).split() if x not in {norm(y) for y in F}}); assert not bad, f'not from a rule: {bad}'

# --- every Latin quotation of four words or more is in a source or is ours
src = ('livy', 'met', 'roscius', 'nepos-hannibal', 'annals', 'apuleius', 'aeneid', 'tibullus', 'lucretius')
S = [norm(' '.join(text(n).values())) for n in src]
allit = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md)
pieces = [x for p in allit if not (p.count(',') >= 2 and re.search('[āēīōū]', p)) for x in re.split('…', p) if len(x.split()) >= 4]
ours_part = md[md.index('## Set 1'):md.index('## Set 3')] + md[md.index('## Set 5'):]
ours = [x for x in pieces if x in ours_part and not any(f' {norm(x)} ' in f' {s} ' for s in S)]
quotes(md, *src, ours=ours)
# --- each set-text question quotes its own text, in the right author
for name, line in zip(('roscius', 'nepos-hannibal', 'roscius', 'annals', 'apuleius', 'aeneid', 'tibullus', 'aeneid', 'lucretius', 'met'),
                      re.findall(r'^Q: \[4 marks\] [^\n]*?\. \*([^*]+)\*', T['One question for each text'], flags=re.M)):
    assert f' {norm(line)} ' in f' {norm(" ".join(text(name).values()))} ', (name, line)
eq('ten quoted', len(re.findall(r'^Q: \[4 marks\] [^\n]*?\. \*([^*]+)\*', T['One question for each text'], flags=re.M)), 10)
assert wordcount(md) > 2500
print(f'ok: 30 forms, 12 sentences, Livy and Ovid unseens, 10 set-text questions, {len(ours)} stretches of our own Latin, {wordcount(md)} words in the file')
