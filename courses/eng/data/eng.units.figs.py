# data/eng.units.figs.py: draws the hand SVG figures of eng.units from their numbers and checks the labels.
# Run: py data/eng.units.figs.py [name|all]   (prints SVG to paste into the chapter)
import sys, re
from math import cos, sin, radians

def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check:
            q = pts + [pts[0]] if close else pts
            s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
            for i in range(201):
                t = i / 200; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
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

def iso(x0, y0, u):
    """isometric drawing: x down-right, y up-right, z up (true lengths along the axes)"""
    return lambda x, y, z: (x0 + u * (x + y) * cos(radians(30)), y0 + u * ((x - y) * sin(radians(30)) - z))

@fig("cubes", "Cubes of side 1, 2 and 3. Doubling the side multiplies the area of the faces by 4 and the volume, and so the weight, by 8.")
def _():
    f = Fig(340, 214, "Three cubes drawn to scale with sides 1, 2 and 3 units. Surface areas 6, 24 and 54 square units; volumes 1, 8 and 27 cubic units.")
    u = 22
    for x0, k in ((18, 1), (82, 2), (188, 3)):
        P = iso(x0, 112, u)
        f.poly([P(0, 0, 0), P(k, 0, 0), P(k, 0, k), P(0, 0, k)], "f1 s-ink sw1", True, False)
        f.poly([P(k, 0, 0), P(k, k, 0), P(k, k, k), P(k, 0, k)], "f2 s-ink sw1", True, False)
        f.poly([P(0, 0, k), P(k, 0, k), P(k, k, k), P(0, k, k)], "f3 s-ink sw1", True, False)
        for i in range(1, k):
            for a, b in ((P(i, 0, 0), P(i, 0, k)), (P(0, 0, i), P(k, 0, i)), (P(k, i, 0), P(k, i, k)), (P(k, 0, i), P(k, k, i)), (P(i, 0, k), P(i, k, k)), (P(0, i, k), P(k, i, k))):
                f.line(*a, *b, "ln thin", None, False)
        cx = x0 + u * k * cos(radians(30))
        f.text(cx, 166, f"side {k}", "tl tb")
        f.text(cx, 186, f"area {6*k*k}")
        f.text(cx, 204, f"volume {k**3}")
    return f

@fig("tree", "An estimate drawn as a tree: the mass of air in a classroom splits into numbers you can judge by eye.")
def _():
    f = Fig(340, 236, "Tree diagram for the mass of air in a classroom. Mass of air, about 200 kilograms, equals volume times density. Volume, about 170 cubic metres, equals length 8 metres times width 7 metres times height 3 metres. Density of air is 1.2 kilograms per cubic metre.")
    def box(x, y, w, a, b):
        f.raw(f'<rect class="f1 s-ink sw1" x="{n(x - w/2)}" y="{n(y)}" width="{n(w)}" height="42" rx="4"/>')
        f.segs.extend([(x - w/2, y, x + w/2, y), (x - w/2, y + 42, x + w/2, y + 42)])
        f.boxes.append((x - w / 2 + 6, y + 6, x + w / 2 - 6, y + 36, "[box]"))
        f.o.append(f'<text class="tl" x="{n(x)}" y="{n(y+17)}" text-anchor="middle">{a}</text><text class="tl tb" x="{n(x)}" y="{n(y+34)}" text-anchor="middle">{b}</text>')
    box(170, 8, 140, "mass of air", "≈ 200 kg")
    box(108, 94, 130, "volume", "≈ 170 m³")
    box(268, 94, 120, "density of air", "1.2 kg m⁻³")
    for x, t, v in ((44, "length", "8 m"), (126, "width", "7 m"), (208, "height", "3 m")):
        box(x, 180, 68, t, v)
    def join(px, py, kids, cy):
        mid = (py + cy) / 2
        f.line(px, py, px, mid, "ln thin", None, False)
        f.line(min(k for k in kids + [px]), mid, max(k for k in kids + [px]), mid, "ln thin", None, False)
        for k in kids: f.line(k, mid, k, cy, "ln thin", None, False)
    join(170, 50, [108, 268], 94)
    join(108, 136, [44, 126, 208], 180)
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn(); f.boxes_saved = f.boxes
        if k == "tree": f.boxes = [b for b in f.boxes if b[4] != "[box]"]
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
