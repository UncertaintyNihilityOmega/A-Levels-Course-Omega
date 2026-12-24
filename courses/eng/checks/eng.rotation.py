# checks/eng.rotation.py: recomputes every number in the chapter
from math import sqrt, isclose, sin, cos, radians, atan2, atan, degrees, hypot, pi

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def rad(N): return 2 * pi * N / 60
g = 9.81
# warm-up
eq("w1", sf(2 * pi * 5), 31.4); eq("w2", 60 / 12, 5); eq("w3", 20 * 100, 2000)
# motor start
w = rad(1450); eq("w", sf(w, 4), 151.8); eq("al", sf(w / 2.5), 60.7); th = 0.5 * w * 2.5
eq("th", sf(th), 190); eq("revs", sf(th / (2 * pi)), 30.2); eq("chk", sf(725 * 2.5 / 60), 30.2)
# parallel axis, arm, flywheel choice
m, L = 2.0, 1.0; eq("rod", m * L * L / 12 + m * (L / 2) ** 2, m * L * L / 3)
rod = 2.0 * 0.6 ** 2 / 3; gr = 1.5 * 0.6 ** 2; eq("rod", rod, 0.240); eq("gr", gr, 0.540); eq("arm", rod + gr, 0.780); assert gr > 2 * rod
eq("disc", 0.5 * 40 * 0.09, 1.8); eq("rim", 40 * 0.09, 3.6)
# figures: torque profile areas
def area(a, b, N=100000):
    h = (b - a) / N
    return sum(80 * 1.5 * sin(2 * (a + (i + 0.5) * h)) for i in range(N)) * h
eq("lobe", area(0, pi / 2), 120, 1e-6); eq("lobe2", area(pi / 2, pi), -120, 1e-6)
eq("tmax", 80 * 2.5, 200); eq("tmin", 80 * -0.5, -40)
# grinding wheel
I = 0.5 * 3.6 * 0.01; w = rad(2850); eq("I", I, 0.018); eq("w", sf(w, 4), 298.5); al = 0.5 / I
eq("al", sf(al), 27.8); eq("t", sf(w / al), 10.7); eq("E", sf(0.5 * I * w * w), 802); eq("coast a", sf(0.1 / I), 5.56); eq("coast t", sf(w / (0.1 / I)), 53.7); eq("ratio", (w / (0.1 / I)) / (w / al), 5, 1e-9)
# winch
a = (200 - 100 * g * 0.15) / (100 * 0.15 + 0.8 / 0.15); F = 100 * (g + a)
eq("mgr", 100 * g * 0.15, 147.15, 1e-9); eq("a", sf(a), 2.60); eq("F", sf(F), 1240); eq("Ff", sf(F, 5), 1240.9)
eq("drum", sf(200 - F * 0.15), 13.9); eq("Ia", sf(0.8 * a / 0.15), 13.9); eq("al", sf(a / 0.15, 4), 17.33); eq("W", sf(100 * g), 981)
# rolling
v = lambda b: sqrt(2 * g * 0.5 / (1 + b))
eq("sph", sf(v(0.4)), 2.65); eq("disc", sf(v(0.5)), 2.56); eq("hoop", sf(v(1)), 2.21)
me = 4 * 0.9 / 0.09; eq("me", me, 40); eq("pc", round(100 * me / 1600, 1), 2.5)
# skater
f2 = 3.6 * 1.8 / 1.2; eq("f2", f2, 5.4); K1 = 0.5 * 3.6 * (2 * pi * 1.8) ** 2; K2 = 0.5 * 1.2 * (2 * pi * 5.4) ** 2
eq("K1", sf(K1), 230); eq("K2", sf(K2), 691); eq("x3", K2 / K1, 3, 1e-9)
# clutch
w1 = rad(2000); w2 = 0.25 * w1 / 0.35; E1 = 0.5 * 0.25 * w1 ** 2; E2 = 0.5 * 0.35 * w2 ** 2
eq("w1", sf(w1, 4), 209.4); eq("w2", sf(w2, 4), 149.6); eq("rpm", sf(w2 * 60 / (2 * pi)), 1430)
eq("E1", sf(E1), 5480); eq("E2", sf(E2), 3920); eq("lost", sf(E1 - E2), 1570); eq("t", sf(0.1 * w2 / 60, 2), 0.25); eq("frac", round(100 * (E1 - E2) / E1), 29)
# engine flywheel example
w = rad(600); eq("w", sf(w, 4), 62.83); eq("I", sf(120 / (w * w * 0.02)), 1.52); eq("lo", 600 * 0.99, 594); eq("hi", 600 * 1.01, 606)
# widget figures (same model as widgets/eng-flywheel.js: T0 = 100 N m)
def fluct(press, T0=100, N=36000):
    E = lo = hi = 0.0
    for i in range(N):
        th = (i + 0.5) * 2 * pi / N
        Td = T0 * (1 + 1.5 * sin(2 * th)); TL = (6 * T0 if pi <= th < 4 * pi / 3 else 0) if press else T0
        E += (Td - TL) * 2 * pi / N; lo = min(lo, E); hi = max(hi, E)
    return hi - lo
dE = fluct(False); eq("dE", dE, 150, 0.01)
Cs = dE / (2 * w * w); eq("ripple", sf(Cs * 600), 11.4)
eq("double I", sf(dE / (4 * w * w) * 600), 5.7); eq("double N", sf(dE / (2 * (2 * w) ** 2) * 1200), 5.7)
eq("press", sf(fluct(True), 2), 420); assert 2.7 < fluct(True) / dE < 2.9
# press
w = rad(120); eq("P", 3000 * 2, 6000); eq("T", sf(3000 / (2 * pi)), 477); dE = 3000 - 3000 / 6; eq("dE", dE, 2500)
I = dE / (w * w * 0.1); eq("w", sf(w, 4), 12.57); eq("I", sf(I), 158); eq("m", sf(I / 0.36), 440); eq("I4", sf(I, 4), 158.3)
eq("noFW", 3000 / (1 / 12), 36000, 1e-6); eq("rim v", sf(w * 0.6, 2), 7.5); eq("lo", 120 * 0.95, 114); eq("hi", 120 * 1.05, 126)
# flywheel bus
I = 0.5 * 1500 * 0.64; a1, a2 = rad(3000), rad(1500); E = 0.5 * I * (a1 ** 2 - a2 ** 2)
eq("I", I, 480); eq("w1", sf(a1, 4), 314.2); eq("w2", sf(a2, 4), 157.1); eq("E", sf(E), 17.8e6); eq("d", sf(0.8 * E / 1500 / 1000), 9.47); eq("E4", sf(E / 1e6, 4), 17.77)
eq("3/4", E / (0.5 * I * a1 ** 2), 0.75, 1e-12)
# gearbox
Im, IL = 2.0e-4, 0.50
def Tm(n, eta=1): return Im * n * 10 + IL * 10 / (n * eta)
eq("Ieq", Im + IL / 2500, 4.0e-4); eq("T", Tm(50), 0.20); eq("Trot", Im * 500, 0.10); eq("Tl", 0.5 * 10 / (50 * 0.8), 0.125); eq("T80", Tm(50, 0.8), 0.225)
eq("T10", Tm(10), 0.52); eq("T200", Tm(200), 0.425); eq("T5", sf(Tm(5), 2), 1.0); eq("curve", 0.002 * 37 + 5 / 37, Tm(37)); eq("best", sqrt(IL / Im), 50)
# balancing
F = 0.010 * 0.15 * rad(3000) ** 2; eq("mud", sf(F), 148); assert 14.5 < F / g < 15.5
mr1, mr2 = 40 * 0.12, 30 * 0.12; R = hypot(mr1, mr2); ang = degrees(atan(mr2 / mr1))
eq("mr1", mr1, 4.8); eq("mr2", mr2, 3.6); eq("R", R, 6.0); eq("ang", sf(ang), 36.9); eq("mb", R / 0.15, 40); eq("ang2", sf(ang + 180, 4), 216.9); eq("F", sf(R / 1000 * rad(3000) ** 2), 592)
x = 5.0 * cos(radians(30)) + 2.7 * cos(radians(150)); y = 5.0 * sin(radians(30)) + 2.7 * sin(radians(150))
eq("25", 25 * 0.20, 5.0); eq("15", 15 * 0.18, 2.7); R = hypot(x, y); ang = degrees(atan2(y, x))
eq("x", sf(x), 1.99); eq("y", sf(y), 3.85); eq("R", sf(R), 4.33); eq("ang", sf(ang), 62.6); eq("m", sf(R / 0.2), 21.7); eq("ang2", sf(ang + 180, 4), 242.6)
eq("w", sf(rad(900), 4), 94.25); eq("F", sf(R / 1000 * rad(900) ** 2), 38.5)
# spot the error
eq("wI", 0.5 * 4 * 0.25, 0.5); eq("wa", 2 / 0.5, 4); w = rad(600); eq("w", sf(w), 62.8); eq("wt", sf(w / 4), 15.7)
eq("I", 0.5 * 4 * 0.0625, 0.125); eq("a", 2 / 0.125, 16); eq("t", sf(w / 16), 3.93); eq("x4", (w / 4) / (w / 16), 4)
# practice
w = rad(720); eq("p1w", sf(w), 75.4); eq("p1a", sf(w / 12), 6.28); eq("p1n", 360 * 12 / 60, 72)
eq("p2", 0.5 * 6 * 0.04, 0.12); eq("p2a", 3 / 0.12, 25)
eq("p3", 3 * 1.44 / 3, 1.44); eq("p3c", 3 * 1.44 / 12, 0.36); eq("p3d", 3 * 0.36, 1.08)
w = rad(1500); eq("p4w", sf(w, 4), 157.1); eq("p4", sf(0.5 * 5 * w * w), 61700)
eq("p5", sf(40 * rad(3000)), 12600)
eq("p6", 0.4 * 90 / 0.6, 60); eq("p6a", 0.5 * 0.4 * 8100, 1620); eq("p6b", 0.5 * 0.6 * 3600, 1080)
eq("p7", 2 / 100, 0.02); eq("p8", 50 * 0.1 / 0.25, 20)
# exam practice
w = rad(1440); eq("x1w", sf(w, 4), 150.8); eq("x1", sf(1500 / w), 9.95)
I = 0.5 * 50 * 0.0625; w = rad(900); al = w / 150; eq("x2I", sf(I), 1.56); eq("x2a", sf(al), 0.628); eq("x2T", sf(I * al), 0.982); eq("x2n", 450 * 2.5, 1125)
eq("x3t", sf(sqrt(g * 1.5)), 3.84); eq("x3c", sf(sqrt(4 / 3 * g * 1.5)), 4.43)
Ie = 5e-4 + 0.8 / 400; eq("x4I", Ie, 2.5e-3); eq("x4T", Ie * 300, 0.75)
run = [0]
for A in (120, -180, 260, -100, 40, -140): run.append(run[-1] + A)
assert run == [0, 120, -60, 200, 100, 140, 0]
dE = max(run) - min(run); eq("x5dE", dE, 260); w = rad(900); I = dE / (w * w * 0.015); eq("x5I", sf(I), 1.95)
r = (2 * I / (7850 * pi * 0.030)) ** 0.25; eq("x5r", sf(r), 0.269); eq("x5d", sf(2 * r), 0.539); eq("x5I4", sf(I, 4), 1.951)
a = 25 * g / (25 + 15); F = 15 * a; eq("x6a", sf(a), 6.13); eq("x6F", sf(F), 92.0); eq("x6b", F, 25 * g - 25 * a); eq("x6W", 25 * g, 245.25)
v = sqrt(2 * a * 3); eq("x6v", sf(v), 6.07); eq("x6w", sf(v / 0.12), 50.5); eq("x6n", sf(v / 0.12 * 60 / (2 * pi)), 483)
x = 24 + 18 * cos(radians(120)); y = 18 * sin(radians(120)); R = hypot(x, y); ang = degrees(atan2(y, x))
eq("x7a", 0.3 * 80, 24); eq("x7b", 0.2 * 90, 18); eq("x7x", x, 15, 1e-9); eq("x7y", sf(y), 15.6); eq("x7R", sf(R), 21.6); eq("x7g", sf(ang), 46.1)
eq("x7m", sf(R / 0.1), 216); eq("x7ang", sf(ang + 180), 226); eq("x7w", sf(rad(1200), 4), 125.7); eq("x7F", sf(R / 1000 * rad(1200) ** 2), 342)
# stretch
al = 3 * g / (2 * 3.0); eq("s2a", sf(al), 4.91); eq("s2t", sf(al * 3), 14.7); om = sqrt(3 * g / 3.0); eq("s2w", sf(om), 3.13); eq("s2v", sf(om * 3), 9.40)
# quiz
eq("q1", sf(rad(300), 2), 31); eq("q1b", sf(300 * 2 * pi, 2), 1900); eq("q5", 0.9 / 9, 0.1)
# hoop stress of a spinning rim
eq("press sigma", sf(7850 * 7.5 ** 2 / 1e6, 2), 0.44)
vs = sqrt(200e6 / 7850); vc = sqrt(300e6 / 1550)
eq("rim vs", sf(vs), 160); eq("rim ws", sf(vs / 0.5), 319); eq("rim ns", sf(vs / 0.5 * 60 / (2 * pi)), 3050); eq("rim es", sf(vs ** 2 / 2 / 1000), 12.7)
eq("rim vc", sf(vc), 440); eq("rim nc", sf(vc / 0.5 * 60 / (2 * pi)), 8400); eq("rim ec", sf(vc ** 2 / 2 / 1000), 96.8)
eq("rim es4", sf(vs ** 2 / 2, 4), 12740); eq("rim ec4", sf(vc ** 2 / 2, 4), 96770); eq("rim ms", sf(3.6e6 / (vs ** 2 / 2)), 283); eq("rim mc", sf(3.6e6 / (vc ** 2 / 2), 2), 37)
eq("rim ratio", sf((vc / vs) ** 2, 2), 7.6); eq("disc factor", sf((3 + 0.3) / 8, 2), 0.41)
# feeder with a load torque
eq("fd n20", 20 * 120, 2400); eq("fd n40", 40 * 120, 4800); L = 1.2 * 12 + 15; eq("fd load", L, 29.4)
t20 = 5e-4 * 240 + L / 17; t40 = 5e-4 * 480 + L / 34
eq("fd a20", 5e-4 * 240, 0.12); eq("fd b20", sf(L / 17), 1.73); eq("fd t20", sf(t20), 1.85); eq("fd a40", 5e-4 * 480, 0.24); eq("fd b40", sf(L / 34, 2), 0.86); eq("fd t40", sf(t40), 1.10); eq("fd steady", sf(15 / 17, 2), 0.88)
# rolling down a slope by forces
th = radians(20)
for beta, mu, a, t in ((0.5, 0.121, 2.24, 1.16), (1.0, 0.182, 1.68, None)):
    eq("roll mu", sf(beta * sin(th) / cos(th) / (1 + beta)), mu)
    eq("roll a", sf(g * sin(th) / (1 + beta)), a)
    if t: eq("roll t", sf(sqrt(3 / (g * sin(th) / (1 + beta)))), t)
assert 0.121 < 0.15 < 0.182
a_slip = g * (sin(th) - 0.15 * cos(th)); eq("slip a", sf(a_slip), 1.97); eq("slip t", sf(sqrt(3 / a_slip)), 1.23)
print("ok")
