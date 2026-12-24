# checks/eng.sensors.py: recomputes every number in the chapter
from math import isclose, sqrt, pi, exp, log, cos, sin

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")

# warm-up
eq("w1", 5.0 * 18 / 30, 3.0); eq("w2", 6000 / 50, 120); eq("w3", 512 * 5 / 1024, 2.5)
# response time
eq("10s", sf(100 - 80 * exp(-10 / 8)), 77.1); eq("1C", sf(8 * log(80), 2), 35); eq("low", round(100 - (100 - 80 * exp(-1.25))), 23)
# calibration
x = [0, 10, 20, 30, 40, 50]; y = [0.21, 0.62, 1.00, 1.42, 1.80, 2.21]
mx, my = sum(x) / 6, sum(y) / 6
sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sxx = sum((a - mx) ** 2 for a in x)
m = sxy / sxx; c = my - m * mx
eq("mx", mx, 25); eq("my", my, 1.21); eq("sxy", sxy, 69.8, 1e-9); eq("sxx", sxx, 1750)
eq("m", sf(m), 0.0399); eq("c", sf(c), 0.213); eq("mslope", m, 0.039886, 1e-6); eq("cval", c, 0.21286, 1e-5)
res = [b - (m * a + c) for a, b in zip(x, y)]
eq("maxdev", sf(max(abs(r) for r in res) * 1000), 10.6); assert abs(abs(res[2]) - abs(res[3])) < 1e-9 and abs(res[2]) > max(abs(res[i]) for i in (0, 1, 4, 5))
eq("span", sf(m * 50), 1.99); eq("nonlin", sf(max(abs(r) for r in res) / (m * 50) * 100, 2), 0.53)
eq("convert", sf((1.57 - c) / m), 34.0); eq("hyst", sf(0.03 / (m * 50) * 100, 2), 1.5)
# thermistor
R = {0: 33.6, 5: 25.9, 10: 20.2, 15: 15.8, 20: 12.5, 25: 10.0, 40: 5.30}
beta = lambda t: 10 * exp(3950 * (1 / (t + 273.15) - 1 / 298.15))
for t, v in R.items(): assert abs(beta(t) - v) < 0.06, (t, beta(t), v)   # a self-consistent data table
V = lambda t, top=27.0: 5.0 * R[t] / (top + R[t])
eq("V5", sf(V(5)), 2.45); eq("thr", int(V(5) * 1024 / 5), 501)
eq("V0", sf(V(0)), 2.77); eq("V10", sf(V(10)), 2.14); eq("slope", sf((V(0) - V(10)) / 10 * 1000, 2), 63); eq("step C", sf(5 / 1024 / ((V(0) - V(10)) / 10), 1), 0.08)
I = 5.0 / 52.9e3; eq("I", sf(I * 1e6, 2), 95); P = I * I * 25.9e3; eq("P", sf(P * 1e3, 2), 0.23); eq("rise", sf(P * 1e3 / 2, 2), 0.12)
# proof: best fixed resistor
g = lambda r, rt: r / (r + rt) ** 2
assert g(25.9, 25.9) > g(25.8, 25.9) and g(25.9, 25.9) > g(26.0, 25.9)
# load cell
s = 10000 / 100; eq("sigma", s, 100); eq("SF", 275 / s, 2.75); e = s / 210000; eq("eps", sf(e * 1e6), 476)
eq("dR", sf(120 * 2.1 * e), 0.120); vb = 5 * 2.1 * e / 4; eq("vb", sf(vb * 1000), 1.25); eq("overload", sf(vb * 1.5 * 1000, 4), 1.875)
eq("Gmax", 4.5 / (vb * 1.5), 2400, 1e-6); eq("out", vb * 2000, 2.50, 1e-9); eq("counts", vb * 2000 / (5 / 1024), 512, 1e-6); eq("N", sf(10000 / 512, 2), 20)
eq("uV per N", vb / 10000 * 1e6, 0.125, 1e-9); eq("20N", 20 * 0.125, 2.5); eq("pct", 20 / 10000 * 100, 0.2)
# matching
eq("span counts", round(0.6 / (5 / 1024)), 123); eq("gmax", sf(5 / 0.6), 8.33); eq("top", sf(8.2 * 0.6), 4.92); eq("cnt", round(0.6 * 8.2 / (5 / 1024)), 1008, 1)
assert int(0.6 * 8.2 / (5 / 1024)) == 1007
# noise
eq("sqrt16", sqrt(16), 4)
C = 1 / (2 * pi * 5 * 10000); eq("C", sf(C * 1e6), 3.18); fb = 1 / (2 * pi * 10000 * 3.3e-6); eq("fb", sf(fb), 4.82)
eq("hum gain", sf(1 / sqrt(1 + (50 / fb) ** 2), 2), 0.096); eq("tau", 10000 * 3.3e-6 * 1000, 33); eq("5tau", 5 * 33, 165)
# ultrasonic
v20 = 331.3 + 0.606 * 20; eq("v20", sf(v20, 4), 343.4); d = v20 * 0.0052 / 2; eq("d", sf(d), 0.893); eq("depth", sf(1.50 - d), 0.607)
d0 = 331.3 * 0.0052 / 2; eq("d0", sf(d0), 0.861); eq("err mm", round((d - d0) * 1000), 31, 1); assert round((round(d, 3) - round(d0, 3)) * 1000) == 32
# encoder
eq("pps", 47 / 0.5, 94); eq("rps", 94 / 20, 4.7); eq("v", sf(2 * pi * 0.035 * 4.7), 1.03)
eq("res", 1 / (20 * 0.5), 0.1); eq("res mm", round(2 * pi * 35 * 0.1), 22); pr = 0.05 / (2 * pi * 0.035) * 20; eq("slow pps", sf(pr, 2), 4.5); eq("gap", sf(1 / pr, 2), 0.22)
# Gray code
gray = lambda k: k ^ (k >> 1)
assert [format(gray(k), "03b") for k in range(8)] == ["000", "001", "011", "010", "110", "111", "101", "100"]
assert all(bin(gray(k) ^ gray((k + 1) % 8)).count("1") == 1 for k in range(8))
eq("5", gray(5), 0b111); assert [k for k in range(8) if gray(k) == 0b110] == [4]; eq("6", gray(6), 0b101)
eq("ten rings", sf(360 / 1024, 2), 0.35); assert bin(3 ^ 4).count("1") == 3
# pneumatics
p = 0.6e6; A = 400 / (0.85 * p); eq("A", sf(A), 7.84e-4, 1e-9); eq("Dmin", sf(sqrt(4 * A / pi) * 1000), 31.6)
Fe = lambda D, k=0.85: p * pi * D ** 2 / 4 * k
eq("F32", round(Fe(0.032)), 410); eq("F25", round(Fe(0.025)), 250)
Fr = p * pi / 4 * (0.032 ** 2 - 0.012 ** 2) * 0.85; eq("Fr", round(Fr), 352)
Ae, Ar = pi * 0.016 ** 2, pi / 4 * (0.032 ** 2 - 0.012 ** 2); eq("Ae", sf(Ae), 8.04e-4, 1e-9); eq("Ar", sf(Ar), 6.91e-4, 1e-9)
Vt = (Ae + Ar) * 0.05; eq("Ve", sf(Ae * 0.05), 4.02e-5, 1e-10); eq("Vr", sf(Ar * 0.05), 3.46e-5, 1e-10); eq("Vt", sf(Vt), 7.48e-5, 1e-10)
free = Vt * (6 + 1.01) / 1.01; eq("free", sf(free), 5.19e-4, 1e-9); eq("litres", sf(free * 1000, 2), 0.52)
# bin lid
T = 1.2 * 9.81 * 0.15; eq("T", sf(T), 1.77); eq("spring", sf(0.3 * T), 0.530); assert 3.5 < 2.0 / (0.3 * T) < 4
# spot the error
eq("dR350", 350 * 2.1 * 800e-6, 0.588); eq("wrong", 350 * 2.1 * 800, 588000)
# practice
eq("ldr l", 9 * 5 / 15, 3.0); eq("ldr d", sf(9 * 100 / 110, 2), 8.2); eq("qb", 10 * 2.0 * 300e-6 / 4 * 1000, 1.5); eq("enc", 90 / 36, 2.5); eq("rpm", 2.5 * 60, 150)
eq("scale", sum([102.1, 102.0, 102.2]) / 3 - 100, 2.1, 1e-9)
# exam
v40 = 5 * 5.30 / 15.30; eq("v40", sf(v40), 1.73); eq("cnt40", v40 * 1024 / 5, 354.7, 0.05)
eq("sens", (4.5 - 0.5) / 100 * 1000, 40); eq("P", (2.60 - 0.5) / 0.040, 52.5); eq("line50", 0.5 + 0.04 * 50, 2.5); eq("nl", 0.040 / 4.0 * 100, 1.0)
v10 = 331.3 + 0.606 * 10; eq("v10", sf(v10, 4), 337.4); d10 = v10 * 0.0046 / 2; eq("d10", sf(d10), 0.776); eq("d343", sf(343 * 0.0046 / 2), 0.789); eq("park err", round((343 * 0.0046 / 2 - d10) * 1000), 13)
s5 = 3000 / 100; e5 = s5 / 70000; eq("e5", sf(e5), 4.29e-4, 1e-9); vb5 = 5 * 2 * e5 / 4; eq("vb5", sf(vb5 * 1000), 1.07); eq("G5", 3.0 / vb5, 2800, 1e-6)
eq("cnt5", round(3.0 / (5 / 1024)), 614); eq("per", sf(3000 / (3.0 / (5 / 1024)), 2), 4.9)
p5 = 0.5e6; eq("Fext", round(p5 * pi * 0.02 ** 2 * 0.9), 565); eq("Fret", round(p5 * pi * (0.02 ** 2 - 0.008 ** 2) * 0.9), 475)
# stretch
eq("lead", sf(1.0 / 0.385, 2), 2.6)
def avg(T, n=200000): return sum(sin(100 * pi * (i + 0.5) * T / n) for i in range(n)) / n
eq("20ms", avg(0.02), 0, 1e-6); eq("30ms", avg(0.03), 2 / (3 * pi), 1e-6); eq("0.21", sf(2 / (3 * pi), 2), 0.21)
# thermocouple, potentiometer loading, error budget
eq("tc", 8.2 / 0.041, 200, 1e-9); eq("hot", 200 + 25, 225); eq("maxmV", sf((500 - 25) * 0.041), 19.5); eq("G", round(4.5 / 0.0195), 231)
par = 5 * 10 / 15; eq("par", sf(par), 3.33); eq("loaded", 5 * par / (5 + par), 2.0, 1e-9); eq("pct", (2.5 - 2.0) / 5 * 100, 10)
eq("rss", sf(sqrt(0.30 ** 2 + 0.20 ** 2 + 0.08 ** 2), 2), 0.37); eq("sum sq", 0.30 ** 2 + 0.20 ** 2 + 0.08 ** 2, 0.1364)
# bridges: exact dividers against the quarter, half and full formulas; kitchen scale; added practice
def br(tl, bl, tr, br_): return br_ / (tr + br_) - bl / (tl + bl)
x = 0.001; eq("quarter", br(1, 1, 1, 1 + x) / (x / 4), 1, 0.00051); eq("half", br(1, 1, 1 - x, 1 + x), x / 2, 1e-12); eq("full", br(1 + x, 1 - x, 1 - x, 1 + x), x, 1e-12)
eq("ks v", 5.0 * 2.1 * 400e-6 * 1000, 4.2, 1e-9); eq("ks q", 4.2 / 4, 1.05, 1e-9); n = 4.2 / (5 / 1024); eq("ks n", sf(n), 860); eq("ks N", sf(50 / n, 2), 0.058); eq("ks g", sf(50 / n / 9.81 * 1000, 2), 5.9); eq("ks g12", sf(50 / n / 4 / 9.81 * 1000, 2), 1.5)
eq("12bit", sf(20 / 4, 2), 5.0); eq("pr t", sf(80 - 60 * exp(-1.5)), 66.6); eq("pr hb", 8 * 2 * 250e-6 / 2 * 1000, 2.0, 1e-9); eq("pr N", 8 ** 2 * 0.1, 6.4, 1e-9)
eq("pr rss", sf(sqrt(.36 + .09 + .04), 2), 0.70); eq("pr rss2", sf(sqrt(.09 + .09 + .04), 2), 0.47); eq("pr rss3", sf(sqrt(.36 + .09), 2), 0.67)
# quadrature: B lags A by a quarter cycle; B at each rising edge of A, turning forwards and backwards
def sq(t): return 1 if t % 1 < 0.5 else 0
def b_at_rise(step):
    seen = set()
    for i in range(1, 4000):
        t0, t1 = step * (i - 1) / 1000 + 0.0001, step * i / 1000 + 0.0001
        if sq(t0) == 0 and sq(t1) == 1: seen.add(sq(t1 - 0.25))
    return seen
assert b_at_rise(1) == {0} and b_at_rise(-1) == {1}
# quiz
eq("echo", sf(343 * 0.0029 / 2, 2), 0.50)
print("ok")
