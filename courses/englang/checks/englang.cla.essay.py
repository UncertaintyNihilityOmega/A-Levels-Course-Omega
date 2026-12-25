# checks/englang.cla.essay.py: transcript line counts, key, overlaps, symbols, quotations, line references, lengths
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
texts = [c.text("Text %s:" % x) for x in "ABC"]

def rows(title):
    out = []
    for l in c.block(title).splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\w+)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), title
    return out

A, B, C = rows("Text A:"), rows("Text B:"), rows("Text C:")
assert (len(A), len(B), len(C)) == (45, 40, 25), (len(A), len(B), len(C))
for w in ("45-line conversation", "40-line set", "Twenty-five lines"):
    assert w in c.src, w

# printed key only; // twice on a line and on two neighbouring lines of two speakers
for name, r in zip("ABC", (A, B, C)):
    marked = []
    for num, who, w in r:
        assert w.count("//") in (0, 2), (name, num)
        if "//" in w:
            marked.append(num)
        bare = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|(?<!/)/[^/ ]+/(?!/)|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", w)
        assert not re.search(r"[’'\"“”.,;:!?]", bare), (name, num, bare)
        for tok in bare.split():
            assert tok.islower() or tok.isupper() and len(tok) > 1, (name, num, tok)
    assert len(marked) % 2 == 0
    for a, b in zip(marked[::2], marked[1::2]):
        assert b == a + 1 and r[a - 1][1] != r[b - 1][1], (name, a, b)

# every phonemic symbol in the chapter is in the printed table, and the table is printed
TABLE = ["iː","ɑː","ɔː","ɜː","uː","eɪ","aɪ","ɔɪ","aʊ","əʊ","ɪə","eə","ʊə","tʃ","dʒ",
         "ɪ","e","æ","ʌ","ɒ","ə","ʊ","f","v","θ","ð","s","z","ʃ","ʒ","h","p","t","k","b","d","g","m","n","ŋ","l","j","w","r","ʔ"]
printed = c.block("Printed with every task")
for s in TABLE:
    assert re.search(r"[ |]%s \*" % re.escape(s), printed), "not in the printed table: " + s
def symbols(s):
    while s:
        t = next((t for t in sorted(TABLE, key=len, reverse=True) if s.startswith(t)), None)
        assert t, "symbol not in the printed table: " + s
        s = s[len(t):]
forms = re.findall(r"(?<![\w</])/([^/\s()|<>*.,…]{1,20})/(?![\w>/])", c.src)
assert len(forms) > 20
for form in forms:
    symbols(form)

# every ‘…’ in plan, ladder, model, points and questions is in a transcript
c.quotes(texts)

def line(r, n):
    return plain(r[n - 1][2]).lower()
# what the chapter says about lines
for n, q in [(2, "breaked"), (3, "it broke (.) yes"), (6, "/wed/"), (7, "a hole in the red sail"), (8, "um (2) the stick is snapped"),
             (9, "called a spar"), (10, "spar"), (12, "the spar is hurted"), (14, "i need the scissors"), (15, "theyre sharp"),
             (16, "but doctors do cutting"), (17, "they do (.) but"), (18, "im the doctor"), (19, "shall the nurse cut the tape ↗"),
             (20, "cut it this big"), (22, "more bigger"), (25, "gently gently"), (26, "its gone all wrinkly"),
             (27, "what could we do ↗"), (28, "take it off and do it again"), (29, "you peel and ill hold"),
             (30, "ouch"), (31, "did that hurt him ↗"), (32, "its only pretend"), (36, "goed"), (40, "/fɔːt/"), (42, "/fɪŋk/")]:
    assert q in line(A, n), (n, q)
# "Questions (lines ...)": exactly the lines with a rising tone, and all of them the father's
assert [n for n, who, w in A if "↗" in w] == [3, 5, 7, 13, 19, 21, 27, 31, 35, 39, 41]
assert "Questions (lines 3, 5, 7, 13, 19, 21, 27, 31, 35, 39 and 41)" in c.src
for n in (3, 7, 23, 37):
    assert A[n - 1][1] == "dad", n
assert all(who == "dad" for _, who, w in A if "↗" in w), "the chapter says every rising line in Text A is the father's"
for n, q in [(2, "/gʌk/"), (14, "go /gʌk/"), (24, "say duck"), (27, "no (.) /gʌk/"), (28, "she knows what it is"),
             (29, "big /gʌk/"), (31, "no"), (35, "hiss"), (36, "mummy up")]:
    assert q in line(B, n), (n, q)
for n, q in [(2, "guess what"), (10, "it tried and it falled"), (14, "it was this big"), (15, "how big ↗"),
             (16, "bigger than bruno"), (19, "you held a chick"), (21, "a warm feather")]:
    assert q in line(C, n), (n, q)

# word counts the chapter states
n = c.answer("Analyse ways in which Jonah and his father", 820, 980)     # "about 900 words"
assert "about 900 words" in c.src
print("model", n, "words")
c.done()
