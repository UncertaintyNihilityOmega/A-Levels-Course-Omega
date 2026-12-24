# checks/eng.exam.esat.py: solves every quiz question of the ESAT guide from its data, reads the printed
# options from the chapter and checks that exactly one is right, that it is the one marked "+", and that
# the positions of the right answers are spread.
import re, sys
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import comb, isclose, log, log2, sqrt, pi, sin, cos, radians, floor
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent / "data"))
from esat_tex import chapter, val

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=1e-9, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

text = chapter("eng.exam.esat")
quizzes = []
for block in re.findall(r"^:::quiz[^\n]*\n(.*?)^:::$", text, re.S | re.M):
    for q in re.split(r"^(?=\? )", block, flags=re.M):
        if not q.startswith("? "): continue
        lines = q.splitlines()
        opts = [(l[0], l[2:].strip()) for l in lines if l.startswith(("+ ", "- "))]
        assert sum(s == "+" for s, _ in opts) == 1, "one + needed: " + lines[0]
        assert 3 <= len(opts) <= 5, "3 to 5 options: " + lines[0]
        assert len({o for _, o in opts}) == len(opts), "repeated option: " + lines[0]
        assert any(l.startswith("> ") for l in lines), "no explanation: " + lines[0]
        quizzes.append((lines[0][2:], [o for _, o in opts], [s for s, _ in opts].index("+")))

used = set()
def find(key):
    hits = [i for i, (q, _, _) in enumerate(quizzes) if key in q]
    assert len(hits) == 1, f"key {key!r} matches {len(hits)} questions"
    used.add(hits[0]); return quizzes[hits[0]]

def only(key, test):
    """Exactly one option passes the test, and it is the marked one."""
    q, opts, right = find(key)
    good = [i for i, o in enumerate(opts) if test(o)]
    assert good == [right], f"{key}: right options by calculation {[opts[i] for i in good]}, marked {opts[right]}"

def num(key, answer, tol=1e-9):
    only(key, lambda o: isclose(val(o), answer, rel_tol=1e-9, abs_tol=tol * max(1, abs(answer)) if abs(answer) > 1e-3 else 1e-12))

def closest(key, exact):
    q, opts, right = find(key)
    d = [abs(log(val(o) / exact)) for o in opts]
    assert d.index(min(d)) == right and sorted(d)[1] - min(d) > 0.2, f"{key}: closest is {opts[d.index(min(d))]}"

# ---- fractions
num(r"\dfrac34 \div", float(F(3, 4) / F(9, 16)))
num(r"\dfrac23 + \dfrac35", float(F(2, 3) + F(3, 5)))
num(r"12 \times 35", float(F(12 * 35, 14 * 45)))
eq("eg fractions", float(F(18, 35) * F(14, 27) / F(8, 15)), 0.5)
assert F(18, 35) * F(14, 27) == F(4, 15)
# ---- powers of ten
num(r"(3 \times 10^5)", 3e5 * 4e-8)
num(r"6 \times 10^{-3}", 6e-3 / 1.5e-7)
num(r"(2 \times 10^{-3})^3", (2e-3) ** 3)
eq("eg stress", 3.6e4 / 1.2e-4, 3.0e8, 1)
# ---- surds
num(r"\sqrt{72}", sqrt(72))
num(r"\dfrac{6}{\sqrt3}", 6 / sqrt(3))
num(r"(\sqrt5 + 2)^2", (sqrt(5) + 2) ** 2)
eq("eg surds", sqrt(48) + sqrt(27) - sqrt(12), 5 * sqrt(3)); eq("eg rationalise", 10 / sqrt(5), 2 * sqrt(5))
assert round(10 / 2.24, 1) == 4.5 and round(sqrt(5), 2) == 2.24
# ---- difference of two squares
num(r"51^2 - 49^2", 51 ** 2 - 49 ** 2)
num(r"(\sqrt7 - \sqrt3)(\sqrt7 + \sqrt3)", (sqrt(7) - sqrt(3)) * (sqrt(7) + sqrt(3)))
def same_xy(o):
    return all(isclose(val(o, x=x, y=y), 9 * x * x - 25 * y * y, abs_tol=1e-9) for x, y in ((1.7, 0.3), (-2, 5), (4, 1)))
only(r"Factorise \(9x^2 - 25y^2\)", same_xy)
eq("eg 9991", 97 * 103, 9991); eq("eg 1200", 65 ** 2 - 55 ** 2, 1200)
# ---- estimating
closest(r"19.7 \times \sqrt{50}", 19.7 * sqrt(50) / 0.49)
closest(r"\sqrt{4.1 \times 10^9}", sqrt(4.1e9))
closest("kinetic energy", 0.5 * 1150 * 29 ** 2)
assert round(4.9e3 * 0.0021 / 3.1, 1) == 3.3
# ---- exact values
num(r"\sin 30^\circ + \cos", sin(radians(30)) + cos(radians(60)))
num(r"\tan 60^\circ", sqrt(3) * cos(radians(30)))
num("hypotenuse of 10 cm", 10 * sin(radians(60)))
eq("ladder", round(6 * sin(radians(60)), 1), 5.2); eq("ladder foot", 6 * cos(radians(60)), 3); eq("ladder check", 9 + (3 * sqrt(3)) ** 2, 36)
for a, s, c in ((0, 0, 1), (30, 0.5, sqrt(3) / 2), (45, sqrt(2) / 2, sqrt(2) / 2), (60, sqrt(3) / 2, 0.5), (90, 1, 0)):
    eq(f"table sin {a}", sin(radians(a)), s); eq(f"table cos {a}", cos(radians(a)), c)
# ---- squares
for row in re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", text, re.M):
    for k, sq in zip(row[::2], row[1::2]): eq("square " + k, int(k) ** 2, int(sq))
for a, b, c in ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)): assert a * a + b * b == c * c
num(r"\sqrt{25^2 - 24^2}", sqrt(25 ** 2 - 24 ** 2))
num(r"\sqrt{3.24}", sqrt(3.24))
num("15 and 20", sqrt(15 ** 2 + 20 ** 2))
eq("eg side", sqrt(5.76), 2.4); eq("eg triple", sqrt(17 ** 2 - 8 ** 2), 15)
# ---- percentages
num("Find 35% of 240", 0.35 * 240)
num("Decrease 80", 80 * 0.85)
num("side of a square grows", (1.1 ** 2 - 1) * 100)
num("discount of 20%", 64 / 0.8)
eq("eg undo", 84 / 1.4, 60); eq("eg 12.5", 0.125 * 320, 40)
# ---- prefixes
num(r"470\,\mathrm{nF}", 470e-9)
num(r"3.6\,\mathrm{mm^2}", 3.6e-6)
num(r"72\,\mathrm{km", 72 * 1000 / 3600)
num(r"2.5\,\mathrm{g", 2.5 * 1e-3 / 1e-6)
eq("eg volts", 250e-6 * 4.7e3, 1.175)

# ---- methods: worked examples
assert [x for x in (9, 16, 25, 36) if isclose(sqrt(x + 9) + sqrt(x), 9)] == [16]
R = 7.0
for S, want in ((R, R / 2), (1e12, R)): eq("parallel limit", R * S / (R + S), want, 1e-6)
assert [isclose(o, 5) for o in (10, 10 * 10 / 20, 20, 10)] == [False, True, False, False]
assert 4683 * 27 == 126441 and [n for n in (126441, 126444, 126448, 1264410) if n % 10 == 4683 * 27 % 10] == [126441]
eq("ratio", (3 / 2 ** 2), 0.75)
g = lambda x: 2 ** x - x - 3
assert sum(g(i / 100) * g((i + 1) / 100) < 0 for i in range(-1000, 1000)) == 2

# ---- timing
eq("seconds", round(40 * 60 / 27), 89)
eq("guess", 1 / 5, 0.2); eq("guess 3", 1 / (5 - 2), 1 / 3)
for q, latest in ((9, 13), (18, 26), (27, 40)): assert floor(q * 40 / 27) == latest, "checkpoint"

# ---- Mathematics 1
num(r"\dfrac{\sqrt{12} + \sqrt{27}}", (sqrt(12) + sqrt(27)) / (sqrt(3) - 1))
num("rises by 25%", 42 / (1.25 * 0.70))
num(r"x^2 - 2x < 15", len([x for x in range(-100, 101) if x * x - 2 * x < 15]))
# tangent at A against chord AB, from coordinates
from math import atan2, acos, degrees
A = (cos(0), sin(0)); B = (cos(radians(130)), sin(radians(130))); tg = (0, 1); ch = (B[0] - A[0], B[1] - A[1])
ang = degrees(acos(abs(tg[0] * ch[0] + tg[1] * ch[1]) / sqrt(ch[0] ** 2 + ch[1] ** 2)))
num("longer arc", ang, 1e-6)
num("similar cylinders", 54 * sqrt(F(25, 9)) ** 3)
bag = list(permutations("RRRRBBBBBB", 2))
one = [p for p in bag if "R" in p]
num("4 red and 6 blue", sum(p == ("R", "R") for p in one) / len(one))

# ---- Mathematics 2
def kset(o):
    def holds(piece, k):
        parts = re.split(r"(\\ne|\\le|\\ge|<|>)", piece)
        ops = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, r"\le": lambda a, b: a <= b,
               r"\ge": lambda a, b: a >= b, r"\ne": lambda a, b: a != b}
        v = [k if p.strip() == "k" else float(p) for p in parts[::2]]
        return all(ops[op](v[i], v[i + 1]) for i, op in enumerate(parts[1::2]))
    pieces = re.findall(r"\\\((.*?)\\\)", o)
    return all(any(holds(p, k) for p in pieces) == ((k - 3) ** 2 - 4 * k > 0) for k in [i / 4 for i in range(-20, 61)])
only("two different real roots", kset)
# coefficient of x^3 by multiplying the brackets out
poly = [F(1)]
for _ in range(6): poly = [2 * (poly[i] if i < len(poly) else 0) - F(1, 2) * (poly[i - 1] if i else 0) for i in range(len(poly) + 1)]
num("coefficient of", float(poly[3]))
def logsol(o):
    roots = {float(v) for v in re.findall(r"x = (-?\d+)", o)}
    true = {x / 100 for x in range(201, 5000) if abs(log2(x / 100) + log2(x / 100 - 2) - 3) < 1e-9}
    return roots == true
only(r"\log_2 x", logsol)
h = lambda x: 2 * sin(x) ** 2 - 3 * cos(x)
n = 300000
num("How many solutions does", sum(h(3 * pi * i / n) * h(3 * pi * (i + 1) / n) < 0 for i in range(n)))
num("smallest value", min(x * x + 16 / x for x in [i / 1000 for i in range(100, 20000)]))
trap = 0.5 * (2 ** 0 + 2 * 2 ** 1 + 2 ** 2); exact = (2 ** 2 - 1) / log(2)
only("trapezium rule with two strips", lambda o: isclose(val(o), trap) and (("over" in o) == (trap > exact)))

# ---- Physics (g = 10)
a = 30 ** 2 / (2 * 75)
num("brakes with constant", sqrt(30 ** 2 - 2 * a * 27))
num("A spring of stiffness", 0.5 * 400 * 0.10 ** 2 / (0.050 * 10))
num("hits a wall", 0.20 * (15 - (-10)) / 0.010)
Rp = 1 / (1 / 6 + 1 / 3); I = 12 / (Rp + 4)
q, opts, right = find("in parallel")
power = (I * Rp) ** 2 / 3
assert [i for i, o in enumerate(opts) if abs(val(o) - power) < 0.05] == [right], "parallel power"
Vs = 230 * 100 / 2000
num("ideal transformer", (Vs / 2.3) * Vs / 230)
num("kettle heats", 0.50 * 4200 * (100 - 20) / (0.80 * 2000))
q, opts, right = find("ultrasound")
metres = [val(o) * {"mm": 1e-3, "cm": 1e-2, "m": 1}[re.search(r"\\mathrm\{(\w+)\}", o).group(1)] for o in opts]
depth = 1500 * 40e-6 / 2
assert [i for i, m in enumerate(metres) if isclose(m, depth)] == [right], "ultrasound"
q, opts, right = find("counts per minute")
want = (340 - 20) / 2 ** (18 / 6) + 20
assert [i for i, o in enumerate(opts) if isclose(val(o), want)] == [right], "half-life"

assert used == set(range(len(quizzes))), "unchecked: " + "; ".join(quizzes[i][0] for i in set(range(len(quizzes))) - used)

# the twenty worked questions
for title, count in (("Mathematics 1: six worked", 6), ("Mathematics 2: six worked", 6), ("Physics: eight worked", 8)):
    block = re.search(r"^:::quiz " + title + r"[^\n]*\n(.*?)^:::$", text, re.S | re.M).group(1)
    assert len(re.findall(r"^\? ", block, re.M)) == count, title
    assert len(re.findall(r"^> \*\*Fast method\.\*\*", block, re.M)) == count, title + ": fast method"
    for one_q in re.split(r"^(?=\? )", block, flags=re.M)[1:]:
        wrong = len(re.findall(r"^- ", one_q, re.M))
        traps = len(re.findall(r"^> <br>\*\*", one_q, re.M))
        assert traps >= wrong - 0, f"a trap for each wrong option: {one_q.splitlines()[0]} ({traps} of {wrong})"

spread = Counter(right for _, _, right in quizzes)
assert max(spread[i] for i in range(4)) - min(spread[i] for i in range(4)) <= 4, f"spread {spread}"
print("ok", len(quizzes), "questions; positions", "".join(f"{'ABCDE'[i]}{spread[i]} " for i in sorted(spread)))
