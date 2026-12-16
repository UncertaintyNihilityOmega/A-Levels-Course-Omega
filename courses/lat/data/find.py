"""data/find.py: where does a Latin phrase stand? py data/find.py "timeo Danaos" ["another phrase" ...]
Searches every cached edition (data/fetch.py works) and prints work, reference and the line or section.
A pattern may contain regular expressions: py data/find.py "\\bne\\b \\w+ \\w+(et|it|erent)\\b" --in livy --max 20"""
import sys, re
from fetch import WORKS, SRC, units, ocr_spelling, lower_starts
from latlib import _norm
def find(pat, only=None, most=6, width=420):
    n = 0; rx = re.compile(pat if any(c in pat for c in '\\[(+') else r'\b' + re.escape(_norm(pat)) + r'\b')
    for w in WORKS:
        if only and w not in only: continue
        if not (SRC / (WORKS[w][0].split('/')[-1].replace('.perseus', '') + '.xml')).exists(): continue
        for r, s in units(w):
            m = rx.search(_norm(s))
            if m:
                t = lower_starts(ocr_spelling(s)); yield w, r, t if len(t) <= width else t[:width] + ' ...'; n += 1
                if n >= most: return
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]; only = most = None
    if '--in' in a: i = a.index('--in'); only = a[i+1].split(','); del a[i:i+2]
    if '--max' in a: i = a.index('--max'); most = int(a[i+1]); del a[i:i+2]
    for p in a:
        got = list(find(p, only, most or 6)); print(f'## {p}' + ('' if got else '   NOT FOUND'))
        for w, r, t in got: print(f'{w} {r}\t{t}')
