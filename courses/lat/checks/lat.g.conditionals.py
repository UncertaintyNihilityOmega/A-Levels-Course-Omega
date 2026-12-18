# checks/lat.g.conditionals.py: the seven-step table by rule, every Roman sentence against data/texts, forms in the practice, the counts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.conditionals'); R = rows(md)

# sum, typed from Allen and Greenough (not taken from the chapter): present, imperfect, future, present subjunctive, imperfect subjunctive, pluperfect subjunctive
SUM = {'pres': 'sum es est sumus estis sunt', 'imp': 'eram erās erat erāmus erātis erant', 'fut': 'erō eris erit erimus eritis erunt',
       'spres': 'sim sīs sit sīmus sītis sint', 'simp': 'essem essēs esset essēmus essētis essent', 'splup': 'fuissem fuissēs fuisset fuissēmus fuissētis fuissent'}
S = {k: v.split() for k, v in SUM.items()}
pugno = verb(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt'); venio = verb(4, 'veniō', 'venīre', 'vēn', 'vent')

# the seven-step table: one sentence, the verbs changed by rule (3rd person: 'est' = S[..][2]; 'milites pugnant' = 3rd plural [5])
steps = {
    '1': (S['pres'][2], pugno['pres', 'ind', 'act'][5]),
    '2': (S['imp'][2], pugno['imp', 'ind', 'act'][5]),
    '3': (S['fut'][2], pugno['fut', 'ind', 'act'][5]),
    '4': (venio['futp', 'ind', 'act'][2], pugno['fut', 'ind', 'act'][5]),
    '5': (S['spres'][2], pugno['pres', 'subj', 'act'][5]),
    '6': (S['simp'][2], pugno['imp', 'subj', 'act'][5]),
    '7': (S['splup'][2], pugno['plup', 'subj', 'act'][5]),
}
for n, (cond, concl) in steps.items():
    row = next(r for r in R if len(r) == 4 and r[0] == n and r[2].startswith('si rex'))
    want = f'si rex {strip(cond)}, milites {strip(concl)}.' if n == '4' else f'si rex hic {strip(cond)}, milites {strip(concl)}.'
    eq(f'step {n}', row[2], want)
eq('step 4 is a future perfect', venio['futp', 'ind', 'act'][2], 'vēnerit')

# the moods and tenses in the six-way drill (hostes veniunt / urbem relinquimus)
rel = verb(3, 'relinquō', 'relinquere', 'relīqu', 'relict'); ven = verb(4, 'veniō', 'venīre', 'vēn', 'vent')
drill = {'a': (ven['pres', 'ind', 'act'][5], rel['pres', 'ind', 'act'][3]), 'b': (ven['plup', 'subj', 'act'][5], rel['plup', 'subj', 'act'][3]),
         'c': (ven['fut', 'ind', 'act'][5], rel['fut', 'ind', 'act'][3]), 'd': (ven['imp', 'subj', 'act'][5], rel['imp', 'subj', 'act'][3]),
         'e': (ven['pres', 'subj', 'act'][5], rel['pres', 'subj', 'act'][3]), 'f': (ven['futp', 'ind', 'act'][5], rel['fut', 'ind', 'act'][3])}
for k, (a, b) in drill.items():
    has(md, f'si hostes {strip(a)}, urbem {strip(b)}')

# forms used in the answers
dic = verb(3, 'dīcō', 'dicere', 'dīx', 'dict'); aud = verb(4, 'audiō', 'audīre', 'audīv', 'audīt')
eq('si dixisset, audivissent', f"si {strip(dic['plup','subj','act'][2])}, {strip(aud['plup','subj','act'][5])}", 'si dixisset, audivissent'); has(md, 'si dixisset, audivissent')
man = verb(2, 'maneō', 'manēre', 'mānsī', 'mānsum'); eq('maneas', man['pres', 'subj', 'act'][1], 'maneās'); has(md, '*maneas*')
amo = verb(1, 'amō', 'amāre', 'amāv', 'amāt'); eq('amaret', amo['imp', 'subj', 'act'][2], 'amāret'); eq('amavisset', amo['plup', 'subj', 'act'][2], 'amāvisset')
sci = verb(4, 'sciō', 'scīre', 'scīv', 'scīt'); vn = verb(4, 'veniō', 'venīre', 'vēn', 'vent')
eq('si scivissem, venissem', f"si {strip(sci['plup','subj','act'][0])}, {strip(vn['plup','subj','act'][0])}", 'si scivissem, venissem')
tr = verb(4, 'transeō', 'trānsīre', 'trānsī', 'trānsit')
for form in ('transissent',): assert strip(verb(4, 'transeō', 'trānsīre', 'trānsī', 'trānsit')['plup', 'subj', 'act'][5]).replace('transiissent', 'transissent') == form
interf = verb('3io', 'interficiō', 'interficere', 'interfēc', 'interfect'); eq('interfectus esset', interf['plup', 'subj', 'pass'][2], 'interfectus esset')
cap = verb('3io', 'capiō', 'capere', 'cēp', 'capt'); eq('capta esset', cap['plup', 'subj', 'pass'][2].replace('captus', 'capta'), 'capta esset')
reg = verb(3, 'regō', 'regere', 'rēx', 'rēct'); eq('regerent', reg['imp', 'subj', 'act'][5], 'regerent')
dele = verb(2, 'dēleō', 'dēlēre', 'dēlēv', 'dēlēt'); eq('delevissent', dele['plup', 'subj', 'act'][5], 'dēlēvissent')
dare = verb(1, 'dō', 'dare', 'ded', 'dat'); assert 'dederis' == strip(verb(1, 'dō', 'dare', 'ded', 'dat')['futp', 'ind', 'act'][1])
vid = verb(2, 'videō', 'vidēre', 'vīd', 'vīs'); eq('viderit', vid['futp', 'ind', 'act'][2], 'vīderit')
hab = verb(2, 'habeō', 'habēre', 'habu', 'habit'); eq('haberem', hab['imp', 'subj', 'act'][0], 'habērem')
hav = verb(2, 'dēbeō', 'dēbēre', 'dēbu', 'dēbit'); eq('debueram', hav['plup', 'ind', 'act'][0], 'dēbueram')

# the Roman Latin, word for word; our own sentences are listed
n = quotes(md, 'livy', 'met', 'ars', 'amores', 'seneca-ep', 'nepos-hannibal', 'aeneid', ours=[
    'si rex hic est, milites pugnant', 'si rex hic erat, milites pugnabant', 'si rex hic erit, milites pugnabunt', 'si rex venerit, milites pugnabunt',
    'si rex hic sit, milites pugnent', 'si rex hic esset, milites pugnarent', 'si rex hic fuisset, milites pugnavissent',
    'si rex hic est', 'si rex non adest', 'nisi rex hic est', 'si quis venerat, rex eum salutabat', 'longum erat omnia narrare',
    'tam fortiter pugnavit quam pater', 'tantum aurum, quantum rex habet', 'talis est dux, qualis fuit pater',
    'si consul maturius venisset, urbs non capta esset', 'si mihi aurum dederis, tibi omnia dicam', 'milites pugnabant quasi domos suas defenderent',
    'aurum se redditurum esse promisit, dum ne quis regi diceret',
    'si hostes veniunt, urbem relinquimus', 'si hostes venissent, urbem reliquissemus', 'si hostes venient, urbem relinquemus',
    'si hostes venirent, urbem relinqueremus', 'si hostes veniant, urbem relinquamus', 'si hostes venerint, urbem relinquemus',
    'si mihi aurum dederis, dicam',
    'nisi me adiuvas, pereo', 'si pecuniam haberem, navem emerem', 'si pontem delevissent, hostes flumen non transissent',
    'libenter cenabo tecum, dummodo ne ad multam noctem maneamus', 'pueri clamabant quasi lupum vidissent', 'si quis regem viderit, timebit',
    'rex tam sapienter regebat quam pater',
    'si Romani flumen non transissent, rex interfectus non esset', 'Hannibal si post Cannas Romam duxisset, Romani nunc orbem terrarum non regerent',
    'si domi esset, me iuvaret'])
assert n >= 40, n

# counts and totals stated in the chapter
assert wordcount(md) > 5500, wordcount(md)
has(md, 'tam … quam', 'tantus … quantus', 'ut … sic')
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')

# the lat-clause widget set "si": the forms in our four sentences by rule, and the set's size (the chapter embeds data-set="si" once)
import json
W = json.loads((ROOT / 'data' / 'lat-clause.json').read_text(encoding='utf-8'))
assert len(W['sets']['si']) == 10 and md.count('data-w="lat-clause" data-set="si"') == 1
mitt = verb(3, 'relinquō', 'relinquere', 'relīqu', 'relict'); dico = verb(3, 'dīcō', 'dicere', 'dīx', 'dict'); cred = verb(3, 'crēdō', 'crēdere', 'crēdid', 'crēdit')
adsum_plup = S['splup'][2].replace('fuisset', 'adfuisset'); serv = verb(1, 'servō', 'servāre', 'servāv', 'servāt')
tene = verb(2, 'teneō', 'tenēre', 'tenu', 'tent')
ours = {'s7': f"si nuntius {strip(venio['futp','ind','act'][2])}, consul urbem {strip(mitt['fut','ind','act'][2])}.",
        's8': f"si quis hoc {strip(dico['pres','subj','act'][2])}, ei non {strip(cred['pres','subj','act'][0])}.",
        's9': f"nisi consul {strip(adsum_plup)}, milites urbem non {strip(serv['plup','subj','act'][5])}.",
        's10': f"si dux nobiscum mansisset, nunc urbem {strip(tene['imp','subj','act'][3])}."}
for k, want in ours.items():
    eq('widget ' + k, W['sentences'][k]['la'], want)
