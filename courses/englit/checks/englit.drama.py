# checks/englit.drama.py: quotations, places, printed passages, essay length and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for t in ("tempest", "henry4", "winter", "drama"):
    c.source(t)
# act.scene.line keys clash between plays, so keep each play's lines apart and check places per play
plays = {}
for t in ("tempest", "henry4", "winter"):
    d = {}
    for r in c.raw(t).splitlines():
        if r.count("\t") == 2:
            k, _, w = r.split("\t")
            d[k] = d.get(k, "") + " " + w
    plays[t] = d
c.lines = {}


def has(play, a, b, text):
    d = plays[play]
    s, x = a.rsplit(".", 1)
    got = " ".join(words(" ".join(d.get(f"{s}.{i}", "") for i in range(int(x), int(b.rsplit(".", 1)[1]) + 2))))
    assert " ".join(words(text)) in got, (play, a, text)


for play, a, b, q in [
    ("tempest", "1.2.25", "1.2.25", "Lie there, my art"), ("winter", "1.2.120", "1.2.120", "hast smutch'd thy nose?"),
    ("henry4", "1.2.211", "1.2.211", "My reformation, glittering o'er my fault"), ("winter", "1.2.105", "1.2.105", "Too hot, too hot!"),
    ("winter", "3.2.133", "3.2.133", "There is no truth at all i' the oracle"), ("winter", "3.2.141", "3.2.141", "Apollo's angry"),
    ("tempest", "3.1.20", "3.1.21", "Is hard at study"), ("tempest", "3.1.20", "3.1.21", "safe for these three hours"),
]:
    has(play, a, b, q)

a = c.passage("Passage A", "drama", "Earnest: the tea scene") if False else None


def drama(title, block, start=None):
    sec = words(c.section("drama", title))
    body = re.sub(r"\(from[^)]*\)", "", c.block(block))
    c.blocks.append(c.block(block))
    got = words(body.replace("**", "").replace("*", ""))
    c.hay.append(" ".join(got))
    n = len(got)
    assert " ".join(got) in " ".join(sec), block
    return n


n_a = drama("Earnest: the tea scene", "Passage A")
n_r = drama("Riders to the Sea: the opening", "For the last question")
drama("Riders to the Sea: the opening", "From Riders to the Sea")
drama("A Doll's House: the last moments", "From A Doll's House")
assert n_a == len(words(c.section("drama", "Earnest: the tea scene")))
assert n_r == len(words(c.section("drama", "Riders to the Sea: the opening")))

b = c.passage("Passage B", "tempest", "3.1.48", "3.1.96")
c.passage("From Act 1, Scene 2: Hal alone", "henry4", "1.2.194", "1.2.202")
c.passage("From Act 1, Scene 2: Leontes aside", "winter", "1.2.108", "1.2.113")

# widget lines are word for word
js = (c.root / "widgets" / "lit-stage.js").read_text(encoding="utf-8")
beats = re.findall(r'line: "([^"]*)", at: "([\d.]+)"', js)
assert 6 <= len(beats) <= 8, len(beats)
for line, at in beats:
    s, x = at.rsplit(".", 1)
    got = " ".join(words(" ".join(plays["tempest"].get(f"{s}.{i}", "") for i in range(int(x), int(x) + 3))))
    for part in line.split(" / "):
        assert " ".join(words(part)) in got, (at, part)

n = c.quotes(allow={"at a distance, unseen", "I would, not so!"})
essay = c.answer("How might an audience respond as the scene unfolds? (Passage B", 750, 950)
# scene counts in the figure: nineteen scenes of Henry IV Part 1
sc = {k.rsplit(".", 1)[0] for k in plays["henry4"] if k[0] in "12345" and not k.endswith("sd")}
assert len(sc) == 19, sorted(sc)
assert "four lumps" in c.src and "nineteen scenes" in c.src
c.done(f"Passage B {b} words, {n} quotations, model essay {essay} words")
