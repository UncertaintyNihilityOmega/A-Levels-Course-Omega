# checks/eng.design.py: recomputes every number in the chapter
from math import isclose, pi, exp
from statistics import NormalDist

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def r(x, d=0): return round(x + 1e-12, d)
Z = NormalDist().cdf
g = 9.81

# warm-up
eq("w1 upper", 30 + 0.2, 30.2); assert 30.25 > 30.2
eq("w3", r(1 - Z(1.96), 3), 0.025)
eq("morph", 3 ** 4, 81)

# percentile z values
for p, z in ((0.05, -1.645), (0.95, 1.645)): eq("z", r(NormalDist().inv_cdf(p), 3), z)
eq("z99", r(NormalDist().inv_cdf(0.99), 3), 2.326)

# tipping
rest, over = 40 * g * 0.300, 600 * 0.050
eq("rest", r(rest), 118); eq("over", over, 30); assert rest > over
rest2, over2 = 40 * g * 0.225, 600 * 0.125
eq("rest2", r(rest2, 1), 88.3); eq("over2", over2, 75); eq("ratio", r(rest2 / over2, 2), 1.18); eq("ratio long", r(rest / over, 1), 3.9)
eq("tip load", r(rest / 0.05, -1), 2350)

# desk height
lo_e, hi_e = 1000 - 1.645 * 45, 1090 + 1.645 * 50
eq("lo elbow", r(lo_e), 926); eq("lo surf", r(lo_e + 25 - 75), 876)
eq("hi elbow", r(hi_e), 1172); eq("hi surf", r(hi_e + 25 - 75), 1122)
eq("travel", 1130 - 870, 260)
eq("below", r((920 - 1000) / 45, 2), -1.78); eq("below p", r(100 * Z((920 - 1000) / 45), 1), 3.8)

# doorway
h = 1760 + 2.326 * 70 + 25
eq("door", r(h), 1948); eq("door z", r((1875 - 1760) / 70, 2), 1.64); eq("door p", r(1 - Z((1875 - 1760) / 70), 3), 0.050)
eq("male 95", r(1760 + 1.645 * 70), 1875)
eq("travel2", 1130 - 720, 410)

# drill moment
eq("drill 80", r(1.6 * g * 0.08, 2), 1.26); eq("drill 20", r(1.6 * g * 0.02, 2), 0.31)

# screw
m = 25 + 100
F = lambda l: m * g * l / (0.30 * 2 * pi * 0.120)
eq("F4", r(F(0.004), 1), 21.7); eq("F6", r(F(0.006), 1), 32.5); eq("F8", r(F(0.008), 1), 43.4)
eq("turns4", 260 / 4, 65); eq("turns6", int(r(260 / 6)), 43); eq("turns8", 260 / 8, 32.5)
eq("energy", r(m * g * 0.26 / 0.30), 1063)
assert F(0.006) <= 40 and 260 / 6 < 45 and 260 / 4 > 45 and F(0.008) > 40

# matrix
W = [8, 6, 7, 4]; S = {"A": [5, 1, 4, 5], "B": [3, 4, 4, 4], "C": [1, 5, 3, 2]}
T = lambda w: {k: sum(a * b for a, b in zip(w, s)) for k, s in S.items()}
t = T(W); eq("A", t["A"], 94); eq("B", t["B"], 92); eq("C", t["C"], 67); eq("max", 5 * sum(W), 125)
eq("tie ease", r((94 - 92) / (4 - 1), 2), 0.67); eq("A7", T([8, 7, 7, 4])["A"], 95); eq("B7", T([8, 7, 7, 4])["B"], 96)
eq("tie cost", (94 - 92) / (3 - 5), -1); t7 = T([7, 6, 7, 4]); eq("tie7", t7["A"], t7["B"]); t6 = T([6, 6, 7, 4]); assert t6["B"] > t6["A"] > t6["C"]

# critical path
def cpa(net):
    es, ef = {}, {}
    for k, (d, p) in net.items():
        es[k] = max([ef[q] for q in p] or [0]); ef[k] = es[k] + d
    Tm = max(ef.values()); ls, lf = {}, {}
    for k in reversed(list(net)):
        lf[k] = min([ls[q] for q, (_, p) in net.items() if k in p] or [Tm]); ls[k] = lf[k] - net[k][0]
    return es, ef, ls, lf, Tm
net = {"A": (3, ""), "B": (2, "A"), "C": (4, "B"), "D": (6, "B"), "E": (3, "C"), "F": (4, "ED"), "G": (2, "E"), "H": (3, "FG")}
es, ef, ls, lf, Tm = cpa(net)
eq("T", Tm, 19)
for k, a, b, c, d in (("A", 0, 3, 0, 3), ("B", 3, 5, 3, 5), ("C", 5, 9, 5, 9), ("D", 5, 11, 6, 12), ("E", 9, 12, 9, 12), ("F", 12, 16, 12, 16), ("G", 12, 14, 14, 16), ("H", 16, 19, 16, 19)):
    assert (es[k], ef[k], ls[k], lf[k]) == (a, b, c, d), k
assert [k for k in net if es[k] == ls[k]] == list("ABCEFH")
net2 = dict(net, D=(8, "B")); es, ef, ls, lf, Tm = cpa(net2); eq("T2", Tm, 20); assert [k for k in net if es[k] == ls[k]] == list("ABDFH")

# six sigma
four = 1e6 * (1 - Z(4 - 1.5)); six = 1e6 * (1 - Z(6 - 1.5))
eq("four", r(four, -1), 6210); eq("six", r(six, 1), 3.4); eq("holes4", 2 * 6210, 12420); eq("holes4 sf", r(12420, -2), 12400); eq("holes6", r(2 * 3.4, 1), 6.8)

# design right
eq("dr creation", 2027 + 15, 2042); eq("dr sale", 2029 + 10, 2039)

# spot the error
eq("reach", r(720 - 1.645 * 35), 662)

# practice
eq("hip", r(390 + 1.645 * 30), 439); assert 439 + 25 <= 465
P, Q = [5, 2, 3], [3, 5, 4]; w = [4, 3, 2]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
eq("P", dot(w, P), 32); eq("Q", dot(w, Q), 35); eq("tie", (35 - 32) / (5 - 3), 1.5)
es, ef, ls, lf, Tm = cpa({"P": (2, ""), "Q": (5, "P"), "R": (3, "P"), "S": (4, "QR")}); eq("pT", Tm, 11); eq("pR float", ls["R"] - es["R"], 2)

# exam practice
eq("rack", 4 * 25, 100)
eq("rail reach", r(1900 - 1.645 * 80), 1768); eq("rail head", r(1760 + 1.645 * 70), 1875)
X, Y, w = [4, 2, 5], [3, 5, 3], [6, 8, 5]
eq("X", dot(w, X), 65); eq("Y", dot(w, Y), 73); eq("dur tie", (73 - 65) / (5 - 3), 4); eq("cost tie", r((73 - 65) / (2 - 5), 2), -2.67)
eq("cost w", r(8 - 8 / 3, 2), 5.33); assert dot([6, 5, 5], X) > dot([6, 5, 5], Y)
es, ef, ls, lf, Tm = cpa({"A": (4, ""), "B": (3, "A"), "C": (6, "A"), "D": (2, "BC"), "E": (5, "B")}); eq("eT", Tm, 12); eq("eB", ls["B"] - es["B"], 0)
eq("eB late", cpa({"A": (4, ""), "B": (5, "A"), "C": (6, "A"), "D": (2, "BC"), "E": (5, "B")})[4], 14)
eq("renew", 2027 + 4, 2031); eq("expiry", 2027 + 20, 2047); eq("x dr", min(2026 + 15, 2028 + 10), 2038)

# stretch
F_ = lambda a, mu, sd: Z((a - mu) / sd)
fa = F_(1070, 1000, 45) - F_(1020, 1000, 45); ma = F_(1070, 1090, 50) - F_(1020, 1090, 50)
eq("bench", 1045 - 50, 995); eq("fa", r(fa, 3), 0.268); eq("ma", r(ma, 3), 0.264); eq("avg", r((fa + ma) / 2, 3), 0.266)
fb = F_(1180, 1000, 45) - F_(920, 1000, 45); mb = F_(1180, 1090, 50) - F_(920, 1090, 50)
eq("fb", r(fb, 3), 0.962); eq("mb", r(mb, 3), 0.964); eq("avgb", r((fb + mb) / 2, 3), 0.963)
for wc in range(11):
    for we in range(11):
        t = T([wc, we, 7, 4])
        eq("A-B", t["A"] - t["B"], 2 * wc - 3 * we + 4); eq("C-A", t["C"] - t["A"], -4 * wc + 4 * we - 19); eq("C-B", t["C"] - t["B"], -2 * wc + we - 15)
        assert t["C"] < t["B"]
assert T([0, 8, 7, 4])["C"] > T([0, 8, 7, 4])["A"]
eq("dmaic", 50000 * 6200 / 1e6, 310)
# feasibility lamp, bike light practice
eq("margin", 24 - 9.50 - 1.50, 13); eq("be lamp", 1040 / 13, 80); eq("profit 150", 150 * 13 - 1040, 910); eq("loss 60", 1040 - 60 * 13, 260)
eq("bike 500", 500 * (12 - 7) - 3000, -500); eq("bike be", 3000 / (12 - 7), 600)
print("ok")
