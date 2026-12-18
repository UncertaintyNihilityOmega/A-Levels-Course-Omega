"""data/p12_unmatched.py <chapter-id> <sources,...>: prints every Latin span of 4 or more words that is in none of the sources (used to build the ours lists of the P12 checks)."""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from latlib import *
from latlib import _norm
cid, srcs = sys.argv[1], sys.argv[2].split(',')
md = chapter(cid); src = [_norm(' '.join(text(n).values())) for n in srcs]
cand = re.findall(r'(?<![*\w])\*(?!\*)([^*\n]+?)\*(?!\*)', md); passage = False
for l in md.splitlines():
    if l.startswith('> **'): passage = True; continue
    if not l.startswith('> '): passage = False
    elif passage: cand.append(re.sub(r'^\s*>\s*|<sup>.*?</sup>|<[^>]+>|\*|\\$', '', l))
cand = [q for q in cand if not (q.count(',') >= 2 and re.search('[āēīōū]', q))]
seen = []
for q in cand:
    for piece in re.split(r'…|\.\.\.', q):
        p = _norm(re.sub(r'^\s*\d+\s', '', piece))
        if len(p.split()) < 4 or p in seen: continue
        if not any(f' {p} ' in f' {s} ' for s in src): seen.append(p); print(repr(piece.strip()))
