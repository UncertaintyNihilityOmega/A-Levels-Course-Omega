"""data/lat_scan_lib.py: scansion by rule, for the checks of lat.s.scansion and lat.s.unseenverse and for data/lat_scan_build.py.

Input: one line with a macron on every vowel that is long by nature (a diphthong needs none), in OCR's spelling (v, i, qu).
  scan_line(line, 'hex') or scan_line(line, 'pent')  ->  Line, or AssertionError when the line does not fit (or fits two ways)
Line fields
  .syl      live syllables in order: t (plain text), w 'L'|'S', kind 'nature'|'diph'|'pos'|'short'|'mute'|'last', why (reason), foot 0..5, word
  .el       elided syllables: t, word, why, prodel flag; .seq gives the line order, ('s', i) or ('e', i)
  .feet     'D' and 'S' for the feet, then '6' (long + anceps) in a hexameter;  pentameter: D/S, D/S, 'h', D, D, 'x'
  .pattern  letters of the full feet only: hexameter five letters, pentameter four (feet 1, 2, 4, 5)
  .marked   the line as printed in the chapter: a mark on each vowel, | between feet (|| in the middle of a pentameter),
            (um) for an elided piece, and × for the last syllable (which has no mark of its own)
  .caesura  hexameter: 'penthemimeral' | 'trochaic' | 'hephthemimeral' | 'none'; .bucolic: word ends after the fourth foot
Rules used: long by nature (macron, diphthong); long by position (two consonants, x, z, counting across words, h ignored, qu one
  consonant, consonantal i and v); a mute + liquid cluster inside a word, or at the start of the next word after a final vowel, may
  be long or short and the metre decides; elision of a final vowel, diphthong or vowel + m before a vowel or h; est after a vowel or -m loses its e."""
import re, unicodedata

MAC = dict(zip('āēīōūĀĒĪŌŪ', 'aeiouAEIOU'))
def plain(s): return ''.join(MAC.get(c, c) for c in unicodedata.normalize('NFC', s))
VOWELS = 'aeiouy'
MUTE = ('p', 'b', 't', 'd', 'c', 'g', 'ph', 'th', 'ch')
DIPH_OK = ('ae', 'au', 'oe')
EU_WORDS = {'heu', 'seu', 'neu', 'ceu', 'eheu'}
UI_WORDS = {'cui', 'huic', 'hui'}
SU_WORDS = ('suad', 'suav', 'sues', 'suet')

class Tok:
    def __init__(self, kind, txt, n=0, unit='', nature=False, word=0):
        self.kind, self.txt, self.n, self.unit, self.nature, self.word = kind, txt, n, unit, nature, word
        self.elided = False; self.prodel = False
    def __repr__(self): return f'{self.kind}:{self.txt}'

def tokenize(word, wi):
    w = unicodedata.normalize('NFC', word); lw = w.lower(); pw = plain(lw)
    toks = []; i = 0; n = len(w)
    def add(*a, **k): toks.append(Tok(*a, word=wi, **k))
    while i < n:
        c = lw[i]; p = pw[i]; nxt = pw[i + 1] if i + 1 < n else ''
        prev_v = bool(toks) and toks[-1].kind == 'V'
        if p == 'q' and nxt == 'u': add('C', w[i:i + 2], 1, 'qu'); i += 2; continue
        if p == 'g' and nxt == 'u' and toks and toks[-1].unit == 'n' and i + 2 < n and pw[i + 2] in VOWELS:
            add('C', w[i:i + 2], 1, 'gu'); i += 2; continue
        if p == 's' and nxt == 'u' and i == 0 and pw.startswith(SU_WORDS) and i + 2 < n and pw[i + 2] in VOWELS:
            add('C', w[i:i + 2], 1, 'su'); i += 2; continue
        if p in 'pct' and nxt == 'h': add('C', w[i:i + 2], 1, p + 'h'); i += 2; continue
        if p == 'h': add('H', w[i]); i += 1; continue
        if p in 'xz': add('C', w[i], 2, p); i += 1; continue
        if p in VOWELS:
            if c in 'āēīōū': add('V', w[i], nature=True, unit='nature'); i += 1; continue
            if c == 'i' and ((i == 0 and nxt in VOWELS) or (prev_v and nxt in VOWELS)):
                if prev_v: add('C', w[i], 2, 'jj')
                else: add('C', w[i], 1, 'j')
                i += 1; continue
            two = pw[i:i + 2]
            if two in DIPH_OK and lw[i:i + 2] == two: add('V', w[i:i + 2], nature=True, unit='diph'); i += 2; continue
            if (two == 'ui' and pw in UI_WORDS) or (two == 'eu' and pw in EU_WORDS):
                add('V', w[i:i + 2], nature=True, unit='diph'); i += 2; continue
            add('V', w[i], nature=False, unit='short'); i += 1; continue
        add('C', w[i], 1, p); i += 1
    return toks

def analyse(line):
    words = re.sub(r'[^\w\s]', ' ', unicodedata.normalize('NFC', line)).split()
    wt = [tokenize(w, k) for k, w in enumerate(words)]
    for k in range(len(words) - 1):
        a, b = wt[k], wt[k + 1]
        first = next((t for t in b if t.kind != 'H'), None)
        ends = None
        if a and a[-1].kind == 'V': ends = a[-1]
        elif len(a) >= 2 and a[-1].kind == 'C' and a[-1].unit == 'm' and a[-2].kind == 'V': ends = a[-2]
        if ends is None or first is None: continue
        if plain(words[k + 1]).lower() in ('est', 'es') and b[0].kind == 'V':
            b[0].prodel = True; continue
        if first.kind == 'V': ends.elided = True
    return words, wt

class Syl:
    def __init__(self, v, word): self.v, self.word, self.pre, self.post = v, word, [], []
    @property
    def dropped(self): return self.v.elided or self.v.prodel

def split_cluster(cons):
    """consonants between two vowels of one word -> (stay with the first syllable, go to the next), as in lat.f.sounds:
    one consonant goes on (a-mī-cus); otherwise the first stays (pu-el-la, ma-gis-ter); a stop + l or r goes on together (pa-trem); x stays (ex-i-tus)"""
    if len(cons) <= 1: return [], cons
    if len(cons) == 2 and cons[0].unit in MUTE and cons[1].unit in 'lr': return [], cons
    if cons[-1].unit in ('x', 'z'): return cons, []
    return cons[:1], cons[1:]

def syllables(wt):
    out = []
    for toks in wt:
        vi = [i for i, t in enumerate(toks) if t.kind == 'V']
        if not vi: continue
        segs = [Syl(toks[i], toks[i].word) for i in vi]
        segs[0].pre = toks[:vi[0]]
        for j, i in enumerate(vi):
            nxt = vi[j + 1] if j + 1 < len(vi) else len(toks)
            gap = toks[i + 1:nxt]
            if j + 1 == len(vi): segs[j].post = gap
            else:
                hs = [t for t in gap if t.kind == 'H']; cons = [t for t in gap if t.kind == 'C']
                stay, go = split_cluster(cons)
                segs[j].post = stay; segs[j + 1].pre = hs + go
        out += segs
    return out

def weights(order):
    """for every live syllable: the consonants up to the next live vowel, and the weight 'L', 'S', 'B' (mute + liquid) or 'x' (last)"""
    live = [i for i, s in enumerate(order) if not s.dropped]; res = []
    for pos, i in enumerate(live):
        s = order[i]; cons = list(s.post)
        j = i + 1
        while j < len(order):
            t = order[j]
            if t.dropped:
                if t.v.prodel: cons += [x for x in t.pre if x.kind == 'C'] + [x for x in t.post if x.kind == 'C']
                else: cons += [x for x in t.pre if x.kind == 'C'] + [x for x in t.post if x.kind == 'C' and x.unit != 'm']
                j += 1; continue
            cons += [x for x in t.pre if x.kind == 'C']; break
        cnt = sum(t.n for t in cons)
        if pos == len(live) - 1: w, kind = 'x', 'last'
        elif s.v.nature: w, kind = 'L', ('diph' if s.v.unit == 'diph' else 'nature')
        elif cnt >= 2:
            if len(cons) == 2 and cons[0].unit in MUTE and cons[1].unit in 'lr' and cons[0].word == cons[1].word: w, kind = 'B', 'mute'
            else: w, kind = 'L', 'pos'
        else: w, kind = 'S', 'short'
        res.append((i, w, kind, cons, cnt))
    return res

def fit(ws, metre):
    plan = [('D', 'S')] * 5 + [('6',)] if metre == 'hex' else [('D', 'S')] * 2 + [('h',)] + [('D',)] * 2 + [('x',)]
    PAT = {'D': 'LSS', 'S': 'LL', '6': 'L?', 'h': 'L', 'x': '?'}
    sols = []
    def go(i, f, feet, res):
        if f == len(plan):
            if i == len(ws): sols.append((feet, res))
            return
        for name in plan[f]:
            p = PAT[name]; seg = ws[i:i + len(p)]
            if len(seg) == len(p) and all(a == '?' or b in ('B', a) for a, b in zip(p, seg)):
                go(i + len(p), f + 1, feet + [name], res + [(x if x != 'B' else a) for a, x in zip(p, seg)])
    go(0, 0, [], []); return sols

class Line: pass

def scan_line(line, metre='hex'):
    words, wt = analyse(line); order = syllables(wt); ws = weights(order)
    sols = fit([w for (_, w, _, _, _) in ws], metre)
    assert sols, f'{line}: does not fit {metre}; weights {"".join(w for (_, w, _, _, _) in ws)}'
    assert len({tuple(s[0]) for s in sols}) == 1, f'{line}: fits more than one way: {sorted({"".join(s[0]) for s in sols})}'
    feet, resolved = sols[0]
    size = {'D': 3, 'S': 2, '6': 2, 'h': 1, 'x': 1}
    foot_of = [fi for fi, name in enumerate(feet) for _ in range(size[name])]
    L = Line(); L.words = words; L.metre = metre; L.feet = feet; L.plain = plain(line)
    L.pattern = ''.join(f for f in feet if f in 'DS')
    text_of = lambda s: ''.join(t.txt for t in s.pre) + s.v.txt + ''.join(t.txt for t in s.post)
    L.syl = []; L.el = []; L.seq = []; li = {i: k for k, (i, *_r) in enumerate(ws)}
    for i, s in enumerate(order):
        if i in li:
            k = li[i]; _, w, kind, cons, cnt = ws[k]
            L.syl.append(dict(t=plain(text_of(s)), w=resolved[k], kind=kind, foot=foot_of[k], word=s.word, cons=[plain(c.txt) for c in cons], cnt=cnt,
                              vowel=plain(s.v.txt), onset=len(plain(''.join(t.txt for t in s.pre)))))
            L.seq.append(('s', len(L.syl) - 1))
        else:
            L.el.append(dict(t=plain(text_of(s)), word=s.word, prodel=s.v.prodel, vowel=plain(s.v.txt), after=len(L.syl) - 1))
            L.seq.append(('e', len(L.el) - 1))
    reasons(L); caesura(L); L.marked = marked(L)
    return L

def reasons(L):
    syl = L.syl
    for k, s in enumerate(syl):
        kind, v, cons = s['kind'], s['vowel'], s['cons']
        nxt = syl[k + 1] if k + 1 < len(syl) else None
        cd = ' + '.join(cons)
        if kind == 'last': why = 'the last syllable of a line may count as long or short (anceps), so it is marked x'
        elif kind == 'nature': why = f'long by nature: the vowel {mac(v)} is a long vowel'
        elif kind == 'diph': why = f'long: the diphthong {v} is always long'
        elif kind == 'pos':
            if len(cons) == 1: why = f'long by position: {cons[0]} counts as two consonants'
            else: why = f'long by position: the vowel is followed by two consonants ({cd})'
        elif kind == 'mute':
            why = f'a mute and a liquid ({cd}) follow: the syllable may count as long or short, and here the metre makes it {"long" if s["w"] == "L" else "short"}'
        else:
            if not cons: why = 'short: a short vowel before another vowel'
            else: why = f'short: a short vowel before one consonant ({cons[0]})'
        s['why'] = why
    for e in L.el:
        if e['prodel']: e['why'] = 'est after a vowel or -m loses its e: the syllable is not counted'
        else:
            nw = L.words[e['word'] + 1]
            lost = e['vowel'] + ('m' if e['t'].endswith('m') else '')
            e['why'] = f'elided: the final {lost} of {L.words[e["word"]]} is lost before {nw}, which begins with a vowel or h'

def mac(v):
    return {'a': 'ā', 'e': 'ē', 'i': 'ī', 'o': 'ō', 'u': 'ū'}.get(v[:1].lower(), v)

def caesura(L):
    syl = L.syl
    ends = {k for k, s in enumerate(syl) if k + 1 >= len(syl) or syl[k + 1]['word'] != s['word']}
    L.word_ends = ends
    fs = {}
    for k, s in enumerate(syl): fs.setdefault(s['foot'], k)
    if L.metre == 'hex':
        k3, k4, k5 = fs[2], fs[3], fs[4]
        L.caesura_all = [n for n, ok in (('penthemimeral', k3 in ends), ('trochaic', L.feet[2] == 'D' and k3 + 1 in ends), ('hephthemimeral', k4 in ends)) if ok]
        L.caesura = L.caesura_all[0] if L.caesura_all else 'none'; L.bucolic = (k5 - 1) in ends
    else:
        L.caesura_all = []; L.caesura = 'break' if fs[2] in ends else 'none'; L.bucolic = False

def mark_vowel(txt, w):
    base = plain(txt)
    return unicodedata.normalize('NFC', base[0] + {'L': '̄', 'S': '̆'}[w]) + base[1:]

def marked(L):
    syl = L.syl; out = ''; prev = None; pending = None
    for typ, i in L.seq:
        if typ == 's':
            s = syl[i]
            if s['kind'] == 'last': txt = s['t']
            else: txt = s['t'][:s['onset']] + mark_vowel(s['vowel'], s['w']) + s['t'][s['onset'] + len(s['vowel']):]
            if prev is not None:
                if pending: out += pending if prev == s['word'] else ' ' + pending + ' '
                elif prev != s['word']: out += ' '
            out += txt; prev = s['word']; pending = None
            if i + 1 < len(syl) and syl[i + 1]['foot'] != s['foot']:
                pending = '||' if (L.metre == 'pent' and s['foot'] == 2) else '|'
        else:
            e = L.el[i]
            if prev is not None and prev != e['word']:
                out += (' ' + pending + ' ') if pending else ' '; pending = None
            out += '(e)st' if e['prodel'] else '(' + e['t'] + ')'; prev = e['word']
    return out + ' ×'

if __name__ == '__main__':
    L = scan_line('arma virumque canō Trōiae quī prīmus ab ōrīs')
    print(L.pattern, L.marked, L.caesura)
