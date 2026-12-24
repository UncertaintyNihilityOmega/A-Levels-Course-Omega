# checks/eng.manufacturing.py: recomputes every number in the chapter
from math import isclose, pi

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def r(x, d=0): return round(x + 1e-12, d)

eq("warm", 3000 / 1000, 3.0)
# casting
eq("pattern", r(250 * 1.013, 2), 253.25); eq("pattern1", r(250 * 1.013 + 0.0, 1), 253.3, 0.06)
mod = lambda l, w, h: (l * w * h) / (2 * (l * w + l * h + w * h))
m = mod(200, 100, 20); eq("plate V", 200 * 100 * 20, 400000); eq("plate A", 2 * (200 * 100 + 200 * 20 + 100 * 20), 52000); eq("plate mod", r(m, 2), 7.69)
def riser_mod(D): return (pi * D ** 3 / 4) / (pi * D * D + 2 * pi * D * D / 4)
for D in (40, 60): eq("riser mod", riser_mod(D), D / 6)
eq("40", r(40 / 6, 2), 6.67); assert 40 / 6 < m
eq("Dmin", r(6 * 1.2 * m, 1), 55.4); eq("ratio", r((10 / m) ** 2, 2), 1.69); assert 60 / 6 >= 1.2 * m
# extrusion
V = pi * 75 ** 2 * 500
eq("ex V", r(V / 1e6, 2), 8.84); eq("ex L", r(V / 600, -2), 14700); eq("ex R", r(pi * 75 ** 2 / 600, 1), 29.5)
# punching
F = pi * 30 * 3 * 300
eq("P", r(pi * 30, 1), 94.2); eq("A", r(pi * 90), 283); eq("F", r(F / 1000, 1), 84.8); eq("margin", r(100000 / F, 2), 1.18)
# bend
BA = pi / 2 * (2 + 0.40 * 1.5)
eq("flat base", 150 - 2 * 3.5, 143); eq("side", 50 - 3.5, 46.5); eq("BA", r(BA, 2), 4.08); eq("blank", r(143 + 2 * 46.5 + 2 * BA, 1), 244.2)
# clamp
A = 150 * 75; eq("area", A, 11250); eq("clamp", r(A * 35 / 1000), 394); eq("four", r(4 * A * 35 / 1000), 1575)
eq("cool", (3 / 2) ** 2, 2.25)
# turning
N = 30 / (pi * 0.040); eq("N", r(N), 239); assert 225 <= N < 340
eq("passes", (40 - 34) / 2, 3); tp = 200 / (0.20 * 225); eq("tp", r(tp, 2), 4.44); eq("tt", r(3 * tp, 1), 13.3)
v = pi * 0.040 * 225; eq("v", r(v, 1), 28.3); eq("carbide N", r(120 / (pi * 0.040)), 955); assert 955 / 225 > 4
mrr = v * 1000 * 0.20 * 1; eq("v mm", r(v * 1000, -2), 28300); eq("mrr", r(mrr, -1), 5650, 11); eq("power", r(3 * mrr / 60), 283)
# milling
Nm = 100 / (pi * 0.050); eq("Nm", r(Nm), 637); feed = 0.10 * 4 * Nm; eq("feed", r(feed), 255); eq("tm", r(350 / feed, 2), 1.37); eq("sec", r(350 / feed * 60), 82)
# spot
eq("wrong", r(pi * 50 * 400, -2), 62800); eq("right", r(pi * 0.05 * 400, 1), 62.8)
# adhesive
eq("area g", 25 * 20, 500); eq("fail", 500 * 15, 7500); eq("work", 7500 / 3, 2500)
# 3D print
vol = 8 + 0.20 * 16 + 2; eq("vol", vol, 13.2); area = pi * 0.875 ** 2; eq("area f", r(area, 3), 2.405)
L = vol * 1000 / area; eq("len", r(L / 1000, 2), 5.49); eq("len mm", r(L, -1), 5490); eq("mass", r(vol * 1.24, 1), 16.4); eq("time", vol * 1000 / 8, 1650); eq("min", r(1650 / 60), 28); eq("over", r(100 * (24 / vol - 1), -1), 80)
# composite
gm, rm = 1.8, 3.6; Vg, Vr = gm / 2550, rm / 1200
eq("Vg", r(Vg * 1e4, 2), 7.06); eq("Vr", r(Vr * 1e3, 2), 3.00); eq("thk", r((Vg + Vr) * 1000, 2), 3.71); eq("vf", r(Vg / (Vg + Vr), 2), 0.19)
eq("vtot", r((Vg + Vr) * 1e3, 2), 3.71); eq("vf rounded", r(7.06e-4 / 3.71e-3, 2), 0.19)
eq("layers", 18 / 1.5, 12)
# SMT
tpl = 240 / 20000 * 3600; eq("pp", r(tpl, 1), 43.2); eq("bph", int(r(3600 / 43.2)), 83); eq("two", tpl / 2, 21.6); eq("bph2", 3600 / 25, 144); assert 25 > 21.6 > 20
# jig
eq("save", 4.5 / 60 * 20, 1.50); eq("n", 90 / 1.50, 60)
# cost
cp = lambda n: 20 / n + 3.20
cm = lambda n: 6000 / n + 0.35
eq("p500", r(cp(500), 2), 3.24); eq("m500", r(cm(500), 2), 12.35); eq("p50k", r(cp(50000), 2), 3.20); eq("m50k", r(cm(50000), 2), 0.47)
nb = (6000 - 20) / (3.20 - 0.35); eq("nbe", r(nb), 2098); eq("nbe2", r(nb, -2), 2100); eq("bec", r(cp(2098), 2), 3.21); eq("bec2", r(cm(2098), 2), 3.21)
# practice
eq("roll", 10 / 8, 1.25)
BA2 = pi / 2 * (3 + 0.8); eq("BA2", r(BA2, 2), 5.97); eq("Lflat", r(75 + 55 + BA2, 1), 136.0)
eq("lid", 8000 * 30, 240000)
Nd = 25 / (pi * 0.008); eq("Nd", r(Nd), 995); td = 23 / (0.10 * Nd); eq("td", r(td, 3), 0.231); eq("tds", r(td * 60), 14)
g2, r2 = 0.9 / 2550, 2.25 / 1200; eq("g2", r(g2 * 1e4, 2), 3.53); eq("r2", r(r2 * 1e3, 3), 1.875); eq("th2", r((g2 + r2) * 1000, 2), 2.23)
# exam
L2 = 6000 / area; eq("knob", r(L2 / 1000, 2), 2.49); eq("knob mm", r(L2, -1), 2490); eq("knob g", r(6 * 1.24, 1), 7.4)
N3 = 150 / (pi * 0.060); eq("N3", r(N3), 796); t3 = 120 / (0.15 * N3); eq("t3", r(t3, 2), 1.01); eq("t3b", r(t3, 3), 1.005); eq("t4", r(4 * t3, 2), 4.02)
eq("be", r((12000 - 200) / (18 - 2.50)), 761); eq("m5k", 200 / 5000 + 18, 18.04); eq("d5k", r(12000 / 5000 + 2.50, 2), 4.90)
Fr = 130 * 2 * 250; eq("rect", Fr, 65000); eq("marg", r(80000 / Fr, 2), 1.23)
# stretch riser
V4, A4 = 150 * 150 * 25, 2 * (150 * 150 + 2 * 150 * 25); eq("V4", V4, 562500); eq("A4", A4, 60000); eq("m4", r(V4 / A4, 2), 9.38); eq("D4", 6 * 1.2 * V4 / A4, 67.5)
rv = pi * 70 ** 3 / 4; eq("rv", r(rv, -3), 269000); eq("yield", r(V4 / (V4 + rv), 2), 0.68)
# stretch tool life
C = lambda v: 0.75 * 400 / v + (400 / v) / ((300 / v) ** 4) * 6.5
for v in (100, 150, 200): eq("Cform", C(v), 300 / v + 2600 * v ** 3 / 300 ** 4)
vo = (300 ** 5 / 7800) ** 0.25; eq("vopt", r(vo, 1), 132.9); eq("Cmin", r(C(vo), 2), 3.01); eq("t1", r(300 / vo, 2), 2.26); eq("t2", r(2600 * vo ** 3 / 300 ** 4, 2), 0.75)
assert C(vo) < min(C(vo - 3), C(vo + 3))
eq("deck", 10.5 / 1.5, 7)
# nesting
A = 2440 * 1220; eq("A count", (2440 // 450) * (1220 // 350), 15); eq("B count", (2440 // 350) * (1220 // 450), 12)
eq("sheet", A, 2976800); eq("parts", 15 * 450 * 350, 2362500)
eq("waste A", r(100 * (A - 2362500) / A, 1), 20.6); eq("waste B", r(100 * (A - 12 * 157500) / A, 1), 36.5)
eq("tray 420", (2000 // 420) * (1000 // 260), 12); eq("tray 260", (2000 // 260) * (1000 // 420), 14)
eq("tray used", 14 * 420 * 260, 1528800); eq("tray waste", r(100 * (2e6 - 1528800) / 2e6, 1), 23.6)
eq("mixed count", 2 * (2440 // 450) + (2440 // 350), 16); eq("mixed width", 350 + 350 + 450, 1150); eq("waste mixed", r(100 * (A - 16 * 157500) / A, 1), 15.3)
print("ok")
