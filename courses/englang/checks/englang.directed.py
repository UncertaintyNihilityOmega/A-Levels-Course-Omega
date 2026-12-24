# checks/englang.directed.py: text lengths, answer lengths, the line-by-line cut, quotations and marks
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A: a feature article about night-shift")
b = c.text("Text B: a feature article on a school")
t_c = c.text("Text C: an item from a community")
na, nb, nc = c.length(a, 550, 750), c.length(b, 550, 750), c.length(t_c, 180, 230)

# every answer that is a model (or the repair) is 150-200 words
titles = ["Answer at Level 2", "Answer at Level 3", "Answer at Level 4", "Answer at Level 5",
          "In the style of Text A", "Practice task 1", "Practice task 2", "Practice task 3", "Practice task 4"]
ans = {t: c.answer(t, 150, 200) for t in titles}
# the repair block holds the weak answer (first quotation) and the repair (the rest)
spot = c.block("Spot the error: a student's email")
groups, cur = [], []
for line in spot.splitlines():
    if line.startswith(">"):
        cur.append(line[1:])
    elif cur and line.strip():
        groups.append(cur); cur = []
if cur: groups.append(cur)
assert len(groups) == 2, f"spot block has {len(groups)} quoted groups"
count = lambda lines: len([w for w in plain("\n".join(lines)).split() if re.search(r"\w", w)])
weak, repair = count(groups[0]), count(groups[1])
assert 80 <= weak <= 120, f"weak copied answer is {weak} words (chapter says about 100)"
assert 150 <= repair <= 200, f"repair is {repair} words"

# the cut: every line's counts, and the two totals (260 and 195)
src = c.src
sect = src[src.index("## Cutting 260 words to 195"):src.index("## Accuracy")]
lines = re.findall(r"\*\*Line (\d+)\*\* \((\d+) words to (\d+)\)[^\n]*\n\n- Before: ([^\n]*)\n- After: ([^\n]*)", sect)
assert len(lines) == 14, f"found {len(lines)} lines"
words = lambda s: 0 if s.strip() == "(nothing)" else len([w for w in s.replace("*", "").split() if re.search(r"\w", w)])
before_total = after_total = 0
for n, wb, wa, before, after in lines:
    assert words(before) == int(wb), f"line {n}: before is {words(before)}, says {wb}"
    assert words(after) == int(wa), f"line {n}: after is {words(after)}, says {wa}"
    before_total += int(wb); after_total += int(wa)
assert before_total == 260 and after_total == 195, f"totals {before_total} and {after_total}"

# marks: (a) AO1 5 + AO2 5 = 10; the four answers are 4, 6, 8, 10
for lvl, total in [(2, 4), (3, 6), (4, 8), (5, 10)]:
    blk = c.block(f"Answer at Level {lvl}")
    assert f"**AO1: {lvl} out of 5.**" in blk and f"**AO2: {lvl} out of 5.**" in blk and f"**{total} out of 10.**" in blk
assert 12 + 22 + 30 + 3 == 67 and 5 + 14 + 3 == 22 and 35 + 55 + 65 + 35 == 190

# facts the writing relies on must be in Text A
for s in ["ten to six", "twenty to five", "three degrees", "eighty minutes", "October", "number 14", "four kilometres", "fish market", "three hundred", "Valentine's week"]:
    assert s in a, s
for s in ["eleven hundred students", "nine pounds", "forty-five minutes"]:
    assert s in b, s
for s in ["Twenty-three", "fifty-one", "eleven shopping trolleys", "nine of which", "Under-sixteens"]:
    assert s in t_c, s

# every quotation is in one of the texts
c.quotes([a, b, t_c])
print(f"ok (Text A {na}, B {nb}, C {nc}; answers {[ans[t] for t in titles]}; weak {weak}, repair {repair}; cut {before_total} to {after_total})")
