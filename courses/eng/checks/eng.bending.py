# checks/eng.bending.py: recomputes every number in the chapter from the data given in each question
from math import isclose, pi, sqrt

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def eq(label, got, want, n=None):
    if n:
        got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"

E, g = 210000, 9.81
rI = lambda b, d: b * d ** 3 / 12
rZ = lambda b, d: b * d * d / 6
cI = lambda d, di=0: pi * (d ** 4 - di ** 4) / 64

# warm-up
eq("w1", 5 * 4 ** 2 / 8, 10); eq("w2", 2000 / 50, 40)
eq("w3", sum((-3 + 6 * (i + 0.5) / 20000) ** 2 for i in range(20000)) * 6 / 20000, 18, 6)

# eg1 strip
eq("strip", E * 0.5 / 500, 210); eq("R100", E * 0.5 / 100, 1050)
# integration check of bd^3/12 and circle
n = 4000
eq("intrect", sum((-0.5 + (i + 0.5) / n) ** 2 for i in range(n)) / n, sf(1 / 12, 5), 5)

# eg2 board
eq("flat", rI(225, 38), 1.03e6, 3); eq("edge", rI(38, 225), 36.1e6, 3); eq("ratio", (225 / 38) ** 2, 35, 2); eq("area", 225 * 38, 8550)
# eg3 board stress
M = 800 * 1800 / 4; eq("M", M, 360000); eq("Z", rZ(225, 38), 54150); s = M / rZ(225, 38); eq("s", s, 6.65, 3); eq("sfac", 40 / s, 6.0, 2)

# eg4 and eg5 T section
parts = [(100 * 12, 126, rI(100, 12)), (12 * 120, 60, rI(12, 120))]
ybar = sum(a * y for a, y, _ in parts) / sum(a for a, _, _ in parts); eq("ybar", ybar, 90)
I = sum(Ic + a * (y - ybar) ** 2 for a, y, Ic in parts); eq("IT", I, 4.59e6, 3); eq("t1", rI(100, 12), 14400); eq("t2", 1200 * 36 ** 2, 1555200); eq("t3", rI(12, 120), 1728000); eq("t4", 1440 * 30 ** 2, 1296000)
eq("bot", 6e6 * 90 / I, 118, 3); eq("top", 6e6 * 42 / I, 54.9, 3)

# steel table and anchor values
eq("My203 (63.25 shown as 63.3)", 230e3 * 275 / 1e6, 63.25); a = sqrt(3200); eq("sq", a, 56.6, 3); eq("Zsq", a ** 3 / 6 / 1000, 30.2, 3); eq("Msq", a ** 3 / 6 * 275 / 1e6, 8.30, 3)
eq("Isq", a ** 4 / 12 / 1e4, 85, 2); eq("Zsqf", a ** 3 / 6 / 1000, 30, 2); eq("I4080", rI(40, 80) / 1e4, 171, 3); eq("Z4080", rZ(40, 80) / 1000, 43, 2)

# eg6 floor beam
eq("M", 12 * 36 / 8, 54); eq("Zreq", 54e6 / 275 / 1000, 196, 3)
defl = lambda w, L, I: 5 * w * L ** 4 / (384 * E * I)
eq("d203", defl(8, 6000, 2340e4), 27.5, 3); eq("lim", 6000 / 360, 16.7, 3); eq("d254", defl(8, 6000, 4413e4), 14.6, 3)
ws = 8 + 31 * g / 1000; eq("self", 31 * g / 1000, 0.304, 3); eq("ws", ws, 8.30, 3); eq("d254s", defl(ws, 6000, 4413e4), 15.1, 3); eq("Mf", 1.5 * ws * 36 / 8, 56.1, 3); eq("Mcap", 351e3 * 275 / 1e6, 96.5, 3)
V = 1.5 * ws * 3; eq("V", V, 37.4, 3); eq("tau", V * 1000 / (251.4 * 6.0), 24.8, 3)

# eg8 diving board
EI = 70000 * 2.0e6; P = 80 * g; w = 16 * g / 1000
a1 = P * 1800 ** 3 / (3 * EI); b1 = w * 1800 ** 4 / (8 * EI)
eq("P", P, 785, 3); eq("w", w * 1000, 157, 3); eq("a1", a1, 10.9, 3); eq("b1", b1, 1.47, 3); eq("sum", a1 + b1, 12.4, 3)
Mr = P * 1800 + w * 1800 ** 2 / 2; eq("Mr", Mr, 1.67e6, 3); eq("sr", Mr * 25 / 2.0e6, 20.8, 3); eq("fs", 260 / (Mr * 25 / 2.0e6), 12, 2)

# eg9 shelf
for mat, Em, rho, Iw, tw, mw in [("wood", 12000, 650, 66700, 14.7, 2.39), ("al", 70000, 2700, 11400, 8.19, 5.53), ("st", E, 7850, 3810, 5.68, 11.1)]:
    Ir = 5 * 0.3 * 800 ** 4 / (384 * Em * 2.0); t = (12 * Ir / 250) ** (1 / 3)
    eq(mat + " I", Ir, Iw, 3); eq(mat + " t", t, tw, 3); eq(mat + " m", 0.25 * t / 1000 * rho, mw, 3)
eq("cube", 3 ** (1 / 3), 1.44, 3)

# eg10 tube and rod
di = sqrt(60 ** 2 - 40 ** 2); eq("di", di, 44.7, 3); eq("wall", (60 - di) / 2, 7.6, 2)
Ir, It = cI(40), cI(60, di); eq("Ir", Ir, 1.26e5, 3); eq("Zr", Ir / 20, 6280, 3); eq("It", It, 4.40e5, 3); eq("Zt", It / 30, 14700, 3); eq("Ir3", It / Ir, 3.5, 2); eq("Zr3", (It / 30) / (Ir / 20), 2.3, 2)
# eg11 sandwich
Is = 2 * (rI(100, 1.0) + 100 * 10.5 ** 2); eq("Is", Is, 22100, 3); eq("Iss", rI(100, 2.0), 66.7, 3); eq("rat", Is / rI(100, 2.0), 330, 2)

# spot the error
eq("wI", rI(100, 50), 1.04e6, 3); eq("ws", 2e6 * 25 / rI(100, 50), 48, 2); eq("rI", rI(50, 100), 4.17e6, 3); eq("rs", 2e6 * 50 / rI(50, 100), 24)

# practice
eq("p1Z", rZ(60, 90), 81000); eq("p1", 3e6 / rZ(60, 90), 37.0, 3)
Zc = pi * 50 ** 3 / 32; eq("p2Z", Zc, 12270, 4); eq("p2", 1.2e6 / Zc, 97.8, 3)
Ib = rI(100, 150) - rI(90, 140); eq("p3I", Ib, 7.545e6, 4); eq("p3Z", Ib / 75, 1.01e5, 3)
eq("p4", 560e3 * 355 / 1e6, 199, 3); eq("p5", 90e6 / 275 / 1000, 327, 3)
I = rI(30, 20); eq("p6I", I, 20000); eq("p6d", 500 * 800 ** 3 / (3 * E * I), 20.3, 3); eq("p6s", 500 * 800 * 10 / I, 200)
I = rI(50, 150); eq("p7I", I, 1.406e7, 4); eq("p7d", 2000 * 3000 ** 3 / (48 * 12000 * I), 6.67, 3)
eq("p8", 1.5 * 12000 / (40 * 120), 3.75)
eq("p9", 2 * (rI(80, 10) + 800 * 55 ** 2), 4.85e6, 3)
I = rI(40, 80); eq("p10I", I, 1.707e6, 4); eq("p10R", E * I / 3e6 / 1000, 119, 3)

# exam practice
M = 1.2 * 2.5 ** 2 / 8; eq("x2M", M, 0.938, 3); eq("x2Z", rZ(47, 150), 176250); eq("x2s", M * 1e6 / rZ(47, 150), 5.32, 3)
di = 60.3 - 2 * 3.2; I = cI(60.3, di); eq("x3di", di, 53.9); eq("x3I", I, 2.35e5, 3); eq("x3s", 400 * 1500 * 30.15 / I, 77.1, 3); eq("x3d", 400 * 1500 ** 3 / (3 * E * I), 9.13, 3)
y = (800 * 5 + 900 * 55) / 1700; I = rI(80, 10) + 800 * (y - 5) ** 2 + rI(10, 90) + 900 * (55 - y) ** 2
eq("x4y", y, 31.5, 3); eq("x4h1", y - 5, 26.47, 4); eq("x4h2", 55 - y, 23.53, 4); eq("x4I", I, 1.67e6, 3); eq("x4t", 2e6 * y / I, 37.6, 3); eq("x4c", 2e6 * (100 - y) / I, 81.9, 3); eq("x4ytop", 100 - y, 68.5, 3)
# x5: tip deflection of a cantilever with UDL from the integrated expression
L, w = 1.0, 1.0; dl = lambda x: w * (L - x) ** 4 / 24 + w * L ** 3 * x / 6 - w * L ** 4 / 24
eq("x5a", dl(0), 0); assert abs((dl(1e-6) - dl(0)) / 1e-6) < 1e-5; eq("x5c", dl(L), 1 / 8)
M = 1.4 * 14 * 4.5 ** 2 / 8; eq("x6M", M, 49.6, 3); eq("x6Z", M * 1e6 / 275 / 1000, 180, 3)
eq("x6d", defl(14, 4500, 2340e4), 15.2, 3); eq("x6lim", 4500 / 360, 12.5); eq("x6d2", defl(14, 4500, 4413e4), 8.07, 3)
ws = 14 + 31 * g / 1000; eq("x6ws", ws, 14.30, 4); eq("x6d3", defl(ws, 4500, 4413e4), 8.24, 3); eq("x6Ms", 1.4 * ws * 4.5 ** 2 / 8, 50.7, 3)
I = 8503e4; a7 = defl(3, 5000, I); b7 = 10000 * 5000 ** 3 / (48 * E * I)
eq("x7a", a7, 1.37, 3); eq("x7b", b7, 1.46, 3); eq("x7s", a7 + b7, 2.83, 3); eq("x7lim", 5000 / 360, 13.9, 3); M = 3 * 25 / 8 + 10 * 5 / 4; eq("x7M", M, 21.9, 3); eq("x7st", M * 1e6 / 560e3, 39.1, 3)

# stretch
D = 300; b = D / sqrt(3); d = sqrt(D ** 2 - b ** 2)
eq("s1b", b, 173, 3); eq("s1d", d, 245, 3); eq("s1r", d / b, sqrt(2)); eq("s1Z", rZ(b, d), 1.73e6, 3)
# propped cantilever: R = 3wL/8
w = L = 1.0; R = 3 * w * L / 8
eq("s2tip", w * L ** 4 / 8 - R * L ** 3 / 3, 0); eq("s2wall", R * L - w * L * L / 2, -1 / 8); x = 3 * L / 8; eq("s2sag", R * x - w * x * x / 2, 9 / 128)
# cast iron T turned over, UB estimate
eq("ciT", 6e6 * 42 / 4.5936e6, 54.9, 3); eq("ciC", 6e6 * 90 / 4.5936e6, 118, 3)
fl = 2 * (rI(133.2, 7.8) + 133.2 * 7.8 * ((203.2 - 7.8) / 2) ** 2); wb = rI(5.7, 203.2 - 2 * 7.8)
eq("h", (203.2 - 7.8) / 2, 97.7); eq("fl", fl, 19.84e6, 4); eq("wb", wb, 3.14e6, 3); eq("tot", (fl + wb) / 1e4, 2298, 4); assert abs(1 - (fl + wb) / 2340e4) < 0.02
eq("flsh", fl / (fl + wb) * 100, 86, 2); assert abs(2 * 133.2 * 7.8 / 3200 - 2 / 3) < 0.03
# load part way along a cantilever
EI = E * 2.0e5; da = 600 * 1000 ** 3 / (3 * EI); th = 600 * 1000 ** 2 / (2 * EI)
eq("da", da, 4.76, 3); eq("th", th, 7.14e-3, 3); eq("thd", th * 500, 3.57, 3); eq("dt", da + th * 500, 8.33, 3)
eq("off", 10000 * 1000 ** 2 * 3000 ** 2 / (3 * E * 2340e4 * 4000), 1.53, 3)
# ruler
I = rI(25, 1.0); eq("labI", I, 2.08, 3); eq("labP", 0.05 * g, 0.49, 2); eq("labd", 0.05 * g * 200 ** 3 / (3 * E * I), 3.0, 2); eq("labt", (1.1 ** 3 - 1) * 100, 30, 1)
# post
eq("pd", 40000 / 10000, 4.0); Zp = 100 ** 3 / 6; eq("pb", 40000 * 30 / Zp, 7.2); eq("pmax", 4 + 7.2, 11.2); eq("pmin", 7.2 - 4, 3.2); eq("e6", 100 / 6, 16.7, 3)
# extra practice
I = rI(50, 150); eq("po", 5000 * 1000 ** 2 * 2000 ** 2 / (3 * 12000 * I * 3000), 13.2, 3)
Zt = 10 * 40 ** 2 / 6; eq("Zt", Zt, 2667, 4); eq("tb", 20000 * 5.0 / Zt, 37.5); eq("tmax", 20000 / 400 + 20000 * 5 / Zt, 87.5)
# Macaulay example (kN, m)
EIm = 210e6 * 2340e-8; RA = 20 * 4 / 6
br = lambda x: max(0.0, x - 2.0)
C1 = -(-RA / 6 * 6 ** 3 + 20 / 6 * br(6) ** 3) / 6
u = lambda x: -RA / 6 * x ** 3 + 20 / 6 * br(x) ** 3 + C1 * x
eq("mEI", EIm, 4914); eq("mRA", RA, 13.33, 4); eq("mC1", C1, 44.44, 4); eq("mt1", RA / 6 * 216, 480); eq("mt2", 20 / 6 * 64, 213.3, 4)
xm = max((i / 100000 * 6 for i in range(100001)), key=u)
eq("mx", xm, 2.73, 3); eq("mu", u(xm), 77.42, 4); eq("md", u(xm) / EIm * 1000, 15.8, 3); eq("m2", u(2) / EIm * 1000, 14.5, 3); eq("mf", 20 * 2 ** 2 * 4 ** 2 / (3 * EIm * 6) * 1000, 14.5, 3)
# glued planks
Ig = rI(100, 100); eq("gI", Ig, 8.33e6, 3); eq("gt", 5000 * 5000 * 25 / (Ig * 100), 0.75); eq("gl", 2 * rI(100, 50), 2.08e6, 3); eq("g4", Ig / (2 * rI(100, 50)), 4); eq("gr", 1.5 * 5000 / 10000, 0.75)
print("ok")
