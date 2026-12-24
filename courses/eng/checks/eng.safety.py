# checks/eng.safety.py: recomputes every number in the chapter
from math import isclose, exp, log, sqrt

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3):
    return float(f"{x:.{n}g}")
def par(*rs):
    q = 1
    for r in rs: q *= 1 - r
    return 1 - q
def ser(*rs):
    p = 1
    for r in rs: p *= r
    return p

# warm-up
eq("w1", 0.1 * 0.2, 0.02); eq("w2", sf(log(2)), 0.693); eq("w3", 60 / 15, 4)
# risk matrix table
rows = [((3, 3), (2, 3)), ((4, 2), (2, 2)), ((3, 3), (1, 3)), ((3, 4), (1, 4))]
assert [a[0] * a[1] for a, _ in rows] == [9, 8, 9, 12] and [b[0] * b[1] for _, b in rows] == [6, 4, 3, 4]
assert max(b[0] * b[1] for _, b in rows) == 6
# bathtub points on the curve
f = lambda x: 0.8 + 3 * exp(-5 * x) + exp(3.2 * (x - 2.6))
for x, y in ((0.25, 1.66), (1.35, 0.82), (2.7, 2.18)):
    eq(f"bathtub {x}", round(f(x), 2), y, 0.02)
# pump
lam = 2.0e-5
eq("mtbf", 1 / lam, 50000, 1e-6); eq("x", sf(lam * 8760), 0.175); eq("R year", sf(exp(-lam * 8760)), 0.839)
t90 = -log(0.9) / lam
eq("t90", sf(t90), 5270); eq("approx", round(1 - lam * t90, 2), 0.89)
# LED drivers
lam = 4 / 76000
eq("lam", sf(lam), 5.26e-5, 1e-12); eq("mtbf", 1 / lam, 19000, 1e-6); eq("R2000", sf(exp(-2000 * lam)), 0.900)
eq("e1", sf(exp(-1)), 0.368)
# series with rates
l = (5 + 12 + 8) * 1e-6
eq("mtbf s", 1 / l, 40000, 1e-6); eq("R2000 s", sf(exp(-l * 2000)), 0.951); eq("worst", sf(exp(-12e-6 * 2000)), 0.976)
# tank controller
eq("series", sf(ser(0.98, 0.99, 0.95)), 0.922); eq("2 valves", sf(par(0.95, 0.95), 4), 0.9975)
eq("dup valve", sf(ser(0.98, 0.99, par(0.95, 0.95))), 0.968); eq("dup sensor", sf(ser(par(0.98, 0.98), 0.99, 0.95)), 0.940)
# common cause
eq("pumps", sf(0.98 * par(0.9, 0.9)), 0.970); eq("3 pumps", sf(0.98 * par(0.9, 0.9, 0.9)), 0.979)
# FMEA
assert [9 * 4 * 3, 8 * 3 * 5, 7 * 6 * 2, 6 * 2 * 4] == [108, 120, 84, 48] and 8 * 2 * 2 == 32 and 10 * 2 * 2 == 2 * 5 * 4 == 40
# fault tree
prot = par(0.02, 0.01)            # OR of failure probabilities
eq("prot", prot, 0.0298); eq("top", sf(0.05 * prot), 0.00149); eq("pipe", 0.05 * prot * 0.01, 1.49e-5, 1e-12)
assert round(0.05 * prot, 4) == 0.0015
# rope
eq("rope need", 5 * 3.5, 17.5); eq("factor", round(18 / 3.5, 1), 5.1); eq("12 kN", round(12 / 3.5, 1), 3.4)
# Hyatt
eq("30%", 0.60 / 2, 0.30)
# spot the error
eq("det", par(0.9, 0.9), 0.99); eq("sys", sf(0.99 * 0.95), 0.941)
# practice
eq("fan mtbf", 1 / 8e-6, 125000, 1e-6); eq("fan R", sf(exp(-0.08)), 0.923); eq("par3", par(0.7, 0.7, 0.7), 0.973)
assert 7 * 3 * 6 == 126
# exam practice
eq("sensor R", sf(exp(-4e-5 * 5000)), 0.819); eq("half", sf(log(2) / 4e-5), 17300)
eq("pair", par(0.92, 0.92), 0.9936); eq("sys4", sf(0.99 * 0.9936 * 0.97), 0.954); eq("triple", sf(par(0.92, 0.92, 0.92), 4), 0.9995)
eq("alarm", par(0.05, 0.01), 0.0595); eq("undetected", sf(0.02 * 0.0595), 0.00119)
# stretch
vote = lambda p: 3 * p**2 * (1 - p) + p**3
for p in (0.2, 0.5, 0.7, 0.9):
    eq("vote id", vote(p), 3 * p**2 - 2 * p**3)
    eq("factor", vote(p) - p, -p * (2 * p - 1) * (p - 1))
eq("vote", vote(0.9), 0.972); eq("series3", 0.9**3, 0.729)
u = 1 - sqrt(0.1)
eq("u", sf(u), 0.684); eq("t pair", sf(-log(u)), 0.380); eq("t one", sf(-log(0.9)), 0.105)
eq("ratio", round(log(u) / log(0.9), 1), 3.6)
# quiz
eq("quiz series", 0.8 * 0.8, 0.64); eq("quiz and", 0.1 * 0.2, 0.02); eq("quiz or", par(0.1, 0.2), 0.28)

# availability, cut sets, carbon and the gas-heater question
eq("A pump", sf(2000 / 2008, 4), 0.9960); eq("B pump", sf(800 / 802, 4), 0.9975); eq("2.5x", 2000 / 800, 2.5)
eq("better sensor", sf(0.05 * par(0.01, 0.01)), 0.000995); eq("prot2", par(0.01, 0.01), 0.0199)
eq("better inlet", sf(0.025 * 0.0298), 0.000745); eq("third", round(1 - 0.000995 / 0.00149, 1), 0.3)
eq("replace", 2 * 250 + 6 * 30, 680); eq("keep", 250 + 6 * 30, 430); eq("be", sf((680 - 430) / 3, 2), 83)
eq("heater alarm", par(0.04, 0.02), 0.0592); eq("heater", sf(0.03 * 0.0592), 0.00178)
eq("conv", sf(450 / 456), 0.987); eq("conv2", sf(450 / 452), 0.996); eq("gain", sf((450 / 452 - 450 / 456) * 4000, 2), 35)
eq("avail prac", sf(300 / 305), 0.984)

eq("chain", 4 * 8, 32)
# pump decision: standby pump found failed at a check; constant rate has no memory
eq("failed by 5000", sf(1 - exp(-2e-5 * 5000), 2), 0.095)
eq("no memory", exp(-2e-5 * 15000) / exp(-2e-5 * 10000), exp(-2e-5 * 5000))
# freight question (values for the question)
eq("sea kg", 4 * 10000 * 0.015, 600); eq("air kg", 4 * 10000 * 0.6, 24000); eq("saved", 24000 - 600, 23400)
print("ok")
