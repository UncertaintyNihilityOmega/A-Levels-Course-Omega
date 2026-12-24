# checks/eng.electrical.py: every circuit is solved by one nodal-analysis routine, then compared with the chapter
from math import isclose, log, exp

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def solve(M, b):
    n = len(b); M = [row[:] + [bb] for row, bb in zip(M, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                k = M[r][c] / M[c][c]; M[r] = [a - k * d for a, d in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def nodal(res, vsrc=(), isrc=()):
    """res: (a, b, R); vsrc: (plus, minus, E) ideal; isrc: (from, to, I). Node 0 is ground. Returns {node: V}, {vsrc index: current out of +}"""
    nodes = sorted({x for r in res for x in r[:2]} | {x for v in vsrc for x in v[:2]} | {x for i in isrc for x in i[:2]} - {0}, key=str)
    nodes = [k for k in nodes if k != 0]
    ix = {k: i for i, k in enumerate(nodes)}; m = len(nodes); n = m + len(vsrc)
    A = [[0.0] * n for _ in range(n)]; z = [0.0] * n
    for a, b, R in res:
        for p, q in ((a, b), (b, a)):
            if p != 0:
                A[ix[p]][ix[p]] += 1 / R
                if q != 0: A[ix[p]][ix[q]] -= 1 / R
    for k, (p, q, E) in enumerate(vsrc):
        row = m + k
        if p != 0: A[ix[p]][row] -= 1; A[row][ix[p]] += 1
        if q != 0: A[ix[q]][row] += 1; A[row][ix[q]] -= 1
        z[row] = E
    for a, b, I in isrc:
        if a != 0: z[ix[a]] -= I
        if b != 0: z[ix[b]] += I
    x = solve(A, z)
    V = {0: 0.0, **{k: x[ix[k]] for k in nodes}}
    return V, [x[m + k] for k in range(len(vsrc))]

par = lambda a, b: a * b / (a + b)

# warm-up
eq("w1", 0.25 * 120, 30); eq("w2", par(100, 100), 50); eq("w3", 100e-6 * 9.0, 9.0e-4)

# the two-source circuit: node p (12 V), q (6 V), A
def two(R3, e1=12, e2=6):
    return nodal([("p", "A", 3), ("A", 0, R3), ("A", "q", 6)], [("p", 0, e1), ("q", 0, e2)])
V, I = two(6)
eq("A", V["A"], 7.5); eq("I1", I[0], 1.5); eq("I2", I[1], -0.25); eq("I3", V["A"] / 6, 1.25)
eq("kvl L", 3 * 1.5 + 7.5, 12); eq("kvl R", 6 * -0.25 + 7.5, 6)
# loop currents
Ia, Ib = solve([[9, -6], [-6, 12]], [12, -6]); eq("Ia", Ia, 1.5); eq("Ib", Ib, 0.25); eq("I3 loops", Ia - Ib, 1.25)
# superposition
eq("par63", par(6, 6), 3); eq("v1", two(6, 12, 0)[0]["A"], 6.0); eq("v2", two(6, 0, 6)[0]["A"], 1.5); eq("par36", par(3, 6), 2)
eq("P parts", 6 ** 2 / 6, 6.0); eq("P parts2", 1.5 ** 2 / 6, 0.375); eq("P total", 7.5 ** 2 / 6, 9.375)
# Thevenin
V, _ = nodal([("p", "A", 3), ("A", "q", 6)], [("p", 0, 12), ("q", 0, 6)]); eq("Vth", V["A"], 10); eq("Iloop", (12 - 6) / 9, 2 / 3); eq("Rth", par(3, 6), 2)
for RL, Iw, Pw in ((2, 2.50, 12.5), (6, 1.25, 9.38), (18, 0.500, 4.50)):
    I_ = two(RL)[0]["A"] / RL; eq("load I", I_, 10 / (2 + RL)); eq("load I shown", sf(I_), Iw, 1e-9); eq("load P", sf(I_ ** 2 * RL), Pw)
eq("9.38 is three quarters", sf(9.375 / 12.5, 2), 0.75)

# two-node example: 10 V, current source 1 mA into B (kOhm and mA)
V, I = nodal([("s", "A", 1), ("A", 0, 2), ("A", "B", 1), ("B", 0, 2)], [("s", 0, 10)], [(0, "B", 1.0)])
eq("VA", sf(V["A"]), 5.82); eq("VB", sf(V["B"]), 4.55); eq("VA exact", V["A"], 64 / 11); eq("in", sf(I[0]), 4.18)
eq("Ag", sf(V["A"] / 2), 2.91); eq("AB", sf(V["A"] - V["B"]), 1.27); eq("Bg", sf(V["B"] / 2), 2.27)

# Thevenin with current source
V, _ = nodal([("s", "A", 2), ("A", 0, 3)], [("s", 0, 12)], [(0, "A", 1.0)]); eq("Vth cs", V["A"], 8.4); eq("Rth cs", par(2, 3), 1.2); eq("sup", 12 * 3 / 5 + 1.0 * 1.2, 8.4)

# measuring a Thevenin equivalent
eq("meas R", sf(470 * (6.0 / 4.7 - 1)), 130); eq("meas V", sf(6.0 * 1000 / 1130), 5.31)
# terminal pd
eq("terminal", 9.0 - 0.15 * 2.0, 8.7)
# loaded divider
V, _ = nodal([("s", "o", 10), ("o", 0, 10), ("o", 0, 10)], [("s", 0, 9)]); eq("loaded", V["o"], 3.0); eq("Rth div", par(10, 10), 5); eq("th", 4.5 * 10 / 15, 3.0)
eq("err10", sf(1 / 11 * 100, 1), 9); eq("err100", sf(100 / 101, 1), 1)
# meters
V, _ = nodal([("s", "o", 1.0), ("o", 0, 1.0), ("o", 0, 10)], [("s", 0, 9)]); eq("meter", sf(V["o"]), 4.29); eq("low", sf((4.5 - V["o"]) / 4.5 * 100, 2), 4.8); eq("par", sf(par(1, 10)), 0.909); eq("ratio", 10 / par(1, 1), 20)
eq("ammeter", sf(9 / 110 * 1000), 81.8); eq("no ammeter", 9 / 100 * 1000, 90)

# max power
best = max((x / 1000 for x in range(1, 20000)), key=lambda R: (10 / (2 + R)) ** 2 * R); eq("matched", best, 2.0, 1e-3); eq("Pmax", 100 / 8, 12.5)

# resistors
E24 = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91]
assert all(a < b for a, b in zip(E24, E24[1:])) and len(E24) == 24
eq("tol lo", 680 * 0.95, 646); eq("tol hi", 680 * 1.05, 714)
eq("led R", sf((12 - 2) / 0.015), 667); eq("led I", sf(10 / 680 * 1000), 14.7); eq("led P", sf(100 / 680), 0.147); eq("frac", sf(100 / 680 / 0.25 * 100, 2), 59)
eq("d22", sf(12 * 15 / 37), 4.86); eq("d22w", sf(12 * 15.75 / (20.9 + 15.75)), 5.16); eq("d24", sf(12 * 15 / 39), 4.62); eq("d24w", sf(12 * 15.75 / (22.8 + 15.75)), 4.90); eq("d24lo", sf(12 * 14.25 / (25.2 + 14.25)), 4.33)

# capacitors
eq("par", 100 + 220, 320); eq("ser", sf(par(100, 220)), 68.8); Q = par(100, 220) * 12; eq("Q", Q, 825); eq("V1", Q / 100, 8.25); eq("V2", Q / 220, 3.75)
eq("E470", sf(0.5 * 470e-6 * 144 * 1000), 33.8)
# RC
eq("half", sf(4.7 * log(2)), 3.26); eq("069", sf(0.69 * 4.7), 3.24, 0.03); eq("tau", 47e3 * 100e-6, 4.7); eq("t6", sf(4.7 * log(3)), 5.16)
eq("v at tau", sf(9 * (1 - exp(-1))), 5.69); eq("v at half", 9 * (1 - exp(-3.2578 / 4.7)), 4.5, 1e-3); eq("I0", sf(9 / 47000 * 1000, 2), 0.19)
eq("two halves", 9 * 0.75, 6.75); eq("63", sf(1 - exp(-1), 2), 0.63); assert 1 - exp(-5) > 0.99
Vth = 12 * 30 / 50; Rth = par(20, 30); eq("Vth rc", Vth, 7.2); eq("Rth rc", Rth, 12); tau = Rth * 1000 * 220e-6; eq("tau2", tau, 2.64); eq("t5", sf(-tau * log(1 - 5 / 7.2)), 3.13)

# inductors
eq("Ifin", 12 / 120, 0.10); eq("tauL", 0.48 / 120, 0.004); eq("tclose", sf(4.0 * log(2), 2), 2.8); eq("EL", 0.5 * 0.48 * 0.01, 2.4e-3)
eq("spike", 0.48 * 0.10 / 1e-6, 48000, 1e-6); eq("diode", 12 + 0.7, 12.7)

# spot the error
V, _ = nodal([("s", "o", 6), ("o", 0, 3), ("o", 0, 4)], [("s", 0, 12)])
eq("se Vth", 12 * 3 / 9, 4); eq("se Rth", par(6, 3), 2); eq("se wrong", sf(4 / 13, 2), 0.31); eq("se right", sf(V["o"] / 4, 2), 0.67); eq("se lower", sf(par(3, 4)), 1.71); eq("se v", sf(V["o"]), 2.67)

# practice
eq("p1", 9 / 450, 0.020); eq("p1a", 0.02 * 150, 3); eq("p1b", 0.02 * 300, 6)
V, I = nodal([("p", "X", 2), ("q", "X", 2), ("X", 0, 3)], [("p", 0, 10), ("q", 0, 4)]); eq("p2 V", V["X"], 5.25); eq("p2 I1", I[0], 2.375); eq("p2 I2", I[1], -0.625); eq("p2 I3", V["X"] / 3, 1.75)
eq("p3", 24 * 2 / 8, 6); eq("p3R", par(6, 2), 1.5); eq("p3L", 6 * 4.5 / 6, 4.5)
V, _ = nodal([("s", "n", 12), ("n", 0, 4)], [("s", 0, 24)], [(0, "n", 2.0)]); eq("p4", V["n"], 12); eq("p4a", 2 * par(4, 12), 6); eq("p4b", 24 * 4 / 16, 6)
eq("p5", sf(2.5 * 100 / 123.5), 2.02); eq("p5R", par(47, 47), 23.5); eq("p5 pct", sf((1 - 100 / 123.5) * 100, 2), 19)
eq("p6", 2 / 0.010, 200); eq("p6P", 2 * 0.010, 0.020)
eq("p7s", sf(par(47, 33)), 19.4); eq("p7p", 47 + 33, 80); eq("p7E", 0.5 * 80e-6 * 100, 4.0e-3)
eq("p8", sf(12 * exp(-3 / 2.2)), 3.07); eq("p8t", sf(2.2 * log(12)), 5.47)
eq("p9v", 0.020 * 3 / 0.005, 12); eq("p9E", 0.5 * 0.02 * 9, 0.09)

# exam practice
eq("e2R", par(220, 330), 132); eq("e2I", sf(9 / 232 * 1000), 38.8); eq("e2V", sf(9 / 232 * 132), 5.12)
V, I = nodal([("s", "A", 1), ("A", 0, 4)], [("s", 0, 15)], [("A", 0, 3.0)]); eq("e3 V", V["A"], 9.6); eq("e3 I1", I[0], 5.4); eq("e3 I4", V["A"] / 4, 2.4); eq("e3 P", V["A"] * 3, 28.8)
Vt, Rt = solve([[1, -0.08], [1, -0.03]], [8, 9]); eq("e4 V", Vt, 9.6); eq("e4 R", Rt, 20); eq("e4 P", sf(9.6 ** 2 / 80), 1.15)
eq("e5 tau", 100e3 * 470e-6, 47); eq("e5 t", sf(47 * log(3)), 51.6); eq("e5 E", sf(0.5 * 470e-6 * 36 * 1000), 8.46); eq("e5 R", sf(30 / (470e-6 * log(3)) / 1000), 58.1)
eq("e5 56", sf(56e3 * 470e-6 * log(3)), 28.9); eq("e5 62", sf(62e3 * 470e-6 * log(3)), 32.0)
eq("e6 I", 9 / 180, 0.05); eq("e6 tau", 0.36 / 180, 0.002); eq("e6 t", sf(-2 * log(0.3)), 2.41); eq("e6 fall", sf(2 * log(5)), 3.22)
V, I = nodal([("p", "a", 1.0), ("q", "a", 0.5), ("a", 0, 5.0)], [("p", 0, 9), ("q", 0, 7)]); eq("e7 V", sf(V["a"]), 7.19); eq("e7 I1", sf(I[0]), 1.81); eq("e7 I2", I[1], -0.375); eq("e7 circ", sf(2 / 1.5), 1.33)
eq("e7 Vth", sf(9 - 2 / 1.5), 7.67); eq("e7 Rth", sf(par(1, 0.5)), 0.333); eq("e7 back", (9 - 2 / 1.5) * 5 / (5 + par(1, 0.5)), V["a"])
eq("e8", 24 ** 2 / 1200, 0.48); eq("e8b", 24 ** 2 / 2400, 0.24)

# stretch: bridge with a 10 kOhm meter
V, _ = nodal([("s", "l", 1.0), ("l", 0, 1.0), ("s", "r", 1.0), ("r", 0, 1.1), ("r", "l", 10)], [("s", 0, 10)])
eq("br Vr", sf(10 * 1.1 / 2.1, 4), 5.238); eq("br Vth", sf(10 * 1.1 / 2.1 - 5), 0.238); Rth = par(1, 1) + par(1, 1.1); eq("br Rth", sf(Rth), 1.02); eq("br R2", sf(par(1, 1.1)), 0.524)
eq("br I", sf((V["r"] - V["l"]) / 10 * 1000), 21.6)
eq("s2 V", 1800 / 500, 3.6); eq("s2 E0", 0.5 * 200e-6 * 81, 8.1e-3); eq("s2 E1", 0.5 * 500e-6 * 3.6 ** 2, 3.24e-3); eq("s2 lost", 8.1 - 3.24, 4.86)

# quiz
eq("q4", 4 / 5, 0.8); eq("q7", sf(exp(-1), 2), 0.37)
# practice: the same circuit by loop currents
Ia, Ib = solve([[5, -3], [3, -5]], [10, 4]); eq("loop a", Ia, 2.375); eq("loop b", Ib, 0.625); eq("loop load", Ia - Ib, 1.75)
# RL proof: step the coil equation and compare with the closed form
i, dt = 0.0, 1e-7
for _ in range(40000): i += (12 - i * 120) / 0.48 * dt
eq("RL step", i, 0.1 * (1 - exp(-1)), 1e-5)
print("ok")
