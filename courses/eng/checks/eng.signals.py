# checks/eng.signals.py: recomputes every number in the chapter
from math import pi, sqrt, log10, asin, degrees, isclose, floor, cos

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

c = 3.00e8
# warm-up
eq("w1", c / 100e6, 3.0); eq("w2", int("1011", 2), 11); eq("w3", 20 * log10(100), 40)
# square wave
for k, a in ((1, 1.27), (3, 0.42), (5, 0.25), (7, 0.18)): eq("harm", sf(4 / pi / k, 2 if k > 1 else 3), a)
A = 4 * 5 / pi; eq("sq1", sf(A), 6.37); eq("sq3", sf(A / 3), 2.12); eq("sq5", sf(A / 5), 1.27)
# sampling
eq("tel", 2 * 3.4, 6.8); eq("nyq8", 8 / 2 - 3.4, 0.6); eq("alias music", 44.1 - 25, 19.1); eq("nyq cd", 44.1 / 2, 22.05)
fb = 1 / (2 * pi * 39000 * 100e-9); eq("hum alias", 80 - 50, 30); eq("fb", sf(fb), 40.8); eq("gain50", sf(1 / sqrt(1 + (50 / fb) ** 2), 2), 0.63)
# aliasing samples in the figure
for n in range(11): eq("alias pair", cos(2 * pi * 7 * n / 10), cos(2 * pi * 3 * n / 10), 1e-9)
# quantisation
q = 5 / 1024; eq("res10", sf(q * 1000), 4.88); eq("steps", sf(3.3 / q, 4), 675.8); code = floor(3.3 / q); eq("code", code, 675); eq("bin", int(format(code, "b")), 1010100011); eq("val", round(code * q * 1000), 3296)
assert 2 ** 9 < 1000 <= 2 ** 10; eq("res T", sf(100 / 1024, 2), 0.098); eq("res V", sf(3.3 / 1024 * 1000), 3.22); eq("res12", sf(100 / 4096, 2), 0.024)
for n, v in ((8, 49.9), (16, 98.1)): eq("snr", sf(20 * log10(2 ** n * sqrt(1.5))), v)
eq("snr formula", round(20 * log10(2), 2), 6.02); eq("1.76", round(10 * log10(1.5), 2), 1.76)
# data rate
r = 44100 * 16 * 2; eq("cd rate", r, 1411200); eq("cd M", sf(r / 1e6), 1.41); eq("bits", sf(r * 180), 2.54e8, 1); eq("MB", sf(r * 180 / 8 / 1e6), 31.8)
# DAC
v = 5 * 5.1 * (1 / 10 + 1 / 40 + 1 / 80); eq("dac", sf(v), 3.51); step = 5 * 5.1 / 80; eq("step", sf(step), 0.319); eq("fs", sf(15 * step), 4.78); eq("chk", sf(11 * step), 3.51); eq("msb", 128 * 0.01, 1.28)
# flash and ramp
assert sum(1 for t in range(1, 8) if 5.3 > t) == 5; eq("101", int("101", 2), 5); eq("c8", 2 ** 8 - 1, 255); eq("c12", 2 ** 12 - 1, 4095)
k = next(k for k in range(256) if 20 * k > 3210); eq("ramp k", k, 161); eq("ramp V", k * 0.02, 3.22); eq("ramp rate", round(1 / 255e-6, -1), 3920); eq("ramp f", sf(1 / 255e-6 / 2 / 1000), 1.96)
eq("ramp12", sf(4096e-6 * 1000, 2), 4.1); eq("ramp6", sf(2 ** 6 / 50e-9 / 1e9, 2), 1.3); eq("flash6", 2 ** 6 - 1, 63)
# communication
eq("chan", 200 / 12.5, 16); eq("rate", 2 * 12.5, 25); eq("total", 16 * 25, 400)
loss = 12 * 0.35 + 2 * 0.5 + 4 * 0.1; eq("loss", loss, 5.6); eq("noamp", sf(10 ** (-loss / 10), 2), 0.28); lv = 10 * log10(0.4); eq("lv", sf(lv), -3.98); eq("need", sf(lv + 3, 2), -0.98); eq("gain", sf(lv + 3 + loss, 2), 4.6)
rx = 6 - loss; eq("rx", sf(rx, 2), 0.4, 1e-9); eq("rxmW", sf(10 ** (rx / 10)), 1.10); eq("margin", sf(rx - lv, 2), 4.4); eq("margin3", sf(3 - loss - lv, 2), 1.4)
eq("snr1", sf(20 * log10(1.2 / 0.003)), 52.0); eq("snr2", sf(20 * log10(0.12 / 0.003)), 32.0)
# AM / FM
eq("m", (6 - 2) / (6 + 2) * 100, 50); eq("lsb", 810 - 4.5, 805.5); eq("usb", 810 + 4.5, 814.5); eq("side", 0.5 * 4 / 2, 1.0); eq("bw", 2 * 4.5, 9.0)
eq("beta", 75 / 15, 5); eq("fm15", 2 * (75 + 15), 180); eq("fm1", 2 * (75 + 1), 152); eq("20x", round(180 / 9), 20)
# FDM TDM PCM
eq("fdm", 8 * 4 + 7 * 1, 39); br = 30 * 8000 * 8; eq("tdm", br, 1.92e6, 1e-6); eq("frame", 1e6 / 8000, 125); eq("slot", sf(125 / 30), 4.17); eq("bit", sf(125 / 240), 0.521); eq("e1", 32 * 8000 * 8, 2048000)
eq("pcm", 8000 * 8, 64000); eq("tbit", sf(1e6 / 64000), 15.6); eq("mem", 64000 * 300 / 8 / 1e6, 2.4)
# fibre
eq("att", 0.2 * 80, 16); eq("frac", sf(10 ** -1.6, 2), 0.025)
n1, n2 = 1.48, 1.465; eq("thc", sf(degrees(asin(n2 / n1))), 81.8); dt = 1000 * n1 / c * (n1 / n2 - 1); eq("dt", sf(dt * 1e9), 50.5); eq("rate20", sf(1 / dt / 1e6, 2), 20)
# wireless
eq("lam", c / 2.4e9, 0.125); eq("quarter", round(0.125 / 4 * 1000), 31); eq("nfc", sf(c / 13.56e6, 2), 22)
# spot the error
eq("err", sf(10 * log10(500), 2), 27); eq("ok", sf(20 * log10(2.5 / 0.005)), 54.0); eq("pow", 500 ** 2, 250000); eq("pow dB", sf(10 * log10(250000), 2), 54)
# practice
eq("p1", 2 * 1.8, 3.6); eq("p2", 20 - 13, 7); eq("p3", sf(5 / 4096 * 1000), 1.22); eq("p5", 4 * 500 * 12, 24000); eq("p6", sf(10 * log10(250)), 24.0)
eq("p7", sf((8 - 3) / (8 + 3) * 100), 45.5); eq("p8", sf(5 / 3), 1.67); eq("p8b", 2 * (5 + 3), 16); eq("p9", 1000 / 25, 40); eq("p10", 10 ** -(0.25 * 40 / 10), 0.1)
# exam
eq("x2", 10 - 6, 4); eq("x3res", 2.56 / 256, 0.01); eq("x3code", floor(1.234 / 0.01), 123); eq("x3bin", int(format(123, "08b")), 1111011); eq("x3rate", 22000 * 8, 176000)
v = 3.3 * 8.2 * (1 / 10 + 1 / 20 + 1 / 80); eq("x4", sf(v), 4.40); s = 3.3 * 8.2 / 80; eq("x4step", sf(s), 0.338); eq("x4fs", sf(15 * s), 5.07)
L = 25 * 0.3 + 2 * 0.4; eq("x5L", L, 8.3); P = 10 * 10 ** (-L / 10); eq("x5P", sf(P), 1.48); eq("x5snr", sf(10 * log10(P / 0.0005)), 34.7)
eq("x6bits", 24 * 8 + 1, 193); eq("x6rate", 193 * 8000, 1544000); eq("x6bw", 1.544 / 2, 0.772); eq("x6t", sf(1e6 / 1544000), 0.648)
eq("x7m", (9 - 1) / (9 + 1) * 100, 80); eq("x7n", (280 - 150) / (2 * 5), 13)
assert 660 <= 1024 and 660 > 512; eq("x8steps", 3.3 / 0.005, 660, 1e-9); eq("x8R", sf(1 / (2 * pi * 450 * 100e-9) / 1000), 3.54); eq("x8fb", round(1 / (2 * pi * 3600 * 100e-9)), 442); eq("x8t", 8e6 / 1e4, 800)
# stretch
dt = 1000 * 1.465 / c * (1.465 / 1.46 - 1); eq("s1", sf(dt * 1e9), 16.7); eq("s1L", sf(10e-9 / dt, 2), 0.60)
eq("s2still", 24 / 8, 3); eq("s2p", 8 * 2.8, 22.4); eq("s2a", 24 - 22.4, 1.6, 1e-9); eq("s2r", (24 - 22.4) / 8, 0.2, 1e-9)
# quiz
eq("q1", 12 - 9, 3); eq("q4", 30 - 18 + 10, 22); eq("q7", sf(2 ** 11 * 0.01, 2), 20)
# added: spectrum, sample and hold, repeaters, more practice
eq("sp T", 1000 / 50, 20); assert 150 % 50 == 0 and 420 % 50 != 0
eq("sh t", sf(1 / (256 * pi * 1000) * 1e6), 1.24); eq("rep", 50 - 10 * log10(10), 40)
eq("p11", 400 * 3, 1200); eq("p11b", 400 * 5, 2000); eq("p12", sf(6.02 * 10 + 1.76), 62.0); eq("p13", round((2 ** 10 - 1) * 0.5), 512); eq("p14", 12 * 4 + 11 * 0.5, 53.5)
print("ok")
# closing checks
eq("am chk", 4 + 1 + 1, 6); eq("fdm gap", 39 - 32, 7); eq("pcm bytes", 8000 * 300, 2.4e6, 1e-6)

# specification audit: PAM / PWM / PPM and the radio spectrum
def near(label, got, want): assert abs(got - want) < 1e-9, (label, got, want)
near("slot", 1e6 / 8000, 125); near("width", 10 + 20 * 2.5, 60); assert 10 + 20 * 4.0 < 125
near("pam", 0.20 / 4.0, 0.05); dt = 1.0 * 0.20 / 5.0; near("edge", dt, 0.040); near("pwm v", dt / 20, 0.0020); near("pwm %", dt / 20 / 4.0, 0.0005); near("x100", 0.05 / 0.0005, 100)
near("ppm delay", 2.0 + 4.0 * 6.5, 28); near("ppm max", 2 + 4 * 10, 42); near("ppm slot", 1e6 / 20000, 50)
dt = 0.50 * 0.10 / 5.0; near("ppm edge", dt, 0.010); near("ppm mV", dt / 4.0 * 1000, 2.5)
for lo, hi, w in ((30e3, 300e3, 270e3), (0.3e6, 3e6, 2.7e6), (3e6, 30e6, 27e6), (30e6, 300e6, 270e6), (0.3e9, 3e9, 2.7e9), (3e9, 30e9, 27e9)): near("width", (hi - lo) / w, 1)
assert (1602 - 531) % 9 == 0 and (1602 - 531) // 9 == 119 and (1602 - 531) // 9 + 1 == 120
near("mf fm", 2700 / 200, 13.5); near("vhf fm", (108 - 87.5) / 0.2, 102.5); assert 7.5 < 102 / 13 < 8.5
assert (694 - 470) // 8 == 28 and (694 - 470) % 8 == 0 and 27 // 8 == 3 and round(27 / 8, 1) == 3.4
print("ok")
