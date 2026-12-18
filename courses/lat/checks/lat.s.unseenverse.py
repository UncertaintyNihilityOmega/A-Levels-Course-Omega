# checks/lat.s.unseenverse.py: Roman Latin against data/texts, the three passages (words, sections, marks), the scanned lines by rule, the 80 words, the mark sums
import sys, re, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
import lat_scan_lines as R
md = chapter('lat.s.unseenverse'); NFC = lambda s: unicodedata.normalize('NFC', s); mdn = NFC(md)

# 1. every Roman phrase and passage line
quotes(md, 'met', 'amores', 'fasti', 'tristia', 'aeneid', ours=[])

# 2. the passages: first and last lines, word counts, sections
def words_in(d, book, a, b, last_cut=None):
    out = 0
    for n in range(a, b + 1):
        l = d[f'{book}.{n}']
        if last_cut and n == b: l = l[:l.index(last_cut) + len(last_cut)]
        out += len(re.sub(r"[‘’'.,;:!?\-]", ' ', l).split())
    return out
met, fasti, am = text('met'), text('fasti'), text('amores')
eq('Daedalus words', words_in(met, '8', 203, 220, 'deos'), 118)
sections = [(203, 204), (205, 206), (207, 208), (209, 210), (211, 212), (213, 214), (215, 216), (217, 218), (219, 220)]
sz = [words_in(met, '8', a, b, 'deos' if b == 220 else None) for a, b in sections]
eq('Daedalus sections', (min(sz), max(sz), sum(sz)), (10, 15, 118))
eq('Arion words', words_in(fasti, '2', 85, 100), 97)
fs = [(85, 85), (86, 87), (88, 89), (90, 91), (92, 93), (94, 95), (96, 97), (98, 98), (99, 100)]
fsz = [words_in(fasti, '2', a, b) for a, b in fs]; eq('Arion sections', (min(fsz), max(fsz), sum(fsz)), (7, 15, 97))
assert 'The passage has nine sections of 5 marks and 118 words, the sections running from 10 to 15 words' in mdn
assert 'The sections run from 7 to 15 words, 97 in all' in mdn
eq('Amores 1.9.1-20 lines', len([k for k in am if k.startswith('1.9.') and 1 <= int(k.split('.')[2]) <= 20]), 20)
assert md.count('### Section ') == 9, 'Daedalus has nine sections'
assert md.count('Q: Section ') == 9, 'Amores has nine sections'
seg = md[md.index('### Answers: the translation'):md.index('**How the Latin works.**')]
assert len(re.findall(r"^\d\. '", seg, re.M)) == 9, 'nine numbered answers in Passage 3'
assert '**Total: 45.**' in md and md.count('**Total: 45.**') == 2 and '**Total: 45 for the translation and 5 for the scansion, 50 in all.**' in md
# the section references of Passage 3
for a in ('1 (line 3) *saepe … retentus*', '2 (lines 4–5) *saepe … una*', '3 (lines 6–7) *et stetit … cornix*', '4 (lines 8–9) *sedit … Arion*', '5 (lines 10–11) *tamquam … urbes*',
          '6 (lines 12–13) *captaque … Arion*', '7 (lines 14–15) *atque ita … timebas*', '8 (line 16) *at tibi … erat*', '9 (lines 17–18) *namque … manu*'): assert a in mdn, a
# the printed passage 3 has the 18 lines of Fasti 2.83-100 (lines 1-2 are the couplet given in English)
for k in range(83, 101): assert NFC(fasti[f'2.{k}'].rstrip('.:;,?')) .split(',')[0] in mdn, k

# 3. scanned lines (data/lat_scan_lib.py)
V = R.verify()
for i in ('f1', 'f2', 'a56a', 'a56b'): assert NFC(V[i].marked) in mdn, f'marked line {i} differs from the scanner: {V[i].marked}'
eq('f1', (len(V['f1'].syl), V['f1'].pattern.count('S')), (15, 2)); eq('f2', (len(V['f2'].syl), V['f2'].pattern.count('S')), (13, 1))
assert 'The first line has 15 syllables, so 17 − 15 = 2 spondees (*nōn nō*, *vīt quāe*). The second has 13, so 14 − 13 = 1 (*cūrrēn*)' in mdn
assert [s['t'] for s in V['f1'].syl if s['word'] == 6] == ['A', 'ri', 'o', 'na'] and V['f1'].syl[[s['t'] for s in V['f1'].syl].index('ri')]['w'] == 'L'      # Arīona
eq('a56 hex', (len(V['a56a'].syl), V['a56a'].pattern.count('S')), (16, 1)); eq('a56 pent', (len(V['a56b'].syl), V['a56b'].pattern.count('S')), (14, 0))
assert 'The hexameter has 16 syllables, so one spondee (*mōs īn*), and the pentameter has 14, so none' in mdn
assert all(sum(1 for s in V[i].syl if s['word'] == V[i].syl[-1]['word']) == 2 for i in ('f2', 'a56b')), 'pentameters end on a word of two syllables'
assert V['f2'].caesura == 'break'

# 4. the 80 words in five families
FAM = {
 'Love': ['amor, amōris', 'amō, amāre, amāvī, amātus', 'amāns, amantis', 'cupīdō, cupīdinis', 'ardeō, ardēre, arsī', 'flamma, -ae', 'ignis, ignis', 'vulnus, vulneris', 'cūra, -ae', 'puella, -ae', 'iuvenis, iuvenis', 'coniunx, coniugis', 'fallō, fallere, fefellī, falsus', 'timeō, timēre, timuī', 'spērō, spērāre, spērāvī, spērātus', 'mollis, molle'],
 'The sea': ['mare, maris', 'unda, -ae', 'aqua, -ae', 'aequor, aequoris', 'fluctus, -ūs', 'flūmen, flūminis', 'nāvis, nāvis', 'puppis, puppis', 'ventus, -ī', 'tempestās, tempestātis', 'portus, -ūs', 'lītus, lītoris', 'nauta, -ae', 'gubernātor, gubernātōris', 'nāvigō, nāvigāre, nāvigāvī, nāvigātus', 'mergō, mergere, mersī, mersus'],
 'The body': ['corpus, corporis', 'manus, -ūs', 'pēs, pedis', 'caput, capitis', 'ōs, ōris', 'oculus, -ī', 'lacertus, -ī', 'umerus, -ī', 'bracchium, -ī', 'pectus, pectoris', 'gena, -ae', 'membrum, -ī', 'vultus, -ūs', 'cor, cordis', 'lingua, -ae', 'sanguis, sanguinis'],
 'The sky, and flight': ['caelum, -ī', 'aethēr, aetheris', 'sōl, sōlis', 'lūna, -ae', 'stella, -ae', 'sīdus, sīderis', 'nūbēs, nūbis', 'aura, -ae', 'nox, noctis', 'lux, lūcis', 'umbra, -ae', 'penna, -ae', 'āla, -ae', 'volō, volāre, volāvī, volātus', 'avis, avis', 'altus, -a, -um'],
 'Grief and death': ['lacrima, -ae', 'fleō, flēre, flēvī, flētus', 'gemō, gemere, gemuī, gemitus', 'dolor, dolōris', 'maereō, maerēre', 'luctus, -ūs', 'mors, mortis', 'morior, morī, mortuus sum', 'pereō, perīre, periī', 'sepulcrum, -ī', 'queror, querī, questus sum', 'miser, misera, miserum', 'īnfēlix, īnfēlīcis', 'vōx, vōcis', 'precēs, precum', 'fūnus, fūneris']}
assert sum(len(v) for v in FAM.values()) == 80 and all(len(v) == 16 for v in FAM.values())
for fam, heads in FAM.items():
    m = re.search(r'\*\*' + re.escape(fam) + r'\.\*\* (.*?) English:', md); assert m, fam
    entries = m.group(1).split(' · '); eq(fam + ' entries', len(entries), 16)
    got = [re.match(r'\*([^*]+)\*', e).group(1) for e in entries]; eq(fam + ' heads', got, heads)
# the verbs: the infinitive follows from the first person and the conjugation
VERBS = {'amō': (1, 'amāre', 'amāv', 'amāt'), 'nāvigō': (1, 'nāvigāre', 'nāvigāv', 'nāvigāt'), 'spērō': (1, 'spērāre', 'spērāv', 'spērāt'), 'volō': (1, 'volāre', 'volāv', 'volāt'),
         'timeō': (2, 'timēre', 'timu', 'timit'), 'fleō': (2, 'flēre', 'flēv', 'flēt'), 'maereō': (2, 'maerēre', 'maeru', 'maerit'), 'ardeō': (2, 'ardēre', 'ars', 'ars'),
         'fallō': (3, 'fallere', 'fefell', 'fals'), 'mergō': (3, 'mergere', 'mers', 'mers'), 'gemō': (3, 'gemere', 'gemu', 'gemit')}
for p1, (c, inf, pf, sup) in VERBS.items():
    v = verb(c, p1, inf, pf, sup); eq(p1 + ' infinitive', v['inf', 'pres', 'act'], inf)
for p1, pf in (('amō', 'amāvī'), ('nāvigō', 'nāvigāvī'), ('spērō', 'spērāvī'), ('volō', 'volāvī'), ('fleō', 'flēvī')):
    c, inf, a, b = VERBS[p1]; eq(p1 + ' perfect', verb(c, p1, inf, a, b)['perf', 'ind', 'act'][0], pf)
# nouns: the genitive of the regular declensions
for nom, gen, g in (('puella', 'puellae', 'f'), ('ventus', 'ventī', 'm'), ('oculus', 'oculī', 'm'), ('caelum', 'caelī', 'n'), ('manus', 'manūs', 'f'), ('fluctus', 'fluctūs', 'm'), ('mare', 'maris', 'n')):
    eq(nom + ' genitive', noun(nom, gen, g)['sg', 'gen'], gen)

# 5. the glosses in the chapter for forms used in the habits section
has(md, 'tremuērunt', 'petīvērunt', 'amāvērunt', 'portāvisse', 'deōrum')
# 6. marks in the exam practice and the answers
def marks(a): return sum(int(x) for x in re.findall(r'\*\*(\d)\*\*', a)) + sum(int(x) for x in re.findall(r'\*\*(\d)/\d\*\*', a))
for q in re.finditer(r'^Q: \[(\d+) marks\](.*?)(?=\n\nQ:|\n:::)', md, re.M | re.S):
    n = int(q.group(1)); a = q.group(2).split('\nA:', 1)[1]; eq(f'marks of "{q.group(2)[:40]}"', marks(a), n)
n = wordcount(md); assert n > 7000, n
assert md.count('data-w="lat-transmark" data-set="icarus"') == 1 and md.count('data-w="lat-scan" data-set="pent" data-start="9"') == 1
print(f'ok: 80 words, 4 scanned lines, {n} words in the file')
