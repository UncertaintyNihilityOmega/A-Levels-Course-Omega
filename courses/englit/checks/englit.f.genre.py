# checks/englit.f.genre.py: quotations, places, the printed passage and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for t in ("winter", "tempest", "rover", "drama", "stories-pd", "shrew", "henry4"):
    c.source(t)
c.lines = {}
W = {r.split("\t")[0]: r.split("\t")[2] for r in c.raw("winter").splitlines() if r.count("\t") == 2}


def at(key, text):
    s, x = key.rsplit(".", 1)
    got = " ".join(words(W[key] + " " + W.get(f"{s}.{int(x)+1}", "")))
    assert " ".join(words(text)) in got, (key, text, W[key])


for k, q in [("3.2.133", "There is no truth at all i' the oracle"), ("3.2.146", "I have too much believed mine own suspicion"),
             ("3.3.112", "thou mettest with things dying, I with things new-born"), ("4.1.4", "Impute it not a crime"),
             ("4.1.9", "plant and o'erwhelm custom"), ("4.1.2", "makes and unfolds error"), ("5.4.113", "The better part of valour is discretion"), ("4.4.116", "take / The winds of March with beauty")]:
    if k not in ("5.4.113", "4.4.116"): at(k, q)

# the printed speech of Time: every word, in order
body = re.sub(r"\(from[^)]*\)|<b>\d+</b>", " ", c.block("For the last question"))
got = words(body.replace("**TIME**", " ").replace("*", ""))
want = words(" ".join(W[f"4.1.{i}"] for i in range(1, 30)))
assert got == want, (len(got), len(want))
c.blocks.append(c.block("For the last question")); c.hay.append(" ".join(got))
rows = [l for l in c.block("For the last question").splitlines() if l.startswith("**TIME**") or l.endswith("  ") or l.startswith("He wishes")]
assert len(rows) == 32, len(rows)
for i, l in enumerate(rows, 1):
    m = re.search(r"<b>(\d+)</b>", l)
    assert (i % 5 == 0) == bool(m) and (not m or int(m[1]) == i), (i, l)
assert "sixteen" in c.src.lower()

n = c.quotes()
assert c.src.count("\n:::def ") == 16, c.src.count("\n:::def ")
c.done(f"{n} quotations, Time speech {len(rows)} lines")
H = {r.split("\t")[0]: r.split("\t")[2] for r in c.raw("henry4").splitlines() if r.count("\t") == 2}
assert "better part of valour" in H["5.4.113"] and "is discretion" in H["5.4.114"]
assert "winds of march with beauty" in " ".join(words(W["4.4.117"])) and "take" in words(W["4.4.116"])
