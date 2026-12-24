# checks/englang.f.verbs.py: text lengths, voice counts in the four reports, figure positions and quotations
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
ex = [c.text(f"Extract {n}") for n in range(1, 6)]
a, b, cc, d, e, f = [c.text(f"Text {x}") for x in "ABCDEF"]

total = sum(c.length(t, 20, 40) for t in (a, b, cc, d))   # one report told four times, about 30 words each
assert 100 <= total <= 140, total
ne = c.length(e, 65, 90)
nf = c.length(f, 90, 120)    # "a 100-word sports commentary"

# the four versions do what the table says: passives in B and C, no 'by' agent in C, nouns in D
pp = r"\b(was|were) (broken|thrown|found)\b"
assert len(re.findall(pp, a)) == 0 and len(re.findall(pp, b)) == 3 and len(re.findall(pp, cc)) == 3
assert " by " in b and " by " not in cc
assert all(w in d for w in ("breakage", "throwing", "discovery"))

# modal verbs on the rule sheet, strongest to weakest, as the text says
for w in ("must sign", "must not", "should return", "ought to", "may use", "can borrow", "might like", "will be fined", "shall have"):
    assert w in e, w

# timeline figure: the now line is at x = 220, past dots are left of it, the perfect arrow stops just short of it
svg = c.src
assert 'x1="80" y1="374" x2="208"' in svg and 'x1="220" y1="364" x2="220"' in svg
assert 208 <= 220 - 10

c.quotes([*ex, a, b, cc, d, e, f])
print(f"ok (A–D {total}, E {ne}, F {nf})")
