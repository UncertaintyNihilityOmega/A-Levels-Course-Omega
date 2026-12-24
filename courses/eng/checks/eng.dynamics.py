# checks/eng.dynamics.py: recomputes every number in the chapter
from math import sqrt, isclose, sin, cos, radians, asin, degrees, exp, tanh, pi

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

g = 9.81
# warm-up
eq("w1v", 1.5 * 8, 12); eq("w1s", 0.5 * 1.5 * 64, 48); eq("w2", 5 / 2, 2.5); eq("w3", 0.30 * 200, 60)
# crate
N = 60 * g; F = 0.30 * N; a = (240 - F) / 60
eq("N", sf(N), 589); eq("F", sf(F), 177); eq("a", sf(a), 1.06); eq("v", sf(3 * a), 3.17); eq("a max", 240 / 60, 4)
# incline widget (g = 10)
W = 10 * 10 * sin(radians(20)); Fm = 0.25 * 10 * 10 * cos(radians(20))
eq("w comp", sf(W), 34.2); eq("fmax", sf(Fm), 23.5)
eq("m2 low", sf((W - Fm) / 10, 2), 1.1); eq("m2 high", sf((W + Fm) / 10, 2), 5.8)
# car and trailer
a = (4200 - 400 - 250) / 2100; T = 250 + 600 * a
eq("a", sf(a), 1.69); eq("T", sf(T), 1260); eq("car side", round(4200 - 400 - T), 2536); eq("car ma", round(1500 * a), 2536); eq("share", round(100 * T / 4200), 30)
ab = -(6000 + 650) / 2100; eq("brake a", sf(ab), -3.17); eq("brake T", round(250 + 600 * ab), -1650)
# lift
T1 = 1600 * (g + 1); T2 = 1300 * (g - 1)
eq("T1", sf(T1), 17300); eq("T2", sf(T2, 4), 11450); eq("drive", sf(T1 - T2), 5840)
eq("T1r", round(T1), 17296); eq("T2r", round(T2), 11453)
eq("steady F", (1600 - 1300) * g, 2943); eq("P", sf(2943 * 1.6), 4710); eq("no cw F", sf(1600 * g), 15700); eq("no cw P", sf(1600 * g * 1.6), 25100)
assert 2943 * 1.6 < 1600 * g * 1.6 / 5
# trolley
v = sqrt((250 * g * 1.2 - 150 * 8) / 125); V = 250 * v / 400
eq("PE", 250 * g * 1.2, 2943); eq("v", sf(v), 3.73); eq("V", sf(V), 2.33)
eq("KE1", round(0.5 * 250 * v * v), 1743); eq("KE2", round(0.5 * 400 * V * V), 1089); eq("lost", sf(0.5 * 250 * v * v - 0.5 * 400 * V * V), 654)
ar = (250 * g * 0.15 - 150) / 250; eq("ramp a", sf(ar), 0.872); eq("ramp v", sqrt(2 * ar * 8), v)
# electric car
roll = 0.010 * 1600 * g; drag = lambda u: 0.5 * 1.2 * 0.60 * u * u
eq("roll", sf(roll), 157); eq("drag", drag(30), 324); Ft = roll + drag(30)
eq("Ft", sf(Ft), 481); eq("P", sf(Ft * 30), 14400); eq("kmh", 30 * 3.6, 108)
# plots
eq("plot roll const", roll, 156.96, 1e-6); eq("plot drag const", 0.5 * 1.2 * 0.6, 0.36); eq("hill const", 1600 * g / 20, 784.8, 1e-6)
assert 20 < sqrt(roll / 0.36) < 21.5
assert 6.9 < roll * 45 / 1000 < 7.2 and 32 < 0.36 * 45 ** 3 / 1000 < 33.5
assert 39 < (roll * 45 + 0.36 * 45 ** 3) / 1000 < 41 and 37.5 < (roll + 0.36 * 900 + 784.8) * 30 / 1000 < 38.5
assert 74 < (roll + 0.36 * 45 ** 2 + 784.8) * 45 / 1000 < 76
# 100 km
E30 = Ft * 1e5; E20 = (roll + drag(20)) * 1e5
eq("E30", sf(E30 / 1e6), 48.1); eq("E30 kWh", sf(E30 / 3.6e6), 13.4); eq("d20", drag(20), 144); eq("F20", sf(roll + drag(20)), 301)
eq("E20", sf(E20 / 1e6), 30.1); eq("E20 kWh", sf(E20 / 3.6e6), 8.36); eq("save", round(100 * (1 - E20 / E30)), 37)
eq("range ratio", round(E30 / E20, 1), 1.6); eq("t30", round(1e5 / 30 / 60), 56); eq("t20", round(1e5 / 20 / 60), 83)
# delivery vehicle
c = sqrt(1 - 0.08 ** 2); grav = 2400 * g * 0.08; rr = 0.012 * 2400 * g * c; dr = 0.5 * 1.2 * 1.8 * 225
eq("cos", sf(c, 4), 0.9968); eq("grav", sf(grav, 4), 1884); eq("rr", sf(rr), 282); eq("dr", dr, 243)
tot = grav + rr + dr; eq("tot", sf(tot, 4), 2408); eq("Pw", sf(tot * 15), 36100); eq("Pm", sf(tot * 15 / 0.9), 40100)
# stopping
a = 0.70 * g; eq("a", sf(a), 6.87); eq("think", 30 * 0.7, 21); bd = 900 / (2 * a)
eq("brake", sf(bd), 65.5); eq("stop", sf(21 + bd), 86.5); eq("KE", 0.5 * 1600 * 900, 720000)
eq("wet", sf(900 / (2 * 0.4 * g)), 115)
eq("vt t", round(0.7 + 30 / a, 2), 5.07); eq("vt tb", sf(30 / a, 2), 4.4)
# regen
F = 1600 * 1.5; vs = 50000 / F; eq("F", F, 2400); eq("vs", sf(vs), 20.8)
t = (30 - vs) / 1.5; e1 = 50000 * t; e2 = 0.5 * 1600 * vs ** 2
eq("t", sf(t), 6.11); eq("e1", sf(e1), 306000); eq("e2", sf(e2), 347000); st = 0.8 * (e1 + e2)
eq("stored", sf(st), 522000); eq("kWh", sf(st / 3.6e6), 0.145); eq("pct", round(100 * st / 720000), 73)
assert 1600 * 1.0 * 30 == 48000
# impacts
eq("dp", 75 * 14, 1050); eq("Fav1", 1050 / 0.05 / 1000, 21); eq("Fav2", 1050 / 0.15 / 1000, 7)
eq("peak1", round(pi * 1050 / (2 * 0.05) / 1000), 33); eq("peak2", round(pi * 1050 / (2 * 0.15) / 1000), 11); eq("peak factor", round(pi / 2, 1), 1.6)
u = 50 / 3.6; a = u * u / 1.2; Fc = 1400 * a; tc = 1.2 / u
eq("u", sf(u, 4), 13.89); eq("a", sf(a), 161); eq("g mult", round(a / g), 16); eq("F", sf(Fc), 225000); eq("t", sf(tc), 0.0864)
eq("imp", sf(Fc * tc), 19400); eq("mu", sf(1400 * u), 19400); eq("x6", 0.60 / 0.10, 6)
# step table
vt = sqrt(20 * g / 1.0); eq("vt", sf(vt), 14.0)
def step(dt, n):
    v, rows = 0.0, []
    for _ in range(n):
        D = 1.0 * v * v; a = g - D / 20; rows.append((v, D, a, v + a * dt)); v += a * dt
    return v, rows
_, rows = step(0.5, 5)
want = [(0, 0, 9.81, 4.91), (4.91, 24.1, 8.61, 9.21), (9.21, 84.8, 5.57, 11.99), (11.99, 144, 2.62, 13.30), (13.30, 177, 0.96, 13.78)]
for r, w in zip(rows, want):
    eq("v0", r[0], w[0], 0.006); eq("D", r[1], w[1], 0.5 if w[1] > 100 else 0.05); eq("a", r[2], w[2], 0.006); eq("v1", r[3], w[3], 0.006)
eq("exact 2.5", sf(vt * tanh(g * 2.5 / vt)), 13.2); eq("euler 2.5", sf(step(0.5, 5)[0]), 13.8); eq("half step", sf(step(0.25, 10)[0]), 13.5)
# ball in oil
vt = 0.05 * g / 0.2; eq("vt", sf(vt), 2.45); eq("tau", 0.05 / 0.2, 0.25); eq("v", sf(vt * (1 - exp(-2))), 2.12); eq("frac", sf(1 - exp(-2), 4), 0.8647)
eq("63", round(100 * (1 - exp(-1))), 63)
# spot the error
eq("wrong KE", sf(0.5 * 1000 * 72 ** 2), 2.59e6); eq("wrong F", sf(2.592e6 / 40), 64800); eq("wrong a", round(64800 / 1000), 65)
eq("u", 72 / 3.6, 20); eq("KE", 0.5 * 1000 * 400, 200000); eq("F", 200000 / 40, 5000)
# practice
eq("p1", (3000 - 600) / 1200, 2); eq("p1t", 20 / 2, 10)
eq("p2", sf(750 * (g - 0.8)), 6760); eq("p2w", sf(750 * g), 7360)
a = 2 * g / 10; eq("p3a", sf(a), 1.96); eq("p3T", sf(8 * a), 15.7)
eq("p4", sf(400 * g * 0.5), 1960); eq("p4p", sf(400 * g * 0.5 / 0.75), 2620); eq("p4u", 400 * g * 0.5, 1962)
eq("p5", 0.5 * 2000 * 400 / 32, 12500); eq("p5a", 12500 / 2000, 6.25)
eq("p6", 0.16 * 30 / 0.005, 960)
r = 0.005 * 85 * g; d = 0.5 * 1.2 * 0.35 * 100; eq("p7r", sf(r), 4.17); eq("p7d", d, 21); eq("p7P", sf((r + d) * 10), 252)
eq("p8", 1.8 / 0.4, 4.5)
# exam
F = 900 * 1.2 + 500; eq("x1F", F, 1580); eq("x1P", F * 15, 23700)
eq("x2a", sf(70 * (g + 1.5)), 792); eq("x2b", sf(70 * (g - 1.5)), 582)
a = (12000 - 900 - 1500 - 8000 * g * 0.05) / 8000; T = 1500 + 5000 * g * 0.05 + 5000 * a
eq("x3a", sf(a), 0.710); eq("x3T", T, 7500, 1e-6)
KE = 0.5 * 12000 * 196; eq("x4KE", KE, 1176000); E = 0.6 * KE * 40; eq("x4E", sf(E / 1e6), 28.2); eq("x4k", sf(E / 3.6e6), 7.84); eq("x4p", round(E / 3.6e6 * 25), 196)
r = 0.011 * 3000 * g; d25 = 0.5 * 1.2 * 2.1 * 625; F = r + d25
eq("x5r", sf(r, 4), 323.7); eq("x5d", d25, 787.5); eq("x5F", sf(F), 1110); eq("x5F4", round(F), 1111); eq("x5P", sf(F * 25 / 0.88), 31600)
eq("x5R", sf(216e6 / (F / 0.88) / 1000), 171); F20 = r + 0.5 * 1.2 * 2.1 * 400
eq("x5d20", 0.5 * 1.2 * 2.1 * 400, 504); eq("x5F20", sf(F20), 828); eq("x5R20", sf(216e6 * 0.88 / F20 / 1000), 230)
assert 0.3 < (216e6 * 0.88 / F20) / (216e6 * 0.88 / F) - 1 < 0.37
u = sqrt(2 * g * 2); V = 500 * u / 800; R = (0.5 * 800 * V * V + 800 * g * 0.08) / 0.08
eq("x6u", sf(u), 6.26); eq("x6V", sf(V), 3.92); eq("x6R", sf(R), 84500)
a1 = (150 + 0.45 * 900) / 1200; v1 = 30 - 5 * a1; a2 = (150 + 0.45 * v1 * v1) / 1200; v2 = v1 - 5 * a2
eq("x7a", sf(a1), 0.463, 5e-4); eq("x7v1", sf(v1), 27.7); eq("x7a2", sf(a2), 0.412); eq("x7v2", sf(v2), 25.6)
eq("x7th", sf(degrees(asin(555 / (1200 * g)))), 2.70); eq("x7F", 150 + 0.45 * 900, 555)
# stretch
eq("s1F", 20 * 2, 40); eq("s1P", 40 * 2, 80); eq("s1K", 0.5 * 20 * 4, 40)
vb = (2000 / 0.72) ** (1 / 3); eq("s2v3", round(2000 / 0.72), 2778); eq("s2v", sf(vb), 14.1)
eq("s2E", sf(157 + 0.36 * vb ** 2 + 2000 / vb), 370)
# friction and a pulley (worked example)
W1 = 12 * g * sin(radians(30)); N1 = 12 * g * cos(radians(30)); F1 = 0.2 * N1
eq("fp W", sf(W1), 58.9); eq("fp N", sf(N1, 4), 101.9); eq("fp F", sf(F1), 20.4); eq("fp hold", sf(10 * g - W1), 39.2); assert 10 * g - W1 > F1
eq("fp W4", sf(W1, 4), 58.86); eq("fp F4", sf(F1, 4), 20.39); a1p = (10 * g - W1 - F1) / 22; T1p = 10 * g - 10 * a1p
eq("fp WF", sf(W1 + F1, 4), 79.25); eq("fp WF3", sf(W1 + F1), 79.2); eq("fp a", sf(a1p), 0.857); eq("fp T", sf(T1p), 89.5); assert W1 + F1 < T1p < 10 * g
eq("fp lo", sf((W1 - F1) / g), 3.92); eq("fp hi", sf((W1 + F1) / g), 8.08)
# exam: crate and pulley
W2 = 25 * g * sin(radians(35)); N2 = 25 * g * cos(radians(35)); F2 = 0.15 * N2
eq("cp W", sf(W2, 4), 140.7); eq("cp N", sf(N2, 4), 200.9); eq("cp F", sf(F2), 30.1); eq("cp F4", sf(F2, 4), 30.13); eq("cp hang", sf(8 * g), 78.5); eq("cp hold", sf(8 * g + F2, 4), 108.6); assert W2 > 8 * g + F2
a2p = (W2 - F2 - 8 * g) / 33; eq("cp net", sf(W2 - F2 - 8 * g, 4), 32.06); eq("cp a", sf(a2p), 0.971); eq("cp T", sf(8 * (g + a2p)), 86.3); eq("cp m", sf((W2 - F2) / g), 11.3)
# grip or power
Nd = 0.6 * 1600 * g; Fg = 0.9 * Nd; vs = 100000 / Fg; Rr = 0.01 * 1600 * g
eq("gp N", sf(Nd, 4), 9418); eq("gp F", sf(Fg), 8480); eq("gp F4", sf(Fg, 4), 8476); eq("gp v", sf(vs), 11.8); eq("gp kmh", sf(vs * 3.6, 2), 42)
eq("gp a0", sf((Fg - Rr) / 1600), 5.20); eq("gp drag", sf(0.36 * vs ** 2, 2), 50); eq("gp av", sf((Fg - Rr - 0.36 * vs ** 2) / 1600), 5.17)
eq("gp F30", sf(100000 / 30, 4), 3333); eq("gp R30", sf(Rr + 324), 481); eq("gp a30", sf((100000 / 30 - Rr - 324) / 1600), 1.78)
# exact fall with drag v^2
vt = sqrt(20 * g / 1.0); eq("tanh arg", sf(g * 2.5 / vt, 4), 1.751); eq("tanh v", sf(vt * tanh(g * 2.5 / vt)), 13.2); eq("vt", sf(vt), 14.0)
# projectiles
def fly(v, th, h):
    vx, vy = v * cos(radians(th)), v * sin(radians(th))
    t = (vy + sqrt(vy**2 + 2 * g * h)) / g
    return vx, vy, t, vx * t
vx, vy, t, x = fly(1.5, 0, 0.80); eq("p1 t", sf(t), 0.404); eq("p1 x", sf(x), 0.606)
vx, vy, t, x = fly(2.0, 20, 0.60); eq("p2 vx", sf(vx, 4), 1.879); eq("p2 vy", sf(vy), 0.684); eq("p2 t", sf(t), 0.426); eq("p2 x", sf(x), 0.801)
eq("level T", sf(2 * 2.0 * sin(radians(20)) / g), 0.139); eq("level R", sf(4 * sin(radians(40)) / g), 0.262)
vx, vy, t, x = fly(2.5, 30, 0.45); eq("q vx", sf(vx, 4), 2.165); eq("q vy", sf(vy), 1.25); eq("q t", sf(t), 0.456); eq("q x", sf(x), 0.987)
eq("q flat t", sf(sqrt(0.90 / g)), 0.303); eq("q flat x", sf(2.5 * sqrt(0.90 / g)), 0.757)
print("ok")
