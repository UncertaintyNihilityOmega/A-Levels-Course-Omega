# checks/eng.mock.eduqas1.py: recomputes every number in the mock and checks the marks and figures
import os, re, sys, runpy
from math import pi, sqrt, log10, floor, isclose
HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = open(os.path.join(HERE, "..", "chapters", "eng.mock.eduqas1.md"), encoding="utf-8").read()
def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def has(s): assert s in TEXT, f"chapter does not say: {s}"
E24 = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91]
ALL = [v * 10 ** k / 10 for v in E24 for k in range(0, 7)]
def below(x): return max(v for v in ALL if v <= x)
def above(x): return min(v for v in ALL if v >= x)
def par(a, b): return a * b / (a + b)

# Q1 divider
v = 12 * 15 / 45; eq("1a", v, 4.0)
rth = par(30, 15); eq("1b", rth, 10)
vl = v * 40 / (rth + 40); eq("1c", vl, 3.2); eq("1c alt", 12 * par(15, 40) / (30 + par(15, 40)), 3.2); eq("1c 10.9", par(15, 40), 10.9, .05)
eq("1d mW", (12 - vl) ** 2 / 30000 * 1000, 2.58, .005)

# Q2 zener
i = 24 + 6.0; eq("2b I", i, 30)
rmax = (11 - 7.5) / (i / 1000); eq("2b R", rmax, 117, .5); r = below(rmax); eq("2b E24", r, 110)
imax = (16 - 7.5) / r; eq("2c I", imax * 1000, 77.3, .05)
pr, pz = (16 - 7.5) ** 2 / r, 7.5 * imax
eq("2c PR", pr, 0.66, .005); eq("2c PZ", pz, 0.58, .005)
assert 0.5 < pr < 1 and 0.4 < pz < 1.3
eq("2c 100 PR", 8.5 ** 2 / 100, 0.72, .005); eq("2c 100 PZ", 7.5 * 8.5 / 100, 0.64, .005)
eq("2d", (11 - 7.5) / r * 1000, 32, .5); assert 45 > (11 - 7.5) / r * 1000

# Q3 switch
ic = (24 - 0.2) / 160; eq("3a", ic * 1000, 149, .5); eq("3b Ic", ic * 1000, 148.75, 1e-6)
ib = ic / 80; eq("3b Ib", ib * 1000, 1.86, .005); eq("3b 3Ib", 3 * ib * 1000, 5.58, .005)
rb = (3.3 - 0.7) / (3 * ib); eq("3b R", rb, 466, .5); eq("3b E24", below(rb), 430)
assert below((3.3 - 0.7) / (3 * 24 / 160 / 80)) == 430   # the 150 mA route picks the same resistor
eq("3b check", 2.6 / 430 * 1000, 6.05, .005); assert 3 * ib < 2.6 / 430 < 0.020
eq("3d clamp", 24 + 0.7, 24.7)
eq("3e Id", 0.25 * (3.3 - 3) * 1000, 75, 1e-6); eq("3e need", 24 / 160 * 1000, 150, 1e-9); eq("3e Vgs", 3 + 0.150 / 0.25, 3.6)
eq("3e drop", 24 - 0.075 * 160, 12)

# Q4 logic
def F(o, t, h, d): return int((o and (t or h)) or (not o and not d and t and h))
def S(o, t, h, d): return int((o and t) or (o and h) or (t and h and not d))
def nd(*a): return int(not all(a))
bits = [(o, t, h, d) for o in (0, 1) for t in (0, 1) for h in (0, 1) for d in (0, 1)]
assert all(F(*b) == S(*b) == nd(nd(b[0], b[1]), nd(b[0], b[2]), nd(b[1], b[2], nd(b[3], b[3]))) for b in bits)
gray = [(0, 0), (0, 1), (1, 1), (1, 0)]
grid = [[F(o, t, h, d) for h, d in gray] for o, t in gray]
assert grid == [[0, 0, 0, 0], [0, 0, 0, 1], [1, 1, 1, 1], [0, 0, 1, 1]], grid
rows = ["".join(map(str, b)) for b in bits if F(*b)]
assert rows == ["0110", "1010", "1011", "1100", "1101", "1110", "1111"], rows
for s_ in rows: has(s_)
for a in (0, 1):
    for b in (0, 1):
        q = int((not ((not a) or (not b))) or (a and not b) or ((not a) and b)); assert q == int(a or b)

# Q5 op-amp
rf = above((20 - 1) * 1.5 * 1000) / 1000; eq("5a min", 19 * 1.5, 28.5); eq("5a Rf", rf, 30); g = 1 + rf / 1.5; eq("5a G", g, 21)
eq("5c corner", 9 / g, 0.43, .005); eq("5d", g * 0.60, 12.6)
eq("5e kHz", 1.8e6 / g / 1000, 86, .5); eq("5f kHz", 0.60e6 / (2 * pi * 8.0) / 1000, 11.9, .05)

# Q6 comparator
eq("6a", 12 * 15 / 25, 7.2); eq("6b 30", 12 * 10 / (10 + 15), 4.8); eq("6b 60", 12 * 10 / (10 + 4.7), 8.2, .05)
assert 12 * 10 / 25 < 7.2 < 12 * 10 / 14.7
eq("6f R", (12 - 2.2) / 0.010, 980, 1e-6); eq("6f E24", above(980), 1000)

# Q7 conversion
eq("7a", 12 - 7.0, 5.0); eq("7b", 2 * 7.0, 14)
res = 3.2 / 2 ** 8; eq("7c mV", res * 1000, 12.5); eq("7c steps", 2.19 / res, 175.2, 1e-9); assert format(floor(2.19 / res), "08b") == "10101111"
eq("7d rate", 16000 * 8, 128000); eq("7d MB", 128000 * 180 / 8 / 1e6, 2.88)
assert [20 * 2, 20 * 4, 20 * 8] == [40, 80, 160]
eq("7e", -5.0 * 10 * (1 / 20 + 1 / 80), -3.125); has(r"-3.13\,\mathrm{V}")
assert 2 ** 8 - 1 == 255

# Q8 filter
R, C, f = 2700, 33e-9, 5000
xc = 1 / (2 * pi * f * C); eq("8a", xc, 965, .5)
z = sqrt(R * R + xc * xc); eq("8b Z", z / 1000, 2.87, .005); cur = 2.0 / z; eq("8b I", cur * 1000, 0.698, .0005)
eq("8c", cur * xc, 0.67, .005)
fb = 1 / (2 * pi * R * C); eq("8d kHz", fb / 1000, 1.79, .005); eq("8f", fb / 2, 890, 5)
eq("8e -3dB", -10 * log10(2), -3.01, .005)

# Q9 communications
loss = 9.0 * 3.0; eq("9a dB", loss, 27); p = 20e-3 * 10 ** (-loss / 10); eq("9a uW", p * 1e6, 40, .5); eq("9b", 10 * log10(p / 0.050e-6), 29.0, .05)
eq("9di", 6 * 3.4 + 5 * 0.60, 23.4); eq("9dii", 6 * 8000 * 8, 384000); eq("9dii B", 384000 / 2, 192000); assert 8000 >= 2 * 3400

# Q10 AM and FM
eq("10a", (8.0 - 2.0) / 10 * 100, 60); vc = (8.0 + 2.0) / 2; eq("10b c", vc, 5.0); eq("10b s", 0.6 * vc / 2, 1.5); eq("10b env", vc + 2 * 1.5, 8.0)
assert (900 - 4, 900 + 4) == (896, 904)
eq("10c", 2 * 4.0, 8)
L = 220e-6; c = 1 / (4 * pi * pi * 900e3 ** 2 * L); eq("10di pF", c * 1e12, 142, .5)
q = 2 * pi * 900e3 * L / 12; eq("10dii Q", q, 104, .5); bw = 900 / q; eq("10dii bw", bw, 8.7, .05); assert bw > 8
eq("10ei", 2 * (40 + 10), 100)

# Q11 instrumentation
eq("11a", 1000 * 2.1 * 600e-6, 1.26); eq("11b mV", 6.0 * 2.1 * 600e-6 / 4 * 1000, 1.89, 1e-9)
full = 6.0 * 2.1 * 1500e-6 / 4; eq("11c full", full * 1000, 4.725); eq("11c Gmax", 5.0 / full, 1058, .5)
rg = 2 * 47000 / (5.0 / full - 1); eq("11c Rg", rg, 88.9, .05); eq("11c E24", above(rg), 91)
G = 1 + 2 * 47000 / 91 * 10 / 10; eq("11c G", G, 1034, .5); eq("11c out", G * full, 4.89, .005); assert G * full < 5 < (1 + 94000 / 82) * full
def gray2bin(s):
    out = s[0]
    for g_ in s[1:]: out += str(int(out[-1]) ^ int(g_))
    return out
assert gray2bin("1110") == "1011" and int("1011", 2) == 11
eq("11f lo", 11 * 360 / 16, 247.5); eq("11f hi", 12 * 360 / 16, 270)

# marks: parts add up to each question, questions add up to the paper
body = TEXT.split(":::try\n")[1:]
assert len(body) == 11, len(body)
total = 0
for k, block in enumerate(body, 1):
    q, a = block.split("\nA: ", 1)
    a = a.split("\nNext:")[0]
    n_q = int(re.match(r"Q: \[(\d+) marks\]", q).group(1))
    parts = [int(m) for m in re.findall(r"\[(\d)\](?= \(quality|\s*(?:\n|$))", q)]
    assert sum(parts) == n_q, (k, parts, n_q)
    tokens = sum(int(m) for m in re.findall(r"\[D?[MAB]([1-9])(?: FT)?\]", a))
    assert tokens == n_q, (k, "scheme", tokens, n_q)
    total += n_q
eq("total marks", total, 140)
assert "Marked in levels, up to 6 marks. [B6]" in body[8]
eq("2d", round(11 - 0.045 * 110), 6)

# every figure in the chapter is exactly what the generator prints (so its label check applies)
sys.path.insert(0, os.path.join(HERE, "..", "data"))
runpy.run_path(os.path.join(HERE, "..", "data", "eng.mock.eduqas1.figs.py"), run_name="gen")
import eng_circ
import io, contextlib
assert len(eng_circ.FIGS) == 13
for name, (fn, cap, cls) in eng_circ.FIGS.items():
    fig = fn()
    out = io.StringIO()
    with contextlib.redirect_stdout(out): fig.check(name)
    assert not out.getvalue(), out.getvalue()
    assert fig.svg(cap, cls) in TEXT, f"figure {name} in the chapter differs from the generator"
print("ok")
