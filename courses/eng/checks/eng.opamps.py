# checks/eng.opamps.py: recomputes every number in the chapter
from math import isclose, sqrt, pi, log10, atan, degrees

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
db = lambda r: 20 * log10(r)

# warm-up
eq("w1", sf(9 * 10 / 32, 2), 2.8); eq("w2", log10(1000) + log10(0.01), 1); eq("w3", sf(1 / (2 * pi * 1000 * 100e-9) / 1000), 1.59)
eq("linear range", 12 / 2e5, 60e-6)
# comparator
eq("ref", 9 * 10 / 20, 4.5); eq("8C", 9 * 22 / 44, 4.5); eq("3C", sf(9 * 29 / 51, 2), 5.1); eq("12C", 9 * 18 / 40, 4.05); eq("led", sf((9 - 2 - 0.7) / 470 * 1000), 13.4)
# amplifiers
eq("inv", -100 / 10 * 0.25, -2.5); eq("inv I", 0.25 / 10000, 25e-6); eq("thru", 25e-6 * 1e5, 2.5)
eq("mic inv", -100 / 4 * 0.01, -0.25); eq("mic noninv", 1 + 100 / 2, 51); eq("mic out", 51 * 0.01, 0.51); eq("mic bw", sf(1e6 / 51 / 1000), 19.6); assert abs(51 - 50) / 50 <= 0.02 + 1e-12
eq("mixer", sf(-(0.2 + 4.7 * 0.05 + 47 / 22 * 0.1), 2), -0.65); eq("g3", sf(47 / 22), 2.14)
eq("diff", 10 * (2.53 - 2.50), 0.30, 1e-9)
# bridge
dR = 120 * 2.1 * 500e-6; eq("dR", dR, 0.126); v = 5 * 2.1 * 500e-6 / 4; eq("bridge", sf(v * 1000), 1.31); eq("amp200", sf(v * 200, 2), 0.26)
eq("exact", sf(5 * (120.126 / 240.126 - 0.5) * 1000), 1.31); eq("rg", sf(200 / 199, 4), 1.005); eq("g201", 1 + 200 / 1.0, 201); eq("out201", sf(1.31e-3 * 201), 0.263) if False else None
eq("out201", sf(v * 201), 0.264); assert abs(201 / 200 - 1.005) < 1e-12
# saturation
eq("clip in", 9 / 10, 0.9)
# GBP
eq("one stage", sf(1e6 / 961 / 1000, 2), 1.0); eq("31sq", 31 * 31, 961); eq("bw31", sf(1e6 / 31 / 1000), 32.3)
a20 = 31 / sqrt(1 + (20000 / (1e6 / 31)) ** 2); eq("at20k", sf(a20), 26.3); eq("two", round(a20 ** 2), 694); eq("pct", round(100 * a20 ** 2 / 961), 72); assert a20 ** 2 / 961 > 1 / sqrt(2)
eq("combined", sf(sqrt(sqrt(2) - 1)  * 1e6 / 31 / 1000, 2), 21)
# slew
eq("sr", sf(2 * pi * 20000 * 10 / 1e6), 1.26); eq("fmax", sf(0.5e6 / (2 * pi * 10) / 1000), 7.96); eq("amp20", sf(0.5e6 / (2 * pi * 20000), 2), 4.0)
# widget try-it text
eq("w amp", 1.5 * 10, 15)
# schmitt
eq("ratio", 1 / (1.0 / 9.0) - 1, 8); eq("th", sf(9 * 10 / 92, 2), 0.98); eq("width", sf(2 * 9 * 10 / 92), 1.96)
# decibels
eq("sum", 20 - 6 + 14, 28); eq("vr", sf(10 ** (28 / 20)), 25.1); eq("pr", round(10 ** 2.8), 631); eq("cmrr", round(db(200 / 0.01)), 86)
eq("db2", round(db(2)), 6); eq("p2", round(10 * log10(2)), 3); eq("half", round(db(1 / sqrt(2))), -3)
# RC
g = lambda x: 1 / sqrt(1 + x * x)
eq("lp 0.1", sf(db(g(0.1)), 1), -0.04, 1e-12); eq("lp 1", round(db(g(1))), -3); eq("lp 10", round(db(g(10))), -20)
fb = 1 / (2 * pi * 1e4 * 1e-8); eq("fb", sf(fb / 1000), 1.59); r = 1e4 / fb; eq("r", sf(r), 6.28); eq("g10k", sf(g(r)), 0.157); eq("db10k", sf(db(g(r))), -16.1); eq("ph", round(degrees(atan(r))), 81); eq("dec", sf(log10(r), 2), 0.80)
R = 1 / (2 * pi * 150 * 100e-9); eq("R150", sf(R / 1000), 10.6); fb = 1 / (2 * pi * 11000 * 100e-9); eq("fb145", sf(fb), 145)
x = 50 / fb; hp = x / sqrt(1 + x * x); eq("x50", sf(x), 0.346, 5e-4); eq("hp", sf(hp), 0.327); eq("hpdb", sf(db(hp), 2), -9.7); y = 500 / fb; eq("hp500", sf(db(y / sqrt(1 + y * y)), 1), -0.3, 1e-12)
# active
eq("rf", 10 * 4.7, 47); eq("C", round(1 / (2 * pi * 47000 * 3400) * 1e12), 996); eq("fbA", sf(1 / (2 * pi * 47000 * 1e-9) / 1000), 3.39)
# LC
f0 = 1 / (2 * pi * sqrt(1e-3 * 100e-9)); eq("f0", sf(f0 / 1000), 15.9); eq("RD", 1e-3 / (5 * 100e-9), 2000, 1e-6); Q = 2 * pi * f0 * 1e-3 / 5; eq("Q", sf(Q, 2), 20); eq("bw", round(f0 / Q), 796); eq("Q2", sqrt(1e-3 / 100e-9) / 5, 20); eq("dB20", round(db(20)), 26); eq("f0x", sf(f0, 5), 15915)
# plot
gn = lambda f: 20 / sqrt(1 + 400 * (f / 15.9155 - 15.9155 / f) ** 2)
assert gn(15.55) > 14.14 > gn(15.4) and gn(16.3) > 14.14 > gn(16.4)
# spot error
eq("se", 1 + 91 / 10, 10.1); eq("se wrong", sf(9.1 * 1.2), 10.9); eq("se v", sf(10.1 * 1.2), 12.1)
# practice
eq("p1", -33 / 2.2 * -0.4, 6.0); eq("p2", (1 + 47 / 4.7) * 0.3, 3.3); eq("p3", -22 * (2 / 10 + 1.5 / 20), -6.05); eq("p5", 10 * (1.2 - 1.05), 1.5); eq("p6a", 3e6 / 100, 30000); eq("p6b", 3e6 / 1e5, 30)
eq("p7", round(13e6 / (2 * pi * 8) / 1000), 259); eq("p8", sf(10 * log10(1.5 / 0.002)), 28.8)
# exam practice
eq("e2", -200 / 10 * 0.15, -3.0)
b = 4.7 / 51.7; eq("e3 b", sf(b), 0.0909); eq("e3 t", sf(12 * b), 1.09); eq("e3 w", sf(24 * b), 2.18)
eq("e4 bw", 1e6 / 40, 25000); eq("e4 sr", sf(2 * pi * 15000 * 6 / 1e6, 2), 0.57)
fb = 1 / (2 * pi * 1e5 * 1.5e-9); eq("e5 fb", sf(fb / 1000), 1.06); eq("e5 g", sf(10 / sqrt(101)), 0.995); eq("e5 db", sf(db(10 / sqrt(101)), 1), -0.04, 1e-12)
eq("e6 v", 9 * 2.0 * 800e-6 / 4, 3.6e-3); eq("e6 g", 1.8 / 3.6e-3, 500, 1e-6); eq("e6 rg", sf(200 / 499), 0.401); eq("e6 g2", round(1 + 200 / 0.39), 514); eq("e6 o", sf((1 + 200 / 0.39) * 3.6e-3), 1.85)
f0 = 1 / (2 * pi * sqrt(2.2e-3 * 47e-9)); eq("e7 f", sf(f0 / 1000), 15.7); eq("e7 Q", sf(2 * pi * f0 * 2.2e-3 / 8), 27.0); eq("e7 bw", round(f0 / (2 * pi * f0 * 2.2e-3 / 8)), 579); eq("e7 f0", round(f0), 15652)
rd = 2.2e-3 / (8 * 47e-9); eq("e7 RD", sf(rd / 1000), 5.85); eq("e7 g", sf(rd / 470), 12.4); eq("e7 db", sf(db(rd / 470)), 21.9)
# stretch
eq("s1 vref", sf(4.5 * 190 / 180), 4.75); hw = 9 * 10 / 190; eq("s1 hw", sf(hw, 2), 0.47); eq("s1 hi", sf(4.5 + hw), 4.97); eq("s1 lo", sf(4.5 - hw), 4.03)
eq("s2", sf(sqrt(sqrt(2) - 1)), 0.644)
# quiz
eq("q2", -100 / 25, -4); eq("q4", 1e6 / 50, 20000); eq("q7", round(db(g(100))), -40); eq("q8", db(0.1), -20)
# added sections
eq("g-dark", 9 * 40 / 50, 7.2); eq("g-noon", sf(9 * 1 / 11, 2), 0.82); eq("sizes", 5 / 100, 0.05); eq("sizes2", 5 / 1e5, 50e-6); eq("load", sf(5 / 1000 + 50e-6), 0.00505)
cm = 11 * 101 / 111 - 10; eq("cm", sf(cm, 2), 0.0090); eq("hum", sf(cm * 1000, 2), 9.0)
eq("offset", 1000 * 2e-3, 2.0); eq("meet", 1e6 / 100, 10000)
eq("tab", sf(g(0.1)), 0.995); eq("ph01", round(degrees(atan(0.1))), 6); eq("ph10", round(degrees(atan(10))), 84); eq("ph100", round(degrees(atan(100))), 89); eq("g100", sf(g(100), 2), 0.010)
eq("geo", round(sqrt(100 * 1000)), 316)
fb = 1 / (2 * pi * 1e4 * 56e-9); eq("hp fb", round(fb), 284); fl = 1 / (2 * pi * 47000 * 1e-9)
h = lambda f: (f / fb) / sqrt(1 + (f / fb) ** 2); l = lambda f: 10 / sqrt(1 + (f / fl) ** 2)
eq("x1k", sf(1000 / fb), 3.52); eq("h1k", sf(h(1000)), 0.962); eq("y1k", sf(1000 / fl), 0.295); eq("l1k", sf(l(1000)), 9.59); eq("p1k", sf(h(1000) * l(1000)), 9.23); eq("p1kdb", sf(db(h(1000) * l(1000))), 19.3)
eq("h100", sf(h(100)), 0.332); eq("x100", sf(100 / fb), 0.352); eq("l100", sf(l(100)), 10.0); eq("p100", sf(h(100) * l(100)), 3.32); eq("p100db", sf(db(h(100) * l(100))), 10.4); eq("gap", round(19.3 - 10.4), 9)
eq("ni", sf(9 * 10 / 82, 2), 1.1); eq("ni2", 12 * 5.6 / 56, 1.2)
eq("hp80", sf(0.1 / sqrt(1.01)), 0.0995); eq("hp80db", sf(db(0.1 / sqrt(1.01))), -20.0); eq("hp8k", sf(10 / sqrt(101)), 0.995)
eq("chain", 40 - 6 + 26, 60); eq("chainV", 10 ** 3 * 2e-3, 2.0)
eq("RDQ", 20 ** 2 * 5, 2000)
print("ok")
# reader fix: two equal first-order stages
_x = sqrt(sqrt(2) - 1); eq("2stage x", sf(_x, 2), 0.64); eq("2stage limit", 1 / (1 + _x ** 2), 1 / sqrt(2))
eq("2stage kHz", sf(_x * 1000 / 31, 2), 21); eq("40dB", 10 ** (40 / 20), 100)

# specification audit: tone controls
from math import pi, sqrt, log10
C = 1 / (2 * pi * 20000 * 200); eq("bb c", sf(C * 1e9, 2), 40); assert 39 in [33, 36, 39, 43]
fb = 1 / (2 * pi * 20000 * 39e-9); eq("bb fb", sf(fb), 204)
g50 = 2 * sqrt(1 + (fb / 50) ** 2); eq("bb g50", sf(g50, 2), 8.4); eq("bb db", sf(20 * log10(g50)), 18.5); eq("bb flat db", round(20 * log10(2)), 6)
eq("bb max", (20 + 200) / 10, 22)
xc = 1 / (2 * pi * 50 * 39e-9); eq("bb xc", sf(xc / 1000, 2), 82)
zc = -1j * xc; g_rb = abs(20000 + 200000 * zc / (200000 + zc)) / 10000; assert abs(g_rb / g50 - 1) < 0.02, g_rb
assert abs(20000 + 200000 * (-1j / (2 * pi * 20 * 39e-9)) / (200000 - 1j / (2 * pi * 20 * 39e-9))) / 10000 / (2 * sqrt(1 + (fb / 20) ** 2)) < 0.96   # it matters at 20 Hz
C = 1 / (2 * pi * 22000 * 3000); eq("tb c", sf(C * 1e9), 2.41); ft = 1 / (2 * pi * 22000 * 2.4e-9); eq("tb fb", sf(ft / 1000), 3.01)
g = sqrt(1 + (12000 / ft) ** 2); eq("tb g", sf(g), 4.10); eq("tb db", sf(20 * log10(g)), 12.3)
# each control is 3 dB from flat at fb (figure and caption)
eq("3db", sf(10 * log10(2), 2), 3.0)
print("ok")
