# checks/englang.f.sentences.py: text lengths, sentence counts, the periodic sentence and quotations
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
ex = [c.text(f"Extract {n}") for n in range(1, 8)]
a, b, cc, d = [c.text(f"Text {x}") for x in "ABCD"]

def sentences(s):
    return [x for x in re.split(r"(?<=[.?!])\s+", s) if x.strip()]

na = c.length(a.replace("Sign ", "").replace("Leaflet ", ""), 90, 110)   # "a 100-word warning sign and leaflet"
nb = c.length(b, 100, 120)   # "a tense 110-word story paragraph"
nc = c.length(cc, 90, 130)   # the same events in one periodic sentence
nd = c.length(d, 80, 100)    # "a politician's 90-word apology"

assert len(sentences(cc)) == 1 and cc.endswith("Mara knew who it was."), "Text C must be one sentence ending in its main clause"
assert len(sentences(b)) >= 20
assert max(len(s.split()) for s in sentences(b)) <= 10, "Text B is simple, short sentences"

# Text D never has a first-person singular apology
assert not re.search(r"\b(I|we|We)\b", d), "Text D avoids naming the person"
assert d.count("Our") == 1

# the long noun phrase of the listing and the worked example's noun phrase length
np_eg = "the rusty iron gate at the end of the lane that nobody locks"
assert np_eg in c.src and len(np_eg.split()) == 13

c.quotes([*ex, a, b, cc, d])
print(f"ok (A {na}, B {nb}, C {nc}, D {nd})")
