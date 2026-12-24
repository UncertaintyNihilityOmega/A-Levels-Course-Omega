# checks/eng.mechanics.py: recomputes every number in the chapter
from math import pi, sin, cos, asin, acos, sqrt, exp, log, degrees, radians, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

g = 9.81
W = lambda n: n * 2 * pi / 60          # rev/min -> rad/s
# warm-up
eq("w1", 400 * 0.50, 200); eq("w2", 80 * 0.30 / 0.060, 400); eq("w3 w", sf(W(600)), 62.8); eq("w3 P", sf(5 * W(600)), 314)
# crowbar
eq("crow VR", 600 / 60, 10); eq("crow MA", 900 / 100, 9); eq("crow eta", 9 / 10, 0.9)
# tackle
eq("tk MA", 600 / 200, 3); eq("tk eta", 3 / 4, 0.75); eq("tk in", 200 * 4 * 1.5, 1200); eq("tk out", 600 * 1.5, 900)
# screw jack
VR = 2 * pi * 300 / 5; eq("jack VR", sf(VR), 377); MA = 0.30 * VR; eq("jack MA", sf(MA), 113); E = 8000 / MA; eq("jack E", sf(E), 70.7)
eq("jack in", sf(E * 2 * pi * 0.3), 133); eq("jack out", 8000 * 0.005, 40); eq("jack ratio", sf(40 / (E * 2 * pi * 0.3), 2), 0.30)
# compound example
G = 45 / 15 * 60 / 15; eq("comp G", G, 12); eq("comp n", 1440 / G, 120)
T = 0.96 ** 2 * G * 2.5; eq("comp T", sf(T), 27.6); Pin = 2.5 * W(1440); eq("comp Pin", sf(Pin), 377); Po = T * W(120); eq("comp Pout", sf(Po), 347); eq("comp eff", sf(Po / Pin, 2), 0.92)
eq("centres1", 2 * (15 + 45) / 2, 60); eq("centres2", 2 * (15 + 60) / 2, 75)
# winch
Wt = 200 * g; eq("winch W", Wt, 1962); eq("winch n", 1400 / 40, 35); eq("winch w", sf(W(35)), 3.67); v = W(35) * 0.060; eq("winch v", sf(v), 0.220)
eq("winch Pu", sf(Wt * v, 4), 431.5); Pi = Wt * v / 0.45; eq("winch Pi", sf(Pi), 959)
Td = Wt * 0.060; eq("winch Td", sf(Td), 118); Tm = Td / (40 * 0.45); eq("winch Tm", sf(Tm), 6.54); eq("winch wm", sf(W(1400), 4), 146.6); eq("winch P2", sf(Tm * W(1400)), 959)
# bicycle
eq("bike n", 80 * 48 / 16, 240); vb = 240 / 60 * pi * 0.68; eq("bike v", sf(vb), 8.55); eq("bike kmh", sf(vb * 3.6, 2), 31)
Tw = 0.97 * 35 / 3; eq("bike Tw", sf(Tw), 11.3); F = Tw / 0.34; eq("bike F", sf(F), 33.3); eq("bike Pout", sf(F * vb), 284); eq("bike Pin", sf(35 * W(80)), 293); eq("bike eff", sf(F * vb / (35 * W(80)), 2), 0.97)
# epicyclic example
eq("Np", (78 - 30) / 2, 24); wc = 3000 * 30 / 108; eq("wc", sf(wc), 833); eq("ratio", 1 + 78 / 30, 3.6); eq("Tout", sf(0.97 * 3.6 * 150), 524); eq("planet fit", (30 + 78) % 3, 0)
eq("sun fixed", sf(1 + 30 / 78), 1.38); eq("carrier fixed", 78 / 30, 2.6)
# Watt: planet held at w = 0, equal teeth: (ws - wc)/(0 - wc) = -1
wcw = 1.0; ws = wcw + wcw * 1; eq("watt", ws / wcw, 2)
# conveyor belt
vbelt = pi * 0.150 * 1450 / 60; eq("belt v", sf(vbelt, 4), 11.39)
th = pi - 2 * asin((400 - 150) / (2 * 600)); eq("belt th", sf(th, 4), 2.722); eq("belt deg", sf(degrees(th)), 156)
r = exp(0.30 * th); eq("belt ratio", sf(r, 4), 2.263); T2 = 900 / r; eq("belt T2", sf(T2), 398); P = (900 - T2) * vbelt; eq("belt P", sf(P / 1000), 5.72)
eq("belt margin", sf(P / 4500, 2), 1.3); eq("belt n2", sf(1450 * 150 / 400), 544); Tdr = (900 - T2) * 0.200; eq("belt Td", sf(Tdr), 100); eq("belt P2", sf(Tdr * W(1450 * 150 / 400) / 1000), 5.72)
eq("belt w2", sf(W(1450 * 150 / 400)), 56.9)
# cam
h, beta, w = 0.020, 2 * pi / 3, W(600); eq("cam w", sf(w), 62.8); eq("pi/beta", pi / beta, 1.5)
vm = h / 2 * pi / beta * w; am = h / 2 * (pi / beta * w) ** 2
eq("cam v", sf(vm), 0.942); eq("cam a", sf(am), 88.8); Fs = 0.15 * (am - g); eq("cam F", sf(Fs), 11.9); eq("spring top", 8 + 0.5 * 20, 18); eq("cam factor", sf(18 / Fs, 2), 1.5)
am9 = h / 2 * (1.5 * W(900)) ** 2; eq("cam 900", sf(0.15 * (am9 - g)), 28.5)
# formula check for v_max, a_max from numerical differentiation of s
s = lambda t: h / 2 * (1 - cos(pi * w * t / beta)); tq = beta / w / 2
eq("vmax num", (s(tq + 1e-6) - s(tq - 1e-6)) / 2e-6, vm, 1e-5); eq("amax num", (s(1e-4) - 2 * s(0) + s(-1e-4)) / 1e-8, am, 1e-3)
# slider-crank
def x(r, l, a): return r * cos(a) + sqrt(l * l - (r * sin(a)) ** 2)
eq("stroke", x(45, 150, 0) - x(45, 150, pi), 90); eq("x90", sf(x(45, 150, pi / 2), 4), 143.1); eq("from tdc", sf(195 - x(45, 150, pi / 2)), 51.9)
w3 = W(3000); eq("w3000", sf(w3), 314); a = 0.045 * w3 ** 2 * (1 + 45 / 150); eq("a tdc", sf(a), 5770); eq("F piston", sf(0.40 * a / 1000), 2.31)
assert 0.40 * a / (0.40 * g) > 500
# exact second derivative at TDC agrees with r w^2 (1 + r/l)
d = 1e-4; num = -(x(0.045, 0.150, d) - 2 * x(0.045, 0.150, 0) + x(0.045, 0.150, -d)) / d ** 2 * w3 ** 2; eq("a num", num / a, 1.0, 1e-4)
# four-bar example
assert 40 + 120 <= 100 + 80
psi = lambda dd, gg=100, c=80: degrees(acos((gg * gg + c * c - dd * dd) / (2 * gg * c)))
eq("psi160", sf(psi(160), 4), 125.1); eq("psi80", sf(psi(80), 3), 51.3); eq("swing", sf(psi(160) - psi(80)), 73.8)
# toothbrush
eq("r est", sf(12 * sin(radians(20)), 2), 4.1); assert 4.1 + 32 <= 30 + 12 and 4.1 < min(12, 30, 32)
p1, p2 = psi(34.1, 32, 12), psi(25.9, 32, 12); eq("tb psi1", sf(p1, 4), 89.61); eq("tb psi2", sf(p2, 4), 49.66); eq("tb swing", sf(p1 - p2, 4), 39.96); eq("tb f", 4800 / 60, 80)
# bearing
L = (14.8 / 2.2) ** 3; eq("L10", sf(L), 304); eq("L10 h", sf(L * 1e6 / (1450 * 60), 2), 3500); eq("need rev", 10000 * 1450 * 60 / 1e6, 870); C = 2.2 * 870 ** (1 / 3); eq("C req", sf(C), 21.0)
# pneumatics
A = lambda D, d=0: pi * (D * D - d * d) / 4
eq("grip out", sf(0.6 * A(25)), 295); eq("grip ret", sf(0.6 * A(25, 10)), 247); eq("rod frac", 100 / 625, 0.16)
An = 500 / (0.8 * 0.5); eq("clamp A", An, 1250); eq("clamp D", sf(sqrt(4 * An / pi)), 39.9); eq("40", sf(0.8 * 0.5 * A(40)), 503); eq("50", sf(0.8 * 0.5 * A(50)), 785); eq("margin", sf((0.4 * A(40) - 500) / 500 * 100, 1), 0.5)
eq("A32", sf(A(32)), 804); eq("v32", sf(4.0e5 / A(32)), 497); eq("t32", sf(100 / (4.0e5 / A(32)), 2), 0.20)
# spot the error
eq("se G", 30 / 20 * 60 / 30, 3); eq("se n", 960 / 3, 320); eq("se wrong", sf(0.9 * 4 / 3, 2), 1.2); eq("se T", 0.9 * 3 * 4, 10.8); eq("se Pin", sf(4 * W(960)), 402); eq("se Pw", sf(1.2 * W(320), 2), 40); eq("se w", sf(W(960), 4), 100.5); eq("se wo", sf(W(320)), 33.5)
# practice
eq("p1", 0.9 * (150 / 30) * 50, 225)
MAr = 60 * g / 140; eq("p2 W", sf(60 * g), 589); eq("p2 MA", sf(MAr), 4.20); eq("p2 eta", sf(MAr / 8, 2), 0.53)
eq("p3 n", 1200 / 3, 400); eq("p3 T", 0.95 * 3 * 6, 17.1)
eq("p4 d", 2.5 * 18, 45); eq("p4 c", sf(pi * 45), 141); eq("p4 v", sf(pi * 45 * 0.5), 70.7)
eq("p5", (650 - 250) * 8, 3200); eq("p6", 500 * 72 / 96, 375)
eq("p7 out", sf(0.5 * A(50)), 982); eq("p7 ret", sf(0.5 * A(50, 20)), 825); assert 50 + 90 <= 80 + 70
# exam practice
VR = 2 * pi * 200 / 4; eq("e2 VR", sf(VR), 314); eq("e2 F", sf(0.35 * VR * 50 / 1000), 5.50)
eq("e3 G", 2800 / 100, 28); eq("e3 split", 56 / 14 * 98 / 14, 28); eq("e3 T", sf(0.9 * 28 * 1.2), 30.2)
v4 = pi * 0.12 * 1440 / 60; eq("e4 v", sf(v4), 9.05); th4 = pi - 2 * asin((360 - 120) / 1000); eq("e4 th", sf(th4, 4), 2.657); r4 = exp(0.35 * th4); eq("e4 r", sf(r4, 4), 2.534); eq("e4 T2", sf(700 / r4), 276); eq("e4 P", sf((700 - 700 / r4) * v4 / 1000), 3.83)
x5 = x(30, 100, pi / 3); eq("e5 sq", sf(sqrt(100 ** 2 - (30 * sin(pi / 3)) ** 2), 4), 96.57); eq("e5 x", sf(x5, 4), 111.6); eq("e5 d", sf(130 - x5), 18.4)
w5 = W(900); eq("e5 w", sf(w5), 94.2); a5 = 0.03 * w5 ** 2 * 1.3; eq("e5 a", sf(a5), 346); eq("e5 F", sf(0.25 * a5), 86.6)
eq("e6 Nr", 20 + 80, 100); eq("e6 ws", 15 * 120 / 20, 90); eq("e6 w", sf(W(15), 4), 1.571); Tr = 1.5e6 / W(15); eq("e6 T", sf(Tr / 1000), 955); eq("e6 Ts", sf(0.98 * Tr / 6 / 1000), 156); eq("e6 p", -(90 - 15) * 20 / 40, -37.5)
F7 = 0.5 * A(32); eq("e7 F", sf(F7), 402); eq("e7 pad", sf(0.9 * F7 * 150 / 60), 905); eq("e7 s", 50 * 60 / 150, 20); v7 = 2.0e5 / A(32); eq("e7 v", sf(v7), 249); eq("e7 t", sf(50 / v7, 2), 0.20)
# stretch
th8 = log(5000 / 60) / 0.25; eq("s1 th", sf(th8), 17.7); eq("s1 turns", sf(th8 / (2 * pi)), 2.82); eq("s1 3", sf(60 * exp(0.25 * 6 * pi) / 1000), 6.68)
eq("s2 a", (2000 * 108 - 1500 * 78) / 30, 3300); eq("s2 b", 2000 * 108 / 30, 7200); eq("s2 Tr", sf(100 * 78 / 108), 72.2)
# power balance check for s2
wc_, ws_, wr_ = 2000, 3300, 1500; eq("s2 power", 100 * wc_, 100 * 30 / 108 * ws_ + 100 * 78 / 108 * wr_, 1e-6)
# cam questions
T = 60 / 150; eq("cq turn", T, 0.40); eq("cq dwell", (60 + 30) / 360 * T, 0.10); eq("cq rise", 24 / (90 / 360 * T), 240); eq("cq fall", 24 / (180 / 360 * T), 120)
eq("cq2 deg", 120 * 360 / 60, 720); eq("cq2 t", sf(60 / 720, 2), 0.083); eq("cq2 w", sf(W(120), 4), 12.57); eq("cq2 beta", sf(5 * pi / 6, 4), 2.618); eq("cq2 v", sf(pi * 30 * W(120) / (2 * 5 * pi / 6)), 226)
# pump bearing
eq("pb L", (30 / 3.0) ** 3, 1000, 1e-9); eq("pb h", sf(1000e6 / (1440 * 60)), 11600)
print("ok")
