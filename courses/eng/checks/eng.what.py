# checks/eng.what.py: recomputes every number in the chapter
from math import pi, isclose
def sf(x, n=3): return float(f"{x:.{n}g}")
def eq(label, got, want, n=None):
    if n: got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"
g = 9.81

# warm-up
eq("wu1", 5.0 * g, 49.1, 3); eq("wu2", 20 * 0.60, 12); eq("wu3", 72000 / 3600, 20)

# shelf (engineer's loop)
W = (40 + 2.0) * g / 2; eq("shelf W", W, 206, 3)
F = W * 110 / 140; eq("shelf F", F, 162, 3); eq("margin", 250 / F, 1.5, 2); assert F < 250
extra = 150 * 200 / 140; eq("lean extra", extra, 214, 3); eq("lean total", F + extra, 376, 3); assert F + extra > 250
F2 = (W * 110 + 150 * 200) / 220; eq("long bracket", F2, 239, 3); assert F2 < 250
eq("shelf total weight", 42 * g, 412, 3); eq("about 400", 42 * g, 400, 1); assert 42 < 60

# estimates
eq("wheel circ approx", 3 * 0.7, 2, 1); eq("turns est", 10000 / 2, 5000); eq("turns", 10000 / (pi * 0.67), 4750, 3)
eq("water L", 4 * 150 * 365, 219000); eq("water m3", 219000 / 1000, 200, 1)

# bike eg
r = 44 / 32; eq("ratio", r, 1.375); n = 80 * r; eq("wheel rpm", n, 110)
v = n * pi * 0.67 / 60; eq("bike v", v, 3.86, 3); eq("rise", 0.10 * v, 0.386, 3)
P = 85 * g * 0.10 * v; eq("bike P", P, 322, 3)
r2 = 30 / 36; v2 = 80 * r2 * pi * 0.67 / 60; eq("ratio2", r2, 0.833, 3); eq("v2", v2, 2.34, 3); eq("P2", 85 * g * 0.10 * v2, 195, 3)

# lift eg
E = 1500 * g * 15; eq("lift E", E / 1000, 221, 3); eq("lift P", E / 10 / 1000, 22.1, 3)
E2 = (1500 - 1200) * g * 15; eq("cw E", E2 / 1000, 44.1, 3); eq("cw P", E2 / 10 / 1000, 4.41, 3)
eq("motor", E2 / 10 / 0.80 / 1000, 5.52, 3); assert 5.5 < E2 / 10 / 0.80 / 1000 < 7.5
eq("cw = car + half load", 900 + 600 / 2, 1200); eq("empty down", 1200 - 900, 300)

# spot the error
eq("bad F", 24 * 0.15 / 0.10, 36); eq("W cup", 24 * g, 235, 3); eq("good F", 24 * g * 0.15 / 0.10, 353, 3)

# practice
eq("air V", 8 * 6 * 3, 144); eq("air m", 144 * 1.2, 173, 3); eq("beats", 70 * 60 * 24 * 365 * 80, 2.9e9, 2)

# exam practice
eq("e1 n", 90 * 48 / 16, 270); eq("e1 v", 270 * 2.1 / 60, 9.45)
eq("e2 W", 30 * g, 294, 3); eq("e2 F", 30 * g * 0.25 / 0.20, 368, 3)
Eg = 400 * g * 6.0; eq("e3 E", Eg / 1000, 23.5, 3); eq("e3 E J", Eg, 23544); eq("e3 P", Eg / 12 / 1000, 1.96, 3); eq("e3 in", Eg / 12 / 0.75 / 1000, 2.62, 3)
p = 100 * 20 * 0.20; eq("e6 P", p, 400); eq("e6 sun", 100 * 20, 2000); eq("e6 E", p * 24, 9600); eq("e6 n", 9600 / 500, 19, 2)

# stretch
m = 200 * 150; eq("st m", m, 30000); Es = m * g * 20; eq("st E", Es / 1e6, 5.89, 3)
eq("st t", 8 * 3600, 28800); eq("st Pout", Es / 28800, 204, 3); eq("st Pin", Es / 28800 / 0.60, 341, 3)

# quiz
eq("quiz cupboard weight", 24 * g, 240, 2)
print("ok")
