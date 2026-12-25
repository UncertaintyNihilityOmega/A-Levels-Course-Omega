# checks/englang.world.essay.py: text lengths, every quotation, model length and margins, mark totals, the fact bank
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
t = c.text("Text C:")
na = c.length(a, 400, 500)
nb = c.length(b, 400, 500)
nc = c.length(t, 250, 399)          # planning text, said to be shorter than the paper's

# real quotations from Achebe 1965 (see packages/P17.md) and two terms of art
c.quotes([a, b, t], allow={"new English", "norm-providing"})

# the model answer: 800 words or more, margins for AO1, AO2 and AO4
body = c.block("Discuss the most important issues in Text A")
quoted = "\n".join(l[1:] for l in body.splitlines() if l.startswith(">"))
mw = c.length(plain(quoted), 800, 900)
for ao in ("AO1", "AO2", "AO4"):
    assert re.search(r"\*\*Margin · [^\n]*" + ao, body), ao
assert abs(mw - 820) <= 15 and "about 820 words" in c.src
marks = re.search(r"AO1 (\d+)/10.*?AO2 (\d+)/5.*?AO4 (\d+)/10.*?Total (\d+)/25", body, flags=re.S)
assert marks and sum(int(x) for x in marks.groups()[:3]) == int(marks.group(4)) == 24

# the fact bank has twenty facts
bank = c.src.split("## Evidence you can use", 1)[1].split("## Set 1", 1)[0]
nums = [int(n) for n in re.findall(r"^(\d+)\. ", bank, flags=re.M)]
assert nums == list(range(1, 21)), nums
assert round(562000 / 1000) == 562 and "538,300" in bank and "75,513" in bank and "35.6 per cent" in bank

# timing arithmetic
assert 10 + 10 + 42 + 5 == 67 and 2 * 67 <= 135 and 17 <= 750 / 42 <= 19
assert 800 <= 42 * 20.5
c.done()
