# checks/englang.self.essay.py: text lengths, every quotation (chapter and widget set), model length and margins,
# mark totals, the fact bank and timing arithmetic
import sys, pathlib, re
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
t = c.text("Text C:")
na = c.length(a, 440, 500)                 # "460 words"
nb = c.length(b, 430, 500)                 # "450 words"
nc = c.length(t, 285, 340)                 # "300 words", said to be shorter than the paper's
c.quotes([a, b, t])

# every quotation in the widget set must be in Text A
js = (root / "widgets" / "lang-markit-self1.js").read_text(encoding="utf-8")
for q in re.findall(r"‘([^’]*)’", js):
    assert plain(q).lower() in a.lower(), q
levels = [int(n) for n in re.findall(r"level: (\d),", js)]
assert sorted(levels) == [1, 2, 3, 4, 5], levels

# the model answer: 800 words or more, margins for AO1, AO2 and AO4
body = c.block("Discuss the most important issues in Text A")
quoted = "\n".join(l[1:] for l in body.splitlines() if l.startswith(">"))
mw = c.length(plain(quoted), 800, 920)
for ao in ("AO1", "AO2", "AO4"):
    assert re.search(r"\*\*Margin · [^\n]*" + ao, body), ao
said = int(re.search(r"The model is about (\d+) words", c.src).group(1))
assert abs(mw - said) <= 20, (mw, said)
marks = re.search(r"AO1 (\d+)/10.*?AO2 (\d+)/5.*?AO4 (\d+)/10.*?Total (\d+)/25", body, flags=re.S)
assert marks and sum(int(x) for x in marks.groups()[:3]) == int(marks.group(4)) == 24

# the fact bank has twenty facts
bank = c.src.split("## Evidence you can use", 1)[1].split("## Set 1", 1)[0]
nums = [int(n) for n in re.findall(r"^(\d+)\. ", bank, flags=re.M)]
assert nums == list(range(1, 21)), nums
for s in ("**62%**", "**51%**", "**20%**", "**2004**", "**2014**", "**1906**", "**1996**", "**2001**", "**1977**"):
    assert s in bank, s

# timing arithmetic
assert 10 + 10 + 42 + 5 == 67 and 2 * 67 <= 135 and 17 <= 750 / 42 <= 19 and 850 <= 42 * 20.5
c.done()
