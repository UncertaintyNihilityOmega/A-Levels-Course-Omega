# checks/englang.f.words.py: text lengths, word-class counts and quotations in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
ex = [c.text(f"Extract {n}") for n in range(1, 9)]
ta, tb, tc, td, te = [c.text(f"Text {x}") for x in "ABCDE"]

na = c.length(ta, 90, 115)    # "a 100-word description using no adjectives"
nb = c.length(tb, 100, 160)   # the same with adjectives
nc = c.length(tc, 55, 70)     # two adverts of about 60 words
nd = c.length(td, 50, 70)
ne = c.length(te, 110, 130)   # weather report of about 120 words

def words(s):
    return [w for w in re.findall(r"[A-Za-z']+|\d+", s)]

assert (len(words(tc)), len(words(td))) == (61, 56), (len(words(tc)), len(words(td)))

# word-class counts in the two adverts: every listed word must be in the text, and the totals must match the table
verbs_c = "Pack Strap Go Climb squeeze sprint moves move Open stuff zip forget stitched tested dropped washed did Carry Worry".split()
adj_c = "last wet".split()
verbs_d = "is".split()
adj_d = ("light tough weatherproof restless Soft padded deep roomy main sleek hidden precious Rich warm "
         "Elegant practical compact generous perfect quiet busy wild muddy unforgettable").split()
for t, lst in ((tc, verbs_c + adj_c), (td, verbs_d + adj_d)):
    got = words(t)
    for w in lst:
        assert w in got, w
assert (len(verbs_c), len(verbs_d), len(adj_c), len(adj_d)) == (19, 1, 2, 24)
for line in ("| Words | 61 | 56 |", "| Main verbs | 19 | 1 |", "| Adjectives | 2 | 24 |"):
    assert line in c.src, line

# the adjective-free description really has none of the adjectives added in the second version
added = ("little stout striped neat green faded old magnificent black dented tiny thin skinny rusty crowded wide "
         "warm crackly sentimental fierce patched cheerful hopeful thick fresh stale hot narrow purple long frail").split()
for w in added:
    assert w not in [x.lower() for x in words(ta)], w
    assert w in [x.lower() for x in words(tb)], w

c.quotes([*ex, ta, tb, tc, td, te])
print(f"ok (A {na}, B {nb}, C {nc}, D {nd}, E {ne})")
