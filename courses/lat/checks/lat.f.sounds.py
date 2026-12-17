# checks/lat.f.sounds.py: syllable division, weight and stress by rule; the Aeneid line; the counts
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
md = chapter('lat.f.sounds'); R = rows(md)

LONGV = 'āēīōū'; VOW = set('aeiouy' + LONGV)
STOPS = set('pbtdcgf'); LIQ = set('lr')

def syllabify(w):
    """(syllables, weights 'H'/'L', index of the stressed syllable). Input has macrons on long vowels; qu is one consonant, x is two."""
    s = w.lower().replace('qu', 'Q'); toks = []; i = 0
    while i < len(s):
        c = s[i]
        if c == 'x': toks.append(('x', 'X'))
        elif s[i:i+2] in ('ae', 'au', 'oe'): toks.append((s[i:i+2], 'D')); i += 1
        elif c == 'i' and i == 0 and s[1:2] in VOW: toks.append(('i', 'C'))          # consonant i at the start (iam, iuvenis)
        elif c in VOW: toks.append((c, 'L' if c in LONGV else 'S'))
        else: toks.append((c, 'C'))
        i += 1
    nuc = [k for k, t in enumerate(toks) if t[1] in 'DLS']; bounds = []
    for a, b in zip(nuc, nuc[1:]):
        cl = list(range(a + 1, b))
        if not cl: bounds.append(b)
        elif len(cl) == 1: bounds.append(cl[0] + (1 if toks[cl[0]][1] == 'X' else 0))     # x is two consonants: it stays with the vowel before
        elif toks[cl[-2]][0] in STOPS and toks[cl[-1]][0] in LIQ: bounds.append(cl[-2])
        else: bounds.append(cl[-1])
    starts = [0] + bounds; ends = bounds + [len(toks)]
    parts = [''.join(t[0] for t in toks[a:b]).replace('Q', 'qu') for a, b in zip(starts, ends)]
    weights = ['H' if toks[nuc[n]][1] in 'DL' or any(t[1] in 'CX' for t in toks[nuc[n] + 1:b]) else 'L' for n, b in enumerate(ends)]
    N = len(parts); st = 0 if N <= 2 else (N - 2 if weights[N - 2] == 'H' else N - 3)
    return parts, weights, st

def show(w):
    p, wt, st = syllabify(w); return '-'.join(x.upper() if k == st else x for k, x in enumerate(p)), wt

# the table of divided words: every printed division, weight list and stress against the rule
WORDS = {}
for r in R:
    if len(r) == 4 and re.match(r"[^\s*]+\* '", r[0]) and '-' in r[1]:
        word = re.match(r'([^\s*]+)', r[0]).group(1); WORDS[word] = r
assert len(WORDS) == 9, list(WORDS)
for word, r in WORDS.items():
    d, wt = show(word); cell = r[1].replace('*', '')
    if word[0].isupper(): cell = cell[0].lower() + cell[1:]
    eq(f'division and stress of {word}', d, cell)
    eq(f'weights of {word}', ', '.join('heavy' if x == 'H' else 'light' for x in wt[:-1]), r[2])

# worked examples and practice answers
for w, want in (('senātor', 'se-NĀ-tor'), ('oppidum', 'OP-pi-dum'), ('rēgīna', 'rē-GĪ-na'), ('magister', 'ma-GIS-ter'), ('puer', 'PU-er'), ('fīlius', 'FĪ-li-us'),
                ('deus', 'DE-us'), ('nauta', 'NAU-ta'), ('poēta', 'po-Ē-ta'), ('aurum', 'AU-rum'), ('amīcus', 'a-MĪ-cus'), ('dominus', 'DO-mi-nus'), ('mālum', 'MĀ-lum')):
    eq(f'stress of {w}', show(w)[0], want)
for w, parts in (('senātor', 'se-nā-tor'), ('exitus', 'ex-i-tus'), ('patrem', 'pa-trem'), ('agricola', 'a-gri-co-la'), ('terra', 'ter-ra'), ('aqua', 'a-qua'), ('puellae', 'pu-el-lae'),
                 ('fīlius', 'fī-li-us'), ('aurum', 'au-rum'), ('poēta', 'po-ē-ta'), ('magister', 'ma-gis-ter'), ('oppidum', 'op-pi-dum'), ('mēnsa', 'mēn-sa')):
    eq(f'division of {w}', '-'.join(syllabify(w)[0]), parts)
has(md, 'se-nā-tor', 'ex-i-tus', 'pa-trem', 'a-gri-co-la', 'ter-ra', 'a-qua', 'ma-gis-ter', 'ma-gi-ster', 'pu-el-lae', 'fī-li-us', 'au-rum', 'po-ē-ta', 'op-pi-dum')
eq('first-syllable weights of aurum terra via fīlia', ''.join(syllabify(w)[1][0] for w in ('aurum', 'terra', 'via', 'fīlia')), 'HHLH')
eq('syllable counts', [len(syllabify(w)[0]) for w in ('puellae', 'fīlius', 'aurum', 'poēta', 'deus', 'amīcus', 'nauta')], [3, 3, 2, 3, 2, 3, 2])
eq('ter in terra is heavy, e is short', (syllabify('terra')[1][0], 'e' in LONGV), ('H', False))

# the Aeneid line: its metre proves the macrons, and the weights of the first words are as printed
line = 'arma virumque canō Trōiae quī prīmus ab ōrīs'
assert_scan(line, 'DDSSD'); assert strip(line) == 'arma virumque cano troiae qui primus ab oris'
syl = ''.join(''.join(syllabify(w)[1]) for w in 'arma virumque canō'.split()); eq('weights of arma virumque cano', syl, 'HLLHLLH')
has(md, 'arma virumque canō, Trōiae quī prīmus ab ōrīs', 'ar-ma vi-rum-que ca-nō')

# minimal pairs and the vowel-length rules
for plain, long_ in (('malum', 'mālum'), ('venit', 'vēnit'), ('liber', 'līber'), ('legit', 'lēgit'), ('os', 'ōs')):
    assert strip(long_) == plain; has(md, plain, long_)
has(md, 'mēnsa', 'cōnsul', 'īnferō', 'amant', 'amandus', 'nihil')

# the alphabet has 23 letters and no J, U, W
letters = 'A B C D E F G H I K L M N O P Q R S T V X Y Z'.split(); eq('letters of the alphabet', len(letters), 23); assert not {'J', 'U', 'W'} & set(letters)
assert '**23 letters**' in md

# words with a tail, the practice answers, and the two lines read aloud
for w, want in (('virum', 'VI-rum'), ('virumque', 'vi-RUM-que'), ('puellam', 'pu-EL-lam'), ('puellamque', 'pu-el-LAM-que'), ('dominumque', 'do-mi-NUM-que'), ('terrāsque', 'ter-RĀS-que'),
                ('videtne', 'vi-DET-ne'), ('nātūra', 'nā-TŪ-ra'), ('īnsula', 'ĪN-su-la'), ('fortūna', 'for-TŪ-na'), ('incola', 'IN-co-la'), ('audīre', 'au-DĪ-re')):
    eq(f'stress of {w}', show(w)[0], want)
for w, h in (('dominumque', 'H'), ('terrāsque', 'H'), ('videtne', 'H'), ('nātūra', 'H'), ('īnsula', 'L'), ('fortūna', 'H'), ('magister', 'H'), ('incola', 'L'), ('audīre', 'H')):
    P_, W_, S_ = syllabify(w); eq(f'weight of second-last of {w}', W_[-2], h)
for w, want in (('Iūlius', 'IŪ-li-us'), ('amīcōs', 'a-MĪ-cōs'), ('vocat', 'VO-cat'), ('Rōmam', 'RŌ-mam'), ('petit', 'PE-tit'), ('canō', 'CA-nō'), ('prīmus', 'PRĪ-mus'), ('ōrīs', 'Ō-rīs'), ('arma', 'AR-ma')):
    eq(f'stress of {w}', show(w)[0].lower(), want.lower())
eq('stress of eīs (two syllables)', [len(syllabify('eīs')[0]), syllabify('eīs')[2]], [2, 0]); eq('stress of Trōiae (first)', syllabify('Trōiae')[2], 0)
has(md, '**IŪ**-li-us a-**MĪ**-cōs **VO**-cat et **RŌ**-mam cum **E**-īs **PE**-tit', '**TRŌ**-iae quī **PRĪ**-mus ab **Ō**-rīs', '**vi-RUM-que**', '**pu-el-LAM-que**', 'do-mi-**NUM**-que')

n = quotes(md, 'aeneid', 'livy', ours=['Julius amicos uocat et Romam cum eis petit', 'Iulius amicos vocat et Romam cum eis petit'])
assert n >= 1, n
print(f'ok: {len(WORDS)} words divided by rule, {n} Roman phrases checked, {wordcount(md)} words in the file')
