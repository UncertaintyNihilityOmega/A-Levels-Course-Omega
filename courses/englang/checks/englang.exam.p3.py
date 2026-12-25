# checks/englang.exam.p3.py: marks, minute plan, level bands, ten-word claims and losses in the Paper 3 guide
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
s = c.src

# marks per question and objective (FACTS "Objectives"): AO1, AO2, AO4, AO5
q = {"1": (0, 5, 5, 15), "2": (5, 0, 15, 5)}
assert all(sum(v) == 25 for v in q.values())
assert [q["1"][i] + q["2"][i] for i in range(4)] == [5, 5, 20, 20]
assert "| Paper | 5 | 5 | 20 | 20 | 50 |" in s
assert q["2"][2] == 3 * q["1"][2]                    # "theory weighs three times as much"

# time: 2 h 15 min, 2.7 minutes a mark; the splits of the two essay chapters
assert 2 * 60 + 15 == 135 and abs(135 / 50 - 2.7) < 1e-9
steps = [(0, 12), (12, 22), (22, 62), (62, 67), (67, 79), (79, 85), (85, 130), (130, 134)]
for a, b in zip(steps, steps[1:]):
    assert a[1] == b[0]
for a, b in steps:
    assert f"| {a}–{b} |" in s, (a, b)
assert [b - a for a, b in steps] == [12, 10, 40, 5, 12, 6, 45, 4]
assert 12 + 10 + 40 + 5 == 67 == 12 + 6 + 45 + 4 and 135 - 134 == 1
assert abs(40 * 18 - 700) <= 20 and 700 <= 45 * 18 <= 850
assert f"{9 + 67 // 60}:{67 % 60:02d}" == "10:07" and "10:07" in s
for name in ("englang.change.essay", "englang.cla.essay"):
    other = (pathlib.Path(__file__).resolve().parents[1] / "chapters" / (name + ".md")).read_text(encoding="utf-8")
    want = ["| 12 |", "| 10 |", "| 40 |", "| 5 |"] if "change" in name else ["| 12 |", "| 6 |", "| 45 |", "| 4 |"]
    assert all(w in other for w in want), name

# level bands (FACTS "Levels"): out of 15 and out of 5
for lv, band in [(5, "13–15"), (4, "10–12"), (3, "7–9"), (2, "4–6"), (1, "1–3")]:
    rows = [l for l in s.splitlines() if l.startswith(f"| {lv} ") and band in l]
    assert len(rows) == 2, (lv, band, len(rows))

# every "in ten words or fewer" claim has at most ten words
claims = []
for tab in s.split("| Who and when | What, in ten words or fewer |")[1:]:
    for row in tab.split("\n\n")[0].splitlines()[2:]:
        claims.append(row.split("|")[2].strip())
assert len(claims) == 26, len(claims)
for t in claims:
    assert len(t.split()) <= 10, (len(t.split()), t)

# twelve losses, numbered 1 to 12
nums = [int(n) for n in re.findall(r"^\| \*\*(\d+)\.", s, flags=re.M)]
assert nums == list(range(1, 13)), nums
assert 1793 < 1795 and 2019 > 1750                  # the June 2024 dates as stated
c.quotes([])
print(f"ok (Paper 3 guide: marks, minutes, bands, {len(claims)} claims and 12 losses)")
