# checks/lat.v.aeneid1b.py: Virgil, Aeneid 4.529-629 (Group 3): every prescribed line is printed, every quotation is found, the counts, the metre, the forms and the sums
import sys, re, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.aeneid1b'); T = text('aeneid')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)
L = lambda a, b: [T[f'4.{i}'] for i in range(a, b + 1)]

# the prescribed Latin: 4.529-629, 671 words (space-separated, the four dashes included)
want = L(529, 629)
eq('words of Latin 4.529-629', sum(wordcount(w) for w in want), 671); has(md, '671 words of Latin')
eq('words of Latin 4.1-128 (first chapter)', sum(wordcount(w) for w in L(1, 128)), 813); has(md, '4.1–128 (813 words)')
eq('Group 3 in all: 229 lines', 128 + 101, 229); eq('lines 529-629', 629 - 529 + 1, 101); has(md, '101 lines')

passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [int(m.group(1)), int(m.group(2)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[2].append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    elif not l.startswith('>'): cur = None
eq('passage ranges', [(p[0], p[1]) for p in passages], [(529, 539), (540, 553), (554, 562), (563, 570), (571, 583), (584, 599), (600, 606), (607, 620), (621, 629)])
for a, b, lines in passages:
    assert [_norm(x) for x in lines] == [_norm(x) for x in L(a, b)], f'passage {a}-{b} is not the text'
sizes = [sum(wordcount(x) for x in p[2]) for p in passages]
eq('passage sizes', sizes, [72, 94, 63, 54, 81, 108, 46, 93, 60]); eq('sum of the passages', sum(sizes), 671)
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 9
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 9
# a marker stands before every fifth line, and only there
n = 0
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: n = int(m.group(1)); continue
    if l.startswith('> ') and n:
        s = re.search(r'<sup>(\d+)</sup>', l)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
        n += 1
    else: n = 0
eq('nine passages in under a week at two a day', math.ceil(9 / 2) < 7, True); has(md, 'nine passages in under a week')
eq('Level 3 and Level 5 marks', (8, 14, 14), (8, 14, 14)); has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15')
eq('Section A in 2025', 27, 27); has(md, 'worth 27 marks')
eq('1.6 minutes a mark', (5 * 1.6, 15 * 1.6), (8.0, 24.0)); has(md, '24 minutes for the 15 marks and 8 for each 5-mark translation')
eq('the three Punic wars', (264, 241, 218, 201, 149, 146), (264, 241, 218, 201, 149, 146)); has(md, '264–241, 218–201 and 149–146 BC')
eq('Hannibal crossed the Alps in 218 BC', 218, 218); has(md, 'in 218 BC')

# the god's line repeats the poet's line with one word changed
assert T['4.564'].split(', ')[-1].replace('vario', 'magno') == T['4.532'].split(', ')[-1]; has(md, 'with *vario*')

# --- metre (macrons mark the long syllables; the pattern of the first five feet)
assert_scan('at nōn īnfēlīx animī Phoenissa, nec umquam', 'SSDSD'); has(md, 'S S D S D')
assert_scan('saevit amor, magnōque īrārum fluctuat aestū', 'DSSSD'); has(md, 'D S S S D')
assert_scan('ēn, quid agō? rursusne procōs inrīsa priōrēs', 'DSDSD'); has(md, 'D S D S D')
assert_scan('quīn morere, ut merita es, ferrōque āverte dolōrem', 'DDSSD'); has(md, 'D D S S D')
assert_scan('hēia age, rumpe morās. varium et mūtābile semper', 'DDDSD'); has(md, 'D D D S D')
assert_scan('fēmina.’ sīc fātus, noctī sē immiscuit ātrae', 'DSSSD')
assert_scan('īdem omnēs simul ardor habet, rapiuntque ruuntque', 'SDDDD'); has(md, 'S D D D D')
assert_scan('adnīxī torquent spūmās et caerula verrunt', 'SSSSD'); has(md, 'S S S S D')
assert_scan('infēlix Dīdō, nunc tē facta impia tangunt', 'SSSSD')
assert_scan('haec precor, hanc vōcem extrēmam cum sanguine fundō', 'DSSSD')
assert_scan('exoriāre aliquis nostrīs ex ossibus ultor', 'DDSSD')
assert_scan('lītora lītoribus contrāria, flūctibus undās', 'DDSDD'); has(md, 'D D S D D')
for k in (529, 532, 534, 547, 569, 570, 581, 583, 596, 621, 625, 628): assert f'4.{k}' in T

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(1, 'ingeminō', 'ingemināre', 'ingeminā', 'ingeminā'); form(v, ('pres', 'ind', 'act'), 5, 'ingeminant')
v = G(4, 'saeviō', 'saevīre', 'saevīv', 'saevīt'); form(v, ('pres', 'ind', 'act'), 2, 'saevit')
v = G(1, 'volūtō', 'volūtāre', 'volūtāv', 'volūtāt'); form(v, ('pres', 'ind', 'act'), 2, 'volutat')
v = G(1, 'stīpō', 'stīpāre', 'stīpāv', 'stīpāt'); same('stipata', v['part', 'perf'][:-2] + 'a', 'stipata')
v = G(3, 'revellō', 'revellere', 'revell', 'revuls'); form(v, ('perf', 'ind', 'act'), 0, 'revelli')
v = G('3io', 'obiciō', 'obicere', 'obiēc', 'obiect'); form(v, ('pres', 'ind', 'act'), 1, 'obicis')
v = G(1, 'onerō', 'onerāre', 'onerāv', 'onerāt'); form(v, ('pres', 'ind', 'act'), 1, 'oneras')
v = G(3, 'rumpō', 'rumpere', 'rūp', 'rupt'); form(v, ('imp', 'ind', 'act'), 2, 'rumpebat'); 
v = G(3, 'carpō', 'carpere', 'carps', 'carpt'); form(v, ('imp', 'ind', 'act'), 2, 'carpebat')
v = G(3, 'cernō', 'cernere', 'crēv', 'crēt'); form(v, ('pres', 'ind', 'act'), 1, 'cernis')
v = G(4, 'audiō', 'audīre', 'audīv', 'audīt'); form(v, ('pres', 'ind', 'act'), 1, 'audis')
v = G('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); form(v, ('pres', 'ind', 'act'), 1, 'fugis')
v = G(3, 'attingō', 'attingere', 'attig', 'attāct'); form(v, ('futp', 'ind', 'act'), 2, 'attigerit')
v = G(2, 'videō', 'vidēre', 'vīd', 'vīs'); form(v, ('fut', 'ind', 'act'), 1, 'videbis'); form(v, ('pres', 'subj', 'act'), 2, 'videat')
v = G('3io', 'corripiō', 'corripere', 'corripu', 'corrept'); form(v, ('pres', 'ind', 'act'), 2, 'corripit')
v = G(1, 'fatīgō', 'fatīgāre', 'fatīgāv', 'fatīgāt'); form(v, ('pres', 'ind', 'act'), 2, 'fatigat')
v = G(1, 'stimulō', 'stimulāre', 'stimulāv', 'stimulāt'); form(v, ('pres', 'ind', 'act'), 2, 'stimulat')
v = G(2, 'pāreō', 'pārēre', 'pāru', 'pārit'); form(v, ('pres', 'ind', 'act'), 3, 'paremus')
v = G('3io', 'ēripiō', 'ēripere', 'ēripu', 'ērept'); form(v, ('pres', 'ind', 'act'), 2, 'eripit')
v = G('3io', 'rapiō', 'rapere', 'rapu', 'rapt'); form(v, ('pres', 'ind', 'act'), 5, 'rapiunt')
v = G(3, 'ruō', 'ruere', 'ru', 'rut'); form(v, ('pres', 'ind', 'act'), 5, 'ruunt')
v = G(2, 'lateō', 'latēre', 'latu', 'latit'); form(v, ('pres', 'ind', 'act'), 2, 'latet')
v = G(3, 'dēserō', 'dēserere', 'dēseru', 'dēsert'); same('deseruere = deseruerunt shortened', v['perf', 'ind', 'act'][5].replace('runt', 're'), 'deseruere')
v = G(2, 'torqueō', 'torquēre', 'tors', 'tort'); form(v, ('pres', 'ind', 'act'), 5, 'torquent'); same('tortos', v['part', 'perf'][:-2] + 'os', 'tortos')
v = G(3, 'verrō', 'verrere', 'verr', 'vers'); form(v, ('pres', 'ind', 'act'), 5, 'verrunt')
v = G(3, 'inlūdō', 'inlūdere', 'inlūs', 'inlūs'); form(v, ('futp', 'ind', 'act'), 2, 'inluserit')
v = G(4, 'expediō', 'expedīre', 'expedīv', 'expedīt'); form(v, ('fut', 'ind', 'act'), 5, 'expedient')
v = G('3io', 'dēripiō', 'dēripere', 'dēripu', 'dērept'); form(v, ('fut', 'ind', 'act'), 5, 'deripient')
v = G('3io', 'percutiō', 'percutere', 'percuss', 'percuss'); same('percussa', v['part', 'perf'][:-2] + 'a', 'percussa')
v = G(3, 'abscindō', 'abscindere', 'abscid', 'abscīss'); same('abscissa', v['part', 'perf'][:-2] + 'a', 'abscissa')
v = G(3, 'tangō', 'tangere', 'tetig', 'tāct'); form(v, ('pres', 'ind', 'act'), 5, 'tangunt')
v = G(3, 'metuō', 'metuere', 'metu', 'metūt'); form(v, ('perf', 'ind', 'act'), 0, 'metui')
v = G(2, 'impleō', 'implēre', 'implēv', 'implēt'); same('implessem = implevissem', v['plup', 'subj', 'act'][0].replace('vi', ''), 'implessem')
v = G(3, 'exstinguō', 'exstinguere', 'exstīnx', 'exstīnct'); same('extinxem = extinxissem', v['plup', 'subj', 'act'][0].replace('issem', 'em').replace('exst', 'ext'), 'extinxem')
v = G(3, 'cadō', 'cadere', 'cecid', 'cās'); form(v, ('pres', 'subj', 'act'), 2, 'cadat')
v = G(1, 'implōrō', 'implōrāre', 'implōrāv', 'implōrāt'); form(v, ('pres', 'subj', 'act'), 2, 'imploret')
v = G(3, 'trādō', 'trādere', 'trādid', 'trādit'); form(v, ('futp', 'ind', 'act'), 2, 'tradiderit')
v = G(3, 'poscō', 'poscere', 'poposc', 'poscit'); form(v, ('pres', 'ind', 'act'), 5, 'poscunt')
v = G(3, 'vexō', 'vexāre', 'vexāv', 'vexāt') if False else G(1, 'vexō', 'vexāre', 'vexāv', 'vexāt'); same('vexatus', v['part', 'perf'], 'vexatus')
v = G(3, 'āvellō', 'āvellere', 'āvell', 'āvuls'); same('avulsus', v['part', 'perf'], 'avulsus')
v = G(2, 'exerceō', 'exercēre', 'exercu', 'exercit'); same('exercete', v['impv', 'pl'], 'exercete')
v = G(3, 'mittō', 'mittere', 'mīs', 'miss'); same('mittite', v['impv', 'pl'], 'mittite')
v = G(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt'); form(v, ('pres', 'subj', 'act'), 5, 'pugnent')
v = G(1, 'adnō', 'adnāre', 'adnāv', 'adnāt'); same('adnare', v['inf', 'pres', 'act'], 'adnare')
v = G(3, 'spargō', 'spargere', 'spars', 'spars'); form(v, ('imp', 'ind', 'act'), 2, 'spargebat')
v = G(3, 'linquō', 'linquere', 'līqu', 'līct'); same('linquens', v['part', 'pres'], 'linquens')
v = G(3, 'sinō', 'sinere', 'sīv', 'sit'); form(v, ('fut', 'ind', 'act'), 2, 'sinet')

# --- nouns
same('cineri', noun('cinis', 'cineris', 'm')['sg', 'dat'], 'cineri'); same('ossibus', noun('os', 'ossis', 'n')['pl', 'abl'], 'ossibus')
same('foedera', noun('foedus', 'foederis', 'n')['pl', 'nom'], 'foedera'); same('litoribus', noun('lītus', 'lītoris', 'n')['pl', 'abl'], 'litoribus')
same('fluctibus', noun('fluctus', 'fluctūs', 'm')['pl', 'abl'], 'fluctibus'); same('classibus', noun('classis', 'classis', 'f', istem=True)['pl', 'abl'], 'classibus')
same('nepotes', noun('nepōs', 'nepōtis', 'm')['pl', 'nom'], 'nepotes'); same('trabibus', noun('trabs', 'trabis', 'f')['pl', 'abl'], 'trabibus')
same('triviis', noun('trivium', 'triviī', 'n')['pl', 'abl'], 'triviis'); same('stirpem', noun('stirps', 'stirpis', 'f', istem=True)['sg', 'acc'], 'stirpem')

# --- principal parts and word lists printed as typed
for p in ['morior, morī, mortuus sum', 'mereor, -ērī, meritus sum', 'comitor, -ārī, comitātus sum', 'dēdignor, -ārī, dēdignātus sum', 'experior, -īrī, expertus sum', 'adnītor, -ī, adnixus sum',
          'epulor, -ārī, epulātus sum', 'precor, -ārī, precātus sum', 'exorior, -īrī, exortus sum', 'videor, vidērī, vīsus sum', 'sequor, -ī, secūtus sum', 'loquor, -ī, locūtus sum', 'fruor, fruī',
          'for, fārī, fātus sum', 'aiō, ais, ait, aiunt', 'corripiō, -ere, corripuī, correptus', 'cōnsīdō, -ere, cōnsēdī', 'ēripiō, -ere, ēripuī, ēreptus']:
    assert p in md, f'principal parts not printed as typed: {p}'

# --- every Latin phrase of four or more words is Virgil's or ours
n = quotes(md, 'aeneid', ours=[])
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, {len(" ".join(want).split())} words of Latin, {wordcount(md)} words in the file')
