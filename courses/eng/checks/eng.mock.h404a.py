# checks/eng.mock.h404a.py: recomputes every number of the Paper 1 mock and checks that the marks add up
# (part marks to question totals, questions to 80) and that at least 12 marks are mathematics.
import sys
from math import erf, sqrt, isclose
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data"))
from eng_mockcheck import chapter, check_marks, has

t = chapter("eng.mock.h404a")
qs = check_marks(t, [20, 20, 20, 20], 80)

g = 9.81
# Q1 (b): clear width for the 99th percentile; (c): lifting the deck
w = 670 + 2.326 * 45
assert round(w, 1) == 774.7 and round(w + 80, 1) == 854.7
assert round(670 + 2.326 * 45 + 40, 1) == 814.7          # the one-side slip named in the scheme
has(t, "774.7", "854.7", "**855 mm**", "814.7 mm")
Ep = 32 * g * (1.20 / 2)
assert round(Ep) == 188 and round(Ep, -1) == 190
Ein = 12 * 4.0 * 8.0
assert Ein == 384 and round(Ep / Ein, 2) == 0.49
assert round(Ep / 8.0, 1) == 23.5 and 12 * 4.0 == 48
has(t, "188", "384", "**49%**", "23.5 W and 48 W")

# Q2: gear train and energy
w2 = 120 * 60 / 12; w3 = w2 * 50 / 10
assert w2 == 600 and w3 == 3000 and (60 * 50) / (12 * 10) == 25
E = 1.6 * 90; s = 0.75 * E; secs = s / 0.20
assert isclose(E, 144) and isclose(s, 108) and isclose(secs, 540) and isclose(E / 0.20 / 60, 12)
has(t, "3000", "144", "108", "540", r"\mathbf{9.0}\) **minutes**", "gives 12 minutes")
assert 12 * 40000 == 480000 and 12 * 5 == 60

# Q3: potential divider (output across the fixed 10 kΩ) and battery life
dry = 5.0 * 10 / (40 + 10); wet = 5.0 * 10 / (5 + 10)
assert isclose(dry, 1.00) and round(wet, 2) == 3.33
assert round(5.0 * 40 / 50, 2) == 4.00 and round(5.0 * 5 / 15, 2) == 1.67   # swapped resistors
quiet = 0.50 * 24; pump = 220 * 6 * 5 / 3600; days = 2000 / (quiet + pump)
assert quiet == 12 and round(pump, 2) == 1.83 and round(days, 1) == 144.6
has(t, r"\mathbf{1.00}", r"\mathbf{3.33}", "4.00 V and 1.67 V", "1.83", "144.6", "**144 days**")

# Q4: process capability and fraction out of tolerance
usl, lsl, mu, sd = 10.05, 9.95, 10.01, 0.020
up, low = (usl - mu) / (3 * sd), (mu - lsl) / (3 * sd)
assert round(up, 3) == 0.667 and round(low, 2) == 1.00
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
p_hi, p_lo = 1 - Phi((usl - mu) / sd), Phi((lsl - mu) / sd)
assert round(p_hi, 4) == 0.0228 and round(p_lo, 4) == 0.0013 and round(p_hi + p_lo, 4) == 0.0241
assert round(1500 * (p_hi + p_lo)) == 36 and round(1500 * p_hi) == 34
assert round(1500 * 2 * (1 - Phi(2.5))) == 19
has(t, "0.667", r"\mathbf{0.67}", "0.0228 + 0.0013 = 0.0241", r"\mathbf{36}", "34 pins", "about 19")
# Q4 (c) data and the figures used in the model answer
assert round(9.2 - 5.8, 1) == 3.4 and 210 / 70 == 3 and (19 - 9) * 1500 == 15000
has(t, "3.4 kg", "£15 000")

# mathematics marks: Q1 (b)(ii) 2, (c) 2+3; Q2 (a) 3, (b) 4; Q3 (a)(i) 3, (d) 4; Q4 (b)(i) 2, (ii) 3
maths = 2 + 2 + 3 + 3 + 4 + 3 + 4 + 2 + 3
assert maths >= 12, maths
print("eng.mock.h404a ok: 80 marks,", maths, "marks of mathematics")
