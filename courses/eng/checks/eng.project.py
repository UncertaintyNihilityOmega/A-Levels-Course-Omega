# checks/eng.project.py: recomputes every number in the guide
from math import isclose, log

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3):
    return float(f"{x:.{n}g}")

# cantilever rig: best line through the origin from the logbook readings
m = [0, 0.1, 0.2, 0.3, 0.4, 0.5]
d = [0, 2.5, 4.5, 6.5, 9.0, 11.0]
k = sum(a * b for a, b in zip(m, d)) / sum(a * a for a in m)      # mm per kg
eq("gradient", sf(k), 22.2)
I = 25.0 * 3.00**3 / 12
eq("I", I, 56.25)
E = 9.81 * 0.3**3 / (3 * I * 1e-12 * 0.02218)
eq("E", sf(E), 7.08e10, 1e6); eq("k used", sf(k, 4), 22.18)
terms = [0.1 / 25 * 100, 3 * 0.01 / 3 * 100, 3 * 1 / 300 * 100, 3]
eq("width", round(terms[0], 1), 0.4); eq("thick", round(terms[1], 1), 1.0); eq("length", round(terms[2], 1), 1.0)
eq("total", round(sum(terms), 1), 5.4); eq("abs", round(E * sum(terms) / 100 / 1e9), 4); eq("E rounded", round(E / 1e9), 71)
assert 71 - 4 <= 70 <= 71 + 4
eq("ruler thick", round(0.5 / 3 * 100), 17); eq("cubed", round(3 * 0.5 / 3 * 100), 50)
# theory deflection quoted in the introduction: 100 g on the rig
eq("intro", sf(0.1 * 9.81 * 300**3 / (3 * 70000 * I), 2), 2.2)
# ideas
eq("bridge", 12 / 0.080, 150)
eq("power", 1.2**2 / 10, 0.144)
eq("tau", sf(10 / log(30 / 20)), 24.7)

eq("matrix a", sum(w * s for w, s in zip([3, 3, 2, 2], [4, 5, 3, 4])), 41)
eq("matrix b", sum(w * s for w, s in zip([3, 3, 2, 2], [5, 2, 2, 3])), 31)
eq("pct 71", round((71 - 70) / 70 * 100, 1), 1.4); eq("pct 2.8", round((2.8 - 2.24) / 2.24 * 100), 25)
print("ok")
