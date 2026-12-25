# checks/englang.self.identity.py: text lengths, every quotation, transcript shape, Labov figures and figure geometry
import sys, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter
import importlib.util

spec = importlib.util.spec_from_file_location("figs", root / "data" / "englang.self.identity.py")
figs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figs)

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
na = c.length(a, 265, 300)                       # "a 280-word personal essay"
rows = re.findall(r"^\| (\d+) \| (Host|Dev|Moira) \| (.+?) \|$", c.block("Text B:"), flags=re.M)
assert [int(r[0]) for r in rows] == list(range(1, 21)), "Text B must have lines 1-20"
for n, who, words in rows:                       # no capitals, apostrophes or punctuation outside the key
    bare = re.sub(r"<[^>]+>|\[\*[a-z ]+\*\]|\(\.\)|\(\d\)|//|°|↗|↘", "", words)
    assert re.fullmatch(r"[a-z ]*", bare), (n, bare)
assert words  # line 20

# curriculum wording, quoted from the national curriculum for English in England (key stage 4)
c.quotes([a, b], allow={"when the context and audience require it"})

# Labov: sample sizes and percentages agree between data, table, chart and text
assert sum(n for _, _, n in figs.STORES) == 264 and "**264**" in c.src and "264 staff" in c.src
for name, pct, n in figs.STORES:
    assert re.search(rf"\| {re.escape(name)}[^|]*\| \w+ \| {n} \| {pct}% \|", c.src), name
assert figs.bar_chart() in c.src, "bar chart differs from data/englang.self.identity.py"
assert figs.networks() in c.src, "network figure differs from the script"
assert "62%, 51%, 20%" in c.src

# Martha's Vineyard index table
for row in ("| positive | 40 | 63 | 62 |", "| neutral | 19 | 32 | 42 |", "| negative | 6 | 9 | 8 |"):
    assert row in c.src, row
assert "only six people" in c.src

# Accent Bias in Britain numbers
for s in ("38 accent", "over 1,000 listeners", "61 lawyers", "listeners over 45"):
    assert s in c.src, s
c.done()
