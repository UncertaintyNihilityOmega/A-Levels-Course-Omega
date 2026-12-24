# checks/eng.university.py: recomputes every number in the chapter
import os, re
from math import sqrt, pi, sin, tan, isclose, exp
def sf(x, n=3): return float(f"{x:.{n}g}")
def eq(label, got, want, n=None):
    if n: got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"
g = 9.81

# ---- personal statement examples: the strong answers are each at least 350 characters and fit in 4000
src = open(os.path.join(os.path.dirname(__file__), "..", "chapters", "eng.university.md"), encoding="utf-8").read()
sec = src.split("## The personal statement", 1)[1].split("## Admissions tests", 1)[0]
quotes = [l[2:].strip() for l in sec.splitlines() if l.startswith("> ")]
assert len(quotes) == 5, len(quotes)
strong = [quotes[1], quotes[3], quotes[4]]
for q in strong: assert len(q) >= 350, (len(q), q[:40])
assert sum(len(q) for q in strong) <= 4000

# ESAT timing
eq("per question", 40 * 60 / 27, 89, 2)

# problem 1: rope
W = 80 * g; eq("W", W, 785, 3)
A = W / 90; eq("A static", A, 8.72, 3); eq("d static", sqrt(4 * A / pi), 3.33, 3)
F = 2 * W * (4 + 2) / 2; eq("F fall", F, 4710, 3); eq("six times", F / W, 6)
Fd = 3 * F; eq("design F", Fd / 1000, 14.1, 3)
Ad = Fd / 90; eq("A design", Ad, 157, 3); eq("d design", sqrt(4 * Ad / pi), 14.1, 3)
Fs = 2 * W * 4.2 / 0.2; eq("stiff F", Fs / 1000, 33, 2); eq("42 times", Fs / W, 42, 2)

# problem 2: diving board
W2 = 70 * g; eq("W2", W2, 687, 3)
RB = W2 * 4.8 / 1.6; eq("RB", RB, 2060, 3); RA = RB - W2; eq("RA", RA, 1373, 4)
eq("M_B", W2 * 3.2, 2197, 4)
eq("deflection ratio", (2.8 / 3.2) ** 2, 0.766, 3); eq("less", round(100 * (1 - (2.8 / 3.2) ** 2)), 23)
eq("freq ratio", 3.2 / 2.8, 1.14, 3); eq("a+l", 2.8 + 2.0, 4.8)

# problem 3: turbine
area = pi * 80 ** 2; eq("area", area, 20100, 3)
m = 1.2 * area * 10; eq("mass flow", m, 241000, 3)
P = 0.5 * m * 10 ** 2; eq("P wind", P / 1e6, 12.1, 3)
eq("betz", 16 / 27, 0.59, 2); eq("P betz", P * 16 / 27 / 1e6, 7.1, 2); eq("P real", P * 0.45 / 1e6, 5.4, 2)
eq("half speed", 5.4 / 8, 0.68, 2); assert 1300 / 5.4 > 100

# problem 4: sin x / x, turning points where tan x = x
def root(a, b):
    f = lambda x: x * __import__("math").cos(x) - sin(x)
    for _ in range(100):
        c = (a + b) / 2
        if f(a) * f(c) <= 0: b = c
        else: a = c
    return (a + b) / 2
x1, x2, x3, x4 = root(3.5, 5), root(7, 8.5), root(10, 11.5), root(13, 14.6)
eq("x1", x1, 4.49, 3); eq("y1", sin(x1) / x1, -0.217, 3)
eq("x2", x2, 7.73, 3); y2 = sin(x2) / x2; y4 = sin(x4) / x4
eq("y2", y2, 0.128, 3); eq("y4", y4, 0.0709, 3)
eq("ratio 1", 1 / y2, 7.8, 2); eq("ratio 2", y2 / y4, 1.8, 2)

# problem 5: shapes
eq("diag", sqrt(2), 1.41, 3)
eq("circle area", 1 / (4 * pi), 0.0796, 3); eq("square area", 0.25 ** 2, 0.0625); eq("79%", round(100 * 0.0625 * 4 * pi), 79)
eq("hoop", 1.0 * 100 / 5, 20)
M = 1.0 * 200 ** 2 / 12; eq("M", M, 3330, 3); Z = 5 ** 2 / 6; eq("Z", Z, 4.17, 3)
eq("bend", M / Z, 800); eq("forty", M / Z / 20, 40)

# problem 6: tank
At = pi * 1.0 ** 2 / 4; a = pi * 0.025 ** 2 / 4
eq("At", At, 0.785, 3); eq("a", a, 4.91e-4, 3)
v = sqrt(2 * g * 0.8); eq("v", v, 3.96, 3)
Q = 0.6 * a * v; eq("Q", Q, 1.17e-3, 3); eq("litres", At * 0.8 * 1000, 628, 3); eq("const t", At * 0.8 / Q, 538, 3)
k = 0.6 * a * sqrt(2 * g) / At; eq("k", k, 1.66e-3, 3)
t = 2 * sqrt(0.8) / k; eq("t", t, 1080, 3); eq("min", t / 60, 18, 2); eq("twice", t / (At * 0.8 / Q), 2)
th = 2 * (sqrt(0.8) - sqrt(0.4)) / k; eq("half", th, 315, 3); eq("rest", t - th, 762, 3); assert t - th > 2 * th
eq("wide hole", t / 4, 269, 3)
# plot constants
eq("plot sqrt h0", sqrt(0.8), 0.8944, 4); eq("plot k/2 per min", k * 60 / 2, 0.04983, 4); eq("plot line", 0.8 / (At * 0.8 / Q / 60), 0.0891, 3)

# online test question
r0 = 0.03 * 1200; eq("rejects", r0, 36); eq("after", r0 * 2 / 3, 24); eq("output", 1200 * 1.10, 1320)
eq("good", 1320 - 24, 1296); eq("rate", 24 / 1320 * 100, 1.8, 2)
# think-aloud example
eq("foot", 70 * g, 690, 2); eq("weak", 70 * g, 700, 1)
# overhang tip deflection Pa^2(a + l)/(3EI): unit-load integration, then stiffness and frequency
def tip(a, l, n=2000):
    back = sum((a * (i + 0.5) / n) ** 2 for i in range(n)) * l / n
    over = sum((a * (i + 0.5) / n) ** 2 for i in range(n)) * a / n
    return back + over
eq("overhang formula", tip(3.2, 1.6), 16.38, 4); eq("formula value", 3.2 ** 2 * 4.8 / 3, 16.38, 4)
eq("freq from stiffness", sqrt(tip(3.2, 1.6) / tip(2.8, 2.0)), 1.14, 3)
print("ok")
