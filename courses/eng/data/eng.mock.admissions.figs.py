# data/eng.mock.admissions.figs.py: draws the figures of the Mathematics 1 practice module and checks
# that no label sits on a line. Run: py data/eng.mock.admissions.figs.py [name ...]
import re, sys
from math import cos, sin, radians, sqrt
sys.stdout.reconfigure(encoding="utf-8")

def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", check=True):
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        q = pts + [pts[0]] if close else pts
        if check: s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def raw(s, t, pts=()):
        s.o.append(t)
        s.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
    def dot(s, x, y): s.o.append(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="2.6"/>')
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(401):
                t = i / 400; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4], file=sys.stderr)
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g], file=sys.stderr); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 2 and d[0] < b[2] + 2 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4], file=sys.stderr)
    def svg(s, cap):
        return (f'<figure class="fig small"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">'
                + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("circle", "Not to scale.")
def _():
    f = Fig(300, 222, "A circle with centre O. The points A, B, C and D lie on it in order, with C on the shorter arc from B to D and A on the longer arc. The angle BOD is marked 136 degrees. The chords AB, BC, CD, DA and BD and the radii OB and OD are drawn.")
    cx, cy, r = 150, 112, 85
    P = lambda th: (cx + r * cos(radians(th)), cy - r * sin(radians(th)))
    A, B, C, D, O = P(105), P(204), P(270), P(336), (cx, cy)
    f.o.append(f'<circle class="ln" cx="{cx}" cy="{cy}" r="{r}"/>')
    f.poly([A, B, C, D], "ln thin", True)
    f.line(*B, *D, "ln-m thin dash"); f.line(*O, *B, "ln thin"); f.line(*O, *D, "ln thin"); f.dot(*O)
    f.text(124, 19, "A"); f.text(62, 156, "B"); f.text(150, 213, "C"); f.text(238, 156, "D"); f.text(150, 102, "O")
    f.text(150, 134, "136°")
    return f

@fig("cuboid", "Not to scale.")
def _():
    f = Fig(300, 162, "A cuboid with bottom face ABCD and top face EFGH, E above A, F above B, G above C and H above D. AB is 12 centimetres, BC is 8 centimetres and CG is 3 centimetres. M is the midpoint of the top edge FG, and the straight line AM is drawn through the inside.")
    A, B, C, D = (34, 130), (200, 130), (250, 95), (84, 95)
    E, F, G, H = (34, 80), (200, 80), (250, 45), (84, 45)
    M = ((F[0] + G[0]) / 2, (F[1] + G[1]) / 2)
    for p, q in ((A, B), (B, C), (C, G), (G, H), (H, E), (E, A), (E, F), (F, G), (B, F)): f.line(*p, *q, "ln")
    for p, q in ((A, D), (D, C), (D, H)): f.line(*p, *q, "ln-m thin dash")
    f.line(*A, *M, "c1 sw2"); f.dot(*M)
    f.text(24, 142, "A"); f.text(206, 144, "B"); f.text(262, 100, "C"); f.text(73, 93, "D"); f.text(22, 78, "E")
    f.text(211, 89, "F"); f.text(261, 42, "G"); f.text(80, 36, "H"); f.text(236, 75, "M")
    f.text(117, 148, "12 cm"); f.text(234, 129, "8 cm", anchor="start"); f.text(258, 74, "3 cm", anchor="start")
    return f

@fig("trig", "Not to scale.")
def _():
    f = Fig(280, 170, "A right-angled triangle arrangement. B, C and D lie in that order on a horizontal line. A is vertically above D. The angle ABD is 30 degrees, the angle ACD is 45 degrees and BC is 4 centimetres. The height AD is marked h.")
    B, C, D, A = (30, 130), (108, 130), (220, 130), (220, 28)
    f.line(*B, *D, "ln"); f.line(*A, *D, "ln"); f.line(*A, *B, "ln"); f.line(*A, *C, "ln")
    f.poly([(210, 130), (210, 120), (220, 120)], "ln thin")
    f.text(20, 146, "B"); f.text(108, 148, "C"); f.text(224, 148, "D"); f.text(231, 29, "A")
    f.text(80, 124, "30°"); f.text(139, 125, "45°"); f.text(69, 148, "4 cm"); f.text(233, 83, "h")
    return f

@fig("segment", "Not to scale.")
def _():
    f = Fig(300, 180, "A sector of a circle with centre O, radii OA and OB of 6 centimetres and angle AOB of 60 degrees. The chord AB is drawn, and the region between the chord and the arc is shaded.")
    O = (150, 150); r = 122
    A = (O[0] - r / 2, O[1] - r * sqrt(3) / 2); B = (O[0] + r / 2, A[1])
    arc = [(O[0] + r * cos(radians(t)), O[1] - r * sin(radians(t))) for t in range(120, 59, -5)]
    f.raw(f'<path class="f1 s-ink sw1" d="M{n(A[0])} {n(A[1])}A{r} {r} 0 0 1 {n(B[0])} {n(B[1])}Z"/>', arc)
    f.line(*A, *B, "ln thin"); f.line(*O, *A, "ln"); f.line(*O, *B, "ln")
    f.text(150, 168, "O"); f.text(80, 44, "A"); f.text(220, 44, "B"); f.text(150, 117, "60°"); f.text(106, 102, "6 cm", anchor="end")
    return f

@fig("solid", "Not to scale.")
def _():
    f = Fig(220, 175, "A solid made of a cone on top of a hemisphere. They share a circular face of radius 3 centimetres. The height of the cone is marked h.")
    cx, cy, r = 110, 112, 52
    f.raw(f'<path class="f1 s-ink sw1" d="M{cx - r} {cy}L{cx} 16L{cx + r} {cy}A{r} {r} 0 0 1 {cx - r} {cy}Z"/>', [(cx - r, cy), (cx, 16), (cx + r, cy)])
    f.segs += [(cx + r * cos(radians(t)), cy + r * sin(radians(t)), cx + r * cos(radians(t + 5)), cy + r * sin(radians(t + 5))) for t in range(0, 180, 5)]
    f.raw(f'<path class="ln thin" d="M{cx - r} {cy}A{r} 11 0 0 0 {cx + r} {cy}"/>', [(cx + r * cos(radians(t)), cy + 11 * sin(radians(t))) for t in range(0, 181, 10)])
    f.raw(f'<path class="ln-m thin dash" d="M{cx - r} {cy}A{r} 11 0 0 1 {cx + r} {cy}"/>')
    f.line(cx, 16, cx, cy, "ln-m thin dash"); f.line(cx, cy, cx + r, cy, "ln thin"); f.dot(cx, cy)
    f.text(101, 70, "h"); f.text(134, 137, "3 cm")
    return f

@fig("graph", "Not to scale.")
def _():
    f = Fig(320, 172, "A U-shaped quadratic curve y = f(x). It crosses the x-axis where x is minus 1 and where x is 5, and it crosses the y-axis at minus 10.")
    X = lambda x: 80 + 35 * x; Y = lambda y: 40 - 6 * y
    q = lambda x: 2 * (x + 1) * (x - 5)
    x0, x1 = -1.4, 5.4; slope = 4 * x0 - 8; yc = q(x0) + slope * (x1 - x0) / 2
    f.line(12, Y(0), 298, Y(0), "ax"); f.line(X(0), 166, X(0), 6, "ax")
    pts = [(X(x0 + (x1 - x0) * i / 40), Y(q(x0 + (x1 - x0) * i / 40))) for i in range(41)]
    f.raw(f'<path class="c1 sw2" d="M{n(X(x0))} {n(Y(q(x0)))}Q{n(X((x0 + x1) / 2))} {n(Y(yc))} {n(X(x1))} {n(Y(q(x1)))}"/>', pts)
    for x, y in ((-1, 0), (5, 0), (0, -10)): f.dot(X(x), Y(y))
    f.text(34, 55, "−1"); f.text(266, 55, "5"); f.text(66, 105, "−10", anchor="end")
    f.text(308, 45, "x"); f.text(92, 13, "y"); f.text(262, 110, "y = f(x)")
    return f

HIST = ((0, 10, 1.2), (10, 15, 3.6), (15, 25, 2.4), (25, 45, 0.3))

@fig("histogram", "Masses of a batch of small parts.")
def _():
    f = Fig(340, 224, "A histogram of mass in grams. Frequency density is 1.2 from 0 to 10 grams, 3.6 from 10 to 15 grams, 2.4 from 15 to 25 grams and 0.3 from 25 to 45 grams.")
    X = lambda x: 44 + 6.2 * x; Y = lambda d: 180 - 40 * d
    for k in range(1, 7): f.line(X(0), Y(0.6 * k), X(45), Y(0.6 * k), "ln-m thin dash", False)
    for a, b, d in HIST: f.poly([(X(a), Y(0)), (X(a), Y(d)), (X(b), Y(d)), (X(b), Y(0))], "f1 s-ink sw1")
    f.line(X(0), Y(0), X(45) + 6, Y(0), "ax"); f.line(X(0), Y(0), X(0), Y(3.9), "ax")
    for k in range(0, 13):
        f.line(X(0) - 4, Y(0.3 * k), X(0), Y(0.3 * k), "ln thin")
        if k % 2 == 0: f.text(X(0) - 8, Y(0.3 * k) + 4, n(0.3 * k), "ts", "end")
    for x in (0, 10, 15, 25, 45):
        f.line(X(x), Y(0), X(x), Y(0) + 4, "ln thin"); f.text(X(x), 196, str(x), "ts")
    f.text(10, 13, "frequency density", anchor="start"); f.text(X(22.5), 215, "mass / g")
    return f

if __name__ == "__main__":
    for name, (fn, cap) in FIGS.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]: continue
        f = fn(); f.check(name)
        print(":::html\n" + f.svg(cap) + "\n:::")
