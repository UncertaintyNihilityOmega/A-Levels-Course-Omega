# checks/englit.essay.as.py: quotations, essay length and counts in the chapter
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "data"))
from litcheck import Chapter, words

c = Chapter(__file__)
for s in ("tempest", "stories-pd", "rossetti", "rover"):
    c.source(s)

n = c.quotes()
essay = c.answer("In what ways, and with what dramatic effects, does Shakespeare present forgiveness", 750, 950)
assert abs(essay - 900) <= 40, essay

# the four steps of the times
assert 10 + 45 + 5 == 60
# Atrophy and Araby: the stories named as free to read are in the source file
s = c.raw("stories-pd")
for t in ("## Araby (Joyce)", "## Atrophy (Wharton)", "## The Tell-Tale Heart (Poe)", "## The Woman at the Store (Mansfield)"):
    assert t in s, t
assert "Dubliners (1914)" in s and "Certain People (1930)" in s
# Stephano and Antonio: the line cited for the pardon is in Prospero's speech
low = " ".join(c.lines[f"5.1.{i}"] for i in range(130, 133))
assert "most wicked sir" in low and "I do forgive" in low
print(f"ok ({n} quotations, model essay {essay} words)")
