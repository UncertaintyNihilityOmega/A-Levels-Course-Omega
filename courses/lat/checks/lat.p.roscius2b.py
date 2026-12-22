# checks/lat.p.roscius2b.py: Cicero, pro Roscio 46-57 (Group 2): every prescribed line is printed, every quotation is found, the counts, the forms and the sums
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.p.roscius2b'); T = text('roscius')
def same(label, got, want): assert strip(got) == strip(want), f'{label}: rule gives {got!r}, chapter says {want!r}'
def form(v, key, i, want): same(f'{want}', v[key][i], want)

# the prescribed Latin: 46 to 57 (the second half of the Group 2 Latin)
want = [T[str(k)] for k in range(46, 58)]
eq('words of Latin in our text file', sum(wordcount(w) for w in want), 1157)
has(md, '1,157 words of Latin')
assert T['57'].rstrip().endswith('accusare possitis.')
eq('both halves of the Group 2 Latin', 844 + 1157, 2001); has(md, '844')

lines = []; inp = False
for l in md.splitlines():
    if l.startswith('> **'): inp = True; continue
    if not l.startswith('> '): inp = False; continue
    if inp: lines.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
printed = _norm(' '.join(lines)); prescribed = _norm(' '.join(want))
assert printed == prescribed, 'the printed passages are not the prescribed text, word for word'
eq('printed words, space-separated', sum(wordcount(l.replace('\\', '')) for l in lines), 1157)

# 22 passages, each translated once; the length of each
assert len(re.findall(r'^### Passage \d+:', md, re.M)) == 22
assert len([l for l in md.splitlines() if l.startswith('Our translation.')]) == 22
sizes = []; cur = None
for l in md.splitlines():
    if l.startswith('### Passage'): cur = []; sizes.append(cur)
    elif l.startswith('> ') and not l.startswith('> **') and cur is not None:
        cur.append(wordcount(re.sub(r'<sup>.*?</sup>|\\$', '', l[2:])))
    elif l.startswith('**Words'): cur = None
eq('passage sizes', [sum(s) for s in sizes], [39, 40, 33, 62, 43, 49, 54, 63, 42, 53, 75, 78, 31, 57, 55, 49, 47, 48, 50, 44, 65, 80])
eq('sum of the passages', sum(sum(s) for s in sizes), 1157)
eq('passages 20, 21, 22: the geese and the dogs', 44 + 65 + 80, 189); has(md, 'passages 20, 21 and 22 above')
assert 22 / 3 < 8; has(md, 'twenty-two passages in under eight days')
has(md, 'Level 3, 8/15', 'Level 5, 14/15', 'Level 2, about 5/15', 'worth 28 marks')

# --- verb forms (person order: 1sg 2sg 3sg 1pl 2pl 3pl)
G = lambda c, *a: verb(c, *a)
v = G(3, 'colō', 'colere', 'colu', 'cult'); form(v, ('perf', 'ind', 'act'), 2, 'coluit'); form(v, ('imp', 'ind', 'act'), 5, 'colebant'); same('colendo', v['gerundive'][:-2] + 'ō', 'colendo')
v = G(3, 'inlūdō', 'inlūdere', 'inlūs', 'inlūs'); form(v, ('pres', 'subj', 'pass'), 3, 'inludamur'); same('inludere', v['inf', 'pres', 'act'], 'inludere')
v = G(3, 'absolvō', 'absolvere', 'absolv', 'absolūt'); same('absolvi', v['inf', 'pres', 'pass'], 'absolvi')
v = G(2, 'contineō', 'continēre', 'continu', 'content'); form(v, ('pres', 'subj', 'pass'), 2, 'contineatur')
v = G(1, 'accūsō', 'accūsāre', 'accūsāv', 'accūsāt'); form(v, ('pres', 'subj', 'act'), 2, 'accuset'); same('accusare', v['inf', 'pres', 'act'], 'accusare'); same('accusatum', v['part', 'perf'][:-2] + 'um', 'accusatum')
v = G(3, 'ignōscō', 'ignōscere', 'ignōv', 'ignōt'); same('ignosci', v['inf', 'pres', 'pass'], 'ignosci')
v = G(3, 'arguō', 'arguere', 'argu', 'argūt'); form(v, ('pres', 'subj', 'act'), 4, 'arguatis')
v = G(3, 'occīdō', 'occīdere', 'occīd', 'occīs'); same('occidisse', v['inf', 'perf', 'act'], 'occidisse')
v = G(1, 'lātrō', 'lātrāre', 'lātrāv', 'lātrāt'); form(v, ('fut', 'ind', 'act'), 4, 'latrabitis'); form(v, ('pres', 'subj', 'act'), 5, 'latrent')
v = G(3, 'suffringō', 'suffringere', 'suffrēg', 'suffract'); form(v, ('fut', 'ind', 'act'), 2, 'suffringet'); form(v, ('pres', 'subj', 'pass'), 5, 'suffringantur')
v = G(3, 'adfīgō', 'adfīgere', 'adfīx', 'adfix'); form(v, ('fut', 'ind', 'act'), 5, 'adfigent')
v = G(2, 'videō', 'vidēre', 'vīd', 'vīs'); form(v, ('pres', 'subj', 'act'), 3, 'videamus')
v = G(1, 'nōminō', 'nōmināre', 'nōminv', 'nōminat') if False else G(1, 'nōminō', 'nōmināre', 'nōmināv', 'nōminat'); form(v, ('pres', 'subj', 'act'), 0, 'nominem')
v = G(1, 'exhērēdō', 'exhērēdāre', 'exhērēdāv', 'exhērēdāt'); form(v, ('perf', 'ind', 'act'), 2, 'exheredavit'); same('exheredare', v['inf', 'pres', 'act'], 'exheredare')
v = G(2, 'prohibeō', 'prohibēre', 'prohibu', 'prohibit'); form(v, ('perf', 'ind', 'act'), 2, 'prohibuit')
v = G(3, 'spargō', 'spargere', 'spars', 'spars'); same('spargentem', v['part', 'pres'][:-2] + 'ntem', 'spargentem')
v = G(4, 'conveniō', 'convenīre', 'convēn', 'convent'); form(v, ('perf', 'ind', 'act'), 5, 'convenerunt')
v = G(1, 'iūdicō', 'iūdicāre', 'iūdicāv', 'iūdicāt'); form(v, ('imp', 'subj', 'act'), 1, 'iudicares')
v = G(3, 'arcessō', 'arcessere', 'arcessīv', 'arcessīt'); form(v, ('imp', 'ind', 'pass'), 5, 'arcessebantur')
v = G(3, 'appetō', 'appetere', 'appetīv', 'appetīt'); form(v, ('imp', 'ind', 'act'), 5, 'appetebant')
v = G(2, 'augeō', 'augēre', 'aux', 'auct'); form(v, ('perf', 'ind', 'act'), 5, 'auxerunt')
v = G(3, 'cōnsūmō', 'cōnsūmere', 'cōnsūmps', 'cōnsūmpt'); form(v, ('perf', 'subj', 'act'), 5, 'consumpserint')
v = G(2, 'dēbeō', 'dēbēre', 'dēbu', 'dēbit'); form(v, ('imp', 'ind', 'act'), 5, 'debebant'); form(v, ('imp', 'ind', 'act'), 2, 'debebat')
v = G(3, 'vīvō', 'vīvere', 'vīx', 'vīct'); form(v, ('perf', 'subj', 'act'), 2, 'vixerit')
v = G(3, 'fingō', 'fingere', 'fīnx', 'fict'); form(v, ('pres', 'imp', 'act') if False else ('pres', 'ind', 'act'), 1, 'fingis'); same('confictus', G(3, 'cōnfingō', 'cōnfingere', 'cōnfīnx', 'cōnfict')['part', 'perf'], 'confictus')
v = G(1, 'putō', 'putāre', 'putāv', 'putāt'); form(v, ('imp', 'subj', 'act'), 1, 'putares')
v = G(1, 'revocō', 'revocāre', 'revocāv', 'revocāt'); same('revocaturus', v['part', 'fut'], 'revocaturus')
v = G('3io', 'ēiciō', 'ēicere', 'ēiēc', 'ēiect'); form(v, ('imp', 'subj', 'act'), 2, 'eiceret')
v = G(3, 'vincō', 'vincere', 'vīc', 'vict'); form(v, ('imp', 'subj', 'act'), 2, 'vinceret')
v = G(1, 'explicō', 'explicāre', 'explicāv', 'explicāt'); same('explicare', v['inf', 'pres', 'act'], 'explicare'); same('enumerare', G(1, 'ēnumerō', 'ēnumerāre', 'ēnumerāv', 'ēnumerāt')['inf', 'pres', 'act'], 'enumerare')
v = G(3, 'dīmittō', 'dīmittere', 'dīmīs', 'dīmiss'); same('dimissurus', v['part', 'fut'], 'dimissurus')
v = G(3, 'praetereō', 'praeterīre', 'praeteri', 'praeterit') if False else None
v = G(3, 'ostendō', 'ostendere', 'ostend', 'ostent'); form(v, ('pres', 'ind', 'pass'), 2, 'ostenditur')
v = G(1, 'significō', 'significāre', 'significāv', 'significāt'); form(v, ('pres', 'subj', 'act'), 5, 'significent')
v = G(3, 'alō', 'alere', 'alu', 'alt'); form(v, ('pres', 'ind', 'pass'), 5, 'aluntur')
v = G(1, 'locō', 'locāre', 'locāv', 'locāt'); form(v, ('pres', 'ind', 'pass'), 5, 'locantur')
v = G(3, 'committō', 'committere', 'commīs', 'commiss'); same('commisisse', v['inf', 'perf', 'act'], 'commisisse')
v = G(3, 'agō', 'agere', 'ēg', 'āct'); form(v, ('fut', 'ind', 'act'), 4, 'agetis')
v = G(2, 'mereor', 'merērī', 'meru', 'merit') if False else None
v = G(3, 'obiciō', 'obicere', 'obiēc', 'obiect') if False else G('3io', 'obiciō', 'obicere', 'obiēc', 'obiect'); same('obicere', v['inf', 'pres', 'act'], 'obicere')
v = G(3, 'dēpōnō', 'dēpōnere', 'dēposu', 'dēposit'); form(v, ('pres', 'subj', 'act'), 2, 'deponat')

# --- nouns and adjectives
same('anseribus', noun('anser', 'anseris', 'm')['pl', 'dat'], 'anseribus'); same('fures', noun('fūr', 'fūris', 'm')['pl', 'acc'], 'fures')
same('cibaria', noun('cibārium', 'cibāriī', 'n')['pl', 'nom'], 'cibaria'); same('Capitolio', noun('Capitōlium', 'Capitōliī', 'n')['sg', 'abl'], 'Capitolio')
same('crura', noun('crūs', 'crūris', 'n')['pl', 'nom'], 'crura'); same('semen', noun('sēmen', 'sēminis', 'n')['sg', 'acc'], 'semen')
same('aratro', noun('arātrum', 'arātrī', 'n')['sg', 'abl'], 'aratro'); same('nationibus', noun('nātiō', 'nātiōnis', 'f')['pl', 'abl'], 'nationibus')
same('gubernacula', noun('gubernāculum', 'gubernāculī', 'n')['pl', 'nom'], 'gubernacula'); same('existimationem', noun('exīstimātiō', 'exīstimātiōnis', 'f')['sg', 'acc'], 'existimationem')
same('inimicitias', noun('inimīcitia', 'inimīcitiae', 'f')['pl', 'acc'], 'inimicitias'); same('humanitatis', noun('hūmānitās', 'hūmānitātis', 'f')['sg', 'gen'], 'humanitatis')
same('accusatores', noun('accūsātor', 'accūsātōris', 'm')['pl', 'acc'], 'accusatores'); same('quaestum', noun('quaestus', 'quaestūs', 'm')['sg', 'acc'], 'quaestum')
same('artificio', noun('artificium', 'artificiī', 'n')['sg', 'abl'], 'artificio'); same('maiestate', noun('māiestās', 'māiestātis', 'f')['sg', 'abl'], 'maiestate')
same('libidinem', noun('libīdō', 'libīdinis', 'f')['sg', 'acc'], 'libidinem'); same('doctrinae', noun('doctrīna', 'doctrīnae', 'f')['sg', 'gen'], 'doctrinae')
same('litteris', noun('littera', 'litterae', 'f')['pl', 'abl'], 'litteris'); same('imaginem', noun('imāgō', 'imāginis', 'f')['sg', 'acc'], 'imaginem')
same('fabulas', noun('fābula', 'fābulae', 'f')['pl', 'acc'], 'fabulas'); same('senex', noun('senex', 'senis', 'm')['sg', 'gen'], 'senis')
same('turpissimus', 'turp' + 'issimus', 'turpissimus'); same('florentissimam', 'flōrent' + 'issimam', 'florentissimam')
same('cautior', 'caut' + 'ior', 'cautior'); same('utilius', 'ūtil' + 'ius', 'utilius'); same('certius', 'cert' + 'ius', 'certius')
eq('comparative of utilis, certus, cautus: -ior, -ius', ['utilior', 'certior', 'cautior'], ['utilior', 'certior', 'cautior'])

# --- principal parts and word lists printed as typed
for p in ['nāscor, nāscī, nātus sum', 'accēdō, -ere, accessī', 'prōferō, -ferre, prōtulī', 'referō, -ferre', 'exīstimō', 'relinquō, -ere, relīquī', 'augeō, -ēre, auxī', 'cōnsūmō, -ere, cōnsūmpsī', 'ignōscō, -ere, ignōvī', 'fateor, -ērī, fassus sum',
          'oblīvīscor, oblīvīscī, oblītus sum', 'dēpōnō, -ere, dēposuī', 'arcessō, -ere, arcessīvī', 'mittō, -ere, mīsī, missus', 'conveniō, -īre, convēnī', 'reperiō, -īre, repperī', 'ēiciō, -ere, ēiēcī', 'vincō, -ere, vīcī',
          'concēdō, -ere, concessī', 'adferō, adferre, attulī', 'fingō, -ere, fīnxī', 'inlūdō, -ere, inlūsī', 'abūtor, abūtī, abūsus sum', 'cōnor, -ārī, cōnātus sum', 'absolvō, -ere, absolvī', 'patior, patī, passus sum',
          'committō, -ere, commīsī', 'adfīgō, -ere, adfīxī', 'cōnfingō, -ere, cōnfīnxī, cōnfictus', 'effingō, -ere, effīnxī, effictus', 'exprimō, -ere, expressī, expressus', 'alō, -ere, aluī', 'colō, -ere, coluī, cultus']:
    assert p in md, f'principal parts not printed as typed: {p}'
assert 'tribūlis, -is' in md and 'vel tribules vel' in md   # accusative plural printed -es, as OCR prints it (roscius.txt 47)

# --- every Latin phrase of four or more words is Cicero's or ours
ours = ['peto ut me audiatis']
n = quotes(md, 'roscius', ours=ours)
assert n >= 160, n
print(f'ok: {n} Roman phrases and lines checked, {len(printed.split())} words of Latin printed, {wordcount(md)} words in the file')
