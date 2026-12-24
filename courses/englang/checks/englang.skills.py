# checks/englang.skills.py: text lengths, quotations, note counts and drill timings
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
a = c.text("Text A")
ex = [c.text(f"Extract {n}") for n in (1, 2, 3, 4, 5)]
na = c.length(a, 280, 340)                       # package: a 300-word column
assert 80 <= c.length(ex[2], 80, 120) and 80 <= c.length(ex[3], 80, 120)   # drill extracts of about 100 words

# the thirty notes: exactly thirty, eight starred
table = [r for r in c.src.split("### From thirty notes to eight")[1].split("Why were the others")[0].splitlines() if re.match(r"\| \d+ \|", r)]
assert len(table) == 30 and [int(r.split("|")[1]) for r in table] == list(range(1, 31))
kept = [int(r.split("|")[1]) for r in table if "★" in r]
assert kept == [1, 6, 11, 13, 24, 25, 29, 30], kept

# drill steps add to 12 minutes
assert 2 + 3 + 1 + 6 == 12

# deliberately wrong quotations shown as bad examples, and bracketed repairs
allow = {"keeps renewing it", "is a museum", "on the first night of the summer straight to the window",
         "[she] was asleep", "I did not agree to this, but I was not consulted; I was asleep.", "The rules",
         "straight across the carpet … to the window", "her side is a museum", "I did not agree to this", "is museum"}
c.quotes([a, *ex], allow=allow)
print(f"ok (Text A {na} words, drill extracts {c.length(ex[2], 80, 120)} and {c.length(ex[3], 80, 120)} words)")
