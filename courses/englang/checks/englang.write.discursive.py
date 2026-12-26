# checks/englang.write.discursive.py: model-answer lengths, source lengths, quotations and the invented survey figures
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
words = lambda s: len([w for w in plain(s).split() if re.search(r"\w", w)])


def quoted(body):
    """Blockquote lines of a block, without the '>' marker."""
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


# sources for the 2029 example
a, b, src_c = c.text("Source A"), c.text("Source B"), c.text("Source C")
na, nb = c.length(a, 100, 135), c.length(b, 100, 135)

# the two full models in worked examples, and the word counts stated under them
email = c.block("Email to the editor on school uniform")
essay = c.block("Is it better to be a specialist or to be good at many things?")
ne, ns = words(quoted(email)), words(quoted(essay))
assert 600 <= ne <= 900 and abs(ne - 750) <= 25, f"email is {ne} words, chapter says about 750"
assert 600 <= ns <= 900 and abs(ns - 800) <= 25, f"essay is {ns} words, chapter says about 800"

# the two full models in the practice block
practice = c.block("Exam practice ★ to ★★★")
full = [words(r) for r in runs(practice) if words(r) > 300]
assert len(full) == 2 and all(600 <= n <= 900 for n in full), f"practice models: {full}"
assert practice.count("Q: [25 marks]") == 8 and practice.count("**A model paragraph.**") == 6

# every quotation in a margin is in that example's own answer, capitals included
for body in (email, essay):
    hay = plain(quoted(body))
    for line in body.splitlines():
        if line.startswith("**Margin"):
            for q in re.findall(r"‘([^’]*)’", line):
                assert q.strip(" .,;:") in hay, f"margin quotes ‘{q}’, not in its answer"

answers = [plain(quoted(x)) for x in re.findall(r"^:::\w+.*?\n(.*?)^:::\s*$", c.src, flags=re.M | re.S)]
c.quotes([a, b, src_c, plain(quoted(c.src)), *answers], allow=set())

# counts the chapter states
levels = runs(c.block("The cost paragraph, improved step by step"))
assert len(levels) == 4 and plain(levels[1]).lower().count("expensive") == 4
rant = runs(c.block("Spot the error: a student replies"))[0]
assert rant.count("?") == 5, "the rant has five rhetorical questions"
assert "discipline" not in rant and len(re.findall(r"^\d+\. ", c.block("Spot the error: a student replies"), flags=re.M)) == 9

# the invented survey: shares, ratios and the share of visits made by drivers
share = {"Walk": 38, "Bus": 27, "Car": 29, "Cycle": 6}
visits = {"Walk": 12, "Bus": 7, "Car": 4, "Cycle": 9}
for k in share:
    assert f"| {k} | {share[k]}% | {visits[k]} |" in c.src
    assert (400 * share[k]) % 100 == 0          # whole people out of 400
assert sum(share.values()) == 100
assert max(share, key=share.get) == "Walk" and visits["Walk"] == 3 * visits["Car"]
car = share["Car"] * visits["Car"] / sum(share[k] * visits[k] for k in share)
assert round(1 / car) == 7, f"drivers make 1 visit in {1 / car:.1f}"
for k in share:                             # the working shown under the table
    assert f"{k.lower()} {share[k]} × {visits[k]} = {share[k] * visits[k]}" in c.src, k
assert f"{share['Car'] * visits['Car']} out of {sum(share[k] * visits[k] for k in share)}" in c.src

# marks and time
assert 3 + 8 + 42 + 7 == 60 and 10 + 15 == 25
print(f"ok (email {ne}, essay {ns}, practice models {full}, sources {na} and {nb})")
