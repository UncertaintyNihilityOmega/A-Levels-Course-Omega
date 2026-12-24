# checks/englang.imaginative.py: story lengths, quotations, Freytag figure labels and stated counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
student = c.text("Student opening")
ending = c.text("Student ending")

def quoted_block(title):
    return plain("\n".join(l[1:] for l in c.block(title).splitlines() if l.startswith(">")))

count = lambda t: len([w for w in t.split() if re.search(r"\w", w)])
story = quoted_block("The Spare Key, a full Level 5 answer")
body = story.replace("The Spare Key ", "", 1)
closing = quoted_block("Closing Time, a Level 5 opening")
levels = [quoted_block(f"Level {n}:") for n in (2, 3, 4, 5)]

ns, nc = count(body), count(closing)
assert 600 <= ns <= 900 and abs(ns - 810) <= 15, f"model story is {ns} words"
assert "about 810 words" in c.src
assert nc <= 400 and abs(nc - 380) <= 8, f"suspense opening is {nc} words"
assert "A suspense opening in 380 words" in c.src and "about 380 words" in c.src
lv = [count(t) for t in levels]
assert all(60 <= n <= 110 for n in lv), lv
# the Level 5 opening is the model story's own first lines, word for word
assert body.startswith(levels[3]), "Level 5 opening differs from the model story"

# every quotation in curly quotes is in a text of the chapter, capitals included
others = [quoted_block(t) for t in ("Spot the error: an opening",)]
hay = [student, ending, story, closing, *levels]
c.quotes(hay)
for q in re.findall(r"‘([^’]*)’", c.src):
    assert any(q in t for t in hay), f"capitals or wording differ: {q}"

# things the commentary says are in the story
for s in ("Don't", "standing", "since I was six", "I can't", "I tried it again anyway", "label swinging", "curls of metal",
          "boiler", "bus stop"):
    assert s in story, s
assert "thirteen" in closing and "I sold fourteen" in closing and "H9 was down" in closing
for s in ("Sticky hinge", "Heating"):
    assert s in closing
# "in fourteen words"
late = re.search(r":::col Starts late\n\*(.+?)\*", c.src).group(1)
assert count(late) == 14, count(late)
# stretch answer keeps to its own limit
stretch = re.search(r"For example: \*(He had ruled.+?don't\.)\*", c.src).group(1)
assert count(stretch) <= 120, count(stretch)
# 'A sentence that names a feeling' and shares of the 750-word story
assert 150 + 250 + 150 + 120 + 80 == 750
print(f"ok (story {ns}, suspense {nc}, level openings {lv}, repair {count(others[0])}, student {count(student)})")
