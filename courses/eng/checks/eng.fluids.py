# checks/eng.fluids.py: recomputes every number in the chapter
from math import pi, sqrt, isclose

g, rw, rm, ra, patm = 9.81, 1000.0, 13600.0, 1.20, 101000.0

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def area(d):
    return pi * d * d / 4

def venturi(D1, D2, dp, Cd, rho=rw):
    b = area(D2) / area(D1)
    return Cd * area(D2) * sqrt(2 * dp / (rho * (1 - b * b)))

# warm-up
eq("w1 mass", sf(7850 * 0.002), 15.7); eq("w1 weight", sf(7850 * 0.002 * g), 154); eq("w2", 600 / 0.015, 40000); eq("w3", 3 ** 3 / 3, 9)

# lift
F = 1500 * g; eq("lift F", F, 14715)
f30 = F * (30 / 200) ** 2; eq("f30", sf(f30), 331); eq("travel", sf(0.5 * (200 / 30) ** 2), 22.2)
eq("work in", round(f30 * 0.5 * (200 / 30) ** 2), round(F * 0.5)); eq("work out", round(F * 0.5), 7358)
eq("strokes30", round(0.5 * (200 / 30) ** 2 / 0.10), 222); eq("f20", sf(F * (20 / 200) ** 2), 147); eq("strokes20", 0.5 * 100 / 0.1, 500)

# pressure
pg = 1025 * g * 12; eq("diver", round(pg), 120663); eq("diver kpa", sf(pg / 1000), 121); eq("diver abs", sf((patm + pg) / 1000), 222)
eq("shower p", sf(rw * g * 6 / 1000), 58.9); eq("shower h", sf(100000 / (rw * g)), 10.2)
eq("baro hg", sf(patm / (rm * g)), 0.757); eq("baro w", sf(patm / (rw * g)), 10.3)
eq("gas u", sf(rw * g * 0.085), 834)
dp = (rm - rw) * g * 0.120; eq("mano", round(dp), 14833); eq("mano kpa", sf(dp / 1000), 14.8); eq("mano hg only", sf(rm * g * 0.120 / 1000), 16.0)
eq("mano diff pct", round(100 * (rm * g * 0.120 - dp) / dp), 8)

# walls
F = 0.5 * rw * g * 36; eq("dam F", sf(F / 1000, 4), 176.6); eq("dam M", sf(F * 2 / 1000), 353)
F1 = 0.5 * rw * g * 5 * 16; F2 = 0.5 * rw * g * 5 * 2.5 ** 2
eq("lock F1", sf(F1 / 1000, 4), 392.4); eq("lock F2", sf(F2 / 1000, 4), 153.3); eq("h1", sf(4 / 3, 4), 1.333); eq("h2", sf(2.5 / 3, 3), 0.833)
net = F1 - F2; eq("lock net", sf(net / 1000, 4), 239.1)
Mo = F1 * 4 / 3 - F2 * 2.5 / 3; eq("lock M", sf(Mo / 1000, 4), 395.5); eq("Rtop", sf(Mo / 4.5 / 1000), 87.9); eq("Rbot", sf((net - Mo / 4.5) / 1000, 4), 151.2)

# hatch
ybar, A = 4.0, 3.0; F = rw * g * ybar * A; I = 1.5 * 2 ** 3 / 12; yp = ybar + I / (A * ybar)
eq("hatch F", sf(F / 1000, 4), 117.7); eq("I", I, 1.0); eq("yp", sf(yp, 4), 4.083); eq("catch", sf(F * (yp - 3) / 2 / 1000), 63.8)

# floating
eq("barge d", 30000 / (rw * 60), 0.5); eq("barge m", rw * 60 * 1.2, 72000); eq("per 0.1", rw * 60 * 0.1, 6000)
m = 0.025; Vw = m / rw * 1e6; a = pi * 0.25 ** 2
eq("Vw", Vw, 25.0); eq("V1100", sf(m / 1100 * 1e6, 4), 22.73); eq("stem A", sf(a, 4), 0.1963)
r1 = (Vw - m / 1100 * 1e6) / a; r2 = (Vw - m / 1200 * 1e6) / a
eq("rise1", sf(r1), 11.6); eq("V1200", sf(m / 1200 * 1e6, 4), 20.83); eq("dV2", sf(Vw - m / 1200 * 1e6, 4), 4.167); eq("rise2", sf(r2), 21.2); eq("second step", sf(r2 - r1, 2), 9.6)

# stability pontoon
KG = (4 * 0.6 + 2 * 3.0) / 6; eq("KG", KG, 1.4)
def pont(b, L=8.0, mass=6000):
    d = mass / (rw * L * b); BM = b * b / (12 * d); return d, BM, d / 2 + BM
d, BM, KM = pont(1.5); eq("d15", d, 0.5); eq("BM15", BM, 0.375); eq("KM15", KM, 0.625); eq("GM15", KM - KG, -0.775)
d, BM, KM = pont(2.5); eq("d25", d, 0.3); eq("BM25", sf(BM, 4), 1.736); eq("KM25", sf(KM, 4), 1.886); eq("GM25", sf(KM - KG, 2), 0.49)

# continuity
v1 = 0.5e-3 / area(0.019); eq("A1 hose", sf(area(0.019), 4), 2.835e-4); eq("v1", sf(v1), 1.76)
v2 = v1 * (19 / 8) ** 2; eq("v2", sf(v2), 9.95); eq("2.4", sf(19 / 8, 2), 2.4); eq("5.6", sf(19 ** 2 / 64, 2), 5.6)
Q0 = area(0.1) * 2; Q8 = area(0.08) * 1.5; eq("Q0", sf(Q0, 4), 0.01571); eq("Q8", sf(Q8, 3), 0.00754); eq("Q5", sf(Q0 - Q8, 3), 0.00817); eq("v5", sf((Q0 - Q8) / area(0.05)), 4.16)

# Bernoulli
p1 = 500 * (v2 ** 2 - v1 ** 2); eq("nozzle p", sf(p1 / 1000), 47.9)

# Venturi main
dp = (rm - rw) * g * 0.110; eq("vent dp", round(dp), 13597); eq("A2 75", sf(area(0.075), 4), 4.418e-3)
Q = venturi(0.15, 0.075, dp, 0.97); eq("vent Q", sf(Q), 0.0231); eq("vent v1", sf(Q / area(0.15)), 1.31)

# throat choice
def dp_for(Q, D2, Cd=0.97, D1=0.1):
    A2 = area(D2); return 500 * (Q / (Cd * A2)) ** 2 * (1 - (A2 / area(D1)) ** 2)
for D2, want in ((0.04, 47.2), (0.05, 18.6), (0.06, 8.33)):
    eq("throat", sf(dp_for(0.012, D2) / 1000), sf(want))
eq("low50", sf(dp_for(0.002, 0.05) / 1000, 2), 0.52); eq("low60", sf(dp_for(0.002, 0.06) / 1000, 2), 0.23)

# orifice
eq("A orif", sf(area(0.05), 4), 1.963e-3)
Q = venturi(0.1, 0.05, 20000, 0.61); eq("orif Q", sf(Q), 7.82e-3); eq("venturi same", round(venturi(0.1, 0.05, 20000, 0.97) * 1000), 12)

# Pitot
eq("air v", sqrt(2 * 1500 / ra), 50); eq("kmh", 50 * 3.6, 180); eq("alt", sf(sqrt(3000 / 1.0)), 54.8)

# tank drain
Ao = pi * 0.006 ** 2; eq("Ao", sf(Ao, 4), 1.131e-4)
Q = 0.62 * Ao * sqrt(2 * g * 0.9); eq("butt Q", sf(Q), 2.95e-4)
def tdrain(At, Ao, Cd, h1, h2): return 2 * At * (sqrt(h1) - sqrt(h2)) / (Cd * Ao * sqrt(2 * g))
t = tdrain(0.25, Ao, 0.62, 0.9, 0); eq("butt t", sf(t), 1530); eq("mins", round(t / 60), 25); eq("vol", 0.25 * 0.9, 0.225)
eq("const rate", round(0.225 / Q), 764); eq("twice", t / (0.225 / Q), 2.0, 1e-6)
eq("half", round(tdrain(0.25, Ao, 0.62, 0.9, 0.45)), 447); eq("rest", round(tdrain(0.25, Ao, 0.62, 0.45, 0)), 1080)

# spot the error
eq("se v2", 1.5 * 4, 6); eq("se p2", sf((200000 + 500 * (1.5 ** 2 - 36)) / 1000, 4), 183.1); eq("se wrong", sf((200000 + 500 * (2.25 - 9)) / 1000, 4), 196.6)
eq("cost good", round((200000 - (200000 + 500 * (2.25 - 36))) / 1000), 17); eq("cost bad", sf((500 * (9 - 2.25)) / 1000, 2), 3.4)

# practice
p = 1025 * g * 30; eq("pr1", sf(p / 1000), 302); eq("pr1a", sf((patm + p) / 1000), 403)
eq("pr2", sf(rw * g * 0.140 / 1000), 1.37)
F = 0.5 * rw * g * 81; eq("pr3 F", sf(F / 1000), 397); eq("pr3 M", sf(F * 3 / 1000, 4), 1192)
eq("pr4", sf(917 / 1025), 0.895)
eq("pr5 v", sf(1.2 * (50 / 30) ** 2), 3.33); eq("pr5 m", sf(rw * area(0.05) * 1.2), 2.36)
v2 = 2 * (100 / 60) ** 2; eq("pr6 v", sf(v2), 5.56); eq("pr6 p", sf((150000 + 500 * (4 - v2 ** 2) - rw * g * 3) / 1000), 107)
eq("pr7", sqrt(2 * 8000 / rw), 4.0)
v = sqrt(2 * g * 1.2); eq("pr8 v", sf(v), 4.85); ps = -0.5 * rw * v * v - rw * g * 0.8; eq("pr8 p", sf(ps / 1000), -19.6); eq("pr8 a", round(rw * g * 0.8), 7848); eq("pr8 b", round(0.5 * rw * v * v), 11772)
Ao = pi * 0.0125 ** 2; eq("pr9 A", sf(Ao), 4.91e-4); t = tdrain(2.0, Ao, 0.61, 1.5, 0.5); eq("pr9 t", sf(t), 1560); eq("pr9 min", round(t / 60), 26)

# exam practice
eq("ex1", 220 + 101, 321)
eq("ex2 F", 150 * 25, 3750); eq("ex2 s", 20 * 25, 500)
A = pi * 0.6 ** 2; F = rw * g * 3 * A; I = pi * 1.2 ** 4 / 64
eq("ex3 A", sf(A, 4), 1.131); eq("ex3 F", sf(F / 1000), 33.3); eq("ex3 I", sf(I, 4), 0.1018); eq("ex3 yp", sf(3 + I / (A * 3)), 3.03)
dp = rw * g * 0.045; eq("ex4 dp", sf(dp), 441)
v2 = sqrt(2 * dp / (ra * (1 - 0.0625))); eq("ex4 v", sf(v2), 28.0); eq("ex4 Q", sf(0.96 * area(0.1) * v2), 0.211)
d = 18000 / (rw * 24); eq("ex5 d", d, 0.75); BM = 9 / (12 * d); eq("ex5 BM", BM, 1.0); eq("ex5 GM", d / 2 + BM - 1.1, 0.275)
v = sqrt(2 * g * 3); eq("ex6 v", sf(v), 7.67); eq("ex6 Q", sf(0.95 * pi * 0.02 ** 2 * v), 9.16e-3)
eq("ex6 F", sf(0.5 * rw * g * 9 / 1000), 44.1); eq("ex6 Ao", sf(pi * 0.02 ** 2, 4), 1.257e-3)
t = tdrain(4.0, pi * 0.02 ** 2, 0.95, 3, 2); eq("ex6 t", round(t), 481)
v1 = 0.08 / area(0.2); v2 = 4 * v1; eq("ex7 v1", sf(v1), 2.55); eq("ex7 v2", sf(v2), 10.2)
p2 = 60000 + 500 * (v1 ** 2 - v2 ** 2); eq("ex7 p2", sf(p2 / 1000), 11.4); eq("ex7 abs", 60 + 101, 161)
vc = sqrt((161000 - 2340) / (500 * 15)); eq("ex7 vc", sf(vc), 4.60); eq("ex7 Qc", sf(vc * area(0.2) * 1000), 144)

# stretch: hemisphere
Ao = area(0.01); eq("st Ao", sf(Ao, 4), 7.854e-5)
t = 14 * pi * 0.3 ** 2.5 / (15 * 0.62 * Ao * sqrt(2 * g)); eq("hemi t", sf(t), 670); eq("hemi min", round(t / 60), 11)
# numerical cross-check of the integral
N = 200000; s = sum((2 * 0.3 * ((i + 0.5) * 0.3 / N) ** 0.5 - ((i + 0.5) * 0.3 / N) ** 1.5) for i in range(N)) * 0.3 / N
eq("hemi num", s, (4 / 3 - 2 / 5) * 0.3 ** 2.5, 1e-6)

# widget sentence: fourfold speed in 50 mm throat
eq("widget ratio", (100 / 50) ** 2, 4)
# FIX (reader): KB = d/2 for a box hull
eq("kb half draught", 0.50 / 2, 0.25)
print("ok")
