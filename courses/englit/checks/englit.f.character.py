# checks/englit.f.character.py: quotations, printed passages, the figure and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words, norm

c = Chapter(__file__)
for s in ("stories-pd", "kmansfield", "mansfieldpark", "jude", "twocities", "middlemarch", "prose"):
    c.source(s)

a = c.passage("Text A", "prose", first="My dear Mr. Bennet", last="I have no objection to hearing it.")
b = c.passage("Text B", "twocities", first="A shrill sound of laughter", last="but, most especially the last.")
assert 400 <= b <= 500, b
g = c.passage("Text C", "stories-pd", first="The next morning, after preparing", last="over her abdomen.")
d = c.passage("Text D", "stories-pd", first="All that day the heat was terrible", last="We had hardly spoken since dawn.")

n = c.quotes()

# figure: every telling box has one arrow, the hanging has none
svg = re.search(r"<svg.*?</svg>", c.src, flags=re.S)[0]
assert svg.count("marker-end") == 4 and len(re.findall(r">[1-5] ", svg)) == 5 and len(re.findall(r">[A-D] ", svg)) == 4
# claims
assert len(re.findall(r"\bstain(ed)?\b", " ".join(words(c.block("Text B"))))) >= 4
total = len([w for w in re.sub(r"<[^>]+>", " ", c.src).split() if re.search(r"\w", w)])
assert 6300 <= total <= 8600, total
print(f"ok (Text B {b} words, Text C {g}, Text D {d}, {n} quotations, chapter {total} words)")
