# checks/eng.torsion.py: recomputes every number in the chapter from the data given in each question
from math import isclose, pi, sqrt, degrees, radians

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def eq(label, got, want, n=None):
    if n:
        got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"

G, E = 81000, 210000
J = lambda D, d=0: pi * (D ** 4 - d ** 4) / 32
I = lambda D, d=0: pi * (D ** 4 - d ** 4) / 64
A = lambda D, d=0: pi * (D ** 2 - d ** 2) / 4
om = lambda n: 2 * pi * n / 60
euler = lambda Em, Im, Le: pi ** 2 * Em * Im / Le ** 2

# warm-up
eq("w1", om(120), 12.6, 3); eq("w2", 40 / 81000, 4.9e-4, 2)

# eg1 drive shaft
j = J(20); eq("J", j, 15708, 5); eq("t", 150000 * 10 / j, 95.5, 3); th = 150000 * 1200 / (G * j); eq("th", th, 0.141, 3); eq("deg", degrees(th), 8.1, 2); eq("gam", 95.5 / G, 1.18e-3, 3); eq("chk", 1.18e-3 * 1200 / 10, 0.14, 2)
# eg2 screwdriver
j = J(6); eq("J", j, 127, 3); eq("t", 4000 * 3 / j, 94.3, 3); th = 4000 * 100 / (G * j); eq("th", th, 0.0388, 3); eq("deg", degrees(th), 2.2, 2)
# eg3 turbine
w = om(15); T = 2.0e6 / w; eq("w", w, 1.571, 4); eq("T", T, 1.27e6, 3)
eq("d", (16 * T * 1000 / (pi * 60)) ** (1 / 3), 476, 3); eq("f", 1 - 0.6 ** 4, 0.8704, 4); eq("D", (16 * T * 1000 / (pi * 60 * (1 - 0.6 ** 4))) ** (1 / 3), 499, 3)
eq("m1", pi / 4 * 0.48 ** 2 * 7850, 1420, 3); eq("m2", pi / 4 * (0.5 ** 2 - 0.3 ** 2) * 7850, 986, 3); eq("sv", (1 - (0.5 ** 2 - 0.3 ** 2) / 0.48 ** 2) * 100, 31, 2); eq("tcheck", T * 1000 * 250 / J(500, 300), 59.6, 3)
# eg4 motor shaft
w = om(1450); T = 15000 / w; eq("w", w, 151.8, 4); eq("T", T, 98.8, 3); eq("ds", (16 * T * 1000 / (pi * 40)) ** (1 / 3), 23.3, 3); eq("rad", radians(1.0), 0.01745, 4)
Jr = T * 1000 * 1500 / (G * radians(1.0)); eq("Jr", Jr, 1.048e5, 4); eq("dt", (32 * Jr / pi) ** 0.25, 32.1, 3)
eq("tw35", degrees(T * 1000 * 1500 / (G * J(35))), 0.71, 2); eq("t35", T * 1000 * 17.5 / J(35), 11.7, 3); assert degrees(T * 1000 * 1500 / (G * J(25))) > 1
# eg5 solid vs hollow
a, b = J(40), J(50, 30); eq("Js", a, 251300, 4); eq("Jh", b, 534100, 4); eq("torque", (b / 25) / (a / 20), 1.70, 3); eq("rat", b / a, 2.125, 4); eq("twist", a / b, 0.47, 2)
# spring
ks = G * 4 ** 4 / (8 * 10 * 30 ** 3); eq("ks", ks, 9.6); eq("def", 96 / ks, 10.0); eq("tau", 8 * 96 * 30 / (pi * 4 ** 3), 115, 3)
eq("thick", (1.1 ** 4 - 1) * 100, 46, 2); eq("wide", (1 - 1 / 1.1 ** 3) * 100, 25, 2)

# buckling examples
i = 25 * 1 ** 3 / 12; eq("ri", i, 2.08, 3); eq("ri2", 1 * 25 ** 3 / 12, 1302, 4); eq("rP", euler(E, i, 300), 48.0, 3); eq("ry", 275 * 25 / 1000, 6.9, 2); assert 275 * 25 / euler(E, i, 300) > 100
i, ar = I(48.3, 40.3), A(48.3, 40.3); P = euler(E, i, 2000)
eq("sI", i, 1.377e5, 4); eq("sA", ar, 556.7, 4); eq("sP", P / 1000, 71.3, 3); eq("sY", 275 * ar / 1000, 153, 3); eq("half", 4 * P / 1000, 285, 3)
Py = 275 * ar; eq("rank", 1 / (1 / Py + 1 / P) / 1000, 48.7, 3)
eq("l1s", pi * sqrt(E / 275), 86.8, 3); eq("l1a", pi * sqrt(70000 / 260), 51.5, 3); assert abs(pi ** 2 * E - 2072616) < 1, "plot constant"
ar, i = A(25), I(25); py = 260 * ar
eq("aA", ar, 490.9, 4); eq("aI", i, 19175, 5); eq("aPy", py / 1000, 127.6, 4); eq("a200", euler(70000, i, 200) / 1000, 331, 3); eq("a1000", euler(70000, i, 1000) / 1000, 13.2, 3); Lm = sqrt(pi ** 2 * 70000 * i / py); eq("Lm", Lm, 322, 3); eq("lam", Lm / (25 / 4), 51.5, 3)
# strut design
Ir = 90000 * 1200 ** 2 / (pi ** 2 * E); eq("Ir", Ir, 62530, 4); eq("d", (64 * Ir / pi) ** 0.25, 33.6, 3); eq("s", 30000 / A(35), 31.2, 3); eq("A35", A(35), 962, 3); eq("tieA", 30000 / (275 / 3), 327, 3); eq("tied", sqrt(4 * (30000 / (275 / 3)) / pi), 20.4, 3)
# post
i, ar = I(60.3, 53.9), A(60.3, 53.9); eq("pI", i, 2.347e5, 4); eq("pA", ar, 574, 3); eq("p2", euler(E, i, 5000) / 1000, 19.5, 3); eq("p05", euler(E, i, 1250) / 1000, 311, 3); eq("py", 275 * ar / 1000, 158, 3); eq("16", (2 / 0.5) ** 2, 16)
# spot the error
eq("wr", 5500 / 960, 5.73, 3); w = om(960); eq("w", w, 100.5, 4); eq("T", 5500 / w, 54.7, 3); eq("fac", 2 * pi / 60, 0.105, 3)

# practice
j = J(30); eq("p1J", j, 79522, 5); eq("p1", 200000 * 15 / j, 37.7, 3)
j = J(40, 32); eq("p2J", j, 1.484e5, 4); eq("p2", 300000 * 20 / j, 40.4, 3)
j = J(25); eq("p3J", j, 38350, 4); th = 100000 * 800 / (G * j); eq("p3", th, 0.0258, 3); eq("p3d", degrees(th), 1.48, 3)
w = om(1400); eq("p4w", w, 146.6, 4); eq("p4", 3000 / w, 20.5, 3)
eq("p5", G * 3 ** 4 / (8 * 12 * 24 ** 3), 4.94, 3)
i = 50 ** 4 / 12; eq("p6I", i, 5.208e5, 4); eq("p6", euler(12000, i, 2000) / 1000, 15.4, 3); eq("p7", euler(12000, i, 4000) / 1000, 3.86, 3)
eq("p8", pi ** 2 * E / 120 ** 2, 144, 3); eq("p8l", 600 / (20 / 4), 120)

# exam practice
j = J(45); eq("x2J", j, 4.03e5, 3); eq("x2t", 800000 * 22.5 / j, 44.7, 3)
w = om(720); T = 24000 / w; eq("x3w", w, 75.4, 3); eq("x3T", T, 318, 3); eq("x3d", (16 * T * 1000 / (pi * 35)) ** (1 / 3), 35.9, 3); th = T * 1000 * 1000 / (G * J(40)); eq("x3th", th, 0.0156, 3); eq("x3deg", degrees(th), 0.90, 2)
j = J(75, 65); t = 1.2e6 * 37.5 / j; th = 1.2e6 * 1800 / (G * j); eq("x4J", j, 1.354e6, 4); eq("x4t", t, 33.2, 3); eq("x4th", th, 0.0197, 3); eq("x4d", degrees(th), 1.13, 3); eq("x4m", A(75, 65) * 1800 * 7850e-9, 15.5, 3); d = (16 * 1.2e6 / (pi * t)) ** (1 / 3); eq("x4sd", d, 56.9, 3); eq("x4sm", A(d) * 1800 * 7850e-9, 35.9, 3)
ks = 200 / 12; eq("x5k", ks, 16.67, 4); eq("x5n", G * 5 ** 4 / (8 * 32 ** 3 * ks), 11.6, 3); eq("x5t", 8 * 200 * 32 / (pi * 5 ** 3), 130, 3)
Iw, Is = 60 * 20 ** 3 / 12, 20 * 60 ** 3 / 12; eq("x6I", Iw, 40000); eq("x6P", euler(E, Iw, 1500) / 1000, 36.8, 3); eq("x6y", 275 * 1200 / 1000, 330); eq("x6h", euler(E, Iw, 750) / 1000, 147, 3); eq("x6s", euler(E, Is, 1500) / 1000, 332, 3); eq("x6Is", Is, 360000)
for D, Iv, Pv, fv in ((42.4, 7.62e4, 48.7, 2.44), (48.3, 1.159e5, 74.1, 3.71)):
    i = I(D, D - 6.4); P = euler(E, i, 1800); eq("x7I%s" % D, i, Iv, 3 if D < 45 else 4); eq("x7P", P / 1000, Pv, 3); eq("x7f", P / 20000, fv, 3)
eq("x7A", A(48.3, 41.9), 453, 3); eq("x7y", 275 * A(48.3, 41.9) / 1000, 125, 3); eq("x7yf", 275 * A(48.3, 41.9) / 20000, 6.2, 2)

# stretch
js, ja = J(20), J(30, 20); a, b = G * js, 26000 * ja; Ts = 200 * a / (a + b)
eq("s1Js", js, 15710, 4); eq("s1Ja", ja, 63810, 4); eq("s1a", a / 1e9, 1.272, 4); eq("s1b", b / 1e9, 1.659, 4); eq("s1Ts", Ts, 86.8, 3); eq("s1Ta", 200 - Ts, 113, 3); eq("s1ts", Ts * 1000 * 10 / js, 55.3, 3); eq("s1ta", (200 - Ts) * 1000 * 15 / ja, 26.6, 3)
eq("s2l", 800 / 2.5, 320); eq("s2", pi ** 2 / (12e-6 * 320 ** 2), 8.03, 3)
# several torques and coupling
j = J(40); eq("mJ", j, 251300, 4); eq("m1", 500000 * 20 / j, 39.8, 3); eq("m2", 300000 * 20 / j, 23.9, 3); th = (500000 * 500 + 300000 * 800) / (G * j); eq("mth", th, 0.0241, 3); eq("mdeg", degrees(th), 1.38, 3)
F = 80 * A(10); eq("cF", F, 6283, 4); eq("cT", 6 * F * 60 / 1e6, 2.26, 3)
# strut sections
ar = A(30); eq("same", A(50, 40), ar); eq("sa", ar, 707, 3); Ir, It = I(30), I(50, 40); eq("Ir", Ir, 39760, 4); eq("It", It, 181100, 4)
eq("Pr", euler(E, Ir, 1500) / 1000, 36.6, 3); eq("Pt", euler(E, It, 1500) / 1000, 167, 3); eq("r4", It / Ir, 4.6, 2); eq("Py", 275 * ar / 1000, 194, 3); eq("lr", 1500 / (30 / 4), 200); eq("lt", 1500 / sqrt(It / ar), 93.7, 3)
# extra practice
j = J(50); eq("pmJ", j, 6.136e5, 4); th = (800000 * 400 + 350000 * 600) / (G * j); eq("pmth", th, 0.0107, 3); eq("pmd", degrees(th), 0.61, 2); eq("pms", 800000 * 25 / j, 32.6, 3)
F = 60 * A(12); eq("pcF", F, 6786, 4); eq("pcT", 4 * F * 50 / 1e6, 1.36, 3)

# widget walk-through: 60 mm tube with 15 mm wall against a 60 mm solid bar
eq("wg", (J(60) / J(60, 30) - 1) * 100, 7, 1); eq("wm", A(60, 30) / A(60), 0.75)
# effective length: the fixed-pinned point of inflexion (root of tan x = x)
from math import atan, tan
k = 4.493409; eq("kroot", tan(k), sf(k), 3); eq("K07", 1 - atan(k) / k, 0.699, 3)
# stepped shaft with a fillet
tn = 16 * 200000 / (pi * 30 ** 3); eq("fn", tn, 37.7, 3); eq("f1", 1.65 * tn, 62.2, 3); eq("f5", 1.25 * tn, 47.2, 3); eq("fD", 16 * 200000 / (pi * 45 ** 3), 11.2, 3)
# pulley shaft: torque and bending
T = (1500 - 500) * 0.100; M = 2000 * 0.400 / 4; eq("cbT", T, 100); eq("cbM", M, 200)
sg = 32 * M * 1000 / (pi * 30 ** 3); tu = 16 * T * 1000 / (pi * 30 ** 3); eq("cbs", sg, 75.5, 3); eq("cbt", tu, 18.9, 3); eq("cbu", 100 * sg / 90, 84, 2); eq("cbv", 100 * tu / 40, 47, 2)
eq("cbd1", (32 * M * 1000 / (pi * 90)) ** (1 / 3), 28.3, 3); eq("cbd2", (16 * T * 1000 / (pi * 40)) ** (1 / 3), 23.4, 3)
# eccentric post
Ae = A(60.3, 53.9); Ze = I(60.3, 53.9) / (60.3 / 2); eq("eA", Ae, 574, 3); eq("eZ", Ze, 7784, 4)
s0 = 50000 / Ae; sb = 50000 * 5 / Ze; eq("es0", s0, 87.1, 3); eq("esb", sb, 32.1, 3); eq("emax", s0 + sb, 119, 3); eq("emin", s0 - sb, 55.0, 3); eq("ee", (140 - s0) * Ze / 50000, 8.2, 2); eq("er", 100 * sb / s0, 37, 2)
assert 5 < 60.3 / 10
print("ok")

