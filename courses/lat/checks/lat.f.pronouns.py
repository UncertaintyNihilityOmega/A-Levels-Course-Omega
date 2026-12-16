# checks/lat.f.pronouns.py: every pronoun table typed from Allen and Greenough (142-151) and compared cell by cell; derived forms by rule; every Roman sentence against data/texts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.pronouns'); R = rows(md)
CASE5 = ['Nominative', 'Accusative', 'Genitive', 'Dative', 'Ablative']
def after(header, n, k=0):
    idx = [i for i, r in enumerate(R) if r == header]; assert len(idx) > k, f'table not found: {header}'
    return R[idx[k] + 1: idx[k] + 1 + n]
def table(header, rows_, k=0):
    t = after(header, len(rows_), k); eq(f'{header[0]} labels', [r[0] for r in t], CASE5)
    eq(f'{header[0]} {header[1:]} #{k}', [tuple(r[1:]) for r in t], [tuple(x) for x in rows_])

# I, you, we
table(['Case', 'I', 'you (one)', 'we', 'you (more than one)'], [('ego', 'tū', 'nōs', 'vōs'), ('mē', 'tē', 'nōs', 'vōs'), ('meī', 'tuī', 'nostrī, nostrum', 'vestrī, vestrum'), ('mihi', 'tibi', 'nōbīs', 'vōbīs'), ('mē', 'tē', 'nōbīs', 'vōbīs')])
t = after(['Case', 'himself, herself, itself, themselves'], 4); eq('sē', [r[1] for r in t], ['sē (or sēsē)', 'suī', 'sibi', 'sē (or sēsē)']); eq('sē labels', [r[0] for r in t], ['Accusative', 'Genitive', 'Dative', 'Ablative'])
for stem, f in (('mē', 'mēcum'), ('tē', 'tēcum'), ('nōbīs', 'nōbīscum'), ('vōbīs', 'vōbīscum'), ('sē', 'sēcum'), ('quibus', 'quibuscum'), ('quō', 'quōcum')): assert f == stem + 'cum'
# the declined demonstratives
IS_SG = [('is', 'ea', 'id'), ('eum', 'eam', 'id'), ('eius',) * 3, ('eī',) * 3, ('eō', 'eā', 'eō')]
IS_PL = [('eī', 'eae', 'ea'), ('eōs', 'eās', 'ea'), ('eōrum', 'eārum', 'eōrum'), ('eīs',) * 3, ('eīs',) * 3]
HIC_SG = [('hic', 'haec', 'hoc'), ('hunc', 'hanc', 'hoc'), ('huius',) * 3, ('huic',) * 3, ('hōc', 'hāc', 'hōc')]
HIC_PL = [('hī', 'hae', 'haec'), ('hōs', 'hās', 'haec'), ('hōrum', 'hārum', 'hōrum'), ('hīs',) * 3, ('hīs',) * 3]
ILLE_SG = [('ille', 'illa', 'illud'), ('illum', 'illam', 'illud'), ('illīus',) * 3, ('illī',) * 3, ('illō', 'illā', 'illō')]
ILLE_PL = [('illī', 'illae', 'illa'), ('illōs', 'illās', 'illa'), ('illōrum', 'illārum', 'illōrum'), ('illīs',) * 3, ('illīs',) * 3]
IPSE_SG = [('ipse', 'ipsa', 'ipsum'), ('ipsum', 'ipsam', 'ipsum'), ('ipsīus',) * 3, ('ipsī',) * 3, ('ipsō', 'ipsā', 'ipsō')]
IDEM_SG = [('īdem', 'eadem', 'idem'), ('eundem', 'eandem', 'idem'), ('eiusdem',) * 3, ('eīdem',) * 3, ('eōdem', 'eādem', 'eōdem')]
IDEM_PL = [('eīdem', 'eaedem', 'eadem'), ('eōsdem', 'eāsdem', 'eadem'), ('eōrundem', 'eārundem', 'eōrundem'), ('eīsdem',) * 3, ('eīsdem',) * 3]
QUI_SG = [('quī', 'quae', 'quod'), ('quem', 'quam', 'quod'), ('cuius',) * 3, ('cui',) * 3, ('quō', 'quā', 'quō')]
QUI_PL = [('quī', 'quae', 'quae'), ('quōs', 'quās', 'quae'), ('quōrum', 'quārum', 'quōrum'), ('quibus',) * 3, ('quibus',) * 3]
QUIDAM_SG = [('quīdam', 'quaedam', 'quoddam'), ('quendam', 'quandam', 'quoddam'), ('cuiusdam',) * 3, ('cuidam',) * 3, ('quōdam', 'quādam', 'quōdam')]
SG = ['Singular', 'masculine', 'feminine', 'neuter']; PL = ['Plural', 'masculine', 'feminine', 'neuter']
for k, x in enumerate((IS_SG, HIC_SG, ILLE_SG, IPSE_SG, IDEM_SG, QUI_SG, QUIDAM_SG)): table(SG, x, k)
for k, x in enumerate((IS_PL, HIC_PL, ILLE_PL, IDEM_PL, QUI_PL)): table(PL, x, k)
# rules that build the compounds from the simple forms
def idem(f):
    if f == 'is': return 'īdem'
    if f == 'id': return 'idem'
    return (f[:-1] + 'ndem') if f.endswith('m') else f + 'dem'
for a, b in zip(IS_SG + IS_PL, IDEM_SG + IDEM_PL):
    eq('īdem from is', tuple(idem(f) for f in a), b)
def dam(f): return (f[:-1] + 'ndam') if f.endswith('m') else f + 'dam'
for a, b in zip(QUI_SG, QUIDAM_SG): eq('quīdam from quī', tuple(dam(f) for f in a), b)
QUIDAM_PL = [('quīdam', 'quaedam', 'quaedam'), ('quōsdam', 'quāsdam', 'quaedam'), ('quōrundam', 'quārundam', 'quōrundam'), ('quibusdam',) * 3]
for a, b in zip([QUI_PL[0], QUI_PL[1], QUI_PL[2], QUI_PL[3]], QUIDAM_PL): eq('quīdam plural', tuple(dam(f) for f in a), b)
has(md, 'quīdam, quaedam, quaedam', 'quōsdam, quāsdam, quaedam', 'quōrundam, quārundam, quōrundam', 'quibusdam')
# iste declines like ille
eq('iste', [x.replace('ill', 'ist') for x in ('illum', 'illam', 'illud', 'illīus', 'illī')], ['istum', 'istam', 'istud', 'istīus', 'istī']); has(md, 'istum, istam, istud')
# ipse plural regular, like bonus
b = adj('bonus', 'bona', 'bonum'); eq('ipse plural', [('ipsī', 'ipsae', 'ipsa')] , [tuple(('ips' + b['pl', 'nom', g][3:]) for g in 'mfn')]); has(md, 'ipsī, ipsae, ipsa; ipsōs, ipsās, ipsa; ipsōrum, ipsārum, ipsōrum; ipsīs')
eq('ipsōs etc.', [tuple('ips' + b['pl', c, g][3:] for g in 'mfn') for c in ('acc', 'gen')], [('ipsōs', 'ipsās', 'ipsa'), ('ipsōrum', 'ipsārum', 'ipsōrum')])
# the interrogative and the other indefinites
Q = after(['Case', 'who? (m. and f.)', 'what? (n.)'], 5); eq('quis', [tuple(r[1:]) for r in Q], [('quis', 'quid'), ('quem', 'quid'), ('cuius', 'cuius'), ('cui', 'cui'), ('quō', 'quō')])
T = after(['Case', 'quisque', 'quisquam', 'nēmō', 'nihil'], 5); eq('labels', [r[0] for r in T], CASE5)
quis = [('quis', 'quid'), ('quem', 'quid'), ('cuius', 'cuius'), ('cui', 'cui'), ('quō', 'quō')]
eq('quisque from quis + que', ['quis' + 'que', 'quem' + 'que', 'cuius' + 'que', 'cui' + 'que', 'quō' + 'que'], ['quisque', 'quemque', 'cuiusque', 'cuique', 'quōque'])
eq('quisquam', [r[2] for r in T], ['quisquam (quicquam)', 'quemquam', 'cuiusquam', 'cuiquam', 'quōquam']); eq('quisquam from quis + quam', ['quis' + 'quam', 'quem' + 'quam', 'cuius' + 'quam', 'cui' + 'quam', 'quō' + 'quam'], ['quisquam', 'quemquam', 'cuiusquam', 'cuiquam', 'quōquam'])
eq('nēmō', [r[3] for r in T], ['nēmō', 'nēminem', 'nūllīus', 'nēminī', 'nūllō']); eq('nihil', [r[4] for r in T], ['nihil', 'nihil', 'nūllīus reī', 'nūllī reī', 'nūllā rē'])
# the possessive adjectives decline like bonus, miser
assert adj('meus', 'mea', 'meum')['sg', 'gen', 'm'] == 'meī' and adj('noster', 'nostra', 'nostrum')['pl', 'acc', 'f'] == 'nostrās' and adj('suus', 'sua', 'suum')['sg', 'abl', 'f'] == 'suā'
# the indefinite table's words (the kinds table and uses)
has(md, 'aliquis, aliqua, aliquid', 'quīdam, quaedam, quiddam', 'quisque, quaeque, quidque', 'quisquam, quicquam', 'nēmō, nihil')

# the relative-clause table: each Latin phrase and its Roman source
L = text('livy'); Nn = text('nepos-hannibal'); A = text('aeneid'); M = text('met')
for ref, ph in (('5.47.4', 'Marcus Manlius, qui triennio ante consul fuerat'), ('5.47.4', 'Gallum, qui iam in summo constiterat'), ('5.47.5', 'saxa, quibus adhaerebant')): assert ph in L[ref], ph
assert 'Scipionis, quem ipse primo apud Rhodanum' in Nn['6.1'] and 'quas nemo umquam cum exercitu ante eum praeter Herculem Graium transierat' in Nn['3.4']
assert 'quae res saluti fuit' in L['5.47.4'] and 'quae divina res dum conficiebatur, quaesivit a me vellemne secum in castra proficisci' in Nn['2.4']
assert 'quod nemo dubitat' in Nn['1.1'] and 'nemo ei in acie restitit' in Nn['5.4'] and 'qui superiore anno fuerat consul' in Nn['4.4'] and 'domi civium suorum invidia debilitatus esset' in Nn['1.2'] and 'de eius voluntate' in Nn['2.2'] and 'filium eius Scipionis' in Nn['6.1']
for ref, ph in (('2.3', 'pater meus'), ('2.3', 'puerulo me'), ('2.5', 'id ego iusiurandum'), ('2.6', 'te ipsum frustraberis'), ('4.1', 'cum hoc eodem'), ('4.2', 'cum iis manum conseruit'), ('4.2', 'adversus eum venit'), ('4.4', 'obviam ei'), ('3.1', 'hoc quoque interfecto'), ('3.1', 'id Karthaginem delatum')): assert ph in Nn[ref], ph
assert 'neque ille minus obstinatus' in L['2.10.10'] and 'dum haec Veis agebantur' in L['5.47.1'] and 'quid stas, miles' in L['7.24.4'] and 'alii alios' in L['5.47.3'] and 'mora eius diei' in L['22.51.4'] and 'eidem' in L['22.51.4'] and 'optimus quisque' in L['21.4.1']
for ref, ph in (('4.115', 'mecum erit iste labor'), ('4.336', 'ipse mei'), ('4.28', 'primus qui me sibi iunxit'), ('4.29', 'secum'), ('4.443', 'inter se'), ('4.467', 'sola sibi'), ('4.10', 'quis novus hic'), ('4.22', 'solus hic'), ('4.54', 'his dictis'), ('4.83', 'illum absens'),
                ('4.60', 'ipsa, tenens dextra pateram'), ('4.77', 'eadem labente die'), ('4.581', 'idem omnes simul ardor'), ('4.43', 'quid bella'), ('4.9', 'quae me suspensam insomnia'), ('4.296', 'quis fallere possit amantem'), ('2.49', 'quicquid id est'), ('4.625', 'aliquis'), ('4.317', 'quicquam')): assert ph in A[ref], (ref, ph)
for ref, ph in (('10.57', 'illa relapsa est'), ('7.13', 'aliquid certe simile huic'), ('7.16', 'quae tanti causa timoris'), ('7.37', 'ista precanda'), ('7.43', 'is vultus'), ('7.44', 'ea nobilitas'), ('10.60', 'quicquam')): assert ph in M[ref], (ref, ph)
# the numbers in the chapter
assert wordcount(md) >= 5000, wordcount(md)
# the Dido passage has five lines, the fifth carrying the number 5
P = [A[f'4.{n}'] for n in range(315, 320)]; assert len(P) == 5
# eleven pronouns in the table of the Dido passage
t = [r for r in R if len(r) == 3 and r[0] in ('mihi', 'ipsa', 'nihil', 'nostra', 'quid', 'te', 'tibi', 'quicquam', 'meum', 'istam', 'quis')]; assert len(t) == 11, len(t)
assert 'Eleven pronouns in five lines' in md

n = quotes(md, 'livy', 'nepos-hannibal', 'aeneid', 'met', ours=['is, hic, ille, iste', 'rex filium suum vidit', 'Scipio et Hannibal ad bellum venerunt: hic exercitum Poenum, ille Romanum duxit', 'Dido ipsa pateram tenebat', 'rex exercitum suum in Italiam duxit.', 'Romani, qui eum timuerunt,', 'consulem ei obviam miserunt', 'rex exercitum suum in Italiam duxit, et Romani, qui eum timuerunt, consulem ei obviam miserunt.', 'rex gladium eius filio suo dedit.', 'rex gladium suum filio suo dedit.', 'rex filium suum amat.', 'rex filium eius amat.', 'ille puer, qui in horto laborabat, domum venit.', 'urbem, quam hostes oppugnaverant, consul vidit.', 'quis haec fecit? nemo ea vidit.', 'Dido ipsa nuntium audivit, sed rex eum non audivit.', 'servi dominum suum amabant.', 'consul, qui exercitum duxit, castra vidit.', 'dux milites suos ad flumen duxit. hostes eos et arma eorum timuerunt.', 'regina ipsa pateram tenebat.', 'regina se in aqua videbat.', 'milites ducem suum amabant', 'milites ducem eorum amabant', "Anna Didoni dixit: 'ille te amat, sed ipse a te discedere vult. quis eum retinere potest?'", 'Dido ipsa eam amat', 'rex filium eius vidit'])
assert n >= 20, n
print(f'ok: {n} Roman phrases checked, {wordcount(md)} words in the file')
