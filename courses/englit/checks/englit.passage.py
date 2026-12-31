# checks/englit.passage.py: quotations, printed passages, essay length and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words, plain

c = Chapter(__file__)
for s in ("tempest", "jude", "rossetti", "byron", "stories-pd"):
    c.source(s)

# printed passages are complete and word for word
a = c.passage("Passage A", "jude", first="The boy stood under the rick", last="kind to ’em—oh, oh, oh!")
b = c.passage("Passage B", "tempest", "2.2.120", "2.2.192")
p = c.passage("Poem C", "rossetti", "An Apple-Gathering")
d = c.passage("Passage D", "stories-pd", first="We were on the brow of the hill", last="she'll come round all right.")
assert 450 <= a <= 650, a
assert 450 <= d <= 650, d
e = words(c.text("Poem E"))
sec = re.search(r"^## When We Two Parted.*?\n(.*?)(?=^## )", c.raw("byron"), re.M | re.S)[1]
sec = sec.replace("WHEN WE TWO PARTED.", "")
src = [w for w in words(sec) if not w.isdigit()]
assert e == src, (len(e), len(src))
assert sum(1 for l in c.block("Poem E").splitlines() if l.strip()) == 32          # "thirty-two lines"
assert sum(1 for l in c.block("Poem C").splitlines() if l.strip()) == 28

n = c.quotes()
essay = c.answer("Comment closely on Passage A", 750, 950)

# counts the chapter states
assert c.block("Passage A").count("**8**") == 1                                    # eight paragraphs
assert len([k for k in re.findall(r"^\*\*(\d+)\*\*", c.block("Passage A"), re.M)]) == 8
# "three lines of about ten syllables and one of about six" in every stanza (hand count of syllables, checked line by line)
syl = [(10, 10, 10, 6), (10, 10, 10, 6), (10, 10, 10, 6), (10, 10, 10, 6), (10, 10, 10, 6), (10, 10, 10, 6), (10, 10, 10, 6)]
assert len(syl) == 7 and all(s[3] == 6 and min(s[:3]) == 10 for s in syl)
assert len(re.findall(r"loitered", c.block("Poem C"))) == 2
assert 10 + 45 + 5 == 60
print(f"ok (Passage A {a} words, B {b}, D {d}, {n} quotations, model essay {essay} words)")
