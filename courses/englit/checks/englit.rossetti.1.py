# checks/englit.rossetti.1.py: quotations, printed poems, model essay length and counts
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
c.source("rossetti"); c.source("rossetti-sources")

# the printed poems are complete and exact
TITLES = {"Poem A": "Remember", "Poem B": "Echo", "Poem C": "Maude Clare", "Poem D": "'No, Thank You, John'",
          "Poem E": "In an Artist's Studio", "Poem F": "From the Antique", "Poem G": "Winter: My Secret"}
sec = {}
for label, title in TITLES.items():
    c.passage(label, "rossetti", title)
    sec[label] = c.section("rossetti", title)
    lines = [l for l in c.block(label).splitlines() if l.strip()]
    src = [l for l in sec[label].splitlines() if l.strip()]
    assert len(lines) == len(src), (label, len(lines), len(src))
    for i, l in enumerate(lines, 1):
        m = re.search(r"<b>(\d+)</b>", l)
        assert not m or int(m[1]) == i, (label, i, l)

n = c.quotes()
essay = c.answer("Comment closely: secrecy", 750, 950)
assert essay > 800, essay                     # "At a little over 800 words"

# the map lists all thirty set poems
F = (c.raw("rossetti"))
all_titles = [t for t in re.findall(r"^## (.*)$", F, re.M) if "Songs of Ourselves" not in t]
assert len(all_titles) == 30, len(all_titles)
table = c.src.split("### A map of the thirty poems")[1].split("This chapter takes")[0]
rows = [r.split("|")[1].strip() for r in table.splitlines() if r.startswith("|")][2:]
assert len(rows) == 30 and {words(r).__str__() for r in rows} == {words(t).__str__() for t in all_titles}, rows

def body(t):
    return [l for l in c.section("rossetti", t).splitlines() if l.strip() and not re.match(r"\s*(II\.|\d\.)\s*$", l)]
def stanzas(t):
    b = c.section("rossetti", t).strip("\n")
    return [len([l for l in s.splitlines() if l.strip()]) for s in re.split(r"\n\s*\n", b) if s.strip()]
# shapes claimed in the map
for t, size in {"Heart's Chill Between": 6, "Death's Chill Between": 6, "Sweet Death": 8, "Dream-Land": 8, "Echo": 6,
                "Shut Out": 4, "A Better Resurrection": 8, "An Apple-Gathering": 4, "At Home": 8, "Up-Hill": 4, "L E L": 7,
                "'No, Thank You, John'": 4, "Who Shall Deliver Me?": 3, "Twice": 8, "Confluents": 8,
                "Passing and Glassing": 8, "From the Antique": 4, "Piteous my rhyme is": 10, "A Daughter of Eve": 5,
                "Maude Clare": 4}.items():
    assert set(stanzas(t)) == {size}, (t, stanzas(t))
for t in ("Remember", "The World", "In an Artist's Studio", "Autumn Violets", "Babylon the Great"):
    assert len(body(t)) == 14, t
assert len(body("The Thread of Life")) == 42 and len(body("May")) == 13 and stanzas("May") == [8, 5]
assert len(stanzas("Death's Chill Between")) == 7
assert len(body("Winter: My Secret")) == 34 and stanzas("Winter: My Secret") == [6, 16, 5, 7]   # "thirty-four lines", "6, 16, 5 and 7"

def W(t): return " ".join(words(c.section("rossetti", t)))
assert len(re.findall(r"\bpale\b", W("Maude Clare"))) == 5
assert len(re.findall(r"\blittle love\b", W("L E L"))) == 6
assert len(re.findall(r"\bcome\b", " ".join(body("Echo")).lower())) == 6
e = body("Echo"); assert all(l.strip().startswith("Come") for l in e[:3])
assert len(e) == 18 and body("Remember")[6].strip().startswith("Only remember me; you understand")
assert "A shrinking" in c.section("rossetti", "Heart's Chill Between")
print(f"ok ({n} quotations, model essay {essay} words)")
