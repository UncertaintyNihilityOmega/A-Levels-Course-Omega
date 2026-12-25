# checks/englang.cla.interaction.py: transcripts (lines, symbols, overlaps), every quotation, the widget set "shop"
import sys, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
from langcheck import Chapter

c = Chapter(__file__)
src = c.src
texts = [c.text("Text %s:" % x) for x in "EFGH"]

def rows(x):
    out = []
    for l in c.block("Text %s:" % x).splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\w+)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), x
    return out

E, F, G, H = (rows(x) for x in "EFGH")
assert [len(E), len(F), len(G), len(H)] == [42, 44, 12, 10]
assert 35 <= len(E) <= 50 and 35 <= len(F) <= 50

# printed key only: no punctuation, no capitals except loud words; overlaps marked on two neighbouring lines
for name, r in zip("EFGH", (E, F, G, H)):
    marked = [n for n, who, w in r if "//" in w]
    for n, who, w in r:
        assert who.islower(), (name, n)
        assert w.count("//") in (0, 2), (name, n)
        bare = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", w)
        assert not re.search(r"[’'\"“”.,;:!?]", bare), (name, n, bare)
        for t in bare.split():
            assert t.islower() or (t.isupper() and len(t) > 1), (name, n, t)
    for a, b in zip(marked[::2], marked[1::2]):
        assert b == a + 1 and r[a - 1][1] != r[b - 1][1], (name, a, b)

# quotations: the overlap, volume and pitch marks are not part of the words quoted
strip = lambda t: re.sub(r"\s+", " ", t.replace("//", ""))
c.quotes([strip(t) for t in texts] + texts, allow=set())

# line references in the chapter
def words(r, n):
    return strip(re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]", " ", r[n - 1][2])).replace("*", "")
assert "eat the egg" in words(E, 29) and "broke it" in words(E, 33) and "washed them" in words(E, 2)
assert "hold it too" in words(E, 38) and "ill hold it" in words(E, 39) and "lets do it together" in words(E, 31)
assert "made a snake" in words(E, 26) and "friendly snake" in words(E, 27) and "going to eat the egg" in words(E, 28)
assert "can i pour it" in words(E, 6) and "squish" in words(E, 17) and "whats a sprinkle" in words(E, 22)
assert "gently gently" in words(E, 7) and "why" in words(E, 14) and "snowman" in words(E, 10) and "i like it" in words(E, 18)
assert "that means you do it" in words(F, 29) and "here you go sir" in words(F, 30) and "because" in words(F, 38)
assert "whats change" in words(F, 32) and "costed" in words(F, 34) and "found it" in words(H, 7) and "finded" in words(H, 6)
assert F[0][1] == "amal" and E[0][1] == "grandpa"

# the widget set "shop" is Text F, line for line
js = (ROOT / "widgets" / "lang-transcript-shop.js").read_text(encoding="utf-8")
got = re.findall(r"\{ who: '(\w+)', text: '((?:[^'\\]|\\.)*)'", js)
def tojs(w):
    w = re.sub(r"<u>(.*?)</u>", r"_\1_", w)
    w = w.replace("*&lt;", "<").replace("&gt;*", ">").replace("[*", "[").replace("*]", "]")
    return w
assert [(who, tojs(w)) for n, who, w in F] == got, [x for x in zip([(who, tojs(w)) for n, who, w in F], got) if x[0] != x[1]][:3]
for m in re.findall(r"answer: \[?([\d, ]+)\]?", js):
    for n in re.findall(r"\d+", m):
        assert 1 <= int(n) <= len(F)
c.done()
