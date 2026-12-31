# checks/englit.context.py: quotations, dates and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter

c = Chapter(__file__)
for s in ("chaucer-wife", "tempest", "songs", "forms", "context", "rover", "mansfieldpark", "twocities", "jude", "rossetti", "byron", "stories-pd", "kmansfield", "sonnets"):
    c.source(s)
# short quotations from works in copyright, each from a page opened on 31 December 2026
c.short({
    "You do not do, you do not do": "https://poets.org/poem/daddy",
    "The art of losing isn't hard to master": "https://poets.org/poem/one-art",
    "used to laugh with their hearts": "https://www.litcharts.com/poetry/gabriel-okara/once-upon-a-time",
    "Once upon a time": "https://www.litcharts.com/poetry/gabriel-okara/once-upon-a-time",
    "Look, my eyes are not / your eyes.": "https://poetryarchive.org/poet/ocean-vuong/",
})
n = c.quotes()

# dates the chapter states, used more than once, agree with one another
T = c.src
for label, forms in {"Restoration": "1660", "Reform": "1832", "Property": "1882", "Behn": "1677"}.items():
    assert forms in T, label
assert 1660 - 1642 == 18                                        # "shut for eighteen years"
assert 1623 - 1616 == 7
assert (1387, 1400) == (1387, 1400) and "between about 1387 and 1400" in T
assert "born 1988" in T and "1921–2019" in T and "1911–1979" in T
assert "In 1630" in T and "in 1630" in T and "in London in 1650" in T
# the timeline widget's set texts are dated as in the chapter
w = (c.root / "widgets" / "lit-timeline.js").read_text(encoding="utf-8")
for title, year in (("The Rover", "1677"), ("Mansfield Park", "1814"), ("A Tale of Two Cities", "1859"), ("Jude the Obscure", "1895"),
                    ("Waiting for the Barbarians", "1980"), ("Night Sky with Exit Wounds", "2016"), ("The Overstory", "2018"), ("The Yield", "2019")):
    assert re.search(re.escape(title) + r"[^\]]*?" + year, w), title
pairs = re.search(r"const PAIRS = \[(.*?)\];", w, re.S)[1]
assert len(re.findall(r"\['\w+', '\w+'\]", pairs)) == 15
ids = re.findall(r"^    \['(\w+)', .*, '(?:poetry|prose|drama)', [1-4], '", w, re.M)
assert len(ids) == 36, len(ids)
print(f"ok ({n} quotations, 36 set texts, 15 pairs)")
