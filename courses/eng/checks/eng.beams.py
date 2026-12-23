# checks/eng.beams.py: recomputes every number in the chapter with one independent beam solver
from math import isclose, sqrt

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")   # n significant figures

class Beam:
    """Vertical loads on a beam. points = [(x, P down)], udls = [(x0, x1, w)], supports = (xA, xB), or wall=True (built in at x = 0)."""
    def __init__(s, L, points=(), udls=(), supports=None, wall=False):
        s.L, s.points, s.udls = L, list(points), list(udls)
        total = sum(P for _, P in s.points) + sum(w * (b - a) for a, b, w in s.udls)
        mom0 = sum(P * x for x, P in s.points) + sum(w * (b - a) * (a + b) / 2 for a, b, w in s.udls)
        if wall:
            s.sup, s.M0 = [(0, total)], -mom0
        else:
            A, B = supports or (0, L)
            RB = (mom0 - total * A) / (B - A)
            s.sup, s.M0 = [(A, total - RB), (B, RB)], 0
        s.R = [r for _, r in s.sup]
    def V(s, x, side=1):
        on = lambda q: q < x or (q == x and side > 0)
        return (sum(r for q, r in s.sup if on(q)) - sum(P for q, P in s.points if on(q))
                - sum(w * max(0, min(x, b) - a) for a, b, w in s.udls))
    def M(s, x):
        m = s.M0 + sum(r * (x - q) for q, r in s.sup if q < x) - sum(P * (x - q) for q, P in s.points if q < x)
        for a, b, w in s.udls:
            d = max(0, min(x, b) - a)
            m -= w * d * (x - (a + d / 2))
        return m
    def extreme(s, n=80000):
        xs = [s.L * i / n for i in range(n + 1)]
        hi, lo = max(xs, key=s.M), min(xs, key=s.M)
        return hi, s.M(hi), lo, s.M(lo)

# Warm-up
eq("w1", 40 * 0.30, 12); eq("w2", 60 / 2, 30); eq("w3", 12 * 2 - 3 * 2 ** 2, 12)
eq("self weight", sf(25.1 * 9.81), 246)

# Reactions and section: the 8 m beam
b = Beam(8, [(2, 10)], [(0, 8, 3)])
eq("eg1 RA", b.R[0], 19.5); eq("eg1 RB", b.R[1], 14.5); eq("eg1 116", 10 * 2 + 24 * 4, 116)
eq("eg1 check", 19.5 * 8, 156); eq("eg1 check2", 10 * 6 + 24 * 4, 156)
eq("eg2 V", b.V(3), 0.5); eq("eg2 M", b.M(3), 35.0); eq("eg2 right", 14.5 * 5 - 15 * 2.5, 35.0)
eq("eg5 V2-", b.V(2, -1), 13.5); eq("eg5 V2+", b.V(2), 3.5); eq("eg5 x", sf(2 + 3.5 / 3), 3.17); eq("eg5 dx", sf(3.5 / 3), 1.17)
eq("eg5 area1", (19.5 + 13.5) / 2 * 2, b.M(2)); eq("eg5 M2", b.M(2), 33); eq("eg5 area2", sf(0.5 * 3.5 / 3 * 3.5), 2.04)
eq("eg5 Mmax", sf(b.M(2 + 3.5 / 3)), 35.0); eq("eg5 is max", b.extreme()[1], b.M(2 + 3.5 / 3), 1e-6)

# Point load example
b = Beam(6, [(2, 12)])
eq("eg3 RA", b.R[0], 8); eq("eg3 RB", b.R[1], 4); eq("eg3 V1", b.V(1), 8); eq("eg3 V2", b.V(4), -4)
for x in (0.5, 1.7): eq("eg3 M1", b.M(x), 8 * x)
for x in (2, 3.3, 6): eq("eg3 M2", b.M(x), 24 - 4 * x)
eq("eg3 peak", b.M(2), 16)
eq("widget mid-span", 12 * 6 / 4, 18)

# UDL example
b = Beam(6, udls=[(0, 6, 5)])
eq("eg4 R", b.R[0], 15); [eq("eg4 V", b.V(x), 15 - 5 * x) for x in (1, 4)]; [eq("eg4 M", b.M(x), 15 * x - 2.5 * x * x) for x in (1, 4, 6)]
eq("eg4 max", b.M(3), 22.5); eq("eg4 max2", b.extreme()[1], 22.5, 1e-6); eq("eg4 point", Beam(6, [(3, 30)]).M(3), 45)

# Cantilever example
b = Beam(1.5, [(1.5, 2)], [(0, 1.5, 4)], wall=True)
eq("eg6 V", b.V(0), 8); eq("eg6 M", b.M(0), -7.5); eq("eg6 parts", 2 * 1.5 + 6 * 0.75, 7.5)
for x in (0.4, 1.5): eq("eg6 formula", b.M(x), -7.5 + 8 * x - 2 * x * x)
eq("eg6 tip", b.M(1.5), 0)

# Overhanging example
b = Beam(8, [(8, 2)], [(0, 8, 4)], (0, 6))
eq("eg7 RA", b.R[0], 10); eq("eg7 RB", b.R[1], 24); eq("eg7 144", 32 * 4 + 2 * 8, 144)
for x in (1, 5.5): eq("eg7 V", b.V(x), 10 - 4 * x); eq("eg7 M", b.M(x), 10 * x - 2 * x * x)
eq("eg7 sag", b.M(2.5), 12.5); eq("eg7 hog", b.M(6), -12); eq("eg7 contra", b.M(5), 0)
hx, h, lx, l = b.extreme(); eq("eg7 max", h, 12.5, 1e-6); eq("eg7 min", l, -12, 1e-3)
eq("fig V6-", b.V(6, -1), -14); eq("fig V6+", b.V(6), 10); eq("fig V8-", b.V(8, -1), 2)

# Standard results, on random data
for L, P, w, a in ((7, 11, 2.3, 2.1), (4.4, 6, 5, 3)):
    eq("PL/4", Beam(L, [(L / 2, P)]).extreme()[1], P * L / 4, 1e-6)
    eq("Pab/L", Beam(L, [(a, P)]).M(a), P * a * (L - a) / L); eq("Pb/L", Beam(L, [(a, P)]).R[0], P * (L - a) / L)
    eq("wL2/8", Beam(L, udls=[(0, L, w)]).extreme()[1], w * L * L / 8, 1e-6)
    eq("PL", Beam(L, [(L, P)], wall=True).M(0), -P * L); eq("wL2/2", Beam(L, udls=[(0, L, w)], wall=True).M(0), -w * L * L / 2)
eq("super udl", 3 * 64 / 8, 24.0); eq("super point", 10 * 2 * 6 / 8, 15.0); eq("super sum", 24 + 15, 39)

# Design example
M = 20 * 5 / 4 + 0.5 * 25 / 8
eq("eg8 1.56", sf(0.5 * 25 / 8), 1.56); eq("eg8 M", sf(M), 26.6); eq("eg8 M4", round(M, 2), 26.56); eq("eg8 factored", sf(1.5 * M), 39.8); assert 30 < 1.5 * M < 45 and M < 30
eq("eg8 V", round(20 + 0.5 * 5 / 2 + 1e-9, 1), 21.3, 1e-6); eq("eg8 Vf", sf(1.5 * 21.25), 31.9)

# Spot the error
b = Beam(5, udls=[(0, 5, 6)])
eq("spot R", b.R[0], 15); eq("spot M", b.M(2), 18); eq("spot wrong", 15 * 2 - 12 * 2, 6); eq("spot max", 6 * 25 / 8, 18.75)

# Practice
b = Beam(4, [(1, 10)]); eq("p1", b.R[0], 7.5); eq("p1b", b.R[1], 2.5); eq("p1M", b.M(1), 7.5)
b = Beam(5, udls=[(0, 5, 8)]); eq("p2 R", b.R[0], 20); eq("p2 V", b.V(1), 12); eq("p2 M", b.M(1), 16); eq("p2 max", b.M(2.5), 25)
b = Beam(2, [(2, 3)], wall=True); eq("p3", b.M(0), -6); eq("p3b", b.M(1.5), -1.5)
b = Beam(10, [(2, 6), (6, 14)]); eq("p4 RA", b.R[0], 10.4); eq("p4 RB", b.R[1], 9.6); eq("p4 V", b.V(3), 4.4); eq("p4 V3", b.V(8), -9.6); eq("p4 M2", b.M(2), 20.8); eq("p4 M6", b.M(6), 38.4)
b = Beam(7.5, [(3, 15)]); eq("p5 RA", b.R[0], 9); eq("p5 RB", b.R[1], 6); eq("p5 M", b.M(3), 27); eq("p5 area", 6 * 4.5, 27)
b = Beam(6, udls=[(0, 3, 6)]); eq("p6 RA", b.R[0], 13.5); eq("p6 RB", b.R[1], 4.5); eq("p6 V0", b.V(2.25), 0); eq("p6 M", sf(b.M(2.25)), 15.2); eq("p6 max", b.extreme()[1], b.M(2.25), 1e-6)
b = Beam(5, [(2, 8), (5, 4)], supports=(0, 4)); eq("p7 RA", b.R[0], 3); eq("p7 RB", b.R[1], 9); eq("p7 M2", b.M(2), 6); eq("p7 MB", b.M(4), -4); eq("p7 V", b.V(3), -5); eq("p7 contra", b.M(3.2), 0)
b = Beam(8, [(4, 5)], [(0, 8, 2)]); eq("p8", b.extreme()[1], 26, 1e-6)

# Exam practice
eq("x2 total", 250 * 0.9, 225); eq("x2 R", sf(112.5 + 1e-9), 113); eq("x2 M", sf(250 * 0.81 / 8), 25.3)
b = Beam(12, [(4, 15)], [(0, 12, 4)]); eq("x3 RA", b.R[0], 34); eq("x3 RB", b.R[1], 29); eq("x3 348", 48 * 6 + 60, 348); eq("x3 M4", b.M(4), 104); eq("x3 V", b.V(4), 3); eq("x3 zero", b.V(4.75), 0); eq("x3 max", sf(b.M(4.75)), 105); eq("x3 is max", b.extreme()[1], b.M(4.75), 1e-6)
b = Beam(2.4, [(1.8, 1.5)], [(0, 2.4, 0.8)], wall=True); eq("x4 V", b.V(0), 3.42); eq("x4 M", sf(b.M(0)), -5.00); eq("x4 part", 0.8 * 2.4 * 1.2, 2.304); eq("x4 V2", b.V(2.0), 0.32)
b = Beam(6, udls=[(0, 6, 6)]); [eq("x5 M", b.M(x), 18 * x - 3 * x * x) for x in (1, 2.5, 6)]; eq("x5 V", b.V(2), 18 - 12); eq("x5 max", b.M(3), 27); eq("x5 V6", b.V(6, -1), -18)
b = Beam(10, [(10, 6)], [(0, 10, 3)], (0, 8)); eq("x6 RB", b.R[1], 26.25); eq("x6 RA", b.R[0], 9.75); eq("x6 sag", sf(b.M(3.25)), 15.8); eq("x6 MB", b.M(8), -18); eq("x6 contra", b.M(6.5), 0); eq("x6 max", b.extreme()[1], b.M(3.25), 1e-6)
for a in (1, 2.2, 3): eq("x7a", Beam(6, [(a, 30)]).M(a), 5 * a * (6 - a))
eq("x7c", Beam(6, [(3, 30)], [(0, 6, 1)]).extreme()[1], 49.5, 1e-6); eq("x7d", 30 + 3, 33); eq("x7d solver", Beam(6, [(1e-9, 30)], [(0, 6, 1)]).R[0], 33, 1e-6)

# Stretch
a = 1 / (2 + 2 * sqrt(2)); eq("s1 a", sf(a), 0.207); eq("s1 M", sf(a * a / 2), 0.0214); eq("s1 pct", round(100 * (a * a / 2) / 0.125), 17)
L, w = 6, 2
b = Beam(L, udls=[(0, L, w)], supports=(a * L, L - a * L)); eq("s1 equal", b.M(L / 2), -b.M(a * L), 1e-9)
for q in (0.5, 1.1): eq("s1 formula", Beam(L, udls=[(0, L, w)], supports=(q, L - q)).M(L / 2), w * (L - 2 * q) ** 2 / 8 - w * q * q / 2)
worst = lambda q: max(abs(Beam(L, udls=[(0, L, w)], supports=(q, L - q)).M(x)) for x in (q, L / 2))
assert worst(a * L) < min(worst(a * L - 0.05), worst(a * L + 0.05))
T = lambda x: Beam(9, [(x, 20), (x + 3, 10)])
eq("s2 formula", T(2).M(2), (240 * 2 - 30 * 4) / 9); eq("s2 M", sf(T(4).M(4)), 53.3); assert T(4).M(4) > max(T(3.9).M(3.9), T(4.1).M(4.1))
eq("s2 single", 30 * 9 / 4, 67.5); eq("s2 pct", round(100 * (1 - T(4).M(4) / 67.5)), 21)

# Quiz
eq("q4", (2 * 3) ** 2 / 3 ** 2, 4); eq("q7", (1 / 8) / (1 / 4), 0.5); eq("q8", 2 * 3, 6)
print("ok")
