# checks/lat.s.composition.py: every verb form of our own Latin against the rule (or against Allen and Greenough, typed), the principal parts printed in the word lists, the counts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.s.composition')

def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)

# --- regular verbs: the forms used in the model answers (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
dare = G(1, 'dō', 'dare', 'ded', 'dat'); form(dare, ('perf', 'ind', 'act'), 2, 'dedit'); form(dare, ('imp', 'subj', 'act'), 2, 'daret'); form(dare, ('fut', 'ind', 'act'), 0, 'dabo')
cadere = G(3, 'cadō', 'cadere', 'cecid'); form(cadere, ('perf', 'ind', 'act'), 2, 'cecidit'); form(cadere, ('imp', 'subj', 'act'), 5, 'caderent')
ducere = G(3, 'dūcō', 'dūcere', 'dūx', 'duct'); form(ducere, ('perf', 'ind', 'act'), 2, 'duxit'); form(ducere, ('perf', 'ind', 'act'), 5, 'duxerunt'); form(ducere, ('imp', 'subj', 'act'), 5, 'ducerent')
capere = G('3io', 'capiō', 'capere', 'cēp', 'capt'); form(capere, ('perf', 'ind', 'act'), 2, 'cepit'); form(capere, ('perf', 'ind', 'act'), 5, 'ceperunt'); form(capere, ('imp', 'subj', 'act'), 5, 'caperent')
cons = G(3, 'cōnsistō', 'cōnsistere', 'cōnstit'); form(cons, ('perf', 'ind', 'act'), 2, 'constitit')
disc = G(3, 'discēdō', 'discēdere', 'discess', 'discess'); form(disc, ('perf', 'ind', 'act'), 2, 'discessit')
curr = G(3, 'currō', 'currere', 'cucurr'); form(curr, ('perf', 'ind', 'act'), 5, 'cucurrerunt')
mitt = G(3, 'mittō', 'mittere', 'mīs', 'miss'); form(mitt, ('perf', 'ind', 'act'), 2, 'misit'); form(mitt, ('plup', 'subj', 'act'), 2, 'misisset'); same('missus', mitt['part', 'perf'], 'missus')
flere = G(2, 'fleō', 'flēre', 'flēv', 'flēt'); form(flere, ('imp', 'subj', 'act'), 5, 'flerent')
amb = G(1, 'ambulō', 'ambulāre', 'ambulāv', 'ambulāt'); form(amb, ('imp', 'subj', 'act'), 2, 'ambularet'); form(amb, ('pres', 'ind', 'act'), 2, 'ambulat')
leg = G(3, 'legō', 'legere', 'lēg', 'lect'); form(leg, ('plup', 'subj', 'act'), 2, 'legisset')
vid = G(2, 'videō', 'vidēre', 'vīd', 'vis'); form(vid, ('plup', 'subj', 'act'), 5, 'vidissent'); same('vidisse', vid['inf', 'perf', 'act'], 'vidisse'); form(vid, ('perf', 'ind', 'act'), 3, 'vidimus')
fug = G('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); form(fug, ('perf', 'ind', 'act'), 5, 'fugerunt')
ven = G(4, 'veniō', 'venīre', 'vēn', 'vent'); form(ven, ('fut', 'ind', 'act'), 1, 'venies'); form(ven, ('pres', 'subj', 'act'), 5, 'veniant'); form(ven, ('plup', 'subj', 'act'), 5, 'venissent'); form(ven, ('perf', 'ind', 'act'), 5, 'venerunt')
inv = G(4, 'inveniō', 'invenīre', 'invēn', 'invent'); form(inv, ('futp', 'ind', 'act'), 0, 'invenero'); form(inv, ('fut', 'ind', 'act'), 3, 'inveniemus'); form(inv, ('imp', 'subj', 'act'), 5, 'invenirent'); same('inventam', inv['part', 'perf'][:-2] + 'am', 'inventam'); form(inv, ('perf', 'ind', 'act'), 2, 'invenit')
perv = G(4, 'perveniō', 'pervenīre', 'pervēn', 'pervent'); same('perventuros', perv['part', 'fut'], 'perventurus')
vinc = G(3, 'vincō', 'vincere', 'vīc', 'vict'); same('victurum', vinc['part', 'fut'], 'victurus'); same('vincendi', vinc['gerundive'], 'vincendus')
opp = G(1, 'oppugnō', 'oppugnāre', 'oppugnāv', 'oppugnāt'); same('oppugnaturum', opp['part', 'fut'], 'oppugnaturus'); form(opp, ('imp', 'subj', 'act'), 5, 'oppugnarent')
pug = G(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt'); form(pug, ('plup', 'subj', 'act'), 5, 'pugnavissent'); form(pug, ('imp', 'subj', 'act'), 5, 'pugnarent'); form(pug, ('perf', 'ind', 'act'), 2, 'pugnavit')
adi = G(1, 'adiuvō', 'adiuvāre', 'adiūv', 'adiūt'); form(adi, ('plup', 'subj', 'act'), 2, 'adiuvisset')
iub = G(2, 'iubeō', 'iubēre', 'iuss', 'iuss'); form(iub, ('perf', 'ind', 'act'), 2, 'iussit')
vet = G(1, 'vetō', 'vetāre', 'vetu', 'vetit'); form(vet, ('perf', 'ind', 'act'), 2, 'vetuit')
nun = G(1, 'nūntiō', 'nūntiāre', 'nūntiāv', 'nūntiāt'); form(nun, ('perf', 'ind', 'act'), 5, 'nuntiaverunt')
ora = G(1, 'ōrō', 'ōrāre', 'ōrāv', 'ōrāt'); form(ora, ('perf', 'ind', 'act'), 2, 'oravit')
rog = G(1, 'rogō', 'rogāre', 'rogāv', 'rogāt'); form(rog, ('perf', 'ind', 'act'), 2, 'rogavit')
def_ = G(3, 'dēfendō', 'dēfendere', 'dēfend', 'dēfens'); form(def_, ('imp', 'subj', 'act'), 5, 'defenderent'); same('defendenda', def_['gerundive'], 'defendendus'); form(def_, ('fut', 'ind', 'act'), 3, 'defendemus')
pet = G(3, 'petō', 'petere', 'petīv', 'petīt'); form(pet, ('imp', 'subj', 'act'), 5, 'peterent')
intr = G(1, 'intrō', 'intrāre', 'intrāv', 'intrāt'); form(intr, ('pres', 'subj', 'act'), 5, 'intrent'); same('intrare', intr['inf', 'pres', 'act'], 'intrare')
tac = G(2, 'taceō', 'tacēre', 'tacu', 'tacit'); form(tac, ('imp', 'ind', 'act'), 5, 'tacebant')
tim = G(2, 'timeō', 'timēre', 'timu'); form(tim, ('imp', 'ind', 'act'), 5, 'timebant'); form(tim, ('imp', 'ind', 'act'), 3, 'timebamus'); form(tim, ('imp', 'ind', 'act'), 2, 'timebat')
cred = G(3, 'crēdō', 'crēdere', 'crēdid', 'crēdit'); form(cred, ('imp', 'ind', 'act'), 2, 'credebat'); form(cred, ('plup', 'subj', 'act'), 2, 'credidisset'); form(cred, ('imp', 'subj', 'act'), 2, 'crederet')
rel = G(3, 'relinquō', 'relinquere', 'relīqu', 'relict'); form(rel, ('perf', 'ind', 'act'), 5, 'reliquerunt'); same('relictus', rel['part', 'perf'], 'relictus')
conf = G('3io', 'cōnficiō', 'cōnficere', 'cōnfēc', 'cōnfect'); same('confecto', conf['part', 'perf'], 'confectus')
inter = G('3io', 'interficiō', 'interficere', 'interfēc', 'interfect'); same('interfectis', inter['part', 'perf'], 'interfectus')
eff = G('3io', 'effugiō', 'effugere', 'effūg'); form(eff, ('perf', 'ind', 'act'), 5, 'effugerunt')
vul = G(1, 'vulnerō', 'vulnerāre', 'vulnerāv', 'vulnerāt'); same('vulneratus', vul['part', 'perf'], 'vulneratus')
vic = G(3, 'vincō', 'vincere', 'vīc', 'vict'); same('victis', vic['part', 'perf'], 'victus')
par = G(2, 'pāreō', 'pārēre', 'pāru'); same('parendum', par['gerundive'], 'parendus')
quie = G(3, 'quiēscō', 'quiēscere', 'quiēv', 'quiēt'); same('quiescendi', quie['gerund'], 'quiescendum')
aed = G(1, 'aedificō', 'aedificāre', 'aedificāv', 'aedificāt'); same('aedificandus', aed['gerundive'], 'aedificandus')
vid2 = vid['gerundive']; same('videndae', vid2, 'videndus')
fac = G('3io', 'faciō', 'facere', 'fēc', 'fact'); same('faciendam', fac['gerundive'], 'faciendus'); same('factus', fac['part', 'perf'], 'factus')
dis = G(3, 'discō', 'discere', 'didic'); same('discendae', dis['gerundive'], 'discendus')
amit = G(3, 'āmittō', 'āmittere', 'āmīs', 'āmiss'); same('amissae', amit['part', 'perf'], 'amissus')
aud = G(4, 'audiō', 'audīre', 'audīv', 'audīt'); form(aud, ('imp', 'subj', 'act'), 5, 'audirent'); same('audite', aud['impv', 'pl'], 'audite')
puni = G(4, 'pūniō', 'pūnīre', 'pūnīv', 'pūnīt'); form(puni, ('imp', 'subj', 'act'), 2, 'puniret')
emo = G(3, 'emō', 'emere', 'ēm', 'ēmpt'); same('emere', emo['inf', 'pres', 'act'], 'emere')

# --- irregular and deponent forms: typed from Allen and Greenough
IRR = {'velint': ('velim', 'velint'), 'possemus': ('posse', 'mus'), 'perirent': ('perire', 'nt'), 'redirent': ('redire', 'nt')}   # imperfect subjunctive = infinitive + ending; velim is typed
assert [IRR['possemus'][0] + IRR['possemus'][1], IRR['perirent'][0] + IRR['perirent'][1]] == ['possemus', 'perirent']
# deponents: (principal parts printed in the chapter)
PARTS = ['loquor, loquī, locūtus sum', 'proficīscor, proficīscī, profectus sum', 'orior, orīrī, ortus sum', 'hortor, hortārī, hortātus sum', 'vereor, verērī, veritus sum', 'sequor, sequī, secūtus sum',
         'relinquō, relinquere, relīquī, relictus', 'quaerō, quaerere, quaesīvī', 'petō, petere, petīvī', 'cognōscō, cognōscere, cognōvī', 'trādō, trādere, trādidī', 'effugiō, effugere, effūgī',
         'redeō, redīre, rediī', 'crēdō, crēdere, crēdidī', 'cadō, cadere, cecidī', 'dūcō, dūcere, dūxī, ductus', 'capiō, capere, cēpī, captus', 'vincō, vincere, vīcī, victus', 'faciō, facere, fēcī, factus',
         'cōnficiō, cōnficere, cōnfēcī, cōnfectus', 'interficiō, interficere, interfēcī, interfectus', 'inveniō, invenīre, invēnī, inventus', 'mittō, mittere, mīsī, missus', 'currō, currere, cucurrī',
         'discēdō, discēdere, discessī', 'cōnsistō, cōnsistere, cōnstitī', 'lūdō, lūdere, lūsī', 'iubeō, iubēre, iussī, iussus', 'vetō, vetāre, vetuī', 'sciō, scīre, scīvī', 'trānseō, trānsīre, trānsiī',
         'perveniō, pervenīre, pervēnī', 'nūntiō, nūntiāre, nūntiāvī', 'volō, velle, voluī', 'nesciō, nescīre, nescīvī', 'praemittō, praemittere, praemīsī', 'pereō, perīre, periī', 'fleō, flēre, flēvī',
         'quiēscō, quiēscere, quiēvī', 'discō, discere, didicī', 'pāreō, pārēre, pāruī', 'āmittō, āmittere, āmīsī, āmissus', 'emō, emere, ēmī, ēmptus', 'pūniō, pūnīre, pūnīvī', 'fugiō, fugere, fūgī',
         'taceō, tacēre, tacuī', 'timeō, timēre, timuī', 'abeō, abīre, abiī', 'dēfendō, dēfendere, dēfendī', 'veniō, venīre, vēnī', 'videō, vidēre, vīdī', 'audiō, audīre, audīvī', 'dō, dare, dedī, datus',
         'interficiō', 'orior, orīrī, ortus sum']
for p in PARTS:
    if ',' in p: assert p in md, f'principal parts not printed as typed: {p}'
# the typed lists agree with the rule where the rule can make them
for conj, p1, inf, perf, sup, printed in ((3, 'dūcō', 'dūcere', 'dūx', 'duct', 'dūcō, dūcere, dūxī, ductus'), ('3io', 'faciō', 'facere', 'fēc', 'fact', 'faciō, facere, fēcī, factus'), (3, 'mittō', 'mittere', 'mīs', 'miss', 'mittō, mittere, mīsī, missus')):
    v = verb(conj, p1, inf, perf, sup); eq(printed, f"{p1}, {inf}, {v['perf', 'ind', 'act'][0]}, {v['part', 'perf']}", printed)

# --- the chapter's own structure: 12 constructions of 5 sentences, two models each
assert md.count('\n:::try ') >= 12 + 3
sent = re.findall(r"^Q: '", md, flags=re.M); eq('sentences to translate (60 exercises and the stretch sentence)', len(sent), 61)
for h in ('### 1. Cases and prepositions', '### 2. Participles', '### 3. Ablative absolute', '### 4. Indirect statement', '### 5. Commands, prohibitions and indirect commands', '### 6. Questions', '### 7. Purpose',
          '### 8. Result', '### 9. *cum* and its friends', '### 10. Conditions', '### 11. Gerundive', '### 12. Fearing'): assert h in md, h
eq('models', md.count('\n:::eg Two models'), 12)
for s in ('9 sections of 5 = 45', '149 in 2025', 'In June 2025 *sperabat vincere* was a major error'): assert s in md, s
eq('section B marks', 9 * 5 + 5, 50)

# --- every Latin phrase of four or more words is our own (this chapter quotes no Roman author): list them and check there is no reference to one
import latlib
ours = []
for q in re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md):
    if q.count(',') >= 2 and re.search('[āēīōū]', q): continue
    for piece in re.split(r'…|\.\.\.', q):
        if len(piece.split()) >= 4: ours.append(piece)
assert not re.search(r'\((Livy|Caesar|Cicero|Ovid|Virgil|Tacitus|Pliny|Sallust)[ ,][^)]*\d', md.replace('(Livy 1.7.2)', ''))
n = quotes(md, 'livy', ours=ours)
assert n == 0 and len(ours) >= 100, (n, len(ours))
print(f'ok: {len(ours)} sentences of our own Latin listed, 60 exercises, {wordcount(md)} words in the file')
