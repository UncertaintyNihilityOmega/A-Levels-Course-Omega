# word counts of every model, quotations (case-sensitive), marks, timing and the dates in the leaflet
import sys, pathlib, re, datetime
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data"))
from langcheck import Chapter, plain

c = Chapter(__file__)

def lines(body):
    """The quoted model in a block, one string per non-empty line, without markup."""
    out = []
    for l in body.splitlines():
        if l.startswith(">"):
            l = re.sub(r"^- ", "", re.sub(r"^>\s?", "", l)).replace("**", "").strip()
            if l:
                out.append(l)
    return out

def nwords(t):
    return len([w for w in t.split() if re.search(r"\w", w)])

MODELS = {  # block title: words stated in the chapter
    "The Wrong Coat, a Level 5 opening": 356,
    "The Wrong Coat again, at Level 3": 365,
    "A welcome speech": 390,
    "A clean-up leaflet": 357,
}
texts = {}
for title, stated in MODELS.items():
    body = c.block(title)
    texts[title] = " ".join(lines(body))
    n = nwords(texts[title])
    assert n == stated, f"{title}: {n} words, chapter says {stated}"
    assert 350 <= n <= 400, f"{title}: {n} words"
    assert f"It is {stated} words." in body, f"{title}: stated count missing"

# the two practice models: under 400 words
practice = [" ".join(lines(m)) for m in re.findall(r"\*\*A Level 5 model\.\*\*\n\n((?:>.*\n)+)", c.src)]
assert len(practice) == 2, "two full practice models"
for p in practice:
    c.length(p, 200, 400)

# every Level 5 paragraph of the ladder is the start of the model
ladder = c.block("The opening through the levels")
l5 = ladder[ladder.index("**Level 5"):]
for line in lines(l5):
    assert line.replace(" [L5]", "") in texts["The Wrong Coat, a Level 5 opening"], "ladder L5 differs from the model: " + line

# quotations: exact words and exact capitals
hay = " ".join(list(texts.values()) + practice)
bad = [q for q in re.findall(r"‘([^’]*)’", c.src)
       if any(part.strip(" .,;:!?") not in hay for part in re.split(r"\s*…\s*", q))]
assert not bad, "quotations not found: " + " | ".join(bad)

# claims about the models
w = texts["The Wrong Coat, a Level 5 opening"]
for word in ("weird", "strange", "scared"):
    assert not re.search(r"\b" + word + r"\b", w.lower()), word
for word in ("weird", "strange", "scared"):
    assert word in texts["The Wrong Coat again, at Level 3"].lower(), word
leaf = texts["A clean-up leaflet"]
assert datetime.date(2027, 5, 8).strftime("%A") == "Saturday" and datetime.date(2027, 5, 5).strftime("%A") == "Wednesday"
assert "Saturday 8 May" in leaf and "Wednesday 5 May" in leaf

# marks and timing
assert 7 + 25 + 23 + 5 == 60 and 15 + 10 == 25
assert abs(400 / 18 - 22) < 1
print("ok")
