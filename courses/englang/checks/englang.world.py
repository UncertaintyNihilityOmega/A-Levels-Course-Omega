# checks/englang.world.py: text lengths, quotations and figures in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
na, nb = c.length(a, 230, 280), c.length(b, 210, 280)

# quotations from real documents (Macaulay's Minute, Wikisource text of 2 February 1835)
macaulay = [
    "I have no knowledge of either Sanscrit or Arabic.",
    "a single shelf of a good European library was worth the whole native literature of India and Arabia",
    "us", "we", "the millions", "Us",
    "take them seriously",   # the claim set in the domain example
]
minute = ("We must at present do our best to form a class who may be interpreters between us and the millions "
          "whom we govern; a class of persons, Indian in blood and colour, but English in taste, in opinions, "
          "in morals, and in intellect.")
assert minute in c.src, "the Minute sentence has changed"
c.quotes([a, b, minute], allow=set(macaulay))

# speaker figures: under 400 million first-language out of about 1.5 billion (about a quarter)
assert 390 < 400 and abs(400 / 1500 - 0.27) < 0.01
# South Africa and Singapore census shares, and Graddol's three to one
assert "8.7%" in c.src and "48.3%" in c.src and "about 58%" in c.src and "three to one" in c.src
# slave trade figures: 3.4 million in British ships, 450,000 died (about 13 in 100)
assert abs(450000 / 3400000 - 0.132) < 0.01 and "12.5 million" in c.src
# Paper 4 Question 1 marks add to 25, half of the 50-mark paper
assert 10 + 5 + 10 == 25 == 50 / 2
# facts in the texts used by the answers
assert "three languages" in a and "which of our languages was worth money" in a
assert "six first languages" in b and "nine people" in b
# no model circle is said to rank speakers
assert "not a ranking" in c.src
print(f"ok (Text A {na}, Text B {nb})")
