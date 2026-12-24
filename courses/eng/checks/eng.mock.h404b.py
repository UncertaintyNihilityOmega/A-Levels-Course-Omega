# checks/eng.mock.h404b.py: checks the marks of the Paper 2 mock (parts to questions, questions to 70, the required
# shape 14 + 12 + 16 + 16 + 12), recomputes every calculation from the booklet's data, and checks the booklet is
# consistent with itself (masses, limits, ice packs, the drone, the logger graph) and 1500 to 2000 words long.
import re, sys, importlib.util
from math import isclose
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
from eng_mockcheck import chapter, check_marks, has, tokens

t = chapter("eng.mock.h404b")
qs = check_marks(t, [14, 12, 16, 16, 12], 70)
booklet = t.split("## Resource Booklet", 1)[1].split("## Questions", 1)[0]

# booklet length: text and tables, without the figures' drawing code (their captions count)
plain = re.sub(r"<svg.*?</svg>", " ", booklet, flags=re.S)
plain = re.sub(r"<[^>]+>|:::\w*|[|#*\-]+", " ", plain)
words = len([w for w in plain.split() if re.search(r"\w", w)])
assert 1500 <= words <= 2000, words

# Question 2
k, A, d, hot, cold = 0.025, 0.40, 0.030, 38, 5
leak = k * A * (hot - cold) / d
assert isclose(leak, 11.0)
ice = 4 * 0.40 * 3.34e5
secs = ice / leak
assert round(ice, -2) == 534400 and round(secs, -2) == 48600 and round(secs / 3600, 1) == 13.5
need = leak * 7 * 3600 + 2 * leak * 3 * 3600
left = 0.9 * ice
assert round(need) == 514800 and round(left) == 480960 and need > left
assert 7 + 2 * 3 == 13 and round(left / leak / 3600, 1) == 12.1
power = 0.40 * 48; store = 0.50 * 12 * 22
assert isclose(power, 19.2) and store == 132 and round(store / power, 1) == 6.9 and store / power < 10
has(t, r"= 11.0\,\mathrm{W}", r"5.34 \times 10^5", r"4.86 \times 10^4", r"\mathbf{13.5}", r"5.15 \times 10^5",
    r"4.81 \times 10^5", "13 h against 12.1 h", "19.2", "132", "6.9")
has(booklet, "0.40 m²", "0.025 W", "30 mm", "0.40 kg of water", "48 W", "40%", "50%", "12 V, 22 A h")

# the carrier's quoted laboratory life at 43 °C agrees with the physics
life43 = ice / (k * A * (43 - cold) / d) / 3600
assert 10.5 < life43 < 12.0, life43
has(booklet, "for about 11 hours")

# products and limits
assert 11 + 6.5 == 17.5
assert 21 > 20 and 21 > 12 and 12 < 17.5 < 20 and 4.8 < 12
assert 16 > 12 and 12 // 4 == 3 and round(16 * 0.40, 1) == 6.4
assert round(24 / 70 * 60) == 21 and 2 * 24 == 48 < 60 and 9000 > 6000
has(t, "21 minutes", "48 km there and back")
# mount and alarm notes in the model solutions
assert round(1.5 + 4.8, 1) == 6.3 < 20 and 2000 / 0.2 == 10000
has(t, "6.3 kg", "10 000 hours")

# the logger figure shows what the text says
spec = importlib.util.spec_from_file_location("figs", ROOT / "data" / "eng.mock.h404b.figs.py")
figs = importlib.util.module_from_spec(spec); spec.loader.exec_module(figs)
assert min(T for _, T in figs.LOG) < 0 and max(T for h, T in figs.LOG if 11 <= h <= 15) > 8
assert figs.LOG[0][0] == 7 and figs.LOG[-1][0] == 17
for name in ("map", "carrier", "log", "mount", "alarm"):
    fn, cap = figs.FIGS[name]
    assert fn().svg(cap) in t, f"figure {name} in the chapter differs from the generator"

# each design scheme lists exactly 16 marking tokens, each essay its full mark
assert [tokens(a) for _, a in qs] == [14, 12, 16, 16, 12]
print(f"eng.mock.h404b ok: 70 marks, booklet {words} words")
