# checks/englang.mock.p4.py: article and model lengths, paragraph numbers, quotations, facts and mark totals
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s = c.src
a, b = c.text("Text A"), c.text("Text B")
na, nb = c.length(a, 420, 490), c.length(b, 420, 490)
count = lambda x: len([w for w in plain(x).split() if re.search(r"\w", w)])
for title, n in (("Text A", 7), ("Text B", 7)):
    assert [int(x) for x in re.findall(r"^\*\*(\d+)\*\* ", c.block(title), flags=re.M)] == list(range(1, n + 1)), title

tries = re.findall(r"^:::try\s*\n(.*?)^:::\s*$", s, flags=re.M | re.S)
assert len(tries) == 2 and not re.findall(r"^:::try ", s, flags=re.M)

def quoteblocks(x):
    out, cur = [], []
    for l in x.splitlines():
        if l.startswith(">"):
            cur.append(l[1:])
        elif cur:
            out.append("\n".join(cur)); cur = []
    if cur: out.append("\n".join(cur))
    return out
(m1, l1), (m2, l2) = map(quoteblocks, tries)
lens = [count(m1), count(l1), count(m2), count(l2)]
print("Text A", na, "Text B", nb, "models and level 3", lens)
assert 700 <= lens[0] <= 850 and 700 <= lens[2] <= 850 and 50 <= lens[1] <= 120 and 50 <= lens[3] <= 120

# every quotation is in the article that its answer is about
c.quotes([a, b])
def quotes_in(block, source):
    for q in re.findall(r"‘([^’]*)’", block):
        for part in re.split(r"\s*…\s*", plain(q)):
            part = part.strip(" .,;:!?")
            assert part.lower() in source.lower(), f"‘{q}’ not in source"
quotes_in(tries[0], a)
quotes_in(tries[1], b)

# the articles agree with themselves
assert len("Sprout") == 6 and "same six letters" in b
assert "five years" in a and "two official languages" in a and "He has not said how much further" in a

# marks: two questions of 25, total 50; the objectives add up
marks = [int(re.search(r"^Q: \[(\d+) marks\]", x, flags=re.M).group(1)) for x in tries]
assert marks == [25, 25]
for x in tries:
    assert "AO1 10 (understanding" in x and "AO2 5 (writing)" in x and "AO4 10" in x and "AO1 10, AO4 9, AO2 5" in x
    assert "(24/25)" in x
assert 10 + 5 + 10 == 25 and 10 + 9 + 5 == 24
c.done()
