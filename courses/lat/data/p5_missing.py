# data/p5_missing.py: lists every italic Latin phrase (4+ words) of a chapter that is not found in the named texts (helper for writing the checks)
import sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'data'))
from latlib import *
from latlib import _norm
cid = sys.argv[1]; srcs = sys.argv[2].split(',')
md = chapter(cid)
src = [_norm(' '.join(text(n).values())) for n in srcs]
cand = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md); passage = False
for l in md.splitlines():
    if l.startswith('> **'): passage = True; continue
    if not l.startswith('> '): passage = False
    elif passage: cand.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
cand = [q for q in cand if not (q.count(',') >= 2 and re.search('[āēīōū]', q))]
seen = set()
for q in cand:
    for piece in re.split(r'…|\.\.\.', q):
        p = _norm(re.sub(r'^\s*\d+\s', '', piece))
        if len(p.split()) < 4 or p in seen: continue
        seen.add(p)
        if not any(f' {p} ' in f' {s} ' for s in src): print('MISSING:', piece.strip())
