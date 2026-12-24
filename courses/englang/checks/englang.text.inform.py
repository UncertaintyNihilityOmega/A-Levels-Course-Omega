# checks/englang.text.inform.py: text lengths, quotations, model answer length, counts and paragraph references
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
titles = ("News story:", "Investigation:", "Feature:", "Short review:", "Essay opening:", "Blog post:", "Podcast:")
forms = {t: c.text(t) for t in titles}
trio = {t: c.text(t) for t in ("Flood news:", "Flood blog:", "Flood essay:")}
bus = c.text("Bus sentence:")
na, nb = c.length(a, 600, 700), c.length(b, 570, 650)
nf = {t: c.length(x, 100, 180) for t, x in forms.items()}
nt = {t: c.length(x, 55, 85) for t, x in trio.items()}
c.quotes([a, b, bus, *forms.values(), *trio.values()])

answer = c.block("Analyse Text A, focusing")
quoted = "\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))
n = len([w for w in plain(quoted).split() if re.search(r"\w", w)])
assert 650 <= n <= 850 and abs(n - 730) <= 30, f"model answer is {n} words"
assert "about 730 words" in c.src
# the model answer quotes only Text A, word for word
low = a.lower()
bad = [x for x in re.findall(r"‘([^’]*)’", quoted) if plain(x).lower().strip(" .,;:!?") not in low]
assert not bad and len(re.findall(r"‘", quoted)) > 20, bad

# the marks of Question 2 and the counts inside the invented texts
assert 5 + 20 == 25
assert 3 * 6 == 18 and "14 of the 18 collections" in a and "three streets" in a and "For six weeks" in a
assert "more than 400 conkers" in forms["News story:"] and "400 conkers" in c.src

# paragraph references are where the chapter says they are
s = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text A"))[1:]
assert len(s) == 10, len(s)
assert "Tanyard Row" in s[0] and "Achterberg" in s[1] and "14 of the 18" in s[2] and "Furze Hill" in s[3]
assert "contract" in s[4] and "former Rondure driver" in s[5] and "consolidated" in s[6] and "Adebayo-Clarke" in s[7]
assert "None of this proves" in s[8] and "somebody else is" in s[9]
p = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text B"))[1:]
assert len(p) == 8, len(p)
assert "submarine" in p[0] and "no lasers" in p[1] and "rooting for you" in p[3] and "not perfect" in p[4]
assert "slick" in p[5] and "apart from the door" in p[5] and "nobody over sixty" in p[7]
print(f"ok (Text A {na}, Text B {nb}, forms {nf}, three ways {nt}, model answer {n} words)")
