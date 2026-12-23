# checks/eng.failure.py: recomputes every number in the chapter
from math import pi, isclose, sqrt

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
def ac(K, s, Y=1.0): return (K / (Y * s)) ** 2 / pi          # metres
def stress(K, a, Y=1.0): return K / (Y * sqrt(pi * a))       # MPa

# cracks
eq("al edge", sf(ac(30, 150, 1.12)), 0.0102); eq("al edge mm", sf(ac(30, 150, 1.12) * 1000), 10.2)
eq("al centre", sf(ac(30, 150)), 0.0127); eq("al 2a", sf(2 * ac(30, 150) * 1000), 25.5)
eq("glass", sf(ac(0.6, 20, 1.12)), 2.28e-4); eq("glass mm", sf(ac(0.6, 20, 1.12) * 1000, 2), 0.23)
eq("copper", sf(ac(60, 20, 1.12), 2), 2.3); eq("ratio", round(ac(60, 20, 1.12) / ac(0.6, 20, 1.12)), 10000)
eq("fy", sf(stress(60, 0.004, 1.12)), 478)
eq("lbb al", sf(ac(30, 200) * 1000, 2), 7.2); eq("lbb st", sf(ac(60, 200) * 1000), 28.6)

# cycle
eq("sa", (180 - 20) / 2, 80); eq("sm", (180 + 20) / 2, 100); eq("R", sf(20 / 180, 2), 0.11)

# S-N and lift cable
N = lambda s, a=360, b=0.085: 1000 * (s / a) ** (-1 / b)
assert 11 < 1 / 0.085 < 12
assert 0.9e6 < N(200) < 1.1e6   # the curve reaches the limit near a million cycles
n = 1000 * (450 / 225) ** 10
eq("cable N", n, 1024000); eq("cable days", sf(n / 300), 3410); eq("cable years", sf(n / 300 / 365, 2), 9.4); eq("quarter", sf(n / 300 / 365 / 4, 2), 2.3)

# Miner example
L = [(300, 2000, 8540, 0.234), (260, 10000, 46000, 0.217), (230, 40000, 195000, 0.206)]
tot = 0
for s, used, Ni, fr in L:
    eq("N", sf(N(s)), Ni); eq("frac", round(used / N(s), 3), fr); tot += used / N(s)
eq("sum", round(tot, 3), 0.657); eq("pct", round(tot * 100), 66)

# inspection
eq("days", 40000 / 200, 200)

# homologous
for T, Tm, v in ((293, 600, 0.49), (293, 933, 0.31), (773, 1811, 0.43), (1223, 1728, 0.71)):
    eq("Th", round(T / Tm, 2), v)
eq("lead K", round(327 + 273), 600); eq("Al K", 660 + 273, 933); eq("Fe K", 1538 + 273, 1811); eq("Ni K", 1455 + 273, 1728)

# creep example
rate = (1.38 - 0.78) / 4000
eq("rate", rate, 1.5e-4, 1e-12); t = 2000 + (1.0 - 0.78) / rate
eq("t1", sf(t), 3470); assert t < 7800 / 2

# spot the error
eq("se wrong", sf(stress(60, 0.020)), 239); eq("se right", sf(stress(60, 0.010)), 339); eq("root2", stress(60, 0.010) / stress(60, 0.020), sqrt(2))

# practice
eq("p1", sf(ac(4, 100, 1.12)), 4.06e-4); eq("p1mm", sf(ac(4, 100, 1.12) * 1000, 2), 0.41)
eq("p2", sf(stress(60, 0.008)), 378)
eq("p3a", (120 + 60) / 2, 90); eq("p3m", (120 - 60) / 2, 30); eq("p3R", -60 / 120, -0.5)
eq("p4", (1 - 5.0e4 / 2.0e5) * 5.0e4, 37500)
eq("p5", sf((273 + 60) / (273 + 217), 2), 0.68); eq("p5K", 273 + 217, 490)
eq("p8", 60000 / 500, 120)

# exam practice
a = ac(60, 240)
eq("e2 a", sf(a), 0.0199); eq("e2 2a", sf(2 * a * 1000, 2), 40); eq("e2 2a3", sf(2 * a * 1000), 39.8)
M = lambda s: 1000 * (s / 400) ** (-1 / 0.090)
for s, v in ((280, 52600), (240, 292000), (210, 1290000)): eq("e4 N", sf(M(s)), v)
D = 200 / M(280) + 600 / M(240) + 2000 / M(210)
eq("e4 D", sf(D), 0.00741); eq("e4 life", round(1 / D), 135)
r = (1.18 - 0.82) / 3000
eq("e5 r", r, 1.2e-4, 1e-12); eq("e5 t", sf(4500 + (1.5 - 1.18) / r), 7170)
s = 4.0 * 300 / 8.0
eq("e6 s", s, 150); eq("e6 a", sf(ac(30, s) * 1000), 12.7); s2 = 7.0 * 300 / 8.0
eq("e6 s2", sf(s2 + 1e-9), 263); eq("e6 a2", sf(ac(30, s2) * 1000, 2), 4.2)

# stretch
eq("s1a", sf(ac(60, 355, 1.12) * 1000), 7.25); eq("s1b", sf(ac(30, 260, 1.12) * 1000), 3.38); assert ac(30, 260, 1.12) < ac(60, 355, 1.12) / 2
ac2 = ac(40, 120, 1.12) * 1000
eq("s2 a", sf(ac2), 28.2); eq("s2 d", sf((ac2 - 3.0) / 0.020), 1260)

# quiz
eq("q lead", sf(373 / 600, 2), 0.62)
# mean stress (Goodman), the steel of the chapter: limit 200, tensile strength 410, yield 275
_close = lambda a, b: abs(a - b) < 1e-9
_sf = lambda x, n=3: float(f"{x:.{n}g}")
_a = 200 * (1 - 100 / 410); assert _close(_sf(_a), 151) and _close(round(100 - _a), -51) and _close(round(100 + _a), 251) and 100 + _a < 275
assert _close(_sf((100 - _a) / (100 + _a), 2), -0.20) and (180 + 20) / 2 == 100 and (180 - 20) / 2 == 80 and _close(_sf(20 / 180, 2), 0.11)
_u = 80 / 200 + 100 / 410; assert _close(_sf(_u), 0.644) and _close(_sf(1 / _u), 1.55) and 1 / _u > 1.5
# hole and fillet on the S-N curve
_life = lambda s: 1000 * (s / 360) ** (-1 / 0.085)
assert _close(2.5 * 100, 250) and _close(_sf(_life(250), 2), 73000) and _close(1.8 * 100, 180) and 180 < 200
# exam question on mean stress
_m, _am = (200 + -40) / 2, (200 - -40) / 2; assert _m == 80 and _am == 120 and _close(-40 / 200, -0.2)
_u = _am / 240 + _m / 600; assert _close(_sf(_u), 0.633) and _close(_sf(1 / _u), 1.58)
print("ok")


# safe working stress
sfr = stress(60, 0.003, 1.12)
eq("safe f", sf(sfr), 552); eq("safe w", sf(sfr / 1.5), 368); eq("no crack", sf(880 / 1.5), 587); assert 1.55 < (880 / 1.5) / (sfr / 1.5) < 1.65
print("ok")
