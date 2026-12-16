"""data/latlib.py: shared helpers for checks/<id>.py. Use them at the top of a check with:

  import sys; from pathlib import Path
  ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
  from latlib import *
  md = chapter('lat.g.participles')

Paradigms (macrons as in Allen and Greenough):
  noun('servus', 'servī', 'm')            -> {('sg','nom'): 'servus', ...}; i-stems: noun('cīvis','cīvis','m', istem=True)
  adj('bonus', 'bona', 'bonum')           -> {('sg','nom','m'): 'bonus', ...}; adj3('ingēns','ingēns','ingentis')
  comparative('altior')                   -> declined as adj3 without i-stem
  verb(1, 'amō', 'amāre', 'amāv', 'amāt') -> {('pres','ind','act'): [6 forms], ..., ('part','pres'): 'amāns', ...}
            conjugations 1, 2, 3, '3io', 4; persons in the order 1sg 2sg 3sg 1pl 2pl 3pl
Text:
  strip(s)                 without macrons, lower case
  has(md, *forms)          every form is printed in the chapter (with its macrons)
  rows(md)                 the cells of every Markdown table row
  quotes(md, 'livy', ours=[...])   every Latin phrase of 4 or more words in *italics*, and every passage line, is found
                           word for word in data/texts/<name>.txt, or is listed in ours (our own practice sentences)
  wordcount(s)             space-separated words (the course's one counting rule)
Verse:
  scansions('arma virumque canō Trōiae quī prīmus ab ōrīs', 'hex')  -> every possible pattern, e.g. 'DDSSDx'
  assert_scan(line_with_macrons, 'DDSSD', 'hex')      five feet given (the sixth is always - x); 'pent': 'DS|' + 'DD'
"""
import re, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CASES = ('nom', 'voc', 'acc', 'gen', 'dat', 'abl')
LONG = dict(zip('āēīōūȳĀĒĪŌŪ', 'aeiouyAEIOU'))

def strip(s): return ''.join(LONG.get(c, c) for c in unicodedata.normalize('NFC', s)).lower()
def chapter(cid): return (ROOT / 'chapters' / f'{cid}.md').read_text(encoding='utf-8')
def wordcount(s): return len(s.split())
def text(name): return dict(l.split('\t', 1) for l in (ROOT / 'data' / 'texts' / f'{name}.txt').read_text(encoding='utf-8').splitlines() if '\t' in l)
def eq(label, got, want): assert got == want, f'{label}: rule gives {got!r}, chapter says {want!r}'

# ---------- nouns and adjectives
def noun(nom, gen, gender, istem=False, voc=None):
    f = {}
    def put(num, vals):
        for c, v in zip(CASES, vals): f[(num, c)] = v
    n = gender == 'n'
    if gen.endswith('ae'):
        s = gen[:-2]; put('sg', [nom, nom, s+'am', s+'ae', s+'ae', s+'ā']); put('pl', [s+'ae', s+'ae', s+'ās', s+'ārum', s+'īs', s+'īs'])
    elif gen.endswith(('ēī', 'eī')):
        s = gen[:-2]; put('sg', [nom, nom, s+'em', gen, gen, s+'ē']); put('pl', [s+'ēs', s+'ēs', s+'ēs', s+'ērum', s+'ēbus', s+'ēbus'])
    elif gen.endswith('ūs'):
        s = gen[:-2]
        if n: put('sg', [nom, nom, nom, gen, s+'ū', s+'ū']); put('pl', [s+'ua']*3 + [s+'uum', s+'ibus', s+'ibus'])
        else: put('sg', [nom, nom, s+'um', gen, s+'uī', s+'ū']); put('pl', [s+'ūs']*3 + [s+'uum', s+'ibus', s+'ibus'])
    elif gen.endswith('ī'):
        s = gen[:-1]
        if n: put('sg', [nom, nom, nom, gen, s+'ō', s+'ō']); put('pl', [s+'a']*3 + [s+'ōrum', s+'īs', s+'īs'])
        else:
            v = voc or (s+'e' if nom.endswith('us') else nom)
            put('sg', [nom, v, s+'um', gen, s+'ō', s+'ō']); put('pl', [s+'ī', s+'ī', s+'ōs', s+'ōrum', s+'īs', s+'īs'])
    elif gen.endswith('is'):
        s = gen[:-2]; gp = s + ('ium' if istem else 'um')
        if n:
            neut_i = istem == 'pure'       # mare, animal: ablative -ī, plural -ia
            put('sg', [nom, nom, nom, gen, s+'ī', s+('ī' if neut_i else 'e')]); put('pl', [s+('ia' if neut_i else 'a')]*3 + [gp, s+'ibus', s+'ibus'])
        else: put('sg', [nom, nom, s+'em', gen, s+'ī', s+'e']); put('pl', [s+'ēs']*3 + [gp, s+'ibus', s+'ibus'])
    else: raise ValueError(gen)
    return f

def adj(m, f_, n):
    s = f_[:-1]; out = {}
    for g, tab in (('m', noun(m, s+'ī', 'm')), ('f', noun(f_, s+'ae', 'f')), ('n', noun(n, s+'ī', 'n'))):
        for k, v in tab.items(): out[k + (g,)] = v
    return out

def adj3(mf, n, gen, abl='ī', istem=True):
    """third declension: adj3('ingēns','ingēns','ingentis'); participle used as a verb: abl='e'; comparative: istem=False, abl='e'"""
    s = gen[:-2]; out = {}
    for g in 'mfn':
        if g == 'n': sg = [n, n, n, gen, s+'ī', s+abl]; pl = [s+('ia' if istem else 'a')]*3
        else: sg = [mf, mf, s+'em', gen, s+'ī', s+abl]; pl = [s+'ēs']*3
        pl += [s+('ium' if istem else 'um'), s+'ibus', s+'ibus']
        for c, a, b in zip(CASES, sg, pl): out[('sg', c, g)] = a; out[('pl', c, g)] = b
    return out
def comparative(mf): return adj3(mf, mf[:-2] + 'us', mf[:-2] + 'ōris', abl='e', istem=False)

# ---------- verbs
_E = {
 ('pres','ind','act'): {1:'ō ās at āmus ātis ant', 2:'eō ēs et ēmus ētis ent', 3:'ō is it imus itis unt', '3io':'iō is it imus itis iunt', 4:'iō īs it īmus ītis iunt'},
 ('pres','ind','pass'): {1:'or āris ātur āmur āminī antur', 2:'eor ēris ētur ēmur ēminī entur', 3:'or eris itur imur iminī untur', '3io':'ior eris itur imur iminī iuntur', 4:'ior īris ītur īmur īminī iuntur'},
 ('pres','subj','act'): {1:'em ēs et ēmus ētis ent', 2:'eam eās eat eāmus eātis eant', 3:'am ās at āmus ātis ant', '3io':'iam iās iat iāmus iātis iant', 4:'iam iās iat iāmus iātis iant'},
 ('pres','subj','pass'): {1:'er ēris ētur ēmur ēminī entur', 2:'ear eāris eātur eāmur eāminī eantur', 3:'ar āris ātur āmur āminī antur', '3io':'iar iāris iātur iāmur iāminī iantur', 4:'iar iāris iātur iāmur iāminī iantur'},
 ('fut','ind','act'): {1:'ābō ābis ābit ābimus ābitis ābunt', 2:'ēbō ēbis ēbit ēbimus ēbitis ēbunt', 3:'am ēs et ēmus ētis ent', '3io':'iam iēs iet iēmus iētis ient', 4:'iam iēs iet iēmus iētis ient'},
 ('fut','ind','pass'): {1:'ābor āberis ābitur ābimur ābiminī ābuntur', 2:'ēbor ēberis ēbitur ēbimur ēbiminī ēbuntur', 3:'ar ēris ētur ēmur ēminī entur', '3io':'iar iēris iētur iēmur iēminī ientur', 4:'iar iēris iētur iēmur iēminī ientur'},
}
_BAM = 'bam bās bat bāmus bātis bant'.split(); _BAR = 'bar bāris bātur bāmur bāminī bantur'.split()
_M = 'm s t mus tis nt'.split(); _R = 'r ris tur mur minī ntur'.split()
_SUM = {'pres':'sum es est sumus estis sunt', 'imp':'eram erās erat erāmus erātis erant', 'fut':'erō eris erit erimus eritis erunt', 'spres':'sim sīs sit sīmus sītis sint', 'simp':'essem essēs esset essēmus essētis essent'}
def _subj(inf, ends):      # amāre + m, s, t...: the vowel is long except before -m, -t, -nt, -r, -ntur
    b = inf[:-1]
    return [b + ('e' if e in ('m', 't', 'nt', 'r', 'ntur') else 'ē') + e for e in ends]
def verb(conj, p1, inf, perf=None, sup=None):
    cut = {1:1, 2:2, 3:1, '3io':2, 4:2}[conj]; s = p1[:-cut]; v = {}
    for k, t in _E.items(): v[k] = [s + e for e in t[conj].split()]
    link = {1:'ā', 2:'ē', 3:'ē', '3io':'iē', 4:'iē'}[conj]
    v['imp','ind','act'] = [s + link + e for e in _BAM]; v['imp','ind','pass'] = [s + link + e for e in _BAR]
    v['imp','subj','act'] = _subj(inf, _M); v['imp','subj','pass'] = _subj(inf, _R)
    v['inf','pres','act'] = inf; v['inf','pres','pass'] = (s + 'ī') if conj in (3, '3io') else inf[:-1] + 'ī'
    v['impv','sg'] = inf[:-2]; v['impv','pl'] = (s + 'ite') if conj in (3, '3io') else inf[:-2] + 'te'
    th = {1:'a', 2:'e', 3:'e', '3io':'ie', 4:'ie'}[conj]; tl = {'a':'ā', 'e':'ē', 'ie':'iē'}[th]
    v['part','pres'] = s + tl + 'ns'; v['part','pres','gen'] = s + th + 'ntis'; v['gerundive'] = s + th + 'ndus'; v['gerund'] = s + th + 'ndum'
    if perf:
        for k, t in ((('perf','ind','act'), 'ī istī it imus istis ērunt'), (('plup','ind','act'), 'eram erās erat erāmus erātis erant'), (('futp','ind','act'), 'erō eris erit erimus eritis erint'),
                     (('perf','subj','act'), 'erim eris erit erimus eritis erint'), (('plup','subj','act'), 'issem issēs isset issēmus issētis issent')): v[k] = [perf + e for e in t.split()]
        v['inf','perf','act'] = perf + 'isse'
    if sup:
        P = [sup + 'us']*3 + [sup + 'ī']*3
        for k, t in ((('perf','ind','pass'), 'pres'), (('plup','ind','pass'), 'imp'), (('futp','ind','pass'), 'fut'), (('perf','subj','pass'), 'spres'), (('plup','subj','pass'), 'simp')):
            v[k] = [f'{a} {b}' for a, b in zip(P, _SUM[t].split())]
        v['part','perf'] = sup + 'us'; v['part','fut'] = sup + 'ūrus'; v['inf','perf','pass'] = sup + 'um esse'; v['inf','fut','act'] = sup + 'ūrum esse'; v['supine'] = sup + 'um'
    return v

# ---------- the chapter's text
def has(md, *forms):
    for f in forms: assert re.search(rf'(?<![^\W\d_]){re.escape(f)}(?![^\W\d_])', md), f'not printed in the chapter: {f}'
def rows(md): return [[c.strip().strip('*').strip() for c in l.strip().strip('|').split('|')] for l in md.splitlines() if l.lstrip().startswith('|') and not re.match(r'^\s*\|[\s:|-]+\|?\s*$', l)]
_norm = lambda s: ' '.join(re.sub(r'[^\w\s]', ' ', strip(s).replace('j', 'i')).split())
def quotes(md, *sources, ours=(), minwords=4):
    """Latin in italics or in a '> ' passage line (the bold reference line is skipped). '…' splits a quotation into pieces."""
    src = [_norm(' '.join(text(n).values())) for n in sources]; mine = {_norm(o) for o in ours}; used = set(); n = 0
    cand = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md); passage = False
    for l in md.splitlines():                                    # a passage is a '> ' block whose first line is a bold reference
        if l.startswith('> **'): passage = True; continue
        if not l.startswith('> '): passage = False
        elif passage: cand.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
    cand = [q for q in cand if not (q.count(',') >= 2 and re.search('[āēīōū]', q))]     # principal parts are not quotations
    for q in cand:
        for piece in re.split(r'…|\.\.\.', q):
            p = _norm(re.sub(r'^\s*\d+\s', '', piece))
            if len(p.split()) < minwords: continue
            if p in mine: used.add(p); continue
            assert any(f' {p} ' in f' {s} ' for s in src), f'Latin not found in {sources} nor listed as ours: {piece!r}'
            n += 1
    assert not mine - used, f'listed as ours but not in the chapter: {sorted(mine - used)[:3]}'
    return n

# ---------- scansion
_V = 'aeiouy'
def _syll(line):
    """syllables of a line with macrons: list of 'L' (long), 'S' (short) or 'B' (either: mute + liquid)"""
    w = re.sub(r'[^\w\s]', '', unicodedata.normalize('NFC', line).lower()).replace('qu', 'q').split()
    w = [re.sub(r'^i(?=[aeiouāēīōū])', 'j', x) for x in w]
    w = [re.sub(r'(?<=[aeiouāēīōū])i(?=[aeiouāēīōū])', 'jj', x) for x in w]      # maior, Troia: i counts double
    w = [re.sub(r'ng[u](?=[aeiouāēīōū])', 'nq', x) for x in w]
    isv = lambda c: strip(c) in _V
    for i in range(len(w) - 1):                                                   # elision, and 'est' losing its e
        m = re.match(r'^(.*?)(ae|au|oe|[aeiouyāēīōūȳ])m?$', w[i])
        if m and re.match(r'^h?[aeiouyāēīōūȳ]', w[i+1]):
            if w[i+1] in ('est', 'es') : w[i+1] = w[i+1][1:]; w[i] = w[i]; continue
            w[i] = m.group(1)
    s = ''.join(x + '_' for x in w if x)
    vs = []; i = 0
    while i < len(s):
        if isv(s[i]):
            d = s[i:i+2] in ('ae', 'au', 'oe') or (s[i:i+2] == 'eu' and s[i-1:i+3] not in ('deus', 'meus', 'reus') and s[i:i+3] not in ('eus', 'eum'))
            vs.append((i, i + (2 if d else 1), d or s[i] in LONG)); i += 2 if d else 1
        else: i += 1
    out = []
    for k, (a, b, lng) in enumerate(vs):
        if lng: out.append('L'); continue
        nxt = vs[k+1][0] if k + 1 < len(vs) else len(s)
        gap = s[b:nxt]; c = gap.replace('_', '').replace('h', '')
        if 'x' in c or 'z' in c or len(c) >= 2:
            if len(c) == 2 and c[0] in 'pbtdcgf' and c[1] in 'lr' and not (gap[0] != '_' and '_' in gap[1:2] ): out.append('B' if not gap.startswith('_') else 'S')
            else: out.append('L')
        else: out.append('S')
    return out
def _fit(syl, feet):
    pats = {'D': 'LSS', 'S': 'LL'}; res = []
    def go(i, f, acc):
        if f == len(feet):
            if i == len(syl): res.append(''.join(acc))
            return
        for name in feet[f]:
            p = pats.get(name) or {'x': '?', 'h': 'L', 'X': 'L?'}[name]
            seg = syl[i:i+len(p)]
            if len(seg) == len(p) and all(x == '?' or y == 'B' or x == y for x, y in zip(p, seg)): go(i + len(p), f + 1, acc + [name])
    go(0, 0, []); return res
def scansions(line, metre='hex'):
    feet = [['D', 'S']]*5 + [['X']] if metre == 'hex' else [['D', 'S']]*2 + [['h']] + [['D']]*2 + [['x']]
    return sorted({p.replace('X', '').replace('h', '|').replace('x', '') for p in _fit(_syll(line), feet)})
def assert_scan(line, pattern, metre='hex'):
    got = scansions(line, metre); assert pattern in got, f'{line}: possible scansions {got}, chapter says {pattern}; syllables {"".join(_syll(line))}'

if __name__ == '__main__':
    assert noun('cōnsul', 'cōnsulis', 'm')['pl', 'acc'] == 'cōnsulēs' and noun('mare', 'maris', 'n', istem='pure')['sg', 'abl'] == 'marī'
    a = verb(1, 'amō', 'amāre', 'amāv', 'amāt'); r = verb(3, 'regō', 'regere', 'rēx', 'rēct'); c = verb('3io', 'capiō', 'capere', 'cēp', 'capt'); au = verb(4, 'audiō', 'audīre', 'audīv', 'audīt'); mo = verb(2, 'moneō', 'monēre', 'monu', 'monit')
    assert a['imp','subj','act'] == ['amārem', 'amārēs', 'amāret', 'amārēmus', 'amārētis', 'amārent'] and a['imp','subj','pass'][1] == 'amārēris'
    assert r['part','pres'] == 'regēns' and c['part','pres','gen'] == 'capientis' and c['impv','sg'] == 'cape' and au['impv','pl'] == 'audīte' and r['inf','pres','pass'] == 'regī' and mo['inf','pres','pass'] == 'monērī' and c['imp','ind','act'][0] == 'capiēbam'
    assert_scan('arma virumque canō Trōiae quī prīmus ab ōrīs', 'DDSSD')
    assert_scan('lītora multum ille et terrīs iactātus et altō', 'DSSSD')
    assert_scan('praefuerat templō multōs ea rīte per annōs', 'DSSDD'); assert_scan('invītā peragēns trīstia sacra manū', 'SD|DD', 'pent')
    print('ok latlib')
