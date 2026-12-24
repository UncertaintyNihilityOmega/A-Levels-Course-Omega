# checks/eng.mock.admissions.py: solves all 27 questions from their data (brute force, coordinates, Fractions),
# builds every wrong option from the slip that causes it, then reads the chapter and checks that exactly one
# printed option equals the answer, that it is the letter given, and that letters and order follow the rules.
import re, sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import sqrt, pi, sin, cos, tan, radians, isclose
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "data"))
from esat_tex import chapter, val

text = chapter("eng.mock.admissions")
blocks = re.findall(r"^:::try[ \t]*\n(.*?)(?=^:::try[ \t]*$|^## After)", text, re.S | re.M)
assert len(blocks) == 27, len(blocks)
Q = []
for i, b in enumerate(blocks, 1):
    q, a = b.split("\nA: ", 1)
    assert q.startswith("Q: [1 mark] (#"), i
    opts = re.findall(r"^\*\*([A-H])\*\* (.+)$", q, re.M)
    letters = "".join(l for l, _ in opts)
    assert letters == "ABCDEFGH"[:len(opts)] and 5 <= len(opts) <= 8, f"Q{i} options {letters}"
    for l, o in opts: assert f"\n\n**{l}** {o}\n" in q + "\n", f"Q{i} option {l} needs its own paragraph"
    key = re.match(r"\*\*([A-H])\*\*", a).group(1)
    assert "[B1]" in a and "Trap:" in a, f"Q{i} solution"
    body = a.split("\n", 1)[1]
    working = [p for p in body.split("\n\n") if p.strip() and not p.startswith(("Trap", ":::"))]
    assert 1 <= len(working) <= 4, f"Q{i} working {len(working)}"
    Q.append((q, [o for _, o in opts], "ABCDEFGH".index(key)))

answers = {}
def has(i, *words):
    for w in words: assert w in Q[i - 1][0], f"Q{i}: data {w!r} not in the question"

def numeric(i, answer, slips, tol=1e-9, value=val):
    """answer and slips: numbers worked out here. The options must be exactly these, in increasing order."""
    _, opts, key = Q[i - 1]
    shown = [value(o) for o in opts]
    assert all(x < y for x, y in zip(shown, shown[1:])), f"Q{i} not increasing: {shown}"
    near = lambda x, y: isclose(x, y, rel_tol=tol, abs_tol=tol)
    right = [k for k, x in enumerate(shown) if near(x, answer)]
    assert right == [key], f"Q{i}: answer {answer}, options {shown}, key {'ABCDEFGH'[key]}"
    want = sorted([answer, *slips])
    assert len(want) == len(shown) and all(near(x, y) for x, y in zip(shown, want)), f"Q{i} slips {want} but options {shown}"
    answers[i] = answer

def symbolic(i, is_right):
    _, opts, key = Q[i - 1]
    right = [k for k, o in enumerate(opts) if is_right(o)]
    assert right == [key], f"Q{i}: right by calculation {right}, key {key}"
    answers[i] = opts[key]

# 1 indices
has(1, r"\dfrac{8}{27}\right)^{-2/3}", r"\dfrac{9}{16}\right)^{1/2}")
a, b = (8 / 27) ** (-2 / 3), sqrt(9 / 16)
numeric(1, a * b, [(8 / 27) ** (2 / 3) * b, -(8 / 27) ** (2 / 3) * b, a * (9 / 16) / 2, a / b])
# 2 standard form
has(2, r"(4 \times 10^{-3})^2", r"8 \times 10^{-9}", r"5 \times 10^{2}")
main = F(4, 1000) ** 2 / F(8, 10 ** 9)
numeric(2, float(main + 500), [float(4 * F(1, 10 ** 6) / F(8, 10 ** 9) + 500), float(main), float((main / 1000 + 5) * 1000), float(main * 500)])
# 3 combined mean
has(3, "30 members", "12 junior", "54", "is 60", "18 members")
numeric(3, (30 * 60 - 12 * 54) / 18, [(54 + 60) / 2, 60 + (60 - 54), 60 + (60 - 54) * 18 / 12, (30 * 60 - 12 * 54) / 12])
# 4 polygons: angle = 360 - square - hexagon
has(4, "square", "regular hexagon")
interior = 360 - 90 - 120
sides = [n for n in range(3, 1000) if F((n - 2) * 180, n) == interior]
assert sides == [12]
numeric(4, 12, [180 / 30, 360 / (180 - (360 - 90 - 135)), 720 / 30, 180 - interior])
# 5 iteration
has(5, "x_1 = 2", r"1 + \dfrac{6}{x_n}")
x = [None, F(2)]
while len(x) < 8: x.append(1 + 6 / x[-1])
numeric(5, float(x[4]), [float(x[2]), float(x[3]), float(x[5]), 3.0])
# 6 rearranging: the right option must give back x
has(6, r"\dfrac{3x + 2}{x - 5}")
def inverse(o):
    for x0 in (0.5, 2.0, 7.0, -4.0):
        y = (3 * x0 + 2) / (x0 - 5)
        if not isclose(val(o, y=y), x0, abs_tol=1e-9): return False
    return True
symbolic(6, inverse)
# 7 estimation: closest option
has(7, r"\sqrt{395}", "6.02^2", "0.0396")
exact = sqrt(395) * 6.02 ** 2 / 0.0396
_, opts, key = Q[6]
shown = [val(o) for o in opts]
from math import log
d = [abs(log(v / exact)) for v in shown]
assert shown == sorted(shown) and d.index(min(d)) == key and min(d) < 0.05 and sorted(d)[1] > 0.5, "Q7"
for slip in (20 * 36 * 0.04, 20 * 36 / 0.4, 20 * 6 / 0.04, 400 * 36 / 0.04):
    assert any(isclose(v, slip, rel_tol=0.02) for v in shown), f"Q7 slip {slip}"
answers[7] = 18000
# 8 reversed percentages
has(8, "rose by 20%", "fell by 10%", "2700")
numeric(8, float(F(2700) / F(6, 5) / F(9, 10)), [2700 * 0.8 * 1.1, 2700 * 0.9, float(round(2700 / 1.1)), 2700 * 1.08])
# 9 identity: two values of x fix a and b
has(9, "(2x + a)(x - 3) + b", "2x^2 + x + 5")
sol = [(a, b) for a in range(-60, 61) for b in range(-60, 61)
       if all((2 * t + a) * (t - 3) + b == 2 * t * t + t + 5 for t in (-2, 0, 1, 4))]
assert sol == [(7, 26)]
numeric(9, sum(sol[0]), [-5 + (5 - 15), 7 + (5 - 21), 7, 26])
# 10 inverse square
has(10, "2.0 m", "45 units", "5.0 units")
k = 45 * 2.0 ** 2
new = sqrt(k / 5)
numeric(10, new - 2, [new, 2 * 45 / 5 - 2, (2 * 3) ** 2 - 2, 2 * 9 ** 2 - 2])
# 11 circle theorem, from coordinates: B, D make 136 degrees at O; C on the minor arc with CB = CD
has(11, r"136^\circ", "CB = CD")
pt = lambda t: (cos(radians(t)), sin(radians(t)))
B, C, D = pt(270 - 68), pt(270), pt(270 + 68)
def angle(p, v, q):
    u, w = (p[0] - v[0], p[1] - v[1]), (q[0] - v[0], q[1] - v[1])
    from math import acos, degrees
    return degrees(acos((u[0] * w[0] + u[1] * w[1]) / (sqrt(u[0] ** 2 + u[1] ** 2) * sqrt(w[0] ** 2 + w[1] ** 2))))
gap = lambda p, q: sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)
assert isclose(angle(B, (0, 0), D), 136) and isclose(gap(C, B), gap(C, D))
numeric(11, angle(C, B, D), [(180 - 136) / 2, 180 - 136, (180 - 68) / 2, 68, angle(B, C, D)], tol=1e-7)
# 12 without replacement
has(12, "5 red", "3 green")
pairs = list(permutations("RRRRRGGG", 2))
p = F(sum(a != b for a, b in pairs), len(pairs))
numeric(12, float(p), [float(F(5, 8) * F(3, 8)), float(F(5, 8) * F(3, 7)), float(1 - p), float(2 * F(5, 8) * F(3, 8))])
# 13 algebraic fraction
has(13, r"\dfrac{3}{x - 2} - \dfrac{2}{x + 1}")
symbolic(13, lambda o: all(isclose(val(o, x=t), 3 / (t - 2) - 2 / (t + 1), abs_tol=1e-9) for t in (0.5, 3.0, 7.0, -4.0)))
# 14 cone on hemisphere
has(14, "radius 3 cm", r"45\pi")
h = (45 * pi - 0.5 * 4 / 3 * pi * 27) / (pi * 9 / 3)
numeric(14, h, [(45 - 36) / 3, 45 / 3, (45 + 18) / 3, 27])
# 15 sum of integers
has(15, r"2x^2 - 3x - 20 \lt 0")
ints = [t for t in range(-100, 101) if 2 * t * t - 3 * t - 20 < 0]
numeric(15, sum(ints), [len(ints), sum(ints) + 4, sum(abs(t) for t in ints), sum(t for t in ints if t > 0) + 4])
# 16 mixture
has(16, "40% fruit", "15% fruit", "2.0 litres", "25% fruit")
va = [F(k, 100) for k in range(0, 201) if F(k, 100) * F(40, 100) + (2 - F(k, 100)) * F(15, 100) == 2 * F(25, 100)]
assert va == [F(4, 5)]
numeric(16, 0.8, [1.0, 2 - 0.8, 2 * 25 / 40, round(2 * 40 / 55, 2)])
# 17 Venn
has(17, "80 students", "45 study physics", "30 study chemistry", "17 study neither")
both = 45 + 30 - (80 - 17)
pop = ["PC"] * both + ["P"] * (45 - both) + ["C"] * (30 - both) + [""] * 17
assert len(pop) == 80
chem = [s for s in pop if "C" in s]
numeric(17, sum("P" in s for s in chem) / len(chem), [both / 80, both / 63, both / 45, 30 / 80])
# 18 upper bound
has(18, "150 m", "nearest 10 m", "7.8 s", "nearest 0.1 s")
best = max((150 + 5 * i / 100) / (7.8 - 0.05 * j / 100) for i in range(-100, 101) for j in range(-100, 101))
round1 = lambda v: float(f"{v + 1e-9:.1f}")
numeric(18, round1(best), [round1(150 / 7.8), round1(155 / 7.85), round1(160 / 7.75), round1(160 / 7.7)])
# 19 quadratic graph: fit ax^2 + bx + c through (-1,0), (5,0), (0,-10)
has(19, "quadratic")
for w in ("minus 1", "x is 5", "minus 10"): assert w in Q[18][0]
c = -10; a = F(c, -5); b = F(c) + a          # f(-1) = a - b + c = 0
assert a * 25 + b * 5 + c == 0 and a - b + c == 0
f = lambda t: a * t * t + b * t + c
low = min(f(F(t, 100)) for t in range(-100, 501))
numeric(19, float(low), [float(f(1)), float(c), float((2 + 1) * (2 - 5)), 2.0])
# 20 cuboid with coordinates
has(20, "AB = 12", "BC = 8", "CG = 3", "midpoint of \\(FG\\)")
A, Fp, G = (0, 0, 0), (12, 0, 3), (12, 8, 3)
M = tuple((p + q) / 2 for p, q in zip(Fp, G))
dist = lambda p, q: sqrt(sum((i - j) ** 2 for i, j in zip(p, q)))
numeric(20, dist(A, M), [sqrt(12 ** 2 + 3 ** 2), sqrt(12 ** 2 + 4 ** 2), dist(A, G), 12 + 4 + 3])
# 21 histogram: frequencies from the densities in the figure's label
has(21, "12.5 g and 20 g", "1.2 from 0 to 10", "3.6 from 10 to 15", "2.4 from 15 to 25", "0.3 from 25 to 45")
H = ((0, 10, F(12, 10)), (10, 15, F(36, 10)), (15, 25, F(24, 10)), (25, 45, F(3, 10)))
total = sum((b - a) * d for a, b, d in H)
inside = sum(max(F(0), min(F(b), F(20)) - max(F(a), F(25, 2))) * d for a, b, d in H)
heights = (F(36, 10) * F(1, 2) + F(24, 10) * F(1, 2)) / sum(d for _, _, d in H)
numeric(21, float(inside / total), [float(F(9) / total), float(heights), float((18 + 12) / total), float((18 + 24) / total)])
# 22 quadratic sequence by differences
has(22, "4, 11, 22 and 37", "20th")
u = [4, 11, 22, 37]
while len(u) < 20: u.append(2 * u[-1] - u[-2] + 4)
assert u[2] - 2 * u[1] + u[0] == 4 and u[3] - 2 * u[2] + u[1] == 4
numeric(22, u[19], [7 * 20 - 3, 2 * 400 + 1, 2 * 400 + 2 * 20 + 1, 4 * 400 + 20 + 1])
# 23 similar solids
has(23, "320 ml", "1080 ml", "120")
k = (1080 / 320) ** (1 / 3)
numeric(23, 120 * k ** 2, [float(round(120 / k ** 2)), 120 * k, float(round(120 * sqrt(1080 / 320), -1)), 120 * 1080 / 320])
# 24 line and circle: find the integer points by search
has(24, "y = x + 3", "x^2 + y^2 = 29")
pts = [(t, t + 3) for t in range(-10, 11) if t * t + (t + 3) ** 2 == 29]
assert len(pts) == 2
(x1, y1), (x2, y2) = pts
PQ = dist(pts[0], pts[1])
numeric(24, PQ, [abs(x1 + x2), sqrt(abs(x2 - x1) + abs(y2 - y1)), abs(x1 + x2) * sqrt(2), abs(x2 - x1), sqrt(7 ** 2 + 3 ** 2),
                 abs(x2 - x1) + abs(y2 - y1), PQ ** 2])
# 25 segment: area between chord and arc by numerical integration
has(25, "radius 6 cm", r"60^\circ")
n = 200000; half = 6 * sin(radians(30)); chord = 6 * cos(radians(30))
seg = sum((sqrt(36 - (-half + (i + 0.5) * 2 * half / n) ** 2) - chord) * 2 * half / n for i in range(n))
assert isclose(seg, 6 * pi - 9 * sqrt(3), rel_tol=1e-8)
numeric(25, 6 * pi - 9 * sqrt(3), [6 * pi - 18, 9 * sqrt(3), 6 * pi, 6 * pi + 9 * sqrt(3)])
# 26 two right triangles: solve BD - CD = 4 by bisection
has(26, r"30^\circ", r"45^\circ", "BC = 4")
lo, hi = 0.0, 100.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mid / tan(radians(30)) - mid / tan(radians(45)) < 4 else (lo, mid)
numeric(26, lo, [2 * (sqrt(3) - 1), 4 * sin(radians(30)), 4 * tan(radians(30)), 4 * sin(radians(60)), 4.0, 4 * (sqrt(3) + 1)])
# 27 vectors with two independent vectors
has(27, "AP : PB = 2 : 3", "midpoint of \\(OP\\)")
def right_vector(o):
    # the option is linear in a and b: compare both coefficients
    m = lambda a, b: val(o, a=a, b=b)
    OP = (1 - F(2, 5), F(2, 5))                 # coefficients of a and b
    AM = (OP[0] / 2 - 1, OP[1] / 2)
    return isclose(m(1, 0), float(AM[0]), abs_tol=1e-12) and isclose(m(0, 1), float(AM[1]), abs_tol=1e-12)
symbolic(27, right_vector)

# ---- rules for the whole module
assert sorted(answers) == list(range(1, 28)), "every question solved"
assert len(re.findall(r"^Q: \[1 mark\]", text, re.M)) == 27
keys = "".join("ABCDEFGH"[k] for _, _, k in Q)
count = Counter(keys)
assert all(4 <= count[l] <= 6 for l in "ABCDE") and all(count[l] <= 3 for l in "FGH"), count
assert not re.search(r"(.)\1\1", keys), "a run of three " + keys
assert text.count("<figure") <= 8
assert text.count("<figcaption>Not to scale.</figcaption>") == 6
print("ok", keys, " ".join(f"{l}{count[l]}" for l in sorted(count)))
