# checks/englang.text.persuade.py: text lengths, quotations, model answer length, sums and line references
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
forms = {n: c.text(n + ":") for n in ("Advertisement", "Brochure", "Leaflet", "Speech", "Editorial", "Email")}
poster = c.text("Night bus poster")
na, nb = c.length(a, 600, 700), c.length(b, 550, 750)
nf = {n: c.length(t, 120, 250) for n, t in forms.items()}
c.length(poster, 25, 60)
c.quotes([a, b, poster, *forms.values()], allow={"FREE"})   # 'FREE' is the italic example in the small print question

answer = c.block("Analyse Text A, focusing")
n = len([w for w in plain("\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))).split() if re.search(r"\w", w)])
assert abs(n - 740) <= 25, f"model answer is {n} words"
assert "about 740 words" in c.src

# sums in the chapter
assert 36 * 29 == 1044 and "36 × £29 = £1,044" in c.src
assert 5 + 20 == 25

# section and paragraph references are where the chapter says they are
s = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text A"))[1:]
assert len(s) == 10, len(s)
assert "saw is bored" in s[0] and "drawer" in s[1] and "old fire station" in s[2] and "Joseph" in s[3]
assert "What we can use" in s[4] and "might need it" in s[5] and "Three steps" in s[6] and "£20" in s[7]
assert "2,140" in s[8] and "second shift" in s[9]
p = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text B"))[1:]
assert len(p) == 9, len(p)
assert "bakery" in p[0] and "Mrs Ibrahim" in p[2] and "tired one" in p[3] and "Blue-badge" in p[5] and "it will need people" in p[6]
assert "waiting longer" in p[8]
# the model answer quotes only Text A, word for word
q = "\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))
bad = [x for x in re.findall(r"‘([^’]*)’", q) if plain(x).lower().strip(" .,;:!?") not in a.lower()]
assert not bad and len(re.findall(r"‘", q)) > 20, bad
print(f"ok (Text A {na}, Text B {nb}, forms {nf}, model answer {n} words)")
