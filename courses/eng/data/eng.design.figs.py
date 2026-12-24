# data/eng.design.figs.py: draws every figure of eng.design and checks the labels.
# Run: py data/eng.design.figs.py [name ...]   (prints compact SVG to paste into the chapter; "check" lists label clashes only)
import sys, re
sys.stdout.reconfigure(encoding="utf-8")
from math import exp, pi, sqrt

def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True, arrow=None):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + f'"{a}/>')
        if check:
            q = pts + [pts[0]] if close else pts
            s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def rect(s, x, y, w, h, c, check=True):
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
        if check: s.segs += [(x, y, x + w, y), (x + w, y, x + w, y + h), (x + w, y + h, x, y + h), (x, y + h, x, y)]
    def raw(s, t): s.o.append(t)
    def quad(s, p0, p1, p2, c, arrow=None):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(p0[0])} {n(p0[1])}Q{n(p1[0])} {n(p1[1])} {n(p2[0])} {n(p2[1])}"{a}/>')
        P = [tuple((1 - t) ** 2 * p0[i] + 2 * t * (1 - t) * p1[i] + t * t * p2[i] for i in (0, 1)) for t in (k / 12 for k in range(13))]
        s.segs += [(*P[i], *P[i + 1]) for i in range(12)]
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); t = re.sub("&[a-z]+;", "x", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
            for i in range(101):
                t = i / 100; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("loop", "Iterative design: each turn of the loop uses what the last test taught. The design leaves the loop only when it meets the specification.")
def _():
    f = Fig(340, 268, "A loop of three stages joined by arrows: Explore (needs and context), then Create (ideas and models), then Evaluate (test and compare), then back to Explore. The brief enters at Explore. A final design leaves from Evaluate when it meets the specification.")
    for x, y, t, u in ((110, 24, "Explore", "needs, context"), (204, 150, "Create", "ideas, models"), (16, 150, "Evaluate", "test, compare")):
        f.rect(x, y, 120, 46, "f1 s-acc sw2"); f.text(x + 60, y + 20, t, "tl tb"); f.text(x + 60, y + 37, u, "ts")
    f.quad((234, 47), (288, 68), (272, 142), "ln sw2", "ahs")
    f.line(200, 173, 144, 173, "ln sw2", "ahs")
    f.quad((68, 146), (52, 68), (104, 49), "ln sw2", "ahs")
    f.text(170, 128, "go round again", "ts")
    f.line(54, 16, 108, 32, "c3 sw2", "ahs"); f.text(12, 16, "brief", "tl", "start")
    f.line(76, 196, 76, 232, "c3 sw2", "ahs"); f.text(92, 220, "meets the specification?", "tl", "start")
    f.text(76, 254, "release the design"); return f

def phi(z): return exp(-z * z / 2)
@fig("percentile", "A measurement such as elbow height follows a normal distribution. The 5th and 95th percentiles cut off 5% of people at each end.")
def _():
    f = Fig(340, 214, "A bell-shaped normal curve. A shaded tail below the mean minus 1.645 standard deviations holds 5 per cent of people, and a shaded tail above the mean plus 1.645 standard deviations holds 5 per cent. These two points are the 5th and 95th percentiles; the mean is the 50th percentile. The middle holds 90 per cent.")
    X = lambda z: 170 + 40 * z; y0 = 160; Y = lambda z: y0 - 130 * phi(z)
    for a, b in ((-3.5, -1.645), (1.645, 3.5)):
        pts = [(X(a), y0)] + [(X(a + (b - a) * i / 16), Y(a + (b - a) * i / 16)) for i in range(17)] + [(X(b), y0)]
        f.poly(pts, "fa2 s-acc sw1", True, False)
    pts = [(X(-3.5 + 7 * i / 70), Y(-3.5 + 7 * i / 70)) for i in range(71)]
    f.poly(pts, "c1 sw2")
    f.line(22, y0, 318, y0, "ax")
    for z in (-1.645, 1.645): f.line(X(z), y0 + 3, X(z), Y(z), "ln-m thin dash")
    f.line(X(0), y0, X(0), Y(0), "ln-m thin dash", None, False)
    f.text(X(-2.55), Y(-2.55) - 16, "5%"); f.text(X(2.55), Y(2.55) - 16, "5%"); f.text(X(0) + 32, 112, "90%")
    for z, t, u in ((-1.645, "μ − 1.645σ", "5th"), (0, "μ", "50th"), (1.645, "μ + 1.645σ", "95th")):
        f.text(X(z), y0 + 19, t); f.text(X(z), y0 + 35, u, "ts")
    f.text(170, 210, "percentile of the measurement", "ts"); return f

# critical path: name -> (duration, predecessors)
NET = {"A": (3, ""), "B": (2, "A"), "C": (4, "B"), "D": (6, "B"), "E": (3, "C"), "F": (4, "ED"), "G": (2, "E"), "H": (3, "FG")}
def cpa(net):
    es, ef = {}, {}
    for k, (d, p) in net.items():
        es[k] = max([ef[q] for q in p] or [0]); ef[k] = es[k] + d
    T = max(ef.values()); ls, lf = {}, {}
    for k in reversed(list(net)):
        succ = [ls[q] for q, (_, p) in net.items() if k in p]
        lf[k] = min(succ or [T]); ls[k] = lf[k] - net[k][0]
    return es, ef, ls, lf, T

@fig("network", "The completed network. E is the earliest window and L the latest, as start to finish in days. Thick boxes and lines form the critical path, A, B, C, E, F, H.")
def _():
    es, ef, ls, lf, T = cpa(NET)
    crit = {k for k in NET if ls[k] == es[k]}
    f = Fig(336, 440, "Activity network drawn top to bottom. A leads to B. B leads to C and D. C leads to E. E and D lead to F. E leads to G. F and G lead to H. Each box shows the activity, its duration and its earliest and latest start and finish days. The critical path A, B, C, E, F, H takes " + str(T) + " days; D has 1 day of float and G has 2.")
    pos = {"A": (160, 8), "B": (160, 82), "C": (76, 156), "D": (250, 156), "E": (76, 230), "G": (76, 318), "F": (250, 318), "H": (160, 394)}
    h = {k: (46 if k == "H" else 52) for k in NET}
    for k, (x, y) in pos.items():
        c = "f1 s-ink sw3" if k in crit else "f1 s-ink sw1"
        f.rect(x - 56, y, 112, h[k] if k != "H" else 44, c)
        f.text(x, y + 16, f"{k}: {NET[k][0]} days", "tl tb")
        if k == "H": f.text(x, y + 35, f"E = L = {es[k]}–{ef[k]}", "ts")
        else:
            f.text(x, y + 32, f"E {es[k]}–{ef[k]}", "ts"); f.text(x, y + 46, f"L {ls[k]}–{lf[k]}", "ts")
    def arrow(a, b, sx=0, tx=0):
        x1, y1 = pos[a]; x2, y2 = pos[b]
        c = "ln sw3" if a in crit and b in crit else "ln-m"
        f.line(x1 + sx, y1 + 54, x2 + tx, y2 - 5, c, "ahs")
    arrow("A", "B"); arrow("B", "C", -30, 0); arrow("B", "D", 30, 0); arrow("C", "E"); arrow("D", "F"); arrow("E", "G"); arrow("E", "F", 36, -30)
    arrow("F", "H", -30, 34); arrow("G", "H", 30, -34)
    return f

@fig("sketch", "Concept B on a sketch sheet: a hand crank turns a screw inside each leg, and the nut carries the inner tube up or down. The notes record the numbers to be tested.")
def _():
    f = Fig(340, 330, "Annotated sketch of one telescopic desk leg. The desk top sits on an inner tube that slides inside a fixed outer tube. A vertical screw stands in the outer tube and passes through a nut fixed to the bottom of the inner tube. A crank turns a horizontal shaft, and bevel gears turn the screw. Notes: screw lead 4 millimetres, crank radius 120 millimetres.")
    f.rect(96, 16, 208, 14, "fm2 s-ink sw1"); f.text(62, 27, "desk top")
    for x in (166, 224): f.rect(x, 30, 8, 160, "f2 s-ink sw1")
    for x in (154, 236): f.rect(x, 114, 10, 172, "fm s-ink sw1")
    f.line(199, 98, 199, 266, "ln sw3")
    f.raw('<path class="ln thin" d="' + "".join(f"M193 {y}l12 -6" for y in range(106, 260, 9)) + '"/>')
    f.rect(174, 176, 18, 14, "f3 s-ink sw1"); f.rect(206, 176, 18, 14, "f3 s-ink sw1")
    f.poly([(199, 256), (188, 270), (210, 270)], "f3 s-ink sw1", True)
    f.poly([(214, 264), (214, 288), (204, 276)], "f3 s-ink sw1", True)
    f.line(214, 276, 278, 276, "ln sw3"); f.line(278, 276, 278, 244, "ln sw3"); f.line(278, 244, 304, 244, "ln sw3")
    f.rect(130, 288, 140, 10, "fm2 s-ink sw1")
    def note(x, y, t, tx, ty, anchor="start"):
        f.text(x, y, t, "tl", anchor)
        a = x + len(t) * 7 + 5 if anchor == "start" else x - len(t) * 7 - 5
        f.line(a, y - 4, tx, ty, "ln-m thin", "ahs")
    note(8, 72, "inner tube slides", 162, 60)
    note(8, 126, "outer tube fixed", 150, 140)
    note(8, 172, "screw turns", 188, 156)
    note(8, 214, "nut on inner tube", 178, 194)
    note(8, 264, "bevel gears", 186, 270)
    note(332, 214, "crank", 286, 240, "end")
    f.text(8, 318, "lead 4 mm", "tl", "start"); f.text(96, 318, "crank radius 120 mm", "tl", "start")
    return f

@fig("life", "The market life cycle of a product. Without development of the product or its market, sales fall away in the decline stage.")
def _():
    f = Fig(340, 204, "A graph of sales against time in four stages. Introduction: sales rise slowly. Growth: sales rise steeply. Maturity: sales level off at their highest. Decline: sales fall. A dashed line shows an extension strategy that lifts sales again after maturity.")
    f.line(30, 172, 332, 172, "ax", "ahs"); f.line(30, 172, 30, 14, "ax", "ahs")
    for x in (106, 180, 256): f.line(x, 30, x, 172, "gr dash", None, False)
    for x, t in ((70, "introduction"), (143, "growth"), (218, "maturity"), (294, "decline")): f.text(x, 26, t, "ts")
    f.raw('<path class="c1 sw2" d="M30 170C60 168 88 162 106 150C130 134 150 82 180 70C204 60 234 60 256 68C284 80 308 130 328 150"/>')
    f.raw('<path class="c2 sw2 dash" d="M256 68C272 56 286 46 302 50C314 54 322 66 330 80"/>')
    f.text(284, 186, "time", "tl"); f.text(36, 46, "sales", "tl", "start")
    f.text(172, 198, "dashed: an extension strategy", "ts"); return f

if __name__ == "__main__":
    args = sys.argv[1:]
    for name, (fn, cap) in FIGS.items():
        f = fn(); f.check(name)
        if args and args != ["check"] and name in args: print(f"--- {name}\n" + f.svg(cap))
