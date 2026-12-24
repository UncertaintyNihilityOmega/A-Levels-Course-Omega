# checks/eng.flow.py: recomputes every number in the chapter
from math import pi, sqrt, log10, sin, cos, radians, isclose

g, rw, ra, mw, ma = 9.81, 1000.0, 1.20, 1.00e-3, 1.8e-5

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def area(d):
    return pi * d * d / 4

def haaland(eD, Re):
    return (-1.8 * log10((eD / 3.7) ** 1.11 + 6.9 / Re)) ** -2

def pipe(Q, D, eps, L, rho=rw, mu=mw):
    v = Q / area(D); Re = rho * v * D / mu
    f = 64 / Re if Re < 2000 else haaland(eps / D, Re)
    return v, Re, f, f * L / D * v * v / (2 * g)

# warm-up
eq("w1", 1.0 * (100 / 50) ** 2, 4.0); eq("w2", sf(rw * g * 4 / 1000), 39.2)
eq("nu water", mw / rw, 1.0e-6); eq("nu air", ma / ra, 1.5e-5)

# viscosity
tau = 0.10 * 0.80 / 0.0005; eq("tray tau", tau, 160); eq("tray F", tau * 0.2, 32); eq("tray P", tau * 0.2 * 0.8, 25.6)
om = 1500 * 2 * pi / 60; U = om * 0.025; tau = 0.03 * U / 5e-5; A = pi * 0.05 * 0.08; F = tau * A
eq("om", sf(om, 4), 157.1); eq("U", sf(U), 3.93); eq("tau", sf(tau, 4), 2356); eq("A", sf(A, 4), 0.01257); eq("F", sf(F), 29.6); eq("T", sf(F * 0.025), 0.740); eq("P", sf(F * 0.025 * om), 116)

# Reynolds
eq("Re20", rw * 0.5 * 0.02 / mw, 10000); eq("vcrit", 2000 * mw / (rw * 0.02), 0.10)
eq("profile turb", sf(60 / 49, 2), 1.2)

# laminar oil
v = 0.002 / area(0.05); Re = 870 * v * 0.05 / 0.10; dp = 128 * 0.10 * 20 * 0.002 / (pi * 0.05 ** 4)
eq("oil v", sf(v, 4), 1.019); eq("oil Re", sf(Re), 443); eq("oil dp", sf(dp / 1000), 26.1); eq("oil P", sf(dp * 0.002), 52.2); eq("dp int", round(dp), 26076)
f = 64 / Re; hf = f * (20 / 0.05) * v * v / (2 * g); eq("f", sf(f, 4), 0.1444); eq("hf", sf(hf), 3.06); eq("rgh", sf(870 * g * hf / 1000), 26.1); eq("same", 870 * g * hf, dp, 1e-6)
eq("10pc", round((1.1 ** 4 - 1) * 100), 46)

# house
v, Re, f, hf = pipe(3e-4, 0.02, 1.5e-6, 30)
eq("house v", sf(v), 0.955); eq("house Re", sf(Re), 19100); eq("eD", 0.0015 / 20, 7.5e-5, 1e-12); eq("house f", sf(f), 0.0262); eq("house f4", sf(f, 4), 0.02616); eq("house hf", sf(hf), 1.82)
eq("house kPa", round(rw * g * hf / 1000), 18); eq("Re printed", round(Re), 19099)
eq("32", (4 ** 2) * 2, 32)

K = 6 * 1.5 + 0.15 + 1.0; eq("K", K, 10.15)
hm = K * v * v / (2 * g); eq("hm20", sf(hm, 2), 0.47); H = 5 + hf + hm; eq("H20", sf(H), 7.30)
v15, Re15, f15, hf15 = pipe(3e-4, 0.015, 1.5e-6, 30); hm15 = K * v15 ** 2 / (2 * g)
eq("v15", sf(v15, 4), 1.698); eq("Re15", sf(Re15), 25500); eq("f15", sf(f15), 0.0244); eq("hf15", sf(hf15), 7.18); eq("hm15", sf(hm15), 1.49); eq("H15", sf(5 + hf15 + hm15), 13.7); eq("avail", sf(100000 / (rw * g)), 10.2)
ratio = pipe(3e-4, 0.01, 1.5e-6, 30)[3] / hf; eq("halving", round(ratio), 27)

# sump pump
v, Re, f, hf = pipe(0.012, 0.08, 4.5e-5, 60); hv = v * v / (2 * g); hm = 8 * hv; H = 18 + hf + hm
eq("s v", sf(v, 4), 2.387); eq("s Re", sf(Re), 191000); eq("s eD", sf(0.045 / 80, 2), 5.6e-4); eq("s f", sf(f), 0.0190); eq("s hv", sf(hv, 4), 0.2905); eq("s hf", sf(hf), 4.15); eq("s hm", sf(hm), 2.32); eq("s H", sf(H, 4), 24.47)
P = rw * g * 0.012 * H / 0.65; eq("s P", sf(P / 1000), 4.43); eq("lift P", sf(rw * g * 0.012 * 18 / 1000), 2.12)
eq("extra third", sf((hf + hm) / 18, 1), 0.4)

# pump/system
def op(a, b, c, k):  # H = a - b Q^2 = c + k Q^2
    Q2 = (a - c) / (b + k); return sqrt(Q2), c + k * Q2
Q, H = op(30, 0.5, 10, 0.8); eq("op Q", sf(Q), 3.92); eq("op H", sf(H), 22.3); eq("op Q2", sf(Q * Q, 4), 15.38)
eq("op P", sf(rw * g * Q / 1000 * H / 0.6 / 1000), 1.43)
eq("A", sf(op(20, 0.6, 10, 0.8)[0]), 2.67); eq("B", sf(op(30, 0.5, 10, 0.8)[0]), 3.92); eq("C", sf(op(50, 0.7, 10, 0.8)[0]), 5.16)
Q, H = op(30, 0.5, 10, 2.0); eq("thr Q", sf(Q), 2.83); eq("thr H", sf(H), 26.0)
Q, H = op(19.2, 0.5, 10, 0.8); eq("80 Q", sf(Q), 2.66); eq("80 H", sf(H), 15.7); Ht = 30 - 0.5 * Q * Q
eq("thrott H", sf(Ht), 26.5); eq("P thr", round(rw * g * Q / 1000 * Ht, -1), 690); eq("P spd", round(rw * g * Q / 1000 * H), 409)

# momentum
md = rw * area(0.025) * 20; eq("md", sf(md), 9.82); eq("plate", sf(md * 20), 196); eq("bucket", sf(2 * md * 20), 393)
v1 = 0.008 / area(0.064); v2 = 0.008 / area(0.025); p1 = 500 * (v2 ** 2 - v1 ** 2)
eq("fh v1", sf(v1), 2.49); eq("fh v2", sf(v2), 16.3); eq("fh p", sf(p1 / 1000, 4), 129.7); eq("fh dv", sf(v2 - v1, 4), 13.81)
R = 8 * (v2 - v1) - p1 * area(0.064); eq("fh R", sf(R), -307); eq("fh a", sf(8 * (v2 - v1)), 110); eq("fh b", sf(p1 * area(0.064)), 417); eq("fh push", sf(8 * v2), 130)
v = 0.03 / area(0.1); mv = 30 * v; pA = 200000 * area(0.1)
eq("bend v", sf(v), 3.82); eq("mv", sf(mv), 115); eq("pA", sf(pA, 4), 1571); F = pA + mv; eq("F", sf(F, 4), 1685); eq("R", sf(F * sqrt(2), 4), 2383)

# drag/lift
def drag(v, CD, A, rho=ra): return 0.5 * rho * v * v * CD * A
eq("cyc10", drag(10, 0.9, 0.4), 21.6); eq("P10", drag(10, 0.9, 0.4) * 10, 216); eq("cyc15", drag(15, 0.9, 0.4), 48.6); eq("P15", drag(15, 0.9, 0.4) * 15, 729); eq("cubed", sf(1.5 ** 3, 2), 3.4)
F = drag(31.3, 0.30, 2.2); eq("car", sf(F), 388); rr = 0.012 * 1500 * g; eq("rr", sf(rr), 177); eq("sav cd", sf(F * 0.1), 38.8)
eq("rr2", sf(0.012 * 1400 * g), 165); eq("sav m", sf(rr - 0.012 * 1400 * g), 11.8); assert F * 0.1 > 3 * (rr - 0.012 * 1400 * g)
v = sqrt(2 * 1100 * g / (ra * 1.6 * 16)); eq("stall", sf(v), 26.5); eq("kmh", round(v * 3.6, -0), 95)
def vt(d, rs, rf, CD): return sqrt(4 * d * (rs - rf) * g / (3 * rf * CD))
v = vt(0.002, 1000, ra, 0.47); eq("rain", sf(v), 6.81); eq("rain Re", round(ra * v * 0.002 / ma), 908)
eq("fog", sf((20e-6) ** 2 * (1000 - ra) * g / (18 * ma)), 0.0121)

# similarity
vm = 25 * 8 * 1e-6 / 1.5e-5; eq("vm", sf(vm), 13.3); ratio = ra * 25 ** 2 * 64 / (rw * vm ** 2); eq("ratio", ratio, 0.27); eq("Fp", ratio * 8.0, 2.16)
eq("CD", sf(2160 / (0.5 * ra * 625 * 8.75), 2), 0.66); eq("wind", 25 * 8, 200)
eq("ratio2", ra * 1.5e-5 ** 2 / (rw * 1e-6 ** 2), 0.27)

# spot the error
Pw = rw * g * 0.008 * 22; eq("se w", sf(Pw / 1000), 1.73); eq("se bad", sf(Pw * 0.7 / 1000), 1.21); eq("se good", sf(Pw / 0.7 / 1000), 2.47)

# practice
eq("p1", mw * 0.5 / 0.0002, 2.5)
eq("p2", ra * 8 * 0.3 / ma, 160000)
v = 5e-6 / area(0.01); eq("p3v", sf(v, 2), 0.064); eq("p3Re", sf(1400 * v * 0.01 / 2.0, 2), 0.45); eq("p3dp", sf(128 * 2 * 1 * 5e-6 / (pi * 0.01 ** 4) / 1000), 40.7)
v, Re, f, hf = pipe(1.5 * area(0.05), 0.05, 4.5e-5, 100); eq("p4Re", Re, 75000, 1e-6); eq("p4f", sf(f), 0.0223); eq("p4h", sf(hf), 5.11)
hv = 4 / (2 * g); eq("p5", sf(hv), 0.204); eq("p5g", sf(10 * hv), 2.04); eq("p5h", sf(2.1 * hv, 2), 0.43)
md = rw * area(0.04) * 15; eq("p6m", sf(md), 18.8); eq("p6F", sf(md * 15 * sqrt(2)), 400)
v = 0.002 ** 2 * 6950 * g / (18 * 0.5); eq("p7v", sf(v, 2), 0.030); eq("p7Re", sf(900 * v * 0.002 / 0.5, 2), 0.11); eq("p7v3", sf(v), 0.0303)
eq("p8", sf(drag(30, 1.2, 2.0) / 1000), 1.30)
eq("p9", sf(2 * 10 * 1e-6 / 1.15e-4, 2), 0.17)

# exam practice
eq("e2", sf(1060 * 0.3 * 0.004 / 3.5e-3), 363)
v = 6e-4 / area(0.025); Re = 890 * v * 0.025 / 0.15; dp = 128 * 0.15 * 15 * 6e-4 / (pi * 0.025 ** 4)
eq("e3v", sf(v), 1.22); eq("e3Re", sf(Re), 181); eq("e3dp", sf(dp / 1000), 141); eq("e3P", sf(dp * 6e-4), 84.5)
v, Re, f, hf = pipe(0.004, 0.05, 1.5e-4, 40); hm = 6 * v * v / (2 * g); H = 12 + hf + hm
eq("e4v", sf(v), 2.04); eq("e4Re", sf(Re), 102000); eq("e4f", sf(f), 0.0274); eq("e4eD", 0.15 / 50, 0.003, 1e-12); eq("e4hf", sf(hf), 4.63); eq("e4hm", sf(hm), 1.27); eq("e4H", sf(H), 17.9); eq("e4P", sf(rw * g * 0.004 * H / 0.55 / 1000), 1.28)
md = rw * area(0.03) * 25; eq("e5m", sf(md), 17.7); eq("e5F", sf(md * 25), 442)
v = 0.06 / area(0.15); pA = 150000 * area(0.15); F = pA + 60 * v; c = radians(60)
eq("e6v", sf(v), 3.40); eq("e6pA", sf(pA, 4), 2651); Fx = F * (cos(c) - 1); Fy = F * sin(c)
eq("e6x", sf(Fx, 4), -1427); eq("e6y", sf(Fy, 4), 2472); eq("e6R", sf(sqrt(Fx * Fx + Fy * Fy), 4), 2854)
eq("e7a", drag(20, 0.35, 3.5), 294); eq("e7Pa", sf(294 * 20 / 1000), 5.88); eq("e7b", sf(drag(30, 0.35, 3.5)), 662); eq("e7Pb", sf(drag(30, 0.35, 3.5) * 30 / 1000), 19.8)
Q, H = op(24, 0.25, 6, 0.75); eq("e8Q", sf(Q), 4.24); eq("e8H", H, 19.5, 1e-9); eq("e8P", sf(rw * g * Q / 1000 * H / 0.62 / 1000), 1.31)

# stretch
def vel(f): return sqrt(2 * g * 15 / (4000 * f + 4))
f = 0.02; v1 = vel(f); eq("st v1", sf(v1), 1.87); Re = 1000 * v1 * 0.05 / mw; eq("st Re", sf(Re), 93600)
f2 = haaland(0.005 / 50, Re); eq("st f2", sf(f2), 0.0185); eq("st v2", sf(vel(f2)), 1.94)
for i in range(30):
    f = haaland(1e-4, 1000 * vel(f) * 0.05 / mw)
v = vel(f); eq("st f", sf(f, 4), 0.01835); eq("st v", sf(v), 1.95); eq("st Q", sf(v * area(0.05) * 1000), 3.83)
A = area(0.06); eq("pel A", sf(A, 4), 2.827e-3); eq("pel P", sf(0.5 * rw * A * 50 ** 3 / 1000), 177); eq("pel F", sf(2 * rw * A * 50 * 25 / 1000), 7.07)
# pump speed laws: closed loop, valve or slower pump
V1 = sqrt(30 / 1.3); H1 = 0.8 * V1 ** 2; P1 = rw * g * V1 / 1000 * H1; V2 = 0.75 * V1
eq("aff V1", sf(V1), 4.80); eq("aff V1b", sf(V1, 4), 4.804); eq("aff H1", sf(H1), 18.5); eq("aff P1", sf(P1), 870); eq("aff V2", sf(V2), 3.60); eq("aff V2b", sf(V2, 4), 3.603)
Ht = 30 - 0.5 * V2 ** 2; Pt = rw * g * V2 / 1000 * Ht; Ps = P1 * 0.75 ** 3
eq("aff Ht", sf(Ht), 23.5); eq("aff Pt", sf(Pt), 831); eq("aff Ps", sf(Ps), 367); eq("aff chk", sf(rw * g * V2 / 1000 * 0.8 * V2 ** 2), 367)
eq("aff in t", round(Pt / 0.6), 1385); eq("aff in s", round(Ps / 0.6), 612); eq("aff save", round((Pt - Ps) / 0.6), 773); eq("aff kWh", sf((Pt - Ps) / 0.6 * 4000 / 1000), 3090); eq("aff pct", round((1 - Ps / Pt) * 100), 56)
# lift and similarity questions
eq("glider", sf(sqrt(2 * 350 * g / (ra * 11 * 1.4))), 19.3)
q = 0.5 * 1.0 * 50 ** 2; CL = 900 * g / (q * 15); eq("ac q", q, 1250); eq("ac CL", sf(CL), 0.471); eq("ac D", q * 0.04 * 15, 750); eq("ac P", sf(750 * 50 / 0.8 / 1000), 46.9)
eq("sim air", 30 * 10, 300); eq("sim water", 30 * 10 * 1.0e-6 / 1.5e-5, 20, 1e-9); eq("sim F", 1600 * (1.20 / 1000) * (30 / 20) ** 2 * 100, 432, 1e-6)
# FIX (reader): pump at 80% speed
eq("H at n=0.8", 30 * 0.8 ** 2, 19.2, 1e-9); eq("similar point", (30 - 0.5 * (2.0 / 0.8) ** 2) * 0.8 ** 2, 19.2 - 0.5 * 2.0 ** 2, 1e-9)
print("ok")

# finding the flow rate by iteration
def vv(f): return sqrt(2 * g * 4 / (1600 * f + 3.5))
f = 0.02; v = vv(f); eq("it v1", sf(v), 1.49); eq("it Re1", sf(1000 * v * 0.025 / mw), 37200)
f = haaland(0.005 / 25, 1000 * v * 0.025 / mw); eq("it f2", sf(f), 0.0227); v = vv(f); eq("it v2", sf(v), 1.40); eq("it Re2", sf(1000 * v * 0.025 / mw), 35100)
f = haaland(0.005 / 25, 1000 * v * 0.025 / mw); eq("it f3", sf(f), 0.0229); v = vv(f); eq("it v3", sf(v, 4), 1.397)
f = haaland(0.005 / 25, 1000 * v * 0.025 / mw); eq("it f4", sf(f), 0.0230)
for i in range(20):
    v = vv(f); f = haaland(0.005 / 25, 1000 * v * 0.025 / mw)
eq("it vf", sf(v, 4), 1.396); Q = v * area(0.025); eq("it Q", sf(Q), 6.85e-4); eq("torr", sf(sqrt(2 * g * 4), 2), 8.9); assert v < sqrt(2 * g * 4) / 6
# duct
Dh = 4 * 0.4 * 0.2 / (2 * 0.6); eq("Dh", sf(Dh), 0.267); Re = ra * 4 * Dh / ma; eq("duct Re", sf(Re), 71100); eq("duct eD", sf(0.15e-3 / Dh, 2), 5.6e-4)
f = haaland(0.15e-3 / Dh, Re); eq("duct f", sf(f), 0.0213); eq("duct f4", sf(f, 4), 0.02126); eq("duct dp", sf(f * 20 / Dh * 0.5 * ra * 16), 15.3)
# series/parallel
eq("par h", 0.5 * 4 ** 2, 8.0); eq("par B", 2.0 * 2 ** 2, 8.0); eq("ser h", 2.5 * 36, 90)
eq("par2a", 0.2 * 36, 7.2, 1e-9); eq("par2b", 1.8 * 4, 7.2, 1e-9); eq("square", 4 * 0.25 ** 2 / (4 * 0.25), 0.25)
# suction
p = 101000 - 9810 * 4.2 - 500 * 4; eq("pin", sf(p / 1000), 57.8); eq("zmax", sf((101000 - 2340 - 2000) / 9810 - 1.2), 8.65)
# jet engine
eq("thrust", 60 * (600 - 250), 21000)
# parachute and sign post
A = 2 * 5 * g / (ra * 25 * 1.5); eq("chute A", sf(A), 2.18); eq("chute D", sf(sqrt(4 * A / pi)), 1.67)
F = drag(40, 1.2, 2.0); eq("sign F", F, 2304); eq("sign M", sf(F * 3 / 1000), 6.91); eq("sign Z", sf(F * 3 / 150e6 * 1e6), 46.1)
# falling ball viscometer
mu = 0.003 ** 2 * (7850 - 1260) * g / (18 * 0.05); eq("visc", sf(mu), 0.646); eq("visc Re", sf(1260 * 0.05 * 0.003 / mu, 2), 0.29); eq("vt", 0.2 / 4.0, 0.05); eq("ratio water", round(mu / mw, -1), 650)
