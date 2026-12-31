# checks/englit.rossetti.2.py: quotations, printed poems, model essay length and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
c.source("rossetti"); c.source("rossetti-sources")

TITLES = {"Poem A": "Up-Hill", "Poem B": "A Better Resurrection", "Poem C": "The World", "Poem D": "Passing and Glassing",
          "Poem E": "The Thread of Life", "Poem F": "Babylon the Great", "Poem G": "At Home", "Poem H": "Shut Out"}
NUM = re.compile(r"^\s*(\*\*\d\*\*|\d\.)\s*$")
for label, title in TITLES.items():
    body = c.section("rossetti", title)
    src = [l for l in body.splitlines() if l.strip() and not NUM.match(l)]
    blk = [l for l in c.block(label).splitlines() if l.strip() and not NUM.match(l)]
    assert len(blk) == len(src), (label, len(blk), len(src))
    for i, (x, y) in enumerate(zip(blk, src), 1):
        x2 = re.sub(r"<b>(\d+)</b>", "", x)
        assert words(x2) == words(y), (label, i, x, y)
        m = re.search(r"<b>(\d+)</b>", x)
        assert not m or int(m[1]) == i, (label, i, x)
    c.blocks.append(c.block(label))

n = c.quotes()
essay = c.answer("Model essay: the passing of time", 750, 950)
assert essay > 800, essay                     # "At a little over 800 words"

def body(t):
    return [l for l in c.section("rossetti", t).splitlines() if l.strip() and not re.match(r"\s*(II\.|\d\.)\s*$", l)]
def W(t): return " ".join(words(c.section("rossetti", t)))
a = " ".join(body("The Thread of Life")[3:5]).lower()
assert len(re.findall(r"\baloof\b", a)) == 4, a                     # "rings four times in two lines"
assert sum(l.strip().startswith("And") for l in body("The Thread of Life")[8:14]) == 5   # "five of its six lines"
assert len(re.findall(r"gaze not upon her", W("Babylon the Great"))) == 3
assert len(body("Up-Hill")) == 16 and len(body("The World")) == 14 and body("The World")[8].strip().startswith("By day she stands")
assert [l.strip()[:18] for l in body("Passing and Glassing")[0::8]] == ["All things that pa"] * 3
print(f"ok ({n} quotations, model essay {essay} words)")
