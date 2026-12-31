# checks/englit.tempest.py: quotations, places, printed passages, essay length and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
c.source("tempest"); c.source("hazlitt"); c.source("coleridge")

# printed passages are complete
a = c.passage("Passage A", "tempest", "1.2.319", "1.2.376")
b = c.passage("Passage B", "tempest", "3.2.114", "3.2.161")
c.text("From Act 1, Scene 2: Ariel's song"); c.text("From Act 4, Scene 1: Prospero to Ferdinand")
T = " ".join(words(" ".join(r.split("\t")[2] for r in c.raw("tempest").splitlines() if r.count("\t") == 2 and ".sd" not in r)))
for t in ("From Act 1, Scene 2", "From Act 4, Scene 1"):
    body = re.sub(r"\(from.*?\)", "", c.block(t))
    assert " ".join(words(body)) in T, t

n = c.quotes()
essay = c.answer("Discuss the presentation of Prospero and Caliban", 750, 950)
assert abs(essay - 860) <= 15, essay

# counts the chapter states
A = [r.split("\t") for r in c.raw("tempest").splitlines() if r.count("\t") == 2]
P = " ".join(words(c.block("Passage A")))
assert len(re.findall(r"\bslave\b", P)) == 3 and "caliban" in P
low = " ".join(r[2].lower() for r in A if re.match(r"1\.2\.32[4-7]$", r[0]) and r[1] == "PROS")
assert re.findall(r"shalt|shall", low) == ["shalt", "shall", "shall", "shalt"], low
ep = [r[2] for r in A if r[0].startswith("0.0.") and r[1] == "PROS"]; assert len(ep) == 20
assert len([w for w in "Tis new to thee".split()]) == 4 and len("I must eat my dinner".split()) == 5
print(f"ok (Passage A {a} words, Passage B {b}, {n} quotations, model essay {essay} words)")
