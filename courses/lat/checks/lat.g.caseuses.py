# checks/lat.g.caseuses.py: every example phrase against the declension rules, the locative table, every Roman sentence against data/texts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.g.caseuses'); R = rows(md)

def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]

# the four tables of uses, with the number of rows each should have
H = ['Use', 'Test question', 'Example', 'English']
ACC, GEN, DAT, ABL = after(H, 8, 0), after(H, 12, 1), after(H, 9, 2), after(H, 15, 3)
assert [len(t) for t in (ACC, GEN, DAT, ABL)] == [8, 12, 9, 15]
assert [r[0] for r in ACC][:3] == ['direct object', 'motion towards', 'time how long'] and [r[0] for r in ABL][0] == 'means (instrument)'

# the examples: every noun and adjective in the right case, by rule (macrons removed, as in a sentence)
n_ = lambda *a, **k: noun(*a, **k)
CHECKS = [  # (paradigm, key, expected form as printed)
 (n_('lupa', 'lupae', 'f'), ('sg', 'acc'), 'lupam'), (n_('Rōma', 'Rōmae', 'f'), ('sg', 'acc'), 'Romam'), (n_('annus', 'annī', 'm'), ('pl', 'acc'), 'annos'),
 (n_('mīlle', 'mīlis', 'n', istem=True) if False else n_('mīlitārium', 'mīlitāriī', 'n'), ('pl', 'acc'), 'militaria'),
 (n_('cōnsul', 'cōnsulis', 'm'), ('sg', 'acc'), 'consulem'), (n_('sententia', 'sententiae', 'f'), ('sg', 'acc'), 'sententiam'), (n_('Brūtus', 'Brūtī', 'm'), ('sg', 'acc'), 'Brutum'),
 (n_('genū', 'genūs', 'n'), ('sg', 'acc'), 'genu'), (n_('ripa', 'ripae', 'f'), ('pl', 'acc'), 'ripas'), (n_('novum', 'novī', 'n'), ('sg', 'gen'), 'novi'),
 (n_('Rōmānus', 'Rōmānī', 'm'), ('pl', 'gen'), 'Romanorum'), (n_('virtūs', 'virtūtis', 'f'), ('sg', 'gen'), 'virtutis'), (n_('scelus', 'sceleris', 'n'), ('sg', 'gen'), 'sceleris'),
 (n_('honor', 'honōris', 'm'), ('pl', 'gen'), 'honorum'), (n_('prōditiō', 'prōditiōnis', 'f'), ('sg', 'gen'), 'proditionis'), (n_('poena', 'poenae', 'f'), ('sg', 'gen'), 'poenae'),
 (n_('pater', 'patris', 'm'), ('sg', 'gen'), 'patris'), (n_('puer', 'puerī', 'm'), ('sg', 'dat'), 'puero'), (n_('cīvis', 'cīvis', 'm', istem=True), ('pl', 'dat'), 'civibus'),
 (n_('exercitus', 'exercitūs', 'm'), ('sg', 'dat'), 'exercitui'), (n_('patria', 'patriae', 'f'), ('sg', 'dat'), 'patriae'), (n_('auxilium', 'auxiliī', 'n'), ('sg', 'abl'), 'auxilio'),
 (n_('socius', 'sociī', 'm'), ('sg', 'dat'), 'socio'),(n_('gladius', 'gladiī', 'm'), ('sg', 'abl'), 'gladio'), (n_('hostis', 'hostis', 'm', istem=True), ('pl', 'abl'), 'hostibus'),
 (n_('murmur', 'murmuris', 'n'), ('sg', 'abl'), 'murmure'), (n_('diēs', 'diēī', 'm'), ('sg', 'abl'), 'die'), (n_('biduum', 'biduī', 'n'), ('sg', 'abl'), 'biduo'),
 (n_('aciēs', 'aciēī', 'f'), ('sg', 'abl'), 'acie'), (n_('commodum', 'commodī', 'n'), ('pl', 'abl'), 'commodis'), (n_('urbs', 'urbis', 'f', istem=True), ('sg', 'abl'), 'urbe'),
 (n_('pater', 'patris', 'm'), ('sg', 'abl'), 'patre'), (n_('virtūs', 'virtūtis', 'f'), ('sg', 'abl'), 'virtute'), (n_('metus', 'metūs', 'm'), ('sg', 'abl'), 'metu'),
 (n_('dea', 'deae', 'f'), ('sg', 'abl'), 'dea'), (n_('pēs', 'pedis', 'm'), ('pl', 'abl'), 'pedibus'),
 (n_('Baccus', 'Baccī', 'm'), ('sg', 'abl'), 'Bacco'), (n_('Apollō', 'Apollinis', 'm'), ('sg', 'abl'), 'Apolline'), (n_('catēna', 'catēnae', 'f'), ('pl', 'abl'), 'catenis'),
 (n_('fidēs', 'fideī', 'f'), ('sg', 'abl'), 'fide'), (n_('coniectūra', 'coniectūrae', 'f'), ('sg', 'abl'), 'coniectura'), (n_('victōria', 'victōriae', 'f'), ('sg', 'abl'), 'victoria'),
 (n_('gaudium', 'gaudiī', 'n'), ('sg', 'abl'), 'gaudio'), (n_('terror', 'terrōris', 'm'), ('sg', 'abl'), 'terrore'), (n_('tumultus', 'tumultūs', 'm'), ('sg', 'abl'), 'tumultu'),
 (n_('concursus', 'concursūs', 'm'), ('sg', 'nom'), 'concursus'), (n_('populus', 'populī', 'm'), ('sg', 'gen'), 'populi'), (n_('fīlius', 'fīliī', 'm'), ('sg', 'gen'), 'filii'),
 (n_('conspectus', 'conspectūs', 'm'), ('sg', 'acc'), 'conspectum'), (n_('mors', 'mortis', 'f', istem=True), ('sg', 'nom'), 'mors'), (n_('clādēs', 'clādis', 'f', istem=True), ('sg', 'gen'), 'cladis'),
 (n_('nūntius', 'nūntiī', 'm'), ('sg', 'acc'), 'nuntium'), (n_('forum', 'forī', 'n'), ('sg', 'acc'), 'forum'), (n_('legiō', 'legiōnis', 'f'), ('sg', 'acc'), 'legionem'),
 (n_('hōra', 'hōrae', 'f'), ('pl', 'abl'), 'horis'), (n_('timor', 'timōris', 'm'), ('sg', 'abl'), 'timore'), (n_('pecūnia', 'pecūniae', 'f'), ('sg', 'acc'), 'pecuniam'),
 (n_('cīvis', 'cīvis', 'm', istem=True), ('pl', 'dat'), 'civibus'), (n_('frūmentum', 'frūmentī', 'n'), ('sg', 'acc'), 'frumentum'), (n_('iūstitia', 'iūstitiae', 'f'), ('sg', 'abl'), 'iustitia'),
 (n_('laus', 'laudis', 'f'), ('sg', 'abl'), 'laude'), (n_('benignitās', 'benignitātis', 'f'), ('sg', 'abl'), 'benignitate'), (n_('amicus', 'amicī', 'm'), ('sg', 'voc'), 'amice'),
 (n_('rēgīna', 'rēgīnae', 'f'), ('sg', 'voc'), 'regina'), (n_('Mārcus', 'Mārcī', 'm'), ('sg', 'voc'), 'Marce'), (n_('mīles', 'mīlitis', 'm'), ('sg', 'abl'), 'milite'),
 (n_('mīles', 'mīlitis', 'm'), ('pl', 'abl'), 'militibus'), (n_('cīvis', 'cīvis', 'm', istem=True), ('pl', 'gen'), 'civium'), (n_('annus', 'annī', 'm'), ('sg', 'acc'), 'annum'),
 (n_('annus', 'annī', 'm'), ('sg', 'abl'), 'anno'), (n_('annus', 'annī', 'm'), ('pl', 'abl'), 'annis'), (n_('frāter', 'frātris', 'm'), ('sg', 'nom'), 'frater')]
for pg, key, want in CHECKS:
    got = strip(pg[key]); assert got == strip(want), f'{key}: rule gives {got}, chapter says {want}'
# the words that the tables print must really be there
for w in ('lupam videt', 'Romam redit', 'tres annos regnavit', 'milia passuum trecenta', 'Brutum consulem creant', 'nuda genu', 'ripas Tiberis', 'nihil novi', 'milia Romanorum', 'vir magnae virtutis', 'magni facere',
          'amor patris', 'plenum sceleris', 'oblitus honorum', 'librum puero dat', 'civibus parcit', 'exercitui praeest', 'sunt mihi nymphae', 'patriae vixit', 'mihi subduci', 'auxilio esse', 'mihi eundum est',
          'deo similis', 'magno cum murmure', 'nono die', 'in acie', 'carere commodis', 'fortior patre', 'multo maior', 'vir magna virtute', 'natus dea', 'magno emptum', 'pedibus aeger'): assert w in md, w

# the locative table, by rule: 1st and 2nd declension locative = genitive, 3rd = ablative, plural = ablative
LT = after(['Place', 'to', 'from', 'at'], 7)
rom, ath, car, cor, hum = noun('Rōma', 'Rōmae', 'f'), noun('Athēna', 'Athēnae', 'f'), noun('Carthāgō', 'Carthāginis', 'f'), noun('Corinthus', 'Corinthī', 'f'), noun('humus', 'humī', 'f')
ath_pl = {k: v for k, v in noun('Athēna', 'Athēnae', 'f').items()}
want = [['Rōma', rom['sg', 'acc'], rom['sg', 'abl'], rom['sg', 'gen']], ['Athēnae', ath_pl['pl', 'acc'], ath_pl['pl', 'abl'], ath_pl['pl', 'abl']],
        ['Carthāgō', car['sg', 'acc'], car['sg', 'abl'], car['sg', 'abl']], ['Corinthus', cor['sg', 'acc'], cor['sg', 'abl'], cor['sg', 'gen']],
        ['domus', 'domum', 'domō', 'domī'], ['rūs', 'rūs', 'rūre', 'rūrī'], ['humus', hum['sg', 'acc'], hum['sg', 'abl'], hum['sg', 'gen']]]
eq('locative table', LT, want)
for w in ('Rōmae', 'Corinthī', 'domī', 'rūrī', 'humī', 'bellī', 'mīlitiae', 'vesperī', 'Athēnīs', 'Gadibus', 'Carthāgine'): has(md, w)

# the two analysis tables of the passage
A2 = after(['Word', 'Case', 'Use', 'Test question'], 9, 0); A4 = after(['Word', 'Case', 'Use', 'Test question'], 8, 1)
eq('section 2 words', [r[0] for r in A2], ['Romae', 'nuntium', 'cladis', 'eius', 'terrore', 'tumultu', 'concursus', 'forum', 'populi'])
eq('section 4 words', [r[0] for r in A4], ['cui', 'mors', 'fili', 'domi', 'conspectum', 'filii', 'gaudio', 'nimio'])
eq('cases 2', [r[1] for r in A2], ['locative', 'accusative', 'genitive', 'genitive', 'ablative', 'ablative', 'nominative', 'accusative', 'genitive'])
eq('cases 4', [r[1] for r in A4], ['dative', 'nominative', 'genitive', 'locative', 'accusative', 'genitive', 'ablative', 'ablative'])
assert adj('nimius', 'nimia', 'nimium')['sg', 'abl', 'n'] == 'nimiō' and noun('Rōma', 'Rōmae', 'f')['sg', 'gen'] == 'Rōmae'

# the decision table and the table of words with the ablative
D = after(['Ask', 'If yes, it is', 'Clue'], 14); assert D[0][1] == 'ablative absolute' and D[-1][1] == 'respect'
W = after(['Word', 'Meaning', 'Example'], 5); assert [r[0] for r in W][:3] == ['dignus, indignus', 'frētus', 'contentus']

# the Livy passage in four sections, then every Roman phrase
L = text('livy')
for ref, start in (('22.7.1', 'haec est nobilis ad Trasumennum pugna'), ('22.7.6', 'Romae ad primum nuntium cladis eius'), ('22.7.13', 'unam in ipsa porta sospiti filio')): assert L[ref].startswith(start), ref
assert 'alteram, cui mors fili falso nuntiata erat' in L['22.7.13'] and text('met')['3.103'].startswith('vipereos dentes')
n = quotes(md, 'livy', 'met', 'caesar-bg', 'catiline', 'aeneid', 'nepos-hannibal', 'roscius', 'sallust-cat', ours=[
    'urbs ab hostibus capta est', 'magister pueros grammaticam docet', 'ad-, ante-, con-, in-, inter-, ob-, post-, prae-, sub-, super-', 'Caesar tres cohortes praesidio reliquit',
    'Romam, Roma, Romae; domum, domo, domi', 'Romae rex civibus frumentum dedit; tres annos magna iustitia regnavit; cives gaudii pleni domi manserunt.',
    'Caesar legionem duabus horis ad flumen duxit.', 'rex filio magnam pecuniam dedit.', 'milites magno cum timore domum redierunt.', 'est mihi frater, vir magnae virtutis.',
    'dux gladio hostem occidit et patriae vixit.', 'Athenis tres annos mansit.', 'pueri patri parebant et consuli credebant.', 'regina hac laude digna erat.',
    'Athenis decem annos rex civibus frumentum magna benignitate dedit.', 'sunt mihi duo fratres', 'Romae, Corinthi, domi, ruri, humi'])
assert n >= 25, n
wc = wordcount(md); assert 5500 < wc < 12000, wc
print(f'ok: {n} Roman phrases checked, {wc} words in the file')
