# checks/englang.mock.p1.py: text and model lengths, word limits, quotations, paragraph references and mark totals
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s = c.src
a, b = c.text("Text A"), c.text("Text B")
na, nb = c.length(a, 600, 700), c.length(b, 620, 720)

count = lambda t: len([w for w in plain(t).split() if re.search(r"\w", w)])
tries = re.findall(r"^:::try\s*\n(.*?)^:::\s*$", s, flags=re.M | re.S)
assert len(tries) == 2 and len(re.findall(r"^:::try ", s, flags=re.M)) == 0

def quoteblocks(t):
    out, cur = [], []
    for l in t.splitlines():
        if l.startswith(">"):
            cur.append(l[1:])
        elif cur:
            out.append("\n".join(cur)); cur = []
    if cur: out.append("\n".join(cur))
    return out

q1, q2 = map(quoteblocks, tries)
letter, l3a, compare, l3b = q1
essay, l3c = q2
lens = {"letter": count(letter), "compare": count(compare), "essay": count(essay), "l3": [count(l3a), count(l3b), count(l3c)]}
print("Text A", na, "Text B", nb, lens)
assert 150 <= lens["letter"] <= 200
assert 500 <= lens["compare"] <= 600
assert 700 <= lens["essay"] <= 850

# marks: 10 + 15 = 25 and 25; paper total 50
m1 = re.search(r"^Q: \[(\d+) marks\]", tries[0], flags=re.M).group(1)
m2 = re.search(r"^Q: \[(\d+) marks\]", tries[1], flags=re.M).group(1)
assert (int(m1), int(m2)) == (25, 25)
assert re.findall(r"\((\d+) marks\)", tries[0]) == ["10", "15"]
assert "| (a) | 5 | 5 | none | 10 |" in tries[0] and "| (b) | 5 | none | 10 | 15 |" in tries[0]
assert "AO1 5" in tries[1] and "AO3 20" in tries[1]

# every quotation is in a source text, in the model letter (part (b) quotes it) or in the model the comment follows
c.quotes([a, b, plain(letter)])

def quotes_in(block, *sources):
    for q in re.findall(r"‘([^’]*?)’(?![a-z])", block):
        for part in re.split(r"\s*…\s*", q):
            part = part.strip(" .,;:!?")
            assert any(part.lower() in x.lower() for x in sources), f"‘{q}’ not in source"

first, second = tries
quotes_in(first, a, plain(letter))
quotes_in(second, b)
quotes_in(compare, a, plain(letter))
quotes_in(essay, b)

# paragraph claims
paras = {int(n): t for n, t in re.findall(r"^\*\*(\d+)\*\* (.*)$", c.block("Text A"), flags=re.M)}
assert sorted(paras) == list(range(1, 10))
assert "council" in paras[8] and not any("council" in paras[i] for i in range(1, 8))   # ‘reaches the council only in its eighth paragraph’
assert "seventy-one" in paras[1] and "She is counting" in paras[9] and "does not count" in paras[1]
letter_paras = [p.strip() for p in plain_p] if False else [p for p in re.split(r"\n\s*\n", "\n".join(l.strip() for l in letter.splitlines())) if p.strip()]
assert letter_paras[1].startswith("Dear") and "committee will decide" in letter_paras[3] and letter_paras[2].startswith("I am fifteen")
brochure = {int(n): t for n, t in re.findall(r"^\*\*(\d+)\*\* (.*)$", c.block("Text B"), flags=re.M)}
assert sorted(brochure) == list(range(1, 12))

# facts inside the texts agree with each other
assert 30 + 40 + 13 == 83 and "eighty-three steps" in a
assert 2026 - 1986 == 40 and 1986 - 31 + 71 == 2026 and "forty years" in a
assert 1997 - 1986 == 11 and "eleven-year-old" in a
assert 2 * 20 + 40 == 80   # 2.40 is twenty to three
assert "twenty to three" in b and "2.40" in b

# a Level 5 directed response lifts no run of five words from its source
def runs(t, k=5):
    w = re.findall(r"[a-z']+", t.lower())
    return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}
assert not runs(a) & runs(plain(letter)), runs(a) & runs(plain(letter))
c.done()
