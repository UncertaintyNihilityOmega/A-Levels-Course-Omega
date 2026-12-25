# checks/englang.world.varieties.py: text lengths, quotations and figures in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
na, nb = c.length(a, 180, 240), c.length(b, 180, 240)

# every quotation in questions and model answers is in one of the two texts
c.quotes([a, b])

# facts used by the answers
assert "the car needs washed" in a and "He had expected it a day earlier than I did" in a
assert "In this kind of writing" in b and "marked far away" in b and "second tool" in b

# Bell's five forms: the same five appear in the figure, the worked example and the order runs acrolect to basilect
forms = ["/aɪ ɡeɪv hɪm wʌn/", "/a ɡɪv hɪm wan/", "/a dɪ ɡɪ iː wan/", "/mɪ bɪn ɡɪ iː wan/", "/mɪ ɡiː æm wan/"]
svg = c.src[c.src.index("Bell's Guyanese creole continuum"):]
svg = svg[:svg.index("</svg>")]
pos = [svg.index(f) for f in forms]
assert pos == sorted(pos)
# each of the six variety tables has five features
for title in ["American English", "Australian English", "Indian English", "Nigerian English",
              "Singapore English and Singlish", "Caribbean English: Jamaica"]:
    sec = re.split(r"^#{2,3} ", c.src.split("### " + title, 1)[1], maxsplit=1, flags=re.M)[0]
    rows = [l for l in sec.splitlines() if l.startswith("|")]
    assert len(rows) - 2 == 5, f"{title}: {len(rows) - 2} features"
# Schneider's five phases, in order
phases = ["Foundation", "Exonormative stabilisation", "Nativisation", "Endonormative stabilisation", "Differentiation"]
table = c.src[c.src.index("| Phase | What happens"):]
assert [table.index("**" + p + "**") for p in phases] == sorted(table.index("**" + p + "**") for p in phases)
assert "3 to 5 million" in c.src
print(f"ok (Text A {na}, Text B {nb})")
