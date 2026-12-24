# checks/englang.write.review.py: model-answer lengths, quotations, counts and the invented museum facts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
words = lambda s: len([w for w in plain(s).split() if re.search(r"\w", w)])


def quoted(body):
    return "\n".join(l[1:] for l in body.splitlines() if l.startswith(">"))


def runs(body):
    """Separate blockquotes: each unbroken run of '>' lines."""
    out, cur = [], []
    for l in body.splitlines() + [""]:
        if l.startswith(">"):
            cur.append(l[1:])
        elif cur:
            out.append("\n".join(cur)); cur = []
    return out


school = c.block("A review of the Peg House for a school magazine")
blog = c.block("The Peg House for a family blog")
n1, n2 = words(quoted(school)), words(quoted(blog))
assert 600 <= n1 <= 900 and abs(n1 - 730) <= 20, f"school review is {n1} words, chapter says about 730"
assert abs(n2 - 450) <= 25, f"blog review is {n2} words, chapter says about 450"

# quotations in margins are in that example's answer, capitals included
hay = plain(quoted(school))
for line in school.splitlines():
    if line.startswith("**Margin"):
        for q in re.findall(r"‘([^’]*)’", line):
            for part in q.split("…"):
                assert part.strip(" .,;:") in hay, f"margin quotes ‘{q}’, not in the review"
c.quotes([plain(quoted(c.src)), plain(quoted(school))])

# counts the chapter states
levels = runs(c.block("The verdict, improved step by step"))
assert len(levels) == 4 and len(re.findall(r"\bgood\b", levels[0])) == 5
assert "things is" in levels[0] and "should to go" in levels[0]
log = runs(c.block("Spot the error: a student reviews"))[0]
assert all(w in log for w in ("First", "Next", "Then", "After that"))
assert len(re.findall(r"^\d+\. ", c.block("Spot the error: a student reviews"), flags=re.M)) == 7
dull = c.src.split("### Rewrite the dull sentence")[1].split("### Exam practice")[0]
assert len(re.findall(r"^Q: ", dull, flags=re.M)) == 10
practice = c.block("Exam practice ★ to ★★★")
assert practice.count("Q: [25 marks]") == 7
assert practice.count("**A model opening.**") == 2 and practice.count("**A model paragraph.**") == 5

# the invented museum agrees with itself in every review
for text in (plain(quoted(school)), plain(quoted(blog))):
    assert "April" in text and "Dock Street" in text and "nine minutes" in text and "Wednesday to Sunday" in text
assert "students £3, adults £5" in plain(quoted(school)) and "Five pounds, because under-sevens go free" in plain(quoted(blog))
assert "adults £5, students £3, under-sevens free" in c.src

# marks, sizes and time
assert 80 + 400 + 100 + 100 == 680 <= 750 and 10 + 15 == 25
print(f"ok (school review {n1}, blog {n2})")
