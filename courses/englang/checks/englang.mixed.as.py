# checks/englang.mixed.as.py: text and model lengths, quotations, marks and timings in the AS mixed practice
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s = c.src
a, b, cc = c.text("Text A"), c.text("Text B"), c.text("Text C")
na, nb, nc = c.length(a, 550, 750), c.length(b, 250, 350), c.length(cc, 250, 350)

count = lambda t: len([w for w in plain(t).split() if re.search(r"\w", w)])
quote = lambda block: "\n".join(l[1:] for l in block.splitlines() if l.startswith(">"))

# the 26 questions (warm-up apart), in their four groups
groups = {g: c.block(g) for g in ("Quick skills", "Paper 1 skills", "Paper 2 skills", "Mark it")}
qs = {g: re.split(r"^Q: ", body, flags=re.M)[1:] for g, body in groups.items()}
assert [len(v) for v in qs.values()] == [10, 6, 6, 4], [len(v) for v in qs.values()]
assert sum(map(len, qs.values())) == 26
for g, v in qs.items():
    for q in v:
        assert re.match(r"\[\d+ marks[^\]]*\] \(#englang\.[a-z.]+\)", q), q[:60]
marks = {g: [int(re.match(r"\[(\d+)", q).group(1)) for q in v] for g, v in qs.items()}
assert sum(marks["Quick skills"]) == 20 and sum(marks["Mark it"]) == 12
assert marks["Paper 1 skills"] == [5, 10, 5, 5, 5, 25]
assert marks["Paper 2 skills"] == [6, 15, 10, 15, 10, 25]

# the self-marking table repeats those marks
tab = s.split("| Task | Marks | Mine | Revise |")[1].split("\n\n")[0]
col = [int(r.split("|")[2]) for r in tab.splitlines()[2:] if r.startswith("|")]
assert col == [20, 5, 10, 5, 5, 5, 25, 6, 15, 10, 15, 10, 25, 12], col

# model answers
p1, p2 = qs["Paper 1 skills"], qs["Paper 2 skills"]
speech, q2 = quote(p1[1]), quote(p1[5])
story, comm1, letter, comm2, barber = (quote(p2[i]) for i in (1, 2, 3, 4, 5))


def stated(answer_block, model, lo, hi, tol=10):
    n = count(model)
    assert lo <= n <= hi, f"model is {n} words, wanted {lo} to {hi}: {plain(model)[:50]}"
    m = re.search(r"(?:It is|about) (?:about )?(\d{3}) words", answer_block)
    assert m and abs(n - int(m.group(1))) <= tol, f"model is {n} words, states {m.group(1) if m else 'nothing'}: {plain(model)[:50]}"
    return n


lens = [stated(p1[1], speech, 150, 200, 3), stated(p1[5], q2, 650, 850, 20),
        stated(p2[1], story, 300, 400, 5), stated(p2[2], comm1, 250, 350, 15),
        stated(p2[3], letter, 280, 400, 10), stated(p2[4], comm2, 250, 350, 15),
        stated(p2[5], barber, 600, 900, 25)]
for i in (0, 2, 4):
    n = count(quote(p1[i]))
    assert 70 <= n <= 170, f"paragraph model {i} is {n} words"

# every quotation is in a text or in the model answer it discusses
allow = {"wearing most of the road"}
hay = [a, b, cc, plain(speech), plain(story), plain(letter)]
c.quotes(hay, allow=allow)


def only_from(block, *sources):
    for q in re.findall(r"‘([^’]+?)’(?![a-z])", block):
        q = q.rstrip(".,;:?!…")
        assert any(q.lower() in x.lower() for x in sources), f"‘{q}’ is not in its source"


only_from(p1[0], cc); only_from(p1[2], cc); only_from(p1[5], a)
only_from(comm1, plain(story)); only_from(comm2, plain(letter))
only_from(p1[4], b, plain(speech))
m = qs["Mark it"]
only_from(m[0], plain(story)); only_from(m[1], a); only_from(m[3], b, plain(speech))

# a Level 5 directed response lifts no run of five words from its source
def runs(t, k=5):
    w = re.findall(r"[a-z']+", t.lower())
    return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}
assert not runs(b) & runs(plain(speech)), runs(b) & runs(plain(speech))

# facts inside Text A agree with each other
assert 2011 - 1958 == 53 and "fifty-three years" in a and 1958 - 1931 == 27 and "twenty-seven" in a
assert 2019 - 1931 in (87, 88) and "eighty-seven" in a and 1987 - 1961 == 26
assert 9 + 2 == 11 and "eleven missing days" in a and 1968 - 1958 == 10
# Text B and Text C
assert "sixteen" in b and "under nineteen" in b and "Under-18s" in b
import datetime
assert (datetime.date(2025, 11, 28) - datetime.date(2025, 9, 26)).days == 63 == 9 * 7 and "nine weeks" in cc
assert datetime.date(2025, 11, 28).weekday() == datetime.date(2025, 12, 5).weekday() == 4

# exam times: Paper 1 questions and Paper 2 hours
assert 12 + 22 + 30 + 3 == 67 and 10 + 7 + 45 + 6 == 68 and 7 + 25 == 32 and 32 + 23 + 5 == 60
print(f"ok (texts {na}, {nb}, {nc}; models {lens}; 26 questions)")
