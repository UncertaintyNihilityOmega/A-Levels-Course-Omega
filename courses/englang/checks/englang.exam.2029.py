# checks/englang.exam.2029.py: lengths, quotations, marks, weights, table values and own-words test
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)
s = c.src


def words(t):
    return len([w for w in t.split() if re.search(r"\w", w)])


def quoted(title):
    body = c.block(title)
    return plain("\n".join(l[1:] for l in body.splitlines() if l.startswith(">")))


# ---- texts and lengths ----
speech_title = "Model answer to part (a) (10 marks)"
speech = quoted(speech_title)
n_speech = words(speech)
assert 280 <= n_speech <= 340, n_speech                       # "about 300"
model_b = quoted("Model answer to part (b) (15 marks)")
n_b = words(model_b)
assert 420 <= n_b <= 520, n_b                                 # "about 450"
a = c.text("Text A")
b = c.text("Text B")
na, nb = c.length(a, 350, 400), c.length(b, 350, 400)
cmp_model = quoted("Analyse and compare Text A and Text B (25 marks)")
n_cmp = words(cmp_model)
assert 650 <= n_cmp <= 850, n_cmp
sa = c.text("Source A")
sb = c.text("Source B")
n_sa, n_sb = c.length(sa, 200, 250), c.length(sb, 200, 250)
sc = c.text("Source C")
essay = quoted("Essay: should our school move to a four-day week? (25 marks)")
n_essay = words(essay)
assert 420 <= n_essay <= 500, n_essay                         # "about 450"

# ---- own words: no run of four words shared by the model essay and the written sources ----
def toks(t):
    return re.findall(r"[a-z0-9']+", t.lower())


def grams(t, n=4):
    w = toks(t)
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


task = "your view on whether your school should move to a four-day week"   # the task's own words may be used
shared = (grams(essay) & (grams(sa) | grams(sb))) - grams(task)
assert not shared, f"lifted runs in the model essay: {shared}"
# the 'lifted' examples really are lifted
for title in ("Spot the error: lifted sentences",):
    lifted = quoted(title).split(". ")
    assert sum(1 for x in lifted if grams(x, 6) & (grams(sa, 6) | grams(sb, 6))) >= 3

# ---- Source C values used in the chapter ----
rows = {}
for line in c.block("Source C").splitlines():
    if line.startswith("|") and "---" not in line and "Measure" not in line:
        k, x, y = [z.strip() for z in line.strip("|").split("|")]
        rows[k] = (x, y)
assert len(rows) == 5
att = rows["Average attendance"]; hrs = rows["Teaching hours a week"]
vac = rows["Teaching posts empty in September"]; tired = rows["Students saying they were tired in the last lesson"]
fri = rows["Students who came to the Friday session"]
assert att == ("91%", "94%") and hrs == ("25", "24") and vac == ("6", "2") and tired == ("38%", "52%") and fri[1] == "17%"
assert 94 - 91 == 3 and 25 - 24 == 1 and 52 - 38 == 14 and round((52 / 38 - 1) * 100) == 37
assert 25 / 5 == 5 and 24 / 4 == 6                             # days one hour longer
for phrase in ("from 38 per cent to 52", "from 91 to 94 per cent", "two vacant teaching jobs instead of six",
               "only 17 per cent", "an hour less across the week", "a rise of three points", "about 37% more"):
    assert phrase in s, phrase

# ---- marks, weights ----
p1 = (10, 15, 25); assert p1[0] + p1[1] == 25 and sum(p1) == 50
papers = {"P1": {"AO1": 0, "AO2": 10, "AO3": 40, "AO4": 0},
          "P2": {"AO1": 10, "AO2": 40, "AO3": 0, "AO4": 0},
          "P3": {"AO1": 0, "AO2": 0, "AO3": 30, "AO4": 20},
          "P4": {"AO1": 20, "AO2": 10, "AO3": 0, "AO4": 20}}
assert all(sum(v.values()) == 50 for v in papers.values())
for o, as_w, al_w in [("AO1", 10, 15), ("AO2", 50, 30), ("AO3", 40, 35), ("AO4", 0, 20)]:
    assert (papers["P1"][o] + papers["P2"][o]) == as_w, o          # out of 100 AS marks
    assert sum(p[o] for p in papers.values()) / 2 == al_w, o       # out of 200 A Level marks
assert "| AS, 2029–2031 | 10% | 50% | 40% | 0 | none |" in s
assert "| A Level, 2029–2031 | 15% | 30% | 35% | 20% | none |" in s
assert 10 + 15 == 25 and 15 + 10 == 25 and 10 + 5 + 10 == 25
assert 9 <= 10 and 14 <= 15 and 23 <= 25 and 10 + 13 == 23 and "Total **23/25**" in s

# level bands: (marks) -> five bands, one row each
for total, bands in [(10, ["9–10", "7–8", "5–6", "3–4", "1–2"]), (15, ["13–15", "10–12", "7–9", "4–6", "1–3"]),
                     (25, ["21–25", "16–20", "11–15", "6–10", "1–5"])]:
    nums = [tuple(map(int, x.split("–"))) for x in bands]
    assert nums[0][1] == total and nums[-1][0] == 1
    assert all(nums[i][0] == nums[i + 1][1] + 1 for i in range(4))
    assert all(x in s for x in bands)

# time plans
assert 30 + 35 + 70 == 135 and 12 + 8 + 30 + 10 == 60
assert all(x in s for x in ("| Question 1(a): plan 5, write 20, check 5 | 30 |",
                            "| Question 1(b): plan 7, write 25, check 3 | 35 |",
                            "| Question 2: read 15, plan 10, write 40, check 5 | 70 |"))

# speech facts the analysis states
assert "?" not in speech                                       # "no question at all"
assert speech.lower().count("let ") >= 3 and "thirty-two" in speech
sentences = [x for x in re.split(r"(?<=[.!?”])\s+", speech.replace("Keep the dome ", "")) if x]
assert max(words(x) for x in sentences) == 30 and min(words(x) for x in sentences) == 2
assert "from two words to thirty" in s

# every chapter of the course (except mocks of this list) appears in the stays-the-same table
import json
course = json.loads((pathlib.Path(__file__).resolve().parents[1] / "course.json").read_text(encoding="utf-8"))
table = s.split("## What stays the same, chapter by chapter")[1].split("## Paper 1 Question 1")[0]
missing = [ch["id"] for ch in course["chapters"]
           if ch["id"] not in ("englang.overview", "englang.exam.2029") and f"(#{ch['id']})" not in table]
assert not missing, missing

# quotations: every ‘…’ must be in a text, the speech, a source or the leaflet opening
opening = ("Borrow a bean. Return fifty. You do not need a garden, a spade or a clue. "
           "You need a pot, some patience and a library card.")
assert opening in s
c.blocks.append(c.block(speech_title))
c.quotes([speech, a, b, sa, sb, sc, opening])
print(f"ok (speech {n_speech}, analysis {n_b}, Text A {na}, Text B {nb}, comparison {n_cmp}, "
      f"Source A {n_sa}, Source B {n_sb}, essay {n_essay})")
