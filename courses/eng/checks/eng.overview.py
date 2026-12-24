# checks/eng.overview.py: the map lists every chapter of course.json once, with valid links, and its numbers agree
import json, re, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
course = json.load(open(os.path.join(root, "course.json"), encoding="utf-8"))
ids = [c["id"] for c in course["chapters"]]
text = open(os.path.join(root, "chapters", "eng.overview.md"), encoding="utf-8").read()
tmap = text[text.index("## The topic map"):text.index("## Study paths")]
rows = [re.match(r"\| \[[^\]]+\]\(#([\w.]+)\)", l) for l in tmap.splitlines()]
rows = [m.group(1) for m in rows if m]
assert len(ids) == 53, len(ids)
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

# order: a chapter comes after the chapters its topic-map row says it needs
needs = {}
for l in tmap.splitlines():
    m = re.match(r"\| \[[^\]]+\]\(#([\w.]+)\) \|[^|]*\|(.*)\|$", l)
    if m: needs[m.group(1)] = re.findall(r"\(#(eng\.[\w.]+)\)", m.group(2))
for i, c in enumerate(rows):   # the map itself never points forward
    for n in needs[c]: assert rows.index(n) < i, ("map", c, "needs later", n)

paths = text[text.index("## Study paths"):text.index("## Which qualification covers")]
link = r"\(#(eng\.[\w.]+)\)"
def part(start):
    s = paths[paths.index(start):]
    j = s.find("\n### ", 3)
    return s if j < 0 else s[:j]
def early(order):              # (chapter, needed chapter) pairs where the needed one is not read before
    seen, out = [], set()
    for c in order:
        if c in seen: continue
        out |= {(c, n) for n in needs[c] if n not in seen}
        seen.append(c)
    return out
def table(s): return [i for l in s.splitlines() if l.startswith("|") for i in re.findall(link, l)]

first = paths[paths.index("If none of these fits"):paths.index("### I start")]
listsentence = first[:first.index("Those seven")]
# path: (reading order, text after it, pairs left out on purpose)
all_paths = {"none": (re.findall(link, listsentence), first[first.index("Those seven"):], {("eng.design", "eng.selection")})}
for name, head, left_out in [
    ("degree", "### I start", set()),
    ("h404", "### I take H404", {("eng.mechanics", "eng.rotation"), ("eng.motors", "eng.rotation"), ("eng.control", "eng.vibrations"),
                                 ("eng.energy", "eng.cycles"), ("eng.energy", "eng.fluids")}),
    ("eduqas", "### I take Eduqas", {("eng.motors", "eng.rotation"), ("eng.sensors", "eng.stress")}),
    ("esat", "### I apply", set()),
    ("btec", "### BTEC", set())]:
    s = part(head)
    after = "\n".join(l for l in s[s.index("\n|"):].splitlines() if not l.startswith("|"))
    all_paths[name] = (table(s), after, left_out)
for name, (order, after, left_out) in all_paths.items():
    got = early(order)
    for c, n in sorted(got): print(f"{name}: {c} comes before {n}")
    assert got == left_out, (name, "unexpected", got - left_out, "stale", left_out - got)
    for c, n in left_out: assert f"(#{n})" in after, (name, n, "not explained under the path")

# 12-week path: hours per week from each chapter's @time
def hours(c):
    head = open(os.path.join(root, "chapters", c + ".md"), encoding="utf-8").read()
    lo, hi = re.search(r"^@time (\d+)–(\d+) hours", head, re.M).groups()
    return (int(lo) + int(hi)) / 2
weeks = [sum(hours(c) for c in re.findall(link, l)) for l in part("### I start").splitlines() if re.match(r"\| \d+ \|", l)]
print("hours per week", weeks)
assert len(weeks) == 12 and 17 <= min(weeks) and max(weeks) <= 24, weeks
assert "about 17 to 24 hours a week" in paths
print("ok")
