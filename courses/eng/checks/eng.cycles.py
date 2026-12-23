# checks/eng.cycles.py: recomputes every number in the chapter from the data given in each question
from math import pi, sqrt, isclose
def sf(x, n=3): return float(f"{x:.{n}g}")
def eq(label, got, want, n=None):
    if n: got = sf(got, n)
    assert isclose(got, want, rel_tol=1e-9, abs_tol=1e-9), f"{label}: computed {got}, chapter says {want}"
R, cv, cp, g = 287, 718, 1005, 1.4
a = (g - 1) / g
otto = lambda r: 1 - r ** (1 - g)
brayton = lambda rp: 1 - rp ** ((1 - g) / g)
# warm-up
eq("w2", 300 * 10 ** 0.4, 754, 3); eq("w3", 50 * 3000 * 2 * pi / 60 / 1000, 15.7, 3)
# rectangle cycle
eq("rW", (400 - 100) * (3.0 - 1.0), 600); eq("TB", 300 * 4, 1200); eq("TC", 1200 * 3, 3600); eq("TD", 300 * 3, 900)
m = 100000 * 0.001 / (R * 300); eq("rm", m, 1.161e-3, 4)
AB, BC, CD, DA = m * cv * 900, m * cp * 2400, m * cv * 2700, m * cp * 600
eq("AB", AB, 751, 3); eq("BC", BC, 2801, 4); eq("CD", CD, 2252, 4); eq("DA", DA, 700, 3); eq("re", 100 * 600 / (AB + BC), 16.9, 3); eq("in", AB + BC, 3552, 4); eq("out", CD + DA, 2952, 4); eq("bal", AB + BC - CD - DA, 600, 3); eq("rc", 100 * (1 - 300 / 3600), 92, 2)
# engine geometry
Vs = pi * 8.0 ** 2 / 4 * 9.0; eq("Vs", Vs, 452, 3); eq("cap", 4 * Vs, 1810, 3); eq("cr", (Vs + 50) / 50, 10.0, 3)
# Otto worked example
T2 = 300 * 10 ** 0.4; T3 = T2 + 1500e3 / cv; T4 = T3 / 10 ** 0.4; p2 = 101 * 10 ** g; p3 = p2 * T3 / T2
eq("T2", T2, 754, 3); eq("p2", p2, 2540, 3); eq("T3", T3, 2840, 3); eq("p3", p3, 9570, 3); eq("T4", T4, 1130, 3); eq("T4b", T4, 1132, 4); eq("eta", 100 * otto(10), 60.2, 3); eq("w", otto(10) * 1500, 903, 3); eq("qo", cv * (T4 - 300) / 1000, 597, 3); eq("atm", p3 / 101, 95, 2)
v1 = R * 300 / 101000; eq("v1", v1, 0.852, 3); eq("v2", v1 / 10, 0.0852, 3); eq("dv", v1 - v1 / 10, 0.767, 3); eq("mep", otto(10) * 1500 / (v1 * 0.9), 1180, 3)
r = 0.45 ** (-1 / 0.4); eq("r55", r, 7.36, 3); eq("chk", otto(r), 0.55, 6)
# Diesel
T2 = 300 * 20 ** 0.4; T3 = T2 + 1000e3 / cp; rc = T3 / T2; T4 = T3 * (rc / 20) ** 0.4
diesel = lambda r, rc: 1 - r ** (1 - g) * (rc ** g - 1) / (g * (rc - 1))
eq("dT2", T2, 994, 3); eq("dT3", T3, 1990, 3); eq("rc", rc, 2.00, 3); eq("de", 100 * diesel(20, rc), 64.7, 3); eq("o20", 100 * otto(20), 69.8, 3); eq("dT4", T4, 792, 3); eq("dT4b", 300 * rc ** g, 792, 3); eq("dchk", 1 - cv * (792 - 300) / 1e6, 0.647, 3); eq("d492", T4 - 300, 492, 3)
assert all((x ** g - 1) / (g * (x - 1)) > 1 for x in (1.1, 2, 4))
# real engine
Pi = 450 * 25 * 4 / 1000; w = 3000 * 2 * pi / 60; Pb = 120 * w / 1000; Pin = 44e6 * 0.0027 / 1000
eq("Pi", Pi, 45.0); eq("om", w, 314, 3); eq("Pb", Pb, 37.7, 3); eq("Pf", Pi - Pb, 7.3, 2); eq("Pin", Pin, 119, 3); eq("Pin4", Pin, 118.8, 4)
eq("th", 100 * Pi / Pin, 37.9, 3); eq("me", 100 * Pb / Pi, 83.8, 3); eq("ov", 100 * Pb / Pin, 31.7, 3); eq("dbl", 100 * 2 * Pi / Pin, 76, 2)
# pump station
fa = 20e3 / 0.30 / 44e6 * 3600 * 2000; fb = fa * 30 / 38; eq("ina", 20 / 0.30, 66.7, 3); eq("fa", fa, 10900, 3); eq("fb", fb, 8610, 3); eq("sav", fa - fb, 2300, 3); eq("money", (fa - fb) * 1.80, 4130, 3); assert 3 < 1500 / ((fa - fb) * 1.8) * 12 < 5; eq("less", (fa - fb) / fa, 0.21, 2)
# gas turbine
T2 = 288 * 10 ** a; T4 = 1400 / 10 ** a; wc = 1.005 * (T2 - 288); wt = 1.005 * (1400 - T4)
eq("bT2", T2, 556, 3); eq("bT4", T4, 725, 3); eq("wc", wc, 269, 3); eq("wt", wt, 678, 3); eq("net", wt - wc, 409, 3); eq("be", 100 * brayton(10), 48.2, 3)
wcr = wc / 0.85; T2a = 288 + wcr / 1.005; wtr = 0.88 * wt; q = 1.005 * (1400 - T2a)
eq("wcr", wcr, 317, 3); eq("T2a", T2a, 603, 3); eq("wtr", wtr, 597, 3); eq("netr", wtr - wcr, 280, 3); eq("qr", q, 801, 3); eq("er", 100 * (wtr - wcr) / q, 35.0, 3); eq("bwr1", 100 * wc / wt, 40, 2); eq("bwr2", 100 * wcr / wtr, 53, 2); assert 0.30 < 1 - (wtr - wcr) / (wt - wc) < 0.33
# jet
F = 60 * 400; eq("F", F / 1000, 24.0); eq("Pp", F * 220 / 1e6, 5.28)
# Rankine
eq("pump", 1.01e-3 * (8000 - 10), 8, 1)
wT, wP, qin = 3398 - 2130, 200 - 192, 3398 - 200; eq("wT", wT, 1268); eq("wP", wP, 8); eq("qin", qin, 3198); eq("re", 100 * (wT - wP) / qin, 39.4, 3)
md = 500000 / (wT - wP); eq("md", md, 397, 3); eq("rej", md * (2130 - 192) / 1000, 769, 3); eq("cool", md * (2130 - 192) / (4.18 * 10), 18000, 2); eq("x", (2130 - 192) / 2392, 0.81, 2)
w87 = 0.87 * wT; eq("w87", w87, 1103, 4); eq("h4", 3398 - w87, 2295, 4); eq("e87", 100 * (w87 - 8) / qin, 34.2, 3)
# combined
eq("cc", 0.38 + 0.35 * 0.62, 0.597)
# heat pump enthalpies
qc, wk, qh = 400 - 250, 435 - 400, 435 - 250; eq("qc", qc, 150); eq("wk", wk, 35); eq("qh", qh, 185); eq("cr", qc / wk, 4.29, 3); eq("ch", qh / wk, 5.29, 3)
eq("c35", 308 / 33, 9.33, 3); eq("r35", 0.45 * 308 / 33, 4.2, 2); eq("c55", 328 / 53, 6.19, 3); eq("r55b", 0.45 * 328 / 53, 2.8, 2); eq("ratio", 2.8 / 4.2, 0.67, 2); eq("third", 1 - (308 / 33) ** -1 / (328 / 53) ** -1, 0.34, 2)
# boiler and heat pump
eq("meth", 0.044 / (890 / 3600), 0.18, 2); eq("kwh", 890 / 3600, 0.247, 3)
gas, el = 12000 / 0.90, 12000 / 3.2; eq("gas", gas, 13300, 3); eq("el", el, 3750); eq("cg", gas * 0.18, 2400, 3); eq("ce", el * 0.144, 540, 3); eq("mg", gas * 0.07, 933, 3); eq("me", el * 0.25, 938, 3); eq("be", 25 / 7 * 0.90, 3.2, 2); assert el * 0.144 < gas * 0.18 / 4
# spot the error
eq("se1", 500 * 40 * 6 / 1000, 120); eq("se2", 100 * 45 / 120, 37.5); eq("se3", 500 * 20 * 6 / 1000, 60); eq("se4", 100 * 45 / 60, 75)
# practice
eq("p1", 100 * 650 / 1800, 36.1, 3); eq("p2", 100 * otto(675 / 75), 58.5, 3)
T2 = 290 * 9 ** 0.4; eq("p3a", T2, 698, 3); eq("p3q", cv * (2500 - T2) / 1000, 1290, 3); eq("p3T4", 2500 / 9 ** 0.4, 1040, 3)
eq("p4", 60 * 100 / 1000, 6.0); eq("p5", 100 * brayton(16), 54.7, 3)
eq("p6", 100 * (3300 - 2250 - 10) / (3300 - 178), 33.3, 3); eq("p7", 90 / 75, 1.20); eq("p7h", 90 + 75, 165); eq("p8", 100 * (0.58 - 0.36) / 0.64, 34.4, 3)
# exam practice
eq("x2e", 100 * otto(8), 56.5, 3); eq("x2w", otto(8) * 900, 508, 3)
Pi = 600 * 20 * 6 / 1000; Pb = 230 * 2400 * 2 * pi / 60 / 1000; eq("x3i", Pi, 72.0); eq("x3o", 2400 * 2 * pi / 60, 251.3, 4); eq("x3b", Pb, 57.8, 3); eq("x3f", Pi - sf(Pb), 14.2, 3); eq("x3m", 100 * Pb / Pi, 80.3, 3)
eq("x4e", 100 * (3445 - 2180 - 14) / (3445 - 152), 38.0, 3); eq("x4m", 200000 / 1251, 160, 3)
T2 = 300 * 8 ** a; T4 = 1200 / 8 ** a; wn = cp * ((1200 - T4) - (T2 - 300)) / 1000
eq("x5e", 100 * brayton(8), 44.8, 3); eq("x5T2", T2, 543, 3); eq("x5T4", T4, 662, 3); eq("x5w", wn, 296, 3); eq("x5m", 5000 / wn, 16.9, 3)
W = 8.0 / 3.5; eq("x6W", W, 2.29, 3); eq("x6c", 8 - W, 5.71, 3); eq("x6p", W * 24 * 0.25, 13.7, 3); eq("x6h", 8 * 24 * 0.25, 48.0); eq("x6s", 48 - 13.7, 34.3, 3)
T2 = 290 * 16 ** 0.4; T3 = T2 + 800e3 / cp; rc = T3 / T2; T4 = 290 * rc ** g; qo = cv * (T4 - 290) / 1000
eq("x7a", T2, 879, 3); eq("x7b", T3, 1675, 4); eq("x7c", rc, 1.905, 4); eq("x7d", T4, 715, 3); eq("x7e", qo, 305, 3); eq("x7f", 100 * (1 - qo / 800), 61.8, 3)
eq("x8", 328 / (328 - 270), 5.66, 3)
# stretch
x = sqrt(1400 / 288); eq("sx", x, 2.205, 4); eq("srp", x ** 3.5, 15.9, 3); eq("se", 100 * (1 - 1 / x), 54.6, 3)
eq("s2", 3.2 * 35, 112); eq("s2t", 112 + 50, 162); eq("s2b", 162 / 90, 1.8, 2); eq("s2a", 112 - 35, 77); eq("s2l", 100 + 77 - 162, 15)
# quiz
eq("q4", 3600 / 60 / 2, 30); eq("q8", 0.40 + 0.30 * 0.60, 0.58)
# indicator diagram, specific fuel consumption
sq = 100000 * 50e-6; eq("sq", sq, 5.0); eq("sqn", (92 - 6) * sq, 430); eq("g", 2.7 * 3600, 9720); eq("bsfc", 9720 / 37.7, 258, 3)
# pressure-ratio table
for rp, e, w, t2, t4 in ((4, 32.7, 319, 428, 942), (10, 48.2, 409, 556, 725), (16, 54.7, 420, 636, 634), (30, 62.2, 399, 761, 530)):
    x = rp ** a; eq("te", 100 * brayton(rp), e, 3); eq("tw", 1.005 * (1400 * (1 - 1 / x) - 288 * (x - 1)), w, 3); eq("t2", 288 * x, t2, 3); eq("t4", 1400 / x, t4, 3)
# regenerator
x = 6 ** a; T2, T4 = 288 * x, 1400 / x; Tx = T2 + 0.8 * (T4 - T2); qq = 1.005 * (1400 - Tx); wn = 1.005 * ((1400 - T4) - (T2 - 288))
eq("g2", T2, 481, 3); eq("g4", T4, 839, 3); eq("ge", 100 * brayton(6), 40.1, 3); eq("gx", Tx, 767, 3); eq("gq", qq, 636, 3); eq("gw", wn, 370, 3); eq("gn", 100 * wn / qq, 58.2, 3)
# T-s
from math import log
ds = 0.718 * log(2842.7 / 753.6); eq("ds", ds, 0.953, 3); eq("Th", 1500 / ds, 1570, 3); eq("Th4", 1500 / ds, 1574, 4); eq("Tc", 597 / ds, 626, 3); eq("ts", 1 - 626 / 1574, 0.602, 3)
# CHP
eq("che", 35 / 0.5, 70); eq("chh", 50 / 0.9, 55.6, 3); eq("cht", 35 / 0.5 + 50 / 0.9, 125.6, 4); eq("chs", 100 * 25.6 / 125.6, 20, 2)
# ground source and fridge
eq("gs", 308 / 25, 12.3, 3); eq("frW", 45 / 1.8, 25); eq("frE", 25 * 8760 / 1000, 219); eq("frC", 219 * 0.25, 54.75); eq("frQ", 45 + 25, 70)
# reheat and the added practice
wt = (3398 - 2900) + (3480 - 2400); qi = 3198 + (3480 - 2900); eq("rhw", wt, 1578); eq("rhq", qi, 3778); eq("rhe", 100 * (wt - 8) / qi, 41.6, 3); eq("rhx", (2400 - 192) / 2392, 0.92, 2)
eq("p9", 200000 * 40e-6, 8.0); eq("p9w", 65 * 8.0, 520); eq("p10", 520 + 0.75 * 260, 715); eq("p11a", 500 / 0.40, 1250); eq("p11b", 240 / 0.40, 600); eq("p11", 100 * (1 - 600 / 1250), 52.0); eq("p12a", 30 / 0.48, 62.5); eq("p12b", 55 / 0.88, 62.5); eq("p12", 25 / 125, 0.20)
print("ok")


