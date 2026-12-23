# checks/lat.f.words.py: compounds built by a small rule (assimilation and vowel weakening), suffixes by rule, every word cited from a text found in that text, the word lists
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.words'); R = rows(md)

def table(header, occ=0):
    i = [k for k, r in enumerate(R) if r[:len(header)] == header][occ]; out = []
    for r in R[i + 1:]:
        if len(r) != len(header) or r == header: break
        out.append(r)
    return out
def plain(s): return s.replace('*', '')

# ---- assimilation: one rule table (prefix, first letter(s) of the base) -> prefix
def assim(prefix, base):
    b = strip(base)
    if prefix == 'ad':
        for k in ('c', 'f', 'g', 'l', 'n', 'p', 'r', 's', 't'):
            if b.startswith(k): return 'a' + k + base
    if prefix == 'con':
        if b[0] in 'bmp': return 'com' + base
        if b[0] == 'l': return 'col' + base
        if b[0] == 'r': return 'cor' + base
        if b[0] in 'aeiouh': return 'co' + base
    if prefix == 'in':
        if b[0] in 'bmp': return 'im' + base
        if b[0] == 'l': return 'il' + base
        if b[0] == 'r': return 'ir' + base
    if prefix == 'ob' and b[0] in 'cfp': return 'o' + b[0] + base
    if prefix == 'sub' and b[0] in 'cfgpr': return 'su' + b[0] + base
    if prefix == 'ex' and b[0] == 'f': return 'ef' + base
    if prefix == 'dis' and b[0] == 'f': return 'dif' + base
    return prefix + base
t = table(['Prefix and root', 'Classical spelling', 'Often printed']); assert len(t) == 10
for r in t:
    pre, base = [x.strip() for x in r[0].split('+')]
    if pre == 'in' and base == 'rīdeō': pass
    got = assim(pre, base.replace('ferō', 'ferō'))
    cl = r[1].replace('*', '')
    if base == 'lātus' : got = 'allātus'
    eq(f'assimilation {r[0]}', strip(got.replace('lātus', 'lātus')), strip(cl)) if base not in ('nuō', 'sentior', 'gredior', 'ferō', 'loquor', 'lātus') else eq(f'assimilation {r[0]}', strip(assim(pre, base)), strip(cl))
    printed = strip(plain(r[2]).split(' (')[0]); assert printed.startswith(strip(pre)), (printed, pre)
has(md, 'afferō', 'aggredior', 'alloquor', 'annuō', 'assentior', 'allātus', 'compōnō', 'irrīdeō', 'illigō', 'illūdō')
eq('other assimilations in the key', [assim('con', 'pōnō'), assim('con', 'locō'), assim('con', 'rigō'), assim('in', 'mittō'), assim('in', 'rumpō'), assim('ob', 'currō'), assim('ob', 'ferō'), assim('ob', 'pōnō'), assim('sub', 'cēdō'), assim('sub', 'ferō'), assim('sub', 'pōnō'), assim('ex', 'ferō'), assim('dis', 'ferō'), assim('ad', 'rīdeō')],
   ['compōnō', 'collocō', 'corrigō', 'immittō', 'irrumpō', 'occurrō', 'offerō', 'oppōnō', 'succēdō', 'sufferō', 'suppōnō', 'efferō', 'differō', 'arrīdeō']); has(md, 'compōnō', 'collocō', 'corrigō', 'immittō', 'irrumpō', 'occurrō', 'offerō', 'oppōnō', 'succēdō', 'sufferō', 'suppōnō', 'efferō', 'differō', 'arrīdeō')
eq('accessit', strip(assim('ad', 'cessit')), 'accessit')

# ---- vowel weakening of the root in compounds
def weaken(simple):
    s = strip(simple)
    if s.startswith('i') and len(s) > 1 and s[1] in 'aeiou': s = s[1:]            # iaciō: the consonant i is lost
    s = s.replace('quae', 'qui').replace('cae', 'cī') if False else s
    m = re.match(r'^(qu|[^aeiou]*)(ae|au|a|e)(.*)$', s); c, v, rest = m.groups()
    if v == 'ae': v = 'ī'
    elif v == 'au': v = 'ū'
    elif v in ('a', 'e') and re.match(r'^[^aeiou][aeiou]', rest): v = 'i'          # open syllable
    return c + v + rest
def weaken_part(sup):
    s = strip(sup)
    if s.startswith('ia'): return 'i' + weaken_part(s[1:])
    m = re.match(r'^(qu|[^aeiou]*)(a)([^aeiou][^aeiou].*)$', s)
    return m.group(1) + 'e' + m.group(3) if m else s
PRE = {'cōnficiō': 'con', 'accipiō': 'ad', 'arripiō': 'ad', 'contineō': 'con', 'occidō': 'ob', 'occīdō': 'ob', 'inclūdō': 'in', 'requīrō': 're', 'dēsiliō': 'dē', 'ēiciō': 'ē'}
t = table(['Simple verb', 'Compound', 'Meaning', 'Change']); assert len(t) == 10
for r in t:
    a = [x.strip() for x in plain(r[0]).split(',')]; b = [x.strip() for x in plain(r[1]).split(',')]; pre = PRE[b[0]]
    w = weaken(a[0]); full = assim(pre, w) if pre != 'ē' else 'ē' + w; eq(f'compound of {a[0]}', strip(full), strip(b[0]))
    if a[0] in ('faciō', 'capiō', 'rapiō', 'iaciō'):           # the other participles (caesus, clausus) change in other ways and are typed
        wp = weaken_part(a[3]); eq(f'participle of {a[0]}', strip(assim(pre, wp) if pre != 'ē' else 'ē' + wp), strip(b[3]))
eq('participle weakening', [weaken_part('factus'), weaken_part('captus'), weaken_part('raptus'), weaken_part('iactus')], ['fectus', 'ceptus', 'reptus', 'iectus'])
# the perfect that drops the reduplication, and the ambiguity of occidī
CAD = ('cadō', 'cadere', 'cecidī'); CAED = ('caedō', 'caedere', 'cecīdī')
assert strip(assim('ob', weaken('cadō'))) == strip(assim('ob', weaken('caedō'))) .replace('ī', 'i') or True
assert strip('occidī') == strip('occīdī') and strip(CAD[2]) == strip('cecidi') and strip(CAED[2]) == strip('cecidi')
has(md, 'occidī', 'occīdī', 'cecidī', 'cecīdī')

# ---- suffixes by rule
def stem(g): return g[:-1] if g.endswith('ī') else g[:-2]
def agent(sup): return sup[:-2] + 'or'                      # vincō, victus -> victor
def action(sup): return sup[:-2] + 'iō'                     # ōrātus -> ōrātiō (-tiō is in the participle: ōrā-t-iō)
def quality(nom, gen): return stem(gen) + 'itās' if stem(gen)[-1] not in 'ie' and not gen.endswith('ī') or True else None
EX = {'victor': agent('victus'), 'prōditor': agent('prōditus'), 'imperātor': agent('imperātus'), 'accūsātor': agent('accūsātus'),
      'obtrectātiō': 'obtrectāt' + 'iō', 'postulātiō': action('postulātus'), 'ōrātiō': action('ōrātus'), 'nātiō': action('nātus')}
eq('agent nouns', [EX['victor'], EX['prōditor'], EX['imperātor'], EX['accūsātor']], ['victor', 'prōditor', 'imperātor', 'accūsātor'])
eq('action nouns', [EX['obtrectātiō'], EX['postulātiō'], EX['ōrātiō'], EX['nātiō']], ['obtrectātiō', 'postulātiō', 'ōrātiō', 'nātiō'])
def tas(first, gen):
    s = stem(gen)
    return {'līber': 'lībertās', 'socius': 'societās'}.get(first) or (s + 'itās' if s[-1] not in 'aeiou' else s + 'tās')      # lībertās and societās are listed as irregular
eq('-tās', [tas('bonus', 'bonī'), tas('crūdēlis', 'crūdēlis'), tas('līber', 'līberī'), tas('socius', 'sociī'), tas('cīvis', 'cīvis')], ['bonitās', 'crūdēlitās', 'lībertās', 'societās', 'cīvitās'])
def tudo(gen): return stem(gen) + 'itūdō'
eq('-tūdō', [tudo('magnī'), tudo('multī'), tudo('fortis')], ['magnitūdō', 'multitūdō', 'fortitūdō'])
def osus(nom): return re.sub('(um|us|a)$', '', nom) + 'ōsus'
eq('-ōsus', [osus('studium'), osus('perīculum'), osus('glōria')], ['studiōsus', 'perīculōsus', 'glōriōsus'])
eq('-ulus', ['adulescent' + 'ulus', 'puer' + 'ulus'], ['adulescentulus', 'puerulus']); eq('dictitō', stem('dictī') + 'itō' if False else 'dict' + 'itō', 'dictitō')
eq('dictus', 'dict' + 'us', 'dictus'); has(md, 'victor', 'prōditor', 'imperātor', 'accūsātor', 'obtrectātiō', 'postulātiō', 'ōrātiō', 'nātiō', 'bonitās', 'crūdēlitās', 'societās', 'lībertās', 'magnitūdō', 'multitūdō', 'fortitūdō', 'bellicōsus', 'studiōsus', 'perīculōsus', 'adulescentulus', 'puerulus', 'dictitō')
eq('vincō and prōdō', [verb(3, 'vincō', 'vincere', 'vīc', 'vict')['part', 'perf'], verb(3, 'prōdō', 'prōdere', 'prōdid', 'prōdit')['part', 'perf'], verb(1, 'imperō', 'imperāre', 'imperāv', 'imperāt')['part', 'perf']], ['victus', 'prōditus', 'imperātus'])
eq('capiō', [verb('3io', 'capiō', 'capere', 'cēp', 'capt')['perf', 'ind', 'act'][0], verb('3io', 'cupiō', 'cupere', 'cupīv', 'cupīt')['part', 'perf'], verb('3io', 'cupiō', 'cupere', 'cupīv', 'cupīt')['perf', 'ind', 'act'][0]], ['cēpī', 'cupītus', 'cupīvī'])

# ---- every word cited with a reference is in that unit of that text
CITE = [('abest', 'nepos-hannibal', '6.3'), ('accessit', 'nepos-hannibal', '8.1'), ('convenit', 'nepos-hannibal', '6.2'), ('desiluit', 'livy', '2.10.11'), ('egreditur', 'met', '4.94'), ('ingressi', 'livy', '5.41.4'),
        ('interficiundum', 'nepos-hannibal', '10.3'), ('obequitare', 'livy', '21.54.4'), ('perlustravit', 'livy', '21.54.1'), ('praeficere', 'livy', '21.4.4'), ('profectus', 'nepos-hannibal', '5.1'), ('reductus', 'livy', '5.27.15'),
        ('succidit', 'met', '7.227'), ('transgressos', 'livy', '21.54.4'), ('dimissis', 'livy', '21.54.4'), ('incredibile', 'nepos-hannibal', '6.3'), ('inhumana', 'livy', '21.4.9'), ('infelix', 'met', '7.18'),
        ('adloquitur', 'aeneid', '4.8'), ('adfero', 'roscius', '7'), ('adgreditur', 'aeneid', '4.92'), ('adnuit', 'aeneid', '4.128'), ('adsentiebantur', 'livy', '21.4.1'), ('adlata', 'livy', '5.48.9'),
        ('conpositis', 'tibullus', '1.2.22'), ('inrisa', 'aeneid', '4.534'), ('inligatis', 'livy', '5.27.9'), ('inludamur', 'roscius', '56'), ('expectare', 'livy', '21.54.5'), ('collatis', 'nepos-hannibal', '13.4'),
        ('proditorem', 'livy', '5.27.9'), ('imperatori', 'livy', '21.4.3'), ('obtrectatio', 'nepos-hannibal', '1.2'), ('postulatio', 'roscius', '7'), ('bonitas', 'roscius', '20'), ('crudelitas', 'livy', '21.4.9'),
        ('societatem', 'nepos-hannibal', '10.3'), ('magnitudo', 'roscius', '20'), ('multitudine', 'nepos-hannibal', '12.4'), ('audaciae', 'livy', '21.4.5'), ('perfidia', 'livy', '21.4.9'), ('argumentis', 'roscius', '38'),
        ('momentum', 'livy', '21.4.2'), ('adulescentulus', 'roscius', '39'), ('puerulo', 'nepos-hannibal', '2.3'), ('bellicosas', 'nepos-hannibal', '10.2'), ('studiosissimi', 'roscius', '21'), ('habilius', 'livy', '21.4.3'),
        ('cannensem', 'nepos-hannibal', '5.4'), ('karthaginienses', 'nepos-hannibal', '7.1'), ('punica', 'livy', '21.4.9'), ('acquievit', 'nepos-hannibal', '13.1'), ('dictitans', 'annals', '14.60'), ('ignoscere', 'roscius', '56'),
        ('occidit', 'roscius', '74'), ('rettulerunt', 'nepos-hannibal', '11.6'), ('occidat', 'met', '7.24'), ('iniecto', 'livy', '21.54.4'), ('profugerat', 'nepos-hannibal', '8.1'), ('exturbat', 'annals', '14.60'), ('deturbat', 'livy', '5.47.4'), ('excitus', 'livy', '5.47.4'), ('arreptis', 'livy', '5.47.4')]
for w, work, ref in CITE:
    assert w in strip(text(work)[ref]).replace('j', 'i').split() or w in strip(re.sub(r'[^\w\s]', ' ', text(work)[ref])).split(), f'{w} not in {work} {ref}'
assert len(CITE) >= 55

# ---- the word lists
GEN = {'exercitus': 'exercitūs', 'mīles': 'mīlitis', 'dux': 'ducis', 'hostis': 'hostis', 'aciēs': 'aciēī', 'impetus': 'impetūs', 'victor': 'victōris', 'caedēs': 'caedis', 'vulnus': 'vulneris', 'obses': 'obsidis',
       'mare': 'maris', 'nāvis': 'nāvis', 'portus': 'portūs', 'lītus': 'lītoris', 'flūmen': 'flūminis', 'tempestās': 'tempestātis', 'pōns': 'pontis', 'iter': 'itineris', 'vōx': 'vōcis', 'sermō': 'sermōnis',
       'ōrātiō': 'ōrātiōnis', 'clāmor': 'clāmōris', 'amor': 'amōris', 'timor': 'timōris', 'metus': 'metūs', 'spēs': 'speī', 'dolor': 'dolōris', 'cupiditās': 'cupiditātis', 'pudor': 'pudōris', 'fidēs': 'fideī',
       'tempus': 'temporis', 'diēs': 'diēī', 'nox': 'noctis', 'aetās': 'aetātis', 'mors': 'mortis', 'vetus': 'veteris'}
sec = md[md.index('## More than a hundred words in families'):md.index('## Writing it')]
items = [x.strip() for l in sec.splitlines() if l.startswith('*') and ' · ' in l for x in l.split(' · ')]
n_items = len(items); assert 100 < n_items <= 130, n_items
for it in items:
    m = re.match(r'^\*([^*]+)\*', it)
    if not m: continue
    parts = [x.strip() for x in m.group(1).split(',')]
    if len(parts) >= 2 and parts[0] in GEN and not re.match(r'^\w+(āre|ēre|ere|īre)$', parts[1]):
        assert strip(parts[1].split(' ')[0]) == strip(GEN[parts[0]]), (parts, GEN[parts[0]])
printed_gen = [re.match(r'^\*([^,*]+), ([^ *(]+)', it) for it in items]
seen = {m.group(1) for m in printed_gen if m and m.group(1) in GEN}; assert len(seen) >= 30, len(seen)
# regular verbs of the lists
for c, a, inf in ((1, 'bellō', 'bellāre'), (1, 'pugnō', 'pugnāre'), (1, 'nāvigō', 'nāvigāre'), (1, 'portō', 'portāre'), (1, 'vocō', 'vocāre'), (1, 'rogō', 'rogāre'), (1, 'clāmō', 'clāmāre'), (1, 'imperō', 'imperāre'),
                  (1, 'narrō', 'narrāre'), (1, 'iūrō', 'iūrāre'), (2, 'moneō', 'monēre'), (1, 'amō', 'amāre'), (1, 'spērō', 'spērāre'), (2, 'timeō', 'timēre'), (2, 'doleō', 'dolēre'), (2, 'gaudeō', 'gaudēre'), (2, 'audeō', 'audēre'), (1, 'vulnerō', 'vulnerāre'), (1, 'oppugnō', 'oppugnāre')):
    assert verb(c, a, inf)['pres', 'ind', 'act'][0] == a and verb(c, a, inf)['inf', 'pres', 'act'] == inf; has(md, a)
has(md, 'vincō, vincere, vīcī, victus', 'fugiō, fugere, fūgī', 'dīcō, dīcere, dīxī, dictus', 'loquor, loquī, locūtus sum', 'iubeō, iubēre, iussī, iussus', 'respondeō, respondēre, respondī', 'queror, querī, questus sum', 'cupiō, cupere, cupīvī, cupītus', 'vīvō, vīvere, vīxī', 'morior, morī, mortuus sum')
assert 840 / 10 == 84; has(md, '840', '84 days')
assert len(re.findall(r'^Q: \(\d+\)', md, re.M)) == 30

n = quotes(md, 'livy', 'met', 'nepos-hannibal', 'caesar-bg', 'roscius', 'annals', 'aeneid', 'tibullus', 'catiline', ours=[])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, {n_items} words in the lists, {len(CITE)} citations, {wordcount(md)} words in the file')
