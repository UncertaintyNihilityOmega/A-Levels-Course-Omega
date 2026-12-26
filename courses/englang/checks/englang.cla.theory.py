# checks/englang.cla.theory.py: transcripts, quotations (chapter and lang-markit set cla1), line references, symbols
import sys, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
texts = [c.text("Text %s:" % x) for x in "ABC"]

def rows(title):
    out = []
    for l in c.block(title).splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), title
    return out

A, B, C = rows("Text A:"), rows("Text B:"), rows("Text C:")
assert (len(A), len(B), len(C)) == (28, 16, 12), (len(A), len(B), len(C))

# printed key only: lower case (or a loud word), no punctuation; // twice on a line and on two neighbouring lines
for r in (A, B, C):
    marked = []
    for num, who, w in r:
        assert w.count("//") in (0, 2), num
        if "//" in w:
            marked.append(num)
        bare = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|/[^/ ]+/|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", w)
        assert not re.search(r"[’'\"“”.,;:!?]", bare), (num, bare)
        for tok in bare.split():
            assert tok.islower() or tok.isupper() and len(tok) > 1, (num, tok)
    for a, b in zip(marked[::2], marked[1::2]):
        assert b == a + 1 and r[a - 1][1] != r[b - 1][1], (a, b)

# every phonemic symbol is in the printed table
TABLE = ["iː","ɑː","ɔː","ɜː","uː","eɪ","aɪ","ɔɪ","aʊ","əʊ","ɪə","eə","ʊə","tʃ","dʒ",
         "ɪ","e","æ","ʌ","ɒ","ə","ʊ","f","v","θ","ð","s","z","ʃ","ʒ","h","p","t","k","b","d","g","m","n","ŋ","l","j","w","r","ʔ"]
def symbols(s):
    while s:
        t = next((t for t in sorted(TABLE, key=len, reverse=True) if s.startswith(t)), None)
        assert t, "symbol not in the printed table: " + s
        s = s[len(t):]
for form in re.findall(r"(?<![\w</])/([^/\s()|<>*.,…]{1,20})/(?![\w>/])", c.src):
    symbols(form)

# quotations: chapter and widget set
setsrc = (root / "widgets" / "lang-markit-cla1.js").read_text(encoding="utf-8").replace("\\'", "'")
c.quotes(texts)
hay = " ".join(t.lower() for t in texts)
for q in re.findall(r"‘([^’]*)’", setsrc):
    assert plain(q).lower().strip(" .") in hay, "set cla1 quotation not in a text: " + q
assert len(re.findall(r"^\s*level: \d,", setsrc, flags=re.M)) == 5

# line references: what the chapter says stands in a line is in that line of Text A
def line(rowset, n):
    return plain(rowset[n - 1][2]).lower()
for n, q in [(4, "/fæŋk/ you"), (5, "good boy"), (6, "i digged it"), (7, "dug"), (8, "a big hole"), (10, "me cant"),
             (11, "you hold that side (.) and ill hold this side"), (13, "you did it"), (14, "bean gone"),
             (16, "its hiding"), (17, "night night"), (18, "what does it need now ↗"), (19, "wheres the water ↗"),
             (20, "look"), (21, "wheres the big spoon ↗"), (22, "one (.) two"), (23, "/friː/"),
             (25, "more bigger tomorrow ↗"), (26, "lots of sleeps"), (27, "then me water him")]:
    assert q in line(A, n), (n, q)
for n, q in [(3, "you wash the wheels (.) ill do the top"), (5, "what colour is it ↗"), (8, "water comed out"),
             (9, "it came out"), (11, "hold it like this"), (12, "round and round"), (13, "now the wheel is ↗"),
             (14, "clean"), (15, "good helper"), (16, "me do mummy car ↗")]:
    assert q in line(B, n), (n, q)
for n, q in [(1, "up"), (2, "doggy gone"), (3, "i goed to nans"), (4, "dont fall off"), (5, "ta"), (6, "two blicks"),
             (7, "/bɪkɪ/ ↗"), (8, "wheres teddy"), (9, "me no want peas"), (11, "i falled over"), (12, "i done it")]:
    assert q in line(C, n), (n, q)  # the twelve single lines
assert "twelve lines" in c.src.lower() and "six things" in c.src
assert len(re.findall(r"^Q: Line \d+,", c.src, flags=re.M)) == 12
c.done()
