# checks/lat.f.nouns.py: every table from the rule, the ambiguity table from the generated forms, the thirty nouns, every sentence word in the lexicon
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.nouns'); R = rows(md)
CN = {'Nominative': 'nom', 'Vocative': 'voc', 'Accusative': 'acc', 'Genitive': 'gen', 'Dative': 'dat', 'Ablative': 'abl'}

# ---- the model nouns, by rule
P = noun('puella', 'puellae', 'f'); S = noun('servus', 'servī', 'm'); B = noun('bellum', 'bellī', 'n')
PU = noun('puer', 'puerī', 'm'); AG = noun('ager', 'agrī', 'm'); VI = noun('vir', 'virī', 'm')
for case, c in CN.items():
    if c == 'voc': continue
    r = next(r for r in R if r[0] == case and len(r) == 3 and r[1] == P['sg', c]); eq(f'puella {case}', [P['sg', c], P['pl', c]], r[1:])
    r = next(r for r in R if r[0] == case and len(r) == 5); eq(f'servus/bellum {case}', [S['sg', c], S['pl', c], B['sg', c], B['pl', c]], r[1:])
four = [r for r in R if len(r) == 4 and r[0] in CN]
assert len(four) == 10, len(four)
for n, num in ((0, 'sg'), (5, 'pl')):
    for r in four[n:n + 5]:
        c = CN[r[0]]; eq(f'puer ager vir {num} {r[0]}', [PU[num, c], AG[num, c], VI[num, c]], r[1:])
eq('neuter nominative = accusative (singular, plural)', [B['sg', 'nom'] == B['sg', 'acc'], B['pl', 'nom'] == B['pl', 'acc'], B['pl', 'nom'][-1]], [True, True, 'a'])

# ---- vocatives
for r in R:
    m = re.match(r"([^\s*]+)\* ", r[0]) if len(r) == 3 else None
    if m and r[1] == m.group(1) and m.group(1) in ('servus', 'dominus', 'amīcus', 'Mārcus', 'fīlius', 'deus', 'puer'):
        n = m.group(1); got = {'fīlius': 'fīlī', 'deus': 'deus'}.get(n) or noun(n, {'servus': 'servī', 'dominus': 'dominī', 'amīcus': 'amīcī', 'Mārcus': 'Mārcī', 'puer': 'puerī'}[n], 'm')['sg', 'voc']
        eq(f'vocative of {n}', got, r[2])
assert sum(1 for r in R if len(r) == 3 and not r[0].startswith('-') and r[2] in ('serve', 'domine', 'amīce', 'Mārce', 'fīlī', 'deus', 'puer')) == 7
eq('voc of -us nouns', [S['sg', 'voc'], noun('dominus', 'dominī', 'm')['sg', 'voc']], ['serve', 'domine'])

# ---- deus, from Allen and Greenough (typed here, not copied from the chapter)
DEUS = {'Nominative': ['deus', 'dī (also deī, diī)'], 'Vocative': ['deus', 'dī'], 'Accusative': ['deum', 'deōs'], 'Genitive': ['deī', 'deōrum (also deum)'],
        'Dative': ['deō', 'dīs (also deīs, diīs)'], 'Ablative': ['deō', 'dīs (also deīs, diīs)']}
for case, want in DEUS.items():
    eq(f'deus {case}', want, next(r for r in R if r[0] == case and len(r) == 3 and r[1] in ('deus', 'deum', 'deī', 'deō'))[1:])
# special plurals: dea and filia; filius plural
assert strip('deābus') in strip(md) and 'fīliābus' in md and all(w in md for w in ('fīliī, fīliōs, fīliōrum, fīliīs',))
eq('filius plural by rule', [noun('fīlius', 'fīliī', 'm')['pl', c] for c in ('nom', 'acc', 'gen', 'dat')], ['fīliī', 'fīliōs', 'fīliōrum', 'fīliīs'])

# ---- the table of ambiguous endings, computed from every form of the model nouns
STEMS = {'puella': ('puell', P), 'servus': ('serv', S), 'bellum': ('bell', B), 'puer': ('puer', PU), 'ager': ('agr', AG), 'vir': ('vir', VI)}
READ = {}
for n, (stem, t) in STEMS.items():
    for (num, c), f in t.items():
        if c == 'voc' and f == t[num, 'nom']: continue
        if not f.startswith(stem) or f == stem: continue
        READ.setdefault('-' + strip(f[len(stem):]), set()).add(f"{ {'nom':'nominative','voc':'vocative','acc':'accusative','gen':'genitive','dat':'dative','abl':'ablative'}[c]} {'singular' if num == 'sg' else 'plural'}")
ending_rows = [r for r in R if len(r) == 3 and r[0].startswith('-') and ('singular' in r[1] or 'plural' in r[1])]
assert len(ending_rows) == 13, len(ending_rows)
for r in ending_rows: eq(f'readings of {r[0]}', READ[r[0]], set(r[1].split(', ')))
assert set(READ) == {r[0] for r in ending_rows}, set(READ) ^ {r[0] for r in ending_rows}

# ---- thirty nouns: entry by rule, gender by declension
ent = []
for r in R:
    m = re.fullmatch(r'(\S+), (\S+) \((m|f|n)\)', r[0]) if len(r) == 3 else None
    if m: ent.append(m.groups())
eq('thirty nouns', len(ent), 30)
for nom, gen, g in ent:
    t = noun(nom, gen, g); assert t['sg', 'acc'], nom
    if gen.endswith('ae'): assert g == 'f' and nom.endswith('a'), nom
    elif gen.endswith('ī'): assert g == ('n' if nom.endswith('um') else 'm') and (nom.endswith(('us', 'um', 'er', 'ir')) or nom == 'ager'), nom
    else: raise AssertionError(nom)
    if gen.endswith('ī') and nom.endswith('er'): assert strip(gen) in (strip(nom) + 'i', strip(nom[:-2]) + 'ri'), nom
for e in ('puella, puellae', 'servus, servī', 'puer, puerī', 'ager, agrī', 'vir, virī', 'bellum, bellī', 'nauta, nautae', 'agricola, agricolae', 'poēta, poētae', 'collēga, collēgae', 'dea, deae', 'fīlia, fīliae', 'rosa, rosae', 'lupus, lupī', 'tēctum, tēctī'):
    has(md, e)
eq('first declension genitives', [noun(n, g, 'f')['pl', 'gen'] for n, g in (('causa', 'causae'), ('via', 'viae'))], ['causārum', 'viārum'])
eq('answers: genitive plural', [noun('annus', 'annī', 'm')['pl', 'gen'], noun('signum', 'signī', 'n')['pl', 'gen']], ['annōrum', 'signōrum'])
eq('answers: accusative plural', [noun('porta', 'portae', 'f')['pl', 'acc'], noun('equus', 'equī', 'm')['pl', 'acc'], noun('verbum', 'verbī', 'n')['pl', 'acc'], PU['pl', 'acc']], ['portās', 'equōs', 'verba', 'puerōs'])
eq('answers: rosa', [noun('rosa', 'rosae', 'f')['sg', c] for c in ('acc', 'gen', 'dat', 'abl')], ['rosam', 'rosae', 'rosae', 'rosā'])
eq('answers: lupus', [noun('lupus', 'lupī', 'm')['sg', c] for c in ('voc', 'acc', 'gen', 'dat', 'abl')], ['lupe', 'lupum', 'lupī', 'lupō', 'lupō'])
eq('answers: tectum', [noun('tēctum', 'tēctī', 'n')['sg', c] for c in ('nom', 'acc', 'gen', 'dat', 'abl')], ['tēctum', 'tēctum', 'tēctī', 'tēctō', 'tēctō'])
eq('answers: nautarum, agrī', [noun('nauta', 'nautae', 'f')['pl', 'gen'], AG['sg', 'gen']], ['nautārum', 'agrī'])

# ---- every word of every made-up sentence is in the chapter's lexicon
FORMS = set()
for nom, gen, g in ent + [('puella', 'puellae', 'f'), ('rēgīna', 'rēgīnae', 'f'), ('nauta', 'nautae', 'f'), ('servus', 'servī', 'm'), ('dominus', 'dominī', 'm'), ('fīlius', 'fīliī', 'm'), ('villa', 'villae', 'f'),
                          ('agricola', 'agricolae', 'f'), ('vir', 'virī', 'm'), ('Līvia', 'Līviae', 'f'), ('gladius', 'gladiī', 'm')]:
    FORMS |= {strip(f) for f in noun(nom, gen, g, voc='fīlī' if nom == 'fīlius' else None).values()}
FORMS |= {'fili', 'deus', 'deum', 'dei', 'deo', 'di', 'dis', 'deos', 'deorum', 'dii', 'diis', 'deis'}
SMALL = set('et cum ad non est sunt videt vident portat portant dat dant laudat laudant venit veniunt timet timent vocat vocant vulnerat vulnerant servant dedere in per'.split())
livy = strip(' '.join(text('livy').values()))
sent = []
for q in re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md):
    q = q.strip()
    if q.endswith('.') and len(q.split()) >= 3 and not re.search('[āēīōū]', q) and strip(q).rstrip('.') not in livy: sent.append(q)
for q in sent:
    for w in re.findall(r'[a-z]+', q.lower()):
        assert w in FORMS or w in SMALL, f'word not in the lexicon: {w} in {q!r}'
assert len(sent) >= 14, len(sent)
# the meaning claims about -ae and -i in the worked sentences
assert {('nom', 'pl'), ('gen', 'sg')} <= {(c, n) for (n, c), f in noun('puer', 'puerī', 'm').items() if strip(f) == 'pueri'} and ('gen', 'sg') in {(c, n) for (n, c), f in AG.items() if strip(f) == 'agri'}
assert strip(AG['sg', 'gen']) == 'agri' and PU['sg', 'gen'] == 'puerī' and AG['sg', 'gen'] == 'agrī' and 'ageri' not in strip(' '.join(AG.values()))
assert noun('factum', 'factī', 'n')['pl', 'nom'] == 'facta' and strip(noun('factum', 'factī', 'n')['sg', 'gen']) == 'facti'

# worked example: from the dictionary entry to every form
CASES = ('nom', 'acc', 'gen', 'dat', 'abl')
for nom, gen, g in (('templum', 'templī', 'n'), ('magister', 'magistrī', 'm')):
    t = noun(nom, gen, g)
    for num in ('sg', 'pl'):
        has(md, ', '.join(t[num, c] for c in CASES))
assert noun('templum', 'templī', 'n')['sg', 'nom'] == noun('templum', 'templī', 'n')['sg', 'acc'] and noun('magister', 'magistrī', 'm')['sg', 'gen'] == 'magistrī'
assert noun('magister', 'magistrī', 'm')['pl', 'acc'] == 'magistrōs'
# practice: genitive, dative, ablative plural of three nouns
has(md, 'dōnōrum, dōnīs, dōnīs', 'īnsulārum, īnsulīs, īnsulīs', 'animōrum, animīs, animīs')
eq('plural gen, dat, abl', [[noun(n, gg, g)['pl', c] for c in ('gen', 'dat', 'abl')] for n, gg, g in (('dōnum', 'dōnī', 'n'), ('īnsula', 'īnsulae', 'f'), ('animus', 'animī', 'm'))],
   [['dōnōrum', 'dōnīs', 'dōnīs'], ['īnsulārum', 'īnsulīs', 'īnsulīs'], ['animōrum', 'animīs', 'animīs']])
# the reading: case claims
assert noun('ager', 'agrī', 'm')['pl', 'abl'] == 'agrīs' and noun('gladius', 'gladiī', 'm')['pl', 'abl'] == 'gladiīs' and noun('equus', 'equī', 'm')['pl', 'dat'] == 'equīs'
assert noun('templum', 'templī', 'n')['sg', 'gen'] == 'templī' and noun('agricola', 'agricolae', 'm')['pl', 'nom'] == 'agricolae'
assert noun('lupus', 'lupī', 'm')['pl', 'acc'] == 'lupōs' and noun('agricola', 'agricolae', 'm')['pl', 'acc'] == 'agricolās' and noun('ager', 'agrī', 'm')['pl', 'acc'] == 'agrōs'
n = quotes(md, 'livy', 'aeneid', ours=[
    'agricolae et filii in agris sunt.', 'pueri equis aquam dant.', 'lupi per agros ad equos veniunt.', 'equi lupos vident et timent.',
    'pueri agricolas vocant; agricolae gladiis lupos vulnerant.', 'agricolae dis templi dona dant et filios laudant.',
    'pueri equis agricolarum aquam dant.', 'agricola gladio pueri lupum vulnerat.', 'dona in templo sunt.','dominus servo donum dat', 'pueri agri dona portant.', 'regina agricolae filio equum dat.', 'nautae cum pueris ad insulam veniunt.', 'agricola equum ad villam portat.',
    'nautae aquam ad insulam portant.', 'amicus nautae dona agricolis dat.', 'fili, ad villam venit equus.', 'agricola equum puerorum videt.', 'di insulam nautis dant.', 'dominus agri servum vocat',
    'filius reginae equum timet', 'agricola nautae equum dat et cum filio ad villam venit.', 'amici nautarum equum reginae laudant.'])
assert n >= 2, n
print(f'ok: {len(ent)} nouns, {len(ending_rows)} endings, {len(sent)} sentences, {n} Roman phrases, {wordcount(md)} words in the file')
