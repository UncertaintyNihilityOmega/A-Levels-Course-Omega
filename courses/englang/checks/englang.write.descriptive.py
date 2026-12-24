# checks/englang.write.descriptive.py: model lengths, quotations, focus words and stated counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
student = c.text("Student description")

def quoted_block(title):
    return plain("\n".join(l[1:] for l in c.block(title).splitlines() if l.startswith(">")))

count = lambda t: len([w for w in t.split() if re.search(r"\w", w)])
model = quoted_block("A railway station during a power cut, a full Level 5")
market = quoted_block("A market closing")
levels = [quoted_block(f"Level {n}:") for n in (2, 3, 4, 5)]
repaired = quoted_block("Spot the error: a diary of a visit")

nm = count(model)
assert 600 <= nm <= 900 and abs(nm - 730) <= 12, f"model is {nm} words"
assert "about 730 words" in c.src
# the Level 5 moment is the model's own second passage, word for word
assert levels[3] in model
lv = [count(t) for t in levels]
assert all(50 <= n <= 90 for n in lv), lv
# the level commentary's counts
assert len(re.findall(r"\bstops?\b", levels[1])) == 3, "Level 3 'stop' three times"
assert len(re.findall(r"\bvery\b", levels[0])) == 3, "Level 2 'very' three times"
assert "very" not in repaired

hay = [student, model, market, repaired, *levels]
c.quotes(hay)
for q in re.findall(r"‘([^’]*)’", c.src):
    assert any(q in t for t in hay), f"capitals or wording differ: {q}"

# six thirty-one minus five fifty-two (eight minutes to six) is 39 minutes
assert (6 * 60 + 31) - (5 * 60 + 52) == 39 and "thirty-nine minutes" in model and "eight minutes to six" in model
# "the change into six words"
assert count("Instead of prices there was iron") == 6 and "into six words" in c.src
stretch = re.search(r"For example: \*(From the footbridge.+?)\*", c.src).group(1)
assert count(stretch) <= 70, count(stretch)
assert 3 + 8 + 42 + 7 == 60
print(f"ok (model {nm}, market opening {count(market)}, levels {lv}, repair {count(repaired)}, student {count(student)}, stretch {count(stretch)})")
