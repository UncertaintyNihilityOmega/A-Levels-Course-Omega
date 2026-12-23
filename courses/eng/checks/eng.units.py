# checks/eng.units.py: recomputes every number in the chapter
from math import pi, sqrt, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
g = 9.81

# warm-up and intro
eq("w2", 3e4 * 2e-6, 6e-2)
eq("47uF", 47e-6, 0.000047); eq("210G", 210e9, 210e9)
eq("kmh", 90 * 1000 / 3600, 25); eq("36", 90 / 3.6, 25)
eq("mm2", (1e3) ** 2, 1e6); eq("mm3", (1e3) ** 3, 1e9)
eq("I mm4", 4500 * 10 ** 4, 4.5e7); eq("I m4", 4.5e7 * 1e-12, 4.5e-5, 1e-15)
# tyre
eq("bar", 2.4e5 / 1000, 240); eq("MPa", 240e3 / 1e6, 0.240); eq("abs", 240 + 101, 341); eq("patch", 0.240 * 20000, 4800)
w = 3000 * 2 * pi / 60; eq("w", sf(w), 314); eq("w4", round(w, 1), 314.2); eq("P", sf(150 * w), 47100); eq("Pwrong", 150 * 3000 / 1000, 450)
eq("person", sf(70 * g), 687)
# cantilever check: dimensions as (M, L, T)
def dim(*fs):
    out = (0, 0, 0)
    for d, p in fs: out = tuple(a + p * b for a, b in zip(out, d))
    return out
F, Ln, E, I4 = (1, 1, -2), (0, 1, 0), (1, -1, -2), (0, 4, 0)
eq("wrong", sum(map(abs, dim((F, 1), (Ln, 2), (E, -1), (I4, -1)))), 0)
assert dim((F, 1), (Ln, 3), (E, -1), (I4, -1)) == (0, 1, 0)
# pendulum and drag
a, b, c = 0.5, -0.5, 0; assert dim((Ln, a), ((0, 1, -2), b), ((1, 0, 0), c)) == (0, 0, 1)
assert dim(((1, -3, 0), 1), ((0, 1, -1), 2), ((0, 2, 0), 1)) == F
# Reynolds
rho_a, mu_a, rho_w, mu_w = 1.20, 1.8e-5, 1000, 1.00e-3
assert dim(((1, -3, 0), 1), ((0, 1, -1), 1), (Ln, 1)) == (1, -1, -1)
v_air = 30 * 5; v_wat = 30 * 5 * (rho_a / rho_w) * (mu_w / mu_a)
eq("air", v_air, 150); eq("water", v_wat, 10)
assert 150 / 340 < 0.5
# uncertainty
A = pi * 10 ** 2 / 4; sig = 12000 / A; eq("A", round(A, 2), 78.54); eq("sig", round(sig, 1), 152.8)
pF, pd = 0.1 / 12.0 * 100, 0.05 / 10 * 100; eq("pF", round(pF, 2), 0.83); eq("pd", round(pd, 2), 0.50); eq("tot", round(pF + 2 * pd, 2), 1.83); eq("abs", round((pF + 2 * pd) / 100 * sig, 1), 2.8); eq("sigr", round(sig), 153)
# fermi
eq("vol", 8 * 7 * 3, 168); eq("air m", sf(168 * 1.2, 1), 200); eq("adults", round(168 * 1.2 / 70), 3)
eq("balc", round(3.0 * 1.2, 2), 3.6); eq("q4", 4 * 700 / 1000, 2.8); eq("q6", 6 * 700 / 1000, 4.2); eq("over", round((4.2 / 3 - 1) * 100), 40)
m = 25 * 10 * 1.5 * 1000; Q = m * 4180 * 5; eq("m", m, 375000); eq("Q", sf(Q, 2), 7.8e9); eq("Q3", sf(Q), 7.84e9); eq("kWh", sf(Q / 3.6e6, 2), 2200); t = Q / 100e3; eq("t", sf(t), 78400); eq("h", round(t / 3600), 22)
# crane
area, wt = 2 ** 2, 2 ** 3; self_ = 20 * wt / area; eq("self", self_, 40); eq("lift", (100 - self_) / 80 * area, 3)
# spot
eq("A spot", 25 * 40, 1000); eq("wrong", 60000 / 1.0 / 1e6, 0.060); eq("right", 60000 / (1000 * 1e-6) / 1e6, 60)
# practice
eq("p1", 7.85e-3 / 1e-6, 7850); eq("p3", 2200 * 240, 528000); eq("p3k", sf(528000 / 3.6e6), 0.147)
w = 1450 * 2 * pi / 60; eq("p4", sf(w), 152); eq("p4r", sf(w * 10), 1520)
eq("p6", 50 * 20, 1000); eq("p6p", 0.5 / 50 * 100 + 0.1 / 20 * 100, 1.5); eq("p6a", 0.015 * 1000, 15)
eq("p7", sf(0.225 * 0.075), 0.0169); eq("p7n", sf(20 / (0.225 * 0.075), 2), 1200)
eq("p8", 3 ** 3 / 3 ** 2, 3)
# exam
eq("x2v", 2.0 * 1.5 * 0.006, 0.018); eq("x2W", sf(7850 * 0.018 * g / 1000), 1.39)
Vd = 120e-3 / 60; eq("x3V", Vd, 2e-3); Pu = 1000 * g * Vd * 8; eq("x3P", sf(Pu), 157); eq("x3in", sf(Pu / 0.6), 262)
assert dim((F, 0.5), ((1, -1, 0), -0.5)) == (0, 1, -1)
V = pi * 15.0 ** 2 * 38.0; eq("x5V", sf(V, 4), 2.686e4); rho = 212 / (V / 1000); eq("x5r", sf(rho), 7.89)
p = (1 / 212 * 100, 2 * 0.1 / 30 * 100, 0.2 / 38 * 100); eq("x5m", round(p[0], 2), 0.47); eq("x5d", round(p[1] / 2, 2), 0.33); eq("x5L", round(p[2], 2), 0.53); eq("x5tot", round(sum(p), 1), 1.7); eq("x5abs", round(sum(p) / 100 * rho, 1), 0.1); eq("x5rr", round(rho, 1), 7.9)
E6 = 1000 * 60 * g * 3.5; eq("x6E", sf(E6, 1), 2e6); eq("x6P", round(E6 / 600 / 1000), 3); eq("x6E3", sf(E6), 2.06e6)
vm = 25 * 4 * (rho_a / rho_w) * (mu_w / mu_a); eq("x7v", sf(vm), 6.67); ratio = (rho_w * vm ** 2 / 16) / (rho_a * 25 ** 2); eq("x7r", sf(ratio), 3.70); eq("x7F", sf(90 / ratio, 2), 24)
eq("x7v4", round(vm, 3), 6.667)
# stretch
eq("s1", 12 * sqrt(1 / 25), 2.4)
H = 40e6 / (2400 * g); eq("s2", sf(H, 2), 1700)
# quiz
eq("q5", 3 ** 3, 27)
# compressor, units sets, cyclist
E = 2.2 * 5.0 * 22; eq("comp", E, 242, 1e-9); eq("MJ", sf(E * 3.6), 871); eq("cost", round(E * 0.25, 2), 60.50)
eq("N from t mm", 1000 * 1e-3, 1.0); eq("steel t/mm3", 7850 / 1000 / 1e9, 7.85e-9, 1e-18); eq("density slip", 7850 / 7.85e-9, 1e12, 1)
eq("udl", 2.4e3 / 1000, 2.4); eq("moment", 4.8e3 * 1000, 4.8e6)
F = 0.5 * 0.35 * 1.2 * 100; eq("drag", F, 21); eq("pwr", F * 10, 210); eq("f15", 1.5**2, 2.25); eq("p15", sf(1.5**3, 2), 3.4); eq("p15W", sf(210 * 1.5**3, 2), 710); eq("36", 10 * 3.6, 36)
print("ok")
