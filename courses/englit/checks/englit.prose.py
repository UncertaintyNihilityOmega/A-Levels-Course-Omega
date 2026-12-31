# checks/englit.prose.py: quotations, printed passages and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words, norm

c = Chapter(__file__)
for s in ("stories-pd", "kmansfield", "mansfieldpark", "middlemarch", "prose"):
    c.source(s)

# printed passages are complete
c.text("Text A")                                   # written for this course
b = c.passage("Passage B", "stories-pd", first="True!—nervous", last="rid myself of the eye forever.")
g = c.passage("Text C", "prose", first="It is very seldom", last="with seats under them.")
assert 350 <= g <= 450, g

# quotations from the invented texts and model paragraphs that are not from a source
n = c.quotes()

# the lit-annotate set "free" prints the story word for word
js = (c.root / "widgets/lit-annotate-free.js").read_text(encoding="utf-8")
pas = "".join(re.findall(r"'((?:[^'\\]|\\.)*)'", js[js.index("passage:"):js.index("items:")]))
pas = re.sub(r"\[\[\w+\|([^\]]*)\]\]", r"\1", pas)
assert norm(pas) in norm(c.raw("kmansfield")), "widget passage differs from the story"

# counts and claims the chapter states
five = [l for l in c.block("Text A").splitlines() if l.startswith("**")]
assert len(five) == 5
P = " ".join(words(c.block("Passage B")))
assert P.count("very very") == 1 and len(re.findall(r"\bvery\b", P)) >= 3
C = c.block("Text C")
assert len(re.findall(r"^\*\*\d+\*\*", C, flags=re.M)) == 20
par = {int(m[1]): m[2] for m in re.finditer(r"^\*\*(\d+)\*\* (.*)$", C, flags=re.M)}
assert par[13].startswith("Personally") and par[14].startswith("Personally") and par[15] == "But what is one to do?"
assert "less opposition" in par[17] and "physician" in par[7] and "physician" in par[11] and par[8].startswith("You see")
total = len([w for w in re.sub(r"<[^>]+>", " ", c.src).split() if re.search(r"\w", w)])
assert 6300 <= total <= 8500, total
print(f"ok (Passage B {b} words, Text C {g}, {n} quotations, chapter {total} words)")
