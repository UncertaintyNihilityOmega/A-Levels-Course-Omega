# checks/eng.exam.electronics.py: recomputes every number in the chapter
from math import pi, log10, sqrt, exp, isclose
from itertools import product

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

E24 = [10,11,12,13,15,16,18,20,22,24,27,30,33,36,39,43,47,51,56,62,68,75,82,91]
def is_e24(v):
    while v >= 100: v /= 10
    while v < 10: v *= 10
    return any(isclose(v, e, abs_tol=1e-9) for e in E24)

# facts
eq("shares", 40 + 40 + 20, 100)
eq("coursework", 20 + 50, 70)
eq("5RC", sf(1 - exp(-5)) * 100, 99.3, 1e-6)

# LED
eq("R ideal", (9.0 - 2.1) / 0.015, 460, 1e-9)
assert is_e24(470) and is_e24(430)
eq("I 470", sf(6.9 / 470 * 1000), 14.7)
eq("I 430", sf(6.9 / 430 * 1000), 16.0)
# amplifier
eq("gain lo", sf(3.2 / 0.140), 22.9)
eq("gain hi", sf(3.3 / 0.140), 23.6)
eq("Rf lo", sf(3.2 / 0.140 - 1), 21.9)
eq("Rf hi", sf(3.3 / 0.140 - 1), 22.6)
assert is_e24(22)
eq("Vout", sf(23 * 0.140), 3.22)
# monostable
eq("R mono", sf(12 / (1.1 * 100e-6)), 109000)
eq("T mono", sf(1.1 * 110e3 * 100e-6), 12.1)

# D type timing
D = [(0.5, 2.5), (4.5, 5.6), (6.4, 8.5)]
val = lambda t: int(any(a <= t < b for a, b in D))
assert [val(t - 1e-6) for t in (1, 3, 5, 7, 9)] == [1, 0, 1, 1, 0]

# Karnaugh map example
ones = {0, 2, 8, 10, 12, 13}
for m in range(16):
    A, B, C, Dd = (m >> 3) & 1, (m >> 2) & 1, (m >> 1) & 1, m & 1
    q = ((not B) and (not Dd)) or (A and B and not C)
    assert bool(q) == (m in ones), m
# inverting amplifiers
eq("gain fig", -47 / 10, -4.7)
eq("sat input", 12 / 5, 2.4)

# assembler blanks
assert 0b00000011 == 3
# E: INTCON bits
assert 0b10010000 == (1 << 7) | (1 << 4)

# supply QER
peak = 12 * sqrt(2)
eq("sec peak", round(peak), 17)
eq("rect peak", sf(peak - 1.4), 15.6)
vr = 0.20 / (100 * 2200e-6)
eq("ripple", sf(vr, 2), 0.91)
assert 14.6 < peak - 1.4 - vr < 14.7
eq("VL", sf(4.7 * (1 + 10 / 11)), 8.97)

# Q1 boolean
for A, B in product([0, 1], repeat=2):
    q = (not ((not A) or B)) or (A and B)
    assert bool(q) == bool(A)
# Q2 majority
for A, B, C in product([0, 1], repeat=3):
    f = (A + B + C) >= 2
    s = (A and B) or (B and C) or (A and C)
    nand = lambda *x: not all(x)
    n = nand(nand(A, B), nand(B, C), nand(A, C))
    assert bool(s) == f == n
# Q3
assert is_e24(150)
eq("vin max", 12 / 15, 0.80)
eq("bandwidth", sf(1e6 / 15 / 1000), 66.7)
eq("slew", sf(2 * pi * 20000 * 10 / 1e6), 1.26)
# Q4
eq("light", 9 * 2 / 12, 1.5)
eq("dark", 9 * 40 / 50, 7.2)
# Q5
eq("fb", sf(1 / (2 * pi * 8200 * 10e-9) / 1000), 1.94)
eq("Xc", sf(1 / (2 * pi * 500 * 10e-9) / 1000), 31.8)
# Q6
res = 5.0 / 256
eq("res mV", sf(res * 1000), 19.5)
eq("code", sf(1.80 / res, 4), 92.16)
assert int(1.80 / res) == 92 and format(92, "08b") == "01011100"
eq("gain dB", sf(10 * log10(160 / 2.0)), 19.0)
eq("fm bw", 2 * (75 + 15), 180)
assert int(20000 // 180) == 111
# Q7 counter
c, seq = 0, []
for _ in range(30):
    seq.append(c)
    c += 1
    if (c & 0b0010) and (c & 0b1000): c = 0
assert seq[:11] == [0,1,2,3,4,5,6,7,8,9,0]
eq("Q3 freq", 100 / 10, 10)
# Q8 555 astable
eq("sum R", 1.44 / (2.0 * 10e-6) / 1000, 72)
eq("R2 ideal", sf((72 - 2.2) / 2), 34.9)
assert is_e24(36) and is_e24(2.2)
f = 1.44 / ((2.2e3 + 2 * 36e3) * 10e-6)
eq("f", sf(f), 1.94)
assert 1.9 <= f <= 2.1
assert not 1.9 <= 1.44 / ((2.2e3 + 2 * 33e3) * 10e-6) <= 2.1
eq("mark space", sf((2.2 + 36) / 36), 1.06)
# Q9 delay loop: count cycles
cycles = 2 + 1 + 1
count = 200
while True:
    count -= 1
    if count == 0:
        cycles += 2; break
    cycles += 1 + 2
cycles += 2
eq("delay cycles", cycles, 605)
eq("loop part", 199 * 3, 597)
# Q10
eq("C", 0.16 / (100 * 0.50) * 1e6, 3200, 1e-6)
assert not is_e24(3200) and is_e24(3300)          # no preferred value meets 0.50 V exactly
eq("ripple 3300", sf(0.16 / (100 * 3300e-6), 2), 0.48)
# Q11
eq("ID", 1.5 * (5.0 - 3), 3.0)
eq("PD", 3.0 ** 2 * 0.10, 0.90, 1e-12)
# Q12
eq("Pmax, V_S rail to rail", (2 * 12) ** 2 / (8 * 8.0), 9.0)
eq("Pmax from 12 V peak", 12 ** 2 / (2 * 8.0), 9.0)
# pacing
eq("s per mark", sf(165 * 60 / 140, 2), 71)
for m, t70, aim in [(35, 41, 37), (70, 83, 75), (105, 124, 112), (140, 165, 150)]:
    assert abs(m * 165 / 140 - t70) <= 0.6, (m, t70)
    assert abs(m * 150 / 140 - aim) <= 0.6, (m, aim)
eq("faster pace", sf(150 * 60 / 140, 2), 64)
print("ok")
# formula traps
eq("Vrms", sf(9 / sqrt(2)), 6.36)
eq("P", sf((9 / sqrt(2)) ** 2 / 8), 5.06)
eq("P wrong", sf(81 / 8), 10.1)
f0 = 1 / (2 * pi * sqrt(2e-3 * 500e-12))
eq("f0", sf(f0 / 1000), 159)
Qf = 2 * pi * f0 * 2e-3 / 20
eq("Q", sf(Qf), 100)
eq("bw", sf(f0 / Qf / 1000), 1.59)
eq("RD", 2e-3 / (20 * 500e-12) / 1000, 200, 1e-6)
eq("m", (6 - 2) / (6 + 2) * 100, 50)
eq("rate", 2 * 3100, 6200)
# filter and summer
eq("R filt", sf(1 / (2 * pi * 3400 * 10e-9)), 4680)
assert is_e24(4.7) and is_e24(30) and is_e24(10)
eq("fb filt", sf(1 / (2 * pi * 4700 * 10e-9) / 1000), 3.39)
eq("sum out", -(30 / 10 * 0.50 + 30 / 30 * -2.0), 0.50)
# Schmitt
eq("threshold", 12 * 10 / (10 + 30), 3.0)
out = 12
for vin, want in [(5, -12), (-1, -12), (-4, 12)]:
    if out > 0 and vin > 3: out = -12
    elif out < 0 and vin < -3: out = 12
    assert out == want, (vin, out)
# divide by two
q, seq = 0, []
for _ in range(5):
    q = 1 - q; seq.append(q)
assert seq == [1, 0, 1, 0, 1]
eq("half", 400 / 2, 200)
assert [1000 / 2 ** k for k in (1, 2, 3)] == [500, 250, 125]
print("ok")
# warning light: NAND form
nand = lambda x, y: int(not (x and y))
for E, B, D in product([0, 1], repeat=3):
    want = int(E and ((not B) or D))
    nd = nand(D, D)
    x = nand(B, nd)
    y = nand(x, E)
    assert nand(y, y) == want, (E, B, D)
print("ok")
# transistor, zener, RC
from math import log
eq("IC", 12 / 120 * 1000, 100)
eq("IB five", 5 * 100 / 100, 5)
eq("RB", (5.0 - 0.7) / 0.005, 860, 1e-9)
assert is_e24(820) and is_e24(150)
eq("IB 820", sf(4.3 / 820 * 1000, 2), 5.2)
eq("Rz", sf((12 - 5.1) / 0.045), 153)
eq("PR", sf(6.9 ** 2 / 150, 2), 0.32)
eq("Iz", sf(6.9 / 150 * 1000, 2), 46)
eq("Pz", sf(5.1 * 6.9 / 150, 2), 0.23)
eq("RC", sf(220e3 * 47e-6), 10.3)
eq("t6", sf(-220e3 * 47e-6 * log(1 - 6 / 9)), 11.4)
print("ok")
