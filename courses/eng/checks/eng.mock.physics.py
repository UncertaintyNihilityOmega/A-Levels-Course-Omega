# checks/eng.mock.physics.py: solves all 27 questions from their data (circuit solving, numerical integration,
# conservation laws, searches and small rule tables for the reasoning questions), works out every wrong option from
# the slip that causes it, then reads the chapter and checks that exactly one printed option is right, that it is
# the letter given, and that letters and order follow the rules.
import re, sys
from collections import Counter
from fractions import Fraction as F
from math import sqrt, isclose
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "data"))
from esat_tex import chapter, val

g = 10
text = chapter("eng.mock.physics")
blocks = re.findall(r"^:::try[ \t]*\n(.*?)(?=^:::try[ \t]*$|^## After)", text, re.S | re.M)
assert len(blocks) == 27, len(blocks)
Q = []
for i, b in enumerate(blocks, 1):
    q, a = b.split("\nA: ", 1)
    assert q.startswith("Q: [1 mark] (#phys."), i
    opts = re.findall(r"^\*\*([A-H])\*\* (.+)$", q, re.M)
    letters = "".join(l for l, _ in opts)
    assert letters == "ABCDEFGH"[:len(opts)] and 5 <= len(opts) <= 8, f"Q{i} options {letters}"
    for l, o in opts: assert f"\n\n**{l}** {o}\n" in q + "\n", f"Q{i} option {l} needs its own paragraph"
    assert len(set(o for _, o in opts)) == len(opts), f"Q{i} repeated option"
    key = re.match(r"\*\*([A-H])\*\*", a).group(1)
    assert "[B1]" in a and "Trap:" in a, f"Q{i} solution"
    body = a.split("\n", 1)[1]
    working = [p for p in body.split("\n\n") if p.strip() and not p.startswith(("Trap", ":::"))]
    assert 1 <= len(working) <= 4, f"Q{i} working {len(working)}"
    Q.append((q, [o for _, o in opts], "ABCDEFGH".index(key)))

answers = {}
def has(i, *words):
    for w in words: assert w in Q[i - 1][0], f"Q{i}: data {w!r} not in the question"

def number(o):
    """An option with a number: LaTeX (thin-space thousands allowed) or plain words such as '15 days'."""
    return val(o.replace("54\\,000", "54000").replace("\\Omega", "")) if "\\(" in o else float(re.match(r"[\d.]+", o).group())

def numeric(i, answer, slips, tol=1e-9, show=()):
    """answer and slips: numbers worked out here. The options must be exactly these (rounded as the page shows
    them, for the positions listed in show), in increasing order."""
    _, opts, key = Q[i - 1]
    shown = [number(o) for o in opts]
    assert all(x < y for x, y in zip(shown, shown[1:])), f"Q{i} not increasing: {shown}"
    def near(x, y): return isclose(x, y, rel_tol=tol, abs_tol=tol)
    def two_figures(x, y): return isclose(x, float(f"{y:.2g}"), rel_tol=1e-9)
    right = [k for k, x in enumerate(shown) if near(x, answer)]
    assert right == [key], f"Q{i}: answer {answer}, options {shown}, key {'ABCDEFGH'[key]}"
    want = sorted([answer, *slips])
    assert len(want) == len(shown), f"Q{i} {len(want)} values, {len(shown)} options"
    for k, (x, y) in enumerate(zip(shown, want)):
        assert near(x, y) or (k in show and two_figures(x, y)), f"Q{i} slips {want} but options {shown}"
    answers[i] = answer

def choose(i, is_right):
    _, opts, key = Q[i - 1]
    right = [k for k, o in enumerate(opts) if is_right(o)]
    assert right == [key], f"Q{i}: right by the rules {right}, key {key}"
    answers[i] = opts[key]

par = lambda *r: 1 / sum(1 / x for x in r)
def integral(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (k + 0.5) * h) for k in range(n)) * h
def path_points(svg, cls="c1 sw2"):
    d = re.search(rf'class="{cls}" d="(.*?)"', svg).group(1)
    return d, [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]

# 1 charge, energy, resistance
has(1, "300 C", "2.0 minutes", "3.6 kJ")
Qc, t, E = 300, 120, 3600
I, V = Qc / t, E / Qc
numeric(1, V / I, [V / (Qc / 2), I / V, V, V * I], tol=1e-9, show=(1,))
# 2 average speed from the graph: read the drawn line back through the axis scale
has(2, "average speed", "16 s")
fig = re.search(r"<svg.*?</svg>", Q[1][0], re.S).group()
_, p = path_points(fig)
pts = [((p[k] - 44) / 16, (176 - p[k + 1]) / 10) for k in range(0, len(p), 2)]
assert pts == [(0, 4), (4, 12), (10, 12), (16, 0)]
assert '<text class="tl" x="108" y="191" text-anchor="middle">4</text>' in fig and 'y="140" text-anchor="end">4</text>' in fig
def v_of(t):
    for (a, u), (b, w) in zip(pts, pts[1:]):
        if a <= t <= b: return u + (w - u) * (t - a) / (b - a)
dist = integral(v_of, 0, 16)
numeric(2, round(dist / 16, 6), [12 / 2, (dist - 4 * 4) / 16, max(v for _, v in pts), dist / 10])
# 3 order of the spectrum, from typical frequencies in Hz
has(3, "increasing frequency")
freq = {"radio": 1e6, "microwaves": 1e10, "infrared": 1e13, "visible": 5e14, "ultraviolet": 1e16, "X-rays": 1e18, "gamma": 1e20}
rising = lambda o: [freq[w] for w in o.split(", ")] == sorted(freq[w] for w in o.split(", "))
assert all(sorted(o.split(", ")) == sorted(["microwaves", "infrared", "ultraviolet", "X-rays"]) for o in Q[2][1])
choose(3, rising)
# 4 switch circuit: node equation for the parallel pair
has(4, "switch S", r"12\,\Omega", "now closed", "A 12 volt battery is in series with a 4 ohm resistor", "with a 6 ohm resistor")
def i12(closed):
    branches = [12, 6] if closed else [12]
    Vn = (12 / 4) / (1 / 4 + sum(1 / r for r in branches))
    return Vn / 12, (12 - Vn) / 4
(now, total), (before, _) = i12(True), i12(False)
numeric(4, now, [before - now, before, 12 / 12, total])
# 5 greatest pressure
has(5, "20 cm by 10 cm by 5.0 cm", "2700", "greatest pressure")
dims = [0.20, 0.10, 0.050]
mass = 2700 * dims[0] * dims[1] * dims[2]
faces = sorted([dims[0] * dims[1], dims[0] * dims[2], dims[1] * dims[2]])
numeric(5, mass * g / faces[0], [mass / faces[0], mass * g / faces[2], mass * g / faces[1], mass * g / (faces[0] / 10)])
# 6 decay chain: search over numbers of alpha and beta decays
has(6, r"{}^{232}_{\ 90}\mathrm{Th}", r"{}^{208}_{\ 82}\mathrm{Pb}", "beta-minus particles")
[(na, nb)] = [(a, b) for a in range(30) for b in range(30) if 232 - 4 * a == 208 and 90 - 2 * a + b == 82]
numeric(6, nb, [na, 90 - 82, 2 * na, 232 - 208])
# 7 stone from a cliff: step the motion until it reaches the ground
has(7, r"15\,\mathrm{m\,s^{-1}}", "20 m above", "upwards")
y, v, dt = 20.0, 15.0, 1e-5
while y > 0:
    y += v * dt - 0.5 * g * dt * dt; v -= g * dt
speed = round(abs(v), 2)
numeric(7, speed, [20 - 15, sqrt(2 * g * 20 - 15 ** 2), 15, sqrt(2 * g * 20)], tol=1e-3)
# 8 force on a wire balances its weight
has(8, "0.50 m", "20 g", "0.20 T")
m, L, B = 0.020, 0.50, 0.20
numeric(8, m * g / (B * L), [m / (B * L), m * g / (B * 50), B * L / (m * g), 20 * g / (B * L)])
# 9 specific heat capacity: find c so that energy is conserved
has(9, "0.30 kg", r"95\,^\circ\mathrm C", "0.20 kg", r"15\,^\circ\mathrm C", r"25\,^\circ\mathrm C", "4200")
[c] = [c for c in range(1, 5000) if isclose(0.30 * c * (95 - 25), 0.20 * 4200 * (25 - 15))]
water = 0.20 * 4200 * 10
numeric(9, c, [water / (0.30 * (95 - 15)), water / (0.20 * 70), 0.20 * 4200 * 25 / (0.30 * 70), water / (0.30 * 25)])
# 10 towbar: solve Newton's second law for the two bodies together
has(10, "1200 kg", "300 kg", "3000 N", "450 N", "150 N")
[(a, T)] = [(F(a, 10), t) for a in range(0, 100) for t in range(0, 4000)
            if 3000 - 450 - t == 1200 * F(a, 10) and t - 150 == 300 * F(a, 10)]
numeric(10, T, [300 * 3000 / 1500 + 150, 1200 * a + 150, 3000 - 600, 3000])
# 11 power ratio
has(11, r"\(R\) and \(3R\)", "in parallel divided by the total power in series")
R, E0 = F(7), F(5)
ratio = (E0 ** 2 / R + E0 ** 2 / (3 * R)) / (E0 ** 2 / (4 * R))
numeric(11, float(ratio), [float(1 / ratio), float(F(3, 4)), 3, 4])
# 12 sound into water
has(12, r"340\,\mathrm{m\,s^{-1}}", "0.68 m", r"1500\,\mathrm{m\,s^{-1}}")
f = 340 / 0.68
lam = 1500 / f
numeric(12, lam, [0.68 * 340 / 1500, f / 1500, 0.68, lam - 0.68, 1500 / 340], tol=1e-9, show=(0, 1, 3, 5))
# 13 spring energy: integrate F = kx
has(13, "4.0 cm", "0.60 J", "10 cm")
k = 2 * 0.60 / 0.04 ** 2
extra = integral(lambda x: k * x, 0.04, 0.10)
numeric(13, round(extra, 6), [0.60 * 10 / 4 - 0.60, 0.60 * (6 / 4) ** 2, 0.60 * 10 / 4, 0.60 * (10 / 4) ** 2])
# 14 induction: deflection = +2 for N pushed in at speed 1; sign flips with the pole and with the direction
has(14, "N pole", "2 divisions to the right", "4 divisions to the left", "proportional")
def deflection(o):
    pole = 1 if "N pole" in o else -1
    if "still" in o: return 0
    way = 1 if " in" in o else -1
    speed = 2.0 if "2v" in o else 0.5 if r"\tfrac12 v" in o else 1.0
    return 2 * pole * way * speed
choose(14, lambda o: deflection(o) == -4)
assert [deflection(o) for o in Q[13][1]] == [4, 4, 0, -2, -1, -4]
# 15 lamp and resistor: read the drawn curve at 0.40 A, checking the scale
has(15, r"20\,\Omega", "0.40 A", "in series")
fig = re.search(r"<svg.*?</svg>", Q[14][0], re.S).group()
d, p = path_points(fig)
ends = [(p[0], p[1])] + [(p[k + 4], p[k + 5]) for k in range(2, len(p), 6)]
read = [((x - 46) / 21.5, (176 - y) / 250) for x, y in ends]
assert 'x="175" y="191" text-anchor="middle">6</text>' in fig and 'x="39" y="80" text-anchor="end">0.4</text>' in fig
[vl] = [round(v) for v, i in read if isclose(i, 0.40, abs_tol=1e-6)]
assert vl == 6 and all(i < j for (_, i), (_, j) in zip(read, read[1:]))
vr = 0.40 * 20
numeric(15, vl + vr, [vr - vl, vl, vr, 12 + vr])
# 16 collision
has(16, "3.0 kg", r"4.0\,\mathrm{m\,s^{-1}}", "1.0 kg", r"8.0\,\mathrm{m\,s^{-1}}", "head-on", "kinetic energy is lost")
p0 = 3 * 4 - 1 * 8
vf = p0 / 4
ke = lambda m, v: 0.5 * m * v * v
before, after = ke(3, 4) + ke(1, 8), ke(4, vf)
numeric(16, before - after, [after, before - ke(4, (3 * 4 + 1 * 8) / 4), abs(ke(3, 4) - ke(1, 8) - after), before])
# 17 melting ice
has(17, "12 V", "5.0 A", "11 minutes", r"3.3 \times 10^5")
L = 3.3e5
grams = lambda P, t: 1000 * P * t / L
numeric(17, grams(12 * 5, 660), [grams(60, 11), grams(12 / 5, 660), grams(5, 660), grams(12, 660)], tol=1e-9)
# 18 refraction from glass into air: apply the rules (n = 1.5)
has(18, "glass", "passes into the air")
from math import sin, asin, radians
c_air, c_glass, fr = 3.0e8, 2.0e8, 5e14
r = asin(sin(radians(10)) * c_air / c_glass)
truth = ("faster" if c_air > c_glass else "slower",
         "longer wavelength" if c_air / fr > c_glass / fr else "shorter wavelength",
         "same frequency", "away from" if r > radians(10) else "towards")
choose(18, lambda o: o.startswith(truth[0] + ",") and truth[1] in o and truth[2] in o and truth[3] in o)
# 19 water jet
has(19, r"2.0\,\mathrm{cm^2}", r"20\,\mathrm{m\,s^{-1}}", "1000", "without bouncing back")
A, v = 2.0e-4, 20
mdot = 1000 * A * v
numeric(19, mdot * v, [mdot, 0.5 * mdot * v, 2 * mdot * v, 1000 * (2.0e-2) * v * v])
# 20 half-life: count halvings until Y : X = 7 : 1
has(20, "5.0 days", "seven times")
x, n = F(1), 0
while (1 - x) / x != 7: x /= 2; n += 1
assert n == 3
numeric(20, 5 * n, [5 * 2, 5 * 4, 5 * 7, 5 * 8])
# 21 transformer
has(21, "240 V", "12 V, 24 W", "two identical lamps", "80% efficient")
Pout = 2 * 24
numeric(21, Pout / 0.80 / 240, [Pout * 0.80 / 240, Pout / 240, Pout / 12, Pout / 0.80 / 12])
# 22 friction on a slope
has(22, "2.0 kg", "5.0 m", "3.0 m", r"4.0\,\mathrm{m\,s^{-1}}")
[fr_] = [F(k, 10) for k in range(0, 1000) if F(2) * g * 3 - F(k, 10) * 5 == F(1, 2) * 2 * 4 ** 2]
mgh, kin = 2 * g * 3, 0.5 * 2 * 16
numeric(22, float(fr_), [kin / 5, mgh / 5, (mgh + kin) / 5, mgh - kin])
# 23 vacuum flask: which transfers need a medium, and what a silvered surface changes
has(23, "vacuum", "silvered", "double glass wall")
needs_matter = {"conduction": True, "convection": True, "radiation": False}
vac = {k for k, v in needs_matter.items() if v}          # stopped by the vacuum
silver = {"radiation"}                                   # reduced by the silvering
def claim(o):
    words = lambda s: {k for k in needs_matter if k in s}
    v = re.search(r"[Tt]he vacuum (?:stops|reduces)(.*?)(?=,? and the silvering|$)", o)
    s = re.search(r"[Tt]he silvering (?:stops|reduces)(.*?)(?=,? and the vacuum|$)", o)
    return words(v.group(1)) if v else set(), words(s.group(1)) if s else set()
choose(23, lambda o: claim(o) == (vac, silver))
assert all(claim(o)[0] for o in Q[22][1])
# 24 bubble
has(24, r"0.60\,\mathrm{cm^3}", "20 m deep", "100 kPa", "1000")
atm, deep = 100e3, 100e3 + 20 * 1000 * g
numeric(24, 0.60 * deep / atm, [0.60 * atm / deep, 0.60 * atm / (deep - atm), 0.60 * deep / (deep - atm), 0.60 * (deep - atm) / atm])
# 25 motor
has(25, "12 V", "2.0 A", "3.0 kg", "75% efficient")
Pin = 12 * 2.0
v = 0.75 * Pin / (3 * g)
numeric(25, v, [0.25 * Pin / 30, Pin / 30, Pin / 0.75 / 30, 0.75 * Pin / 3], tol=1e-9, show=(3,))
# 26 LDR: solve the circuit at two light levels (any numbers; resistance rises in the dark)
has(26, "LDR", "darker", "in series")
state = lambda R: (9 / (R + 1000), 9 * R / (R + 1000))
(i1, v1), (i2, v2) = state(500), state(20000)
word = lambda a, b: "increases" if b > a else "decreases" if b < a else "stays the same"
def rows(o):
    m = re.match(r"the current (increases|decreases|stays the same) and the potential difference (increases|decreases|stays the same)$", o)
    return m.groups()
choose(26, lambda o: rows(o) == (word(i1, i2), word(v1, v2)))
# 27 echo from a moving ship: search for the starting distance
has(27, r"10\,\mathrm{m\,s^{-1}}", "4.0 s", r"340\,\mathrm{m\,s^{-1}}", "when the horn sounded")
[d] = [d for d in range(1, 3000) if d + (d - 10 * 4) == 340 * 4]
numeric(27, d, [d - 40, 340 * 4 / 2, (340 * 4 + 40 * 2) / 2, 340 * 4])

# blueprint, letters and order
blueprint = {"electricity": [1, 4, 11, 15, 26], "magnetism": [8, 14, 21], "mechanics": [2, 7, 10, 13, 16, 19, 22, 25],
             "thermal": [9, 23], "matter": [5, 17, 24], "waves": [3, 12, 18, 27], "radioactivity": [6, 20]}
assert [len(v) for v in blueprint.values()] == [5, 3, 8, 2, 3, 4, 2]
assert sorted(n for v in blueprint.values() for n in v) == list(range(1, 28))
assert len(answers) == 27, sorted(set(range(1, 28)) - set(answers))
keys = "".join("ABCDEFGH"[k] for _, _, k in Q)
assert not re.search(r"(.)\1\1", keys), keys
count = Counter(keys)
assert all(count[c] == 5 for c in "ABCDE") and count["F"] == 2, count
assert not re.search(r"(?i)moment of|lever|pivot|capacitor|internal resistance of|photoelectric|diffraction|circular", "".join(q for q, _, _ in Q)), "content off the list"
print("eng.mock.physics: 27 questions solved; letters", keys, dict(sorted(count.items())))
