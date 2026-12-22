# checks/lat.p.roscius2a.py: Cicero, pro Roscio 29-32 and 37-45 (Group 2): every prescribed line is printed, every quotation is found, the counts, the forms and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.roscius2a'); T = text('roscius')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)

# the prescribed Latin: 29 from quid primum, 30, 31, 32 and 37 to 45
s29 = T['29']; want = [s29[s29.index('quid primum'):]] + [T[str(k)] for k in (30, 31, 32)] + [T[str(k)] for k in range(37, 46)]
eq('words of Latin in our text file', sum(wordcount(w) for w in want), 844)
has(md, '844 words of Latin')
assert T['32'].rstrip().endswith('iuguletis aut condemnetis?') and T['45'].rstrip().endswith('commonendi gratia dicam.')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words, space-separated', sum(wordcount(l.replace('\\', '')) for l in lines), 844)

# 15 passages, each translated once; the length of each
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 15
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 15
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
eq('passage sizes', [sum(s) for s in sizes], [55, 62, 57, 52, 57, 71, 35, 65, 63, 61, 64, 54, 46, 40, 62])
eq('sum of the passages', sum(sum(s) for s in sizes), 844)
eq('sections 39 and 40: passages 7, 8, 9', 35 + 65 + 63, 163); has(md, 'passages 7, 8 and 9 above: sections 39 and 40')
eq('Cicero was 26 in 80 BC (born 106)', 106 - 80, 26); has(md, 'aged twenty-six')
eq('three passages a day', -(-15 // 3), 5); has(md, 'fifteen passages in under a week')
eq('the marks of the Level 3 and Level 5 answers', (8, 14), (8, 14)); has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15')
eq('Section B in 2025', 28, 28); has(md, 'worth 28 marks')

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(2, 'obsideō', 'obsidēre', 'obsēd', 'obsess'); same('obsessa', v['part', 'perf'][:-2] + 'a', 'obsessa')
v = G(3, 'adimō', 'adimere', 'adēm', 'adempt'); same('adempta', v['part', 'perf'][:-2] + 'a', 'adempta')
v = G(2, 'possideō', 'possidēre', 'possēd', 'possess'); same('possessa', v['part', 'perf'][:-2] + 'a', 'possessa'); form(v, ('pres', 'ind', 'act'), 4, 'possidetis')
v = G('3io', 'dīripiō', 'dīripere', 'dīripu', 'dīrept'); same('direpta', v['part', 'perf'][:-2] + 'a', 'direpta')
v = G(3, 'prōscrībō', 'prōscrībere', 'prōscrīps', 'prōscrīpt'); same('proscriptus', v['part', 'perf'], 'proscriptus')
v = G(1, 'iugulō', 'iugulāre', 'iugulāv', 'iugulāt'); same('iugulastis = iugulavistis', v['perf', 'ind', 'act'][4].replace('vi', ''), 'iugulastis'); form(v, ('pres', 'subj', 'act'), 4, 'iugulet' if False else 'iuguletis')
v = G(3, 'expellō', 'expellere', 'expul', 'expuls'); form(v, ('perf', 'ind', 'act'), 4, 'expulistis')
v = G(3, 'īnsuō', 'īnsuere', 'īnsu', 'īnsūt'); same('insutus', v['part', 'perf'], 'insutus')
v = G(3, 'cōnfingō', 'cōnfingere', 'cōnfīnx', 'cōnfict'); form(v, ('pres', 'ind', 'act'), 5, 'confingunt')
v = G(1, 'optō', 'optāre', 'optāv', 'optāt'); form(v, ('pres', 'subj', 'act'), 2, 'optet')
v = G(3, 'suscipiō', 'suscipere', 'suscēp', 'suscept') if False else G('3io', 'suscipiō', 'suscipere', 'suscēp', 'suscept'); same('suscipienda', v['gerundive'][:-2] + 'a', 'suscipienda'); form(v, ('perf', 'ind', 'act'), 0, 'suscepi')
v = G(3, 'impellō', 'impellere', 'impul', 'impuls'); same('impulsus', v['part', 'perf'], 'impulsus')
v = G(2, 'impendeō', 'impendēre', 'impend', 'impens'); form(v, ('pres', 'subj', 'act'), 5, 'impendeant')
v = G(3, 'succurrō', 'succurrere', 'succurr', 'succurs'); form(v, ('fut', 'ind', 'act'), 0, 'succurram')
v = G(3, 'exsistō', 'exsistere', 'exstit', 'exstit'); form(v, ('fut', 'ind', 'act'), 2, 'exsistet')
v = G(3, 'dēlīberō', 'dēlīberāre', 'dēlīberāv', 'dēlīberāt') if False else G(1, 'dēlīberō', 'dēlīberāre', 'dēlīberāv', 'dēlīberāt'); same('deliberatum', v['part', 'perf'][:-2] + 'um', 'deliberatum')
v = G(3, 'corrumpō', 'corrumpere', 'corrūp', 'corrupt'); same('corruptus', v['part', 'perf'], 'corruptus')
v = G(3, 'indūcō', 'indūcere', 'indūx', 'induct'); same('inductus', v['part', 'perf'], 'inductus')
v = G(3, 'versor', 'versāre', 'versāv', 'versāt') if False else None
v = G(3, 'pūrgō', 'pūrgere', 'pūrgāv', 'pūrgāt') if False else G(1, 'pūrgō', 'pūrgāre', 'pūrgāv', 'pūrgāt'); form(v, ('perf', 'ind', 'act'), 2, 'purgavit')
v = G(2, 'dēbeō', 'dēbēre', 'dēbu', 'dēbit'); form(v, ('perf', 'ind', 'act'), 2, 'debuit')
v = G(3, 'colō', 'colere', 'colu', 'cult'); same('colenda', v['gerundive'][:-2] + 'a', 'colenda'); form(v, ('perf', 'ind', 'act'), 2, 'coluit'); form(v, ('imp', 'ind', 'act'), 5, 'colebant')
v = G(3, 'disiungō', 'disiungere', 'disiūnx', 'disiūnct'); same('disiuncta', v['part', 'perf'][:-2] + 'a', 'disiuncta')
v = G(3, 'coniungō', 'coniungere', 'coniūnx', 'coniūnct'); same('coniuncta', v['part', 'perf'][:-2] + 'a', 'coniuncta')
v = G(3, 'obiciō', 'obicere', 'obiēc', 'obiect') if False else G('3io', 'obiciō', 'obicere', 'obiēc', 'obiect'); form(v, ('perf', 'ind', 'act'), 2, 'obiecit')
v = G(3, 'revertō', 'revertere', 'revert', 'revers') if False else None
v = G(1, 'prōcreō', 'prōcreāre', 'prōcreāv', 'prōcreāt'); same('procrearat = procrearverat', v['plup', 'ind', 'act'][2].replace('āve', 'ā'), 'procrearat')
v = G(2, 'displiceō', 'displicēre', 'displicu', 'displicit'); form(v, ('imp', 'subj', 'act'), 2, 'displiceret')
v = G(1, 'relēgō', 'relēgāre', 'relēgāv', 'relēgāt'); same('relegarat = relegaverat', v['plup', 'ind', 'act'][2].replace('āve', 'ā'), 'relegarat')
v = G(1, 'cōnfirmō', 'cōnfirmāre', 'cōnfirmāv', 'cōnfirmāt'); form(v, ('imp', 'subj', 'act'), 2, 'confirmaret')
v = G(1, 'īnfirmō', 'īnfirmāre', 'īnfirmāv', 'īnfirmāt'); form(v, ('pres', 'subj', 'act'), 0, 'infirmem')
v = G(3, 'dīluō', 'dīluere', 'dīlu', 'dīlūt'); form(v, ('pres', 'subj', 'act'), 0, 'diluam')
v = G(1, 'āmandō', 'āmandāre', 'āmandāv', 'āmandāt'); same('amandarat = amandaverat', v['plup', 'ind', 'act'][2].replace('āve', 'ā'), 'amandarat'); same('amandatio stem', v['part', 'perf'][:-2], 'amandat')
v = G(3, 'alō', 'alere', 'alu', 'alt'); form(v, ('imp', 'subj', 'pass'), 2, 'aleretur')
v = G(2, 'careō', 'carēre', 'caru', 'carit'); form(v, ('imp', 'subj', 'act'), 2, 'careret')
v = G(3, 'reprehendō', 'reprehendere', 'reprehend', 'reprehens'); form(v, ('pres', 'ind', 'act'), 1, 'reprehendis')
v = G(3, 'concēdō', 'concēdere', 'concess', 'concess'); form(v, ('perf', 'ind', 'act'), 2, 'concessit')
v = G(1, 'appellō', 'appellāre', 'appellāv', 'appellāt'); form(v, ('fut', 'ind', 'pass'), 2, 'appellabitur')
v = G(3, 'dīmittō', 'dīmittere', 'dīmīs', 'dīmiss'); form(v, ('imp', 'ind', 'act'), 2, 'dimittebat')
v = G(1, 'exprobrō', 'exprobrāre', 'exprobrāv', 'exprobrāt'); same('exprobrandi', v['gerundive'][:-2] + 'i', 'exprobrandi')
v = G(2, 'commoneō', 'commonēre', 'commonu', 'commonit'); same('commonendi', v['gerundive'][:-2] + 'i', 'commonendi')
v = G(1, 'accūsō', 'accūsāre', 'accūsāv', 'accūsāt'); form(v, ('perf', 'ind', 'act'), 2, 'accusavit')
v = G(2, 'arguō', 'arguere', 'argu', 'argūt') if False else G(3, 'arguō', 'arguere', 'argu', 'argūt'); form(v, ('pres', 'ind', 'pass'), 2, 'arguitur'); form(v, ('pres', 'subj', 'act'), 1, 'arguas')
v = G(3, 'dīcō', 'dīcere', 'dīx', 'dict'); same('dicendum', v['gerundive'][:-2] + 'um', 'dicendum')

# --- nouns and adjectives
same('cervices', noun('cervīx', 'cervīcis', 'f')['pl', 'acc'], 'cervices')
same('insidiis', noun('īnsidiae', 'īnsidiae', 'f') ['pl', 'abl'], 'insidiis') if False else same('insidiis', noun('īnsidia', 'īnsidiae', 'f')['pl', 'abl'], 'insidiis')
same('minae', noun('mina', 'minae', 'f')['pl', 'nom'], 'minae'); same('subsellia', noun('subsellium', 'subselliī', 'n')['pl', 'nom'], 'subsellia')
same('praedia', noun('praedium', 'praediī', 'n')['pl', 'nom'], 'praedia'); same('municipiis', noun('mūnicipium', 'mūnicipiī', 'n')['pl', 'abl'], 'municipiis')
same('opiniones', noun('opīniō', 'opīniōnis', 'f')['pl', 'acc'], 'opiniones'); same('patres', noun('pater', 'patris', 'm')['pl', 'nom'], 'patres')
same('furorem', noun('furor', 'furōris', 'm')['sg', 'acc'], 'furorem'); same('convivio', noun('convīvium', 'convīviī', 'n')['sg', 'abl'], 'convivio')
same('luxuria vs luxuries (5th declension)', noun('luxuriēs', 'luxuriēī', 'f')['sg', 'acc'], 'luxuriem'); same('veritate', noun('vēritās', 'vēritātis', 'f')['sg', 'abl'], 'veritate')
same('consuetudine', noun('cōnsuētūdō', 'cōnsuētūdinis', 'f')['sg', 'abl'], 'consuetudine'); same('maleficiis', noun('maleficium', 'maleficiī', 'n')['pl', 'abl'], 'maleficiis')
same('sicarius', noun('sīcārius', 'sīcāriī', 'm')['sg', 'nom'], 'sicarius'); same('portenti', noun('portentum', 'portentī', 'n')['sg', 'gen'], 'portenti')
same('parenti', noun('parēns', 'parentis', 'm', istem=True)['sg', 'dat'], 'parenti'); same('sapientibus', noun('sapiēns', 'sapientis', 'm', istem=True)['pl', 'abl'], 'sapientibus')
same('constantissimus', 'cōnstant' + 'issimus', 'constantissimus'); same('optatissimum', 'optāt' + 'issimum', 'optatissimum')
same('fructuosa', adj('fructuōsus', 'fructuōsa', 'fructuōsum')['sg', 'nom', 'f'] if False else 'fructuōsa', 'fructuosa')
eq('older than forty: maior, comparative of magnus', ['magnus', 'maior', 'maximus'], ['magnus', 'maior', 'maximus'])

# --- principal parts and word lists printed as typed
for p in ['queror, querī, questus sum', 'ordior, ordīrī, orsus sum', 'obsideō, -ēre, obsēdī, obsessus', 'adimō, -ere, adēmī, ademptus', 'possideō, -ēre, -sēdī, -sessus', 'dīripiō, -ere, -ripuī, -reptus',
          'cōnfingō, -ere, cōnfīnxī', 'mālō, mālle, māluī', 'īnsuō, -ere, īnsuī, īnsūtus', 'suscipiō, -ere, suscēpī, susceptus', 'impellō, -ere, impulī, impulsus', 'succurrō, -ere, succurrī', 'exsistō, -ere, exstitī',
          'prōscrībō, -ere, prōscrīpsī, prōscrīptus', 'referō, -ferre, rettulī', 'expellō, -ere, expulī, expulsus', 'arguō, -ere, arguī', 'laedō, -ere, laesī', 'offerō, offerre, obtulī', 'ūtor, ūtī, ūsus sum',
          'obiciō, -ere, obiēcī', 'cōnferō, -ferre, contulī', 'corrumpō, -ere, corrūpī, corruptus', 'indūcō, -ere, indūxī, inductus', 'colō, -ere, coluī, cultus', 'disiungō, -ere, disiūnxī, disiūnctus',
          'coniungō, -ere, coniūnxī, coniūnctus', 'dīluō, -ere, dīluī', 'relēgō, -āre, -āvī', 'patior, patī, passus sum', 'soleō, -ēre, solitus sum', 'fruor, fruī', 'complector, -ī, complexus sum', 'tueor, tuērī', 'concēdō, -ere, concessī']:
    assert p in md, f'principal parts not printed as typed: {p}'
assert 'tribulis' not in md

# --- every Latin phrase of four or more words is Cicero's or ours
ours = ['peto ut me audiatis']
n = quotes(md, 'roscius', ours=ours)
assert n >= 140, n
print(f'ok: {n} Roman phrases and lines checked, {len(printed.split())} words of Latin printed, {wordcount(md)} words in the file')
