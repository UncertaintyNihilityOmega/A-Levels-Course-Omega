# checks/englang.exam.p2.py: marks, weightings, the two one-hour plans, level bands and lengths in the Paper 2 guide
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
s = c.src

# marks (FACTS "Objectives"): (AO2, AO3)
q = [(15, 0), (0, 10), (25, 0)]
assert [sum(v) for v in q] == [15, 10, 25] and sum(map(sum, q)) == 50
assert sum(v[0] for v in q) == 40 and sum(v[1] for v in q) == 10 and "| Paper | 40 | 10 | 50 |" in s
assert 40 / 50 == 4 / 5

# one hour each
a, b = [7, 25, 23, 5], [3, 8, 42, 7]
assert sum(a) == 60 and sum(b) == 60 and 2 * 60 == sum(a) + sum(b)
assert "*7, 25, 23, 5; then 3, 8, 42, 7*" in s

# level bands (mark scheme 21)
for lv, x, y, z in [(5, "13–15", "9–10", "21–25"), (4, "10–12", "7–8", "16–20"), (3, "7–9", "5–6", "11–15"),
                    (2, "4–6", "3–4", "6–10"), (1, "1–3", "1–2", "1–5")]:
    assert f"| {lv} | {x} | {y} | {z} |" in s, lv

# twelve losses
nums = [int(n) for n in re.findall(r"^\| \*\*(\d+)\.", s, flags=re.M)]
assert nums == list(range(1, 13)), nums
# the form table: 21 forms, each with a first and a last line
tab = s.split("| Form | A first line that works |")[1].split("\n\n")[0]
rows = [r for r in tab.splitlines()[2:] if r.startswith("|")]
assert len(rows) == 21 and all(r.count("|") == 4 for r in rows), len(rows)
# the model plan is short: under a minute to write
plan = re.search(r"^> Blog; (.*)$", s, flags=re.M).group(1)
assert len(plan.split()) <= 50
c.quotes([])
print(f"ok (Paper 2 guide: marks, two hours, bands, {len(rows)} forms)")
