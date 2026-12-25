# checks/englang.overview.py: every chapter linked, paper table against FACTS.md, weights and study hours
import sys, pathlib, re, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
s = c.src
root = pathlib.Path(__file__).resolve().parents[1]
course = json.loads((root / "course.json").read_text(encoding="utf-8"))
ids = [ch["id"] for ch in course["chapters"] if ch["id"] != "englang.overview"]

# ---- the map links every chapter exactly once, in course order, with a line on each ----
cmap = s.split("## The course map")[1].split("## How the pages work")[0]
linked = re.findall(r"^\| \[[^\]]+\]\(#([\w.]+)\) \| [^|]+ \|$", cmap, flags=re.M)
missing = [i for i in ids if i not in linked]
assert not missing, f"chapters missing from the map: {missing}"
assert len(linked) == len(ids) == len(set(linked)), (len(linked), len(ids))
topic = [i for i in ids if ".mock." not in i and ".exam." not in i and ".mixed." not in i]
assert [i for i in linked if i in topic] == topic, "topic chapters out of course order"
assert s.count("(#englit.") == 1
assert "Next: [Words: word classes and how words are built](#englang.f.words)" in s

# ---- paper table against FACTS.md ----
facts = (root / "FACTS.md").read_text(encoding="utf-8")
for paper, time in [("1 Reading", "2 h 15 min"), ("2 Writing", "2 h"), ("3 Language Analysis", "2 h 15 min"),
                    ("4 Language Topics", "2 h 15 min")]:
    assert f"| {paper} | {time} | 50 |" in s, paper
    ftime = time.replace(" h", " h").replace(" 15 min", " 15 min")
    assert re.search(rf"^\| {re.escape(paper)} \| {re.escape(ftime)} \|", facts, flags=re.M), paper
assert "AS = Papers 1 + 2 (50% each). A Level = all four (25% each)" in facts

# weights: FACTS table by paper gives AS and A Level
per = {}
for n in range(1, 5):
    m = re.search(rf"^\| Paper {n} \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", facts, flags=re.M)
    per[n] = list(map(int, m.groups()))
    assert sum(per[n]) == 100
for k, ao in enumerate(["AO1", "AO2", "AO3", "AO4", "AO5"]):
    as_w = (per[1][k] + per[2][k]) / 2
    al_w = sum(per[n][k] for n in per) / 4
    row = [l for l in s.splitlines() if l.startswith(f"| **{ao}** |")][0]
    a, b = [int(x) for x in re.findall(r"(\d+)% \|", row)]
    assert (a, b) == (as_w, al_w), (ao, a, b, as_w, al_w)
assert 20 + 10 == 30

# per-paper shares of the objectives, against FACTS
for n, name in enumerate(["1 Reading", "2 Writing", "3 Language Analysis", "4 Language Topics"], 1):
    cells = " | ".join(f"{v}%" if v else "0" for v in per[n])
    assert f"| {name} | {cells} |" in s, (name, cells)

# ---- study hours from the @time lines ----
def hours(cid):
    t = re.search(r"^@time (.*)$", (root / "chapters" / (cid + ".md")).read_text(encoding="utf-8"), re.M).group(1)
    m = re.match(r"(\d+)(?:–(\d+))? hours?", t)
    if m:
        return int(m.group(1)), int(m.group(2) or m.group(1))
    m = re.match(r"(\d+) h(?: (\d+) min)?", t)
    h = int(m.group(1)) + int(m.group(2) or 0) / 60
    return h, h


papers = {p["id"]: p["chapters"] for p in course["papers"]}
as_ids = papers["P1"] + papers["P2"] + ["englang.mock.p1", "englang.mock.p2"]
a2_ids = papers["P3"] + papers["P4"] + ["englang.mock.p3", "englang.mock.p4"]


def total(lst):
    return sum(hours(i)[0] for i in lst), sum(hours(i)[1] for i in lst)


as_lo, as_hi = total(as_ids)
all_lo, all_hi = total(as_ids + a2_ids)


def near5(x):
    return int(5 * round(x / 5))


assert f"about {near5(as_lo)} to {near5(as_hi)} hours for AS" in s, (as_lo, as_hi)
assert f"about {near5(all_lo)} to {near5(all_hi)} hours for the full A Level" in s, (all_lo, all_hi)

# chapter counts the plan states
def count(prefixes):
    return len([i for i in ids if i.startswith(prefixes)])


assert count(("englang.f.",)) + 1 == 8                                   # foundations with skills
assert len([ch for ch in course["chapters"] if ch["group"] == "Paper 1: reading and analysis"]) == 7
assert len([ch for ch in course["chapters"] if ch["group"] == "Paper 2: writing"]) == 7
assert count(("englang.change",)) == 6 and count(("englang.acquisition", "englang.cla.")) == 6
assert count(("englang.world",)) == 5 and len([i for i in ids if i == "englang.self" or i.startswith("englang.self.")]) == 5

# pace: hours a week the plans imply (about 4.3 weeks a month)
assert 4 <= (as_lo + as_hi) / 2 / (8 * 4.3) <= 5                          # AS: 8 working months of 9
assert 3.5 <= ((all_lo + all_hi) / 2) / (17 * 4.3) <= 5                   # A Level: about 5 hours a week
assert 8 <= (as_lo + as_hi) / 2 / (4 * 4.3) <= 9.5 and 7 <= (all_lo + all_hi) / 2 / (9 * 4.3) <= 9.5

# level bands out of 25
for lv, band in [(5, "21–25"), (4, "16–20"), (3, "11–15"), (2, "6–10"), (1, "1–5")]:
    assert re.search(rf"^\| {lv} \| \w+ \| {band} \|", s, flags=re.M), lv
notice = c.text("A notice")
c.quotes([notice])
print(f"ok (course map: {len(linked)} chapters linked; hours AS {as_lo:g}–{as_hi:g}, A Level {all_lo:g}–{all_hi:g})")
