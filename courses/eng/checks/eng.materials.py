# checks/eng.materials.py: recomputes every number in the chapter
from math import pi, isclose, sqrt
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
from p4figs import steel, glass, area

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")

# warm-up and text
eq("w1", 300 / 2.0, 150)
eq("true stress at UTS", sf(410 * 1.17), 480)
eq("steel curve UTS", steel(0.17), 410); eq("steel curve break", steel(0.25), 310)

# tensile test example
A = pi * 10.0 ** 2 / 4
eq("A0", sf(A, 4), 78.54)
eq("stress 16.5", sf(16500 / A, 4), 210.1); eq("strain", 0.150 / 50.0, 0.003)
E = (16500 / A) / (0.150 / 50.0)
eq("E", sf(E / 1000), 70.0)
for p, x in ((5.5, 0.050), (11.0, 0.100)): eq("linear pts", x, 0.150 * p / 16.5)
eq("slope", 16.5 / 0.150, 110)
eq("offset mm", 0.002 * 50, 0.10); eq("meets", 110 * (0.300 - 0.10), 22.0, 1e-9)
eq("proof", sf(22000 / A), 280); eq("uts", sf(25900 / A), 330); eq("elong", sf((55.8 - 50) / 50 * 100), 11.6)

# resilience and toughness
eq("toughness rough", 0.5 * (275 + 410) * 0.25, 85.625); eq("85.6", sf(85.625), 85.6)
eq("glass area", sf(33 ** 2 / (2 * 70000), 2), 0.0078); eq("curve glass", area("glass"), 33 ** 2 / 140000, 1e-6)
assert 1e4 * 0.8 < 85.625 / (33 ** 2 / 140000) < 1.3e4
Um, Us = 275 ** 2 / (2 * 210000), 1200 ** 2 / (2 * 210000)
eq("Um", sf(Um), 0.180); eq("Us", sf(Us), 3.43)
eq("Vm", sf(20 / (Um * 1e6)), 1.11e-4); eq("Vs", sf(20 / (Us * 1e6)), 5.83e-6)
eq("mm", sf(20 / (Um * 1e6) * 7850), 0.872); eq("ms", sf(20 / (Us * 1e6) * 7850), 0.0458)
eq("one nineteenth", round(Us / Um), 19)

# tie rod
At = pi * 16.0 ** 2 / 4; s = 30000 / At
eq("At", sf(At, 4), 201.1); eq("s", sf(s), 149); eq("allow st", sf(275 / 1.5), 183); eq("allow al", sf(260 / 1.5), 173)
eq("ext st", sf(s * 1000 / 210000), 0.711); eq("ext al", sf(s * 1000 / 70000), 2.13)
assert s * 1000 / 210000 < 0.8 < s * 1000 / 70000
An = 30000 * 1000 / (70000 * 0.80)
eq("A need", sf(An), 536); eq("d need", round(sqrt(4 * An / pi)), 26)
eq("mass al", sf(2700 * An * 1e-6 * 1.0), 1.45); eq("mass st", sf(7850 * At * 1e-6), 1.58)

# rule of mixtures
Eg = 0.25 * 72 + 0.75 * 3.0
eq("E gfrp", Eg, 20.25); eq("E gfrp sf", sf(Eg + 1e-9), 20.3); eq("share", round(18 / Eg * 100), 89)
Et = 1 / (0.25 / 72 + 0.75 / 3.0); eq("Et", sf(Et), 3.95)

# spot the error
Aw, Ag = pi * 2.0 ** 2, pi * 1.0 ** 2
eq("A wrong", sf(Aw), 12.6); eq("s wrong", sf(250 / Aw), 19.9); eq("strain", sf(1.10 / 1500), 7.33e-4)
eq("E wrong", sf(250 / Aw / (1.10 / 1500) / 1000), 27.1)
eq("A right", sf(Ag), 3.14); eq("s right", sf(250 / Ag), 79.6); eq("E right", sf(250 / Ag / (1.10 / 1500) / 1000), 109)

# practice
eq("p2 A", sf(pi * 16), 50.3); eq("p2", sf(12000 / (pi * 16)), 239)
eq("p3", sf((49.4 - 40) / 40 * 100), 23.5)
eq("p4", sf(0.6 * 230 + 0.4 * 3.5), 139); eq("p4a", 0.6 * 230, 138)
eq("p5", sf(880 ** 2 / (2 * 114000)), 3.40)
eq("p8", 210 / 70, 3)

# exam practice
An2 = pi * 3.0 ** 2; sn = 1200 / An2
eq("e2 A", sf(An2), 28.3); eq("e2 s", sf(sn), 42.4); eq("e2 strain", sf(1.17 / 80), 0.0146); eq("e2 E", sf(sn / (1.17 / 80) / 1000), 2.90)
Vf = (100 - 3.5) / (230 - 3.5)
eq("e4 Vf", sf(Vf), 0.426); eq("e4 share", round(Vf * 230 / 100 * 100), 98)
sb = 20000 / (pi * 4.0 ** 2)
eq("e6 s", sf(sb), 398); assert sb > 355 and sb < 880
eq("e6 SF", sf(880 / sb), 2.21); eq("e6 ext", sf(sb * 40 / 114000), 0.140); eq("e6 s4", sf(sb, 4), 397.9)

# stretch and quiz
eq("I sandwich", 22 ** 3 - 20 ** 3, 2648); eq("ratio", round(2648 / 8), 331)
eq("quiz mix", 0.4 * 100 + 0.6 * 5, 43); eq("quiz no matrix", 0.4 * 100, 40)
print("ok")
