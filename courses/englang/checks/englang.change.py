# checks/englang.change.py: text lengths, every quotation, model answer and figures of the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b, cc, d = c.text("Text A"), c.text("Text B"), c.text("Text C"), c.text("Text D")
ex = [c.text(f"Extract {n}") for n in ("C", "M", "P", "R", "W", "1", "2", "3", "4")]
# the three genuine extracts and the modern original are 80 to 150 words
lengths = [c.length(t, 80, 150) for t in (a, b, cc, d)]
t = c.text("Table T")
assert "invented data" in c.src[c.src.find(":::text Table T"):][:200]
c.quotes([a, b, cc, d, t, *ex])

# long s: Text B and the written extracts keep it; the 1861 and modern texts have none
assert "ſ" in b and "ſ" not in cc and "ſ" not in d
for t in (b, ex[6], ex[7 - 1], ex[5]):
    # long s is never used at the end of a word
    assert not re.search(r"ſ(?![\w-])", t), t[:40]
# facts the chapter states about its own texts
assert "cometh" in a and "apparell" in a and "DM me" in d and "Auntie Funmi" in d

# date arithmetic stated in the chapter
assert 1400 < 1476 < 1500 and 1611 - 1526 == 85
assert 1861 - 1747 == 114
# the graph figures quoted in the text (value x unit, in per cent): see data/englang.change.py
assert round(62 * 0.004, 2) == 0.25 and round(8 * 0.004, 2) == 0.03 and round(72 * 0.004, 2) == 0.29
src = (pathlib.Path(__file__).resolve().parents[1] / "data" / "englang.change.py").read_text(encoding="utf-8")
assert "(1600, 62)" in src and "(1600, 8)" in src and "(2000, 72)" in src
# every figure event year appears in the timeline figure
ev = re.findall(r'\((\d{4}), "[pwr]", "', src)
assert len(ev) == 18 and all(f">{y} " in c.src for y in ev), ev
print("ok", lengths)
