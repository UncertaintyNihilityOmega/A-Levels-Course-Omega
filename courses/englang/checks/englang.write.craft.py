# checks/englang.write.craft.py: the two error paragraphs against explicit error lists, quotations, counts and the time plan
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s1 = c.text("Student paragraph 1")
s2 = c.text("Student paragraph 2")
n1, n2 = c.length(s1, 110, 135), c.length(s2, 110, 135)

# every error, as (what the student wrote, what it should be). Applying ALL of them to the student paragraph must give
# the repaired paragraph exactly: so the count is right and no unlisted error differs between the two.
E1 = [("it's ticket", "its ticket"), ("at six, nobody", "at six, but nobody"), ("They walks", "They walk"),
      ("waiting the last", "waiting for the last"), ("She is there since", "She has been there since"),
      ("seconds, the drivers", "seconds. The drivers"), ("in paper cup", "in a paper cup"),
      ("slow. Which everyone", "slow, which everyone"), ("pigeon's lift", "pigeons lift"), ("doesnt", "doesn't")]
E2 = [("students leaves", "students leave"), ("cook simple meal", "cook a simple meal"), ("This matter more", "This matters more"),
      ("can only heats", "can only heat"), ("the packets, the cheapest", "the packets, and the cheapest"),
      ("should be learn at", "should be learned at"), ("home have", "home has"), ("teached", "taught"),
      ("nine, I was lucky", "nine. I was lucky"), ("would gave", "would give"), ("equipment, a few", "equipment; a few"),
      ("is kind of", "is a kind of")]
assert len(E1) == 10 and len(E2) == 12, "stated error counts"

def quoted_block(title):
    return plain("\n".join(l[1:] for l in c.block(title).splitlines() if l.startswith(">")))

for text, errors, title in ((s1, E1, "Spot the error: find the ten mistakes"), (s2, E2, "Correct the paragraph")):
    fixed = text
    for wrong, right in errors:
        assert fixed.count(wrong) == 1, f"{wrong!r} occurs {fixed.count(wrong)} times"
        fixed = fixed.replace(wrong, right)
    got = quoted_block(title)
    assert fixed == got, "repaired paragraph differs:\n" + fixed + "\n" + got

# the lists printed in the chapter have one row per error, in order, each quoting its error with the right capitals
table = c.block("Spot the error: find the ten mistakes")
rows = re.findall(r"^\| (\d+) \| ‘([^’]*)’ \|", table, flags=re.M)
assert [int(n) for n, _ in rows] == list(range(1, 11)), "10 table rows"
items = re.findall(r"^(\d+)\. ‘([^’]*)’ should be", c.block("Correct the paragraph"), flags=re.M)
assert [int(n) for n, _ in items] == list(range(1, 13)), "12 numbered errors"
for listed, errors, text in ((rows, E1, s1), (items, E2, s2)):
    for (wrong, _), (_, q) in zip(errors, listed):
        assert q in text and (q in wrong or wrong in q), (wrong, q)
assert "exactly **10** errors" in c.src and "exactly **12** errors" in c.src

# twenty sentences to mend, numbered 1 to 20
nums = [int(x) for x in re.findall(r"^Q: \*\*(\d+)\.\*\*", c.src, flags=re.M)]
assert nums == list(range(1, 21)), nums

# the four level paragraphs share their content
levels = [quoted_block(f"Level {n}:") for n in (2, 3, 4, 5)]
lengths = [c.length(t, 95, 145) for t in levels]
for t in levels:
    for thing in ("radio", "ticket", "balloon", "apple", "rain", "door|handle"):
        assert re.search(thing, t, re.I), (thing, t[:40])

# quotations (curly single quotes) are in a student paragraph, capitals included
c.quotes([s1, s2, *levels])
for q in re.findall(r"‘([^’]*)’", c.src):
    assert q in s1 or q in s2, f"capitals or wording differ: {q}"

# cutting example: 31 words become 15; other stated counts
count = lambda t: len([w for w in t.split() if re.search(r"\w", w)])
eg = c.block("Cutting a sentence in half")
q = re.search(r"Improve: \*(.+?)\*", eg).group(1)
a = re.search(r"\*\*Answer\.\*\* \*(.+?)\*", eg).group(1)
assert (count(q), count(a)) == (31, 15), (count(q), count(a))
assert count("It was pouring, so we stayed in.") == 7
long = re.search(r"one sentence: \*(After the guests.+?)\*", c.src).group(1)
assert count(long) >= 40, count(long)

# time and marks
assert 3 + 8 + 42 + 7 == 60 and round(750 / 42) == 18 and 15 + 10 == 25 and 25 + 25 == 50
assert 3 + 2 + 2 == 7 and 750 / (10 * 30) == 2.5
print(f"ok (student paragraphs {n1} and {n2} words; level paragraphs {lengths}; long sentence {count(long)})")
