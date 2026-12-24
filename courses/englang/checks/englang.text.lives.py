# checks/englang.text.lives.py: text lengths, quotations, model answer length, dates, sums and paragraph references
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a, b = c.text("Text A"), c.text("Text B")
forms = {t: c.text(t) for t in ("Diary:", "Letter:", "Biography:", "Autobiography:", "Travel:", "Narrative:", "Description:")}
old = {t: c.text(t) for t in ("Pepys:", "Kingsley:")}          # genuine extracts, checked at Project Gutenberg
two = c.text("Two openings:")
na, nb = c.length(a, 600, 720), c.length(b, 600, 720)
nf = {t: c.length(x, 100, 180) for t, x in forms.items()}
no = {t: c.length(x, 100, 200) for t, x in old.items()}
# one phrase from the same chapter of Kingsley, outside the printed extract (eBook 5891)
c.quotes([a, b, two, *forms.values(), *old.values()], allow={"a fine sporting tribe"})

answer = c.block("Analyse Text A, focusing")
quoted = "\n".join(l[1:] for l in answer.splitlines() if l.startswith(">"))
n = len([w for w in plain(quoted).split() if re.search(r"\w", w)])
assert 700 <= n <= 850 and abs(n - 750) <= 30, f"model answer is {n} words"
assert "about 750 words" in c.src
low = a.lower()
bad = [x for x in re.findall(r"‘([^’]*)’", quoted) if plain(x).lower().strip(" .,;:!?") not in low]
assert not bad and len(re.findall(r"‘", quoted)) > 20, bad

# ages and marks
assert 50 - 5 == 45 and "I was fifty years old" in a and "I was five." in a and "forty-five years" in a
assert 5 + 20 == 25
# dates: Pepys (1633–1703, diary 1660–1669), Kingsley (1862–1900, book 1897), Ruskin 1856
assert 1633 < 1660 <= 1666 <= 1669 < 1703 and 1862 < 1897 < 1900
assert "4 September 1666" in c.src and "(1633–1703)" in c.src and "(1862–1900)" in c.src and "in 1856" in c.src

# paragraph references are where the chapter says they are
s = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text A"))[1:]
assert len(s) == 9, len(s)
assert "hat" in s[1] and "rotated them" in s[2] and "river steps" in s[3] and "Kofi" in s[4]
assert "Lie back" in s[6] and "stopping twice" in s[7] and "lean back" in s[8]
p = re.split(r"(?m)^\*\*\d+\*\* ", c.block("Text B"))[1:]
assert len(p) == 22, len(p)
assert "mirror on three sides" in p[7] and "quarter past eleven" in p[8] and "my certificates" in p[16]
assert "exactly one had his own name" in p[18] and "WELCOME HOME TEO" in p[20] and "never seen her" in p[21]
print(f"ok (Text A {na}, Text B {nb}, forms {nf}, old {no}, model answer {n} words)")
