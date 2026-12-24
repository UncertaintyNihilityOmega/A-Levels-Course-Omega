# checks/englang.f.meaning.py: text lengths and quotations
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A")
b = c.text("Text B")
cc = c.text("Text C")
d = c.text("Text E")   # the library speech
memo = c.text("Memo")
e = c.text("Text D")   # the night market
# the three flat descriptions are about 70 words each, the speech about 120
na, nb, nc = c.length(a, 62, 78), c.length(b, 62, 80), c.length(cc, 62, 78)
nd = c.length(d, 112, 135)
nm = c.length(memo, 80, 120)
ne = c.length(e, 60, 85)
# every quotation is really in one of the texts (words quoted from a sentence in an example are listed)
c.quotes([a, b, cc, d, e, memo], allow={"radiant"})
# the figure and the table hold the three rungs of the ladder
for w in ("ask", "question", "interrogate"):
    assert f">{w}</text>" in c.src, w
# swap-the-word set and practice
assert len(re.findall(r"^Q:", c.block("Swap the word"), flags=re.M)) == 6
# the flat: the inspector's figures appear in the text
assert "3.2 square metres" in cc and "40 by 60 centimetres" in cc
print(f"ok (A {na}, B {nb}, C {nc}, market {ne}, speech {nd}, memo {nm} words)")
