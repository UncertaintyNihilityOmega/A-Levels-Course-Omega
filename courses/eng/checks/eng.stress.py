# checks/eng.stress.py: recomputes every number in the chapter from the data given in each question
from math import isclose, pi, sqrt, cos, sin, radians

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def eq(label, got, want, n=None):
    if n:
        got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"

def area(d): return pi * d * d / 4
g = 9.81
ES, EAL, ECU, ECON = 210000, 70000, 120000, 30000

# warm-up
eq("w1", 300 / 2.0e-6, 1.5e8); eq("w2", 600 * 1.0 / 1.5, 400); eq("w3", 210 * 1000, 210000)

# eg1 rod
A = area(12); F = 1500 * g; s = F / A
eq("F", F, 14715); eq("A", A, 113, 3); eq("s", s, 130, 3); eq("e", s / ES, 6.20e-4, 3); eq("d", s / ES * 3000, 1.86, 3)
eq("rod mass about 3", 7850 * A * 1e-6 * 3.0, 3, 1)

# eg2 tie
sa = 275 / 2.5; eq("sa", sa, 110); Am = 48000 / sa; eq("Am", Am, 436, 3); eq("dm", sqrt(4 * Am / pi), 23.6, 3)
eq("A24", area(24), 452, 3); eq("s24", 48000 / area(24), 106, 3); eq("n24", 275 / (48000 / area(24)), 2.59, 3); eq("s20", 48000 / area(20), 153, 3)

# eg3 pin
eq("A10", area(10), 78.5, 3); eq("tau10", 18000 / (2 * area(10)), 115, 3); eq("tau12", 18000 / (2 * area(12)), 79.6, 3); eq("ratio", (12 / 10) ** 2, 1.44)

# eg4 lap joint
Ab = area(12); eq("tau", 15000 / Ab, 133, 3); eq("bear", 15000 / (12 * 6), 208, 3)
An = (60 - 13) * 6; eq("An", An, 282); eq("st", 30000 / An, 106, 3)
caps = (2 * 150 * Ab, 2 * 300 * 12 * 6, 165 * An)
eq("c1", caps[0] / 1000, 33.9, 3); eq("c2", caps[1] / 1000, 43.2, 3); eq("c3", caps[2] / 1000, 46.5, 3)
assert min(caps) == caps[0]

# eg5 Poisson
s = 30000 / area(20); e = s / EAL
eq("A20", area(20), 314.2, 4); eq("s", s, 95.5, 3); eq("e", e, 1.364e-3, 4); eq("el", -0.33 * e, -4.50e-4, 3); eq("dd", -0.33 * e * 20, -0.0090, 2); eq("G", 70 / (2 * 1.33), 26.3, 3)

# eg6 rail
s = ES * 12e-6 * 30; eq("rail s", s, 75.6); eq("rail F", s * 7500 / 1000, 567); eq("rail d", 12e-6 * 36000 * 30, 13.0, 3)

# eg7 column
As = 4 * area(20); Ac = 300 ** 2 - As; eps = 900e3 / (ES * As + ECON * Ac)
eq("As", As, 1257, 4); eq("Ac", Ac, 88743, 5); eq("eps", eps, 3.08e-4, 3); eq("ss", ES * eps, 64.6, 3); eq("sc", ECON * eps, 9.23, 3)
eq("Fs", ES * eps * As / 1000, 81.2, 3); eq("Fc", ECON * eps * Ac / 1000, 818.8, 4); eq("share", ES * eps * As / 900e3 * 100, 9, 1); eq("areapc", As / 90000 * 100, 1.4, 2)

# eg8 compound
ss = (16.5 - 12) * 1e-6 * 50 / (1 / ES + 0.6 / ECU); sc = 0.6 * ss
eq("ss", ss, 23.0, 3); eq("sc", sc, 13.8, 3); eq("Fc", ss * 300 / 1000, 6.91, 3)
eq("common", 12e-6 * 50 + ss / ES, 7.1e-4, 2); eq("common2", 16.5e-6 * 50 - sc / ECU, 7.1e-4, 2); eq("free s", 12e-6 * 50, 6.0e-4); eq("free c", 16.5e-6 * 50, 8.25e-4)

# eg9, eg10 cylinders
eq("h", 1.5 * 60 / 2.0, 45); eq("l", 1.5 * 60 / 4.0, 22.5); eq("r/t", 60 / 2, 30)
eq("sa", 275 / 4, 68.8, 3); eq("t", 1.0 * 200 / (275 / 4), 2.91, 3)

# eg11 hole
An = (50 - 10) * 6; sn = 25000 / An; eq("An", An, 240); eq("sn", sn, 104, 3); eq("smax", 2.5 * sn, 260, 3)
eq("s8", 2.5 * 25000 / ((50 - 10) * 8), 195, 3); eq("scale", 2.5 * sn * 6 / 8, 195, 3)

# spot the error
eq("A16", area(16), 201, 3); eq("wrong", 30000 / area(16), 149, 3); eq("right", 30000 / (2 * area(16)), 74.6, 3); eq("2A", 2 * area(16), 402, 3)

# practice
A = area(25); s = 40000 / A; eq("p1A", A, 490.9, 4); eq("p1s", s, 81.5, 3); eq("p1d", s * 800 / EAL, 0.931, 3)
eq("p2", 60000 / 10000, 6.0); eq("p2e", 6.0 / 12000, 5.0e-4); eq("p2d", 5.0e-4 * 2400, 1.2)
eq("p3", 84 / 12, 7)
eq("p4", 7000 / area(10), 89.1, 3)
eq("p5A", pi * 20 * 3, 188.5, 4); eq("p5F", 180 * pi * 20 * 3 / 1000, 33.9, 3)
Ap = 40000 / (2 * 90); eq("p6A", Ap, 222, 3); eq("p6d", sqrt(4 * Ap / pi), 16.8, 3)
eq("p7d", 16.5e-6 * 4000 * 40, 2.64); eq("p7s", ECU * 16.5e-6 * 40, 79.2); assert ECU * 16.5e-6 * 40 > 70
el = -0.3 * 150 / ES; eq("p8e", el, -2.14e-4, 3); eq("p8d", el * 30, -0.0064, 2)
eq("p9h", 2.0 * 100 / 4.0, 50); eq("p9l", 2.0 * 100 / 8.0, 25)
eq("p10", 3 * 60, 180)
eq("p11n", 80 * cos(radians(30)) ** 2, 60.0, 3); eq("p11t", 80 * sin(radians(30)) * cos(radians(30)), 34.6, 3)

# exam practice
F = 25 * g; A = area(1.6); s = F / A
eq("x2F", F, 245.25); eq("x2A", A, 2.011, 4); eq("x2s", s, 122, 3); eq("x2d", s * 1800 / ES, 1.05, 3)
ta = 170 / 3; Ap = 24000 / (2 * ta)
eq("x3ta", ta, 56.7, 3); eq("x3A", Ap, 212, 3); eq("x3d", sqrt(4 * Ap / pi), 16.4, 3); eq("x3b", 24000 / (130 * 14), 13.2, 3)
d = 12e-6 * 24000 * 30; eq("x4a", d, 8.64); s = ES * (d - 5.0) / 24000; eq("x4p", d - 5.0, 3.64); eq("x4b", s, 31.9, 3); eq("x4c", s * 9000 / 1000, 287, 3)
As = area(30); Aa = area(50) - area(30); eps = 150000 / (ES * As + EAL * Aa)
eq("x5As", As, 706.9, 4); eq("x5Aa", Aa, 1257, 4); eq("x5e", eps, 6.35e-4, 3); eq("x5s", ES * eps, 133, 3); eq("x5a", EAL * eps, 44.4, 3)
eq("x6sa", 275 / 5, 55); eq("x6t", 0.80 * 250 / 55, 3.64, 3); eq("x6h", 0.80 * 250 / 4, 50); eq("x6l", 0.80 * 250 / 8, 25); eq("x6m", 2.5 * 50, 125); eq("x6n", 275 / 125, 2.2)
def joint(d, hole):
    return (2 * 120 * area(d) / 1000, 2 * 250 * d * 8 / 1000, 150 * (80 - 2 * hole) * 8 / 1000)
a = joint(10, 11); eq("x7s", a[0], 18.8, 3); eq("x7b", a[1], 40); eq("x7t", a[2], 69.6); assert min(a) == a[0]
b = joint(16, 17); eq("x7s2", b[0], 48.3, 3); eq("x7b2", b[1], 64); eq("x7t2", b[2], 55.2); assert min(b) == b[0]

# stretch
free = 12e-6 * 40 * 500; P = free * ES / (300 / 400 + 200 / 200)
eq("s1f", free, 0.24); eq("s1P", P, 28800); eq("s1a", P / 400, 72); eq("s1b", P / 200, 144); eq("s1u", ES * 12e-6 * 40, 100.8)
bottom = 20000 / 500; own = 7850 * g * 400 / 1e6
eq("s2b", bottom, 40); eq("s2w", own, 30.8, 3); eq("s2t", bottom + own, 70.8, 3)
dp = bottom * 400000 / ES; dw = own / 2 * 400000 / ES
eq("s2dp", dp, 76.2, 3); eq("s2avg", own / 2, 15.4, 3); eq("s2dw", dw, 29.3, 3); eq("s2tot", dp + dw, 106, 3)
eq("s2L", (355 - 40) * 1e6 / (7850 * g), 4090, 3)
# stiffness-sized tie
Ast = 30000 * 6000 / (ES * 2.0); eq("k1", Ast, 429, 3); eq("k2", 30000 * 6000 / (EAL * 2.0), 1286, 4); eq("k3", 30000 / (275 / 2.5), 273, 3)
eq("k4", sqrt(4 * Ast / pi), 23.4, 3); eq("k5", area(24), 452, 3); eq("k6", 30000 * 6000 / (area(24) * ES), 1.89, 3)
# scarf joint
s = 4000 / (40 * 20); eq("j0", s, 5.0); eq("j1", s * cos(radians(70)) ** 2, 0.585, 3); eq("j2", s * sin(radians(70)) * cos(radians(70)), 1.61, 3); eq("j3", 1 / cos(radians(70)) ** 2, 9, 1); eq("j4", 1 / cos(radians(70)), 3, 1)
print("ok")
