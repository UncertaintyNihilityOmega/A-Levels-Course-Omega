# checks/eng.exam.design.py: recomputes every number in the chapter
from math import pi, sin, asin, isclose, ceil, radians

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

# facts arithmetic
eq("paper 1 seconds per mark", 90 * 60 / 80, 67.5)
eq("paper 2 writing minutes", 105 - 35, 70)
eq("shares of the two papers", 26.7 + 23.3, 50, 1e-9)

# drill efficiency
pin_ = 18 * 6.0
pout = 2 * pi * 300 * 2.5 / 60
eq("drill input", pin_, 108)
eq("drill output", sf(pout), 78.5)
eq("drill efficiency", sf(pout / pin_), 0.727)

# Q1 filament
area = pi * 0.875 ** 2
eq("filament area", sf(area, 4), 2.405)
length = 18600 / area
eq("filament length mm", sf(length), 7730)
eq("filament length m", sf(length / 1000), 7.73)
mass = 18.6 * 1.24
eq("bracket mass", sf(mass), 23.1)
eq("bracket cost", round(mass / 1000 * 22, 2), 0.51)

# Q2 bent tube
arc = 90 * radians(120)
eq("bend arc", round(arc, 1), 188.5)
eq("tube length", sf(250 + 180 + arc), 618)

# Q3 chord
r = (0.9 ** 2 + 0.3 ** 2) / (2 * 0.3)
eq("radius", r, 1.5, 1e-12)
theta = 2 * asin(0.9 / r)
eq("angle", sf(theta, 4), 1.287)
eq("roof arc", sf(r * theta), 1.93)

# Q4 faults
both = 0.040 * 0.015
eq("both", both, 0.0006, 1e-12)
neither = 0.96 * 0.985
eq("neither", neither, 0.9456, 1e-12)
eq("at least one", 1 - neither, 0.0544, 1e-12)
eq("faulty torches", 2500 * (1 - neither), 136, 1e-9)

# Q5 histogram
classes = [(100, 200, 0.12), (200, 250, 0.56), (250, 300, 0.80), (300, 400, 0.20)]
f = [round((b - a) * d, 9) for a, b, d in classes]
assert f == [12, 28, 40, 20] and sum(f) == 100
sfx = sum(fi * (a + b) / 2 for fi, (a, b, d) in zip(f, classes))
eq("sum fx", sfx, 26100)
eq("mean grip", sfx / sum(f), 261)

# Q6 winch
out = 18 * 9.81 * 2.4
inp = 24 * 4.5 * 6.0
eq("useful", sf(out), 424)
eq("input", inp, 648)
eq("winch efficiency", sf(out / inp), 0.654)

# Q7 gearbox
vr = 60 / 15 * 48 / 12
eq("VR", vr, 16)
eq("speed", 1200 / vr, 75)
eq("torque", 0.40 * vr * 0.80, 5.12, 1e-12)

# Q8 percentiles
lo, hi = 1090 - 1.645 * 55, 1090 + 1.645 * 55
eq("5th", lo, 999.5, 0.05)
eq("95th", hi, 1180.5, 0.05)
eq("bench low", round(lo - 100, -1), 900)
eq("bench high", round(hi - 100, -1), 1080)
eq("average bench", 1090 - 100, 990)

# winch sketch
eq("crank force", 200 * 40 / 200, 40)
# break-even
be = 6000 / (9.00 - 0.80)
eq("saving per part", 9.00 - 0.80, 8.2, 1e-12)
assert ceil(be) == 732

# flood alarm trace: three beeps
count = beeps = 0
while True:
    beeps += 1
    count += 1
    if count == 3:
        break
assert beeps == 3

# booklet
Q = 150 / 1000 / 60
eq("flow", Q, 0.0025, 1e-12)
ph = 1000 * 9.81 * Q * 6.0
pe = ph / 0.55
eq("hydraulic", sf(ph), 147)
eq("input power", sf(pe), 268)
eq("current", sf(pe / 48), 5.57)
usable = 0.80 * 48 * 20
eq("usable", usable, 768, 1e-9)
t = usable / pe
eq("time one pack", sf(t), 2.87)
assert t < 4 < 2 * t
eq("time two packs", round(2 * t, 1), 5.7)
eq("carried mass", 13.5 + 9.0, 22.5)
assert 13.5 + 9.0 <= 25 < 28
eq("float swing", round(2 * 150 * sin(radians(45))), 212)
print("ok")
