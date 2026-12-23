# checks/lat.v.lucretius3.py: Lucretius 1.225-796 (read in English) and the essay: quotations word for word, line numbers, marks, timing and the section map
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
md = chapter('lat.v.lucretius3'); T = text('lucretius'); R = text('lucretius-rest')

# the sections of the English reading tile 225-796 (the chapter ends the last at 797 for Bailey's last line of the argument)
secs = [(225, 264), (265, 328), (329, 417), (418, 482), (483, 634), (635, 704), (705, 796)]
for (a, b), (c, d) in zip(secs, secs[1:]): eq('sections tile', c, b + 1)
for a, b in secs: has(md, f'{a}–{b}')
eq('English lines', 796 - 225 + 1, 572)
assert all(f'1.{n}' in R for n in range(225, 797)) and all(f'1.{n}' in R for n in range(921, 951))

# every line number quoted with a quotation is where the text says it is
def at(n): return R.get(f'1.{n}') or T.get(f'1.{n}')
def inline(phrase, a, b):
    s = ' '.join(_norm(at(n)) for n in range(a, b + 1))
    for piece in phrase.split('…'):
        assert _norm(piece) in s, f'{piece!r} is not in lines {a}-{b}'
for p, a, b in [('postremo pereunt imbres, ubi eos pater aether in gremium matris terrai praecipitavit', 250, 251),
                ('haud igitur penitus pereunt quaecumque videntur, quando alit ex alio reficit natura nec ullam rem gigni patitur nisi morte adiuta aliena', 262, 264),
                ('unde animale genus generatim in lumina vitae redducit Venus', 227, 228), ('tangere enim et tangi, nisi corpus, nulla potest res', 304, 304),
                ('anulus in digito subter tenuatur habendo, stilicidi casus lapidem cavat', 312, 313), ('corporibus caecis igitur natura gerit res', 328, 328), ('namque est in rebus inane', 330, 330),
                ('namque canes ut montivagae persaepe ferai naribus inveniunt intectas fronde quietes', 404, 405), ('quod si pigraris paulumve recesseris ab re, hoc tibi de plano possum promittere, Memmi', 410, 411),
                ('omnis ut est igitur per se natura duabus constitit in rebus; nam corpora sunt et inane', 419, 420), ('servitium contra paupertas divitiaeque, libertas bellum concordia', 455, 456),
                ('tempus item per se non est', 459, 459), ('numquam Tyndaridis forma conflatus amore ignis Alexandri Phrygio sub pectore gliscens clara accendisset saevi certamina belli', 473, 475),
                ('Heraclitus init quorum dux proelia primus, clarus ob obscuram linguam magis inter inanes', 638, 639), ('omnia enim stolidi magis admirantur amantque, inversis quae sub verbis latitantia cernunt', 641, 642),
                ('nam quod cumque suis mutatum finibus exit, continuo hoc mors est illius quod fuit ante', 670, 671), ('quid nobis certius ipsis sensibus esse potest, qui vera ac falsa notemus?', 699, 700),
                ('carmina quin etiam divini pectoris eius vociferantur et exponunt praeclara reperta, ut vix humana videatur stirpe creatus', 731, 733),
                ('principiis tamen in rerum fecere ruinas et graviter magni magno cecidere ibi casu', 740, 741), ('religionum animum nodis exsolvere pergo', 931, 932),
                ('cur vere rosam, frumenta calore, vites autumno fundi suadente videmus', 174, 175), ('fierent iuvenes subito ex infantibus parvis', 186, 186), ('clara tuae possim praepandere lumina menti', 144, 144),
                ('clarus ob obscuram linguam magis inter inanes', 639, 639), ('ut vix humana videatur stirpe creatus', 733, 733), ('principiis tamen in rerum fecere ruinas', 740, 740)]:
    inline(p, a, b); assert _norm(p.split('…')[0]) in _norm(md), f'not quoted: {p}'

eq('essay marks: AO2 and AO3', (10, 10, 10 + 10), (10, 10, 20)); has(md, 'AO2, 9/10', 'AO3, 9/10', 'Level 5, 18/20')
eq('levels', [(1, 4), (5, 8), (9, 12), (13, 16), (17, 20)][-1], (17, 20)); has(md, '1–4, 5–8, 9–12, 13–16 and 17–20')
eq('time for 20 marks', (round(75 * 1.6), round(20 * 1.6), 32 - 5), (120, 32, 27)); has(md, '1.6 minutes a mark', 'about 32 minutes', 'plan for 5 minutes, write for 27 and check for 3')
eq('paper total', 27 + 28 + 20, 75); has(md, 'which makes 75 in all')
has(md, 'Level 3 at most: 12 marks', 'Level 4 at most: 16 marks', 'seven lines in all')
eq('seven sections', len(secs), 7)
essay = md.split(':::eg A Level 5 essay, marked')[1].split('**Marking')[0]
w = wordcount(essay.replace('*', ''))
assert 500 <= w <= 1000, f'essay length {w}'

n = quotes(md, 'lucretius', 'lucretius-rest', ours=[])
assert n >= 25, n
print(f'ok: {n} Roman phrases checked, essay {w} words, {wordcount(md)} words in the file')
