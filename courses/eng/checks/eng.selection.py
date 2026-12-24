# checks/eng.selection.py: recomputes every number in the chapter
from math import pi, isclose, sqrt

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")

# name: (rho Mg/m3, E GPa, failure stress MPa)
M = {"steel": (7.85, 210, 275), "al": (2.70, 70, 260), "ti": (4.43, 114, 880), "cfrp": (1.55, 110, 600),
     "gfrp": (1.85, 20, 180), "wood": (0.65, 12, 40), "nylon": (1.13, 2.9, 60)}
# the table of indices: E/r, E^.5/r, E^(1/3)/r, s/r, s^(2/3)/r, s^.5/r   (values as printed)
T = {"steel": (26.8, 1.85, 0.76, 35, 5.4, 2.1), "al": (25.9, 3.10, 1.53, 96, 15, 6.0), "ti": (25.7, 2.41, 1.09, 199, 21, 6.7),
     "cfrp": (71.0, 6.77, 3.09, 387, 46, 16), "gfrp": (10.8, 2.42, 1.47, 97, 17, 7.3), "wood": (18.5, 5.33, 3.52, 62, 18, 9.7),
     "nylon": (2.57, 1.51, 1.26, 53, 14, 6.9)}
for k, (r, E, s) in M.items():
    got = (E / r, E ** .5 / r, E ** (1 / 3) / r, s / r, s ** (2 / 3) / r, s ** .5 / r)
    want = T[k]
    digits = [3, 3, 3 if want[2] >= 1 else 2, 2 if want[3] < 100 else 3, 2, 2]
    for i, (g, w, d) in enumerate(zip(got, want, digits)): eq(f"table {k} {i}", sf(g, d), w)
# within 5 percent
assert max(T[k][0] for k in ("steel", "al", "ti")) / min(T[k][0] for k in ("steel", "al", "ti")) < 1.05

# warm-up
eq("b4/12", 1 * 1 ** 3 / 12, 1 / 12)

# tie example
rows = {"S355": (355, 210000, 7850, 225, 190, 3.54), "Al": (260, 70000, 2700, 308, 571, 3.09), "Ti": (880, 114000, 4430, 90.9, 351, 3.11)}
for k, (sy, E, rho, As, Ak, m) in rows.items():
    a1, a2 = 80000 / sy, 40000 * 2000 / (E * 2.0)
    eq(k + " As", sf(a1), As); eq(k + " Ak", sf(a2), Ak)
    eq(k + " m", sf(rho * max(a1, a2) * 1e-6 * 2.0), m)
eq("Ti strength only", sf(4430 * 80000 / 880 * 1e-6 * 2), 0.805 if False else 0.805)
for E, rho, m in ((210000, 7850, 2.99), (70000, 2700, 3.09), (114000, 4430, 3.11)):
    eq("stiff only", sf(rho * 40000 * 2000 / (E * 2) * 1e-6 * 2), m)

# bar chart
for r, E, v in ((7200, 110, 1.27), (1130, 2.9, 1.22), (4430, 114, 0.77), (1850, 20, 0.76), (2700, 70, 0.60), (650, 12, 0.35), (1550, 110, 0.27)):
    eq(f"bar {r}", round(r / 7850 * sqrt(210 / E), 2), v)

# shelf
FL = 500 * 1000 ** 3 / (4 * 5.0)
for E, rho, b, m in ((210000, 7850, 18.6, 2.71), (70000, 2700, 24.4, 1.61), (12000, 650, 38.0, 0.94), (110000, 1550, 21.8, 0.74)):
    bb = (FL / E) ** .25
    eq("b", sf(bb), b); eq("m", round(rho * (bb / 1000) ** 2, 2), m)
ms, mw = 7850 * sqrt(FL / 210000) * 1e-6, 650 * sqrt(FL / 12000) * 1e-6
eq("ratio al", round(2700 * sqrt(FL / 70000) * 1e-6 / ms, 2), 0.60); eq("ratio wood", round(mw / ms, 2), 0.35)
eq("wood mass", sf(mw), 0.938)

# chart line
eq("E at 1", sf(3.1 ** 2, 2), 9.6); eq("E at 4", sf((3.1 * 4) ** 2), 154)
eq("alumina idx", sf(sqrt(350) / 3.8), 4.92); eq("steel idx", sf(sqrt(210) / 7.85), 1.85)

# carbon
eq("steel CO2", sf(sf(ms) * 2.45), 6.64); eq("wood CO2", sf(mw * 0.263), 0.247)
eq("ratio 27", round(ms * 2.45 / (mw * 0.263)), 27); eq("per kg", sf(2.45 / 0.263, 2), 9.3); eq("mass factor", sf(ms / mw, 2), 2.9)
eq("strut steel", round(7850 * 2.45 / 210), 92); eq("strut wood", round(650 * 0.263 / 12), 14); eq("strut conc", round(2400 * 0.103 / 30), 8)

# decision matrix
S = {"steel": (2, 5, 5, 5), "al": (4, 4, 4, 3), "cfrp": (5, 1, 2, 2), "ti": (4, 1, 2, 4)}
tot = lambda w, k: sum(a * b for a, b in zip(w, S[k]))
w = (0.35, 0.35, 0.20, 0.10)
for k, v in (("steel", 3.95), ("al", 3.90), ("cfrp", 2.70), ("ti", 2.55)): eq("score " + k, tot(w, k), v)
w2 = (0.45, 0.25, 0.20, 0.10)
eq("w2 steel", tot(w2, "steel"), 3.65); eq("w2 al", tot(w2, "al"), 3.90)
assert max(tot(w2, "cfrp"), tot(w2, "ti")) < min(tot(w2, "steel"), tot(w2, "al"))

# spot the error
eq("wood ratio", round(0.65 / 7.85 * sqrt(210 / 12), 2), 0.35)

# practice
eq("p2a", sf(350 / 3.8), 92.1); eq("p2b", sf(sqrt(350) / 3.8), 4.92)
eq("p3a", sf(355 / 7.85), 45.2); eq("p3b", sf(180 / 1.85), 97.3); eq("p3r", sf((355 / 7.85) / (180 / 1.85), 2), 0.46)
eq("p4", sf((210 ** (1 / 3) / 7.85) / (70 ** (1 / 3) / 2.7), 2), 0.50)
eq("p6", sf(sqrt(45) / 1.8), 3.73)
eq("p7", round(2400 * 0.103 + 120 * 0.684), 329); eq("p7a", round(2400 * 0.103), 247); eq("p7b", round(120 * 0.684), 82)

# exam practice
ia, it = 260 ** (2 / 3) / 2.7, 880 ** (2 / 3) / 4.43
eq("e3 al", sf(ia), 15.1); eq("e3 ti", sf(it), 20.7); eq("e3 ratio", sf(ia / it), 0.728); eq("e3 pct", round((1 - ia / it) * 100), 27)
cs, ca = 210 / (7.85 * 0.90), 70 / (2.70 * 2.80)
eq("e4 s", sf(cs), 29.7); eq("e4 a", sf(ca), 9.26); eq("e4 f", sf(cs / ca, 2), 3.2)
for E, rho, t, m in ((9000, 600, 36.7, 26.4), (70000, 2700, 18.5, 60.0)):
    tt = (800 * 2000 ** 3 / (4 * E * 600 * 6.0)) ** (1 / 3)
    eq("e5 t", sf(tt), t); eq("e5 m", sf(rho * 2.0 * 0.60 * tt / 1000), m)
assert 26.4 < 60.0 / 2

# stretch
eq("circle", sf(sqrt(pi / 3), 4), 1.023)

# quiz
eq("q6", 0.5 * 3, 1.5)
# strength chart, line of slope 1.5 through aluminium
for r, v in ((1, 58.1), (4, 465)): eq("line15", sf((15 * r) ** 1.5), v)
eq("alidx", sf(260 ** (2 / 3) / 2.7, 2), 15); eq("g_line", sf((15 * 1.85) ** 1.5), 146); eq("g_idx", sf(180 ** (2 / 3) / 1.85), 17.2)
eq("t_line", sf((15 * 4.43) ** 1.5), 542); eq("t_idx", sf(880 ** (2 / 3) / 4.43), 20.7); eq("two", sf(2 ** (2 / 3), 2), 1.6)
assert min(880 ** (2 / 3) / 4.43, 180 ** (2 / 3) / 1.85, 40 ** (2 / 3) / .65, 600 ** (2 / 3) / 1.55) > 15.2 > 60 ** (2 / 3) / 1.13 > 275 ** (2 / 3) / 7.85
# bottle
eq("pet", 0.025 * 3.0, 0.075); eq("st", 0.300 * 6.0, 1.8); eq("n", sf(1.8 / (0.075 - 0.010)), 27.7); eq("n2", round(1.8 / (0.075 - 0.040)) + 1, 52)
eq("u10", (1.8 + 0.1) / 10, 0.19); eq("u100", (1.8 + 1.0) / 100, 0.028)
# footbridge deck
for E, rho, t, m, smax in ((210000, 7850, 40.1, 943, 56), (70000, 2700, 57.8, 468, 27), (20000, 1850, 87.7, 487, 12)):
    tt = (20000 * 3000 ** 3 / (4 * E * 1000 * 10)) ** (1 / 3)
    eq("deck t", sf(tt), t); eq("deck m", sf(rho * 1.0 * 3.0 * tt / 1000), m); eq("deck s", sf(3 * 20000 * 3000 / (2 * 1000 * tt ** 2), 2), smax)
assert abs(468 - 487) / 468 < 0.045
# recycled aluminium bracket
c = lambda r: 0.8 * r + 12 * (1 - r)
eq("r0", 0.5 * c(0), 6.0); eq("r5", 0.5 * c(0.5), 3.2); eq("r75c", c(0.75), 3.6); eq("r75", 0.5 * c(0.75), 1.8); eq("newpart", 0.5 * 12 * 0.25, 1.5)
print("ok")


# strength-limited cantilever and its cost
for sy, rho, b, m, price, cost in ((355, 7850, 40.7, 13.0, 0.90, 11.7), (260, 2700, 45.2, 5.51, 2.80, 15.4), (880, 4430, 30.1, 4.01, 25, 100), (40, 650, 84.3, 4.62, 0.80, 3.70)):
    bb = (6 * 2 * 2.0e6 / sy) ** (1 / 3)
    eq("cant b", sf(bb), b); eq("cant m", sf(rho * (bb / 1000) ** 2 * 1.0), m)
    c = rho * (bb / 1000) ** 2 * price
    eq("cant cost", sf(c), cost)
eq("idx S355", sf(355 ** (2 / 3) / 7.85, 2), 6.4); eq("cost factor", round(100 / 3.70), 27)
assert 11.70 / 3.70 > 3
# shape
a2 = 80 ** 2 - 40 ** 2
eq("a", sf(sqrt(a2)), 69.3); eq("I solid", sf(40 ** 4 / 12), 213000); eq("I tube", sf((80 ** 4 - a2 ** 2) / 12), 1490000)
eq("shape ratio", (80 ** 4 - a2 ** 2) / 40 ** 4, 7.0); eq("wall", sf((80 - sqrt(a2)) / 2, 2), 5.4)
print("ok")

# ladder rail
FLr = 800 * 3000 ** 3 / (4 * 25)
for E, rho, b, m in ((70000, 2700, 41.9, 14.2), (20000, 1850, 57.3, 18.2)):
    bb = (FLr / E) ** .25
    eq("rail b", sf(bb), b); eq("rail m", sf(rho * (bb / 1000) ** 2 * 3.0), m)
eq("rail saving", sf(18.2 - 14.2, 2), 4.0); eq("rail ratio", round(14.2 / 18.2, 2), 0.78); eq("idx ratio", round(2.42 / 3.10, 2), 0.78)
print("ok")

# glass is also above the line
eq("glass idx", sf(sqrt(70) / 2.46), 3.40)
print("ok")

# property table at the start of "Comparing at equal performance" (course values): rho kg/m3, E GPa, failure stress MPa
TAB = {"S275": (7850, 210, 275), "S355": (7850, 210, 355), "Al": (2700, 70, 260), "Ti": (4430, 114, 880), "CFRP": (1550, 110, 600),
       "GFRP": (1850, 20, 180), "wood": (650, 12, 40), "nylon": (1130, 2.9, 60), "cast iron": (7200, 110, 250),
       "concrete": (2400, 30, 40), "alumina": (3800, 350, 400), "glass": (2460, 70, 33)}
# the index table above uses the same values
for a, b in (("steel", "S275"), ("al", "Al"), ("ti", "Ti"), ("cfrp", "CFRP"), ("gfrp", "GFRP"), ("wood", "wood"), ("nylon", "nylon")):
    eq(a + " rho", M[a][0] * 1000, TAB[b][0]); eq(a + " E", M[a][1], TAB[b][1]); eq(a + " sf", M[a][2], TAB[b][2])
print("ok")
