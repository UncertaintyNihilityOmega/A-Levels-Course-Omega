# checks/eng.statics.py: recomputes every number in the chapter from unrounded values
from math import isclose, sin, cos, tan, atan, atan2, radians, degrees, hypot, sqrt, pi

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3):
    return float(f"{x:.{n}g}")   # n significant figures
g = 9.81
S = lambda a: sin(radians(a)); C = lambda a: cos(radians(a)); Tn = lambda a: tan(radians(a))

def solve3(A, b):
    """Gaussian elimination for the three equations of equilibrium"""
    M = [r + [v] for r, v in zip(A, b)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(3):
            if r != i:
                f = M[r][i] / M[i][i]; M[r] = [a - f * c for a, c in zip(M[r], M[i])]
    return [M[i][3] / M[i][i] for i in range(3)]

# warm-up
eq("w1", sf(75 * g), 736); eq("w2x", sf(200 * C(30)), 173); eq("w2y", 200 * S(30), 100); eq("w3", 60 * 0.25, 15)

# moment eg
Fx, Fy = 250 * C(40), 250 * S(40)
eq("Fx", sf(Fx, 4), 191.5); eq("Fy", sf(Fy, 4), 160.7); Mo = 0.6 * Fy - 0.4 * Fx
eq("m96", sf(0.6 * Fy), 96.4); eq("m76", sf(0.4 * Fx), 76.6); eq("M", sf(Mo), 19.8); eq("d", sf(Mo / 250), 0.0793)
eq("d perp", Mo / 250, abs(0.6 * S(40) - 0.4 * C(40))); eq("AB", sf(hypot(0.6, 0.4), 2), 0.72)

# couples
eq("wrench", 150 * 0.24, 36); eq("lever", 400 * 0.35, 140)

# bracket: unknowns H, V, T; rows: x, y, moments about A
H, V, T = solve3([[1, 0, -C(35)], [0, 1, S(35)], [0, 0, 1.2 * S(35)]], [0, 2.4, 2.0 * 0.9 + 0.4 * 0.6])
eq("T", sf(T), 2.96); eq("H", sf(H), 2.43); eq("V", sf(V), 0.70); eq("Vsum", sf(T * S(35)), 1.70); eq("2.04", 2.0 * 0.9 + 0.4 * 0.6, 2.04)
eq("RA", sf(hypot(H, V)), 2.53); eq("ang", round(degrees(atan2(V, H)), 1), 16.1)
eq("check B", V * 1.2, 2.0 * 0.3 + 0.4 * 0.6)
Tend = (2.0 * 1.2 + 0.24) / (1.2 * S(35)); eq("Tend", sf(Tend), 3.84); eq("Twall", sf(0.24 / (1.2 * S(35)), 2), 0.35)
assert 3 > T and 3 < Tend < 5

# three-force
T3 = 2.0 * 0.9 / (1.2 * S(35)); H3, V3 = T3 * C(35), 2.0 - T3 * S(35)
eq("T3", sf(T3), 2.62); eq("R3", sf(hypot(H3, V3)), 2.20); eq("P", sf(0.30 * Tn(35)), 0.210)
eq("ang3", round(degrees(atan2(V3, H3)), 1), 13.1); eq("concurrent", degrees(atan(0.30 * Tn(35) / 0.9)), degrees(atan2(V3, H3)))

# pliers
Q = 80 * 120 / 25; eq("Q", Q, 384); eq("pin", 80 + Q, 464); eq("MA", 120 / 25, 4.8)

# crane
RB = (180 * 2.5 - 60 * 1.0 + 20 * 5.5 + 50 * 12.5) / 5.0; RA = 310 - RB; eq("RB", RB, 225); eq("RA", RA, 85)
eq("rb check", RA * 5 - 60 * 6 - 180 * 2.5 + 20 * 0.5 + 50 * 7.5, 0)
Wt = (180 * 2.5 + 60 * 6.0 - 20 * 0.5) / 7.5; eq("810", 180 * 2.5 + 60 * 6, 810); eq("Wt", sf(Wt), 107); eq("Wt4", sf(Wt, 4), 106.7)
eq("8t", sf(8000 * g / 1000), 78.5); eq("75pc", sf(0.75 * Wt), 80.0); assert 8000 * g / 1000 < 0.75 * Wt
assert 60 * 1.0 < 180 * 2.5 + 20 * 5.5

# centroid L
A = [(2000, 10, 50), (1200, 50, 10)]; tot = sum(a for a, _, _ in A); eq("Atot", tot, 3200)
eq("xbar", sum(a * x for a, x, _ in A) / tot, 25); eq("ybar", sum(a * y for a, _, y in A) / tot, 35)

# gate
p = 1000 * g * 2.0 / 1000; eq("p", sf(p), 19.6); F = 0.5 * p * 1.5 * 2.0; eq("F", sf(F), 29.4)
eq("below", sf(0.3 + 2 / 3 * 2.0), 1.63); eq("third", sf(2.0 / 3), 0.667); R = F * (0.3 + 4 / 3) / 2.3; eq("R", sf(R), 20.9); eq("RH", sf(F - R, 2), 8.5); assert R < 25
F2 = 0.5 * 1000 * g * 2.3 * (1.5 * 2.3) / 1000; R2 = F2 * 2 / 3; eq("F2", sf(F2), 38.9); eq("R2", sf(R2), 25.9); assert R2 > 25
eq("pc h", round(100 * (2.3 / 2 - 1)), 15); eq("pc F", round(100 * (F2 / F - 1)), 32)
Rh = lambda h: 0.5 * g * 1.5 * h * h * (2.3 - h / 3) / 2.3
assert Rh(2.2) < 25 < Rh(2.3); eq("consistent", Rh(2.0), R); eq("consistent2", Rh(2.3), R2)

# friction on slope
eq("tan slide", round(degrees(atan(0.4))), 22)

# ladder eg
Wp = 80 * g; N = 150 + Wp; eq("Wp", sf(Wp), 785); eq("N", sf(N), 935)
Hw = (150 * 2.5 + Wp * 4.0) * C(70) / (5.0 * S(70)); eq("Hw", sf(Hw), 256); eq("muN", sf(0.3 * N), 280); assert Hw < 0.3 * N
d = (0.3 * N * 5.0 * S(70) / C(70) - 375) / Wp; eq("dmax", sf(d), 4.43); eq("top", round(5.0 - d, 2), 0.57); eq("muN4", sf(0.3 * N, 4), 280.4)
H75 = (150 * 2.5 + Wp * 5.0) * C(75) / (5.0 * S(75)); eq("H75", sf(H75, 2), 230); assert H75 < 0.3 * N
eq("1in4", round(degrees(atan(4))), 76)   # "about 75 degrees" (HSE states 75)

# topple
W, mu = 350, 0.4; eq("slide", mu * W, 140); eq("tipA", sf(W * 0.225 / 1.10, 2), 72); eq("tipB", sf(W * 0.225 / 0.40), 197); eq("hcrit", W * 0.225 / 140, 0.5625)

# wedge
al, m = 8, 0.25
N1 = 5.0 / (C(al) - m * S(al)); G = N1 * (S(al) + m * C(al)); P = G + m * 5.0
eq("N1", sf(N1), 5.23); eq("f", sf(m * N1), 1.31); eq("G", sf(G), 2.02); eq("P", sf(P), 3.27); eq("floor f", m * 5, 1.25)
eq("2phi", round(2 * degrees(atan(m))), 28); assert al < 2 * degrees(atan(m))

# practice
eq("p1", sf(90 * 0.28 * S(60)), 21.8); eq("p2", 25 * 0.38, 9.5)
RBp = 6 * S(60) * 3 / 4; Hp = 6 * C(60); Vp = 6 * S(60) - RBp
eq("p3 RB", sf(RBp), 3.90); eq("p3 H", Hp, 3.0); eq("p3 V", sf(Vp), 1.30); eq("p3 R", sf(hypot(Hp, Vp)), 3.27); eq("p3 ang", round(degrees(atan2(Vp, Hp)), 1), 23.4)
eq("p4", sf((1600 * 40 + 2000 * 90) / 3600), 67.8)
eq("p5", 0.5 * 12 * 1.8, 10.8); eq("p5m", 10.8 * 0.6, 6.48)
eq("p6", sf(0.35 * 45 * g), 155); assert 120 < 0.35 * 45 * g < 180
eq("p7", sf(0.10 / 0.60, 2), 0.17); assert 0.10 / 0.60 < 0.25

# exam practice
Te = 180 * 1.2 / (1.6 * S(40)); eq("e2 T", sf(Te), 210); eq("e2 H", sf(Te * C(40)), 161); eq("e2 V", 180 - Te * S(40), 45)
RBp = (750 * 0.5 + 200 * 1.5) / 3.0; eq("e3 RB", RBp, 225); eq("e3 RA", 950 - RBp, 725); eq("e3 x", 200 * 1.5 / 750, 0.40)
He = (120 * 2.0 + 700 * 3.0) * C(65) / (4.0 * S(65)); eq("e4 H", sf(He), 273); eq("e4 muN", sf(0.35 * 820), 287); assert He < 287
de = (0.35 * 820 * 4.0 * S(65) / C(65) - 240) / 700; eq("e4 d", sf(de), 3.17)
Ah = pi * 40 ** 2; xb = (60000 * 150 - Ah * 220) / (60000 - Ah)
eq("e5 hole", round(Ah), 5027); eq("e5 area", round(60000 - Ah), 54973); eq("e5 x", round(xb, 1), 143.6); eq("e5 ang", round(degrees(atan(xb / 100)), 1), 55.1)
pt, pb = 1000 * g * 0.8 / 1000, 1000 * g * 2.0 / 1000; rect, tri = pt * 2.0 * 1.2, 0.5 * (pb - pt) * 2.0 * 1.2
eq("e6 pt", sf(pt), 7.85); eq("e6 pb", sf(pb), 19.6); eq("e6 rect", sf(rect), 18.8); eq("e6 tri", sf(tri), 14.1); eq("e6 diff", sf(pb - pt, 4), 11.77)
Rc = (rect * 0.6 + tri * 0.8) / 1.2; eq("e6 R", sf(Rc), 18.8); eq("e6 hinge", sf(rect + tri - Rc), 14.1); eq("e6 tot", sf(rect + tri, 4), 32.96); eq("e6 r4", sf(rect, 4), 18.84); eq("e6 t4", sf(tri, 4), 14.13)
for x, want in ((3.0, 17.2),):
    Tj = (8 * x + 1.8) / 1.5; eq("e7 T", sf(Tj), want); eq("e7 eq", Tj * S(30) * 3.0, 8 * x + 1.2 * 1.5)
Tj = (8 * 3 + 1.8) / 1.5; eq("e7 H", sf(Tj * C(30)), 14.9); eq("e7 V", sf(9.2 - Tj * S(30), 2), 0.60); eq("e7 R", sf(hypot(Tj * C(30), 9.2 - Tj * S(30))), 14.9)

# stretch 1: three bricks, checked from the centroids
ends = [1 / 2, 1, 5 / 4]; eq("bricks", sum(ends) / 3, 11 / 12); eq("197", sf(11 / 12 * 215), 197)
# overhang edges measured from the tip: brick k (0 = top) starts at e[k]
e = [0, 0.5, 0.75, 11 / 12]
for k in range(3):
    com = sum(e[i] + 0.5 for i in range(k + 1)) / (k + 1); eq("stack balance", com, e[k + 1])
# stretch 2
mf, mw = 0.35, 0.25
th = degrees(atan((1 - mf * mw) / (2 * mf))); eq("s2 tan", sf((1 - mf * mw) / (2 * mf), 4), 1.304); eq("s2 th", round(th, 1), 52.5)
Nf = 1 / (1 + mf * mw); Nw = mf * Nf; eq("s2 moment", Nw * S(th) + mw * Nw * C(th), 0.5 * C(th))
eq("s2 smooth", round(degrees(atan(1 / (2 * mf))), 1), 55.0); eq("s2 diff", round(degrees(atan(1 / (2 * mf))) - th, 1), 2.5)

# spot the error
T6 = 600 * 1.0 / (2.0 * S(30)); eq("se T", T6, 600); eq("se H", sf(T6 * C(30), 2), 520); eq("se V", 600 - T6 * S(30), 300); eq("se wrong H", sf(300 * C(30), 2), 260); eq("se wrong V", 600 - 300 * S(30), 450)
print("ok")

# bracket force triangle (angles to 1 d.p. from the unrounded pin-force angle)
a3 = degrees(atan(0.30 * Tn(35) / 0.9))
eq("tri T-W", 90 - 35, 55); eq("tri R-W", round(90 - a3, 1), 76.9); eq("tri T-R", round(35 + a3, 1), 48.1)
eq("tri T", sf(2.00 * S(90 - a3) / S(35 + a3)), 2.62); eq("tri R", sf(2.00 * S(55) / S(35 + a3)), 2.20)
print("ok")
