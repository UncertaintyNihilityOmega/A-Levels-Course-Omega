# checks/eng.control.py: recomputes every number in the chapter, simulating the loops
from math import isclose, sqrt, pi, exp, log, atan, cos, sin

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
def rk4(f, x, dt):
    a = f(x); b = f([u + dt / 2 * v for u, v in zip(x, a)]); c = f([u + dt / 2 * v for u, v in zip(x, b)]); d = f([u + dt * v for u, v in zip(x, c)])
    return [u + dt / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(x, a, b, c, d)]
def run(f, x0, T, dt):
    x, out = list(x0), []
    for k in range(int(round(T / dt)) + 1):
        out.append((k * dt, x[0])); x = rk4(f, x, dt)
    return out
def over(o, final): return (max(y for t, y in o) - final) / final * 100
def settle(o, final): return max([t for t, y in o if abs(y - final) > 0.02 * abs(final)] or [0])

# warm-up
eq("w1", round((1 - exp(-1)) * 100), 63); eq("w3", 2 * 3, 6)
# closed-loop gains
cl = lambda C, G, H: C * G / (1 + C * G * H)
eq("c5", cl(5, 4, 0.2), 4.0); eq("c50", sf(cl(50, 4, 0.2)), 4.88); eq("g3", sf(cl(50, 3, 0.2)), 4.84)
eq("fall", sf((cl(50, 4, 0.2) - cl(50, 3, 0.2)) / cl(50, 4, 0.2) * 100, 1), 0.8); eq("open fall", (4 - 3) / 4 * 100, 25)
inner = cl(10, 1, 0.1); eq("inner", inner, 5.0); eq("outer", sf(cl(2 * inner, 1, 1), 2), 0.91)
# on-off
t_on = 30 * log((30 - 19.5) / (30 - 20.5)); t_off = 30 * log((20.5 - 10) / (19.5 - 10)); eq("on", sf(t_on), 3.00, 0.005); eq("off", sf(t_off), 3.00, 0.005)
eq("starts", round(60 / (t_on + t_off)), 10); tn = 30 * log(10.1 / 9.9); eq("narrow", sf(tn, 2), 0.60); eq("narrow starts", round(60 / (2 * tn)), 50)
# step test
eq("K", (100 - 20) / 40, 2.0); eq("63", sf(20 + (1 - exp(-1)) * 80), 70.6)
# P control
eq("tau_cl", 150 / (1 + 2 * 4.5), 15); eq("final", 50 * 9 / 10, 45); eq("u0", 4.5 * 50, 225); eq("lim", sf(100 / 4.5, 2), 22)
for kk in (1, 9):   # the plotted curves against a simulation, time in units of tau
    o = run(lambda x: [-x[0] + kk * (1 - x[0])], [0], 1.0, 0.001)
    eq("plot", o[-1][1], kk / (1 + kk) * (1 - exp(-(1 + kk))), 1e-6)
# motor P
eq("KKp", 20 * 0.2, 4); eq("tcl", 0.5 / 5, 0.10); eq("err", 100 / 5, 20); eq("drop", 20 * 1.0 / 5, 4); eq("open drop", 20 * 1.0, 20)
# motor PI
Ki = (5 / (2 * 0.7)) ** 2 / 10; eq("Ki", sf(Ki), 1.28); eq("root", sf(sqrt(10 * Ki), 4), 3.571)
wn = sqrt(20 * Ki / 0.5); eq("wn", sf(wn), 7.14); eq("zeta", (1 + 4) / (2 * sqrt(0.5 * 20 * Ki)), 0.7, 1e-9); eq("ts", sf(4 / (0.7 * wn), 2), 0.80)
o = run(lambda x: [(-x[0] + 20 * (0.2 * (100 - x[0]) + Ki * x[1])) / 0.5, 100 - x[0]], [0, 0], 4, 0.001)
eq("PI ov", round(over(o, 100)), 14); eq("std ov", round(exp(-pi * 0.7 / sqrt(1 - 0.49)) * 100), 5)
# slider PD
wn2 = sqrt((1 + 8) / 1); eq("wn2", wn2, 3); eq("z P", sf(0.5 / (2 * wn2), 2), 0.083); eq("err", sf(1 / 9 * 100, 2), 11); eq("Kd", 0.7 * 2 * wn2 - 0.5, 3.7)
eq("noise slope", sf(2 * pi * 100 * 0.01, 2), 6.3); eq("noise force", round(3.7 * 2 * pi * 100 * 0.01), 23)
# PID figure
def mass(kp, ki, kd, T=60):
    return run(lambda x: [x[1], kp * (1 - x[0]) + ki * x[2] - kd * x[1] - 0.5 * x[1] - x[0], 1 - x[0]], [0, 0, 0], T, 0.002)
o = mass(8, 4, 3.7, 20); eq("PID ov", round(over(o, 1)), 14, 1); eq("PID ts", round(settle(o, 1)), 4)
o = mass(8, 0, 0); eq("P final", sf(o[-1][1], 2), 0.89, 0.006)
pi_o = mass(8, 2, 0, 12); p_o = mass(8, 0, 0, 12); assert max(y for t, y in pi_o) > max(y for t, y in p_o)
# step figure
z, w = 0.4, 2.0
o = [(t, 1 - exp(-z * w * t) * (cos(w * sqrt(1 - z * z) * t) + z / sqrt(1 - z * z) * sin(w * sqrt(1 - z * z) * t))) for t in (i / 2000 for i in range(20001))]
t10 = next(t for t, y in o if y >= 0.1); t90 = next(t for t, y in o if y >= 0.9)
eq("rise", sf(t90 - t10, 2), 0.73); eq("fig ov", round(over(o, 1)), 25); eq("fig ts", sf(settle(o, 1), 2), 4.2); eq("fig peak", sf(pi / (w * sqrt(1 - z * z)), 2), 1.7)
# zeta table
for zz, ov in ((0.2, 53), (0.4, 25), (0.5, 16), (0.6, 9.5), (0.7, 4.6)):
    v = exp(-pi * zz / sqrt(1 - zz * zz)) * 100; eq(f"ov {zz}", round(v, 1 if ov < 10 else 0), ov)
eq("envelope", round(exp(-4) * 100), 2)
# temperature eg
eq("ov", (66.4 - 60) / 40 * 100, 16, 1e-9); wd = pi / 40; eq("wd", sf(wd), 0.0785); wn3 = wd / sqrt(0.75); eq("wn3", sf(wn3), 0.0907); eq("ts3", round(4 / (0.5 * wn3)), 88)
# delay table
for G, want in ((0.5, [0.5, 0.25, 0.375, 0.3125]), (1, [1, 0, 1, 0]), (1.5, [1.5, -0.75, 2.625, -2.4375])):
    y, seq = 0.0, []
    for i in range(4):
        y = G * (1 - y); seq.append(y)
    assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(seq, want)), (G, seq)
# ultimate gain of the delayed oven
def ultimate(tau, L):
    lo, hi = 1e-3, pi / L
    for i in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * L + atan(m * tau) < pi else (lo, m)
    return sqrt(1 + (lo * tau) ** 2), 2 * pi / lo
Ku, Tu = ultimate(60, 10); eq("Ku", sf(Ku), 10.1); eq("Tu", sf(Tu), 37.6)
eq("Kp", sf(0.6 * 10.1), 6.06, 0.03); eq("Kp", sf(0.6 * Ku), 6.04)
Kp, Ti, Td = 0.6 * Ku, Tu / 2, Tu / 8
eq("Ti", sf(Ti), 18.8); eq("Ki", sf(Kp / Ti, 2), 0.32); eq("Td", sf(Td, 2), 4.7); eq("Kd", sf(Kp * Td, 2), 28)
def oven(kp, ki=0, kd=0, L=10, tau=60, T=2400, dt=0.02):
    buf = [0.0] * int(round(L / dt)); y = I = prev = dfil = 0.0; out = []; i = 0; Tf = kd / max(kp, 1) / 100
    for k in range(int(T / dt) + 1):
        out.append((k * dt, y)); e = 1 - y; d = -(y - prev) / dt; prev = y; dfil += (d - dfil) * dt / (Tf + dt); I += e * dt
        buf.append(kp * e + ki * I + kd * dfil); y += dt * (buf[i] - y) / tau; i += 1
    return out
o = oven(Kp, Kp / Ti, Kp * Td); eq("ZN ov", round(over(o, 1)), 56, 1); eq("ZN ts", round(settle(o, 1)), 96, 1)
o = oven(4, 0.05, 20); assert over(o, 1) < 1; eq("soft ts", round(settle(o, 1)), 50, 1)
for kp, ov, ts, err in ((2, 0, 52, 33), (5, 33, 85, 17), (9, 92, 500, 10)):
    o = oven(kp); f = kp / (1 + kp)
    eq(f"tab ov {kp}", round(over(o, f)), ov); eq(f"tab ts {kp}", round(settle(o, f)), ts, 12 if kp == 9 else 1); eq(f"tab err {kp}", round(100 / (1 + kp)), err)
o = oven(12, T=600); assert max(abs(y) for t, y in o[-5000:]) > 100   # unstable beyond Ku
# discrete hand calculation
def disc(dt, n=4):
    y, seq = 0.0, []
    for i in range(n):
        y += dt / 10 * (4 * (50 - y) - y); seq.append(y)
    return seq
assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(disc(1), [20, 30, 35, 37.5])), disc(1)
assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(disc(5, 3), [100, -50, 175])), disc(5)
eq("factor1", 1 - 0.1 * 5, 0.5); eq("factor5", 1 - 0.5 * 5, -1.5); eq("tcl", 10 / 5, 2)
# spot the error
eq("spot", sf(cl(20, 0.5, 1), 2), 0.91); eq("wrong", sf(10 / (1 - 10)), -1.11)
# practice
eq("p2", sf(12 / 7), 1.71); eq("p4", 40 / 4, 10); eq("p6", (76 - 70) / 30 * 100, 20)
y, seq = 0.0, []
for i in range(4):
    y = 0.8 * (1 - y); seq.append(sf(y))
assert seq == [0.8, 0.16, 0.672, 0.262], seq; eq("p7", sf(0.8 / 1.8), 0.444)
# exam
eq("e2", sf(cl(20, 3, 0.1)), 8.57); eq("e2lim", 1 / 0.1, 10)
eq("e3 KK", 5 * 3, 15); eq("e3 tau", 0.8 / 16, 0.05); eq("e3 err", 100 / 16, 6.25); eq("e3 d", 5 * -2 / 16, -0.625)
wd4 = pi / 0.5; eq("e4 wd", sf(wd4), 6.28); eq("e4 wn", sf(wd4 / 0.8), 7.85); eq("e4 ts", sf(4 / (0.6 * wd4 / 0.8), 2), 0.85)
eq("e5 Kd", 0.7 * 2 * sqrt(2 * 50) - 3, 11); eq("e5 err", 5 / 50, 0.10)
y, seq = 0.0, []
for i in range(3):
    u = 2 * (40 - y); y += 2.5 / 25 * (2 * u - y); seq.append(sf(y))
assert seq == [16, 24, 28], seq; eq("e6 ss", 40 * 4 / 5, 32); eq("e6 dtmax", 2 * 25 / 5, 10)
# stretch
eq("s1", 9 / 32, 0.28, 0.0025); eq("s1b", 3 ** 2 - 4 * 2 * 4 * (9 / 32), 0)
for a, settles, osc in ((0.2, True, False), (0.6, True, True), (1.2, False, True)):
    ys = [0.0, 0.0]; us = [0.0, 0.0]; u = 0.0
    hist = [0.0, 0.0]
    for k in range(200):
        y = hist[-2]; u += a * (1 - y); hist.append(u); ys.append(y)
    assert (abs(ys[-1] - 1) < 1e-3) == settles, (a, ys[-5:])
    assert (max(ys) > 1 + 1e-6) == osc, (a, max(ys))
# bath, on-off with delay, hotplate, tank, PID trace
eq("LG", 24 * 0.8, 19.2); eq("sens", sf(25 / 20.2, 2), 1.2); t1, t2 = cl(24, 0.8, 1), cl(24, 0.6, 1)
eq("T1", sf(t1), 0.950); eq("T2", sf(t2), 0.935); eq("exact fall", sf((t1 - t2) / t1 * 100, 2), 1.6); eq("open", 0.8 * 15, 12); eq("closed", sf(12 / 20.2, 2), 0.59)
eq("hi", sf(30 - 9.5 * exp(-1 / 30), 4), 20.81); eq("lo", sf(10 + 9.5 * exp(-1 / 30), 4), 19.19)
eq("tau hp", 0.5 * 600, 300); eq("P hold", 40 / 0.5, 80); eq("tank", 1 / 0.02 - 1, 49)
integ, outs = 0.0, []
for y in (0, 20, 45):
    e = 60 - y; u = 4 * e + 0.5 * (integ + e)
    if u > 255: u = 255
    elif u < 0: u = 0
    else: integ += e
    outs.append((u, integ))
assert outs == [(255, 0.0), (180, 40.0), (87.5, 55.0)], outs; eq("trial", 4 * 60 + 0.5 * 60, 270)
# units, sampled step, manual tuning
eq("sp", 150 * 0.020, 3.0); eq("ev", 5 * 0.020, 0.10); eq("max", 5.0 / 0.020, 250)
data = [0, 16, 39, 54, 56, 52, 49, 49.5, 50]
eq("dov", (max(data) - 50) / 50 * 100, 12); t10d = 5 / 16; t90d = 2 + (45 - 39) / (54 - 39); eq("t10", sf(t10d, 2), 0.31); eq("t90", t90d, 2.4); eq("tr", sf(t90d - t10d, 2), 2.1)
assert max(t for t, v in enumerate(data) if not 49 <= v <= 51) == 5
eq("routh", (0.5 + 3.7) * (1 + 8), 37.8); assert 37.8 > 4
o = mass(8, 4, 3.7, 20); assert over(o, 1) < 20 and abs(o[-1][1] - 1) < 1e-3
# exam: ultimate gain of the water heater; edge of the third-order loop
w = 0.343; eq("wh d", w * 5, 1.715, 1e-9); eq("wh p", sf(atan(w * 20), 4), 1.426); eq("wh s", w * 5 + atan(w * 20), 3.141, 5e-4); ku = sqrt(1 + (w * 20) ** 2) / 2; tu = 2 * pi / w
eq("wh ku", sf(ku), 3.47); eq("wh tu", sf(tu), 18.3); eq("wh kp", sf(0.45 * ku), 1.56); eq("wh ti", sf(tu / 1.2), 15.3)
a, b, c1 = 1.0, 4.2, 9.0; d = b * c1 / a; lam = 1j * sqrt(c1 / a); assert abs(a * lam ** 3 + b * lam ** 2 + c1 * lam + d) < 1e-9
# first-order plant as an RC filter: size and lag of 1/(1 + j w tau) at the exam frequency
h = 1 / (1 + 1j * 0.343 * 20); eq("plant size", abs(h), 1 / sqrt(1 + (0.343 * 20) ** 2)); eq("plant lag", atan(h.imag / h.real), -atan(0.343 * 20))
# motor PI: the speed starts with slope K*Kp*r/tau, not zero
eq("start slope", 20 * 0.2 * 100 / 0.5, 800)
# quiz
eq("q ov", (130 - 100) / 100 * 100, 30)
print("ok")
