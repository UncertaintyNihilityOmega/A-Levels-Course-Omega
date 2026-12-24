# checks/eng.electronics.py: recomputes every number in the chapter
import os, sys, importlib.util
from math import isclose, sqrt, pi, sin, atan, degrees, radians

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")
E24 = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91]
def e24(v):
    return [b * 10 ** k for k in range(-1, 6) for b in E24 if isclose(b * 10 ** k, v)]
def up(r): return min(b * 10 ** k for k in range(-1, 6) for b in E24 if b * 10 ** k >= r - 1e-9)
def down(r): return max(b * 10 ** k for k in range(-1, 6) for b in E24 if b * 10 ** k <= r + 1e-9)

# warm-up
eq("w1", 9 / 450, 0.02); eq("w2", 9 * 5 / 15, 3); eq("w3", 12 * 0.25, 3)
# LED
R = (9 - 2) / 0.015; eq("led R", round(R), 467); eq("led e24", up(R), 470); eq("led I", sf(7 / 470 * 1000), 14.9)
eq("led P", sf((7 / 470) ** 2 * 470), 0.104); eq("led fresh", sf((9.6 - 2) / 470 * 1000), 16.2); eq("3 leds", (9 - 6) / 0.015, 200)
# photodiode
eq("pd I", 500 * 80e-9, 40e-6); eq("pd V", sf(40e-6 * 56e3), 2.24); eq("pd 10x", sf(400e-6 * 56e3, 2), 22)
# npn lamp
ib = 5 * 0.2 / 100; eq("lamp ib", ib, 0.01); eq("lamp Rb", (3.3 - 0.7) / ib, 260, 1e-9); eq("lamp e24", down(260), 240)
eq("lamp ib2", sf(2.6 / 240 * 1000), 10.8); eq("lamp P", sf(0.2 * 0.2 + 0.7 * 2.6 / 240, 2), 0.048)
# night light
ic = (9 - 2) / 330; eq("nl ic", sf(ic * 1000), 21.2); need = 5 * ic / 200; eq("nl need", sf(need * 1000, 2), 0.53)
eq("nl day", sf(9 * 0.5 / 10.5, 2), 0.43); i10 = (9 - 0.7) / 10000; eq("nl i10", i10, 0.83e-3); eq("nl ildr", sf(0.7 / 200000 * 1000, 1), 0.004)
assert i10 - 0.7 / 200000 > need
eq("nl start", sf(0.7 * 10 / 8.3, 2), 0.84); eq("nl sat", sf(0.7 / (i10 - need) / 1000, 2), 2.3)
# MOSFET fan
eq("fan npn ib", 5 * 0.75 / 50, 0.075); eq("fan id", 0.5 * (5 - 3), 1.0); eq("fan P", sf(0.75 ** 2 * 0.1, 2), 0.056)
eq("fan npn P", sf(0.3 * 0.75 + 1e-12, 2), 0.23); eq("fan 3v3", sf(0.5 * 0.3, 2), 0.15)
assert sf(0.3 * 0.75) / (0.75 ** 2 * 0.1) > 3.9
# heat
eq("heat P", 4 ** 2 * 0.25, 4); eq("no sink", 40 + 4 * 60, 280); eq("rsa", (125 - 40) / 4 - 2, 19.25)
eq("15", 40 + 4 * 17, 108); eq("25", 40 + 4 * 27, 148); eq("8", 40 + 4 * 10, 80)
# spike, relay
eq("spike", 0.2 * 0.04 / 1e-6, 8000); eq("energy", 0.5 * 0.2 * 0.04 ** 2, 1.6e-4)
eq("relay ic", 12 / 300, 0.04); eq("relay ib", 5 * 0.04 / 100, 0.002); eq("relay rb", 4.3 / 0.002, 2150); eq("relay e24", down(2150), 2000)
eq("relay ib2", 4.3 / 2000 * 1000, 2.15); eq("tau", sf(0.2 / 300 * 1000, 2), 0.67); eq("5tau", sf(5 * 0.2 / 300 * 1000, 2), 3.3)
# rectifier
v0 = sqrt(2) * 12; eq("v0", sf(v0), 17.0); eq("mean full", sf(2 * v0 / pi), 10.8); eq("mean half", sf(v0 / pi, 2), 5.4)
pk = v0 - 1.4; eq("pk", sf(pk), 15.6); vr = 0.5 / (100 * 2200e-6); eq("vr", sf(vr), 2.27); eq("vmin", sf(pk - vr), 13.3)
spec = importlib.util.spec_from_file_location("figs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "eng.electronics.figs.py"))
figs = importlib.util.module_from_spec(spec); spec.loader.exec_module(figs)
w = [v for t, r, v in figs.ripple_wave() if 0.005 <= t <= 0.032]
eq("sim hi", round(max(w), 1), 15.6); eq("sim lo", round(min(w), 1), 13.7); eq("sim ripple", round(max(w) - min(w), 1), 1.9)
eq("Cmin", 0.3 / (100 * 1.0), 3000e-6); vr = 0.3 / (100 * 3300e-6); eq("vr33", sf(vr, 2), 0.91); pk = sqrt(2) * 9 - 1.4
eq("pk9", sf(pk), 11.3); eq("low9", sf(pk - vr), 10.4)
# zener
eq("z rmax", (9 - 5.1) / 0.025, 156); eq("z e24", down(156), 150); eq("z ir", sf((9 - 5.1) / 150 * 1000, 2), 26); eq("z iz", sf((9 - 5.1) / 150 * 1000 - 20, 2), 6)
ir = (12 - 5.1) / 150; eq("z ir12", sf(ir * 1000, 2), 46); eq("z pz", sf(5.1 * ir, 2), 0.23); eq("z pr", sf(6.9 ** 2 / 150, 2), 0.32)
eq("load mW", round(5.1 * 20), 102); eq("in mW", round(12 * ir * 1000), 552)
par = 150 * 10 / 160; eq("par", sf(par, 2), 9.4); eq("dv", sf(par * 0.02, 2), 0.19); eq("pct", sf(par * 0.02 / 5.1 * 100, 2), 3.7)
eq("line", 10 / 160, 0.0625); eq("line dv", sf(3 * 10 / 160, 2), 0.19)
# series regulator
eq("vl", 5.6 - 0.7, 4.9); eq("s ib", 0.5 / 50, 0.01); eq("s r", sf((9 - 5.6) / 0.015), 227); eq("s e24", down(226.7), 220)
eq("s P", (12 - 4.9) * 0.5, 3.55); eq("alone R", round((9 - 4.9) / 0.505), 8); eq("alone P", sf((12 - 5.6) / 8 * 5.6, 2), 4.5)
# thyristor
eq("latch I", sf(8 / 180 * 1000, 2), 44); eq("rg", (9 - 0.8) / 0.002, 4100, 1e-6); eq("rg e24", down(4100), 3900); eq("ig", sf(8.2 / 3900 * 1000, 2), 2.1)
# phase
def frac(a): return 1 - a / pi + sin(2 * a) / (2 * pi)
eq("half", frac(pi / 2), 0.5)
xc = 1 / (2 * pi * 50 * 1e-6); eq("xc", round(xc), 3183); phi = atan(3300 / xc); eq("phi", round(degrees(phi)), 46)
eq("delay", sf(degrees(phi) / 360 * 20, 2), 2.6); eq("rad", sf(phi), 0.803); eq("ratio", sf(phi / pi), 0.256); eq("frac46", sf(frac(phi), 2), 0.90)
# follower
eq("direct", sf(5 * 100 / 10100, 2), 0.050); i = 4.3 / (10000 + 201 * 100); eq("fib", sf(i * 1000), 0.143); eq("fvo", sf(201 * i * 100), 2.87)
# push-pull
eq("pmax", sf(18 ** 2 / 64), 5.06); p = 8.3 ** 2 / 16; eq("p drop", sf(p), 4.31); ip = 8.3 / 8; eq("ip", sf(ip), 1.04)
ps = 2 * 9 * ip / pi; eq("psup", sf(ps), 5.94); eq("eff", round(100 * p / ps), 72); eq("maxeff", round(100 * pi / 4), 79); eq("heat", sf(ps - p, 2), 1.6)
# practice
eq("p1 R", (5 - 1.8) / 0.01, 320); eq("p1 e", up(320), 330); eq("p1 I", sf(3.2 / 330 * 1000, 2), 9.7)
eq("p2a", 400 * 50e-9 * 1e5, 2.0); eq("p2b", 1000 * 50e-9 * 1e5, 5.0)
eq("p3 ib", 5 * 150 / 120, 6.25); eq("p3 R", round(4.3 / 0.00625), 688); eq("p3 e", down(688), 680)
eq("p4", 0.8 * 6, 4.8); eq("p4 P", 4 * 0.15, 0.6)
eq("p5 I", sf(24 / 720 * 1000, 2), 33); eq("p5 E", sf(0.5 * 0.5 * (24 / 720) ** 2 * 1000, 2), 0.28); eq("p5 t", sf(0.5 / 720 * 1000, 2), 0.69)
pk = sqrt(2) * 9 - 0.7; eq("p6 pk", sf(pk), 12.0); vr = 0.2 / (50 * 4700e-6); eq("p6 vr", sf(vr, 2), 0.85); eq("p6 lo", sf(pk - vr), 11.2)
eq("p7 ir", sf(8.8 / 220 * 1000, 2), 40); eq("p7 il", sf(6.2 / 470 * 1000), 13.2); iz = 8.8 / 220 - 6.2 / 470; eq("p7 iz", sf(iz * 1000), 26.8); eq("p7 pz", sf(6.2 * iz, 2), 0.17)
eq("p8", 24 ** 2 / 32, 18)
# exam practice
eq("e2 R", (12 - 4.2) / 0.02, 390); eq("e2 P", sf(7.8 * 0.02, 2), 0.16)
eq("e4 ic", 9 / 24, 0.375); eq("e4 ib", 5 * 375 / 150, 12.5); eq("e4 R", sf(2.6 / 0.0125), 208); eq("e4 e", down(208), 200); eq("e4 P", sf(0.25 * 0.375, 2), 0.094)
pk = sqrt(2) * 15 - 1.4; vr = 0.4 / (100 * 3300e-6); eq("e5 pk", sf(pk), 19.8); eq("e5 vr", sf(vr), 1.21); eq("e5 lo", sf(pk - vr), 18.6)
eq("e6 R", sf((8 - 3.3) / 0.02), 235); eq("e6 e", down(235), 220); iz = (10 - 3.3) / 220; eq("e6 i", sf(iz * 1000), 30.5); eq("e6 P", sf(3.3 * iz, 2), 0.10)
eq("e7 vl", 9.1 - 0.7, 8.4); eq("e7 ib", 800 / 40, 20); eq("e7 R", sf((14 - 9.1) / 0.025), 196); eq("e7 e", down(196), 180); P = (14 - 8.4) * 0.8; eq("e7 P", P, 4.48); eq("e7 rsa", sf((150 - 35) / P - 4), 21.7)
eq("e8 a", sf(30 ** 2 / 64), 14.1); p = 14.3 ** 2 / 16; eq("e8 b", sf(p), 12.8); ip = 14.3 / 8; eq("e8 ip", sf(ip), 1.79); ps = 30 * ip / pi; eq("e8 ps", sf(ps), 17.1); eq("e8 eff", round(100 * p / ps), 75)
# stretch
pk = sqrt(2) * 9 - 1.4; eq("s1 pk", sf(pk, 4), 11.33); eq("s1 ripple", sf(pk - 9), 2.33); eq("s1 C", round(0.15 / (100 * (pk - 9)) * 1e6), 644)
pk = 0.94 * sqrt(2) * 9 - 1.4; eq("s1 pkl", sf(pk, 4), 10.56); eq("s1 rl", sf(pk - 9), 1.56); eq("s1 Cl", round(0.15 / (100 * (pk - 9)) * 1e6), 959)
eq("a110", sf(frac(radians(110))), 0.287); eq("a115", sf(frac(radians(115))), 0.239); eq("a114", sf(frac(radians(114))), 0.248)
# added in review: zener worst case, follower practice, shed alarm
eq("rz i", sf(6.4 / 220 * 1000, 2), 29); eq("rz P", sf(5.6 * 6.4 / 220, 2), 0.16)
ib = 5.3 / (4700 + 151 * 220); eq("pf d", sf(6 * 220 / 4920, 2), 0.27); eq("pf ib", sf(ib * 1000), 0.140); eq("pf v", sf(151 * ib * 220, 2), 4.6)
eq("sh i", sf(11 / 240 * 1000, 2), 46); eq("sh R", 11.2 / 0.005, 2240, 1e-6); eq("sh e", down(2240), 2200); eq("sh g", sf(11.2 / 2.2, 2), 5.1)
# quiz
eq("quiz ib", 5 * 0.2 / 50, 0.02)
print("ok")
# reader fix: night light, LDR current left at saturation
eq("nl left", sf(0.83 - 0.53, 2), 0.30); eq("nl R", sf(0.7 / 0.30, 2), 2.3)
print("ok")

# specification audit: pinch-off, commutation, diac phase control, feedback push-pull
from math import pi, sqrt, sin, cos, atan, asin, acos, tan, log, degrees, radians
# curves figure: gM = 0.5 S, level currents and pinch voltages
for vgs, i, vp in ((4, 0.5, 1), (5, 1.0, 2), (6, 1.5, 3)): eq("iv level", 0.5 * (vgs - 3), i); eq("iv pinch", vgs - 3, vp)
# worked example, 0.40 S, 0.25 ohm, 12 V
lim = 0.40 * 3.0; eq("pi lim", lim, 1.2)
ia = 12 / 20.25; assert ia < lim; eq("pi ia", sf(ia), 0.593); eq("pi va", sf(ia * 0.25, 2), 0.15); eq("pi pa", sf(ia ** 2 * 0.25, 2), 0.088)
ib = 12 / 6.25; assert ib > lim; eq("pi ib", sf(ib), 1.92); eq("pi vb", 12 - lim * 6.0, 4.8); eq("pi pb", sf(4.8 * lim, 2), 5.8); assert 12 - lim * 6 >= 3
eq("pi lim10", 0.40 * 7, 2.8); assert ib < 2.8; eq("pi vc", sf(ib * 0.25, 2), 0.48); eq("pi pc", sf(ib ** 2 * 0.25, 2), 0.92); assert 5.76 / (ib ** 2 * 0.25) > 6
# practice MOSFET, 0.60 S, 5.5 V, 9 V, 3 ohm
eq("p vp", 5.5 - 3, 2.5); eq("p lim", 0.60 * 2.5, 1.5); eq("p heater", 9 / 3, 3.0); eq("p vds", 9 - 1.5 * 3, 4.5); eq("p pw", 4.5 * 1.5, 6.75); eq("p vgs", 3 + 3.0 / 0.60, 8.0)
# commutation
eq("com c", sf(20e-6 / (log(2) * 24) * 1e6, 2), 1.2); eq("com t", sf(log(2) * 24 * 4.7e-6 * 1e6, 2), 78); assert 3.5 < 78 / 20 < 4.5
eq("com rc", sf(5 * 1000 * 4.7e-6 * 1000, 2), 24)
for t in (0.0, log(2)): pass
eq("com zero", 1 - 2 * __import__("math").exp(-log(2)), 0.0)
eq("com p c", sf(50e-6 / (log(2) * 15) * 1e6, 2), 4.8); eq("com p v", 24 - (-24), 48); eq("com p i", sf(48 / 15, 2), 3.2)
# diac dimmer
def dimmer(R, C, vrms=48, vbo=30, f=50):
    xc = 1 / (2 * pi * f * C); ph = atan(R / xc); vc = vrms * sqrt(2) * cos(ph); return xc, ph, vc, ph + asin(vbo / vc)
xc, ph, vc, al = dimmer(3300, 1.0e-6)
eq("d ph", round(degrees(ph), 1), 46.0); eq("d v0", sf(48 * sqrt(2)), 67.9); eq("d cos", sf(cos(ph)), 0.694); eq("d vc", sf(vc), 47.1)
eq("d extra", round(degrees(asin(30 / vc)), 1), 39.5); eq("d al", round(degrees(al), 1), 85.6); eq("d t", sf(degrees(al) / 360 * 20, 2), 4.8)
P = 1 - al / pi + sin(2 * al) / (2 * pi); eq("d P", sf(P, 2), 0.55); assert round(degrees(2 * al)) == 171
assert degrees(al - ph) > 0.8 * degrees(ph)
for k in range(3): assert abs(abs(vc * sin(al + k * pi - ph)) - 30) < 1e-9   # figure's firing points
xc, ph, vc, al = dimmer(8200, 0.47e-6)
eq("dp xc", sf(xc), 6770); eq("dp ph", round(degrees(ph), 1), 50.4); eq("dp vc", sf(vc), 43.2); eq("dp al", round(degrees(al), 1), 94.4); eq("dp t", sf(degrees(al) / 360 * 20, 2), 5.2)
pm = acos(30 / (48 * sqrt(2))); eq("dp pm", round(degrees(pm), 1), 63.8); eq("dp Rm", sf(xc * tan(pm) / 1000), 13.7)
# feedback push-pull
t = 1.4 / 0.50e6; eq("fb t", sf(t * 1e6, 2), 2.8); eq("fb 1k", sf(2 * pi * 1000 * 3 * t, 2), 0.053); eq("fb 20k", sf(2 * pi * 20000 * 3 * t, 2), 1.1)
eq("fb p jump", 3 - (-3), 6); eq("fb p t", sf(6 / 13, 2), 0.46)
print("ok")
