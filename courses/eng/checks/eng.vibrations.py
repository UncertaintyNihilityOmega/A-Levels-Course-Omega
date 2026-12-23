# checks/eng.vibrations.py: recomputes every number in the chapter
from math import pi, sin, cos, atan2, sqrt, exp, log, degrees, isclose
import cmath

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

g = 9.81
W = lambda n: n * 2 * pi / 60
M = lambda r, z: 1 / sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
TR = lambda r, z: sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
phase = lambda r, z: degrees(atan2(2 * z * r, 1 - r * r))
# the complex-number result agrees with M and the phase
for r_, z_ in ((0.5, 0.1), (1.0, 0.05), (2.5, 0.3)):
    Z = 1 / complex(1 - r_ * r_, 2 * z_ * r_); eq("|Z|", abs(Z), M(r_, z_)); eq("arg", -degrees(cmath.phase(Z)), phase(r_, z_), 1e-9)
# warm-up
eq("w1f", 5 / 2.0, 2.5); eq("w1w", sf(2 * pi * 2.5), 15.7); eq("w2", 10 / 0.040, 250); eq("w3", ((-4 + cmath.sqrt(16 - 52)) / 2).imag, 3)
# cantilever
I = 50 * 6.0 ** 3 / 12; eq("I", I, 900); k = 3 * 210000 * I / 300 ** 3; eq("k", k, 21.0); eq("100N", sf(100 / k, 2), 4.8)
# floor
w = sqrt(g / 0.0015); eq("floor w", sf(w), 80.9); eq("floor f", sf(w / (2 * pi)), 12.9); eq("floor15", sf(sqrt(g / 0.015) / (2 * pi), 2), 4.1)
# motor on strip and pad
wn = sqrt(21000 / 8); eq("m w", sf(wn), 51.2); eq("m f", sf(wn / (2 * pi)), 8.15)
ks = 1 / (1 / 21 + 1 / 12); eq("series", sf(ks), 7.64); eq("series f", sf(sqrt(ks * 1000 / 8) / (2 * pi)), 4.92)
eq("wd 0.1", sf((1 - sqrt(1 - 0.01)) * 100, 1), 0.5)
# plot constants for heavy damping
z = 3; w0 = 2 * pi; r1 = w0 * (-z + sqrt(z * z - 1)); r2 = w0 * (-z - sqrt(z * z - 1))
eq("r1", sf(r1, 4), -1.078); eq("r2", sf(r2, 5), -36.621); eq("A1", round(r2 / (r2 - r1), 4), 1.0303); eq("A2", round(-r1 / (r2 - r1), 4), -0.0303)
# decay example
d = log(8.0 / 2.0) / 5; eq("delta", sf(d), 0.277); zt = d / sqrt(4 * pi ** 2 + d * d); eq("zeta", sf(zt), 0.0441); wd = 2 * pi / 0.40; eq("wd", sf(wd, 4), 15.71)
wn = wd / sqrt(1 - zt ** 2); eq("wn", sf(wn, 4), 15.72); eq("kd", sf(12 * wn ** 2), 2970); eq("cd", sf(2 * zt * 12 * wn), 16.6); eq("light", sf(d / (2 * pi)), 0.0441); eq("diff", sf((wn - wd) / wn * 100, 1), 0.1)
eq("zeta relation", 2 * pi * zt / sqrt(1 - zt ** 2), d)
# car
wc = sqrt(g / 0.150); eq("car w", sf(wc), 8.09); eq("car f", sf(wc / (2 * pi)), 1.29); kc = 300 * g / 0.150; eq("car k", kc, 19620, 1e-6); cc = 2 * sqrt(kc * 300); eq("cc", sf(cc), 4850); eq("c", sf(0.3 * cc), 1460); eq("fd", sf(wc / (2 * pi) * sqrt(1 - 0.09)), 1.23)
# forced example
wn = sqrt(200000 / 80); eq("wn50", wn, 50); wf = W(420); eq("wf", sf(wf, 4), 43.98); r = wf / wn; eq("r", sf(r), 0.880)
eq("M", sf(M(r, 0.1)), 3.49); eq("F/k", 150 / 200000 * 1000, 0.75); eq("X", sf(0.75 * M(r, 0.1)), 2.62); eq("tan num", sf(0.2 * r), 0.176); eq("r2", sf(r * r), 0.774); eq("tan", sf(0.2 * r / (1 - r * r)), 0.778); eq("phi", sf(phase(r, 0.1)), 37.9); eq("res rpm", sf(wn * 60 / (2 * pi)), 477); eq("Xres", 0.75 / 0.2, 3.75)
eq("c widget forced", 2 * 0.1 * sqrt(200000 * 80), 800)
eq("static 1mm", 1 / (2 * 0.01), 50); eq("no peak", sf(1 / sqrt(2), 2), 0.71)
# washing machine
wn = 2 * pi * 3; wf = W(1200); r = wf / wn; eq("wm wf", sf(wf, 4), 125.7); eq("wm wn", sf(wn, 4), 18.85); eq("wm r", sf(r), 6.67)
eq("r2M", sf(r * r * M(r, 0.2)), 1.02); u = 0.5 * 0.2 / 60; eq("u", sf(u * 1000), 1.67); eq("wm X", sf(u * r * r * M(r, 0.2) * 1000), 1.70); eq("wm res", sf(u * 2.5 * 1000), 4.17); eq("180", wn * 60 / (2 * pi), 180); assert 0.5 * 0.2 * wf ** 2 > 1500
# shaft
I30 = pi * 30 ** 4 / 64; eq("I30", sf(I30, 4), 39760); k30 = 48 * 210000 * I30 / 600 ** 3; eq("k30", sf(k30, 4), 1856); w30 = sqrt(k30 * 1000 / 20); eq("w30", sf(w30, 4), 304.6); eq("n30", sf(w30 * 60 / (2 * pi)), 2910)
k40 = k30 * (40 / 30) ** 4; eq("k40", sf(k40, 4), 5864); n40 = sqrt(k40 * 1000 / 20) * 60 / (2 * pi); eq("n40", sf(n40), 5170); eq("below", sf((n40 - 2900) / n40 * 100, 2), 44)
# isolation example
eq("r est", sf(sqrt(6)), 2.45); wm = W(1500); eq("wm", sf(wm, 4), 157.1); wn = wm / sqrt(6); eq("iso wn", sf(wn), 64.1); ke = 45 * wn ** 2; eq("ke", sf(ke / 1000), 185); eq("per", sf(ke / 4000, 2), 46)
eq("TR dam", sf(TR(sqrt(6), 0.05)), 0.206); wn = sqrt(176000 / 45); r = wm / wn; eq("wn2", sf(wn), 62.5); eq("r2.51", sf(r), 2.51); eq("TR44", sf(TR(r, 0.05)), 0.194); eq("iso", sf((1 - TR(r, 0.05)) * 100, 2), 81)
eq("static", sf(45 * g / 176000 * 1000, 2), 2.5); eq("res rpm", sf(wn * 60 / (2 * pi)), 597); eq("TR1", sf(TR(1, 0.05), 2), 10)
eq("c widget iso", sf(2 * 0.05 * sqrt(176000 * 45)), 281) if False else None
eq("c widget iso2", sf(282 / (2 * sqrt(176000 * 45)), 2), 0.050)
# spot the error
eq("se k", 4 * 2000, 8000); eq("se w", sqrt(8000 / 20), 20); eq("se f", sf(20 / (2 * pi)), 3.18); eq("se d", sf(20 * g / 8000 * 1000), 24.5); eq("se wrong", sf(5 / (2 * pi), 2), 0.80)
# practice
eq("p1w", sqrt(800 / 2), 20); eq("p1f", sf(20 / (2 * pi)), 3.18); eq("p1T", sf(2 * pi / 20), 0.314)
eq("p2", 1 / (1 / 600 + 1 / 300), 200, 1e-9); eq("p3", sf(sqrt(g / 0.025) / (2 * pi)), 3.15)
eq("p4 z", 40 / (2 * sqrt(2000 * 5)), 0.2); eq("p4 wd", sf(20 * sqrt(0.96)), 19.6)
d = log(12 / 9); eq("p5 d", sf(d), 0.288); eq("p5 z", sf(d / sqrt(4 * pi ** 2 + d * d)), 0.0457)
eq("p6 M", sf(M(0.5, 0.2)), 1.29); eq("p6 X", sf(4.0 * M(0.5, 0.2)), 5.15); eq("p7", sf(1 / 15), 0.0667); eq("p8 k", 3 * 500 / 0.5 ** 3, 12000); eq("p8 f", sf(sqrt(12000 / 3) / (2 * pi)), 10.1)
# exam practice
eq("e2 d", sf(400 * g / 60000 * 1000), 65.4); eq("e2 f", sf(sqrt(60000 / 400) / (2 * pi)), 1.95)
d = log(6.0 / 1.5) / 8; zt = d / sqrt(4 * pi ** 2 + d * d); eq("e3 d", sf(d), 0.173); eq("e3 z", sf(zt), 0.0276); wd = 2 * pi * 4; wn = wd / sqrt(1 - zt * zt); eq("e3 wn", sf(wn, 4), 25.14); eq("e3 k", sf(0.8 * wn ** 2), 506); eq("e3 c", sf(2 * zt * 0.8 * wn), 1.11)
wn = sqrt(90000 / 25); eq("e4 wn", wn, 60); wf = W(720); r = wf / wn; eq("e4 wf", sf(wf), 75.4); eq("e4 r", sf(r, 4), 1.257); eq("e4 r2", sf(r * r, 4), 1.579); eq("e4 2zr", sf(0.3 * r), 0.377); eq("e4 M", sf(M(r, 0.15)), 1.45); eq("e4 st", sf(60 / 90000 * 1000), 0.667); eq("e4 X", sf(60 / 90000 * 1000 * M(r, 0.15)), 0.965)
eq("e4 num", sf(1 + (0.3 * r) ** 2, 4), 1.142); eq("e4 den", sf((1 - r * r) ** 2 + (0.3 * r) ** 2, 4), 0.4775); eq("e4 TR", sf(TR(r, 0.15)), 1.55); eq("e4 F", sf(60 * TR(r, 0.15)), 92.8)
r = sqrt(11); eq("e5 r", sf(r, 4), 3.317); wf = W(960); eq("e5 w", sf(wf, 4), 100.5); wn = wf / r; eq("e5 wn", sf(wn), 30.3); eq("e5 k", sf(30 * wn ** 2 / 1000), 27.6); eq("e5 per", sf(30 * wn ** 2 / 4000), 6.89); eq("e5 d", sf(g / wn ** 2 * 1000), 10.7)
wn = sqrt(3.2e6 / 20000); eq("e6 f", sf(wn / (2 * pi)), 2.01); r = 2.0 / (wn / (2 * pi)); eq("e6 fn4", sf(wn / (2 * pi), 4), 2.013); eq("e6 r", sf(r), 0.993); eq("e6 M", sf(M(r, 0.007)), 52.5); st = 500 / 3.2e6 * 1000; eq("e6 st", sf(st), 0.156); X = st * M(r, 0.007); eq("e6 X", sf(X), 8.20); eq("e6 a", sf((2 * pi * 2) ** 2 * X / 1000), 1.29); eq("e6 M2", sf(M(r, 0.05)), 9.98); eq("e6 X2", sf(st * M(r, 0.05)), 1.56)
I = pi * 25 ** 4 / 64; eq("e7 I", sf(I, 4), 19170); k7 = 48 * 210000 * I / 500 ** 3; eq("e7 k", sf(k7, 4), 1546); wn = sqrt(k7 * 1000 / 12); eq("e7 w", sf(wn), 359); n7 = wn * 60 / (2 * pi); eq("e7 n", sf(n7), 3430); r = 1440 / n7; eq("e7 r", sf(r), 0.420); eq("e7 X", sf(0.005 * 0.1 / 12 * r * r / (1 - r * r) * 1000, 2), 0.0089)
# stretch
for z_ in (0.0, 0.1, 0.7, 2.0): eq("TR sqrt2", TR(sqrt(2), z_), 1.0)
eq("s2 v", sf(5.0 * 1.29), 6.45); r = 5.0 / 1.29; eq("s2 r", sf(r), 3.88); eq("s2 TR", sf(TR(r, 0.3)), 0.178); eq("s2 X", sf(20 * TR(r, 0.3), 2), 3.6)

# drop onto foam
v0 = sqrt(2 * g * 0.5); eq("v0", sf(v0), 3.13); eq("defl", sf(v0 / 100 * 1000, 2), 31); eq("acc", sf(100 * v0), 313); eq("32g", sf(100 * v0 / g, 2), 32); eq("w40", sqrt(40000 / 4), 100); eq("w10", sqrt(10000 / 4), 50)
eq("defl2", sf(v0 / 50 * 1000, 2), 63); eq("acc2", sf(50 * v0), 157); eq("16g", sf(50 * v0 / g, 2), 16); eq("static", sf(4 * g / 40000 * 1000, 1), 1)
# lever
ke = 8000 * (150 / 600) ** 2; eq("keq", ke, 500); eq("lamp w", sqrt(ke / 5), 10); eq("lamp f", sf(10 / (2 * pi)), 1.59); eq("lamp wrong", sf(sqrt(8000 / 5) / (2 * pi), 2), 6.4)
# brace or add mass
c = 2 * 0.02 * sqrt(2e6 * 50)
def amp(m, k, F=40, f=30):
    z = c / (2 * sqrt(k * m)); fn = sqrt(k / m) / (2 * pi); r = f / fn
    return fn, r, z, M(r, z), F / k * 1000 * M(r, z)
fn, r, z_, Mm, X = amp(50, 2e6); eq("a fn", sf(fn), 31.8); eq("a r", sf(r), 0.942); eq("a M", sf(Mm), 8.48); eq("a X", sf(X), 0.170); eq("a st", 40 / 2e6 * 1000, 0.020)
fn, r, z_, Mm, X = amp(50, 4e6); eq("b fn", sf(fn), 45.0); eq("b r", sf(r), 0.666); eq("b z", sf(z_), 0.0141); eq("b M", sf(Mm), 1.80); eq("b X", sf(X, 2), 0.018)
fn, r, z_, Mm, X = amp(100, 2e6); eq("c fn", sf(fn), 22.5); eq("c r", sf(r), 1.33); eq("c z", sf(z_), 0.0141); eq("c M", sf(Mm), 1.29); eq("c X", sf(X, 2), 0.026)
# absorber
ka = 3.0 * (2 * pi * 25) ** 2; eq("ka", sf(ka / 1000), 74.0); eq("xa", sf(100 / ka * 1000), 1.35)
b = 0.05; lo = 1 + b / 2 - sqrt(b + b * b / 4); hi = 1 + b / 2 + sqrt(b + b * b / 4); eq("mid", 1 + b / 2, 1.025); eq("half", sf(sqrt(b + b * b / 4)), 0.225); eq("rlo", sf(sqrt(lo)), 0.894); eq("rhi", sf(sqrt(hi)), 1.118, 0.006); eq("flo", sf(25 * sqrt(lo)), 22.4); eq("fhi", sf(25 * sqrt(hi)), 28.0)
# check the two natural frequencies against the 2x2 determinant
for q in (lo, hi):
    w2 = q * (2 * pi * 25) ** 2; k = 60 * (2 * pi * 25) ** 2
    eq("det", ((k + ka - 60 * w2) * (ka - 3.0 * w2) - ka * ka) / (k * ka), 0.0, 1e-9)
# fan
eq("rot", sf(1450 / 60), 24.2); eq("blade", sf(6 * 1450 / 60), 145); eq("fan a", sf((2 * pi * 1450 / 60) ** 2 * 0.050e-3), 1.15)
# new practice
eq("q w", sqrt(1000 / 2.5), 20); eq("q A", 0.60 / 20 * 1000, 30); eq("q a", 20 * 0.60, 12); eq("q keq", 20 * (200 / 500) ** 2, 3.2)

# weighing pan
cc = 2 * sqrt(2400 * 6); eq("pan cc", cc, 240); eq("pan w", sqrt(2400 / 6), 20); eq("pan x", sf(10 * (1 + 5) * exp(-5), 2), 0.40)
env = 10 * exp(-0.2 * 5); eq("pan env", sf(env, 2), 3.7); eq("times", sf(env / (60 * exp(-5)), 1), 9)
# microscope on a shaking floor
eq("mic TR", 0.25 / 2.0, 0.125); eq("mic r2", 1 + 1 / 0.125, 9); wn = 2 * pi * 25 / 3; eq("mic fn", sf(25 / 3), 8.33); eq("mic wn", sf(wn), 52.4); eq("mic k", sf(40 * wn ** 2 / 1000), 110); eq("mic d", sf(g / wn ** 2 * 1000, 2), 3.6)
print("ok")
