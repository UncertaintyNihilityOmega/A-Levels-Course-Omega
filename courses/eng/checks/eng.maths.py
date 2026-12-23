# checks/eng.maths.py: recomputes every number in the chapter
from math import sin, cos, tan, atan, atan2, degrees, radians, sqrt, exp, log, log10, isclose, pi
import cmath

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
g = 9.81
s, c = lambda d: sin(radians(d)), lambda d: cos(radians(d))

# warm-up
eq("w1", 10 * s(30), 5.0); eq("w2", sf(log(4)), 1.39)

# three cables
Rx = 300 + 200 * c(60) + 250 * c(135); Ry = 200 * s(60) + 250 * s(135)
eq("eg1 cos", 200 * c(60), 100); eq("eg1 200y", sf(200 * s(60), 4), 173.2); eq("eg1 250x", sf(250 * c(135), 4), -176.8)
eq("eg1 Rx", sf(Rx, 4), 223.2); eq("eg1 Ry", round(Ry, 1), 350.0); eq("eg1 R", sf(sqrt(Rx**2 + Ry**2)), 415); eq("eg1 th", round(degrees(atan2(Ry, Rx)), 1), 57.5)
# figure forces balance
W, R, F = 500, 500 * c(25), 500 * s(25)
eq("fig x", F * c(25) - R * s(25), 0); eq("fig y", R * c(25) + F * s(25) - W, 0)
# crate
Wc = 60 * g; eq("crate W", sf(Wc), 589); eq("crate W1", sf(Wc, 4), 588.6); eq("crate T", sf(Wc * s(20)), 201); eq("crate R", sf(Wc * c(20)), 553)

# lift
pos = lambda t: 0.5 * t * t - t**3 / 30; v = lambda t: t - t * t / 10; a = lambda t: 1 - t / 5
for t in (1.3, 6.2):
    eq("v", (pos(t + 1e-6) - pos(t - 1e-6)) / 2e-6, v(t), 1e-6); eq("a", (v(t + 1e-6) - v(t - 1e-6)) / 2e-6, a(t), 1e-6)
eq("vmax", v(5), 2.5); eq("a0", a(0), 1.0); eq("a10", a(10), -1.0); eq("s10", sf(pos(10)), 16.7); eq("t3", sf(1000 / 30), 33.3); eq("v10", v(10), 0)
# spring
Fs = lambda x: 400 * x + 9000 * x**3; Ws = lambda x: 200 * x * x + 2250 * x**4
eq("spring num", sum(Fs((i + 0.5) * 1e-5) * 1e-5 for i in range(10000)), Ws(0.1), 1e-6)
eq("W", sf(Ws(0.1)), 2.23); eq("W1", round(200 * 0.01, 2), 2.00); eq("W2", 2250 * 0.1**4, 0.225); eq("k", 400 + 27000 * 0.01, 670); eq("F", Fs(0.1), 49); eq("lin", 0.5 * 49 * 0.1, 2.45)

# time constant table
for n, done in ((1, 63), (2, 86), (3, 95), (4, 98), (5, 99)):
    eq(f"table {n}", round(100 * (1 - exp(-n))), done)
for n, left in ((1, 37), (2, 14), (3, 5), (4, 2), (5, 1)):
    eq(f"left {n}", round(100 * exp(-n)), left)
eq("plot1", round(1 - exp(-1), 3), 0.632); eq("plot3", round(1 - exp(-3), 3), 0.950)
eq("sensor", sf(0.8 * log(50)), 3.13); eq("4tau", 4 * 0.8, 3.2)
tau = 5 / log(65 / 50); eq("coffee tau", sf(tau), 19.1); eq("tau4", round(tau, 2), 19.06); eq("coffee t", sf(tau * log(65 / 20)), 22.5); eq("ln", sf(log(65 / 20), 4), 1.179); eq("later", round(tau * log(65 / 20) - 5, 1), 17.5)
eq("log ratio", sf(1 / log10(exp(1)), 2), 2.3)

# log-log
n = log(6.10 / 0.097) / log(4); eq("n", sf(n), 2.99); eq("num", sf(log10(6.10 / 0.097), 4), 1.799); eq("den", sf(log10(4)), 0.602)
A = 6.10 / 0.8**3; eq("A", sf(A), 11.9); eq("check", sf(A * 0.2**3, 2), 0.095); eq("at1", round(A), 12)
for L, d in ((0.4, 0.76), (0.6, 2.62)):
    assert abs(log10(0.097 * (L / 0.2) ** n) - log10(d)) < 0.01
# capacitor readings
V = [9.00, 5.46, 3.31, 2.01]
for vv, lv in zip(V, [2.197, 1.697, 1.197, 0.698]): eq("lnV", round(log(vv), 3), lv)
for i, vv in enumerate(V): eq("decay", round(9 * exp(-10 * i / 20), 2), vv, 0.0101)
k = (log(2.01) - log(9.00)) / 30; eq("k", round(k, 4), -0.0500); eq("tau", sf(-1 / k, 2), 20); eq("37", round(9 * exp(-1), 2), 3.31)

# cables
det = c(30) * s(45) + c(45) * s(30); T1 = 600 * c(45) / det; T2 = 600 * c(30) / det
eq("det", round(det, 4), 0.9659); eq("T1", sf(T1), 439); eq("T2", sf(T2), 538)
eq("h1", T1 * c(30), T2 * c(45)); eq("v", T1 * s(30) + T2 * s(45), 600); eq("h380", sf(T1 * c(30), 2), 380)
eq("flat", sf(600 / (2 * s(5))), 3440)

# RC
eq("RC", 47e3 * 100e-6, 4.7); eq("v10", sf(9 * (1 - exp(-10 / 4.7))), 7.93); eq("t6", sf(4.7 * log(3)), 5.16); eq("est", round(0.86 * 9, 1), 7.7, 0.11)
# sensor choice
eq("taumax", sf(5 / log(100)), 1.09); eq("C", sf(100 * exp(-5 / 1.5), 2), 3.6)
assert exp(-5 / 0.5) <= 0.01 and exp(-5 / 1.0) <= 0.01 < exp(-5 / 1.5)

# phasor
z = 12 + 5j; eq("r", abs(z), 13); eq("th", round(degrees(cmath.phase(z)), 1), 22.6); eq("t0", 13 * sin(cmath.phase(z)), 5.0)

# linearisation
for d, th, sn, err in ((5, 0.0873, 0.0872, 0.1), (10, 0.1745, 0.1736, 0.5), (30, 0.5236, 0.5000, 4.7)):
    x = radians(d); eq("rad", round(x, 4), th); eq("sin", round(sin(x), 4), sn); eq("err", round(100 * (x - sin(x)) / sin(x), 1), err)
eq("sq1", round(sqrt(1.1), 4), 1.0488); eq("sqe1", round(100 * (1.05 / sqrt(1.1) - 1), 1), 0.1)
eq("sq5", round(sqrt(1.5), 4), 1.2247); eq("sqe5", round(100 * (1.25 / sqrt(1.5) - 1)), 2)
eq("sin5", round(s(5), 3), 0.087); eq("d4", round(1.01**4, 4), 1.0406); eq("d4p", round(100 * (1.01**4 - 1), 1), 4.1)
eq("quarter", 1 / (2 + 2), 0.25); eq("one", 1 / 2 + 1 / 2, 1)

# trapezium
q = [0, 1.8, 3.1, 3.7, 4.0]
eq("trap", 2 / 2 * (q[0] + q[-1] + 2 * sum(q[1:-1])), 21.2)

# Euler
def euler(h, nsteps, tau=2.0, K=10.0):
    y, out = 0.0, []
    for _ in range(nsteps):
        y += h * (K - y) / tau; out.append(y)
    return out
e = euler(0.5, 6)
for i, (ey, ex) in enumerate(zip([2.5, 4.375, 5.781, 6.836, 7.627, 8.22], [2.212, 3.935, 5.276, 6.321, 7.135, 7.769])):
    t = 0.5 * (i + 1); eq("euler", round(e[i], 3), ey); eq("exact", round(10 * (1 - exp(-t / 2)), 3), ex)
eq("rate2", (10 - 2.5) / 2, 3.75); eq("rate3", sf((10 - 4.375) / 2), 2.81); eq("y2", sf(e[1]), 4.38, 0.01); eq("y3", sf(e[2]), 5.78)
h2 = euler(0.25, 6)[-1]; ex = 10 * (1 - exp(-0.75)); eq("half", sf(h2), 5.51); eq("err1", round(e[2] - ex, 2), 0.50); eq("err2", round(h2 - ex, 2), 0.24)

# spot the error
eq("log10", round(log10(0.05), 2), -1.30); eq("wrong t", round(-2 * log10(0.05), 2), 2.60); eq("ln", round(log(0.05), 2), -3.00); eq("right t", sf(2 * log(20)), 5.99); eq("1.3tau", 2.6 / 2, 1.3); assert exp(-1.3) > 0.25

# practice
eq("p1x", sf(150 * c(35)), 123); eq("p1y", sf(150 * s(35)), 86.0); eq("p2", 1.6 * 5 * 3600, 28800); eq("p2a", (2.0 + 1.2) / 2, 1.6)
eq("p3", sf(4 * log(15)), 10.8)
pn = log(57.6 / 8) / log(3); eq("p4n", sf(pn), 1.80); eq("p4A", sf(8 / 2**pn), 2.30); eq("p4n4", round(pn, 3), 1.797)
d = 4 * 5 - 2 * 2; eq("p5d", d, 16); eq("p5a", (5 * 10 - 2 * 9) / d, 2.0); eq("p5b", (4 * 9 - 2 * 10) / d, 1.0)
eq("p6", sf(80 - 60 * exp(-2)), 71.9)
z = cmath.rect(8, radians(30)); eq("p7a", sf(z.real), 6.93); eq("p7b", round(z.imag, 2), 4.00); w = z * 1j; eq("p7r", abs(w), 8); eq("p7th", degrees(cmath.phase(w)), 120)
eq("p8", 1 - 0.01 / 2, 0.995); eq("p8c", round(cos(0.1), 6), 0.995004)

# exam practice
eq("x2", sf(1200 / (2 * s(20))), 1750)
P = [80, 260, 340, 280, 90]; E = 2 / 2 * (P[0] + P[-1] + 2 * sum(P[1:-1])); eq("x3", E, 1930)
tau = 12 / log(42 / 15); eq("x4a", sf(tau), 11.7); eq("x4t", round(tau, 2), 11.65); eq("x4b", sf(tau * log(42)), 43.6)
k = log(6 / 2.4) / 2; eq("x5k", sf(k), 0.458); eq("x5k4", sf(k, 4), 0.4581); eq("x5t", sf(log(60) / k), 8.94)
Wm = 35 * g; eq("x6W", sf(Wm), 343); eq("x6W4", sf(Wm, 4), 343.4)
TP = Wm * c(25) / s(75); TQ = Wm * c(50) / s(75); eq("x6P", sf(TP), 322); eq("x6Q", sf(TQ), 228)
eq("x6h", TP * c(50), TQ * c(25)); eq("x6v", TP * s(50) + TQ * s(25), Wm); eq("x6det", c(50) * s(25) + c(25) * s(50), s(75))
tm = 0.020 / 0.0050; eq("x7tau", tm, 4.0); eq("x7K", 0.60 / 0.0050, 120); eq("x7b", sf(120 * (1 - exp(-0.5))), 47.2); eq("x7c", sf(4 * log(10)), 9.21); eq("x7d", 0.6 / 0.02, 30)

# stretch
vol = lambda th: (1 / (2 * sin(th))) * (1 / cos(th))
assert min(range(1, 90), key=lambda d: vol(radians(d))) == 45
eq("s1", vol(0.7), 1 / sin(1.4))
t1, t2, t3 = 20, 44, 59
inf = (t1 * t3 - t2 * t2) / (t1 + t3 - 2 * t2); eq("s2 inf", inf, 84); eq("s2 r", (inf - t2) / (inf - t1), 0.625); eq("s2 r2", (inf - t3) / (inf - t2), 0.625); eq("s2 tau", sf(30 / log(1.6)), 63.8)
eq("e1", 88 * 0 + 44**2, 1936); eq("e2", 20 * 59, 1180); eq("e3", 2 * 44, 88); eq("e4", 20 + 59, 79)

# quiz
eq("q8", round(radians(4), 4), 0.0698); eq("q8b", round(s(4), 3), 0.070)
# time constant from a graph, half-life
eq("63", round(1 - exp(-1), 3), 0.632); eq("half", sf(log(2)), 0.693)
eq("g63", sf(20 + 0.632 * (80 - 20), 3), 57.9); eq("g half", sf(8.0 / log(2), 3), 11.5)
# pendulum clock
T = lambda l: 2 * pi * sqrt(l / g); r = T(1.001) / T(1.0) - 1
eq("clock", sf(100 * r, 2), 0.05); eq("sec", round(0.0005 * 24 * 3600, 1), 43.2); eq("exact s", round(r * 86400), 43)
print("ok")
