# checks/englang.mock.p3.py: lengths, line counts, overlaps, symbols, quotations, data series and mark totals
import sys, pathlib, re, importlib.util
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain
import ngram

spec = importlib.util.spec_from_file_location("p3data", root / "data" / "englang.mock.p3.py")
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)

c = Chapter(__file__)
s = c.src
a, b, t = c.text("Text A"), c.text("Text B"), c.text("Transcript")
na = c.length(a, 300, 400)
count = lambda x: len([w for w in plain(x).split() if re.search(r"\w", w)])
c.table_rows("Text B", 5)

# Text A: the claims the models make about it
paras = dict((int(n), x) for n, x in re.findall(r"^\*\*(\d+)\*\* (.*)$", c.block("Text A"), flags=re.M))
assert sorted(paras) == [1, 2, 3]
assert "Houſ-wife" in paras[1] and "Huſ" not in paras[1] and all("Huſ-wife" in paras[i] and "Houſ" not in paras[i] for i in (2, 3))
assert len(re.findall(r"\bthen\b", a)) == 7 and "than" not in a.split()          # ‘then’ where we write than (all seven)
assert not re.findall(r"ſ(?![\w\[-])", a), "long s at the end of a word"
for w in ["vnto", "behauiour", "paſſion", "leſſe", "ſhunne", "kil", "comly", "aſwel", "Cookt", "Matrons", "Markets", "appeares",
          "bringeth", "wifes garments", "Neighbour-hood", "meet", "ſtrait", "ſecret", "comfortable", "competency", "affections"]:
    assert w in a, w

# transcript
rows = re.findall(r"^\| (\d+) \| (dad|milo|tala) \| (.*?) \|$", c.block("Transcript"), flags=re.M)
assert [int(n) for n, _, _ in rows] == list(range(1, len(rows) + 1)) and 42 <= len(rows) <= 48, len(rows)
words = {int(n): w for n, _, w in rows}
phon = []
for n, _, w in rows:
    bare = re.sub(r"\*&lt;.*?&gt;\*|\[\*.*?\*\]|</?u>|\(\.\)|\(\d+\)|//|[°↗↘]", " ", w)
    phon += re.findall(r"/([^/ ]+)/", bare)
    bare = re.sub(r"/[^/ ]+/", " ", bare)
    assert not re.search(r"['.,;:!?‘’\"-]", bare), (n, bare)
    for tok in bare.split():
        assert tok.islower() or (tok.isupper() and len(tok) > 1), (n, tok)
assert sorted(set(phon)) == ["bwæŋkɪt", "fɪŋk", "wuːf"]
ipa = c.block("Printed with the transcript: the key and the symbols")
for form in phon:
    for ch in form.replace("ː", ""):
        assert re.search(r"(?:\| |, )[^ ,|]*" + ch, ipa), ch
# overlaps: marked on both lines of each pair
over = [n for n, w in words.items() if "//" in w]
assert all(words[n].count("//") == 2 for n in over) and over == [29, 30, 41, 42, 47, 48], over
assert "(2)" in words[20] and "(2)" in words[34] and "(1)" in words[19] and "(3)" in words[22]

# quotations: each answer quotes only its own material
tries = re.findall(r"^:::try\s*\n(.*?)^:::\s*$", s, flags=re.M | re.S)
assert len(tries) == 2 and not re.findall(r"^:::try ", s, flags=re.M)
c.quotes([a, b, t])
def quotes_in(block, *sources):
    for q in re.findall(r"‘([^’]*)’", block):
        for part in re.split(r"\s*…\s*", plain(q)):
            part = part.strip(" .,;:!?")
            assert any(part.lower() in x.lower() for x in sources), f"‘{q}’ not in source"
quotes_in(tries[0], a, b)
quotes_in(tries[1], t)

# model answers and Level 3 paragraphs
def quoteblocks(x):
    out, cur = [], []
    for l in x.splitlines():
        if l.startswith(">"):
            cur.append(l[1:])
        elif cur:
            out.append("\n".join(cur)); cur = []
    if cur: out.append("\n".join(cur))
    return out
(m1, l1), (m2, l2) = map(quoteblocks, tries)
lens = [count(m1), count(l1), count(m2), count(l2)]
print("Text A", na, "transcript lines", len(rows), "models and level 3", lens)
assert 700 <= lens[0] <= 850 and 700 <= lens[2] <= 850 and 60 <= lens[1] <= 120 and 60 <= lens[3] <= 120

# Text C: the figure in the chapter is the one the data file draws, and the figures quoted from it are right
fig = ngram.figure([("huswife", d.HUSWIFE), ("housewife", d.HOUSEWIFE)], x=(1600, 2019), xstep=100, ymax=120, unit=d.UNIT,
                   caption="Text C: n-gram graph for <i>huswife</i> and <i>housewife</i>, 1600 to 2019 (invented data).",
                   wobble=1.5, seed=7, small=True)
assert fig in s, "figure differs from data/englang.mock.p3.py"
hu = lambda y: ngram.interp(d.HUSWIFE, y) * d.UNIT
ho = lambda y: ngram.interp(d.HOUSEWIFE, y) * d.UNIT
assert round(hu(1631), 5) == 0.00045 and round(ho(1631), 5) == 0.00027
cross = next(y for y in range(1600, 2000) if hu(y) < ho(y))
assert 1650 <= cross < 1660, cross
assert hu(1750) < 0.00005 and max(range(1600, 2020), key=ho) == 1970

# marks: two questions of 25, total 50; the objectives add up
marks = [int(re.search(r"^Q: \[(\d+) marks\]", x, flags=re.M).group(1)) for x in tries]
assert marks == [25, 25] and sum(marks) == 50
assert 5 + 5 + 15 == 25 and "AO2 5 (writing), AO4 5" in tries[0] and "AO5 15" in tries[0]
assert "AO5 14, AO4 5, AO2 5" in tries[0] and 14 + 5 + 5 == 24
assert "AO1 5 (understanding" in tries[1] and "AO4 15" in tries[1] and "AO5 5 (choosing" in tries[1]
assert "AO1 5, AO4 14, AO5 5" in tries[1]
c.done()
