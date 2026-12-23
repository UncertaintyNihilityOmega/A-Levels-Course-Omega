# checks/eng.drawings.py: recomputes every number in the chapter
from math import pi, sqrt, isclose, erf

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
def Phi(z): return 0.5 * (1 + erf(z / sqrt(2)))

# warm-up
eq("um", 0.021 * 1000, 21); eq("sum", 10.0 + 5.0, 15.0); eq("unc", 0.1 + 0.2, 0.3); eq("area", sf(pi * 8 ** 2), 201)
# isometric ellipse factors (true lengths on the axes)
eq("major", round(sqrt(1.5), 2), 1.22); eq("minor", round(sqrt(0.5), 2), 0.71); eq("82", round(100 * sqrt(2 / 3)), 82)
eq("slot", (60 - 20) / 2, 20)
# scales
eq("wall", 86 * 50, 4300); eq("bench", 3600 / 20, 180)
# chain
eq("chain", 3 * 0.1, 0.3)
# fits
eq("cmax", 25.021 - 24.980, 0.041, 1e-9); eq("cmin", 25.000 - 24.993, 0.007, 1e-9); eq("spread", 0.041 - 0.007, 0.021 + 0.013, 1e-9)
eq("H7 tol", 25.021 - 25.000, 0.021, 1e-9); eq("g6 tol", 24.993 - 24.980, 0.013, 1e-9)
eq("g6 lo", 25 - 0.020, 24.980); eq("g6 hi", 25 - 0.007, 24.993)
eq("t max", 40.025 - 40.009, 0.016, 1e-9); eq("t min", 40.000 - 40.025, -0.025, 1e-9)
# figure fits classification
for (hu, hl, su, sl), kind in (((21, 0, -7, -20), "c"), ((21, 0, 15, 2), "t"), ((21, 0, 48, 35), "i")):
    mn, mx = hl - su, hu - sl
    assert (kind == "c" and mn > 0) or (kind == "i" and mx < 0) or (kind == "t" and mn < 0 < mx), kind
# stack
eq("nom", 50 - 4 * 12.40, 0.40, 1e-9); wc = 0.10 + 4 * 0.08; eq("wc", wc, 0.42); eq("lo", 0.40 - wc, -0.02, 1e-9); eq("hi", 0.40 + wc, 0.82, 1e-9)
rss = sqrt(0.10 ** 2 + 4 * 0.08 ** 2); eq("rss", round(rss, 2), 0.19); eq("rlo", round(0.40 - rss, 2), 0.21); eq("rhi", round(0.40 + rss, 2), 0.59)
eq("h05", 0.05 + 4 * 0.08, 0.37); eq("h05lo", 0.40 - 0.37, 0.03, 1e-9); eq("h05hi", 0.40 + 0.37, 0.77, 1e-9)
eq("s05", 0.10 + 4 * 0.05, 0.30, 1e-9); eq("s05lo", 0.40 - 0.30, 0.10, 1e-9); eq("s05hi", 0.40 + 0.30, 0.70, 1e-9)
# Ra
h = [2, -1, 3, -2, -1, -1]; eq("mean", sum(h), 0); eq("Ra", sf(sum(map(abs, h)) / 6), 1.67)
# circuit
eq("I", sf((9.0 - 2.0) / 680 * 1000), 10.3)
# CAD mass
base = 60 * 40 * 10; up = 12 * 40 * 40; h1 = pi * 8 ** 2 * 12; h2 = pi * 5 ** 2 * 10
eq("base", base, 24000); eq("up", up, 19200); eq("tot", base + up, 43200); eq("h1", round(h1), 2413); eq("h2", round(h2), 785)
V = base + up - h1 - h2; eq("V", round(V), 40002); eq("cm3", sf(V / 1000), 40.0); eq("mass", sf(V / 1000 * 2.70), 108)
# spot the error
eq("wrong", 16.05 - 15.98, 0.07, 1e-9); eq("right", 16.05 - 15.95, 0.10, 1e-9); eq("min", 16.00 - 15.98, 0.02, 1e-9); eq("spr", 0.10 - 0.02, 0.05 + 0.03, 1e-9)
# practice
eq("p1min", (18.05 - 0.01) - (18.00 + 0.02), 0.02, 1e-9); eq("p1max", (18.05 + 0.01) - (18.00 - 0.02), 0.08, 1e-9)
eq("p2", 148 * 25 / 1000, 3.7); eq("p4", 3 * 0.05, 0.15, 1e-9); eq("p4r", sf(sqrt(3) * 0.05, 2), 0.087)
eq("p5", sf((4 + 2 + 2 + 4 + 1 + 1) / 6), 2.33); eq("p6a", round(1.22 * 30), 37); eq("p6b", round(0.71 * 30), 21)
# exam
eq("x2min", 30.10 - 30.05, 0.05, 1e-9); eq("x2max", 30.15 - 29.95, 0.20, 1e-9)
eq("x3", sf(4.8 * 3.6), 17.3); eq("x3a", 96 * 50, 4800); eq("x3b", 72 * 50, 3600)
eq("x4lo", 60.041 - 60.030, 0.011, 1e-9); eq("x4hi", 60.060 - 60.000, 0.060, 1e-9)
eq("x5t", 10 + 6 + 4, 20); eq("x5wc", 0.2 + 0.1 + 0.1, 0.4); eq("x5rss", round(sqrt(0.06), 2), 0.24); eq("x5share", 0.2 ** 2, 0.04)
nom = 42.00 - (12.00 + 18.00 + 11.60); eq("x6n", nom, 0.40, 1e-9)
w = 0.10 + 0.06 + 0.05 + 0.06; eq("x6w", w, 0.27, 1e-9); eq("x6lo", nom - w, 0.13, 1e-9); eq("x6hi", nom + w, 0.67, 1e-9)
r = sqrt(0.10 ** 2 + 0.06 ** 2 + 0.05 ** 2 + 0.06 ** 2); eq("x6r", round(r, 2), 0.14); eq("x6rlo", round(nom - r, 2), 0.26); eq("x6rhi", round(nom + r, 2), 0.54)
w2 = 0.07 + 0.17; assert nom - w2 >= 0.15 and nom + w2 <= 0.65, "housing +-0.07 passes worst case"
# stretch
sig = rss / 3; eq("s1", round(sig, 4), 0.0629); z = (0.10 - 0.40) / sig; eq("z", round(z, 2), -4.77); eq("P", sf(Phi(z) * 1e7, 1), 9)
rate = 40 * (23e-6 - 12e-6); eq("s2r", sf(rate, 2), 4.4e-4, 1e-12); dT = 0.010 / rate; eq("s2dT", sf(dT), 22.7); eq("s2T", round(20 + dT), 43)
# quiz
assert 12.016 > 12.015; eq("q4", sqrt(4 * 0.1 ** 2), 0.2)
print("ok")
