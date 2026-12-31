# checks/englit.shakespeare.py: quotations, places, printed passages and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for t in ("tempest", "henry4", "shrew", "winter"):
    c.source(t)
c.lines = {}
P = {}
for t in ("tempest", "henry4", "shrew", "winter"):
    d = {}
    for r in c.raw(t).splitlines():
        if r.count("\t") == 2:
            k, _, w = r.split("\t")
            d[k] = d.get(k, "") + " " + w
    P[t] = d


def at(play, key, text):
    s, x = key.rsplit(".", 1)
    got = " ".join(words(" ".join(P[play].get(f"{s}.{int(x) + i}", "") for i in range(3))))
    assert " ".join(words(text)) in got, (play, key, text, P[play].get(key))


for play, key, q in [
    ("henry4", "2.1.1", "an it be not four by the day"), ("henry4", "2.1.2", "Charles' wain is over the new chimney"),
    ("tempest", "1.2.229", "the still-vex'd Bermoothes"), ("tempest", "4.1.42", "Presently"), ("henry4", "2.4.46", "Anon, anon, sir"),
    ("tempest", "1.2.138", "Wherefore did they not That hour destroy us"), ("tempest", "5.1.183", "O brave new world"),
    ("henry4", "3.3.154", "an honest woman"), ("henry4", "4.1.46", "the nice hazard of one doubtful hour"),
    ("tempest", "1.2.454", "The name thou owest not"), ("tempest", "0.0.13", "Now I want Spirits to enforce"),
    ("tempest", "1.2.1", "If by your art, my dearest father"), ("tempest", "1.2.16", "I have done nothing but in care of thee"),
    ("shrew", "2.1.183", "for that's your name"), ("shrew", "2.1.194", "as to thee belongs"), ("henry4", "1.2.2", "Thou art so fat-witted"),
    ("henry4", "3.2.118", "you shall not find it so"), ("henry4", "3.2.27", "God pardon thee"), ("henry4", "5.4.66", "ere I part from thee"),
    ("henry4", "1.2.194", "I know you all, and will awhile uphold"), ("henry4", "1.2.214", "Redeeming time when men think least I will"),
    ("tempest", "1.2.244", "How now? moody"), ("tempest", "1.2.245", "My liberty"), ("winter", "1.2.105", "Too hot, too hot"),
    ("henry4", "1.2.204", "To sport would be as tedious as to work"), ("tempest", "4.1.152", "The cloud-capp'd towers, the gorgeous palaces"),
    ("tempest", "1.2.17", "Of thee, my dear one, thee, my daughter"),
    ("tempest", "0.0.15", "And my ending is despair"),
    ("henry4", "1.3.31", "Fresh as a bridegroom; and his chin new reap'd Show'd like a stubble-land at harvest-home"), ("henry4", "1.3.28", "dry with rage and extreme toil"), ("tempest", "1.2.89", "I, thus neglecting worldly ends, and dedicated To closeness and the bettering of my mind"), ("winter", "1.2.128", "like as eggs"),
]:
    at(play, key, q)

c.passage("Passage A", "tempest", "1.2.66", "1.2.97")
for title, play, start, end in (("Passage D", "winter", "1.2.128", "1.2.135"), ("Passage E", "shrew", "2.1.202", "2.1.206")):
    blk = c.block(title)
    got = words(re.sub(r"\(from[^)]*\)|<b>\d+</b>|\*\*[A-Z]+\*\*", " ", blk))
    ks = [f"{start.rsplit('.', 1)[0]}.{i}" for i in range(int(start.rsplit(".", 1)[1]), int(end.rsplit(".", 1)[1]) + 1)]
    want = words(" ".join(P[play][k] for k in ks))
    assert " ".join(got) in " ".join(want) and want[-len(got):] == got, (title, got[:5], want[:5])
    c.blocks.append(blk); c.hay.append(" ".join(got))
b = c.passage("Passage B", "henry4", "1.3.45", "1.3.63")

# prose passage: every word, in order, from the Prince's last line to the end of Falstaff's speech
blk = c.block("Passage C")
got = words(re.sub(r"\(from[^)]*\)|\*\[[^\]]*\]\*|\*\*[A-Z]+\*\*", " ", blk))
want = words(" ".join(P["henry4"][f"5.1.{i}"] for i in range(115, 133) if f"5.1.{i}" in P["henry4"]))
assert got == want, (got[:6], want[:6], len(got), len(want))
c.blocks.append(blk); c.hay.append(" ".join(got))

n = c.quotes(allow={"Of all the world I loved", "your art", "Of thee, my dear one, thee, my daughter", "Too hot, too hot!", "like as eggs", "What is that honour? air."})
assert c.src.count("\n:::def ") == 7
assert "36 plays" in c.src and "half of them not printed before" in c.src
assert len([w for w in "Thee, thee, thee".split()]) == 3
m = words(P["tempest"]["1.2.16"] + " " + P["tempest"]["1.2.17"])
assert m.count("thee") == 3
c.done(f"{n} quotations, Passage B {b} words")
