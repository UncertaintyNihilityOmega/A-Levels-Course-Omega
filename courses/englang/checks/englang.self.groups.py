# checks/englang.self.groups.py: text lengths, every quotation, the figures quoted from studies
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
e = c.text("Meeting extract:")
na = c.length(a, 285, 330)                 # "a 300-word article"
nb = c.length(b, 235, 275)                 # "a 250-word piece"
c.quotes([a, b, e])
rows = re.findall(r"^\| (\d+) \| (\w+) \| (.+?) \|$", c.block("Meeting extract:"), flags=re.M)
assert [int(r[0]) for r in rows] == list(range(1, 8))
for n, who, words in rows:
    assert re.fullmatch(r"[a-z ]*", re.sub(r"\(\.\)|\(\d\)|//|↗", "", words)), (n, words)

# figures that the chapter states from studies (sources in packages/P19.md)
for s in ("**96 per cent**", "46 earlier reviews", "about 78 per cent", "396 university students", "**16,000 words a day**",
          "30 months", "5,000 invented job applications", "**50 per cent more**", "3,470 people", "five studies",
          "1976", "1975", "1980", "1990", "2007", "1979", "1992", "1991"):
    assert s in c.src, s
assert c.src.count("\n**1.** ") == 0 and len(re.findall(r"^Q: \*\*\d\.\*\*", c.block("Six cases"), flags=re.M)) == 6
assert len(re.findall(r"^A: \*\*No\.\*\*", c.block("Six cases"), flags=re.M)) == 2, "two cases must be a clear no"
c.done()
