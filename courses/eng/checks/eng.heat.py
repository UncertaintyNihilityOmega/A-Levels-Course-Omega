# checks/eng.heat.py: recomputes every number in the chapter
from math import pi, log, exp, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):   # half-up rounding to n significant figures
    from decimal import Decimal, ROUND_HALF_UP
    d = Decimal(repr(round(x, 12)))
    return float(d.quantize(Decimal(1).scaleb(d.adjusted() - n + 1), rounding=ROUND_HALF_UP))

S = 5.67e-8
KW = dict(copper=385, aluminium=205, steel=50, glass=0.8, concrete=0.8, brick=0.6, water=0.6, wood=0.12, wool=0.04, foam=0.033, air=0.024, block=0.15)
par = lambda *r: 1 / sum(1 / x for x in r)
cyl = lambda r1, r2, k, L: log(r2 / r1) / (2 * pi * k * L)
film = lambda h, r, L: 1 / (h * 2 * pi * r * L)
lmtd = lambda a, b: (a - b) / log(a / b)

# warm-up
eq("kelvin", 20 + 273, 293); eq("kWh", 2 * 3, 6); eq("MJ", 6 * 3.6, 21.6, 1e-9); eq("series V", 12 / 12 * 8, 8)
# conduction
eq("pane", KW["glass"] * 1.5 * 2 / 0.004, 600, 1e-9)
# cold store
r = [0.001 / KW["steel"], 0.1 / KW["foam"], 0.15 / KW["concrete"]]; R = sum(r)
eq("steel R", r[0], 0.00002, 1e-12); eq("foam R", sf(r[1], 4), 3.030); eq("conc R", r[2], 0.1875, 1e-12); eq("sum", sf(R, 4), 3.218)
q = 40 / R; eq("q", sf(q), 12.4); eq("Q", sf(q * 30), 373); eq("foam share", round(100 * r[1] / R), 94)
eq("kWh per day", round(q * 30 * 24 / 1000), 9)
# studs
rw, rt = 0.1 / 0.04, 0.1 / 0.12
eq("rw", rw, 2.5); eq("rt", sf(rt), 0.833)
c = 0.88 / rw + 0.12 / rt; eq("cond", c, 0.496, 1e-12); eq("R layer", sf(1 / c), 2.02); eq("more", round(100 * (c / (1 / rw) - 1)), 24); eq("stud share", round(100 * 0.12 / rt / c), 29)
eq("0.352", 0.88 / rw, 0.352, 1e-12); eq("0.144", 0.12 / rt, 0.144, 1e-12)
# panel heater
eq("nat", 8 * 1.4 * 35, 392, 1e-9); eq("fan", sf(25 * 1.4 * 35), 1230)
# house wall
wall = [0.04, 0.1025 / 0.6, 0.18, 0.1 / 0.15, 0.13]
Rb = sum(wall); Ra = Rb + 0.1 / 0.04
eq("brick R", sf(wall[1]), 0.171); eq("block R", sf(wall[3]), 0.667)
eq("Rb", sf(Rb, 4), 1.188); eq("Ub", sf(1 / Rb), 0.842); eq("Qb", sf(100 * 20 / Rb), 1680)
eq("Ra", sf(Ra, 4), 3.688); eq("Ua", sf(1 / Ra), 0.271); eq("Qa", sf(100 * 20 / Ra), 542)
eq("second layer", sf(1 / (Ra + 2.5)), 0.162)
# temperatures through the insulated wall (outside to inside)
layers = [0.04, 0.1025 / 0.6, 0.18, 2.5, 0.1 / 0.15, 0.13]
q = 20 / sum(layers); eq("q ins", sf(q), 5.42)
T = [0]
for x in layers: T.append(T[-1] + q * x)
for i, v in ((1, 0.2), (2, 1.1), (3, 2.1), (4, 15.7), (5, 19.3), (6, 20.0)): eq(f"T{i}", round(T[i], 1), v)
for i, v in ((0, 0.22), (1, 0.93), (2, 0.98), (3, 13.56), (4, 3.62), (5, 0.71)): eq(f"drop{i}", round(q * layers[i], 2), v)
eq("wool share", round(100 * 2.5 / sum(layers)), 68)
eq("dew depth mm", round((T[4] - 12) / (q * 2.5) * 100), 27)
# glazing
eq("single R", 0.13 + 0.004 / 0.8 + 0.04, 0.175, 1e-12); eq("single U", sf(1 / 0.175), 5.71)
eq("gap still", 0.012 / 0.024, 0.5, 1e-12)
Rd = 0.13 + 2 * 0.004 / 0.8 + 0.012 / 0.024 + 0.04; eq("dbl R", Rd, 0.68, 1e-12); eq("dbl U", sf(1 / Rd), 1.47)
base = 4 * S * 283**3; eq("4sT3", sf(base), 5.14)
def glaze(e1, e2, k):
    hr = base / (1 / e1 + 1 / e2 - 1); hg = k / 0.012 + hr
    R = 0.13 + 0.005 + 1 / hg + 0.005 + 0.04
    return hr, hg, 1 / hg, R, 1 / R
hr, hg, Rg, R, U = glaze(0.84, 0.84, 0.024)
eq("den", sf(2 / 0.84 - 1, 4), 1.381); eq("hr", sf(hr), 3.72); eq("hg", sf(hg), 5.72); eq("Rg", sf(Rg), 0.175); eq("R", sf(R), 0.355); eq("U", sf(U), 2.82)
hr, hg, Rg, R, U2 = glaze(0.10, 0.84, 0.024)
eq("den2", sf(1 / 0.1 + 1 / 0.84 - 1, 4), 10.19); eq("hr2", sf(hr), 0.504); eq("hg2", sf(hg), 2.50); eq("R2", sf(R), 0.579); eq("U2", sf(U2), 1.73)
assert 0.35 < 1 - U2 / U < 0.40
eq("argon", sf(glaze(0.10, 0.84, 0.016)[4]), 1.38)
# person
eq("conv", 4 * 1.7 * 10, 68, 1e-9)
eq("rad18", sf(0.95 * S * 1.7 * (303**4 - 291**4)), 115); eq("rad12", sf(0.95 * S * 1.7 * (303**4 - 285**4)), 168)
assert 4.8 < 4 * 0.9 * S * 293**3 < 5.4
# flask
d = S * (363**4 - 293**4); eq("flask sig", sf(d), 567)
a, b = d / (2 / 0.9 - 1), d / (2 / 0.03 - 1)
eq("flask plain q", sf(a), 464); eq("flask plain", sf(a * 0.1, 2), 46); eq("flask silver q", sf(b, 2), 8.6); eq("flask silver", sf(b * 0.1, 2), 0.86); eq("ratio", round(a / b), 54)
# steam pipe
Rs = cyl(0.040, 0.045, 50, 10); Ro = film(10, 0.045, 10)
eq("Rs", sf(Rs, 2), 3.7e-5); eq("Ro", sf(Ro), 0.0354); eq("bare", sf(160 / (Rs + Ro)), 4520)
Ri = cyl(0.045, 0.095, 0.04, 10); Ro2 = film(10, 0.095, 10)
eq("Ri", sf(Ri), 0.297); eq("Ro2", sf(Ro2), 0.0168); eq("tot", sf(Rs + Ri + Ro2), 0.314)
Q = 160 / (Rs + Ri + Ro2); eq("lag", sf(Q), 509); eq("surf", sf(20 + Q * Ro2), 28.5); eq("saved", sf((160 / (Rs + Ro) - Q) / 1000, 2), 4.0)
eq("rc wool", 0.04 / 10, 0.004, 1e-12); eq("rc plastic", 0.2 / 10, 0.02, 1e-12)
# lumped: thermocouple and wooden ball
Lc = 0.001 / 6; eq("Lc", sf(Lc), 1.67e-4); eq("Bi", sf(100 * Lc / 50, 2), 3.3e-4)
tau = 7850 * 470 * Lc / 100; eq("tau tc", sf(tau), 6.15); eq("1pc", sf(tau * log(100)), 28.3)
eq("ball Lc", sf(0.1 / 6), 0.0167); eq("ball Bi", sf(10 * 0.1 / 6 / 0.12, 2), 1.4)
# mug
tau = 0.30 * 4180 / (20 * 0.032); eq("tau tea", round(tau), 1959); eq("tau min", sf(tau / 60), 32.7)
t = tau * log(70 / 40); eq("t tea", sf(t), 1100); eq("t min", round(t / 60), 18); eq("e^-0.56", round(exp(-0.56), 2), 0.57)
eq("plot tau", round(20 + 70 * exp(-32.7 / (tau / 60)), 1), 45.7, 0.11)
eq("plot 18.3", round(20 + 70 * exp(-18.3 / (tau / 60))), 60)
# oil cooler
Q = 0.5 * 2000 * 40; eq("Q oil", Q, 40000)
tco = 20 + Q / (0.4 * 4180); eq("tco", sf(tco), 43.9)
d1, d2 = 100 - tco, 40; eq("d1", sf(d1), 56.1); L = lmtd(d1, d2); eq("lm c", sf(L), 47.6); Ac = Q / (300 * L); eq("Ac", sf(Ac), 2.80)
e1, e2 = 80, 60 - tco; eq("e2", sf(e2), 16.1); Lp = lmtd(e1, e2); eq("lm p", sf(Lp), 39.8); Ap = Q / (300 * Lp); eq("Ap", sf(Ap), 3.35)
eq("less", round(100 * (1 - Ac / Ap)), 16); eq("arith", sf((d1 + d2) / 2), 48.0)
# heat sink
eq("bare tj", 40 + 12 * 62, 784); lim = (125 - 40) / 12 - 2.0; eq("Rsa max", sf(lim), 5.08)
for Rsa, want in ((9.0, 172), (4.8, 122), (1.9, 87)): eq("tj", round(40 + 12 * (2 + Rsa)), want)
eq("sink temp", 40 + 12 * 4.8, 97.6, 1e-9)
eq("fig tj", 40 + 12 * 6.8, 121.6, 1e-9); eq("fig case", 40 + 12 * 5.3, 103.6, 1e-9)
# spot the error
good = 0.8 * S * 0.25 * (473**4 - 293**4); bad = 0.8 * S * 0.25 * (200**4 - 20**4)
eq("bad", sf(bad), 18.1); eq("good", sf(good), 484); eq("times", round(good / bad), 27)
# practice
eq("p1", 50 * 0.5 * 20 / 0.02, 25000, 1e-6)
R = 0.002 / 50 + 0.06 / 0.04 + 0.001 / 50; eq("p2 R", sf(R, 4), 1.500); eq("p2 q", sf(160 / R), 107)
eq("p3", 12 * 0.06 * 45, 32.4, 1e-9)
R = 0.13 + 0.215 / 0.6 + 0.04; eq("p4 R", sf(R), 0.528); eq("p4 U", sf(1 / R), 1.89); eq("p4 add", sf(0.06 / 0.033), 1.82); eq("p4 R2", sf(R + 0.06 / 0.033), 2.35); eq("p4 U2", sf(1 / (R + 0.06 / 0.033)), 0.426)
eq("p5", sf(0.9 * S * 1.2 * (353**4 - 288**4)), 530)
tau = 0.5 * 385 / (20 * 0.025); eq("p6 tau", tau, 385, 1e-9); eq("p6 t", sf(tau * log(6)), 690)
L = lmtd(45, 35); eq("p7", sf(L), 39.8); eq("p7 Q", sf(400 * L / 1000), 15.9)
eq("p8", 35 + 5 * (3 + 0.4 + 12), 112, 1e-9)
# exam practice
eq("x2a", sf(0.8 * 2 * 2 / 0.006), 533); R = 0.13 + 0.006 / 0.8 + 0.04; eq("x2 R", sf(R), 0.178); eq("x2b", sf(2 * 20 / R), 225)
eq("x2 films", round(533.3 * 0.17 / 2), 45)
U0 = 1 / 0.40; U1 = 1 / (0.40 + 0.27 / 0.04)
eq("x3 U0", U0, 2.5); eq("x3 R", 0.27 / 0.04, 6.75, 1e-12); eq("x3 U1", sf(U1), 0.140); P = (U0 - U1) * 45 * 11; eq("x3 P", sf(P / 1000), 1.17); eq("x3 P4", sf(P / 1000, 4), 1.168); eq("x3 E", sf(P * 5000 / 1000), 5840)
Ro = film(8, 0.030, 20); eq("x4 Ro", sf(Ro), 0.0332); eq("x4 bare", sf(70 / Ro / 1000), 2.11)
Rf = cyl(0.030, 0.060, 0.033, 20); Ro2 = film(8, 0.060, 20)
eq("x4 Rf", sf(Rf), 0.167); eq("x4 Ro2", sf(Ro2), 0.0166); eq("x4 tot", sf(Rf + Ro2), 0.184); Q = 70 / (Rf + Ro2); eq("x4 Q", sf(Q), 381); eq("x4 surf", sf(20 + Q * Ro2), 26.3)
qc = 6 * 0.8 * 40; eq("x5 conv", qc, 192, 1e-9)
for e, rad, tot in ((0.9, 201, 393), (0.1, 22.3, 214)):
    qr = e * S * 0.8 * (333**4 - 293**4); eq("x5 rad", sf(qr), rad); eq("x5 tot", sf(qc + qr), tot)
Q = 1.2 * 2200 * 80; eq("x6 Q", Q, 211200, 1e-6); tco = 20 + Q / (0.8 * 4180); eq("x6 tco", sf(tco), 83.2)
d1 = 150 - tco; eq("x6 d1", sf(d1), 66.8); L = lmtd(d1, 50); eq("x6 lm", sf(L), 58.0); eq("x6 A", sf(Q / (350 * L)), 10.4)
eq("x7 extra", 8 * 1.8, 14.4, 1e-9); eq("x7 Rsa", sf((120 - 45 - 14.4) / 16), 3.79)
eq("x7 sink", 45 + 16 * 3, 93); eq("x7 tj", sf(93 + 14.4), 107)
tau = 0.25 * 900 * 3.0; eq("x7 tau", tau, 675); eq("x7 t", sf(tau * log(100)), 3110); eq("x7 min", round(tau * log(100) / 60), 52)
# stretch
t = 917 * 3.34e5 * 0.1**2 / (2 * 2.2 * 10); eq("ice", sf(t), 69600); eq("ice h", round(t / 3600), 19); eq("ice 200", round(4 * t / 3600), 77)
for a, K, C in ((0.90, 336, 63), (0.25, 244, -29)):
    T = (a * 1360 / (2 * 0.85 * S)) ** 0.25; eq("panel K", round(T), K); eq("panel C", round(T - 273), C)
eq("panel num", 0.9 * 1360, 1224, 1e-9); eq("panel den", sf(2 * 0.85 * S), 9.64e-8)
print("ok")
