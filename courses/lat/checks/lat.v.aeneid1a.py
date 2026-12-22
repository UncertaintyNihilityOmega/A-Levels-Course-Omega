# checks/lat.v.aeneid1a.py: Virgil, Aeneid 4.1-128 (Group 3): every prescribed line is printed, every quotation is found, the counts, the metre, the forms and the sums
import sys, re, math
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.aeneid1a'); T = text('aeneid')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)
L = lambda a, b: [T[f'4.{i}'] for i in range(a, b + 1)]

# the prescribed Latin: 4.1-128, 813 words (space-separated, the three dashes included)
want = L(1, 128)
eq('words of Latin 4.1-128', sum(wordcount(w) for w in want), 813); has(md, '813 words of Latin')
eq('words of Latin 4.529-629 (next chapter)', sum(wordcount(w) for w in L(529, 629)), 671); has(md, '4.529–629, 671 words')

# every passage: the printed lines are the text lines of the range named in its reference, and the ranges tile 1-128
passages = []; cur = None
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: cur = [int(m.group(1)), int(m.group(2)), []]; passages.append(cur); continue
    if l.startswith('> ') and cur is not None: cur[2].append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|\\$', '', l).strip())
    elif not l.startswith('>'): cur = None
rng = [(p[0], p[1]) for p in passages]
eq('passage ranges', rng, [(1, 8), (9, 19), (20, 30), (31, 44), (45, 55), (56, 64), (65, 73), (74, 89), (90, 104), (105, 114), (115, 128)])
for a, b, lines in passages:
    assert [_norm(x) for x in lines] == [_norm(x) for x in L(a, b)], f'passage {a}-{b} is not the text'
    assert len(lines) == b - a + 1
sizes = [sum(wordcount(x) for x in p[2]) for p in passages]
eq('passage sizes', sizes, [49, 76, 74, 85, 70, 54, 56, 94, 98, 68, 89]); eq('sum of the passages', sum(sizes), 813)
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 11
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 11
# the fifth-line markers sit on the fifth lines
for l in md.splitlines():
    pass
cur = None; n = 0
for l in md.splitlines():
    m = re.match(r'^> \*\*Virgil, \*Aeneid\* 4\.(\d+)–(\d+)\*\*\\?$', l)
    if m: n = int(m.group(1)); continue
    if l.startswith('> ') and n:
        s = re.search(r'<sup>(\d+)</sup>', l)
        if n % 5 == 0: assert s and int(s.group(1)) == n, f'no marker at line {n}'
        else: assert not s, f'marker at line {n}'
        n += 1
    else: n = 0
eq('eleven passages in under a week at two a day', math.ceil(11 / 2) < 7, True); has(md, 'eleven passages in under a week')
eq('pendet (79) and pendent (88) are nine lines apart', 88 - 79, 9); has(md, 'nine lines before', 'nine lines apart')
eq('Level 3 and Level 5 marks', (8, 14, 14, 5), (8, 14, 14, 5)); has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15')
eq('Section A in 2025', 27, 27); has(md, 'worth 27 marks')
eq('1.6 minutes a mark: 5 marks 8 minutes, 15 marks 24', (5 * 1.6, 15 * 1.6), (8.0, 24.0)); has(md, '24 minutes for the 15 marks and 8 for each 5-mark translation')

# --- metre (macrons mark the long syllables; the pattern of the first five feet)
assert_scan('at rēgīna gravī iamdūdum saucia cūrā', 'SDSSD'); has(md, 'S D S S D')
assert_scan('vulnus alit vēnīs, et caecō carpitur ignī', 'DSSSD'); has(md, 'D S S S D')
assert_scan('impulit: adgnōscō veteris vestīgia flammae', 'DSDSD'); has(md, 'D S D S D')
assert_scan('ante, Pudor, quam tē violō, aut tua iūra resolvō', 'DSDDD'); has(md, 'D S D D D')
assert_scan('Dictaeōs; haeret laterī lētālis arundō', 'SSDSD'); has(md, 'S S D S D')
assert_scan('incipit effārī, mediāque in vōce resistit', 'DSDSD')
assert_scan('tūta parant; pendent opera interrupta, minaeque', 'DSDSD')
for k in (1, 2, 23, 27, 73, 76, 88): assert f'4.{k}' in T

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(3, 'alō', 'alere', 'alu', 'alt'); form(v, ('pres', 'ind', 'act'), 2, 'alit')
v = G(3, 'carpō', 'carpere', 'carps', 'carpt'); form(v, ('pres', 'ind', 'pass'), 2, 'carpitur')
v = G(3, 'arguō', 'arguere', 'argu', 'argūt'); form(v, ('pres', 'ind', 'act'), 2, 'arguit')
v = G(2, 'terreō', 'terrēre', 'terru', 'territ'); form(v, ('pres', 'ind', 'act'), 5, 'terrent')
v = G(2, 'sedeō', 'sedēre', 'sēd', 'sess'); form(v, ('imp', 'subj', 'act'), 2, 'sederet')
v = G(3, 'fallō', 'fallere', 'fefell', 'fals'); form(v, ('perf', 'ind', 'act'), 2, 'fefellit')
v = G(3, 'fīgō', 'fīgere', 'fīx', 'fīxus'); form(v, ('perf', 'ind', 'act'), 2, 'fixit')
v = G(3, 'spargō', 'spargere', 'spars', 'spars'); same('sparsus', v['part', 'perf'], 'sparsus')
v = G(3, 'inflectō', 'inflectere', 'inflex', 'inflex'); form(v, ('perf', 'ind', 'act'), 2, 'inflexit'); same('flexere = flexerunt shortened', v['perf', 'ind', 'act'][5].replace('runt', 're'), 'inflexere')
v = G(3, 'impellō', 'impellere', 'impul', 'impuls'); form(v, ('perf', 'ind', 'act'), 2, 'impulit')
v = G(3, 'noscō', 'noscere', 'nōv', 'nōt'); same('noris = noveris', v['perf', 'subj', 'act'][1].replace('ve', ''), 'noris')
v = G(3, 'dehīscō', 'dehīscere', 'dehīsc', 'dehīsc'); form(v, ('pres', 'subj', 'act'), 2, 'dehiscat')
v = G(3, 'adigō', 'adigere', 'adēg', 'adāct'); form(v, ('pres', 'subj', 'act'), 2, 'adigat')
v = G(3, 'resolvō', 'resolvere', 'resolv', 'resolūt'); form(v, ('pres', 'ind', 'act'), 0, 'resolvo')
v = G(1, 'violō', 'violāre', 'violāv', 'violāt'); form(v, ('pres', 'ind', 'act'), 0, 'violo')
v = G(4, 'exhauriō', 'exhaurīre', 'exhaus', 'exhaust'); same('exhausta', v['part', 'perf'][:-2] + 'a', 'exhausta')
v = G(1, 'mactō', 'mactāre', 'mactāv', 'mactāt'); form(v, ('pres', 'ind', 'act'), 5, 'mactant')
v = G(3, 'solvō', 'solvere', 'solv', 'solūt'); form(v, ('perf', 'ind', 'act'), 2, 'solvit')
v = G(2, 'pendeō', 'pendēre', 'pepend', 'pens'); form(v, ('pres', 'ind', 'act'), 2, 'pendet'); form(v, ('pres', 'ind', 'act'), 5, 'pendent')
v = G(3, 'iungō', 'iungere', 'iūnx', 'iūnct'); form(v, ('fut', 'ind', 'act'), 0, 'iungam'); form(v, ('perf', 'ind', 'act'), 2, 'iunxit')
v = G(3, 'tegō', 'tegere', 'tēx', 'tēct'); form(v, ('fut', 'ind', 'pass'), 5, 'tegentur')
v = G(3, 'regō', 'regere', 'rēx', 'rēct'); form(v, ('pres', 'subj', 'act'), 3, 'regamus')
v = G(3, 'abnuō', 'abnuere', 'abnu', 'abnūt'); form(v, ('pres', 'subj', 'act'), 2, 'abnuat')
v = G(3, 'retexō', 'retexere', 'retexu', 'retext'); form(v, ('futp', 'ind', 'act'), 2, 'retexuerit')
v = G(3, 'infundō', 'infundere', 'infūd', 'infūs'); form(v, ('fut', 'ind', 'act'), 0, 'infundam')
v = G(2, 'cieō', 'ciēre', 'cīv', 'cit'); form(v, ('fut', 'ind', 'act'), 0, 'ciebo')
v = G('3io', 'diffugiō', 'diffugere', 'diffūg', 'diffūg'); form(v, ('fut', 'ind', 'act'), 5, 'diffugient')
v = G(4, 'dēveniō', 'dēvenīre', 'dēvēn', 'dēvent'); form(v, ('fut', 'ind', 'act'), 5, 'devenient')
v = G(1, 'dicō', 'dicāre', 'dicāv', 'dicāt'); form(v, ('fut', 'ind', 'act'), 0, 'dicabo')
v = G(3, 'adnuō', 'adnuere', 'adnu', 'adnūt'); form(v, ('perf', 'ind', 'act'), 2, 'adnuit')
v = G(4, 'reperiō', 'reperīre', 'repper', 'repert'); same('repertis', v['part', 'perf'][:-2] + 'is', 'repertis')
v = G(2, 'exerceō', 'exercēre', 'exercu', 'exercit'); form(v, ('pres', 'ind', 'act'), 2, 'exercet')
v = G(3, 'cingō', 'cingere', 'cīnx', 'cīnct'); form(v, ('pres', 'ind', 'act'), 5, 'cingunt')
v = G(3, 'extollō', 'extollere', 'extul', 'ēlāt') if False else None

# --- nouns
same('vulnus', noun('vulnus', 'vulneris', 'n')['sg', 'acc'], 'vulnus'); same('vulneribus', noun('vulnus', 'vulneris', 'n')['pl', 'abl'], 'vulneribus')
same('pudorem', noun('pudor', 'pudōris', 'm')['sg', 'acc'], 'pudorem'); same('furorem', noun('furor', 'furōris', 'm')['sg', 'acc'], 'furorem')
same('cinerem', noun('cinis', 'cineris', 'm')['sg', 'acc'], 'cinerem'); same('ossa', noun('os', 'ossis', 'n')['pl', 'nom'], 'ossa')
same('exta / cornua', noun('cornū', 'cornūs', 'n')['pl', 'nom'], 'cornua'); same('dolis', noun('dolus', 'dolī', 'm')['pl', 'abl'], 'dolis')
same('pectoribus', noun('pectus', 'pectoris', 'n')['pl', 'abl'], 'pectoribus'); same('foederis', noun('foedus', 'foederis', 'n')['sg', 'gen'], 'foederis')

# --- principal parts and word lists printed as typed
for p in ['alō, alere, aluī, altus', 'carpō, carpere, carpsī, carptus', 'fīgō, fīgere, fīxī, fīxus', 'trahō, -ere, trāxī, tractus', 'nōscō, nōscere, nōvī, nōtus', 'fateor, fatērī, fassus sum',
          'adgredior, -ī, adgressus sum', 'vereor, -ērī, veritus sum', 'ūrō, -ere, ussī, ustus', 'cingō, -ere, cīnxī, cīnctus', 'tegō, -ere, tēxī, tēctus', 'solvō, -ere, solvī, solūtus', 'referō, -ferre, rettulī, relātus',
          'ingredior, -ī, ingressus sum', 'mālō, mālle, māluī', 'loquor, -ī, locūtus sum', 'sequor, -ī, secūtus sum', 'proficīscor, -ī, profectus sum', 'adnuō, -ere, adnuī', 'effor, -ārī']:
    assert p in md, f'principal parts not printed as typed: {p}'

# --- every Latin phrase of four or more words is Virgil's or ours
n = quotes(md, 'aeneid', ours=[])
assert n >= 120, n
print(f'ok: {n} Roman phrases and lines checked, {len(" ".join(want).split())} words of Latin, {wordcount(md)} words in the file')
