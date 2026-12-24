# checks/englang.f.discourse.py: text lengths, the shuffled order, quotations and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A")   # recipe
b = c.text("Text B")   # voice message
t = c.text("Text C")   # shuffled paragraphs
ex = [c.text(f"Extract {n}") for n in (1, 2, 3)]

na = c.length(a, 130, 170)      # package: a 150-word recipe
rows = [r for r in c.block("Text B").splitlines() if re.match(r"\| \d", r)]
assert len(rows) == 9
words = " ".join(r.split("|")[3] for r in rows)
bare = re.sub(r"<[^>]+>|\[\*.*?\*\]|\(\.\)|[↗↘]", " ", words)
assert not re.search(r"[.,;:!?'’]", bare), "punctuation in the voice message transcript"
assert not re.search(r"[A-Z]", bare), "capitals in the transcript"

# the five paragraphs are printed shuffled; S P T Q R is the order the answer gives
body = c.block("Text C")
assert re.findall(r"^\*\*([PQRST])\*\*", body, flags=re.M) == list("PQRST")
assert "**S, P, T, Q, R.**" in c.src

# leaflet wording quoted from the figure (not a :::text block)
figure = {"SWAP DAY", "Bring what you've outgrown.", "No money needed", "Northgate"}
c.quotes([a, b, t, *ex], allow=figure)
assert all(x in c.src for x in [">SWAP DAY<", ">Bring what you've outgrown.<", ">No money needed<", "Northgate Hall"])

print(f"ok (recipe {na} words, voice message {c.length(b, 100, 220)} words, shuffled text {c.length(t, 150, 260)} words)")
