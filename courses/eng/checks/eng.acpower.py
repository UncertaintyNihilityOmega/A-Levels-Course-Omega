# checks/eng.acpower.py: recomputes every number in the chapter with complex arithmetic
from math import isclose, pi, sqrt, atan, acos, tan, sin, cos, degrees, radians
import cmath

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

XL = lambda f, L: 2 * pi * f * L
XC = lambda f, C: 1 / (2 * pi * f * C)
def series(R, L, C, f, V):
    Z = R + 1j * (XL(f, L) - (XC(f, C) if C else 0)); I = V / abs(Z); return abs(Z), I, degrees(cmath.phase(Z))

eq("w1", sf(325 / sqrt(2)), 230); eq("w2", 0.010 * 2000, 20); eq("w3", abs(3 + 4j), 5); eq("w3a", sf(degrees(atan(4 / 3))), 53.1)
# rms, phase
eq("peak", sf(230 * sqrt(2)), 325); eq("I", sf(4 / sqrt(2)), 2.83); eq("f", sf(314 / (2 * pi)), 50.0); eq("ph", sf(degrees(0.5)), 28.6); eq("dt", sf(0.5 / 314 * 1000), 1.59)
# phasors
eq("gen", abs(60 + 80j), 100); eq("gena", sf(degrees(atan(80 / 60))), 53.1)
# reactances
eq("x159 L", sf(XL(159.15, 0.1)), 100); eq("x159 C", sf(XC(159.15, 10e-6)), 100)
eq("xl50", sf(XL(50, 0.1)), 31.4); eq("xl1k", sf(XL(1000, 0.1)), 628); eq("xc50", sf(XC(50, 10e-6)), 318); eq("xc1k", sf(XC(1000, 10e-6)), 15.9)
# coil
x = XL(50, 0.150); eq("cx", sf(x), 47.1); Z, I, ph = series(40, 0.150, 0, 50, 230); eq("cZ", sf(Z), 61.8); eq("cI", sf(I), 3.72); eq("cph", sf(ph), 49.7); eq("cVR", sf(I * 40), 149); eq("cVL", sf(I * x), 175)
eq("cadd", round(149 + 175), 324); eq("cpyth", sqrt((I * 40) ** 2 + (I * x) ** 2), 230)
# RC
x = XC(100, 2.2e-6); eq("rcx", sf(x), 723); Z = sqrt(1000 ** 2 + x ** 2); eq("rcZ", sf(Z, 4), 1234); I = 10 / Z; eq("rcI", sf(I * 1000), 8.10); eq("rcVC", sf(I * x), 5.86); eq("rcph", sf(degrees(atan(x / 1000))), 35.9)
eq("rcp", sqrt((I * 1000) ** 2 + (I * x) ** 2), 10)
# j example
Z1, Z2 = 20 + 15j, 10 - 40j; Z = Z1 + Z2; assert Z == 30 - 25j
eq("jZ", sf(abs(Z), 4), 39.05); eq("ja", sf(degrees(cmath.phase(Z))), -39.8); I = 100 / abs(Z); eq("jI", sf(I), 2.56); eq("jZ2", sf(abs(Z2)), 41.2); eq("jV2", sf(I * abs(Z2)), 106)
# resonance examples
L, C = 0.1, 10e-6; f0 = 1 / (2 * pi * sqrt(L * C)); eq("f0", sf(f0), 159)
for R, Ip in ((20, 0.5), (50, 0.2)): eq("peak I", series(R, L, C, f0, 10)[1], Ip)
C = 1 / ((2 * pi * 1e6) ** 2 * 200e-6); eq("radio C", sf(C * 1e12), 127); Q = XL(1e6, 200e-6) / 8; eq("radio Q", sf(Q), 157); eq("bw", sf(1e6 / Q / 1000, 2), 6.4); eq("VC", sf(Q * 2.0), 314)
eq("widget Q", XL(f0, 0.1) / 20, 5); eq("widget I", 10 / 20, 0.5)
# power
S = 230 * 8; eq("S", S, 1840); eq("P", sf(S * 0.7), 1290); eq("ph", sf(degrees(acos(0.7))), 45.6); eq("Qm", sf(S * sin(acos(0.7))), 1310); eq("tri", sqrt((S * 0.7) ** 2 + (S * sin(acos(0.7))) ** 2), 1840)
eq("56", sf(1840 * 0.7 / 230, 2), 5.6)
# correction
p1, p2 = acos(0.70), acos(0.95); eq("a1", sf(degrees(p1), 4), 45.57); eq("a2", sf(degrees(p2), 4), 18.19)
Qc = 12000 * (tan(p1) - tan(p2)); eq("Qc", sf(Qc / 1000), 8.30); eq("Qc4", round(Qc), 8298); C = Qc / (2 * pi * 50 * 230 ** 2); eq("C", sf(C * 1e6), 499)
I1, I2 = 12000 / (230 * 0.70), 12000 / (230 * 0.95); eq("I1", sf(I1), 74.5); eq("I2", sf(I2), 54.9)
eq("L1", round(I1 ** 2 * 0.05), 278); eq("L2", round(I2 ** 2 * 0.05), 151); eq("save", round(100 * (1 - (I2 / I1) ** 2)), 46)
# three phase sum
ph = [cmath.exp(1j * radians(a)) for a in (0, -120, 120)]; eq("sum", abs(sum(ph)), 0); eq("line", abs(ph[0] - ph[1]), sqrt(3))
eq("vph", sf(400 / sqrt(3)), 231)
Vp = 400 / sqrt(3); eq("sI", sf(Vp / 46), 5.02); eq("sP", sf(3 * Vp ** 2 / 46 / 1000), 3.48); eq("dI", sf(400 / 46), 8.70); eq("dIL", sf(sqrt(3) * 400 / 46), 15.1); eq("dP", sf(3 * 400 ** 2 / 46 / 1000), 10.4); eq("ratio", (3 * 400 ** 2 / 46) / (3 * Vp ** 2 / 46), 3)
Pin = 15000 / 0.9; eq("mP", sf(Pin / 1000), 16.7); IL = Pin / (sqrt(3) * 400 * 0.85); eq("mI", sf(IL), 28.3); eq("mS", sf(3 * 231 * 28.3 / 1000), 19.6); eq("mP2", sf(19.6 * 0.85), 16.7)
# safety
eq("kettle", sf(2000 / 230), 8.70); eq("lamp", sf(60 / 230, 2), 0.26); eq("fault", 230 / 1.0, 230); eq("touch", sf(230 / 2000 * 1000), 115)
# spot the error
eq("se wrong", sf(22000 / (400 * 0.8) + 1e-9), 68.8); r = 22000 / (sqrt(3) * 400 * 0.8); eq("se right", sf(r), 39.7); eq("se chk", sf(3 * 231 * 39.7 * 0.8 / 1000), 22.0)
# practice
eq("p1", sf(170 / sqrt(2)), 120); eq("p1f", sf(377 / (2 * pi), 2), 60); eq("p2c", sf(XC(1000, 4.7e-6)), 33.9); eq("p2l", sf(XL(1000, 0.01)), 62.8)
Z = 30 + 40j; eq("p3", abs(Z), 50); eq("p3a", sf(degrees(cmath.phase(Z))), 53.1); eq("p3v", 100 / 50 * 60, 120)
f = 1 / (2 * pi * sqrt(0.01 * 100e-9)); eq("p4", sf(f / 1000), 5.03); eq("p4q", sf(XL(f, 0.01) / 10), 31.6)
eq("p5", sf(sqrt(800 ** 2 - 400 ** 2)), 693); eq("p5i", sf(800 / 230), 3.48)
eq("p6i", sf(Vp / 23), 10.0); eq("p6p", sf(3 * Vp ** 2 / 23 / 1000), 6.96)
eq("p7", 400 / 80, 5); eq("p7l", sf(5 * sqrt(3)), 8.66); eq("p7p", 3 * 400 ** 2 / 80, 6000)
eq("p8", sf(abs(8 - 8j)), 11.3); eq("p8a", degrees(cmath.phase(8 - 8j)), -45)
q = 2000 * tan(acos(0.6)); eq("p9q", sf(q / 1000), 2.67); eq("p9", sf(q / (2 * pi * 50 * 230 ** 2) * 1e6), 160)
# exam practice
eq("e1", sf(2 * pi * 50), 314)
x = XC(50, 10e-6); eq("e2", sf(x), 318); eq("e2i", sf(230 / x), 0.723)
eq("e3", sqrt(10 ** 2 - 36), 8); eq("e3L", sf(8 / (2 * pi * 50) * 1000), 25.5)
xl, xc = XL(50, 0.2), XC(50, 20e-6); eq("e4l", sf(xl), 62.8); eq("e4c", sf(xc), 159); eq("e4x", sf(xc - xl), 96.3); Z = abs(complex(50, xl - xc)); eq("e4Z", sf(Z, 4), 108.5); eq("e4I", sf(100 / Z), 0.921); eq("e4p", sf(degrees(atan((xc - xl) / 50))), 62.6); eq("e4V", sf(100 / Z * xc), 147)
C = 1 / ((2 * pi * 2000) ** 2 * 0.025); eq("e5C", sf(C * 1e9), 253); eq("e5f", sf(1 / (2 * pi * sqrt(0.025 * 2.7e-7)) / 1000), 1.94); eq("e5q", sf(XL(2000, 0.025) / 12), 26.2)
p1, p2 = acos(0.65), acos(0.90); eq("e6a", sf(degrees(p1)), 49.5); eq("e6b", sf(degrees(p2)), 25.8); Q1, Q2 = 30 * tan(p1), 30 * tan(p2); eq("e6q1", sf(Q1), 35.1); eq("e6q2", sf(Q2), 14.5)
eq("e6qc", round((Q1 - Q2) * 1000, -1), 20540); eq("e6C", sf((Q1 - Q2) * 1000 / (2 * pi * 50 * 230 ** 2) * 1000), 1.24); eq("e6I1", sf(30000 / (230 * 0.65)), 201); eq("e6I2", sf(30000 / (230 * 0.9)), 145)
IL = 24000 / (sqrt(3) * 400); eq("e7I", sf(IL), 34.6); Z = Vp / IL; eq("e7Z", sf(Z), 6.67); eq("e7R", Z * 0.75, 5.0); eq("e7X", sf(Z * sin(acos(0.75))), 4.41)
# stretch
Q = sqrt(0.010 / 4e-6) / 5; eq("s1q", Q, 10); eq("s1f", sf(1 / (2 * pi * sqrt(0.010 * 4e-6))), 796)
for wt in (0, 0.7, 2.0):
    p = sum(sin(wt - 2 * pi * k / 3) * sin(wt - 2 * pi * k / 3 - 0.5) for k in range(3)); eq("s2", p, 1.5 * cos(0.5))
# waveforms and scope
eq("tri", sf(sum((i / 100000) ** 2 for i in range(100000)) / 100000), 0.333); eq("offset", sf(sqrt(25 + 9), 2), 5.8)
eq("sc pk", 3 * 5, 15); eq("sc rms", sf(15 / sqrt(2)), 10.6); eq("sc f", 1 / (5 * 2e-3), 100); eq("sc ph", 0.75 * 2 / 10 * 360, 54)
# parallel and divider
x = XC(50, 40e-6); eq("par xc", sf(x), 79.6); ic = 230 / x; eq("par ic", sf(ic), 2.89); eq("par i", sf(abs(5 + 1j * ic)), 5.78); eq("par ph", sf(degrees(atan(ic / 5))), 30.0); eq("par sum", sf(5 + ic), 7.89)
eq("fc", sf(1 / (2 * pi * 1600 * 100e-9)), 995); eq("g10k", sf(1 / sqrt(1 + (2 * pi * 1e4 * 1600 * 100e-9) ** 2), 2), 0.099)
# adding loads
q_m = 4 * sin(acos(0.75)); q_l = 0.5 * tan(acos(0.95)); eq("am", sf(q_m), 2.65); eq("al", sf(q_l, 2), 0.16); eq("aa", sf(degrees(acos(0.75))), 41.4); eq("ab", sf(degrees(acos(0.95))), 18.2)
P, Q = 6.5, q_m + q_l; S = sqrt(P * P + Q * Q); eq("aQ", sf(Q), 2.81); eq("aS", sf(S), 7.08); eq("apf", sf(P / S, 2), 0.92); eq("aI", sf(S * 1000 / 230), 30.8); eq("awrong", sf(3 + 4 + 0.5 / 0.95, 2), 7.5)
# unbalanced
IN = 12 * ph[0] + 8 * ph[1] + 4 * ph[2]; eq("in re", IN.real, 6); eq("in im", sf(IN.imag), -3.46); eq("in", sf(abs(IN)), 6.93); eq("unP", sf(400 / sqrt(3) * 24 / 1000), 5.54)
# new practice
q = 3 * 0.8; eq("n1", sf(sqrt(3.8 ** 2 + q ** 2)), 4.49); eq("n1pf", sf(3.8 / sqrt(3.8 ** 2 + q ** 2), 2), 0.85); eq("n2", sf(abs(0.5 - 0.5j), 2), 0.71); eq("n3", abs(5 * ph[0] + 5 * ph[1]), 5)
# parallel resonance
f = 1 / (2 * pi * sqrt(0.01 * 100e-9)); Rd = 0.01 / (10 * 100e-9); eq("rd", Rd, 10000, 1e-6); Qp = XL(f, 0.01) / 10; eq("rq", sf(Qp), 31.6); eq("rbw", sf(f / Qp), 159); eq("ris", 1.0 / Rd * 1000, 0.1); eq("ric", sf(1.0 / XC(f, 100e-9) * 1000), 3.16)
# exact check: at w^2 = 1/LC - r^2/L^2 the parallel pair is a pure resistance R_D
w = sqrt(1 / (0.01 * 1e-7) - (10 / 0.01) ** 2); Y = 1 / (10 + 1j * w * 0.01) + 1j * w * 1e-7; eq("pure", Y.imag, 0, 1e-12); eq("pureR", 1 / Y.real, Rd, 1e-6)
# complex power
I = 230 / (20 + 15j); Sc = 230 * I.conjugate(); eq("cI", abs(I), 9.2); eq("cang", sf(degrees(cmath.phase(I))), -36.9); eq("cS", round(abs(Sc)), 2116); eq("cP", round(Sc.real), 1693); eq("cQ", round(Sc.imag), 1270)
# matching
eq("m1", 100 / 200, 0.5); eq("m2", sf(abs(10 / (100 + 30j)) ** 2 * 50, 2), 0.46)
# exam: parallel resonance and site loads
C = 1 / ((2 * pi * 1e5) ** 2 * 0.002); eq("x1", sf(C * 1e9), 1.27); eq("x2", sf(0.002 / (5 * C) / 1000), 316); Qx = XL(1e5, 0.002) / 5; eq("x3", sf(Qx), 251); eq("x4", sf(1e5 / Qx), 398)
S = sqrt(48 ** 2 + 18 ** 2); eq("y1", sf(S), 51.3); eq("y2", sf(S * 1000 / (sqrt(3) * 400)), 74.0); eq("y3", sf(48 / S, 2), 0.94)
# instantaneous power of the motor and of the practice load; capacitor current in the correction figure
S = 230 * 8.0; ph = acos(0.70); ps = [S * (0.70 - cos(2 * 2 * pi * 50 * t * 1e-6 - ph)) for t in range(0, 20000)]
eq("p max", max(ps), 3130, 3); eq("p min", min(ps), -552, 0.5); eq("p mean", sum(ps) / 20000, 1288, 0.5); eq("p neg", sum(p < 0 for p in ps) / 2000, 2.5, 0.05)
eq("pr", 200 * cos(radians(60)), 100); eq("pr max", 200 * 1.5, 300); eq("pr min", 200 * (0.5 - 1), -100)
eq("cap I", sf(8298 / 230), 36.1); assert abs(abs(complex(12000 / 230, -12000 / 230 * tan(acos(.7)) + 8298 / 230)) - 54.9) < 0.05
# bandwidth proof: half-power edges of the 20 ohm plot found numerically
f0 = 1 / (2 * pi * sqrt(0.1 * 1e-5)); zz = lambda f: abs(20 + 1j * (XL(f, 0.1) - XC(f, 1e-5))) - 20 * sqrt(2)
edges = [f / 100 for f in range(10000, 22000) if zz(f / 100) * zz((f + 1) / 100) <= 0]; eq("bw", edges[1] - edges[0], 20 / (2 * pi * 0.1), 0.02)
# quiz
eq("q1", abs(3 + 4j), 5); eq("q5", 5 / 0.5, 10); eq("q7", sf(400 / sqrt(3)), 231)
print("ok")
