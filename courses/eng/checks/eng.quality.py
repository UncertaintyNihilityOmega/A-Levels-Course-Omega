# checks/eng.quality.py: recomputes every number in the chapter
import re
from math import isclose, sqrt, log, comb
from statistics import NormalDist
from pathlib import Path

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3):
    return float(f"{x:.{n}g}")
N = NormalDist()
def tails(mu, s, lo, hi):
    return N.cdf((lo - mu) / s), 1 - N.cdf((hi - mu) / s)
def out(mu, s, lo, hi):
    return sum(tails(mu, s, lo, hi))
def cp(s, lo, hi): return (hi - lo) / (6 * s)
def cpk(mu, s, lo, hi): return min(hi - mu, mu - lo) / (3 * s)

# warm-up
eq("w1", (54 - 50) / 2, 2); eq("w2", 6 / sqrt(9), 2)
# cost of quality
faults = 2000 * 0.01
eq("no action", faults * 35, 700)
eq("inspect", 2000 * 0.2 + 0.9 * faults * 4 + 0.1 * faults * 35, 542)
eq("fixture", 150 + 2000 * 0.001 * 35, 220)
# acceptance sampling
acc = lambda p: sum(comb(20, k) * p**k * (1 - p)**(20 - k) for k in (0, 1))
eq("acc 2%", sf(acc(0.02)), 0.940); eq("acc 10%", sf(acc(0.1)), 0.392)
# micrometer and vernier
eq("vernier", 34 + 17 * 0.02, 34.34); eq("mic", 12.5 + 23 * 0.01, 12.73); eq("mic zero", 12.73 - 0.02, 12.71)
# shaft
L, U, s = 24.980, 25.020, 0.007
lo, hi = tails(25.006, s, L, U)
eq("zU", (U - 25.006) / s, 2.00, 1e-6); eq("zL", sf((25.006 - L) / s), 3.71)
eq("above", round(hi, 4), 0.0228); eq("below", round(lo, 4), 0.0001); eq("total", round(lo + hi, 4), 0.0229)
eq("500 shafts", sf(500 * (lo + hi)), 11.4)
eq("centred z", sf(0.02 / s, 4), 2.857); eq("tail", round(tails(25, s, L, U)[1], 5), 0.00214); eq("centred pct", round(100 * out(25, s, L, U), 2), 0.43)
assert (lo + hi) / out(25, s, L, U) > 5
# resistors
eq("res pass", round(100 * (1 - out(101, 2, 95, 105)), 1), 97.6); eq("res rej", round(100 * out(101, 2, 95, 105), 1), 2.4)
eq("res centred", round(100 * out(100, 2, 95, 105), 1), 1.2)
# independent faults
p, q = out(25.006, s, L, U), 0.015
eq("both", sf(p * q), 0.000343); eq("atleast", sf(1 - (1 - p) * (1 - q)), 0.0375); eq("800", sf(800 * (1 - (1 - p) * (1 - q))), 30.0)
eq("p+q", sf(p + q), 0.0379); eq("box of 10", sf((1 - p)**10), 0.794)
# capability table
eq("0.67 z", sf(3 * 0.67), 2.01); eq("0.67 ppm", sf((1 - N.cdf(2.01)) * 1e6, 2), 22000)
eq("1.00 ppm", sf((1 - N.cdf(3)) * 1e6), 1350); eq("1.33 ppm", sf((1 - N.cdf(3.99)) * 1e6, 2), 33)
eq("1.67 ppm", sf((1 - N.cdf(5.01)) * 1e6, 1), 0.3)
eq("Cp", sf(cp(s, L, U)), 0.952); eq("Cpk", sf(cpk(25.006, s, L, U)), 0.667)
eq("sigma need", sf(0.04 / (6 * 1.33)), 0.00501)
eq("m2 Cp", sf(cp(0.004, L, U)), 1.67); eq("m2 Cpk", sf(cpk(25.016, 0.004, L, U)), 0.333)
eq("m2 oversize", round(1 - N.cdf(1), 3), 0.159); eq("m2 centred", sf(cpk(25, 0.004, L, U)), 1.67)
# control charts
eq("false alarm", round(2 * (1 - N.cdf(3)), 4), 0.0027); assert 365 < 1 / (2 * (1 - N.cdf(3))) < 375
eq("run", 2 * 0.5**7, 1 / 64)
eq("sem", s / sqrt(4), 0.0035); eq("UCL", 25 + 3 * s / 2, 25.0105); eq("LCL", 25 - 3 * s / 2, 24.9895)
means = [25.0025, 24.9970, 25.0010, 24.9955, 25.0120, 24.9985, 25.0020, 24.9980, 25.0015, 25.0030, 25.0025, 25.0050, 25.0045, 25.0070, 25.0085]
assert [i + 1 for i, m in enumerate(means) if m > 25.0105 or m < 24.9895] == [5]
assert all(m > 25 for m in means[8:]) and means[7] < 25 and len(means[8:]) == 7
assert all(L < m < U for m in means)
# the figure uses the same data
fig = Path(__file__).resolve().parent.parent.joinpath("data", "eng.quality.figs.py").read_text(encoding="utf-8")
chart = [float(v) for v in re.search(r"CHART = \[([^\]]+)\]", fig).group(1).split(",")]
for i, (m, v) in enumerate(zip(means, chart), 1):
    eq(f"chart {i}", 25 + v / 1000, m)
# detecting a shift
z = (25.0105 - 25.0055) / 0.0035
eq("shift z", round(z, 2), 1.43); eq("shift p", sf(1 - N.cdf(z)), 0.0766); assert round(1 / (1 - N.cdf(z))) == 13
assert (1 - N.cdf(z)) / (1 - N.cdf(3)) > 50
# production
T = 7.5 * 3600
eq("time", T, 27000); eq("takt", T / 240, 112.5); eq("cap", T / 90, 300); eq("takt2", T / 400, 67.5)
eq("two mills", 90 / 2, 45); assert int(T / 55) == 490 and 490 >= 400; eq("util", round(100 * 55 / 90), 61)
# costs
eq("be stand", sf(1200 / 4.5, 4), 266.7); eq("profit", 600 * 4.5 - 1200, 1500)
eq("c100", 1200 / 100 + 3.5, 15.5); eq("c1000", 1200 / 1000 + 3.5, 4.7)
eq("rev267", 267 * 8, 2136); eq("cost267", 1200 + 267 * 3.5, 2134.5)
save = 4.5 / 60 * 24
eq("save", save, 1.8); eq("be jig", 450 / save, 250); eq("jig net", 1000 * save - 450, 1350)
# spot the error
eq("wrong ucl", 40 + 3 * 0.6, 41.8); eq("wrong lcl", 40 - 1.8, 38.2); eq("sem9", 0.6 / 3, 0.2)
eq("ucl9", 40.6, 40 + 3 * 0.2); eq("lcl9", 39.4, 40 - 0.6); eq("five", (41 - 40) / 0.2, 5)
# practice
eq("bolt zU", (60.4 - 60.1) / 0.15, 2.0, 1e-9); eq("bolt zL", sf((60.1 - 59.7) / 0.15), 2.67)
eq("bolt pct", round(100 * out(60.1, 0.15, 59.7, 60.4), 2), 2.66)
eq("bolt cp", sf(cp(0.15, 59.7, 60.4)), 0.778); eq("bolt cpk", sf(cpk(60.1, 0.15, 59.7, 60.4)), 0.667)
h = 3 * 0.04 / sqrt(5)
eq("h", sf(h), 0.0537); eq("lo", round(8 - h, 3), 7.946); eq("hi", round(8 + h, 3), 8.054)
eq("takt lamps", 6 * 3600 / 180, 120); eq("mould", 3000 / (0.2 - 0.08), 25000)
# exam practice
eq("rod pct", sf(out(12.03, 0.02, 11.95, 12.09)), 0.00138); eq("rods", sf(10000 * out(12.03, 0.02, 11.95, 12.09)), 13.8)
eq("pk cp", cp(3, 322, 340), 1.0); eq("pk cpk", sf(cpk(330, 3, 322, 340)), 0.889); eq("pk sigma", sf(18 / (6 * 1.33)), 2.26); eq("mid", (322 + 340) / 2, 331)
h5 = 3 * 0.3 / sqrt(5)
eq("h5", sf(h5), 0.402); eq("ucl5", round(48 + h5, 2), 48.40); eq("lcl5", round(48 - h5, 2), 47.60)
eq("takt4", 7 * 3600 / 480, 52.5); eq("cap4", sf(25200 / 52, 4), 484.6)
eq("shelf save", 2 / 60 * 18, 0.6); eq("shelf be", 240 / 0.6, 400); eq("shelf net", 2000 * 0.6 - 240, 960)
a, b = out(20.010, 0.006, 19.985, 20.025), out(20.005, 0.006, 19.985, 20.025)
eq("sp a", sf(a), 0.00623); eq("sp b", sf(b, 2), 0.00086); eq("sp a n", sf(1e4 * a), 62.3); eq("sp b n", sf(1e4 * b, 2), 8.6)
eq("sp save", sf(2 * 1e4 * (a - b)), 107); eq("sp cpk", sf(cpk(20.005, 0.006, 19.985, 20.025)), 1.11)
eq("phi", round(N.cdf(0.02 / 0.006), 6), 0.999571)
# stretch
d = 0.02 + s**2 / 0.04 * log(4 / 0.6)
eq("d extra", sf(d - 0.02), 0.00232); eq("mu best", round(L + d, 4), 25.0023)
cost = lambda x: 0.6 * (1 - N.cdf((U - x) / s)) + 4 * N.cdf((L - x) / s)
assert cost(L + d) < min(cost(L + d - 2e-4), cost(L + d + 2e-4), cost(25.0))
eq("n4 p", sf(1 - N.cdf(1)), 0.159)
assert min(n for n in range(1, 30) if 1 - N.cdf(3 - sqrt(n)) >= 0.5 - 1e-12) == 9
# quiz
eq("quiz ucl", 10 + 3 * 0.2 / 2, 10.3); eq("quiz be", 900 / (9 - 6), 300)

eq("faults3000", sf(3000 * (1 - 0.98 * 0.99), 2), 89); eq("p3000", 1 - 0.98 * 0.99, 0.0298)
eq("mic prac", 8.47 - (-0.01), 8.48)
# automation, stock and product testing questions
eq("reorder eg", 40 * 5 + 100, 300); eq("auto be", round(90000 / (1.20 - 0.30)), 100000); assert 150000 > 100000; eq("reorder screws", 2000 * 4 + 1500, 9500)
print("ok")
