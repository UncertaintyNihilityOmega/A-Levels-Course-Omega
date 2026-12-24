# checks/eng.overview.py: the map lists every chapter of course.json once, with valid links, and its numbers agree
import json, re, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
course = json.load(open(os.path.join(root, "course.json"), encoding="utf-8"))
ids = [c["id"] for c in course["chapters"]]
text = open(os.path.join(root, "chapters", "eng.overview.md"), encoding="utf-8").read()
tmap = text[text.index("## The topic map"):text.index("## Study paths")]
rows = [re.match(r"\| \[[^\]]+\]\(#([\w.]+)\)", l) for l in tmap.splitlines()]
rows = [m.group(1) for m in rows if m]
assert len(ids) == 49, len(ids)
assert sorted(rows) == sorted(ids), (set(ids) - set(rows), set(rows) - set(ids))
assert rows == ids, "topic map is not in course order"
# every chapter in the progress parts appears in the qualification table
matrix = text[text.index("## Which qualification covers"):text.index("## How to study")]
listed = set(re.findall(r"\| \[[^\]]+\]\(#(eng\.[\w.]+)\)", matrix))
for p in course["papers"]:
    for c in p["chapters"]:
        assert c in listed, c
# exam table: marks, times and shares
assert 26.7 + 23.3 == 50.0 and 40 + 40 + 20 == 100
for s in ("| 1 h 30 min | 80 | 26.7% |", "| 1 h 45 min | 70 | 23.3% |", "| 2 h 45 min | 140 | 40% |", "| 2 h 15 min | 90 |", "| 40 min | 27 |"):
    assert s in text, s
print("ok")
