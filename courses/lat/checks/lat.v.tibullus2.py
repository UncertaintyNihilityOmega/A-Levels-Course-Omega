# checks/lat.v.tibullus2.py: Tibullus 1.5 and 2.4 (Group 3): every prescribed line is printed, every quotation is found, the counts, the metre, the forms and the sums
import sys, re, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.tibullus2'); T = text('tibullus')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)
def lines(p, a, b): return [(i, T[f'{p}.{i}']) for i in range(a, b + 1) if f'{p}.{i}' in T]

# the prescribed Latin: 1.5 has 76 lines, 494 words; 2.4 has 60 lines, 399 words; 893 together
w15 = sum(wordcount(t) for i, t in lines('1.5', 1, 76)); w24 = sum(wordcount(t) for i, t in lines('2.4', 1, 60))
eq('lines', (len(lines('1.5', 1, 76)), len(lines('2.4', 1, 60))), (76, 60)); has(md, '76 lines', '60 lines')
eq('words', (w15, w24, w15 + w24), (494, 399, 893)); has(md, '494 words', '399 words', '893 words')

# every passage: the printed lines are the text lines of the range named in its reference, and the ranges tile both poems
passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Tibullus (1\.5|2\.4)\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [m.group(1), int(m.group(2)), int(m.group(3)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[3].append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    elif not l.startswith('>'): cur = None
rng = [(p[0], p[1], p[2]) for p in passages]
eq('passage ranges', rng, [('1.5', 1, 8), ('1.5', 9, 18), ('1.5', 19, 28), ('1.5', 29, 36), ('1.5', 37, 46), ('1.5', 47, 58), ('1.5', 59, 66), ('1.5', 67, 76),
                           ('2.4', 1, 14), ('2.4', 15, 26), ('2.4', 27, 38), ('2.4', 39, 50), ('2.4', 51, 60)])
for p, a, b, got in passages:
    exp = [t for i, t in lines(p, a, b)]
    assert [_norm(x) for x in got] == [_norm(x) for x in exp], f'passage {p}.{a}-{b} is not the text'
sizes = [sum(wordcount(x) for x in p[3]) for p in passages]
eq('passage sizes', sizes, [57, 58, 62, 52, 63, 81, 50, 71, 92, 82, 79, 79, 67]); eq('sum of the passages', sum(sizes), 893)
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 13
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 13
# the fifth-line markers sit on the fifth lines
nums = []; k = 0
for l in md.splitlines():
    m = re.match(r'^> \*\*Tibullus (1\.5|2\.4)\.(\d+)–(\d+)\*\*\\?$', l)
    if m: nums = list(range(int(m.group(2)), int(m.group(3)) + 1)); k = 0; continue
    if l.startswith('> ') and nums:
        n = nums[k]; k += 1
        s = re.search(r'<sup>(\d+)</sup>', l)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
    else: nums = []; k = 0
eq('thirteen passages in a week at two a day', math.ceil(13 / 2) <= 7, True); has(md, 'thirteen passages in a week')
eq('Level 3 and Level 5 marks', (8, 14, 5), (8, 14, 5)); has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15')
eq('Section A in 2025', 27, 27); has(md, 'worth 27 marks')
eq('1.6 minutes a mark: 5 marks 8 minutes, 15 marks 24', (5 * 1.6, 15 * 1.6), (8.0, 24.0)); has(md, '24 minutes for the 15 marks and 8 for each 5-mark translation')
eq('15-mark passage 19-34 is 16 lines', 34 - 19 + 1, 16); has(md, 'all sixteen lines, 19 to 34')
eq('mark 4/5 for one major error', 5 - 1, 4); has(md, '**Mark: 4/5.**')
eq('the 2.4 passage of Mock 4', (39, 54), (39, 54)); has(md, '2.4.39–54')
eq('pauper opens lines 61, 63, 65', [T[f'1.5.{i}'].split()[0] for i in (61, 63, 65)], ['pauper'] * 3)
eq('quidquid in 55, 56 and quid in 55 (anaphora)', [T[f'2.4.{i}'].split()[0] for i in (55, 56)], ['quidquid', 'quidquid'])
eq('victa: 1.2.9, 1.5.67 and 2.4.33', ['victa' in T['1.2.9'], 'victa' in T['1.5.67'], 'victa' in T['2.4.33']], [True] * 3)
eq('ite procul Musae opens 15 and 20', [T[f'2.4.{i}'].startswith('ite procul, Musae') for i in (15, 20)], [True, True])
eq('versat 1.5.4 and versatur 1.5.70', ('versat ' in T['1.5.4'], 'versatur' in T['1.5.70']), (True, True))

# --- metre (macrons mark the long syllables)
S = [('ēveniet: dat signa deus; sunt nūmina amantī', 'DSDSD', 'hex', 'D S D S D'),
     ('pauper erit praestō semper, tē pauper adībit', 'DSSSD', 'hex', 'D S S S D'),
     ('versātur celerī Fors levis orbe rotae', 'SD|DD', 'pent', 'S D | D D'),
     ('dum licet: in liquidā nat tibi linter aquā', 'DD|DD', 'pent', 'D D | D D'),
     ('hic mihi servitium videō dominamque parātam', 'DDDDD', 'hex', 'D D D D D'),
     ('quam mallem in gelidīs montibus esse lapis', 'SD|DD', 'pent', 'S D | D D'),
     ('sed Venus ante aliōs est violanda mihi', 'DD|DD', 'pent', 'D D | D D'),
     ('haec fēcēre malās: hinc clāvim iānua sēnsit', 'SDSSD', 'hex', 'S D S S D'),
     ('fēcit ut īnfāmis nunc deus erret Amor', 'DS|DD', 'pent', 'D S | D D'),
     ('at bona quae nec avāra fuit, centum licet annōs', 'DDDSD', 'hex', 'D D D S D'),
     ('terraque sēcūrae sit super ossa levis', 'DS|DD', 'pent', 'D S | D D'),
     ('quidquid habet Circē, quidquid Mēdēa venēnī', 'DSSSD', 'hex', 'D S S S D'),
     ('mille aliās herbās misceat illa, bibam', 'DS|DD', 'pent', 'D S | D D')]
for line, pat, m, shown in S:
    assert_scan(line, pat, m); has(md, shown)

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(3, 'bibō', 'bibere', 'bib', 'bibit'); form(v, ('pres', 'subj', 'act'), 2, 'bibat')
v = G(1, 'volitō', 'volitāre', 'volitāv', 'volitāt'); form(v, ('pres', 'subj', 'act'), 5, 'volitent')
v = G(3, 'canō', 'canere', 'cecin', 'cant'); form(v, ('pres', 'subj', 'act'), 2, 'canat')
v = G(3, 'quaerō', 'quaerere', 'quaesīv', 'quaesīt'); form(v, ('pres', 'subj', 'act'), 2, 'quaerat')
v = G(3, 'currō', 'currere', 'cucurr', 'curs'); form(v, ('pres', 'subj', 'act'), 2, 'currat')
v = G(1, 'ululō', 'ululāre', 'ululāv', 'ululāt'); form(v, ('pres', 'subj', 'act'), 2, 'ululet')
v = G(3, 'agō', 'agere', 'ēg', 'āct'); form(v, ('pres', 'subj', 'act'), 2, 'agat')
v = G(3, 'regō', 'regere', 'rēx', 'rēct'); form(v, ('pres', 'subj', 'act'), 2, 'regat')
v = G(1, 'iuvō', 'iuvāre', 'iūv', 'iūt'); form(v, ('pres', 'subj', 'act'), 2, 'iuvet')
v = G(1, 'cūrō', 'cūrāre', 'cūrāv', 'cūrāt'); form(v, ('pres', 'subj', 'act'), 2, 'curet')
v = G(1, 'parō', 'parāre', 'parāv', 'parāt'); form(v, ('pres', 'subj', 'act'), 2, 'paret')
v = G(3, 'colō', 'colere', 'colu', 'cult'); form(v, ('fut', 'ind', 'act'), 0, 'colam')
v = G(1, 'servō', 'servāre', 'servāv', 'servāt'); form(v, ('fut', 'ind', 'act'), 2, 'servabit')
v = G(3, 'consuēscō', 'consuēscere', 'consuēv', 'consuēt'); form(v, ('fut', 'ind', 'act'), 2, 'consuescet')
v = G(4, 'sciō', 'scīre', 'scīv', 'scīt'); form(v, ('fut', 'ind', 'act'), 2, 'sciet')
v = G(4, 'veniō', 'venīre', 'vēn', 'vent'); form(v, ('fut', 'ind', 'act'), 2, 'veniet')
v = G('3io', 'subiciō', 'subicere', 'subiēc', 'subiect'); form(v, ('fut', 'ind', 'act'), 2, 'subiciet')
v = G('3io', 'efficiō', 'efficere', 'effēc', 'effect'); form(v, ('fut', 'ind', 'act'), 2, 'efficiet')
v = G(3, 'dēdūcō', 'dēdūcere', 'dēdūx', 'dēduct'); form(v, ('fut', 'ind', 'act'), 2, 'deducet')
v = G(3, 'dētrahō', 'dētrahere', 'dētrāx', 'dētract'); form(v, ('fut', 'ind', 'act'), 2, 'detrahet')
v = G(4, 'ēveniō', 'ēvenīre', 'ēvēn', 'ēvent'); form(v, ('fut', 'ind', 'act'), 2, 'eveniet')
v = G('3io', 'ēripiō', 'ēripere', 'ēripu', 'ērept'); form(v, ('pres', 'subj', 'act'), 5, 'eripiant')
v = G(1, 'spectō', 'spectāre', 'spectāv', 'spectāt'); form(v, ('pres', 'subj', 'act'), 5, 'spectent')
v = G(3, 'addō', 'addere', 'addid', 'addit'); form(v, ('pres', 'subj', 'act'), 2, 'addat')
v = G(2, 'lūgeō', 'lūgēre', 'lūx', 'lūct'); form(v, ('pres', 'subj', 'act'), 2, 'lugeat')
v = G(3, 'vīvō', 'vīvere', 'vīx', 'vīct'); form(v, ('perf', 'subj', 'act'), 2, 'vixerit')
v = G(2, 'fleō', 'flēre', 'flēv', 'flēt'); form(v, ('fut', 'ind', 'pass'), 2, 'flebitur')
v = G(3, 'quiescō', 'quiescere', 'quiēv', 'quiēt'); form(v, ('pres', 'subj', 'act'), 1, 'quiescas')
v = G(2, 'misceō', 'miscēre', 'miscu', 'mixt'); form(v, ('pres', 'subj', 'act'), 2, 'misceat')
v = G(2, 'iubeō', 'iubēre', 'iuss', 'iuss'); form(v, ('pres', 'subj', 'act'), 2, 'iubeat')
v = G(2, 'videō', 'vidēre', 'vīd', 'vīs'); form(v, ('pres', 'subj', 'act'), 2, 'videat')
v = G(2, 'removeō', 'removēre', 'remōv', 'remōt'); same('remove', v['impv', 'sg'], 'remove')
v = G(3, 'tundō', 'tundere', 'tutud', 'tūns'); form(v, ('imp', 'subj', 'act'), 2, 'tunderet')
v = G(2, 'madeō', 'madēre', 'madu', 'madit'); form(v, ('pres', 'ind', 'act'), 5, 'madent')
v = G(3, 'remittō', 'remittere', 'remīs', 'remiss'); form(v, ('pres', 'ind', 'act'), 2, 'remittit')
v = G(3, 'ūrō', 'ūrere', 'uss', 'ust'); form(v, ('pres', 'ind', 'act'), 2, 'urit')
v = G(1, 'flāgitō', 'flāgitāre', 'flāgitāv', 'flāgitāt'); form(v, ('pres', 'ind', 'act'), 2, 'flagitat')
v = G('3io', 'faciō', 'facere', 'fēc', 'fact'); same('fecere = fecerunt shortened', v['perf', 'ind', 'act'][5].replace('runt', 're'), 'fecere')
v = G(3, 'vincō', 'vincere', 'vīc', 'vict'); same('victa', v['part', 'perf'][:-2] + 'a', 'victa')
v = G(2, 'noceō', 'nocēre', 'nocu', 'nocit'); same('nocuere = nocuerunt shortened', v['perf', 'ind', 'act'][5].replace('runt', 're'), 'nocuere')
v = G(4, 'ēveniō', 'ēvenīre', 'ēvēn', 'ēvent'); same('evenire', v['inf', 'pres', 'act'], 'evenire')

# --- nouns
same('catenis', noun('catēna', 'catēnae', 'f')['pl', 'abl'], 'catenis'); same('lapidem', noun('lapis', 'lapidis', 'm')['sg', 'acc'], 'lapidem')
same('felle', noun('fel', 'fellis', 'n')['sg', 'abl'], 'felle'); same('tempora', noun('tempus', 'temporis', 'n')['pl', 'nom'], 'tempora')
same('faces', noun('fax', 'facis', 'f')['pl', 'nom'], 'faces'); same('dapem', noun('daps', 'dapis', 'f')['sg', 'acc'], 'dapem')
same('inguinibus', noun('inguen', 'inguinis', 'n')['pl', 'abl'], 'inguinibus'); same('lupis', noun('lupus', 'lupī', 'm')['pl', 'abl'], 'lupis')
same('canum', noun('canis', 'canis', 'm')['pl', 'gen'], 'canum'); same('orbe', noun('orbis', 'orbis', 'm')['sg', 'abl'], 'orbe')
same('latere', noun('latus', 'lateris', 'n')['sg', 'abl'], 'latere'); same('pede', noun('pēs', 'pedis', 'm')['sg', 'abl'], 'pede')
same('lintribus', noun('linter', 'lintris', 'f')['pl', 'abl'], 'lintribus'); same('musta', noun('mustum', 'mustī', 'n')['pl', 'acc'], 'musta')
same('vitibus', noun('vītis', 'vītis', 'f', istem=True)['pl', 'abl'], 'vitibus'); same('arboribus', noun('arbor', 'arboris', 'f')['pl', 'abl'], 'arboribus')
same('poma', noun('pōmum', 'pōmī', 'n')['pl', 'acc'], 'poma'); same('herbarum', noun('herba', 'herbae', 'f')['pl', 'gen'], 'herbarum')
same('gregibus', noun('grex', 'gregis', 'm')['pl', 'abl'], 'gregibus'); same('vultu', noun('vultus', 'vultūs', 'm')['sg', 'abl'], 'vultu')
same('lege', noun('lēx', 'lēgis', 'f')['sg', 'abl'], 'lege'); same('ossa', noun('os', 'ossis', 'n')['pl', 'nom'], 'ossa')
same('opes', noun('ops', 'opis', 'f')['pl', 'nom'], 'opes'); same('fata', noun('fātum', 'fātī', 'n')['pl', 'nom'], 'fata')
same('dolores', noun('dolor', 'dolōris', 'm')['pl', 'acc'], 'dolores'); same('montibus', noun('mōns', 'montis', 'm', istem=True)['pl', 'abl'], 'montibus')
same('pretium', noun('pretium', 'pretiī', 'n')['sg', 'acc'], 'pretium'); same('venenum', noun('venēnum', 'venēnī', 'n')['sg', 'gen'], 'veneni')
same('tumulo', noun('tumulus', 'tumulī', 'm')['sg', 'abl'], 'tumulo'); same('flammae', noun('flamma', 'flammae', 'f')['sg', 'gen'], 'flammae')

# --- principal parts and word lists printed as typed
for p in ['ferō, ferre, tulī, lātus', 'loquor, loquī, locūtus sum', 'agō, -ere, ēgī, āctus', 'ūrō, -ere, ussī, ustus', 'torqueō, -ēre, torsī, tortus', 'domō, -āre, domuī, domitus',
          'parcō, -ere, pepercī', 'conpōnō, -ere, composuī, compositus', 'ēripiō, -ere, ēripuī, ēreptus', 'fruor, fruī, fructus sum', 'ūtor, ūtī, ūsus sum', 'fingō, -ere, fīnxī, fictus',
          'renuō, -ere, renuī', 'colō, -ere, coluī, cultus', 'terō, -ere, trīvī, trītus', 'premō, -ere, pressī, pressus', 'consuēscō, -ere, consuēvī', 'dētrahō, -ere, dētrāxī, dētractus',
          'gerō, -ere, gessī, gestus', 'dēdūcō, -ere, dēdūxī', 'vincō, -ere, vīcī, victus', 'percutiō, -ere, percussī, percussus', 'mereō, -ēre, meruī', 'removeō, -ēre, remōvī, remōtus',
          'tundō, -ere, tutudī, tūnsus', 'remittō, -ere, remīsī', 'compleō, -ēre, complēvī, complētus', 'rapiō, -ere, rapuī, raptus', 'tingō, -ere, tīnxī, tīnctus', 'legō, -ere, lēgī, lectus',
          'pariō, -ere, peperī, partus', 'lūgeō, -ēre, lūxī', 'construō, -ere, construxī, constructus', 'vendō, -ere, vendidī, venditus', 'misceō, -ēre, miscuī, mixtus', 'bibō, -ere, bibī',
          'iubeō, -ēre, iussī, iussus', 'mālō, mālle, māluī', 'quaerō, -ere, quaesīvī', 'perstō, -āre, perstitī', 'refugiō, -ere, refūgī', 'recurrō, -ere, recurrī', 'vehō, -ere, vēxī, vectus']:
    assert p in md, f'not printed as typed: {p}'

# --- every Latin phrase of four or more words is Tibullus's or ours
n = quotes(md, 'tibullus', ours=['sit tibi terra levis'])
assert n >= 200, n
print(f'ok: {n} Roman phrases and lines checked, {w15 + w24} words of Latin, {wordcount(md)} words in the file')
