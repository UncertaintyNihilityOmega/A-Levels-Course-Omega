# data/eng_figbase.py: the Fig class for the H404 mock figures (lines, shapes, labels and a label-clash check).
import sys, re
from math import sin, cos, radians, sqrt, pi
sys.stdout.reconfigure(encoding="utf-8")
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        q = pts + [pts[0]] if close else pts
        if check: s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def raw(s, t): s.o.append(t)
    def rect(s, x, y, w, h, c, rx=0, check=True):
        r = f' rx="{n(rx)}"' if rx else ""
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{r}/>')
        if check: s.segs += [(x, y, x + w, y), (x + w, y, x + w, y + h), (x, y + h, x + w, y + h), (x, y, x, y + h)]
    def circle(s, cx, cy, r, c, check=True):
        s.o.append(f'<circle class="{c}" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"/>')
        if check: s.segs += [(cx + r*cos(radians(a)), cy + r*sin(radians(a)), cx + r*cos(radians(a+15)), cy + r*sin(radians(a+15))) for a in range(0, 360, 15)]
    def arc(s, cx, cy, r, a0, a1, c, arrow=None):
        p0 = (cx + r*cos(radians(a0)), cy + r*sin(radians(a0))); p1 = (cx + r*cos(radians(a1)), cy + r*sin(radians(a1)))
        sw = 1 if a1 > a0 else 0; a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(p0[0])} {n(p0[1])}A{n(r)} {n(r)} 0 {int(abs(a1-a0)>180)} {sw} {n(p1[0])} {n(p1[1])}"{a}/>')
        k = 12
        P = [(cx + r*cos(radians(a0+(a1-a0)*i/k)), cy + r*sin(radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
        s.segs += [(*P[i], *P[i+1]) for i in range(k)]
    def text(s, x, y, t, c="tl", anchor="middle", inside=False):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (6.6 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t, inside))
    def lead(s, x1, y1, x2, y2): s.o.append(f'<path class="ln-m thin" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>')
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(81):
                t = i / 80; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4], [round(v) for v in b[:4]])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g], [round(v) for v in b[:4]]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def run():
    a = sys.argv[1] if len(sys.argv) > 1 else "check"
    for k, (fn, cap) in FIGS.items():
        f = fn()
        if a == "check": f.check(k)
        elif a == k or a == "all": print(f.svg(cap))
