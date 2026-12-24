# checks/englang.compare.py: the shared source and email are identical to those in englang.directed,
# text lengths, model-answer lengths, quotations, marks, and the lang-markit set compare1
import sys, pathlib, re, json, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
A_TITLE = "Text A: a feature article about night-shift"
a = c.text(A_TITLE)
email = c.text("My email: the Level 5 answer")
diary = c.text("My diary entry")
leaflet = c.text("My leaflet section")
notice = c.text("Text B: a notice")
blog = c.text("My blog post")
d = c.text("Text C: an advertisement")
e = c.text("Text D: from the blog")

# Text A is printed identically in both chapters (the raw block, not only the words)
directed = Chapter(__file__.replace("englang.compare.py", "englang.directed.py"))
assert directed.block(A_TITLE) == c.block(A_TITLE), "Text A differs between the two chapters"
# the email is the Level 5 answer of englang.directed, word for word
level5 = "\n".join(l[1:] for l in directed.block("Answer at Level 5").splitlines() if l.startswith(">"))
assert plain(level5) == email, "My email differs from the Level 5 answer:\n" + plain(level5) + "\n" + email

na = c.length(a, 550, 750)
ne = c.length(email, 150, 200)
others = {"diary": c.length(diary, 150, 200), "leaflet": c.length(leaflet, 100, 200),
          "notice": c.length(notice, 120, 200), "blog": c.length(blog, 150, 200),
          "D": c.length(d, 180, 220), "E": c.length(e, 180, 220)}

# the full model answer: 500-600 words, and about 570 as the text says
n = c.answer("Compare your email with the feature article", 500, 600)
assert abs(n - 570) <= 15, f"model answer is {n} words, chapter says about 570"

# the complete short answer on the diary: 400-450 words, one margin line per paragraph
DIARY_TASK = "Compare Amina's diary with the feature article"
n2 = c.answer(DIARY_TASK, 400, 450)
blk = c.block(DIARY_TASK)
paras = [l for l in blk.splitlines() if l.startswith(">")]
assert len(paras) == 6 and len(re.findall(r"^\*\*Margin ·", blk, re.M)) == 6, "overview, four paragraphs, close, a margin each"
assert "AO1 5/5" in blk and "AO3 10/10" in blk

# marks and timing: AO1 5 + AO3 10 = 15; (a) 10 + (b) 15 = 25; 12 + 22 + 30 + 3 = 67; 5 + 22 + 3 = 30
assert 5 + 10 == 15 and 10 + 15 == 25 and 12 + 22 + 30 + 3 == 67 and 5 + 22 + 3 == 30

# facts used in the comparisons
for s in ["twenty to three", "five o'clock", "eighty minutes", "three degrees"]:
    assert s in a, s
assert "please" not in email.lower(), "the spot-the-error block says please is not in the email"
assert len(re.findall(r"^\*\*\d\*\*", c.block("Text A: a feature article about night-shift"), re.M)) == 9

# every quotation is in one of the texts
TEXTS = [a, email, diary, leaflet, notice, blog, d, e]
c.quotes(TEXTS)

# the widget set compare1
js = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.LangMarkit.compare1))"
data = json.loads(subprocess.run(["node", "-e", js, str(ROOT / "widgets" / "lang-markit-compare1.js")],
                                 capture_output=True, text=True, encoding="utf-8", check=True).stdout)
hay = " ".join(t.lower() for t in [a, email])
assert sorted(p["level"] for p in data["paras"]) == [2, 3, 4, 5], "set needs one paragraph each at levels 2 to 5"
assert [p["level"] for p in data["paras"]] != sorted(p["level"] for p in data["paras"]), "order must be mixed"
assert "15" in data["ao"] and "AO1 5" in data["ao"] and "AO3 10" in data["ao"]
lengths = []
for i, p in enumerate(data["paras"], 1):
    tags = re.findall(r"\[\[(\d)\|([^\]]+)\]\]", p["text"])
    assert [t[0] for t in tags] == ["1", "2"], f"paragraph {i}: tags {tags}"
    shown = re.sub(r"\[\[\d\|([^\]]+)\]\]", r"\1", p["text"])
    w = len([x for x in shown.split() if re.search(r"\w", x)])
    assert 70 <= w <= 140, f"widget paragraph {i} is {w} words"
    lengths.append(w)
    assert len(p["reasons"]) == 2, f"paragraph {i}: two reasons"
    assert len(p["lifts"]) == 3 and sum(1 for x in p["lifts"] if x[1]) == 1, f"paragraph {i}: one best lift"
    near = p["near"]
    if p["level"] > 1: assert near.get("low"), f"paragraph {i}: near.low"
    if p["level"] < 5: assert near.get("high"), f"paragraph {i}: near.high"
    said = " ".join([shown] + p["reasons"] + [x[0] + " " + x[2] for x in p["lifts"]] + list(near.values()))
    for q in re.findall(r"‘([^’]*)’", said):
        for part in re.split(r"\s*…\s*", q.lower()):
            part = part.strip(" .,;:!?")
            assert not part or part in hay, f"widget paragraph {i}: quotation not in Text A or the email: {q}"
print(f"ok (Text A {na}, email {ne}, others {others}, model answer {n}, short answer {n2}, widget paragraphs {lengths})")
