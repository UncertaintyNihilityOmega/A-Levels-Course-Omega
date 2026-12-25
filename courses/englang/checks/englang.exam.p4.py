# checks/englang.exam.p4.py: marks, minute plan, level bands, figures and losses in the Paper 4 guide
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
s = c.src

# marks per question and objective (FACTS "Objectives"): AO1, AO2, AO4
q = (10, 5, 10)
assert sum(q) == 25 and [2 * v for v in q] == [20, 10, 20]
assert "| Paper | 20 | 10 | 20 | 50 |" in s
assert (q[0] + q[2]) / 25 == 4 / 5                   # "four marks in five"

# time: the splits of the two Paper 4 essay chapters
assert 2 * 60 + 15 == 135
steps = [(0, 10), (10, 20), (20, 62), (62, 67), (67, 77), (77, 87), (87, 129), (129, 134)]
for a, b in zip(steps, steps[1:]):
    assert a[1] == b[0]
for a, b in steps:
    assert f"| {a}–{b} |" in s, (a, b)
assert [b - a for a, b in steps] == [10, 10, 42, 5] * 2
assert sum((10, 10, 42, 5)) == 67 and 135 - 134 == 1
assert abs(42 * 18 - 750) <= 10 and f"{9 + 67 // 60}:{67 % 60:02d}" == "10:07"
for name in ("englang.world.essay", "englang.self.essay"):
    other = (pathlib.Path(__file__).resolve().parents[1] / "chapters" / (name + ".md")).read_text(encoding="utf-8")
    assert all(w in other for w in ("| 10 |", "| 42 |", "| 5 |")), name

# level bands (FACTS "Levels"): two columns out of 10
for lv, band in [(5, "9–10"), (4, "7–8"), (3, "5–6"), (2, "3–4"), (1, "1–2")]:
    rows = [l for l in s.splitlines() if l.startswith(f"| {lv} ") and l.count(band + ":") == 2]
    assert len(rows) == 1, (lv, band)

# figures, against FACTS
assert round(90.8) == 91 and "about 91 per cent" in s and "908 scientists" in s
assert 562000 > 538300 and round(19.0 - 17.8, 1) == 1.2
assert 600 / 6000 == 0.1 and 18.6 > 18.4
assert "62 per cent of the staff asked at Saks, 51 at Macy's and 20 at S. Klein" in s and 62 > 51 > 20
assert "96 per cent of interruptions" in s and "no sex difference, and status mattered" in s

# twelve losses, numbered 1 to 12
nums = [int(n) for n in re.findall(r"^\| \*\*(\d+)\.", s, flags=re.M)]
assert nums == list(range(1, 13)), nums
# evidence table sizes
world = s.split("| Fact | Serves the issue of | Careful: |")[1].split("\n\n")[0].splitlines()[2:]
self_ = s.split("| Fact | Serves the issue of | Careful: |")[2].split("\n\n")[0].splitlines()[2:]
assert len(world) >= 10 and len(self_) >= 10, (len(world), len(self_))
c.quotes([])
print(f"ok (Paper 4 guide: marks, minutes, bands, {len(world)}+{len(self_)} facts and 12 losses)")
