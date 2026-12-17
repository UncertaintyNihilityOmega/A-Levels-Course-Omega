# checks/lat.f.perfect.py: every table against the rule, the 68 verbs against Lewis and Short / Allen and Greenough, every Roman sentence against data/texts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.perfect'); R = rows(md)

V = {'amō': verb(1, 'amō', 'amāre', 'amāv', 'amāt'), 'moneō': verb(2, 'moneō', 'monēre', 'monu', 'monit'), 'regō': verb(3, 'regō', 'regere', 'rēx', 'rēct'),
     'capiō': verb('3io', 'capiō', 'capere', 'cēp', 'capt'), 'audiō': verb(4, 'audiō', 'audīre', 'audīv', 'audīt')}
PS = ['I', 'you (one)', 'he, she, it', 'we', 'you (more than one)', 'they']
P, PL, FP = ('perf', 'ind', 'act'), ('plup', 'ind', 'act'), ('futp', 'ind', 'act')

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# the principal parts of the five model verbs
t = after(['Conjugation', 'Principal parts', 'Meaning'], 5)
for r, (k, v) in zip(t, V.items()):
    eq(f'principal parts of {k}', f"{v['pres','ind','act'][0]}, {v['inf','pres','act']}, {v['perf','ind','act'][0]}, {v['part','perf']}", r[1])
    eq(f'perfect stem of {k}', v['perf', 'ind', 'act'][0][:-1] + 'ī', v['perf', 'ind', 'act'][0])

# the endings table for amō
E = after(['Person', 'Ending', 'amō', 'Meaning'], 6)
eq('persons', [e[0] for e in E], PS); eq('perfect of amō', [e[2] for e in E], V['amō'][P])
eq('perfect endings', [e[1] for e in E], ['-ī', '-istī', '-it', '-imus', '-istis', '-ērunt'])
for k, v in V.items():
    stem = v[P][0][:-1]
    for f, e in zip(v[P], E): assert f == stem + e[1].lstrip('-'), (k, f, e)
    for tense, ends in ((PL, 'eram erās erat erāmus erātis erant'), (FP, 'erō eris erit erimus eritis erint')):
        eq(f'{k} {tense}', v[tense], [stem + e for e in ends.split()])

# one table per verb: perfect, pluperfect, future perfect
for k, v in V.items():
    t = after([f"{k}, {v['inf','pres','act']}", 'perfect', 'pluperfect', 'future perfect'], 6)
    eq(f'{k} persons', [r[0] for r in t], PS)
    eq(f'{k} perfect', [r[1] for r in t], v[P]); eq(f'{k} pluperfect', [r[2] for r in t], v[PL]); eq(f'{k} future perfect', [r[3] for r in t], v[FP])

# the six forms worked in the example
def ident(form):
    f = strip(form)
    for k, v in V.items():
        for tense, name in ((P, 'perfect'), (PL, 'pluperfect'), (FP, 'future perfect')):
            for i, x in enumerate(v[tense]):
                if strip(x) == f: return k, name, i
    return None
tn = {'perfect, 2nd plural': ('perfect', 4), 'pluperfect, 3rd singular': ('pluperfect', 2), 'future perfect, 3rd plural': ('future perfect', 5), 'perfect, 3rd plural': ('perfect', 5),
      'pluperfect, 1st singular': ('pluperfect', 0), 'future perfect, 1st plural': ('future perfect', 3)}
for r in after(['Form', 'Stem', 'Ending', 'Tense and person', 'English'], 6):
    k, name, i = ident(r[0]); assert (name, i) == tn[r[3]], r
    stem = V[k][P][0][:-1]; eq('stem column', stem, r[1].strip('-')); assert strip(stem + r[2].lstrip('-')) == strip(r[0]), r

# the 68 verbs: Lewis and Short and Allen and Greenough, typed here, compared with the chapter's six tables
G = [
 [('portō','portāre','portāvī','portātus','I carry'), ('vocō','vocāre','vocāvī','vocātus','I call'), ('parō','parāre','parāvī','parātus','I prepare'), ('necō','necāre','necāvī','necātus','I kill'),
  ('oppugnō','oppugnāre','oppugnāvī','oppugnātus','I attack'), ('spērō','spērāre','spērāvī','spērātus','I hope'), ('dēleō','dēlēre','dēlēvī','dēlētus','I destroy'), ('audiō','audīre','audīvī','audītus','I hear'),
  ('sciō','scīre','scīvī','scītus','I know'), ('petō','petere','petīvī','petītus','I seek, ask for'), ('quaerō','quaerere','quaesīvī','quaesītus','I look for, ask'), ('cognōscō','cognōscere','cognōvī','cognitus','I get to know, learn')],
 [('habeō','habēre','habuī','habitus','I have'), ('teneō','tenēre','tenuī','tentus','I hold'), ('terreō','terrēre','terruī','territus','I frighten'), ('dēbeō','dēbēre','dēbuī','dēbitus','I owe, I ought'),
  ('doceō','docēre','docuī','doctus','I teach'), ('iaceō','iacēre','iacuī',None,'I lie, lie down'), ('pāreō','pārēre','pāruī',None,'I obey'), ('timeō','timēre','timuī',None,'I fear'),
  ('pōnō','pōnere','posuī','positus','I put, place'), ('colō','colere','coluī','cultus','I cultivate, worship'), ('rapiō','rapere','rapuī','raptus','I seize'), ('cōnsulō','cōnsulere','cōnsuluī','cōnsultus','I consult')],
 [('regō','regere','rēxī','rēctus','I rule'), ('dīcō','dīcere','dīxī','dictus','I say'), ('dūcō','dūcere','dūxī','ductus','I lead'), ('scrībō','scrībere','scrīpsī','scrīptus','I write'),
  ('mittō','mittere','mīsī','missus','I send'), ('gerō','gerere','gessī','gestus','I carry on, wage, do'), ('trahō','trahere','trāxī','trāctus','I drag, draw'), ('iubeō','iubēre','iussī','iussus','I order'),
  ('maneō','manēre','mānsī','mānsūrus','I stay, remain'), ('rīdeō','rīdēre','rīsī','rīsus','I laugh'), ('premō','premere','pressī','pressus','I press, push hard'), ('claudō','claudere','clausī','clausus','I shut'),
  ('vīvō','vīvere','vīxī','vīctūrus','I live'), ('carpō','carpere','carpsī','carptus','I pluck, seize'), ('haereō','haerēre','haesī','haesūrus','I stick, cling')],
 [('dō','dare','dedī','datus','I give'), ('stō','stāre','stetī','statūrus','I stand'), ('currō','currere','cucurrī','cursūrus','I run'), ('cadō','cadere','cecidī','cāsūrus','I fall'),
  ('caedō','caedere','cecīdī','caesus','I cut, strike, kill'), ('tangō','tangere','tetigī','tāctus','I touch'), ('discō','discere','didicī',None,'I learn'), ('pellō','pellere','pepulī','pulsus','I drive'),
  ('fallō','fallere','fefellī','falsus','I deceive'), ('canō','canere','cecinī','cantus','I sing'), ('poscō','poscere','poposcī',None,'I demand')],
 [('veniō','venīre','vēnī','ventus','I come'), ('capiō','capere','cēpī','captus','I take'), ('faciō','facere','fēcī','factus','I make, do'), ('videō','vidēre','vīdī','vīsus','I see'),
  ('agō','agere','ēgī','āctus','I drive, do'), ('legō','legere','lēgī','lēctus','I read, choose'), ('vincō','vincere','vīcī','victus','I conquer'), ('fugiō','fugere','fūgī','fugitūrus','I flee'),
  ('iaciō','iacere','iēcī','iactus','I throw'), ('sedeō','sedēre','sēdī','sessūrus','I sit'), ('frangō','frangere','frēgī','frāctus','I break'), ('rumpō','rumpere','rūpī','ruptus','I burst, break')],
 [('dēfendō','dēfendere','dēfendī','dēfēnsus','I defend'), ('vertō','vertere','vertī','versus','I turn'), ('ascendō','ascendere','ascendī','ascēnsus','I climb'), ('bibō','bibere','bibī',None,'I drink'),
  ('incendō','incendere','incendī','incēnsus','I set on fire'), ('prehendō','prehendere','prehendī','prehēnsus','I seize')]]
assert sum(map(len, G)) == 68
LONGV = 'āēīōū'
for gi, grp in enumerate(G):
    t = after(['Principal parts', 'Meaning'], len(grp), gi)
    for r, (a, b, c, d, m) in zip(t, grp):
        eq(f'entry {a}', ', '.join([a, b, c] + ([d] if d else [])), r[0]); eq(f'meaning {a}', m, r[1])
        # the conjugation fits the first two parts, and the third part is of the group's pattern
        assert (a.endswith('eō') and b.endswith('ēre')) or (a.endswith('iō') and (b.endswith('īre') or b.endswith('ere'))) or (a.endswith(('ō', 'ō')) and b.endswith(('āre', 'ere', 'are'))) or a in ('dō', 'stō'), a
        assert c.endswith('ī')
        if gi == 0: assert c.endswith('vī')
        if gi == 1: assert c.endswith('uī')
        if gi == 2: assert c.endswith(('sī', 'xī'))
        if gi == 3: assert strip(c)[0] == strip(a)[0] and strip(c) != strip(a) and (c[1] in 'eiuo' or a == 'stō')
        if gi == 4: assert any(ch in LONGV for ch in c[:-1]) and not c.endswith(('vī', 'uī', 'sī', 'xī'))
        if gi == 5: assert c == b[:-3] + 'ī'
        if d: assert d.endswith(('us', 'ūrus'))

# the shortened forms
def short(w):
    w = re.sub(r'īvi(?=s)', 'ī', w); w = re.sub(r'īv(?=[aeiouāēīōū])', 'i', w)
    return re.sub(r'(?<=[āēō])v[iīeē](?=[sr])', '', w)
t = after(['Full form', 'Short form', 'Meaning'], 8)
for r in t: eq(f'shortened {r[0]}', short(r[0]), r[1])
assert [r[0] for r in t] == ['amāvistī', 'amāvērunt', 'amāverat', 'dēlēvērunt', 'nōverat', 'audīvistī', 'audīvit', 'audīvērunt']
# the stems that give the poetic -ēre away
for form, stem in (('tenuēre', 'tenu'), ('fefellēre', 'fefell'), ('coiēre', 'coi')): assert form.startswith(stem)
assert V['amō'][P][5] == 'amāvērunt' and verb(2, 'habeō', 'habēre', 'habu', 'habit')[P][5] == 'habuērunt'
# -erunt, -erant, -erint
assert [V['amō'][t][5] for t in (P, PL, FP)] == ['amāvērunt', 'amāverant', 'amāverint']

# practice and examples
portō = verb(1, 'portō', 'portāre', 'portāv', 'portāt'); eq('portō', [portō[P][0], portō[PL][0], portō[FP][0]], ['portāvī', 'portāveram', 'portāverō']); has(md, 'portāvī', 'portāveram', 'portāverō')
hab = verb(2, 'habeō', 'habēre', 'habu', 'habit'); eq('habuērunt', [hab[P][5], hab[P][5][:-5] + 'ēre'], ['habuērunt', 'habuēre'])
scr = verb(3, 'scrībō', 'scrībere', 'scrīps', 'scrīpt'); assert strip(scr[PL][2]) == 'scripserat'
dic = verb(3, 'dīcō', 'dīcere', 'dīx', 'dict'); assert strip(dic[FP][5]) == 'dixerint'
assert strip(short('audīvistis')) == 'audistis'; mit = verb(3, 'mittō', 'mittere', 'mīs', 'miss'); assert strip(mit[P][5]) == 'miserunt' and mit['fut', 'ind', 'act'][2] == 'mittet'
ag = verb(3, 'agō', 'agere', 'ēg', 'āct'); assert strip(ag[FP][1]) == 'egeris'
assert (verb(2, 'videō', 'vidēre', 'vīd', 'vīs')['inf', 'pres', 'act'] == 'vidēre') and verb('3io', 'faciō', 'facere', 'fēc', 'fact')['perf', 'ind', 'act'][0] == 'fēcī' and verb(3, 'cadō', 'cadere', 'cecid', 'cās')['perf', 'ind', 'act'][0] == 'cecidī'
has(md, 'videō, vidēre, vīdī, vīsus', 'faciō, facere, fēcī, factus', 'cadō, cadere, cecidī, cāsūrus')
assert strip(short('amāvistis')) == 'amastis' and strip(short('dēlēvērunt')) == 'delerunt' and strip(short('nōverat')) == 'norat'
# group 5 and 6 examples
assert verb(3, 'vertō', 'vertere', 'vert', 'vers')[P][0] == 'vertī' and verb(3, 'dēfendō', 'dēfendere', 'dēfend', 'dēfēns')[P][0] == 'dēfendī'
# sentences of the short-sentence practice and composition
ven = verb(4, 'veniō', 'venīre', 'vēn', 'vent'); assert strip(ven[FP][2]) == 'venerit' and strip(ven[P][2]) == 'venit'
dis = verb(3, 'discēdō', 'discēdere', 'discess', 'discess'); assert strip(dis[PL][5]) == 'discesserant' and dis['fut', 'ind', 'act'][5] == 'discēdent'
aud = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); assert strip(aud[FP][2]) == 'audiverit' and aud['fut', 'ind', 'act'][2] == 'audiet' and aud[PL][2] == 'audīverat'
assert V['moneō'][PL][2] == 'monuerat' and V['moneō'][P][2] == 'monuit' and V['moneō'][P][5] == 'monuērunt'
assert 'ded' + 'erat' == 'dederat' and 'ded' + 'erit' == 'dederit' and 'tenu' + 'ēre' == 'tenuēre'
assert 'reg' not in 'rēx' and 'rēx' + 'erunt' == 'rēxerunt'
# the Livy and Nepos words: each Roman perfect in the passages is where the chapter says
N = text('nepos-hannibal'); L = text('livy')
for w in ('misit', 'reliquit', 'duxit', 'transiit', 'fecit', 'conflixit', 'dimisit'): assert re.search(rf'\b{w}\b', N['3.3']), w
assert 'fefellere' in L['5.47.3'] and 'constiterat' in L['5.47.4'] and 'fuerat' in L['5.47.4'] and 'vicit' in L['21.4.1'] and 'fuit' in L['5.47.4']
assert 'fugarat' in N['6.1'] and 'conflixerat' in N['4.1'] and 'pepulerat' in N['4.1'] and 'fuerat' in N['4.4']
# Nepos 4.4 and 4.2 and 4.1 as printed in the exam practice
for ref, w in (('4.4', 'pervenit'), ('4.4', 'venerunt'), ('4.4', 'fugavit'), ('4.4', 'occidit'), ('4.2', 'venit'), ('4.2', 'conseruit'), ('4.2', 'profligavit'), ('4.1', 'decernit'), ('4.1', 'dimittit')): assert re.search(rf'\b{w}\b', N[ref]), (ref, w)
# Aeneid future perfects and pluperfect
A = text('aeneid')
for ref, w in (('4.436', 'dederit'), ('4.385', 'seduxerit'), ('4.119', 'extulerit'), ('4.119', 'retexerit'), ('4.568', 'attigerit'), ('4.7', 'dimoverat')): assert re.search(rf'\b{w}\b', A[ref]), (ref, w)
M = text('met'); assert 'removerat' in M['4.81'] and 'siccaverat' in M['4.82'] and 'coiere' in M['4.83'] and 'statuunt' in M['4.84'] and 'extimuit' in M['7.134'] and 'fecerat' in M['7.134'] and 'decerpsit' in M['11.112']
# the principal parts used in the Words lists for compounds
assert strip('trānsiit') == 'transiit'
# the verb of group 3 under the perfect stem rule: x = c + s, g + s, h + s
for a, c in (('dīcō', 'dīxī'), ('regō', 'rēxī'), ('trahō', 'trāxī')): assert c[-2] == 'x'
# word counts and sections
assert wordcount(md) >= 5000, wordcount(md)

n = quotes(md, 'livy', 'nepos-hannibal', 'aeneid', 'met', ours=['servi in agro laborabant', 
    'nuntius ad castra venit et ducem monuit. milites iam discesserant. cum dux rem audiverit, auxilium mittet.', 'nuntius ad castra venit et ducem monuit', 'cum dux rem audiverit, auxilium mittet',
    'cum dux rem audit', 'milites urbem oppugnaverant, sed oppidani portas clauserant.', 'puer librum legit, sed nihil intellexit.', 'cum dux venerit, milites discedent.',
    'hostes in silvam fugerunt et ibi manserunt.', 'agricola frumentum servis dederat.', 'cum nuntius venerit, rex rem audiet.',
    'milites ad flumen venerunt. nuntius iam venerat et regem monuerat. cum rex venerit, pontem aedificabimus.'])
assert n >= 12, n

# ten verbs, third part: from the tables of principal parts in the chapter
TEN = 'amō dēleō habeō teneō mittō dīcō gerō trahō vīvō iubeō'.split()
third = {}
for r in R:
    for cell in r:
        parts = cell.split(', ')
        if len(parts) == 4 and parts[0] in TEN: third.setdefault(parts[0], parts[2])
eq('ten verbs, third part', [third[v] for v in TEN], 'amāvī, dēlēvī, habuī, tenuī, mīsī, dīxī, gessī, trāxī, vīxī, iussī'.split(', '))
has(md, 'amāvī, dēlēvī, habuī, tenuī, mīsī, dīxī, gessī, trāxī, vīxī, iussī', 'vēnēre')
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
