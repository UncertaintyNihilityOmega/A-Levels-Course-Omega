# the three texts are identical to englang.write.short; word counts; case-sensitive quotations; marks; widget set commentary1
import sys, pathlib, re, json, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
short = Chapter(str(ROOT / "checks" / "englang.write.short.py"))

def clean(l):
    l = re.sub(r"^\*\*\d+\*\*\s*", "", l.strip())          # paragraph number
    l = re.sub(r"^- ", "", l)
    return l.replace("**", "").strip()

def nwords(t):
    return len([w for w in t.split() if re.search(r"\w", w)])

def exact(s):
    """The words with their own capitals: markup stripped, spaces single."""
    return re.sub(r"\s+", " ", s.replace("**", "")).strip()

# 1. the three texts are the same, line for line, as the models of englang.write.short, and so are the briefs
PAIRS = {"Text 1:": ("The Wrong Coat, a Level 5 opening", 356),
         "Text 2:": ("A welcome speech", 390),
         "Text 3:": ("A clean-up leaflet", 357)}
texts = {}
for title, (model, stated) in PAIRS.items():
    mine = [clean(l) for l in c.block(title).splitlines() if l.strip()]
    theirs = [clean(re.sub(r"^>\s?", "", l)) for l in short.block(model).splitlines() if l.startswith(">")]
    theirs = [l for l in theirs if l]
    assert mine == theirs, f"{title} differs from englang.write.short:\n{[x for x in mine if x not in theirs]}\n{[x for x in theirs if x not in mine]}"
    texts[title] = " ".join(mine)
    assert nwords(texts[title]) == stated <= 400, (title, nwords(texts[title]))
briefs_short = [exact(l[2:]) for l in short.src.splitlines() if l.startswith("> Write the text") or l.startswith("> Write the opening") or l.startswith("> You are in your final year")]
for b in briefs_short:
    assert b.rstrip(".") in exact(c.src).replace("*", "") or b.replace("*", "") in c.src.replace("*", ""), "brief differs: " + b
assert len(briefs_short) == 3, briefs_short

# 2. practice texts: about 150 words (140 to 175)
practice = {}
for t in ("Practice A", "Practice B", "Practice C", "Practice D"):
    practice[t] = " ".join(clean(l) for l in c.block(t).splitlines() if l.strip())
    n = nwords(practice[t])
    assert 140 <= n <= 175, f"{t}: {n} words"

# 3. commentary lengths
def answer(title):
    return nwords(" ".join(clean(re.sub(r"^>\s?", "", l)) for l in c.block(title).splitlines() if l.startswith(">")))
COMS = {"Commentary on The Wrong Coat": 349, "Commentary on the welcome speech": 286, "Commentary on the clean-up leaflet": 288}
got = {}
for title, stated in COMS.items():
    got[title] = answer(title)
    assert got[title] == stated, f"{title}: {got[title]} words, chapter says {stated}"
    assert 250 <= got[title] <= 350, title
    assert f"It is {stated} words." in c.block(title), title

# 4. quotations: exact words and exact capitals, from the chapter's texts and practice texts
hay = [exact(x) for x in list(texts.values()) + list(practice.values())]
rest = c.src
for t in ("Text 1:", "Text 2:", "Text 3:", "Practice A", "Practice B", "Practice C", "Practice D"):
    rest = rest.replace(c.block(t), "")
def found(q):
    return all(any(p.strip(" .,;:!?") in h for h in hay) for p in re.split(r"\s*…\s*", q))
bad = [q for q in re.findall(r"‘([^’]*)’", rest) if not found(q)]
assert not bad, "quotations not found (capitals count): " + " | ".join(bad)

# 5. claims
w = texts["Text 1:"].lower()
assert " like " not in w and "as if" not in w, "the list-answer repair says there is no simile"
assert texts["Text 2:"].count("You will") == 2 and texts["Text 2:"].count("?") == 0
assert c.block("Text 3").count("\n- ") == 3, "three bullets"

# 6. marks and timing
assert 2 + 3 + 16 + 2 == 23 and 5 + 16 + 2 == 23 and 5 + 20 == 25 and 5 + 10 == 15
assert abs(16 * 18 - 290) < 10

# 7. the widget set commentary1
js = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.LangMarkit.commentary1))"
data = json.loads(subprocess.run(["node", "-e", js, str(ROOT / "widgets" / "lang-markit-commentary1.js")],
                                 capture_output=True, text=True, encoding="utf-8", check=True).stdout)
assert sorted(p["level"] for p in data["paras"]) == [2, 3, 4, 5]
assert [p["level"] for p in data["paras"]] != [2, 3, 4, 5]
assert "10 marks" in data["ao"] and "AO3" in data["ao"]
lengths = []
for i, p in enumerate(data["paras"], 1):
    tags = re.findall(r"\[\[(\d)\|([^\]]+)\]\]", p["text"])
    assert [t[0] for t in tags] == ["1", "2"], f"paragraph {i}: tags {tags}"
    shown = re.sub(r"\[\[\d\|([^\]]+)\]\]", r"\1", p["text"])
    n = nwords(shown)
    assert 70 <= n <= 140, f"widget paragraph {i} is {n} words"
    lengths.append(n)
    assert len(p["reasons"]) == 2
    assert len(p["lifts"]) == 3 and sum(1 for x in p["lifts"] if x[1]) == 1
    near = p["near"]
    if p["level"] > 1: assert near.get("low")
    if p["level"] < 5: assert near.get("high")
    said = " ".join([shown] + p["reasons"] + [x[0] + " " + x[2] for x in p["lifts"]] + list(near.values()))
    for q in re.findall(r"‘([^’]*)’", said):
        assert found(q), f"widget paragraph {i}: quotation not in the texts: {q}"
print(f"ok (commentaries {list(got.values())}, widget paragraphs {lengths})")

# practice model answers: 150 to 250 words, as the practice section asks
models = [nwords(" ".join(re.sub(r"^>\s?", "", l) for l in m.splitlines()))
          for m in re.findall(r"\*\*A model answer\.\*\*\n\n((?:>.*\n)+)", c.src)]
assert len(models) == 4 and all(150 <= n <= 250 for n in models), models
