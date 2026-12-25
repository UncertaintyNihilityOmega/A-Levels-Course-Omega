# checks/englang.mock.p2.py: model lengths, word limits, quotations and mark totals
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s = c.src
count = lambda t: len([w for w in plain(t).split() if re.search(r"\w", w)])
tries = re.findall(r"^:::try\s*\n(.*?)^:::\s*$", s, flags=re.M | re.S)
assert len(tries) == 4 and not re.findall(r"^:::try ", s, flags=re.M)
assert re.search(r"^@total 50$", s, flags=re.M) and re.search(r"^@answer 2$", s, flags=re.M)

def quoteblocks(t):
    out, cur = [], []
    for l in t.splitlines():
        if l.startswith(">"):
            cur.append(l[1:])
        elif cur:
            out.append("\n".join(cur)); cur = []
    if cur: out.append("\n".join(cur))
    return out

q1, q2, q3, q4 = map(quoteblocks, tries)
talk, l3a, comm, l3b = q1
glass, l3c = q2
article, l3d = q3
opening, l3e = q4
lens = {"talk": count(talk), "comm": count(comm), "greenhouse": count(glass), "article": count(article), "opening": count(opening),
        "l3": [count(x) for x in (l3a, l3b, l3c, l3d, l3e)]}
print(lens)
assert 300 <= lens["talk"] <= 400
assert 300 <= lens["comm"] <= 350
assert 650 <= lens["greenhouse"] <= 800 and 650 <= lens["article"] <= 800
assert 230 <= lens["opening"] <= 275

# the stated lengths are true
def stated(block, model, tol):
    m = re.search(r"\*\*A Level 5 (?:answer|opening)\*\* \(about (\d+) words", block)
    assert m and abs(count(model) - int(m.group(1))) <= tol, (count(model), m and m.group(1))
for block, model, tol in ((tries[0], talk, 20), (tries[1], glass, 30), (tries[2], article, 30), (tries[3], opening, 15)):
    stated(block, model, tol)
m = re.findall(r"\*\*A Level 5 answer\*\* \(about (\d+) words\)", tries[0])
assert len(m) == 2 and abs(count(comm) - int(m[1])) <= 15, (count(comm), m)

# marks: (a) 15 + (b) 10 = 25, and 25 for each Section B question
assert [int(re.search(r"^Q: \[(\d+) marks\]", t, flags=re.M).group(1)) for t in tries] == [25, 25, 25, 25]
assert re.findall(r"\((\d+) marks\)", tries[0]) == ["15", "10"]
assert "| (a) | 15 | none | 15 |" in tries[0] and "| (b) | none | 10 | 10 |" in tries[0]
assert "no more than 400 words" in tries[0]
assert all("between 600 and 900 words" in t for t in tries[1:])

# every quotation is the student's own text being discussed
c.quotes([plain(talk)])
for q in re.findall(r"‘([^’]*?)’(?![a-z])", comm + l3b):
    assert q.strip(" .,;:").lower() in plain(talk).lower() or q.lower() in plain(talk).lower(), q
c.done()
