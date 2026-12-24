# checks/englang.analysis.py: text lengths, quotations and mark totals in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
extracts = [c.text(f"Extract {n}") for n in (1, 2, 3)]
na, nb = c.length(a, 550, 750), c.length(b, 550, 750)

# every quotation is really in one of the texts
c.quotes([a, b, *extracts])

# the model answer's length is as stated (about 760 words)
answer = c.block("Analyse Text A, focusing")
n = len([w for w in plain("\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))).split() if re.search(r"\w", w)])
assert abs(n - 760) <= 25, f"model answer is {n} words"

# marks and time: AO1 5 + AO3 20 = 25, half of 50; 25/50 of 135 minutes is about 67; the four steps add up to 67
assert 5 + 20 == 25 == 50 / 2
assert int(135 * 25 / 50) == 67 == 10 + 7 + 45 + 5
# numbers inside Text A that the chapter or widget relies on
assert "ninety-four residents" in a and "seven pupils" in a and a.count("six forty") == 2
print(f"ok (Text A {na}, Text B {nb}, model answer {n} words)")
