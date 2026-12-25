# checks/englang.acquisition.py: transcripts, quotations, ages, symbols, mark totals and the figure's labels
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
names = ["Text %s" % x for x in "ABCDEFGHIJ"]
texts = [c.text(n + ":") for n in names]

def rows(title):
    body = c.block(title)
    out = []
    for l in body.splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|\s*(\w+)\s*\|(.*)\|\s*$", l)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3).strip()))
    assert [r[0] for r in out] == list(range(1, len(out) + 1)), title + ": line numbers"
    return out

# six mini-transcripts (6-12 lines), the ladder extract, two 15-line practice transcripts
for n in "ABCDEFG":
    assert 6 <= len(rows("Text %s:" % n)) <= 12, n
for n in "IJ":
    assert len(rows("Text %s:" % n)) == 15, n
assert len(re.findall(r"^\*\*\d+\*\*", c.block("Text H:"), flags=re.M)) == 10

# transcript rules: no capitals (except whole words in UPPER CASE), apostrophes or punctuation
for n in "ABCDEFGIJ":
    for num, who, words in rows("Text %s:" % n):
        w = re.sub(r"<\/?u>|&lt;.*?&gt;|\[\*.*?\*\]|/[^/ ]+/|\(\.\)|\(\d\)|↗|↘|°|//|\*", " ", words)
        assert not re.search(r"[’'\"“”.,;:!?]", w), (n, num, w)
        for tok in w.split():
            assert tok.islower() or tok.isupper() and len(tok) > 1, (n, num, tok)

# quotations (‘…’) must be in a text
c.quotes(texts, allow=set())

# every /…/ uses only the printed table's symbols
TABLE = ["iː","ɑː","ɔː","ɜː","uː","eɪ","aɪ","ɔɪ","aʊ","əʊ","ɪə","eə","ʊə","tʃ","dʒ",
         "ɪ","e","æ","ʌ","ɒ","ə","ʊ","f","v","θ","ð","s","z","ʃ","ʒ","h","p","t","k","b","d","g","m","n","ŋ","l","j","w","r","ʔ"]
pat = re.compile("^(?:" + "|".join(sorted(TABLE, key=len, reverse=True)) + ")+$")
src = c.src.split(":::links")[0]
src = re.sub(r"<svg.*?</svg>", lambda m: " ".join(re.findall(r">(/[^<]*/)<", m.group(0))), src, flags=re.S)
found = re.findall(r"(?<![\w<:/])/([^/\s<>|()]+)/", src)
assert found
for f in found:
    assert pat.match(f), "not in the table: /%s/" % f

# Nelson 1973 shares, as stated, do not add to 100
assert 65 + 13 + 9 + 8 + 4 == 99 and "(65%)" in c.src and "do not add exactly to 100" in c.src

# the objectives table adds to 25
assert 5 + 15 + 5 == 25 and "Fifteen of the twenty-five" in c.src

# marks stated in the practice sets
marks = [int(x) for x in re.findall(r"^Q: \[(\d+) marks\]", c.src, flags=re.M)]
assert marks == [2, 3, 4, 4, 5, 5, 6, 8, 6], marks

# ages written years;months with months below 12
for y, m in re.findall(r"\b(\d);(\d+)\b", c.src):
    assert int(m) < 12, (y, m)

# Text A really has both kinds of babble, Text B only one-word turns for the child
assert "/bæbæbæ/" in texts[0] and "/bædiːgʊ/" in texts[0]
for num, who, words in rows("Text B:"):
    if who == "ravi":
        w = re.sub(r"&lt;.*?&gt;|\[\*.*?\*\]|\*|↗", " ", words).split()
        assert len(w) <= 1, (num, w)

c.done()
