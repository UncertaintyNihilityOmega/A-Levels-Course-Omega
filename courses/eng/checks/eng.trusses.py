# checks/eng.trusses.py: every truss force in the chapter from one joint solver, plus the hand sums
from math import isclose, sin, cos, tan, atan, radians, degrees, hypot, sqrt, pi

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3):
    return float(f"{x:.{n}g}")

def truss(nodes, members, supports, loads):
    """nodes {name:(x,y)}; supports {name:'pin'|'roller'}; loads {name:(Fx,Fy)}. Member forces (tension +) and reactions."""
    names = list(nodes); unk = [("m", m) for m in members]
    for s, k in supports.items():
        if k == "pin": unk.append((0, s))
        unk.append((1, s))
    N = 2 * len(names); assert len(unk) == N, "m + r != 2j"
    A = [[0.0] * (N + 1) for _ in range(N)]
    for c, (k, v) in enumerate(unk):
        if k == "m":
            a, b = v; dx, dy = nodes[b][0] - nodes[a][0], nodes[b][1] - nodes[a][1]; L = hypot(dx, dy)
            for n, s in ((a, 1), (b, -1)):
                A[2 * names.index(n)][c] += s * dx / L; A[2 * names.index(n) + 1][c] += s * dy / L
        else: A[2 * names.index(v) + k][c] = 1
    for n, (fx, fy) in loads.items(): A[2 * names.index(n)][N] -= fx; A[2 * names.index(n) + 1][N] -= fy
    for i in range(N):
        p = max(range(i, N), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]
        assert abs(A[i][i]) > 1e-9, "mechanism"
        for r in range(N):
            if r != i and A[r][i]:
                f = A[r][i] / A[i][i]; A[r] = [u - f * w for u, w in zip(A[r], A[i])]
    x = [A[i][N] / A[i][i] for i in range(N)]
    F = {v: x[c] for c, (k, v) in enumerate(unk) if k == "m"}
    R = {s: [0.0, 0.0] for s in supports}
    for c, (k, v) in enumerate(unk):
        if k != "m": R[v][k] = x[c]
    return F, R
def table(F, want, tol=0.05):
    for m, v in want.items(): eq(m, F[m], v, tol)
P = {"A": "pin", "B": "roller"}

# warm-up
eq("w1", 10 * 1 / 4, 2.5); eq("w1b", 10 - 2.5, 7.5); eq("w3", 3 / 5, 0.6)

# counts
eq("square", 4 + 3, 7); eq("braced", 5 + 3, 2 * 4); eq("two panels", 9 + 3, 2 * 6)

# roof
roof = dict(A=(0, 0), C=(4, 0), B=(8, 0), D=(4, 3)); rm = ["AD", "DB", "AC", "CB", "CD"]
F, R = truss(roof, rm, P, {"D": (0, -12)}); table(F, {"AD": -10, "DB": -10, "AC": 8, "CB": 8, "CD": 0}, 1e-9); eq("R", R["A"][1], 6)
eq("rafter", hypot(4, 3), 5); eq("D check", 2 * 10 * 0.6, 12)
F, R = truss(roof, rm, P, {"D": (0, -12), "C": (0, -6)}); table(F, {"AD": -15, "AC": 12, "CD": 6}, 1e-9); eq("R2", R["A"][1], 9)

# zero-force truss
fink = dict(A=(0, 0), G=(2, 0), H=(4, 0), I=(6, 0), B=(8, 0), E=(2, 1.5), D=(4, 3), F=(6, 1.5))
F, R = truss(fink, ["AG", "GH", "HI", "IB", "AE", "ED", "DF", "FB", "GE", "HD", "IF", "EH", "FH"], P, {"D": (0, -12)})
for m in ("GE", "IF", "EH", "FH", "HD"): eq("zero " + m, F[m], 0)
table(F, {"AE": -10, "ED": -10, "FB": -10, "AG": 8, "HI": 8}, 1e-9)

# Warren footbridge
h = 2.6
war = dict(A=(0, 0), B=(3, 0), C=(6, 0), D=(9, 0), E=(12, 0), F=(1.5, h), G=(4.5, h), H=(7.5, h), I=(10.5, h))
wm = ["AB", "BC", "CD", "DE", "FG", "GH", "HI", "AF", "FB", "BG", "GC", "CH", "HD", "DI", "IE"]
F, R = truss(war, wm, {"A": "pin", "E": "roller"}, {j: (0, -12) for j in "BCD"})
eq("RA", R["A"][1], 18); eq("RE", R["E"][1], 18)
want = dict(AB=10.4, DE=10.4, BC=24.2, CD=24.2, FG=-20.8, HI=-20.8, GH=-27.7, AF=-20.8, IE=-20.8, FB=20.8, DI=20.8, BG=-6.93, HD=-6.93, GC=6.93, CH=6.93)
for m, v in want.items(): eq(m, sf(F[m]), v)
L = hypot(1.5, h); eq("diag", sf(L), 3.00); eq("sin", sf(h / L), 0.866); eq("cos", sf(1.5 / L), 0.500)
eq("C check", sf(2 * F["GC"] * h / L), 12.0)
eq("sec BC", (18 * 4.5 - 12 * 1.5) / h, F["BC"]); eq("63", 18 * 4.5 - 12 * 1.5, 63)
eq("sec GH", -(18 * 6 - 12 * 3) / h, F["GH"]); eq("72", 18 * 6 - 12 * 3, 72); eq("sec GC", (18 - 12) / (h / L), F["GC"])
eq("AF shear", sf(-F["AF"] * h / L), 18.0); eq("BG shear", sf(-F["BG"] * h / L), 6.0)

# redundant count and the buggy (superposition)
eq("red a", 15 + 3, 2 * 9); assert 16 + 3 > 2 * 9
Fb, Rb = truss(war, wm, {"A": "pin", "E": "roller"}, {"B": (0, -30)})
eq("bug RA", Rb["A"][1], 22.5); eq("bug RE", Rb["E"][1], 7.5); eq("bug AF", sf(Fb["AF"]), -26.0); eq("bug GC", sf(Fb["GC"]), -8.66)
Fa, Ra = truss(war, wm, {"A": "pin", "E": "roller"}, {"B": (0, -42), "C": (0, -12), "D": (0, -12)})
eq("sum AF", sf(Fa["AF"]), -46.8); eq("sum GC", sf(Fa["GC"]), -1.73); eq("superpose", Fa["GC"], F["GC"] + Fb["GC"]); assert abs(Fa["AF"]) > 2 * abs(F["AF"])

# wall truss
can =dict(A=(0, 1.5), B=(2, 1.5), C=(4, 1.5), D=(2, 0), E=(0, 0)); cm = ["AB", "BC", "CD", "BD", "AD", "ED"]; wp = {"A": "pin", "E": "pin"}
F, R = truss(can, cm, wp, {"C": (0, -10)})
for m, v in dict(AB=13.3, BC=13.3, CD=-16.7, AD=16.7, ED=-26.7).items(): eq(m, sf(F[m]), v)
eq("BD", F["BD"], 0); eq("HA", sf(R["A"][0]), -26.7); eq("HE", sf(R["E"][0]), 26.7)
eq("sec AB", 10 * 2 / 1.5, F["AB"]); eq("sec ED", -10 * 4 / 1.5, F["ED"]); eq("sec AD", 10 / 0.6, F["AD"])
eq("check h", sf(F["AB"] + 0.8 * F["AD"]), 26.7)

# layouts: claims made about Pratt and Howe
def layout(kind):
    bot = "ABCDEFG"; nodes = {c: (2 * i, 0) for i, c in enumerate(bot)}; mem = [bot[i] + bot[i + 1] for i in range(6)]
    top = "HIJKL"; nodes.update({c: (2 * (i + 1), 2.6) for i, c in enumerate(top)})
    mem += [top[i] + top[i + 1] for i in range(4)] + ["AH", "LG"] + [top[i] + bot[i + 1] for i in range(5)]
    mem += ["HC", "ID", "KD", "LE"] if kind == "pratt" else ["BI", "CJ", "JE", "KF"]
    return truss(nodes, mem, {"A": "pin", "G": "roller"}, {j: (0, -10) for j in "BCDEF"})
F, R = layout("pratt"); eq("pR", R["A"][1], 25)
assert all(F[m] > 0 for m in ("HC", "ID", "KD", "LE")) and F["IC"] < 0 and F["KE"] < 0 and abs(F["JD"]) < 1e-9
for m, v in dict(IJ=-34.6, ID=6.31, CD=30.8).items(): eq("e4 " + m, sf(F[m]), v)
eq("e4 len", sf(hypot(2, 2.6)), 3.28); eq("e4 top", -(25 * 6 - 10 * 4 - 10 * 2) / 2.6, F["IJ"]); eq("e4 bot", (25 * 4 - 10 * 2) / 2.6, F["CD"])
F, R = layout("howe")
assert all(F[m] < 0 for m in ("BI", "CJ", "JE", "KF")) and all(F[m] > 0 for m in ("HB", "IC", "JD", "KE", "LF"))

# sizing decision
Fbc = 18 * 4.5 - 12 * 1.5; Fbc = Fbc / 2.6 * 1000
eq("Fbc N", round(Fbc), 24231); eq("A", round(Fbc / 150), 162); eq("d12", round(pi * 36), 113); eq("d16", round(pi * 64), 201)
eq("pct", round(100 * (27692 / 24231 - 1)), 14); eq("ratio", sf(537 / (Fbc / 150), 2), 3.3); eq("stress", sf(27692 / 537, 2), 52)
for d, t, a in ((48, 3, 424), (60, 3, 537), (76, 3, 688)): eq("tube", round(pi * ((d / 2) ** 2 - (d / 2 - t) ** 2)), a)
assert 18 < 27.7 < 36

# A-frame
x = 0.6 * 1.2 / 1.8; eq("step", x, 0.4); RB = 700 * x / 1.2; eq("RB", sf(RB), 233); eq("RA", sf(700 - RB), 467)
T = RB * 0.6 / 1.2; eq("T", sf(T), 117); eq("pin", sf(hypot(T, RB)), 261); eq("233.3", sf(RB, 4), 233.3)
# moments about C on leg AC close
RA = 700 - RB; eq("AC about C", -0.6 * RA + 0.2 * 700 + 1.2 * T, 0)

# spot the error
F, R = truss(roof, rm, P, {"D": (0, -20)}); eq("se", sf(F["AD"]), -16.7); eq("seR", R["A"][1], 10)

# practice
eq("p1a", 11 + 3, 2 * 7); assert 8 + 3 > 10 and 4 + 3 < 8
F, R = truss(dict(A=(0, 0), B=(10, 0), D=(5, 5 * tan(radians(30)))), ["AD", "DB", "AB"], P, {"D": (0, -14)})
eq("p2 r", sf(F["AD"]), -14.0); eq("p2 t", sf(F["AB"]), 12.1)
pw = dict(A=(0, 0), B=(4, 0), C=(8, 0), D=(12, 0), E=(2, 3), F=(6, 3), G=(10, 3))
F, R = truss(pw, ["AB", "BC", "CD", "EF", "FG", "AE", "EB", "BF", "FC", "CG", "GD"], {"A": "pin", "D": "roller"}, {"B": (0, -9), "C": (0, -9)})
eq("p4 b", F["BC"], 12); eq("p4 t", F["EF"], -12); eq("p4 d", F["BF"], 0)
F, R = truss(dict(A=(0, 0), B=(6, 0), C=(3, 4)), ["AC", "BC", "AB"], P, {"C": (0, -24)}); table(F, {"AC": -15, "BC": -15, "AB": 9}, 1e-9)
eq("p6a", 162 / 1.5, 108); eq("p6b", 162 / 2.0, 81); eq("p7", 32000 / 160, 200)

# exam practice
F, R = truss(dict(A=(0, 0.9), C=(1.2, 0.9), E=(0, 0)), ["AC", "EC"], {"A": "pin", "E": "pin"}, {"C": (0, -4.5)})
eq("e2 s", F["EC"], -7.5); eq("e2 t", F["AC"], 6.0); eq("e2 L", hypot(1.2, 0.9), 1.5)
pr = dict(A=(0, 0), B=(3, 0), C=(6, 0), D=(9, 0), E=(12, 0), F=(3, 4), G=(6, 4), H=(9, 4))
F, R = truss(pr, ["AB", "BC", "CD", "DE", "FG", "GH", "AF", "HE", "BF", "CG", "DH", "FC", "HC"], {"A": "pin", "E": "roller"}, {j: (0, -20) for j in "BCD"})
table(F, dict(AF=-37.5, AB=22.5, BF=20, FC=12.5, FG=-30, CG=0), 1e-9); eq("e3 R", R["A"][1], 30)
F, R = truss(dict(A=(0, 0), B=(12, 0), D=(6, 4.5)), ["AD", "DB", "AB"], P, {"D": (0, -30)}); table(F, {"AD": -25, "AB": 20}, 1e-9)
eq("e5 A", sf(20000 / 150), 133); eq("e5 L", hypot(6, 4.5), 7.5)
F, R = truss(can, cm, wp, {"B": (0, -8), "C": (0, -8)})
for m, v in dict(CD=-13.3, BC=10.7, BD=-8, AB=10.7, AD=26.7, ED=-32).items(): eq("e6 " + m, sf(F[m]), v)
eq("e6 H", R["A"][0], -32); eq("e6 H2", R["E"][0], 32)
x = 0.8 * 1.6 / 2.4; eq("e7 x", sf(x), 0.533); RB = 600 * x / 1.6; eq("e7 RB", RB, 200); Tt = RB * 0.8 / (2.4 - 0.8); eq("e7 T", Tt, 100); eq("e7 pin", sf(hypot(Tt, RB)), 224)

# stretch 1: volume formula against the solver, and the best angle
for th in (25, 40, 60):
    a, P0 = 3.0, 10.0; nd = dict(A=(0, 0), B=(2 * a, 0), D=(a, a * tan(radians(th))))
    F, R = truss(nd, ["AD", "DB", "AB"], P, {"D": (0, -P0)})
    V = sum(abs(F[m]) * hypot(nd[m[1]][0] - nd[m[0]][0], nd[m[1]][1] - nd[m[0]][1]) for m in F)
    eq("s1 V", V, P0 * a * (tan(radians(th)) + 2 / tan(radians(th))))
eq("s1 th", round(degrees(atan(sqrt(2))), 1), 54.7)
# stretch 2
F, R = truss(can, cm, wp, {"C": (0, -1)})
for m, v in dict(AD=1.67, AB=1.33, CD=-1.67, ED=-2.67).items(): eq("s2 " + m, sf(F[m]), v)
lim = lambda cap: min(cap.get(m, 40 if f > 0 else 30) / abs(f) for m, f in F.items() if abs(f) > 1e-9)
eq("s2 Pmax", lim({}), 11.25); eq("s2 ED60", lim({"ED": 60}), 18.0); eq("s2 AD", 40 / F["AD"], 24); eq("s2 ED", 60 / abs(F["ED"]), 22.5)
print("ok")
