# checks/englang.exam.p1.py: marks, weightings, minute plan and level bands in the Paper 1 guide
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
s = c.src

# marks per question and objective (FACTS "Objectives")
q = {"1a": (5, 5, 0), "1b": (5, 0, 10), "2": (5, 0, 20)}
assert [sum(v) for v in q.values()] == [10, 15, 25]
assert [sum(v[i] for v in q.values()) for i in range(3)] == [15, 5, 30]
assert sum(map(sum, q.values())) == 50
assert "| Paper | 15 | 5 | 30 | 50 |" in s
assert 30 / 50 == 3 / 5

# time: 2 h 15 min, 2.7 minutes a mark, split 67 + 68
assert 2 * 60 + 15 == 135 and abs(135 / 50 - 2.7) < 1e-9
steps = [(0, 12), (12, 34), (34, 64), (64, 67), (67, 77), (77, 84), (84, 129), (129, 135)]
for a, b in zip(steps, steps[1:]):
    assert a[1] == b[0]
for a, b in steps:
    assert f"| {a}–{b} |" in s, (a, b)
assert [b - a for a, b in steps] == [12, 22, 30, 3, 10, 7, 45, 6]
assert 12 + 22 + 30 + 3 == 67 and 10 + 7 + 45 + 6 == 68 and 67 + 68 == 135
assert 5 + 22 + 3 == 30
# lengths at about 18 words a minute
assert abs(22 * 18 - 400) <= 10 and 700 <= 45 * 18 - 10 <= 800 + 10
# the clock example: 9:00 plus 34, 67 and 84 minutes
clock = lambda m: f"{9 + m // 60}:{m % 60:02d}"
assert [clock(m) for m in (34, 67, 84)] == ["9:34", "10:07", "10:24"]
assert all(t in s for t in ("9:34, 10:07, 10:24",))

# level bands (FACTS "Levels")
for lv, five, ten, twenty in [(5, 5, "9–10", "17–20"), (4, 4, "7–8", "13–16"), (3, 3, "5–6", "9–12"),
                              (2, 2, "3–4", "5–8"), (1, 1, "1–2", "1–4")]:
    assert f"| {lv} | {five} | {ten} | {twenty} |" in s, lv

# twelve losses, numbered 1 to 12
nums = [int(n) for n in re.findall(r"^\| \*\*(\d+)\.", s, flags=re.M)]
assert nums == list(range(1, 13)), nums
# the diary: 18 listed forms over weeks 1 to 3 (7 + 7 + 4, then the three weakest again)
assert 7 + 7 + 4 == 18 and 4 + 3 == 7
c.quotes([])
print("ok (Paper 1 guide: marks, minutes, bands and 12 losses)")
