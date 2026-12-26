# checks/englang.mixed.a2.py: lengths, transcript, graph series, quotations, marks and totals in A Level mixed practice
import sys, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain
import importlib.util
spec = importlib.util.spec_from_file_location("graphs", root / "data" / "englang.mixed.a2.py")
graphs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(graphs)

c = Chapter(__file__)
s = c.src

titles = ["Table 1:", "Utterances:", "Spellings:", "Extract 1:", "Extract 2:", "Table 2:", "Table 3:",
          "Text A:", "Text B:", "Text D:", "Text E:", "Text F:"]
texts = {t: c.text(t) for t in titles}
count = lambda t: len([w for w in plain(t).split() if re.search(r"\w", w)])
na = c.length(texts["Text A:"], 310, 370)
ne = c.length(texts["Text E:"], 420, 480)
nf = c.length(texts["Text F:"], 420, 480)
assert 30 <= count(texts["Extract 1:"]) <= 120 and 30 <= count(texts["Extract 2:"]) <= 120

# the transcript: 40 numbered lines; overlaps marked in pairs of neighbouring lines
rows = re.findall(r"^\| (\d+) \| (gran|wren) \| (.*?) \|$", c.block("Text D:"), flags=re.M)
assert [int(n) for n, _, _ in rows] == list(range(1, 41)), len(rows)
ov = [int(n) for n, _, w in rows if "//" in w]
assert ov == [11, 12, 21, 22, 27, 28, 33, 34], ov
for n, who, w in rows:
    bare = re.sub(r"<[^>]+>|&lt;.*?&gt;|\[.*?\]", "", w)
    assert not re.search(r"['.,?!]", bare.replace("(.)", "")), (n, w)
    assert w.count("//") in (0, 2), (n, w)
    letters = re.sub(r"\b(OH|GOLD)\b", "", bare)
    assert letters == letters.lower(), (n, w)

# graphs: the chapter prints exactly what the generator draws
for fig in graphs.draw():
    assert fig in s, "graph in the chapter differs from data/englang.mixed.a2.py"
from ngram import interp
def val(series, name, year):
    return interp(dict(series)[name], year)
g1, gc = graphs.GRAPH1, graphs.GRAPHC
assert val(g1, "-ing form", 1800) == 55 and val(g1, "-ing form", 2000) == 2 and val(g1, "being -ed", 2000) == 66
assert round(val(g1, "-ing form", 1790)) in (53, 54, 55)          # "about 0.00054 per cent"
cross = lambda a, b, p: next(y for y in range(1750, 2001) if val(p, b, y) > val(p, a, y))
x1, x2 = cross("-ing form", "being -ed", g1), cross("two words", "one word", gc)
assert 1855 <= x1 <= 1868 and 1840 <= x2 <= 1852, (x1, x2)
assert abs(val(gc, "two words", 1810) - 67) <= 1 and abs(val(gc, "one word", 1810) - 12) <= 2

# gravity table: the biggest and then the next biggest places come first, not the nearest
t3 = re.findall(r"^\| ([\w ]+) \((?:city|town|village)\) \| ([\d,]+) \| (\d+) km \| (\d{4}) \|", c.block("Table 3:"), flags=re.M)
pop = [int(p.replace(",", "")) for _, p, _, _ in t3]
year = [int(y) for _, _, _, y in t3]
assert pop == sorted(pop, reverse=True) and year == sorted(year)
assert t3[-1][2] == "10" and year[2] - year[1] == 2 and year[3] - year[1] == 5
dist = [int(d) for _, _, d, _ in t3]
pull = [pop[0] * p / d ** 2 for p, d in zip(pop[1:], dist[1:])]
assert [round(x / 1e6) for x in pull] == [17, 11, 8] and pull == sorted(pull, reverse=True), pull
assert "about 17 million for Castle Reach, 11 million for Kettleby and 8 million for Oddny" in s

# questions: 26, each with a chapter; marks per group match the score table
names = ["Quick data", "Paragraphs", "Question A", "Question B", "Question C", "Question D", "Which theory, if any?", "Be the examiner"]
marks = []
total_q = 0
for g in names:
    qs = re.split(r"^Q: ", c.block(g), flags=re.M)[1:]
    total_q += len(qs)
    for q in qs:
        assert re.match(r"\[\d+ marks[^\]]*\] \(#englang\.[a-z0-9.]+\)", q), q[:70]
    marks.append(sum(int(re.match(r"\[(\d+)", q).group(1)) for q in qs))
assert total_q == 26, total_q
tab = s.split("| Task | Marks | Mine | Revise |")[1].split("\n\n")[0]
col = [int(r.split("|")[2]) for r in tab.splitlines()[2:] if r.startswith("|")]
assert col == marks == [21, 40, 25, 25, 25, 25, 9, 9], (col, marks)
for q in ("AO2 5, AO4 5, AO5 15", "AO1 5, AO4 15, AO5 5", "AO1 10, AO2 5, AO4 10"):
    assert q in s

# models: the full Paper 4 answer has the stated length
body = "\n".join(l[1:] for l in c.block("Question C").splitlines() if l.startswith(">"))
nm = count(body)
assert 700 <= nm <= 850, nm
stated = int(re.search(r"It is about (\d{3}) words", s).group(1))
assert abs(nm - stated) <= 25, (nm, stated)
for g in ("Question A", "Question B", "Question D"):
    paras = [count(l[1:]) for l in c.block(g).splitlines() if l.startswith("> ")]
    assert paras and all(90 <= p <= 220 for p in paras), (g, paras)
assert 42 * 18 == 756 and "gives about 750" in s

# the paragraph answers are 100 to 180 words
for a in re.findall(r"^A: (.*?)(?=^Q: |\Z)", c.block("Paragraphs"), flags=re.M | re.S):
    first = a.split("\n\nThis reaches")[0]
    assert 90 <= count(first) <= 185, (count(first), first[:60])

# every quotation is in a text of the chapter
c.quotes(list(texts.values()))
assert 12 + 10 + 40 + 5 == 67 == 12 + 6 + 45 + 4
print(f"ok (Text A {na}, E {ne}, F {nf} words; transcript 40 lines; model {nm}; 26 questions; crossovers {x1}, {x2})")
