# checks/eng.motors.py: recomputes every number in the chapter from one d.c. motor model and the machine formulae
from math import isclose, pi, sqrt, sin, cos, radians, log

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

class Motor:
    def __init__(s, V, R, K, Tf=0.0): s.V, s.R, s.K, s.Tf = V, R, K, Tf
    def I(s, w): return (s.V - s.K * w) / s.R
    def T(s, w): return s.K * s.I(w) - s.Tf
    def Ts(s): return s.T(0)
    def w0(s): return (s.V - s.Tf / s.K * s.R) / s.K
    def speed(s, TL): return (s.V - (TL + s.Tf) / s.K * s.R) / s.K
rpm = lambda w: w * 60 / (2 * pi)
rad = lambda n: n * 2 * pi / 60

# warm-up
eq("w1", 200 * 3e-3 / 0.1, 6.0); eq("w2w", sf(rad(1500)), 157); eq("w2", sf(10 * rad(1500) / 1000), 1.57); eq("w3", sf(sqrt(3) * 400 * 10 * 0.8 / 1000), 5.54)
# transformer
eq("Ns", 920 * 12 / 230, 48); eq("Is", 60 / 12, 5); eq("Ip", sf(60 / 230, 2), 0.26); eq("pw", sf(230 * 0.261), 60.0); eq("19", sf(5 / (60 / 230), 2), 19)
eq("444", sf(2 * pi / sqrt(2)), 4.44)
F = 230 / (4.44 * 50 * 920); eq("phi", sf(F * 1000), 1.13); eq("B", sf(F / 9e-4), 1.25); eq("refl", (10 / 1) ** 2 * 8, 800)
eff = lambda out, loss: out / (out + loss)
eq("full", sf(100 * eff(1e5, 1450)), 98.6); eq("half", sf(100 * eff(5e4, 250 + 300)), 98.9)
x = sqrt(250 / 1200); eq("x", sf(x), 0.456); eq("kva", sf(x * 100), 45.6); eq("best", sf(100 * eff(x * 1e5, 500)), 98.9)
assert eff(x * 1e5, 250 + x * x * 1200) >= max(eff(k * 1e3, 250 + (k / 100) ** 2 * 1200) for k in range(1, 101))
# transmission
I1, I2 = 1e8 / (sqrt(3) * 33e3), 1e8 / (sqrt(3) * 400e3); eq("i33", sf(I1), 1750); eq("i400", sf(I2), 144); eq("l33", sf(3 * I1 ** 2 * 2 / 1e6), 18.4); eq("l400", sf(3 * I2 ** 2 * 2 / 1e6), 0.125); eq("ratio", sf((I1 / I2) ** 2), 147)
# motor
m = Motor(12, 2.0, 0.050, 0.010)
eq("Is", m.I(0), 6); eq("Ts", m.Ts(), 0.29); eq("I0", m.Tf / m.K, 0.2); eq("E0", 12 - 0.2 * 2, 11.6); eq("w0", m.w0(), 232); eq("n0", sf(rpm(m.w0())), 2220)
eq("slope", m.K ** 2 / m.R, 0.00125)
w = m.speed(0.06); eq("wh", w, 184); eq("Ih", m.I(w), 1.40); eq("nh", sf(rpm(w)), 1760)
# fan operating point
c = 2e-6; wf = (-0.00125 + sqrt(0.00125 ** 2 + 4 * c * 0.29)) / (2 * c); eq("wf", sf(wf), 180); eq("Tf", sf(c * wf ** 2, 2), 0.065); eq("If", sf(m.I(wf)), 1.50); eq("fanbal", m.T(wf), c * wf ** 2)
eq("Pin", 12 * 1.4, 16.8); eq("Pout", sf(0.06 * 184), 11.0); eq("cu", 1.4 ** 2 * 2, 3.92); eq("fr", 0.01 * 184, 1.84); eq("eta", sf(100 * 11.04 / 16.8, 2), 66); eq("bal", 11.04 + 3.92 + 1.84, 16.8)
eq("stallP", 12 * 6, 72); Pm = 0.29 * 232 / 4; eq("Pmax", sf(Pm), 16.8); eq("IPm", sf(m.I(116)), 3.10); eq("etaPm", sf(100 * Pm / (12 * m.I(116)), 2), 45)
Ib = sqrt(0.2 * 6); eq("Ibest", sf(Ib), 1.10); emax = (1 - sqrt(0.2 / 6)) ** 2; eq("etamax", sf(100 * emax, 2), 67)
brute = max(m.T(k / 10) * k / 10 / (12 * m.I(k / 10)) for k in range(1, 2320)); eq("etacheck", brute, emax, 1e-4)
assert 6 / 1.4 > 4
tau = 2.5e-4 * 2 / 0.05 ** 2; eq("taum", tau, 0.2); eq("t90", sf(tau * log(10)), 0.461)

# robot
g = 9.81; F1 = 2 * g * sin(radians(10)); F2 = 0.02 * 2 * g * cos(radians(10)); F3 = 2 * 0.5
eq("Fg", sf(F1), 3.41); eq("Fr", sf(F2, 2), 0.39); eq("Fa", F3, 1.0); eq("Ft", sf(F1 + F2 + F3), 4.79); Fw = (F1 + F2 + F3) / 2; eq("Fw", sf(Fw), 2.40)
Tw = Fw * 0.040; eq("Tw", sf(Tw), 0.0959); eq("ww", 0.5 / 0.04, 12.5); eq("wn", sf(rpm(12.5)), 119)
r = Motor(6, 3.0, 0.0080, 0.0010); eq("rTs", r.Ts(), 0.015); eq("rw0", sf(r.w0()), 703); eq("rI0", r.Tf / r.K, 0.125)
T30 = Tw / (30 * 0.7); eq("T30", sf(T30), 0.00457); eq("w30", 30 * 12.5, 375); eq("av30", sf(r.T(375), 2), 0.0070); eq("marg", sf(r.T(375) / T30, 2), 1.5)
I30 = (T30 + 0.001) / 0.008; eq("I30", sf(I30, 2), 0.70); eq("V30", sf(0.008 * 375 + I30 * 3), 5.09); assert I30 < 0.8
T10 = Tw / (10 * 0.7); eq("T10", sf(T10), 0.0137); eq("av10", sf(r.T(125)), 0.0123); eq("I10", sf((T10 + 0.001) / 0.008), 1.84)
T50 = Tw / (50 * 0.7); eq("T50", sf(T50, 2), 0.0027); assert r.T(625) < 0.002 and r.T(625) < T50
Fl = 0.02 * 2 * g / 2; eq("Fl", sf(Fl), 0.196); eq("Tl", sf(Fl * 0.04), 0.00785); Il = (Fl * 0.04 / 21 + 0.001) / 0.008; eq("Il", sf(Il, 2), 0.17)
Itot = 2 * Il + 0.1; eq("Itot", sf(Itot, 2), 0.44); eq("Itot3", sf(Itot), 0.443); eq("time", sf(0.8 * 2.0 / Itot, 2), 3.6)
eq("Iclimb", sf(2 * I30 + 0.1), 1.49); eq("tclimb", sf(0.8 * 2 / (2 * I30 + 0.1), 1), 1)

# rotating field: sum of three fields has constant size 1.5
for wt in (0, 0.4, 1.3, 2.9):
    bx = sum(sin(wt - radians(a)) * cos(radians(a)) for a in (0, 120, 240)); by = sum(sin(wt - radians(a)) * sin(radians(a)) for a in (0, 120, 240))
    eq("bx", bx, 1.5 * sin(wt)); eq("by", by, -1.5 * cos(wt))
ns = lambda f, p: 60 * f / p
for p, n in zip((1, 2, 3, 4), (3000, 1500, 1000, 750)): eq("ns", ns(50, p), n)
s = (1500 - 1440) / 1500; eq("s", s, 0.04); eq("sf", s * 50, 2); eq("T55", sf(5500 / rad(1440)), 36.5); IL = 5500 / 0.87 / (sqrt(3) * 400 * 0.84); eq("IL", sf(IL), 10.9); eq("chk", sf(sqrt(3) * 400 * 10.9 * 0.84 / 1000, 2), 6.3)
eq("vfd", ns(30, 2), 900)
# stepper
eq("steps", 360 / 1.8, 200); eq("mm", 2.0 / 200, 0.010); eq("revs", 1000 / 200, 5); eq("v", 5 * 2.0, 10)
# PWM
eq("m25", 12 * 0.25, 3); eq("m75", 12 * 0.75, 9)
w = rad(1000); eq("pw", sf(w, 4), 104.7); eq("pE", sf(0.05 * w), 5.24); V = 0.05 * w + 1.4 * 2; eq("pV", sf(V), 8.04); eq("pD", sf(V / 12, 2), 0.67)
eq("ripple", sf(12 * 0.67 * 0.33 / (0.004 * 20000), 2), 0.033); eq("per", 1 / 20000 * 1e6, 50); eq("LR", 0.004 / 2 * 1000, 2)
# generator
w = rad(3000); eq("gw", sf(w), 314); E = 0.05 * w; eq("gE", sf(E), 15.7); I = E / 12; eq("gI", sf(I), 1.31); eq("gV", sf(10 * I), 13.1); eq("gP", sf(10 * I ** 2), 17.1); Tq = 0.05 * I + 0.01; eq("gT", sf(Tq), 0.0754); eq("gPin", sf(Tq * w), 23.7); eq("geta", sf(100 * 10 * I ** 2 / (Tq * w), 2), 72)
eq("regE", 0.05 * 300, 15); eq("regI", (15 - 12) / 2, 1.5)
# spot the error
w = rad(2000); eq("se w", sf(w), 209); eq("se wrong", 24 / 0.5, 48); E = 0.1 * w; eq("se E", sf(E), 20.9); I = (24 - E) / 0.5; eq("se I", sf(I), 6.11); eq("se T", sf(0.1 * I, 2), 0.61); eq("se n0", sf(rpm(240)), 2290)
# practice
eq("p1", 500 * 24 / 400, 30); eq("p1s", 120 / 24, 5); eq("p1p", 120 / 400, 0.3)
eq("p2", 0.02 * 6 / 1.5, 0.08); eq("p2w", 6 / 0.02, 300); E = 24 - 3 * 0.8; eq("p3", E, 21.6); eq("p3k", E / 360, 0.06)
eq("p4", sf(0.2 * rad(1500)), 31.4); eq("p5", (1000 - 960) / 1000, 0.04); eq("p6", 2000 / 400 * 60, 300); eq("p7", 0.35 * 24, 8.4); eq("p8", sf(100 * 400 / 420), 95.2); eq("p9", 10 / 5, 2)
# exam practice
E = 9 - 0.1 * 1.5; w = rad(5000); eq("e3E", E, 8.85); eq("e3w", sf(w), 524); eq("e3K", sf(E / w), 0.0169); eq("e3Tf", sf(E / w * 0.1 * 1000), 1.69); eq("e3Is", 9 / 1.5, 6)
I = 0.2 / 0.04; w = (18 - I) / 0.04; eq("e4I", I, 5); eq("e4w", w, 325); eq("e4P", 0.2 * w, 65); eq("e4in", 18 * I, 90); eq("e4eta", sf(100 * 65 / 90, 2), 72)
eq("e5", ns(50, 3) * 0.97, 970); eq("e5T", sf(7500 / rad(970)), 73.8); eq("e5f", 0.03 * 50, 1.5)
eq("e6f", sf(100 * eff(8000, 340)), 95.9); eq("e6h", sf(100 * eff(4000, 160)), 96.2); x = sqrt(100 / 240); eq("e6x", sf(x), 0.645); eq("e6k", sf(10 * x), 6.45)
TD = 5 * g * 0.025; wd = 0.1 / 0.025; eq("e7T", sf(TD), 1.23); eq("e7w", wd, 4); Tm = TD / 35; eq("e7Tm", sf(Tm), 0.0350); I = (Tm + 0.005) / 0.03; eq("e7I", sf(I), 1.33); V = 6.0 + I * 1.2; eq("e7V", sf(V), 7.60); eq("e7D", sf(V / 12, 2), 0.63); eq("e7Po", sf(5 * g * 0.1), 4.91); eq("e7Pi", sf(V * I), 10.1); eq("e7eta", sf(100 * 5 * g * 0.1 / (V * I), 2), 48)
# stretch
eq("s1w", 12 / 0.05, 240); eq("s1E", 0.5 * 2.5e-4 * 240 ** 2, 7.2)
# brute-force the run-up: energy lost as heat in the winding
w, heat, dt = 0.0, 0.0, 1e-5
for _ in range(400000):
    I = (12 - 0.05 * w) / 2; heat += I * I * 2 * dt; w += 0.05 * I / 2.5e-4 * dt
eq("s1 heat", heat, 7.2, 0.002)
n = 2 * 1.23 / 0.30; eq("s2n", n, 8.2); eq("s2w", sf(400 / (2 * n)), 24.4)
assert max(range(30, 400), key=lambda k: 400 * (1 / (k / 10) - 1.23 / ((k / 10) ** 2 * 0.3))) == 82
# transformer tests
eq("tt", sf(100 * eff(900, 50)), 94.7); eq("ttR", sf(32 / 4.35 ** 2), 1.69)
# measuring constants
eq("mcR", 1.0 / 0.5, 2.0); E = 6 - 0.2 * 2; eq("mcE", E, 5.6); eq("mcw", sf(rad(1070)), 112); eq("mcK", sf(E / rad(1070), 2), 0.050); eq("mcT", 0.05 * 0.2, 0.010)
# heating
P = 2 ** 2 * 2; eq("h8", P, 8); eq("hrise", P * 6, 48); eq("hT", 40 + 48, 88); eq("hI", sf(sqrt(10 / 2)), 2.24); eq("hs", 36 * 2, 72); eq("hfin", 72 * 6, 432); eq("htau", 6 * 40, 240)
eq("htime", sf(-240 * log(1 - 60 / 432), 2), 36); eq("hR", sf(2 * (1 + 0.0039 * 48)), 2.37); eq("hrms", 3 * sqrt(0.25), 1.5)
# induction curve
T = lambda s: 2 * 95 / (s / 0.2 + 0.2 / s); eq("Tstart", sf(T(1)), 36.5); eq("Trated", sf(T(0.04)), 36.5); eq("Tmax", T(0.2), 95); eq("nm", 1500 * 0.8, 1200)
assert max(T(k / 1000) for k in range(1, 1001)) <= 95 + 1e-9
eq("dol", sf(6 * 10.9, 2), 65); eq("star", sf(65 / 3, 2), 22); eq("startT", sf(36.5 / 3, 2), 12)
# brushless, stepper, servo
eq("bl f", 7 * 6000 / 60, 700); eq("bl s", 6 * 700, 4200); eq("teeth", 50 * 4, 200)
eq("servo", 1.0 + 90 / 120, 1.75); eq("servo d", 100 * 1.75 / 20, 8.75)
# new practice
eq("n1", 5 ** 2 * 0.5 * 4 + 25, 75); eq("n2", sf(sqrt(0.1 * 16 + 0.9)), 1.58)
eq("match", sqrt(200 / 8), 5); eq("wire d", sf(sqrt(5 / 0.261), 2), 4.4)
hb = Motor(24, 0.5, 0.04); eq("hb V", 0.04 * 400 + 4 * 0.5, 18); eq("hb D", 18 / 24, 0.75); eq("hb brake", 0.04 * 400 / 0.5, 32)
best = max(range(1, 1001), key=lambda k: k / (k * 100 + 250 + (k / 1000) ** 2 * 1200) if k else 0); assert abs(best / 1000 - sqrt(250 / 1200)) < 0.002, best
# quiz
eq("q1", 2 * 400 / 100, 8)
print("ok")
