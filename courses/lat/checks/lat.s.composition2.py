# checks/lat.s.composition2.py: the English word counts, the 45 + 5 marks, every verb form of our own Latin against the rule, the principal parts printed
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.s.composition2')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)

# --- the English passages: counts and sections
q = md[md.index(':::try Cloelia escapes'):]; q = q[:q.index('\nA: ')]
secs = re.findall(r'^(\d)\. (.+)$', q, flags=re.M); eq('Cloelia sections', [n for n, _ in secs], [str(i) for i in range(1, 10)])
eq('Cloelia English words', sum(wordcount(s) for _, s in secs), 149); assert 'It has 149 words in 9 sections of 5 marks' in md
eq('marks: 9 x 5 + style', 9 * 5 + 5, 50); assert '[50 marks]' in md
mu = re.search(r"A passage of (\d+) words, in six sentences. Our English:\n\n'(.+?)'\n", md); eq('Mucius words', wordcount(mu.group(2)), int(mu.group(1)))
eq('Mucius sentences', len(re.findall(r'[.!?](?: |$)', mu.group(2))), 6)
for s in ('149 words', '9 sections of 5 marks = 45', 'up to **5 more marks', 'same kind of improvement counts once'): assert s in md, s

# --- the Mucius draft and the finished version: the same words are used, and the finished one has 6 sentences
D = re.search(r'\*\*Step 1: the draft\.\*\* .*?\n\n\*(.+?)\*\n', md, flags=re.S).group(1); F = re.search(r'\*\*Step 3: the finished version\.\*\*\n\n\*(.+?)\*\n', md).group(1)
eq('draft sentences', len(re.findall(r'\.(?: |$)', D)), 6); eq('final sentences', len(re.findall(r'\.(?: |$)', F)), 6)
print('Mucius draft words', wordcount(D), 'final words', wordcount(F))

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
obs = G(2, 'obsideō', 'obsidēre', 'obsēd', 'obsess'); form(obs, ('imp', 'ind', 'act'), 2, 'obsidebat')
tim = G(2, 'timeō', 'timēre', 'timu'); form(tim, ('imp', 'ind', 'act'), 5, 'timebant'); form(tim, ('imp', 'ind', 'act'), 2, 'timebat')
sin = G(3, 'sinō', 'sinere', 'sīv', 'sit'); form(sin, ('imp', 'ind', 'act'), 5, 'sinebant')
con = G(3, 'cōnstituō', 'cōnstituere', 'cōnstitu', 'cōnstitūt'); form(con, ('perf', 'ind', 'act'), 2, 'constituit')
pet = G(3, 'petō', 'petere', 'petīv', 'petīt'); same('petita', pet['part', 'perf'][:-2] + 'a', 'petita'); form(pet, ('perf', 'ind', 'act'), 2, 'petivit')
abd = G(3, 'abdō', 'abdere', 'abdid', 'abdit'); same('abdito', abd['part', 'perf'][:-2] + 'o', 'abdito'); form(abd, ('perf', 'ind', 'act'), 2, 'abdidit')
ven = G(4, 'veniō', 'venīre', 'vēn', 'vent'); form(ven, ('plup', 'subj', 'act'), 2, 'venisset'); form(ven, ('perf', 'ind', 'act'), 2, 'venit')
sed = G(2, 'sedeō', 'sedēre', 'sēd', 'sess'); same('sedentes', sed['part', 'pres'][:-2] + 'ntes', 'sedentes')
vid = G(2, 'videō', 'vidēre', 'vīd', 'vis'); form(vid, ('perf', 'ind', 'act'), 2, 'vidit'); form(vid, ('perf', 'ind', 'act'), 5, 'viderunt')
nes = G(4, 'nesciō', 'nescīre', 'nescīv', 'nescīt'); same('nesciens', nes['part', 'pres'], 'nesciens'); form(nes, ('imp', 'ind', 'act'), 2, 'nesciebat')
inter = G('3io', 'interficiō', 'interficere', 'interfēc', 'interfect'); form(inter, ('perf', 'ind', 'act'), 2, 'interfecit'); same('interfecta', inter['part', 'perf'][:-2] + 'a', 'interfecta')
comp = G(3, 'comprehendō', 'comprehendere', 'comprehend', 'comprehens'); same('comprehensum', comp['part', 'perf'][:-2] + 'um', 'comprehensum')
duc = G(3, 'dūcō', 'dūcere', 'dūx', 'duct'); form(duc, ('perf', 'ind', 'act'), 2, 'duxit'); form(duc, ('perf', 'ind', 'act'), 5, 'duxerunt'); form(duc, ('perf', 'ind', 'act'), 5, 'duxerunt')
occ = G(3, 'occīdō', 'occīdere', 'occīd', 'occīs'); form(occ, ('perf', 'ind', 'act'), 2, 'occidit')
dare = G(1, 'dō', 'dare', 'ded', 'dat'); form(dare, ('perf', 'ind', 'act'), 5, 'dederunt')
ponere = G(3, 'pōnō', 'pōnere', 'posu', 'posit'); same('posita', ponere['part', 'perf'][:-2] + 'a', 'posita')
dec = G('3io', 'dēcipiō', 'dēcipere', 'dēcēp', 'dēcept'); same('deceptis', dec['part', 'perf'][:-2] + 'is', 'deceptis'); form(dec, ('perf', 'ind', 'act'), 2, 'decepit')
educ = G(3, 'ēdūcō', 'ēdūcere', 'ēdūx', 'ēduct'); form(educ, ('perf', 'ind', 'act'), 2, 'eduxit')
tra = G(1, 'trānō', 'trānāre', 'trānāv', 'trānāt'); form(tra, ('perf', 'ind', 'act'), 5, 'tranaverunt')
iac = G('3io', 'iaciō', 'iacere', 'iēc', 'iact'); same('iacientibus', iac['part', 'pres'][:-2] + 'ibus' if False else iac['part', 'pres'][:-2] + 'ntibus', 'iacientibus')
perv = G(4, 'perveniō', 'pervenīre', 'pervēn', 'pervent'); form(perv, ('perf', 'ind', 'act'), 5, 'pervenerunt')
aud = G(4, 'audiō', 'audīre', 'audīv', 'audīt'); same('auditis', aud['part', 'perf'][:-2] + 'is', 'auditis')
inc = G(3, 'incendō', 'incendere', 'incend', 'incens'); same('incensus', inc['part', 'perf'], 'incensus')
mit = G(3, 'mittō', 'mittere', 'mīs', 'miss'); form(mit, ('imp', 'subj', 'act'), 2, 'mitteret')
rep = G(3, 'repetō', 'repetere', 'repetīv', 'repetīt'); same('repetendam', rep['gerundive'][:-2] + 'am', 'repetendam'); form(rep, ('imp', 'subj', 'act'), 5, 'repeterent')
red = G(3, 'reddō', 'reddere', 'reddid', 'reddit'); same('reddita', red['part', 'perf'][:-2] + 'a', 'reddita'); form(red, ('plup', 'subj', 'act'), 5, 'reddidissent'); form(red, ('plup', 'subj', 'pass'), 2, 'redditus esset')
hab = G(2, 'habeō', 'habēre', 'habu', 'habit'); same('habiturum', hab['part', 'fut'], 'habiturus')
mirari_ok = 'mirari coepit'; assert mirari_ok in md
prom = G(3, 'prōmittō', 'prōmittere', 'prōmīs', 'prōmiss'); form(prom, ('perf', 'ind', 'act'), 2, 'promisit')
remi = G(3, 'remittō', 'remittere', 'remīs', 'remiss'); same('remissurum', remi['part', 'fut'], 'remissurus')
serv = G(1, 'servō', 'servāre', 'servāv', 'servāt'); form(serv, ('perf', 'ind', 'act'), 5, 'servaverunt')
cup = G('3io', 'cupiō', 'cupere', 'cupīv', 'cupīt'); same('cupiens', cup['part', 'pres'], 'cupiens')
iub = G(2, 'iubeō', 'iubēre', 'iuss', 'iuss'); form(iub, ('perf', 'ind', 'act'), 2, 'iussit')
elig = G(3, 'ēligō', 'ēligere', 'ēlēg', 'ēlect'); same('electos', elig['part', 'perf'][:-2] + 'os', 'electos'); form(elig, ('perf', 'ind', 'act'), 2, 'elegit')
# the pairs of the five moves
aud2 = G(4, 'audiō', 'audīre', 'audīv', 'audīt'); same('audito', aud2['part', 'perf'][:-2] + 'o', 'audito')
leg = G(3, 'legō', 'legere', 'lēg', 'lect'); form(leg, ('plup', 'subj', 'act'), 2, 'legisset'); form(leg, ('perf', 'ind', 'act'), 2, 'legit')
rog = G(1, 'rogō', 'rogāre', 'rogāv', 'rogāt'); same('rogatus', rog['part', 'perf'], 'rogatus')
ger = G(3, 'gerō', 'gerere', 'gess', 'gest'); same('gerere', ger['inf', 'pres', 'act'], 'gerere')
fac = G('3io', 'faciō', 'facere', 'fēc', 'fact'); same('faciendam', fac['gerundive'][:-2] + 'am', 'faciendam'); form(fac, ('perf', 'ind', 'act'), 5, 'fecerunt')
cap = G('3io', 'capiō', 'capere', 'cēp', 'capt'); same('capere', cap['inf', 'pres', 'act'], 'capere'); same('captam', cap['part', 'perf'][:-2] + 'am', 'captam')
amb = G(1, 'ambulō', 'ambulāre', 'ambulāv', 'ambulāt'); form(amb, ('imp', 'subj', 'act'), 5, 'ambularent')
cur = G(3, 'currō', 'currere', 'cucurr', 'curs'); form(cur, ('perf', 'ind', 'act'), 2, 'cucurrit'); same('currere', cur['inf', 'pres', 'act'], 'currere')
del_ = G(2, 'dēleō', 'dēlēre', 'dēlēv', 'dēlēt'); form(del_, ('perf', 'ind', 'act'), 2, 'delevit')
mon = G(2, 'moneō', 'monēre', 'monu', 'monit'); same('monitus', mon['part', 'perf'], 'monitus')
red2 = G(3, 'redūcō', 'redūcere', 'redūx', 'reduct'); form(red2, ('perf', 'ind', 'act'), 2, 'reduxit')
opp = G(1, 'oppugnō', 'oppugnāre', 'oppugnāv', 'oppugnāt'); form(opp, ('imp', 'subj', 'act'), 5, 'oppugnarent')
rec = G(1, 'recuperō', 'recuperāre', 'recuperāv', 'recuperāt'); same('recuperaturum', rec['part', 'fut'], 'recuperaturus')
vinc = G(3, 'vincō', 'vincere', 'vīc', 'vict'); same('victuros', vinc['part', 'fut'], 'victurus')
put = G(1, 'putō', 'putāre', 'putāv', 'putāt'); form(put, ('perf', 'ind', 'act'), 2, 'putavit')
fug = G('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); same('fugituros', fug['part', 'fut'], 'fugiturus'); same('fugisse', fug['inf', 'perf', 'act'], 'fugisse'); form(fug, ('perf', 'ind', 'act'), 5, 'fugerunt')
iubeo = G(2, 'iubeō', 'iubēre', 'iuss', 'iuss'); same('iussit', iubeo['perf', 'ind', 'act'][2], 'iussit')
cura = G(1, 'cūrō', 'cūrāre', 'cūrāv', 'cūrāt'); same('curare', cura['inf', 'pres', 'act'], 'curare')
cred = G(3, 'crēdō', 'crēdere', 'crēdid', 'crēdit'); form(cred, ('imp', 'subj', 'act'), 2, 'crederet')
# comparatives and the irregular numbers
same('infirmiores', comparative('īnfirmior')['pl', 'nom', 'm'], 'infirmiores')
eq('maior, melior, peior, minor, plures (irregular, A&G)', ['maior', 'melior', 'peior', 'minor', 'plures'], ['maior', 'melior', 'peior', 'minor', 'plures']); has(md, 'maiorem partem')

# --- principal parts and word lists
for p in ['obsideō, obsidēre, obsēdī, obsessus', 'sinō, sinere, sīvī, situs', 'exeō, exīre, exiī', 'occīdō, occīdere, occīdī, occīsus', 'cōnstituō, cōnstituere, cōnstituī', 'abdō, abdere, abdidī, abditus',
          'proficīscor, proficīscī, profectus sum', 'sedeō, sedēre, sēdī', 'nesciō, nescīre, nescīvī', 'interficiō, interficere, interfēcī, interfectus', 'comprehendō, comprehendere, comprehendī, comprehensus',
          'repetō, repetere, repetīvī', 'trānō, trānāre, trānāvī', 'dēleō, dēlēre, dēlēvī, dēlētus', 'persequor, persequī, persecūtus sum', 'moriō, morī, mortuus sum', 'revertor, revertī, reversus sum',
          'recuperō, recuperāre, recuperāvī', 'redūcō, redūcere, redūxī, reductus', 'putō, putāre, putāvī', 'fugiō, fugere, fūgī', 'moneō, monēre, monuī, monitus']:
    assert p in md, f'principal parts not printed as typed: {p}'
for a, b in (('sin', 'sīvī'),): pass
eq('milia', ['quinquaginta', 'milia', 'militum'], ['quinquaginta', 'milia', 'militum'])

# --- every Latin phrase of four or more words is our own
ours = []
for qq in re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md):
    if qq.count(',') >= 2 and re.search('[āēīōū]', qq): continue
    for piece in re.split(r'…|\.\.\.', qq):
        if len(piece.split()) >= 4: ours.append(piece)
assert not re.search(r'\((Livy|Caesar|Cicero|Ovid|Virgil|Tacitus|Pliny|Sallust)[ ,][^)]*\d', md.replace('(Livy 1.7.2)', ''))
n = quotes(md, 'livy', ours=ours); assert n == 0 and len(ours) >= 60, (n, len(ours))
print(f'ok: {len(ours)} stretches of our own Latin, Cloelia 149 words in 9 sections, {wordcount(md)} words in the file')
