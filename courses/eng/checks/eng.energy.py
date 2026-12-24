# checks/eng.energy.py: recomputes every number in the chapter
from math import pi, isclose, sqrt
from decimal import Decimal, ROUND_HALF_UP

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):   # half-up rounding to n significant figures
    d = Decimal(repr(round(x, 12)))
    return float(d.quantize(Decimal(1).scaleb(d.adjusted() - n + 1), rounding=ROUND_HALF_UP))

g, H = 9.81, 8760
# warm-up
eq("kettle", 3000 * 120 / 1000, 360); eq("eff", 400 / 500, 0.8); eq("mgh", sf(200 * g * 30 / 1000), 58.9)
# capacity
E = 1.3 * 0.40 * H; eq("farm", round(E), 4555); eq("TWh", sf(E / 1000, 2), 4.6); eq("homes", sf(4.56e9 / 2700 / 1e6, 2), 1.7); eq("avg", 1.3 * 0.4, 0.52, 1e-12)
# UK 2025 mix
total = 293.6
eq("renew", 153.0 / total * 100, 52.1, 0.05); eq("lowc", (35.9 + 153.0) / total * 100, 64.3, 0.05)
eq("bio share", round(41.0 / total * 100, 1), 14.0); eq("hydro share", round(5.4 / total * 100, 1), 1.8); eq("solar share", 20.1 / total * 100, 6.9, 0.06)
eq("rest", 100 - 31.8 - 29.5 - 14.0 - 12.2 - 6.9 - 1.8, 3.8, 1e-9)
eq("wind of all energy", round(29.5 / 5), 6)
# wind
A = pi * 60**2; eq("A", sf(A, 4), 11310)
P = lambda v, cp=0.45, A=A: 0.5 * 1.2 * A * v**3 * cp
eq("P8", sf(P(8) / 1e6), 1.56); eq("P16", sf(P(16) / 1e6), 12.5); eq("x8", P(16) / P(8), 8, 1e-9)
eq("rated v", sf((5e6 / (0.5 * 1.2 * A * 0.45)) ** (1 / 3)), 11.8); eq("plot k", round(0.5 * 1.2 * A * 0.45 / 1e6, 7), 0.0030536, 1e-7)
eq("plot 11.79", sf(0.0030536 * 11.79**3), 5.0, 0.011)
assert 1025 / 1.2 > 800
# Betz
cp = lambda a: 0.5 * (1 + a) * (1 - a * a)
eq("betz", cp(1 / 3), 16 / 27, 1e-12); assert max(cp(i / 1000) for i in range(1001)) <= 16 / 27 + 1e-12; eq("59.3", round(1600 / 27, 1), 59.3)
# hydro
Ph = 0.85 * 1000 * g * 2.5 * 40; eq("hydro", sf(Ph / 1000), 834); eq("hydro E", sf(Ph / 1e6 * 0.5 * H), 3650); eq("same wind", sf((Ph / (0.5 * 1.2 * A * 0.45)) ** (1 / 3), 2), 6.5)
# solar roof
kwp = 0.20 * 1000 * 16 * 1.7 / 1000; eq("kWp", kwp, 5.44, 1e-9); E = kwp * 900; eq("pv E", E, 4896, 1e-6); eq("LF", sf(E / (kwp * H) * 100), 10.3)
c = E * 0.144; eq("pv C", sf(c), 705); eq("payback", sf(4500 / c, 2), 6.4); eq("payback gas", sf(4500 / (E * 0.40), 2), 2.3)
# land
area = 35 * 120**2; eq("area", area, 504000); eq("wind land", sf(2e6 / area, 2), 4.0); eq("solar land", 110 * 0.2 * 0.4, 8.8, 1e-9)
# cost
def lcoe(cap, om, lf, fuel=0):
    E = 100 * lf * H; return E, 0.09 * cap + om, (0.09 * cap + om) * 1e6 / E, (0.09 * cap + om) * 1e6 / E + fuel
E, cost, per, tot = lcoe(130, 3, 0.38); eq("wind E", round(E, -2), 332900); eq("wind cost", cost, 14.7); eq("wind per", round(per), 44)
E, cost, per, tot = lcoe(70, 2, 0.5, 60); eq("gas E", E, 438000); eq("gas fixed", cost, 8.3); eq("gas per", round(per), 19); eq("gas tot", round(tot), 79)
E, cost, per, tot = lcoe(70, 2, 0.1, 60); eq("gas10 E", E, 87600); eq("gas10 per", round(per), 95); eq("gas10 tot", round(tot), 155)
# grid
for V, I, loss, pc in ((400e3, 500, 1.25, 0.6), (40e3, 5000, 125, 63)):
    i = 200e6 / V; eq("I", i, I); eq("loss", i * i * 5 / 1e6, loss); eq("pc", sf(i * i * 5 / 200e6 * 100, 1 if pc < 1 else 2), pc)
rocof = lambda dP, E: dP * 50 / (2 * E)
eq("rocof", rocof(1.2e9, 120e9), 0.25); eq("t", 0.5 / 0.25, 2); eq("rocof60", rocof(1.2e9, 60e9), 0.5)
assert 737 + 244 + 210 > 1000
# pumped hydro
E = 0.9 * 1000 * 7.0e6 * g * 500; eq("PH J", sf(E), 3.09e13, 1e6); eq("PH GWh", sf(E / 3.6e12, 2), 8.6)
Q = 1.7e9 / (0.9 * 1000 * g * 500); eq("PH Q", sf(Q), 385); eq("PH t", sf(7.0e6 / Q), 18200); eq("PH h", sf(7.0e6 / Q / 3600, 2), 5.0)
eq("C rate", sf(5 / 13.5, 2), 0.37); eq("hours", sf(13.5 / 5, 2), 2.7)
eq("H2", sf(0.65 * 0.55, 2), 0.36); eq("tank MJ", sf(200 * 4180 * 40 / 1e6), 33.4); eq("tank kWh", sf(200 * 4180 * 40 / 3.6e6, 2), 9.3)
# example day
d = [28, 26, 25, 25, 26, 29, 33, 38, 40, 39, 38, 37, 37, 36, 36, 37, 40, 44, 45, 43, 40, 37, 33, 30]
mean = sum(d) / 24; eq("mean", sf(mean), 35.1)
up = sum(max(0, x - mean) for x in d); down = sum(max(0, mean - x) for x in d); eq("balance", up, down, 1e-9); eq("GWh", sf(up, 2), 61)
assert 9.5 < max(d) - mean < 10.5 and 9.5 < mean - min(d) < 10.5
eq("in", sf(up / 0.8, 2), 76)
# windless evening
E = 8 * 4; cap = E / (0.9 * 0.9); eq("E", E, 32); eq("cap", sf(cap), 39.5); eq("stores", sf(cap / 9, 2), 4.4); eq("homes bat", sf(32e6 / 13.5 / 1e6, 2), 2.4)
# beam
I = 8503e4 * 210 / 12; eq("I", sf(I, 4), 1.488e9); d_ = (I * 12 / 200) ** (1 / 3); eq("d", sf(d_), 447)
m = 0.2 * d_ / 1000 * 650; eq("glulam m", sf(m), 58.1); eq("steel kg", sf(51.3e-4 * 7850), 40.3)
cs, cg = 40.3 * 2.45, m * 0.512; eq("steel C", sf(cs), 98.7); eq("glulam C", sf(cg), 29.7); eq("30%", round(cg / cs * 100, -1), 30); eq("48%", round(cg / (40.3 * 1.55) * 100), 48)
eq("6 m steel", sf(6 * cs), 592); eq("6 m glulam", sf(6 * cg), 178)
# heat pump vs boiler
gas = 12000 / 0.9; eq("gas", round(gas), 13333); eq("gas C", round(gas * 0.183), 2440); eq("elec", 12000 / 3, 4000); eq("hp C", 4000 * 0.144, 576, 1e-9)
eq("saving", round(gas * 0.183 - 576), 1864); eq("76%", round((gas * 0.183 - 576) / (gas * 0.183) * 100), 76); eq("gas cost", round(gas * 0.07), 933); eq("hp cost", 4000 * 0.25, 1000)
# kettle
emb = 0.5 * 2.0 + 0.4 * 3.5; eq("emb", emb, 2.4, 1e-9); use = 0.1 * 1500 * 5; eq("kWh", use, 750, 1e-9); eq("use C", use * 0.144, 108, 1e-9)
tot = emb + 1 + use * 0.144 + 0.2; eq("tot", tot, 111.6, 1e-9); eq("97", round(use * 0.144 / tot * 100), 97)
# aluminium
s = (200 - 10) * 1000; eq("al", s, 190000); eq("MWh", sf(s / 3.6 / 1000), 52.8); eq("homes", round(s / 3.6 / 2700, -1), 20); eq("95", (200 - 10) / 200, 0.95)
# demand response
eq("ev GW", 2e6 * 7 / 1e6, 14); eq("ev GWh", 2e6 * 10 / 1e6, 20); eq("ev spread", sf(20 / 7, 2), 2.9); eq("third", round(14 / 40 * 3), 1)
eq("lcoe", round((0.09 * 2.4e6 + 60000) / 5000), 55); eq("ev2", 500000 * 12 / 1e6 / 6, 1.0)
# sensitivity
eq("half use", 108 / 2, 54); assert 54 / 2.4 > 20; eq("half plastic", 0.4 * 3.5 / 2, 0.7, 1e-9)
# cups
eq("break even", 900 / (35 - 15), 45); per = (900 + 15 * 200) / 200; eq("per", per, 19.5); eq("44", round((1 - per / 35) * 100), 44)
# spot the error
eq("bad", 2 * H, 17520); eq("bad homes", sf(17520e3 / 2700), 6490); E = 2 * 0.3 * H; eq("good", E, 5256, 1e-9); eq("good homes", sf(E * 1000 / 2700), 1950); eq("308", round(2700e3 / H), 308)
# practice
eq("p LF", sf(52000 / (50 * H) * 100), 11.9); eq("p nuc", sf(35.9e6 / (0.64 * H), 2), 6400)
At = pi * 8**2; Pt = 0.5 * 1025 * At * 2.5**3 * 0.4; eq("tidal", sf(Pt / 1000), 644); eq("tidal half", sf(Pt / 8000), 80.5)
eq("pv", 0.2 * 600 * 30, 3600); eq("c", 50 / 100, 0.5); eq("bat in", 13.5 / 0.9, 15, 1e-9); eq("h2 in", sf(1 / (0.65 * 0.55), 2), 2.8)
eq("ply", sf(1.2 * 0.681, 2), 0.82); eq("saved", sf(3 * 1.55 - 1.2 * 0.681), 3.83)
# exam practice
A8 = pi * 40**2; eq("A80", sf(A8, 4), 5027); P9 = 0.5 * 1.2 * A8 * 9**3 * 0.42; eq("P9", sf(P9 / 1000), 923); eq("fac", sf((6 / 9) ** 3), 0.296); eq("P6", sf(P9 * (6 / 9) ** 3 / 1000), 274)
for V, I, loss in ((132e3, 909, 6.61), (33e3, 3636, 106)):
    i = 120e6 / V; eq("xI", round(i), I); eq("xloss", sf(i * i * 8 / 1e6), loss)
eq("x rocof", rocof(1.8e9, 150e9), 0.30, 1e-12); eq("x t", sf(0.8 / 0.30, 2), 2.7)
eq("bat", sf(250 / 0.88), 284); eq("ph in", sf(250 / 0.75), 333); eq("V", sf(250 * 3.6e9 / (0.9 * 1000 * g * 200)), 5.10e5)
oil = 15000 / 0.85; hp = 15000 / 2.8; eq("oil", round(oil), 17647); eq("oil C", round(oil * 0.27), 4765); eq("hp", round(hp), 5357); eq("hp C", round(hp * 0.144), 771)
sv = oil * 0.27 - hp * 0.144; eq("sv", round(sv), 3993); eq("pb", sf(1500 / sv, 2), 0.38); assert 4 < 12 * 1500 / sv < 5
old = 0.12 * 1.0 * 1000 + 30; new = 0.06 * 3.0 * 1000 + 20; eq("old", old, 150, 1e-9); eq("new", new, 200, 1e-9); eq("33", round((new / old - 1) * 100), 33)
# stretch
eq("wind day", 900 * 14, 12600); eq("demand day", 400 * 24, 9600); eq("stored", round(4000 / sqrt(0.85)), 4339); eq("input", round(4000 / 0.85), 4706); eq("charge", round(4000 / 0.85 / 14), 336)
w1 = 7 * 10 / 40; eq("w1", w1, 1.75); eq("rpm1", sf(w1 * 60 / (2 * pi)), 16.7); w2 = 7 * 6 / 40; eq("w2", w2, 1.05, 1e-12); eq("rpm2", sf(w2 * 60 / (2 * pi)), 10.0)
Pb = 0.5 * 1.2 * A8 * 1000 * 0.48; eq("Pb", sf(Pb / 1e6), 1.45); eq("T", sf(Pb / w1 / 1000), 827)
# quiz
eq("q1", 200 * 0.35, 70, 1e-9); eq("q2", (10 / 5) ** 3, 8); eq("q6", 2 / 8, 0.25)
# FIX (reader): home batteries compared with the energy delivered
eq("batteries", sf(32e6 / 13.5, 2), 2400000.0)
print("ok")
