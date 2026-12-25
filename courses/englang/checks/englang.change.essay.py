# checks/englang.change.essay.py: Text A lengths, the genuine letter, the three graphs, the tables, quotations and model lengths
import sys, pathlib, re, runpy
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
src = c.src
blocks = re.findall(r"^:::text (Text [AB]:[^\n]*)\n(.*?)^:::\s*$", src, flags=re.M | re.S)
assert len(blocks) == 6, len(blocks)
texts = {}
for title, body in blocks:
    c.blocks.append(body)
    texts[title] = plain(body)
A1, B1, A2, B2, A3, B3 = texts.values()
n1 = c.length(A1, 300, 420)
n2 = c.length(A2, 300, 400)
n3 = c.length(A3, 100, 220)

# genuine quotation from Johnson's Dictionary (1755), checked 25 Dec 2026 (see packages/P12.md)
c.quotes([A1, A2, A3, B1, B2, B3], allow={"a wretch who supports with insolence", "any young person", "a young woman", "a flash"})
# spot checks of the wording of the genuine letter (Gutenberg #8918, Hill's edition)
for s in ["I have been lately informed, by the proprietor of the World", "the publick, were written by your Lordship",
          "I know not well how to receive", "Seven years, my Lord, have now past", "Such treatment I did not expect",
          "for I never had a Patron before", "had it been early, had been kind", "and do not want it",
          "has enabled me to do for myself", "long wakened from that dream of hope", "Most obedient servant"]:
    assert s in A1, f"not in Johnson's letter: {s}"
assert len(re.findall(r"\bPatron\b", A1)) == 3 and len(re.findall(r"\bnotice\b", A1)) == 1
assert len(re.findall(r"\bPublick\b", A1)) == 1 and len(re.findall(r"\bpublick\b", A1)) == 1
assert "TO-DAY" not in A2 and len(re.findall(r"\bshall\b", A2)) == 3, len(re.findall(r"\bshall\b", A2))
assert "smart" in A3 and "WEEK-END" in A3 and "’" not in A3

m = runpy.run_path(str(root / "data" / "englang.change.essay.py"))
for name in m["GRAPHS"]:
    assert m["figure_html"](name) in src, f"figure {name} differs from data/englang.change.essay.py"
P = {k: m["plotted"](k) for k in m["GRAPHS"]}
def at(g, s, year):                                   # linear reading between the drawn points, as a percentage
    pts = P[g][s]
    lo = year // 10 * 10
    hi = min(lo + 10, max(pts))
    v = pts[lo] + (pts[hi] - pts[lo]) * (year - lo) / 10
    return v * m["GRAPHS"][g]["unit"]
def near(got, want, tol):
    assert abs(got - want) <= tol, f"{got} vs {want}"
def cross(g, a, b):
    ys = sorted(P[g][a])
    res = []
    for y0, y1 in zip(ys, ys[1:]):
        if (P[g][a][y0] - P[g][b][y0]) * (P[g][a][y1] - P[g][b][y1]) < 0:
            res.append((y0, y1))
    return res

# Set 1: know not / do not know
assert cross("know", "know not", "do not") == [(1820, 1830)]
near(at("know", "know not", 1750), 0.0026, 0.0001); near(at("know", "do not", 1750), 0.0011, 0.0001)
near(at("know", "know not", 1755), 0.0026, 0.0001)
assert 2 < at("know", "know not", 1750) / at("know", "do not", 1750) < 2.6
assert 2 < at("know", "know not", 1755) / at("know", "do not", 1755) < 2.6
# Set 2: to-day / today
near(at("today", "to-day", 1851), 0.002, 0.0002)
assert 6 <= at("today", "to-day", 1851) / at("today", "today", 1851) <= 8          # "about seven times"
assert cross("today", "to-day", "today") == [(1940, 1950)]
assert max(P["today"]["to-day"], key=P["today"]["to-day"].get) in (1920, 1930)
# Set 3: week-end / weekend
near(at("week", "week-end", 1938), 0.0051, 0.0001); near(at("week", "weekend", 1938), 0.0015, 0.0001)
assert at("week", "week-end", 1938) / at("week", "weekend", 1938) > 3
cr = cross("week", "week-end", "weekend")
assert cr[-1] == (1950, 1960), cr

# tables: five rows each
for title in ("Text B: the five words most often found immediately before patron",
              "Text B: the five words most often found immediately before luncheon",
              "Text B: the five words most often found immediately after smart"):
    rows = [l for l in c.block(title).splitlines() if l.startswith("|")]
    assert len(rows) - 2 == 5, title
assert "| regular | short |" in src and "| take |" in src

# model answer and timing
body = "\n".join(l[1:] for l in c.block("Analyse how Text A exemplifies").splitlines() if l.startswith(">"))
mw = c.length(plain(body), 700, 850)
assert 18 * 40 == 720 and 5 + 5 + 14 == 24 and 5 + 5 + 15 == 25 and 12 + 10 + 40 + 5 == 67 and 135 / 2 >= 67
words = len([x for x in plain(re.sub(r"<figure.*?</figure>", "", src, flags=re.S)).split() if re.search(r"\w", x)])
print(f"ok (Set 1 Text A {n1}, Set 2 {n2}, Set 3 {n3}, model {mw} words, chapter about {words} words without figures)")
