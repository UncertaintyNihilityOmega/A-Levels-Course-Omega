# checks/lat.f.cases.py: every form from the rule, every sentence word is in the chapter's lexicon, the readings of ambiguous endings
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.cases'); R = rows(md)

# the lexicon of the chapter: every noun in every case, by rule
NOUNS = {'puella': ('puellae', 'f'), 'rēgīna': ('rēgīnae', 'f'), 'nauta': ('nautae', 'm'), 'servus': ('servī', 'm'), 'dominus': ('dominī', 'm'), 'amīcus': ('amīcī', 'm'),
         'fīlius': ('fīlī', 'm'), 'equus': ('equī', 'm'), 'gladius': ('gladī', 'm'), 'villa': ('villae', 'f'), 'via': ('viae', 'f'), 'dōnum': ('dōnī', 'n')}
FORMS = {}                                                         # unmarked form -> set of (case, number)
for nom, (gen, g) in NOUNS.items():
    v = {'fīlius': 'fīlī', 'gladius': 'gladī'}.get(nom)
    t = noun(nom, {'fīlius': 'fīliī', 'gladius': 'gladiī'}.get(nom, gen), g, voc=v) if g != 'f' else noun(nom, gen, g)   # -ius nouns: the stem has i; the contracted genitive is added below
    if v: FORMS.setdefault(strip(gen), set()).add(('gen', 'sg'))
    if nom == 'nauta': t = noun('nauta', 'nautae', 'f')            # same endings as puella; the gender is masculine
    for (num, case), f in t.items(): FORMS.setdefault(strip(f), set()).add((case, num))
    has(md, f'{nom}, {gen}')
VERBS = 'videt amat vocat laudat portat timet dat vulnerat venit est vident amant vocant laudant portant timent dant vulnerant veniunt sunt monstrant'.split()
SMALL = 'et non ad cum ab per in rerum lacrimae'.split()
LEX = set(FORMS) | set(VERBS) | set(SMALL)

# the table of one noun in six cases: servus and puella
S = noun('servus', 'servī', 'm'); P = noun('puella', 'puellae', 'f')
for case, c in (('Nominative', 'nom'), ('Vocative', 'voc'), ('Accusative', 'acc'), ('Genitive', 'gen'), ('Dative', 'dat'), ('Ablative', 'abl')):
    row = next(r for r in R if r[0] == case and len(r) == 3)
    eq(case, [S['sg', c], P['sg', c]], row[1:])

# the plural table: subject and object plural of servus and puella
for job, c in (('Subject, plural', 'nom'), ('Object, plural', 'acc')):
    row = next(r for r in R if r[0] == job and len(r) == 3)
    eq(job, [S['pl', c], P['pl', c]], [re.sub(r" '.*", '', x) for x in row[1:]])

# readings of the ambiguous endings used in the chapter
eq('puellae', FORMS['puellae'], {('nom', 'pl'), ('gen', 'sg'), ('dat', 'sg')} | {('voc', 'pl')})
assert FORMS['servo'] == {('dat', 'sg'), ('abl', 'sg')} and FORMS['servi'] == {('gen', 'sg'), ('nom', 'pl'), ('voc', 'pl')} - {('voc', 'pl')} | {('voc', 'pl')}
assert ('acc', 'sg') in FORMS['servum'] and ('acc', 'sg') in FORMS['puellam'] and FORMS['serve'] == {('voc', 'sg')}
assert FORMS['gladio'] == {('dat', 'sg'), ('abl', 'sg')} and ('abl', 'sg') in FORMS['amico'] and ('nom', 'sg') in FORMS['puella'] and ('abl', 'sg') in FORMS['puella']
assert ('acc', 'sg') in FORMS['donum'] and ('nom', 'sg') in FORMS['donum'], 'neuter: nominative = accusative'
assert FORMS['villam'] == {('acc', 'sg')} and ('gen', 'sg') in FORMS['nautae'] and ('dat', 'sg') in FORMS['nautae'] and ('nom', 'pl') in FORMS['nautae']
assert ('gen', 'sg') in FORMS['domini'] and ('nom', 'pl') in FORMS['domini'] and ('nom', 'sg') in FORMS['dominus']
assert ('acc', 'sg') in FORMS['filium'] and ('voc', 'sg') in FORMS['fili'] and ('acc', 'sg') in FORMS['equum'] and ('acc', 'sg') in FORMS['gladium']

# every word of every Latin sentence in italics is known; every verb ending is -t or -nt
sent = []
for q in re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md):
    q = q.strip()
    if q.endswith('.') and len(q.split()) >= 3 and not re.search('[āēīōū]', q): sent.append(q)
for q in sent:
    for w in re.findall(r"[a-z]+", q.lower()):
        assert w in LEX or w in ('regina', 'rerum'), f'word not in the lexicon: {w} in {q!r}'
assert len(sent) >= 20, len(sent)

# the verb ending test: -t one doer, -nt more than one
for v in VERBS:
    assert v.endswith(('t', 'nt')), v
assert all(v.endswith('nt') for v in 'vident amant vocant laudant portant timent dant vulnerant veniunt sunt monstrant'.split())

n = quotes(md, 'livy', 'aeneid', ours=[
    'nauta cum servo per viam ad villam venit.', 'servus gladium nautae portat.', 'dominus amicum videt et filium vocat.', 'filius domini gladium timet.',
    'nauta filio domini donum dat.', 'filius nautam laudat et servos vocat.', 'servi donum ad villam portant.',
    'dominus amico equum dat.', 'nauta cum filio reginae in villam venit.', 'servus gladio domini equum vulnerat.',
    'vident, amant, vocant, laudant, portant, timent, dant, vulnerant, veniunt', 'dominus servo donum dat', 'amicus servi puellam laudat.', 'nauta servo donum portat.',
    'amicus puellae servum videt.', 'dominus puellae donum dat.', 'servus nautae gladium portat.', 'regina nautae donum dat.', 'nauta gladio equum vulnerat.',
    'nautae cum servo ad villam veniunt.', 'regina filium domini laudat.', 'gladium nautae servus portat et ad reginam venit.',
    'nautae servo dominum monstrant et cum amico ad villam veniunt.', 'cum amico ad villam'])
assert n >= 2, n
print(f'ok: {len(sent)} sentences, {len(FORMS)} noun forms in the lexicon, {n} Roman phrases, {wordcount(md)} words in the file')
