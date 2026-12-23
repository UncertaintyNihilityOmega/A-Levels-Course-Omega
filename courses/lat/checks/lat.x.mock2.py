# checks/lat.x.mock2.py: the Curtius passage, marks of both sections, the English word count, every word of our model Latin against the rules
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.x.mock2')
norm = lambda s: ' '.join(re.sub(r'[^\w\s]', ' ', strip(s)).split())

# --- Curtius 7.5.9-13 (cut after the first sentence of 13), word for word, six sections
cu = text('curtius'); want = ' '.join(cu[f'7.5.{i}'] for i in range(9, 13)) + ' ' + cu['7.5.13'].split(' sed ')[0]
b = re.search(r'> \*\*Curtius Rufus 7\.5\.9–13 \(shortened\)\*\*\\\n((?:>.*\n)+)', md).group(1)
body = ' '.join(re.sub(r'^>\s*|<sup>.*?</sup>|\\$', '', l) for l in b.splitlines())
eq('passage', norm(body), norm(want)); eq('sections', re.findall(r'<sup>(\d+)</sup>', b), list('123456'))
n = wordcount(body.replace('…', '')); assert 105 <= n <= 135, n

# --- marks
answers = re.findall(r'\nA: (.*?)\n:::', md, flags=re.S); eq('answers', len(answers), 2)
a = [int(x) for x in re.findall(r'\*\*(\d+)\*\*', answers[0])]
eq('Section A marks in order', a, [5, 2, 6, 5, 6, 1, 5, 5, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1])
eq('comprehension', sum(a[:6]), 25); eq('translation', sum(a[6:8]), 10); eq('grammar', sum(a[8:]), 4 * 2 + 3 + 2 + 2); eq('A total', sum(a), 50)
q = md[md.index('(a) Section 1:'):md.index('\nA: **Comprehension')]
eq('question marks', [int(x) for x in re.findall(r'\((\d+) marks?\)', q)], [5, 2, 6, 5, 6, 1, 10, 8, 3, 2, 2])
s = [int(x) for x in re.findall(r'\*\*(\d+)\*\*', answers[1])]; eq('Section B marks', s, [5] * 10); eq('B total', sum(s), 9 * 5 + 5)
assert '@total 50' in md and '@answer 1' in md and '@time 1 h 15 min' in md
for t in ('**A\\*** 37, **A** 32, **B** 28, **C** 24, **D** 20, **E** 16',): assert t in md, t

# --- the English: nine sentences, 145-155 words
eng = re.findall(r'^(\d)\. (.+)$', md[md.index('## Section B'):md.index('**Names.**', md.index('## Section B'))], flags=re.M)
eq('nine sentences', [i for i, _ in eng], list('123456789')); w = sum(wordcount(t) for _, t in eng); assert 145 <= w <= 155, w

# --- every word of our model Latin (and the alternatives) from a rule or from A&G's tables
F = set()
def add(*ws): F.update(strip(x) for x in ws)
def N(*a, **k): add(*noun(*a, **k).values())
def V(*a):
    v = verb(*a)
    for k, x in v.items():
        for y in (x if isinstance(x, list) else [x]): add(*y.split())
    if ('part', 'perf') in v: p = v['part', 'perf'][:-2]; add(*adj(p + 'us', p + 'a', p + 'um').values())
    return v
for args in (('Androclus', 'Androclī', 'm'), ('servus', 'servī', 'm'), ('Rōmānus', 'Rōmānī', 'm'), ('prōvincia', 'prōvinciae', 'f'), ('Āfrica', 'Āfricae', 'f'), ('dominus', 'dominī', 'm'),
             ('sōlitūdō', 'sōlitūdinis', 'f'), ('specus', 'specūs', 'm'), ('leō', 'leōnis', 'm'), ('pēs', 'pedis', 'm'), ('spīna', 'spīnae', 'f'), ('vulnus', 'vulneris', 'n'), ('dolor', 'dolōris', 'm'),
             ('annus', 'annī', 'm'), ('cibus', 'cibī', 'm'), ('mīles', 'mīlitis', 'm'), ('Rōma', 'Rōmae', 'f'), ('bēstia', 'bēstiae', 'f'), ('circus', 'circī', 'm'), ('manus', 'manūs', 'f'), ('causa', 'causae', 'f'), ('dōnum', 'dōnī', 'n')):
    N(*args)
for args in (('magnus', 'magna', 'magnum'), ('maximus', 'maxima', 'maximum')): add(*adj(*args).values())
add(*adj3('ingēns', 'ingēns', 'ingentis').values())
V(1, 'habitō', 'habitāre', 'habitāv', 'habitāt'); V(2, 'timeō', 'timēre', 'timu'); V(3, 'regō', 'regere', 'rēx', 'rēct'); V(1, 'verberō', 'verberāre', 'verberāv', 'verberāt')
V(3, 'fugiō', 'fugere', 'fūg', 'fugit') if False else V('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); V(2, 'lateō', 'latēre', 'latu'); V(1, 'intrō', 'intrāre', 'intrāv', 'intrāt')
V(1, 'vulnerō', 'vulnerāre', 'vulnerāv', 'vulnerāt'); V(3, 'accēdō', 'accēdere', 'access', 'access'); V(2, 'praebeō', 'praebēre', 'praebu', 'praebit'); V(3, 'porrigō', 'porrigere', 'porrēx', 'porrēct')
V(3, 'extrahō', 'extrahere', 'extrāx', 'extract'); V(1, 'lavō', 'lavāre', 'lāv', 'laut'); V(1, 'līberō', 'līberāre', 'līberāv', 'līberāt'); V(4, 'obdormiō', 'obdormīre', 'obdormīv', 'obdormīt')
V(3, 'relinquō', 'relinquere', 'relīqu', 'relict'); V('3io', 'capiō', 'capere', 'cēp', 'capt'); V(3, 'mittō', 'mittere', 'mīs', 'miss'); V('3io', 'obiciō', 'obicere', 'obiēc', 'obiect'); V(1, 'dō', 'dare', 'ded', 'dat')
V(3, 'agnōscō', 'agnōscere', 'agnōv', 'agnit'); V(3, 'lambō', 'lambere', 'lamb', 'lambit'); V(3, 'cognōscō', 'cognōscere', 'cognōv', 'cognit')
ferō_impf = ['ferēbam', 'ferēbās', 'ferēbat']; add(*ferō_impf)                     # ferō, A&G 200: regular in the imperfect
add('lāvit', 'coepit', 'coepī', 'coepisse')                                        # lavō's perfect; coepī is defective (A&G 205)
add('sum', 'es', 'est', 'sumus', 'estis', 'sunt', 'eram', 'erās', 'erat', 'erāmus', 'erant', 'esse', 'praeerat', 'daretur', 'darētur', 'dederat')   # sum, praesum, dō (short a: darētur)
add('is', 'ea', 'id', 'eum', 'eam', 'eius', 'eī', 'eō', 'eōs', 'quī', 'quae', 'quod', 'quem', 'cuius', 'cui', 'quō', 'cuiusdam', 'quīdam', 'īdem', 'eōdem', 'suum', 'suus', 'suās')   # pronouns, A&G 146-151
add('in', 'ad', 'ā', 'ab', 'et', 'ut', 'dum', 'quamquam', 'cum', 'tamen', 'tandem', 'cotīdiē', 'saevē', 'maximē', 'trēs', '-que')                                         # indeclinables
add('pedemque', 'leonemque', 'manusque')                                                      # word + -que
assert strip('pedem') in F and strip('leonem') in F and strip('manus') in F
add('Caesar', 'Caesaris')
# alternatives accepted in the mark scheme (principal parts and cases as in the dictionary)
add('ille', 'obtinebat', 'crūdēliter', 'dēserta', 'lateret', 'etsī', 'timēret', 'sine', 'per', 'postquam', 'ē', 'ēgressus', 'dēnique', 'autem', 'immissus', 'venit', 'vēnit', 'tulit', 'attulit', 'afferebat',
    'manūmīsit', 'dōnāvit', 'rem', 'perterritus', 'sibi', 'sē', 'eam', 'praeerat', 'māgnus', 'tribus', 'annīs')
# wrong forms, printed only as errors in the lists
WRONG = {'romano', 'quem', 'solitudine', 'idem', 'eo', 'suas', 'cognitus', 'circum', 'maximum', 'extractus', 'dolorem', 'specum', 'obiciebatur', 'mittebatur', 'specus', 'relictus'}
add(*WRONG)
ans = answers[1]; lat = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', ans); assert len(lat) >= 14, len(lat)
bad = sorted({x for piece in lat for x in norm(piece).split() if x not in {norm(y) for y in F}})
assert not bad, f'words of our Latin not produced by a rule: {bad}'
for piece in ('qui provinciam Africam regebat', 'spina ingenti extracta', 'bestiis obiceretur', 'dono dedit'): assert piece in md, piece

# --- the Latin names and words given
for t in ('specus, specūs', 'spīna, -ae', 'obdormiō, obdormīre, obdormīvī', 'lambō, lambere, lambī'): assert t in md, t
src = norm(' '.join(cu.values())); allit = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md)
ours = [x for p in allit if not (p.count(',') >= 2 and re.search('[āēīōū]', p)) for x in re.split('…', p) if len(x.split()) >= 4 and norm(x) not in src and x in ans]
quotes(md, 'curtius', ours=ours)
print(f'ok: Curtius {n} words, English {w} words in 9 sentences, 50 marks a section, {wordcount(md)} words in the file')
