# data/p4figs.py: shared figure helpers for P4 (copy of the Fig class in eng.beams.figs.py, plus material curves).
# The generators data/eng.materials.figs.py etc. import this. Run one as: py data/eng.materials.figs.py all
import math, re, sys

def n(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check: s.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); t = re.sub("&[a-z]+;", "x", t); w = len(t) * (6.6 if "ts" not in c else 5.8)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
            for i in range(81):
                t = i / 80; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4], [round(v) for v in b[:4]])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

FIGS = {}
def fig(name, cap, cls="fig small"):
    def d(fn): FIGS[name] = (fn, cap, cls); return fn
    return d

def run():
    want = sys.argv[1:]
    for k, (fn, cap, cls) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap, cls)); print()
    print("checked", len(FIGS), "figures")

# ---- engineering stress (MPa) against strain (fraction): "typical shape" curves, values from COURSE.md ----
def _invert(strain_of_stress, top, e):
    lo, hi = 0.0, top
    for _ in range(60):
        m = (lo + hi) / 2
        if strain_of_stress(m) < e: lo = m
        else: hi = m
    return lo
def steel(e):
    if e <= 275 / 210000: return 210000 * e
    if e <= 0.015: return 275
    if e <= 0.17: return 410 - 135 * ((0.17 - e) / 0.155) ** 2
    return 410 - 100 * ((e - 0.17) / 0.08) ** 2
NAL = math.log((0.08 - 310 / 70000) / 0.002) / math.log(310 / 260)
def alu(e):
    if e <= 0.08: return _invert(lambda s: s / 70000 + 0.002 * (s / 260) ** NAL, 310, e)
    return 310 - 25 * ((e - 0.08) / 0.02) ** 2
def castiron(e):
    return _invert(lambda s: s / 110000 + (0.006 - 250 / 110000) * (s / 250) ** 4, 250, e)
def glass(e): return 70000 * e
def nylon(e):
    if e <= 0.05: return 60 * (1 - (1 - e / 0.05) ** (2900 * 0.05 / 60))
    if e <= 0.10: return 60 - 6 * math.sin((e - 0.05) / 0.05 * math.pi / 2) ** 2
    if e <= 0.35: return 54 + 2 * (e - 0.10) / 0.25
    return 56 + 34 * ((e - 0.35) / 0.25) ** 2
def cfrp(e): return 110000 * e
CURVES = {"steel": (steel, 0.25), "aluminium": (alu, 0.10), "castiron": (castiron, 0.006),
          "glass": (glass, 33 / 70000), "nylon": (nylon, 0.60), "cfrp": (cfrp, 600 / 110000)}

def samples(name, upto=None, npts=60):
    f, ef = CURVES[name]; top = min(ef, upto) if upto else ef
    base = [top * (i / npts) ** 1.0 for i in range(npts + 1)]
    knees = {"steel": [275 / 210000, 0.015, 0.17], "aluminium": [260 / 70000, 0.005, 0.0064, 0.01, 0.02], "nylon": [0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1]}.get(name, [])
    xs = sorted(set([x for x in base + knees if x <= top + 1e-12]))
    return [(x, f(x)) for x in xs]

def area(name, npts=4000):
    """energy per unit volume up to fracture, MJ per cubic metre"""
    f, ef = CURVES[name]; h = ef / npts
    return h * (sum(f(i * h) for i in range(1, npts)) + (f(0) + f(ef)) / 2)

def axes(f, x0, y0, x1, y1, xticks, yticks, X, Y):
    f.line(x0, y0, x1, y0, "ax"); f.line(x0, y0, x0, y1, "ax")
    for v, t in xticks: f.line(X(v), y0, X(v), y0 + 4, "ln-m thin", None, False); f.text(X(v), y0 + 16, t, "ts")
    for v, t in yticks: f.line(x0 - 4, Y(v), x0, Y(v), "ln-m thin", None, False); f.text(x0 - 7, Y(v) + 4, t, "ts", "end")

def thin(pts, tol=0.35):
    """drop points of a pixel polyline that lie within tol of the straight line between their neighbours"""
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        (ax, ay), (bx, by), (cx, cy) = out[-1], pts[i], pts[i + 1]
        L = math.hypot(cx - ax, cy - ay)
        d = abs((cx - ax) * (ay - by) - (ax - bx) * (cy - ay)) / L if L else 0
        if d > tol or math.hypot(bx - ax, by - ay) > 40: out.append(pts[i])
    out.append(pts[-1]); return out
