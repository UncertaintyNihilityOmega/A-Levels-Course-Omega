# checks/englang.world.ethics.py: text lengths, every quotation, the figures the chapter quotes
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter

c = Chapter(__file__)
a = c.text("Text A:")
b = c.text("Text B:")
na = c.length(a, 200, 240)
nb = c.length(b, 200, 240)

# quotations from published writers, checked at source (see packages/P17.md)
real = {"able to carry the weight of my African experience", "a new English",
        "submission to many different kinds of use", "forced down our throats",
        "I have been given this language and I intend to use it"}
c.quotes([a, b], allow=real)

# figures
assert round(2 / 58 * 100, 1) == 3.4                                  # Ulwa first year, Hale
assert round(75513 * 0.356) == 26883 and "75,513" in c.src
assert 3000 + 2400 + 600 == 6000                                      # Krauss
assert round(562000 - 538300) == 23700 and "17.8" in c.src and "19 per cent" in c.src
assert 1975 + 25 == 2000 and 2003 - 1975 == 28 and 1975 - 1950 == 25  # the family's ages
assert c.src.count("18.4 per cent") == 1 and c.src.count("18.6 per cent") == 1
assert len(re.findall(r"^### Claim \d", c.src, flags=re.M)) == 6
c.done()
