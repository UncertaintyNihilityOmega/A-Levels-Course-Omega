# checks/englang.f.pragmatics.py: transcript shape, quotations and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A")
b = c.text("Text B")
cc = c.text("Text C")
e1 = c.text("Extract 1")
e2 = c.text("Extract 2")

# Text A: 20 numbered lines, no punctuation or apostrophes in the words, every symbol of the printed key used
rows = [r for r in c.block("Text A").splitlines() if re.match(r"\| \d", r)]
assert len(rows) == 20 and [int(r.split("|")[1]) for r in rows] == list(range(1, 21))
words = " ".join(r.split("|")[3] for r in rows)
for sym in ["(.)", "(1)", "(2)", "//", "<u>", "EVERYONE", "°", "↗", "↘", "/wɪv/", "*&lt;", "[*"]:
    assert sym in words, f"key symbol {sym} not used"
assert words.count("//") == 4, "overlap must be marked at both ends for both speakers"
bare = re.sub(r"<[^>]+>|\*&lt;.*?&gt;\*|\[\*.*?\*\]|/wɪv/|//|\(\.\)|\(\d\)|[°↗↘]", " ", words)
assert not re.search(r"[.,;:!?'’]", bare), "punctuation in the transcript"

c.quotes([a, b, cc, e1, e2])

assert "six emails" not in c.src and cc.count("from Sam") == 3 and cc.count("from Meera") == 3
print(f"ok (Text A {len(rows)} lines; advert {c.length(b, 60, 130)} words; emails {c.length(cc, 100, 220)} words)")
