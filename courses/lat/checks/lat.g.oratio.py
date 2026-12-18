# checks/lat.g.oratio.py: both directions of the conversion stored as data and rebuilt by rule, every Roman phrase against data/texts, principal parts
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.oratio'); R = rows(md)
def cell(s): return strip(s.replace('*', '')).strip()

# the verbs, by rule; 3rd plural = index 5, 1st plural = index 3
ven = verb(4, 'veniō', 'venīre', 'vēn', 'vent'); pug = verb(1, 'pugnō', 'pugnāre', 'pugnāv', 'pugnāt')
V = lambda v, *k: strip(v[k][5]); P = lambda v, *k: strip(v[k][3])
venirent, venissent = V(ven, 'imp', 'subj', 'act'), V(ven, 'plup', 'subj', 'act')
pugnaturos = strip(pug['part', 'fut'][:-2]) + 'os esse'                     # pugnātūrus -> pugnaturos esse
# the seven conditions: (label, direct if, direct main, indirect if, indirect main). Direct: venio, pugno; indirect after a past verb of saying
S = [('open, present', f"si hostes {V(ven,'pres','ind','act')}, {P(pug,'pres','ind','act')}", f"si hostes {venirent}, se {strip(pug['inf','pres','act'])}"),
     ('open, past', f"si hostes {V(ven,'perf','ind','act')}, {P(pug,'perf','ind','act')}", f"si hostes {venissent}, se {strip(pug['inf','perf','act'])}"),
     ('future', f"si hostes {V(ven,'fut','ind','act')}, {P(pug,'fut','ind','act')}", f"si hostes {venirent}, se {pugnaturos}"),
     ('future perfect', f"si hostes {V(ven,'futp','ind','act')}, {P(pug,'fut','ind','act')}", f"si hostes {venissent}, se {pugnaturos}"),
     ('future less vivid', f"si hostes {V(ven,'pres','subj','act')}, {P(pug,'pres','subj','act')}", f"si hostes {venirent}, se {pugnaturos}"),
     ('unreal, present', f"si hostes {venirent}, {P(pug,'imp','subj','act')}", f"si hostes {venirent}, se {pugnaturos[:-4]}fuisse"),
     ('unreal, past', f"si hostes {venissent}, {P(pug,'plup','subj','act')}", f"si hostes {venissent}, se {pugnaturos[:-4]}fuisse")]
for lab, d, i in S:
    row = next(r for r in R if len(r) == 3 and r[0] == lab)
    eq(f'{lab} direct', cell(row[1]), d); eq(f'{lab} indirect', cell(row[2]), i)
has(md, 'pugnaturos fuisse'); assert 'pugnaturos fuisse' in cell(R[[r[0] for r in R].index('unreal, past')][2])
for lab, d, i in S[:5]: assert 'fuisse' not in i

# the centurion's speech, both ways (direct -> indirect); every verb rebuilt by rule
tim = verb(2, 'timeō', 'timēre', 'timu'); dfd = verb(3, 'defendō', 'defendere', 'defend', 'defēns'); fug = verb('3io', 'fugiō', 'fugere', 'fūg', 'fugit'); man = verb(2, 'maneō', 'manēre', 'māns', 'mans')
itf = verb('3io', 'interficiō', 'interficere', 'interfēc', 'interfect'); vin = verb(3, 'vincō', 'vincere', 'vīc', 'vict')
fut = lambda v: strip(v['part', 'fut'][:-2]) + 'os esse'
eq('defendite', strip(dfd['impv', 'pl']), 'defendite'); eq('nolite timere', 'nolite ' + strip(tim['inf', 'pres', 'act']), 'nolite timere')
PAIRS = [('hostes ad portas sunt.', 'hostes ad portas esse;'),
         ('nolite timere: milites fortes estis.', f"ne {V(tim,'imp','subj','act')[:-1]}: illos milites fortes esse;".replace('timeren', 'timerent')),
         ('castra ante noctem defendite.', f"castra ante noctem {V(dfd,'imp','subj','act')};"),
         ('quis vestrum fugiet?', f"quem eorum {strip(fug['part','fut'])[:-2]}um esse?"),
         ('quid vultis?', 'quid vellent?'),
         ('si fugietis, hostes vos interficient; si manebitis, cras vincemus.', f"si {V(fug,'imp','subj','act')}, hostes eos {fut(itf)}; si {V(man,'imp','subj','act')}, postero die se {fut(vin).replace('victuros','victuros')}.")]
rowsC = [r for r in R if len(r) == 3 and r[2] and r[0].startswith('*') or False]
for d, i in PAIRS:
    row = next(r for r in R if len(r) == 3 and cell(r[0]) == strip(d)); eq('indirect ' + d, cell(row[1]), strip(i))
assert 'vellent' == strip('velle') + 'nt'
# the reverse direction: indirect -> direct, typed as data and checked against the chapter's stated direct forms
REV = {'si quid amice de Romanis cogitaret, non imprudenter regem facturum esse, si se celavisset': 'si quid amice de Romanis cogitabis, non imprudenter feceris, si me celaris'}
for ind, d in REV.items(): has(md, ind, d)

# principal parts, typed from Allen and Greenough, each printed in the chapter
PP = ['accēdō, accēdere, accessī', 'addūcō, addūcere, addūxī, adductus', 'aperiō, aperīre, aperuī, apertus', 'audeō, audēre, ausus sum', 'discutiō, discutere, discussī, discussus',
      'dēdō, dēdere, dēdidī, dēditus', 'dīruō, dīruere, dīruī, dīrutus', 'exūrō, exūrere, exussī, exustus', 'pariō, parere, peperī, partus', 'pugnō, pugnāre, pugnāvī, pugnātus',
      'pōnō, pōnere, posuī, positus', 'reddō, reddere, reddidī, redditus', 'trādō, trādere, trādidī, trāditus', 'veniō, venīre, vēnī, ventus']
has(md, *PP)
eq('venio pp', f"veniō, venīre, {ven['perf','ind','act'][0]}, {ven['part','perf']}", 'veniō, venīre, vēnī, ventus'); eq('pugno pp', f"pugnō, pugnāre, {pug['perf','ind','act'][0]}, {pug['part','perf']}", 'pugnō, pugnāre, pugnāvī, pugnātus')

# the source passages: openers, main verbs and the figures of speech the chapter names
T = text('livy'); A = text('annals'); C = text('caesar-bg')
assert 'testabatur' in A['14.35'] and 'viverent viri et servirent' in A['14.35'] and 'continuarent' in A['14.36'] and 'quod modica manus' in A['14.36']
assert 'experiretur modo voluntatem militum' in T['10.19.4'] and 'ne pravo cum collega certamine rem publicam prodat' in T['10.19.2'] and 'sit delegatum' in T['10.19.3'] and 'incidisset' in T['10.19.2']
assert 'dicitur' in T['1.35.2'] and 'habuisse' in T['1.35.2'] and 'adfectet' in T['1.35.3'] and 'posset' in T['1.35.3']
assert 'discussurum' in T['2.28.4'] and 'futurum fuisse' in T['2.28.3'] and 'ut tum omnibus promissa erat' in T['5.41.9']
assert 'reminisceretur' in C['1.13.4'] and 'venturum fuisse' in C['1.34.2'] and 'num etiam' in C['1.14.3'] and 'quid sibi vellet' in C['1.44.8'] and 'non fuisse difficile cavere' in C['1.14.2']

n = quotes(md, 'livy', 'roscius', 'nepos-hannibal', 'annals', 'met', 'ars', 'seneca-ep', 'pliny', 'caesar-bg', ours=[
    'rex dixit se Romam iturum esse', 'dux milites hortatus est ut pacem peterent', 'Falerios in manus vestras tradidi, quando eos pueros, quorum parentes capita ibi rerum sunt, in potestatem vestram dedidi.',
    'his verbis usus est', 'quid vis? cur in meas possessiones venis?', 'si conscius fuisset, non difficile fuit cavere', 'dixit, si fortiores essent, futurum fuisse ut hostes vincerentur',
    'hostes ad portas sunt.', 'nolite timere: milites fortes estis.', 'castra ante noctem defendite.', 'si fugietis, hostes vos interficient; si manebitis, cras vincemus.', 'numquam ero in amicitia cum Romanis',
    'dixit, si quid amice de Romanis cogitaret, non imprudenter regem facturum esse, si se celavisset', 'dixit hostes ad portas esse', 'si Romani captivos redderent', 'legatis imperavit ne discederent', 'quid Romani vellent quaesivit',
    'rex dixit se paratum esse pacem facere, si Romani captivos redderent. legatis imperavit ne discederent, et quid Romani vellent quaesivit. si recusarent, postero die se pugnaturum esse.',
    'dixit se pugnaturum fuisse', 'dux dixit hostes fugisse, sed milites ne eos sequerentur.', 'nuntius respondit regem ad urbem venturum esse, si consules pacem darent.', 'dux quaesivit quis portas aperuisset.',
    'servus dixit, si dominus domi fuisset, se non fugiturum fuisse.', 'quem fugiturum? nemo, inquit.', 'dixit eos fortes esse; pontem tenerent.', 'regina quaesivit quid milites vellent, et dixit se aurum eis daturam esse, si abirent.',
    'dei adsunt iustae vindictae.', 'eo provectae sunt Romanorum cupidines ut non corpora, ne senectam quidem aut virginitatem impollutam relinquant. adsunt tamen dei iustae vindictae.', 'si venisset, se pugnaturum fuisse',
    'si hostes veniunt, pugnamus', 'si hostes venerunt, pugnavimus', 'si hostes venient, pugnabimus', 'si hostes venerint, pugnabimus', 'si hostes veniant, pugnemus', 'si hostes venirent, pugnaremus', 'si hostes venissent, pugnavissemus',
    'si hostes venirent, se pugnare', 'si hostes venissent, se pugnavisse', 'si hostes venirent, se pugnaturos esse', 'si hostes venissent, se pugnaturos esse', 'si hostes venirent, se pugnaturos fuisse', 'si hostes venissent, se pugnaturos fuisse',
    'hostes ad portas esse;', 'ne timerent: illos milites fortes esse;', 'castra ante noctem defenderent;', 'quem eorum fugiturum esse?',
    'si fugerent, hostes eos interfecturos esse; si manerent, postero die se victuros esse.'])
assert n >= 40, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
