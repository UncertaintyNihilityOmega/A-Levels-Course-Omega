# checks/englang.change.data.py: the six graphs, every value and trend the chapter states, the tables, the counts and quotations
import sys, pathlib, re, runpy
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
src = c.src
d = c.text("Extract D")
n = c.length(d, 100, 180)
c.quotes([d], allow={"homosexual", "cheerful", "many in one"})

m = runpy.run_path(str(root / "data" / "englang.change.data.py"))
for name in m["GRAPHS"]:
    assert m["figure_html"](name) in src, f"figure {name} differs from data/englang.change.data.py"
P = {k: m["plotted"](k) for k in m["GRAPHS"]}
pct = lambda g, s, y: P[g][s][y] * m["GRAPHS"][g]["unit"]          # percentage as drawn
def near(got, want, tol):
    assert abs(got - want) <= tol, f"{got} vs {want}"
def first_cross(g, a, b):
    ys = sorted(P[g][a])
    for y0, y1 in zip(ys, ys[1:]):
        if (P[g][a][y0] - P[g][b][y0]) * (P[g][a][y1] - P[g][b][y1]) < 0:
            return y0, y1
    return None

# graph 1: upon / on
near(pct("upon", "upon", 1700), 0.25, 0.005); near(pct("upon", "upon", 2000), 0.03, 0.003)
near(pct("upon", "on", 1700), 0.21, 0.005); near(pct("upon", "on", 2000), 0.49, 0.005)
assert first_cross("upon", "upon", "on") == (1710, 1720)             # "about 1715"
near(pct("upon", "upon", 1840), 0.15, 0.003); near(pct("upon", "on", 1840), 0.44, 0.003)
near(pct("upon", "upon", 1900), 0.1, 0.005)
assert 8.5 < pct("upon", "upon", 1700) / pct("upon", "upon", 2000) < 9.5     # "about ninefold"
near(pct("upon", "upon", 1840) / pct("upon", "on", 1840), 1 / 3, 0.02)

# graph 2: shall / will
assert first_cross("shall", "shall", "will") is None
for y in range(1700, 1851, 10):
    near(pct("shall", "shall", y), 0.1, 0.006)
near(pct("shall", "shall", 2000), 0.02, 0.004)
assert pct("shall", "shall", 2000) < pct("shall", "shall", 1850) / 4
near(pct("shall", "will", 1800) / pct("shall", "shall", 1800), 2, 0.1)
near(pct("shall", "will", 1800), 0.2, 0.006); near(pct("shall", "will", 2000), 0.15, 0.006)

# graph 3: burnt / burned
assert first_cross("burnt", "burnt", "burned") == (1960, 1970)
near(pct("burnt", "burnt", 1840), 0.0028, 0.0001); near(pct("burnt", "burned", 1840), 0.0012, 0.0001)
assert 2 < pct("burnt", "burnt", 1840) / pct("burnt", "burned", 1840) < 2.5

# graph 4: access noun / verb
assert max(P["access"]["verb"][y] for y in range(1900, 1971, 10)) <= 1.5
near(pct("access", "verb", 2020), 0.0016, 0.0001)
assert max(P["access"]["noun"], key=P["access"]["noun"].get) == 2000
near(pct("access", "noun", 2000), 0.0112, 0.0001)
near(pct("access", "noun", 2020) / pct("access", "verb", 2020), 6, 0.3)

# graph 5: wireless
w = P["wireless"]
assert max(w["wireless"], key=w["wireless"].get) == 1930
near(pct("wireless", "wireless", 1930), 0.0019, 0.00002)
assert min((y for y in w["wireless"] if 1940 <= y <= 2000), key=w["wireless"].get) == 1980
assert max(w["+ set"], key=w["+ set"].get) == 1940
assert max(w["+ network"][y] for y in range(1880, 1981, 10)) <= 1.5 and w["+ network"][2000] > 15
near(pct("wireless", "+ network", 2010), 0.0003, 0.00002)

# graph 6: omnibus / bus
assert first_cross("omnibus", "omnibus", "bus") == (1910, 1920)
for y in range(1830, 1921, 10):
    assert 29 <= P["omnibus"]["omnibus"][y] <= 61
assert P["omnibus"]["bus"][1830] < 10
near(pct("omnibus", "bus", 1980), 0.0225, 0.0002); near(pct("omnibus", "omnibus", 1980), 0.0015, 0.0001)
near(pct("omnibus", "bus", 1950), 0.0165, 0.0001)
near(pct("omnibus", "omnibus", 1840), 0.004, 0.0002)
assert pct("omnibus", "omnibus", 1840) / pct("omnibus", "bus", 1840) > 4

# per million
assert 96 / 40_000 * 1e6 == 2400 and 55 / 250_000 * 1e6 == 220 and round(2400 / 220, 1) == 10.9
assert 45 / 300_000 * 1e6 == 150 and 30 / 60_000 * 1e6 == 500
assert round(0.0045 * 10_000) == 45 and round(0.5 * 10_000) == 5000 and round(0.0019 * 10_000) == 19

# the light concordance, counted with a span of two words on each side
rows = [("turn on the", "by the door"), ("a", "rain began to fall"), ("we ate a", "supper at eight"), ("the", "rain did not stop us")]
assert c.src.count("| **light** |") == 4
count = {}
for left, right in rows:
    for wd in left.split()[-2:] + right.split()[:2]:
        count[wd] = count.get(wd, 0) + 1
assert count["the"] == 3 and count["a"] == 2 and count["rain"] == 2
assert all(v == 1 for k, v in count.items() if k not in ("the", "a", "rain")), count

# tables
def table(title):
    body = src.split(title, 1)[1].split("\n\n", 2)[1]
    return [[x.strip(" *") for x in l.strip("|").split("|")] for l in body.splitlines()[2:]]
for t in ("**Table A:", "**Table C:", "**Table D:"):
    assert len(table(t)) == 5, t
b = {r[0]: (int(r[1].rstrip("%")), int(r[2].rstrip("%"))) for r in table("**Table B:")}
assert b == {"from": (92, 78), "to": (7, 14), "than": (1, 8)}
assert sum(v[0] for v in b.values()) == 100 and sum(v[1] for v in b.values()) == 100
e = {r[0]: (int(r[1]), int(r[2])) for r in table("**Table E:")}
falls = {k: v[0] - v[1] for k, v in e.items()}
assert max(falls, key=falls.get) == "glad" and falls["glad"] == 115 and e["happy"][1] >= e["happy"][0] and e["gay"][1] == 35

# Extract D: the counts the answers state
assert len(re.findall(r"\bupon\b", d, re.I)) == 4 and len(re.findall(r"\bshall\b", d, re.I)) == 2
model = "\n".join(l[1:] for l in c.block("A model data paragraph").splitlines() if l.startswith(">"))
mw = c.length(plain(model), 100, 140)
assert 5 + 5 + 15 == 25
words = len([x for x in plain(re.sub(r"<figure.*?</figure>", "", src, flags=re.S)).split() if re.search(r"\w", x)])
print(f"ok (Extract D {n}, model {mw}, chapter about {words} words without figures)")
