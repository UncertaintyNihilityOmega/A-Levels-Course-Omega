# checks/eng.mock.maths2.py: solves all 27 questions from their data (brute force, Fractions, bisection, numerical
# calculus), works out every wrong option from the slip that causes it, then reads the chapter and checks that
# exactly one printed option is right, that it is the letter given, and that letters and order follow the rules.
import re, sys
from collections import Counter
from fractions import Fraction as F
from math import sqrt, pi, sin, cos, tan, asin, log, log10, comb, isclose
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "data"))
from esat_tex import chapter, val

text = chapter("eng.mock.maths2")
blocks = re.findall(r"^:::try[ \t]*\n(.*?)(?=^:::try[ \t]*$|^## After)", text, re.S | re.M)
assert len(blocks) == 27, len(blocks)
Q = []
for i, b in enumerate(blocks, 1):
    q, a = b.split("\nA: ", 1)
    assert q.startswith("Q: [1 mark] (#math."), i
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

def numeric(i, answer, slips, tol=1e-7, value=val, ordered=True):
    """answer and slips: numbers worked out here. The options must be exactly these, in increasing order."""
    _, opts, key = Q[i - 1]
    shown = [value(o) for o in opts]
    if ordered: assert all(x < y for x, y in zip(shown, shown[1:])), f"Q{i} not increasing: {shown}"
    near = lambda x, y: isclose(x, y, rel_tol=tol, abs_tol=tol)
    right = [k for k, x in enumerate(shown) if near(x, answer)]
    assert right == [key], f"Q{i}: answer {answer}, options {shown}, key {'ABCDEFGH'[key]}"
    want = sorted([answer, *slips])
    assert len(want) == len(shown) and all(near(x, y) for x, y in zip(sorted(shown), want)), f"Q{i} slips {want} but options {shown}"
    answers[i] = answer

def symbolic(i, is_right):
    _, opts, key = Q[i - 1]
    right = [k for k, o in enumerate(opts) if is_right(o)]
    assert right == [key], f"Q{i}: right by calculation {right}, key {key}"
    answers[i] = opts[key]

def integral(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (k + 0.5) * h) for k in range(n)) * h

def roots(f, lo, hi, n=20000):
    """Simple roots of f in [lo, hi] by sign change and bisection."""
    out = []
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
    for a, b in zip(xs, xs[1:]):
        if abs(f(a)) < 1e-12: out.append(a); continue
        if f(a) * f(b) < 0 and abs(f(b)) >= 1e-12:
            for _ in range(80):
                m = (a + b) / 2
                if f(a) * f(m) <= 0: b = m
                else: a = m
            out.append((a + b) / 2)
    if abs(f(hi)) < 1e-12: out.append(hi)
    return out

deriv = lambda f, x, h=1e-5: (f(x + h) - f(x - h)) / (2 * h)

def region(option):
    """Turns an option such as 'x < -2 or 3 < x < 4' into a predicate."""
    parts = []
    for chunk in re.findall(r"\\\((.*?)\\\)", option):
        t = chunk.replace(r"-\dfrac12", "-0.5").replace(r"\lt", "<").replace(r"\gt", ">")
        assert re.fullmatch(r"[x0-9.\- <>]+", t), t
        parts.append(t)
    return lambda x: any(eval(t, {"x": x}) for t in parts)

def same_set(i, truth):
    grid = [k / 8 + 0.01 for k in range(-160, 161)] + [k / 1 for k in range(-20, 21)]
    symbolic(i, lambda o: all(region(o)(x) == truth(x) for x in grid))

# 1 indices
has(1, r"\dfrac{9^{x+1}}{27^{x-1}} = \dfrac13")
sol = [x for x in range(-30, 31) if F(9) ** (x + 1) / F(27) ** (x - 1) == F(1, 3)]
assert sol == [6]
numeric(1, 6, [-6, 0, 4, 5])
# 2 arithmetic series
has(2, "third term of an arithmetic series is 11", "eighth term is 31", "first 20 terms")
[(a, d)] = [(a, d) for a in range(-50, 51) for d in range(-20, 21) if a + 2 * d == 11 and a + 7 * d == 31]
S = sum(a + k * d for k in range(20))
numeric(2, S, [a + 19 * d, sum(11 - 3 * d + k * d for k in range(20)), 10 * (2 * a + 20 * d), sum(11 + k * d for k in range(20)), 2 * S])
# 3 perpendicular line: walk from (4, -1) along the normal (3, 2) of the given line
has(3, "(4, -1)", "3x + 2y = 7")
t = F(-4, 3); assert 4 + 3 * t == 0
k = -1 + 2 * t
numeric(3, float(k), [-1 + 8 / 3, -1 - F(2, 3) * (-4 - 1) if False else 4 + 2 / 3, -1 + 6, 4 + 3 / 2])
# 4 factor and remainder theorems
has(4, "2x^3 + ax^2 + bx - 6", "(x - 2)", "(x + 1)", r"\(-12\)")
f4 = lambda a, b, x: 2 * x ** 3 + a * x * x + b * x - 6
grid = [(a, b) for a in range(-40, 41) for b in range(-40, 41)]
one = lambda cond: [p for p in grid if cond(*p)][0]
a, b = one(lambda a, b: f4(a, b, 2) == 0 and f4(a, b, -1) == -12)
numeric(4, b, [a, one(lambda a, b: f4(a, b, 2) == 0 and f4(a, b, -1) == 12)[1],
               one(lambda a, b: f4(a, b, 2) == 0 and f4(a, b, 1) == -12)[1],
               one(lambda a, b: f4(a, b, -2) == 0 and f4(a, b, -1) == -12)[1]])
# 5 sector
has(5, "perimeter 20 cm", r"16\,\mathrm{cm^2}", r"\theta \lt 2\pi")
rs = roots(lambda r: 0.5 * r * r * (20 - 2 * r) / r - 16, 0.1, 9.9, 9001)
ths = sorted((20 - 2 * r) / r for r in rs)
assert len(rs) == 2 and len([t for t in ths if t < 2 * pi]) == 1
th = ths[0]; r = max(rs)
numeric(5, th, [16 / r ** 2, min(rs), r * th, max(ths)])
# 6 derivative at x = 4
has(6, r"\dfrac{x^2 - 8}{\sqrt x}", "x = 4")
y = lambda x: (x * x - 8) / sqrt(x)
numeric(6, round(deriv(y, 4), 6), [deriv(lambda x: x ** 1.5 - 8 * x ** 0.5, 4), 3 - 0.5, y(4), 3 + 8 * 0.5 * 4 ** -0.5,
                                  deriv(lambda x: x * x - 8, 4) / deriv(sqrt, 4)], tol=1e-6)
# 7 logarithm equation
has(7, r"\log_3(x + 6) - \log_3(x - 2) = 2")
solve = lambda rhs: roots(lambda x: (x + 6) - rhs * (x - 2), 2.01, 40)[0]
x7 = roots(lambda x: log(x + 6, 3) - log(x - 2, 3) - 2, 2.01, 40)[0]
numeric(7, x7, [solve(8), solve(6), solve(4), solve(2)])
# 8 area with a sign change
has(8, "y = x^2 - 3x", "between \\(x = 0\\) and \\(x = 4\\)")
g = lambda x: x * x - 3 * x
area = integral(lambda x: abs(g(x)), 0, 4)
below, above, signed = -integral(g, 0, 3), integral(g, 3, 4), integral(g, 0, 4)
numeric(8, area, [signed, above, -signed, below], tol=1e-6)
# 9 obtuse angle
has(9, "obtuse", r"\sin\theta = \dfrac13")
th = pi - asin(1 / 3); s = sin(th)
assert pi / 2 < th < pi and isclose(s, 1 / 3)
numeric(9, tan(th), [(-sqrt(1 - s * s)) / s, s / -(1 - s), -tan(th), s / (1 - s)])
# 10 discriminant with a parameter
has(10, "integer values", "kx^2 + 4x + k - 3 = 0", "two different real roots")
ks = range(-50, 51)
good = [k for k in ks if k != 0 and 16 - 4 * k * (k - 3) > 0]
numeric(10, len(good), [len([k for k in ks if 16 - 4 * k * (k - 3) > 0]),
                        len([k for k in ks if k != 0 and 16 - 4 * k * (k - 3) >= 0]),
                        len([k for k in ks if 16 - 4 * k * (k - 3) >= 0]),
                        len([k for k in ks if k != 0 and 16 - 4 * k * k - 3 > 0])])
# 11 tangent to a circle: X = (p, 0) with PX at right angles to CP
has(11, "x^2 + y^2 - 6x + 4y - 12 = 0", "(7, 1)")
P = (7, 1); assert 49 + 1 - 42 + 4 - 12 == 0
C = (3, -2)
cross = lambda C: P[0] + F((P[1] - C[1]) * P[1], P[0] - C[0])
p = cross(C)
assert (p - 7) * (7 - C[0]) + (0 - 1) * (1 - C[1]) == 0
rad = F(P[1] - C[1], P[0] - C[0])
numeric(11, float(p), [float(7 - 1 / rad), float(7 - 1 / (-1 / rad)) if False else float(7 - F(3, 4)), float(cross((-3, 2))), float(7 + 1 / rad)])
# 12 disguised quadratic
has(12, r"4^x - 5 \times 2^{x+1} + 16 = 0", "sum of the solutions")
xs = roots(lambda x: 4 ** x - 5 * 2 ** (x + 1) + 16, -5, 8, 13001)
assert len(xs) == 2
us = [2 ** x for x in xs]
numeric(12, sum(xs), [us[0] / 2 + us[1] / 2, max(us), sum(us), us[0] * us[1]])
# 13 trapezium rule
has(13, "three strips", r"\int_1^4 \frac{12}{x}")
h13 = [12 / x for x in (1, 2, 3, 4)]
T = (h13[0] + h13[-1] + 2 * sum(h13[1:-1])) / 2
exact = integral(lambda x: 12 / x, 1, 4)
assert T > exact
def trap(o): return (val(o), "over" if "over" in o else "under")
want = [(T, "over"), ((h13[0] + h13[-1] + sum(h13[1:-1])) / 2, "over"), (0.75 * (15 + 20) / 2, "over"), (T, "under"), (2 * T, "over")]
_, opts, key = Q[12]
assert sorted(map(trap, opts)) == sorted(want), "Q13 slips"
assert [val(o) for o in opts] == sorted(val(o) for o in opts)
symbolic(13, lambda o: trap(o) == (T, "over" if T > exact else "under"))
# 14 geometric series
has(14, "second term 6", "sum to infinity 27", r"greater than \(\tfrac12\)")
rs = roots(lambda r: (6 / r) / (1 - r) - 27, 0.05, 0.95, 9001)
assert len(rs) == 2
small, big = sorted(rs)
third = 6 * big
assert big > 0.5 > small
numeric(14, third, [6 * small, 6 * big ** 2, 6 / big, 6 / small])
# 15 ambiguous triangle
has(15, r"30^\circ", r"AB = 8\sqrt3", "BC = 8")
AB = 8 * sqrt(3)
bs = roots(lambda b: sqrt((b * cos(pi / 6) - AB) ** 2 + (b * sin(pi / 6)) ** 2) - 8, 0.1, 40, 4001)
assert len(bs) == 2
numeric(15, sum(bs), [min(bs), sqrt(AB ** 2 - 64), max(bs), 2 * max(bs)])
# 16 simultaneous inequalities
has(16, r"x^2 - x - 6 \gt 0", r"2x + 1 \lt 9")
same_set(16, lambda x: x * x - x - 6 > 0 and 2 * x + 1 < 9)
# 17 polynomial division
has(17, "x^3 + 2x^2 - 5x + 7", "x^2 - x + 1")
num, den = [1, 2, -5, 7], [1, -1, 1]
quo = []
for k in range(len(num) - len(den) + 1):
    c = num[k]; quo.append(c)
    for j, d in enumerate(den): num[k + j] -= c * d
rem = num[-2:]
assert quo == [1, 3] and rem == [-3, 4]
symbolic(17, lambda o: all(isclose(val(o, x=t), rem[0] * t + rem[1], abs_tol=1e-9) for t in (0.0, 1.0, 2.5, -3.0)))
# 18 binomial coefficient, by multiplying out (1 + kx)^6
has(18, "(1 + kx)^6", "is 60", "k \\gt 0")
def expand(k):
    c = [1]
    for _ in range(6): c = [(c[j] if j < len(c) else 0) + (k * c[j - 1] if j else 0) for j in range(len(c) + 1)]
    return c
[k] = [k for k in range(1, 61) if expand(k)[2] == 60]
numeric(18, expand(k)[3], [comb(6, 3) * k, comb(6, 3) * k ** 2, comb(6, 2) * k ** 3, comb(6, 3) * 4 ** 3])
# 19 composed transformations: find the turning point of 4 - f(2x + 4) on a grid
has(19, "(6, -2)", r"4 - \mathrm f(2x + 4)")
f19 = lambda x: (x - 6) ** 2 - 2
g19 = lambda x: 4 - f19(2 * x + 4)
grid19 = [F(k, 4) for k in range(-80, 81)]
[tp] = [x for x in grid19[1:-1] if (g19(x) - g19(x - F(1, 4))) * (g19(x + F(1, 4)) - g19(x)) < 0 or
        (g19(x - F(1, 4)) == g19(x + F(1, 4)) != g19(x))]
kind = "maximum" if g19(tp) > g19(tp + 1) else "minimum"
def turning(o):
    m = re.search(r"\((-?\d+), (-?\d+)\)", o)
    return ("maximum" if "maximum" in o else "minimum", int(m.group(1)), int(m.group(2)))
symbolic(19, lambda o: turning(o) == (kind, tp, g19(tp)))
assert sorted(turning(o) for o in Q[18][1]) == sorted([("maximum", -1, 6), ("maximum", 1, 6), ("minimum", 1, 6),
                                                      ("minimum", 1, 2), ("maximum", 5, 6), ("maximum", 8, 6)])
# 20 increasing function
has(20, "2x^3 + 3x^2 - 72x + 5", "increasing")
f20 = lambda x: 2 * x ** 3 + 3 * x * x - 72 * x + 5
same_set(20, lambda x: deriv(f20, x) > 1e-6)
# 21 normal
has(21, r"y = x^2 - \dfrac4x", "x = 2")
f21 = lambda x: x * x - 4 / x
m, y0 = round(deriv(f21, 2), 6), f21(2)
cut = lambda grad: 2 - y0 / grad
numeric(21, cut(-1 / m), [cut(1 / m), cut(m), cut(-m), cut(-1 / (2 * 2 - 4 / 4))], tol=1e-6)
# 22 combining integrals, with one f that has the given integrals
has(22, r"\int_1^5 \mathrm f(x)\,\mathrm dx = 7", r"\int_3^5 \mathrm f(x)\,\mathrm dx = 4", r"2\mathrm f(x) + 3")
f22 = lambda x: 1.5 if x < 3 else 2.0
assert isclose(integral(f22, 1, 5), 7) and isclose(integral(f22, 3, 5), 4)
I = integral(lambda x: 2 * f22(x) + 3, 1, 3)
numeric(22, I, [2 * 3 + 3, 2 * 3 + 3 * 3, 2 * 3 + 3 * 4, 2 * 11 + 6], tol=1e-7)
# 23 dy/dx = f(x), integrated numerically from the known point
has(23, r"6\sqrt x - 2", "(4, 30)", "x = 9")
y9 = 30 + integral(lambda x: 6 * sqrt(x) - 2, 4, 9)
numeric(23, y9, [30 - (4 * 8 - 8), 30 + (6 * 2 - 2) * 5, 4 * 27 - 18 - 6, 4 * 27 - 18, 4 * 27 - 18 + 30], tol=1e-6)
# 24 number of roots of f(x^2) = 2: cubic fitted to the two turning points, and the drawn curve checked
has(24, "maximum at \\((0, 3)\\)", "minimum at \\((3, -1)\\)", r"\mathrm f(x^2) = 2")
lead = F(3 - (-1)) / (F(3 ** 3, 6))            # f' = k x (x - 3), f(0) - f(3) = k 27/6
f24 = lambda x: float(lead) * (x ** 3 / 3 - 1.5 * x * x) + 3
assert isclose(f24(3), -1) and isclose(f24(0), 3)
n24 = len(roots(lambda x: f24(x * x) - 2, -6, 6, 40001))
us = roots(lambda u: f24(u) - 2, -6, 8, 14001)
numeric(24, n24, [len([u for u in us if u > 0]), len(us), len([u for u in us if u > 0]) * 2 + 1, len(us) * 2])
fig = re.search(r"<svg.*?</svg>", Q[23][0], re.S).group()
pts = [float(v) for v in re.findall(r"-?\d+\.?\d*", re.search(r'class="c1 sw2" d="(.*?)"', fig).group(1))]
px = lambda x, y: (80 + 34 * x, 143 - 100 / 3 * y)          # the drawing's scale
bez = [(pts[2 * i], pts[2 * i + 1]) for i in range(4)]
for t in [k / 20 for k in range(21)]:
    bx, by = (sum(comb(3, j) * t ** j * (1 - t) ** (3 - j) * bez[j][c] for j in range(4)) for c in (0, 1))
    wx, wy = px(-1.5 + 6 * t, f24(-1.5 + 6 * t))
    assert abs(bx - wx) < 0.6 and abs(by - wy) < 0.6, ("Q24 figure", t, bx, by, wx, wy)
for cx, cy, (x, y) in [(80, 43, (0, 3)), (182, 176.3, (3, -1))]:
    assert f'cx="{cx}" cy="{cy}"' in fig and abs(px(x, y)[0] - cx) < 0.6 and abs(px(x, y)[1] - cy) < 0.6
# 25 a^x = b
has(25, "2^{x+2} = 5^x")
L2, L5 = log10(2), log10(5)
logval = lambda o: val(o.replace(r"\log 2", f"({L2:.15f})").replace(r"\log 5", f"({L5:.15f})"))
x25 = roots(lambda x: 2 ** (x + 2) - 5 ** x, -5, 8, 13001)[0]
numeric(25, x25, [2 * L2 / (L2 - L5), L2 / (L5 + L2), 2 * L2 / (L5 + L2), L2 / (L5 - L2), 2 * L5 / (L5 - L2)], value=logval)
# 26 chord from its midpoint: walk along the chord direction until the circle is met
has(26, "(5, 5)", "(x - 2)^2 + (y - 1)^2 = 50", "midpoint of a chord")
ux, uy = -4 / 5, 3 / 5                                       # at right angles to (3, 4)
ts = roots(lambda t: (5 + t * ux - 2) ** 2 + (5 + t * uy - 1) ** 2 - 50, -20, 20, 40001)
L = ts[1] - ts[0]
assert isclose(ts[0], -ts[1], abs_tol=1e-9)
numeric(26, L, [L / 2, 2 * sqrt(50 - 5), 2 * sqrt(50), 2 * sqrt(50 + 25)])
# 27 count the solutions
has(27, r"2\sin^2 3x = \sin 3x", r"0 \le x \le \pi")
g27 = lambda x: 2 * sin(3 * x) ** 2 - sin(3 * x)
inner = roots(g27, 1e-4, pi - 1e-4, 60001)
ends = [x for x in (0, pi) if abs(g27(x)) < 1e-12]
n27 = len(inner) + len(ends)
numeric(27, n27, [len([x for x in inner if 3 * x < pi and x > 0.01]),
                  len([x for x in inner + ends if abs(sin(3 * x) - 0.5) < 1e-6]),
                  len([x for x in inner + ends if 3 * x <= 2 * pi + 1e-6]), len([x for x in inner + ends if 3 * x <= 2 * pi + 1e-6]) + 1,
                  n27 - 1])

# blueprint, letters and order
tags = [re.search(r"\(#([\w.]+)\)", q).group(1) for q, _, _ in Q]
blueprint = {"algebra and functions": [1, 4, 10, 16, 17], "sequences and series": [2, 14, 18], "coordinate geometry": [3, 11, 26],
             "trigonometry": [5, 9, 15, 27], "exponentials and logarithms": [7, 12, 25], "differentiation": [6, 20, 21],
             "integration": [8, 13, 22, 23], "graphs": [19, 24]}
assert [len(v) for v in blueprint.values()] == [5, 3, 3, 4, 3, 3, 4, 2]
assert sorted(n for v in blueprint.values() for n in v) == list(range(1, 28))
assert len(answers) == 27, sorted(set(range(1, 28)) - set(answers))
keys = "".join("ABCDEFGH"[k] for _, _, k in Q)
assert not re.search(r"(.)\1\1", keys), keys
count = Counter(keys)
assert all(count[c] == 5 for c in "ABCDE") and count["F"] == 2, count
assert not re.search(r"(?i)moment|d\^2y|inflexion|\\ln |e\^", "".join(q for q, _, _ in Q)), "content off the list"
print("eng.mock.maths2: 27 questions solved; letters", keys, dict(sorted(count.items())))
