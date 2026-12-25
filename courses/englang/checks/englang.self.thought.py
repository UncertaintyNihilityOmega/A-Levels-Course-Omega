# checks/englang.self.thought.py: text lengths, quotations, paragraph references, the scale figure and reported figures
import sys, re, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
A = c.text("Text A:")
B = c.text("Text B:")
c.length(A, 285, 330)   # package: a 300-word article
c.length(B, 240, 275)   # package: a 250-word blog

# every ‘…’ outside the texts is in a text; quotations of real writers use double quotes
c.quotes([A, B], allow={"time", "what we call ‘time"})

def parts(title):
    body = c.block(title)
    return {int(m.group(1)): plain(m.group(2)) for m in re.finditer(r"^\*\*(\d+)\*\* (.*)$", body, flags=re.M)}

a, b = parts("Text A:"), parts("Text B:")
assert sorted(a) == list(range(1, 9)) and sorted(b) == list(range(1, 8))
for n, q in [(1, "By the arithmetic of his grandmother's kitchen in Hilo, he has seven"), (3, "It sounds like you're pushing him out"),
             (3, "for forms and lawyers"), (5, "He could tell me who came out of whom"), (5, "wasn't confused"),
             (6, "built into the way they speak to one another"), (6, "they want to know who is older"), (6, "fussy elsewhere")]:
    assert q in a[n], (n, q)
assert "broke a neighbour's window" in a[4] and "walk a younger one to school" in a[4]
for n, q in [(2, "has to admit"), (4, "I know precisely what I mean"), (5, "a niece"), (5, "softer and slower"),
             (6, "it arrives with weight"), (7, "failing to say it in either")]:
    assert q in b[n], (n, q)

# the scale figure: every label inside the viewBox, rows at least 20 apart, a dot or square beside each label
svg = re.search(r"<svg viewBox=\"0 0 320 384\".*?</svg>", c.src).group(0)
labels = [(cl, int(x), int(y), t) for cl, x, y, t in re.findall(r'<text class="(tb|tl)" x="(\d+)" y="(\d+)">([^<]+)</text>', svg)]
assert len(labels) == 13
for cl, x, y, t in labels:
    assert x + len(t) * (7.8 if cl == "tb" else 7) <= 318 and 10 <= y <= 380, t
ys = [y for _, _, y, _ in labels]
assert all(b2 - a2 >= 20 for a2, b2 in zip(ys, ys[1:])), ys
marks = sorted([int(y) for y in re.findall(r'<circle class="fp ln" cx="24" cy="(\d+)"', svg)] +
               [int(y) + 7 for y in re.findall(r'<rect class="fm s-acc sw2" x="17" y="(\d+)"', svg)])
assert len(marks) == 13 and all(abs((y - 4) - m) <= 2 for y, m in zip(ys, marks)), list(zip(ys, marks))

# figures reported in the chapter (from the sources named there)
assert "98 languages" in c.src and "20 of them" in c.src and "110 unwritten languages" in c.src
assert "65%" in c.src and "about 41 miles an hour" in c.src and round(40.8) == 41 and round(31.8) == 32
c.done()
