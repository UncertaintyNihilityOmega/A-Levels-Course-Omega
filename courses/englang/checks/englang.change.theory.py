# checks/englang.change.theory.py: quotations, the invented S-curve and gravity numbers, and text length
import sys, pathlib, re, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
na, nb = c.length(a, 150, 250), c.length(b, 120, 200)

# genuine short quotations (checked 25 Dec 2026; sources in packages/P11.md)
genuine = {
    "add fins one year and remove them the next",        # Postal 1968, p. 283
    "our language is extremely imperfect",               # Swift 1712 (CELT)
    "ascertaining and fixing our language for ever",
    "tongues, like governments, have a natural tendency to degeneration",   # Johnson 1755 (Gutenberg 5430)
    "lash the wind",
    "an enormous Solecism",                              # Lowth 1762 (Gutenberg 72554)
}
c.quotes([a, b], allow=genuine)
for s in ["slide", "literally the end of the world", "Since when was action a verb?", "sheer laziness", "hold the line",
          "especially their teachers", "actioning", "The world, I am pleased to report, continues"]:
    assert s in b, f"not in Text B: {s}"
assert "forty-three years" in b

src = c.src
# phrases from Text A used in questions and models, in italics or quotes, word for word
for s in ["self-scan", "I'm after asking", "lowkey", "Chill Zone", "podcast nook", "teens' corner", "less fines", "fewer fines",
          "chairperson", "Mrs Nwosu", "text it", "audiobooks", "Grandparents, you can borrow headphones", "four answers",
          "many style guides prefer", "kept less for now", "they tell me it is lowkey the best seat in the house"]:
    assert s.lower() in a.lower(), f"not in Text A: {s}"
paras = dict(re.findall(r"^\*\*(\d)\*\* (.*)$", c.block("Text A"), flags=re.M))
assert "after asking" in paras["2"] and "lowkey" in paras["2"] and "less fines" in plain(paras["4"])

# gravity: pull = P1 * P2 / d^2 for the invented towns
pull = lambda p, q, d: p * q / d ** 2
ratio = pull(900_000, 300_000, 120) / pull(900_000, 3_000, 30)
assert math.isclose(ratio, 6.25) and "6.25 times" in src and 120 / 30 == 4

# S-curve: the invented table is the plotted logistic, rounded
f = lambda x: 96 / (1 + math.exp(-(x - 4.5)))
years = [2015, 2017, 2019, 2020, 2021, 2023, 2025]
table = [round(f(y - 2015)) for y in years]
assert table == [1, 7, 36, 60, 78, 93, 96], table
assert "| " + " | ".join(str(v) for v in table) + " |" in src
assert '96/(1+exp(-(x-4.5)))' in src
for x, y in ((1, 2.6), (4.5, 48), (9, 95)):
    assert abs(f(x) - y) < 1, (x, f(x))

# Question 1 marks
assert 5 + 5 + 15 == 25
words = len([w for w in plain(src).split() if re.search(r"\w", w)])
print(f"ok (Text A {na}, Text B {nb}, chapter about {words} words)")
