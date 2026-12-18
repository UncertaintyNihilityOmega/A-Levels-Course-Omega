# checks/lat.s.scansion.py: every scanned line by rule (data/lat_scan_lib.py), every Roman line against data/texts, the counts, the mark scheme, the figures and the endings table
import sys, re, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
import lat_scan_lines as R
import lat_scan_figs as F
from lat_scan_lib import scan_line, plain
md = chapter('lat.s.scansion'); R_ = rows(md); NFC = lambda s: unicodedata.normalize('NFC', s)
mdn = NFC(md)

# 1. Roman Latin in italics and in passages
quotes(md, 'aeneid', 'met', 'tibullus', 'ars', 'tristia', 'amores', ours=[])

# 2. every scanned line: in data/texts, scans, and the marked line is printed in the chapter
V = R.verify()
USED = ['w1', 'w2', 'w3', 'w4', 'w5', 'e1', 'e3', 'e4', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h8', 'h9', 'h10', 'h11', 'n1', 'n2', 'p1',
        'c1a', 'c1b', 'c2a', 'c2b', 'c3a', 'c3b', 'c4a', 'c4b', 'c5a', 'c5b', 'c6a', 'c6b', 'c7a', 'c7b', 'c8a', 'c8b']
for i in USED:
    assert NFC(V[i].marked) in mdn, f'marked line of {i} not printed as the scanner gives it: {V[i].marked}'
for i, L in V.items():
    n = len(L.syl)
    if L.metre == 'hex': assert n == 17 - L.pattern.count('S'), (i, n)          # syllables = 17 - spondees
    else: assert n == 14 - L.pattern[:2].count('S') and L.pattern[2:] == 'DD', (i, n, L.pattern)   # syllables = 14 - spondees, second half two dactyls
    if L.metre == 'pent': assert L.caesura == 'break' and sum(1 for s in L.syl if s['word'] == L.syl[-1]['word']) == 2, (i, 'pentameter break / last word')
    if L.metre == 'hex': assert L.syl[-3]['foot'] == 4 and L.pattern[4] == 'D' or i in ('w6',), (i, 'foot 5')
# the chapter says: every pentameter in it ends with a word of two syllables; all hexameters end in a word of 2 or 3 syllables
assert all(sum(1 for s in V[i].syl if s['word'] == V[i].syl[-1]['word']) in (2, 3) for i in V if V[i].metre == 'hex')

# 3. the syllable count and the spondees stated after each practice and worked line
def after(i):
    m = re.search(re.escape(NFC(V[i].marked)) + r'\. (\d+) syllables[^.;]*?(\d+) spondee', mdn)
    assert m, f'no "N syllables ... K spondees" after the line {i}'
    return int(m.group(1)), int(m.group(2))
for i in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'h7', 'h11', 'h10', 'e1', 'e3', 'e4']:
    n, k = after(i); eq(f'{i} syllables', len(V[i].syl), n); eq(f'{i} spondees', V[i].pattern.count('S'), k)
# no-spondee or counted statements in the exam answers and the text
for frag, ok in [('(16 syllables, 1 spondee)', len(V['h8'].syl) == 16 and V['h8'].pattern.count('S') == 1), ('(17 syllables, no spondee)', len(V['h9'].syl) == 17 and V['h9'].pattern.count('S') == 0),
                 ('Both lines have 17 syllables and five dactyls', V['n1'].pattern == 'DDDDD' and V['n2'].pattern == 'DDDDD' and len(V['n1'].syl) == len(V['n2'].syl) == 17),
                 ('The hexameter has 17 syllables and no spondee; the pentameter has 14 and no spondee', len(V['c3a'].syl) == 17 and len(V['c3b'].syl) == 14 and 'S' not in V['c3a'].pattern + V['c3b'].pattern),
                 ('The hexameter has 17 syllables, so *hi* must be long', len(V['c5a'].syl) == 17), ('The pentameter has 12 syllables and two spondees', len(V['c5b'].syl) == 12 and V['c5b'].pattern[:2] == 'SS'),
                 ('Four spondees in the first line; 13 syllables in each', V['c2a'].pattern.count('S') == 4 and len(V['c2a'].syl) == len(V['c2b'].syl) == 13),
                 ('the pentameter has 13, so one spondee', len(V['c8b'].syl) == 13 and V['c8b'].pattern.count('S') == 1),
                 ('16 syllables, so 1 spondee', len(V['p1'].syl) == 16 and V['p1'].pattern.count('S') == 1),
                 ('15 syllables, so 17 − 15 = 2 spondees', len(V['c4a'].syl) == 15 and V['c4a'].pattern.count('S') == 2),
                 ('14 syllables, so 14 − 14 = 0 spondees', len(V['c4b'].syl) == 14 and V['c4b'].pattern.count('S') == 0),
                 ('has 15 syllables once it is cut up, so it has 17 − 15 = 2 spondees', len(V['w1'].syl) == 15 and V['w1'].pattern.count('S') == 2),
                 ('has 14 syllables, so it has 3', len(V['w2'].syl) == 14 and V['w2'].pattern.count('S') == 3),
                 ('16 syllables, so 17 − 16 = **1 spondee**', len(V['w5'].syl) == 16 and V['w5'].pattern.count('S') == 1),
                 ('15 syllables. 17 − 15 = **2 spondees**', len(V['w1'].syl) == 15), ('14 syllables, so 17 − 14 = **3 spondees**', len(V['w2'].syl) == 14),
                 ('three spondees in its first five feet, and only two dactyls', V['w2'].pattern == 'SDSSD'),
                 ('is a line of five dactyls with no spondee', V['n1'].pattern == 'DDDDD'),
                 ('has two elisions side by side', len(V['e1'].el) == 2 and [e['word'] for e in V['e1'].el] == [1, 2]),
                 ('14 syllables, so three spondees (D S S S D)', len(V['e1'].syl) == 14 and V['e1'].pattern == 'DSSSD'),
                 ('the line has 17 syllables, so no spondee', len(V['h9'].syl) == 17 and V['h9'].pattern.count('S') == 0)]:
    if frag in mdn: assert ok, frag
    else: raise AssertionError(f'the chapter does not print: {frag!r}')

# 4. the figures
for f in (F.F1, F.F2): assert NFC(f).strip() in mdn, 'a figure in the chapter differs from data/lat_scan_figs.py'

# 5. the table of syllables for Aeneid 1.1
tab = [r for r in R_ if len(r) == 3 and r[1] in ('–', '˘', '×') and r[0] not in ('Syllable',)]
sy = V['w1'].syl; eq('table rows', len(tab), len(sy))
for r, s in zip(tab, sy):
    eq('table syllable ' + s['t'], plain(r[0]), s['t']); eq('table weight ' + s['t'], r[1], {'L': '–', 'S': '˘', 'x': '×'}[s['w']])

# 6. the mark scheme (FACTS 3) and the spot-the-error marking
SCHEME = [('11 or 12', 5), ('9 or 10', 4), ('7 or 8', 3), ('5 or 6', 2), ('3 or 4', 1), ('0, 1 or 2', 0)]
got = [(r[0], int(r[1])) for r in R_ if len(r) == 2 and r[1].isdigit() and r[0][0].isdigit()]
eq('mark scheme', got, SCHEME)
def feet_right(ids, flips):
    """number of feet right when the syllables (line id, text, foot index) are marked the wrong way"""
    wrong = set()
    for lid, text_, foot in flips:
        assert any(s['t'] == text_ and s['foot'] == foot for s in V[lid].syl), (lid, text_, foot)
        wrong.add((lid, foot))
    return sum(6 for _ in ids) - len(wrong)
r = feet_right(['c1a', 'c1b'], [('c1a', 'vi', 1), ('c1a', 'vos', 3), ('c1b', 'ut', 1)]); eq('spot the error feet', r, 9)
assert 'Mark: 4/5.** 12 − 3 = 9 correct feet; 9 or 10 feet is 4' in mdn
assert V['c1a'].syl[[s['t'] for s in V['c1a'].syl].index('vi')]['w'] == 'L' and V['c1b'].syl[[s['t'] for s in V['c1b'].syl].index('ut')]['w'] == 'L'

# 7. facts stated in the text: caesura, elisions, est, ea, huic and cui
eq('w1 caesura', V['w1'].caesura, 'penthemimeral'); eq('c1a caesura', V['c1a'].caesura, 'trochaic')
eq('e1 elision count', len(V['e1'].el), 2); eq('e2 elisions', len(scan_line('conticuēre omnēs, intentīque ōra tenēbant').el), 2)
assert [e['prodel'] for e in V['h10'].el] == [True] and [e['prodel'] for e in V['c6a'].el] == [True] and [e['prodel'] for e in V['p1'].el] == [True]
n1 = V['n1']; assert [s['t'] for s in n1.syl if s['word'] == n1.words.index('ea')] == ['e', 'a'], 'ea is two syllables'
assert [s['t'] for s in V['h6'].syl][:2] == ['huic', 'u'] or [s['t'] for s in V['h6'].syl][0] == 'huic'
assert [s['t'] for s in V['h7'].syl][:2] == ['ne', 'cui']
assert [s['t'] for s in V['w1'].syl if s['word'] == 3] == ['Tro', 'iae'] and V['w1'].syl[[s['t'] for s in V['w1'].syl].index('iae')]['kind'] == 'diph'
assert [s['t'] for s in V['h5'].syl if s['word'] == 5] == ['fu', 'is', 'set']
assert V['w5'].syl[[s['t'] for s in V['w5'].syl].index('pa')]['kind'] == 'mute' and V['w5'].syl[[s['t'] for s in V['w5'].syl].index('pa')]['w'] == 'S'
assert V['w3'].syl[[s['t'] for s in V['w3'].syl].index('na')]['w'] == 'S' and V['w3'].syl[[s['t'] for s in V['w3'].syl].index('na')]['kind'] == 'mute'   # regina gravi
# mihi: short-short in Aeneid 4.15, short + long in Tristia 3.4.25
m1 = [s for s in V['h11'].syl if s['word'] == 1]; m2 = [s for s in V['c5a'].syl if s['word'] == 1]
eq('mihi 4.15', [s['w'] for s in m1], ['S', 'S']); eq('mihi 3.4.25', [s['w'] for s in m2], ['S', 'L'])
# the first syllable of foot 2 in Tristia 3.4.25 is the second of mihi
assert V['c5a'].syl[[k for k, s in enumerate(V['c5a'].syl) if s['foot'] == 1][0]] is m2[1]

# 8. the endings table, by rule (latlib paradigms)
p = noun('puella', 'puellae', 'f'); eq('puella', (p['sg', 'nom'], p['sg', 'acc'], p['sg', 'abl'], p['pl', 'acc'], p['pl', 'gen']), ('puella', 'puellam', 'puellā', 'puellās', 'puellārum'))
s_ = noun('servus', 'servī', 'm'); eq('servus', (s_['sg', 'nom'], s_['sg', 'gen'], s_['sg', 'abl'], s_['pl', 'acc'], s_['pl', 'dat'], s_['pl', 'gen']), ('servus', 'servī', 'servō', 'servōs', 'servīs', 'servōrum'))
b = noun('bellum', 'bellī', 'n'); eq('bellum', (b['sg', 'nom'], b['pl', 'nom']), ('bellum', 'bella'))
r_ = noun('rēx', 'rēgis', 'm'); eq('rex', (r_['sg', 'acc'], r_['sg', 'abl'], r_['sg', 'gen'], r_['pl', 'gen'], r_['pl', 'nom'], r_['sg', 'dat']), ('rēgem', 'rēge', 'rēgis', 'rēgum', 'rēgēs', 'rēgī'))
mn = noun('manus', 'manūs', 'f'); eq('manus', (mn['sg', 'gen'], mn['sg', 'abl']), ('manūs', 'manū'))
am = verb(1, 'amō', 'amāre', 'amāv', 'amāt'); mo = verb(2, 'moneō', 'monēre', 'monu', 'monit'); rg = verb(3, 'regō', 'regere', 'rēx', 'rēct'); au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt')
eq('amo', am['pres', 'ind', 'act'], ['amō', 'amās', 'amat', 'amāmus', 'amātis', 'amant'])
eq('moneo', (mo['pres', 'ind', 'act'][1], mo['pres', 'ind', 'act'][2], mo['pres', 'ind', 'act'][5]), ('monēs', 'monet', 'monent'))
eq('rego', (rg['pres', 'ind', 'act'][1], rg['pres', 'ind', 'act'][2], rg['pres', 'ind', 'act'][3]), ('regis', 'regit', 'regimus'))
eq('audio', (au['pres', 'ind', 'act'][1],), ('audīs',))
eq('infinitives', (am['inf', 'pres', 'act'], mo['inf', 'pres', 'act'], au['inf', 'pres', 'act'], rg['inf', 'pres', 'act']), ('amāre', 'monēre', 'audīre', 'regere'))
eq('imperfect', (am['imp', 'ind', 'act'][2], mo['imp', 'ind', 'act'][5]), ('amābat', 'monēbant'))
eq('perfect', (am['perf', 'ind', 'act'][2], am['perf', 'ind', 'act'][5]), ('amāvit', 'amāvērunt'))
has(md, 'puellā', 'puellās', 'puellārum', 'servōrum', 'rēgēs', 'manūs', 'amābat', 'monēbant', 'amāvērunt', 'amāvēre')

# 9. words and size
n = wordcount(md); assert n > 6500, n
assert md.count('data-w="lat-scan"') == 4 and 'data-set="hex1"' in md and 'data-set="hex2"' in md and 'data-set="pent"' in md and 'data-set="met"' in md
print(f'ok: {len(USED)} scanned lines, {n} words in the file')
