# data/eng.exam.esat.figs.py: the exact-value triangles of the ESAT guide, with a label check.
# Run: py data/eng.exam.esat.figs.py
import re, sys
sys.stdout.reconfigure(encoding="utf-8")
from math import sqrt
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", check=True):
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        q = pts + [pts[0]] if close else pts
        s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
            for i in range(201):
                t = i / 200; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print("label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print("label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print("labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>"

f = Fig(340, 170, "Two right-angled triangles. The first has two shorter sides of length 1, hypotenuse root 2 and two angles of 45 degrees. The second has shorter sides 1 and root 3, hypotenuse 2, with 60 degrees between the hypotenuse and the side 1, and 30 degrees between the hypotenuse and the side root 3.")
# half square: legs of 120 px
f.poly([(20, 140), (140, 140), (140, 20)], "f1 s-ink sw1", True)
f.poly([(130, 140), (130, 130), (140, 130)], "ln thin")
f.text(80, 157, "1"); f.text(152, 85, "1"); f.text(66, 74, "√2"); f.text(61, 134, "45°", "ts"); f.text(125, 62, "45°", "ts")
# half equilateral triangle: base 75 px, height 75√3
b, x0 = 75, 215
top = 140 - b * sqrt(3)
f.poly([(x0, 140), (x0 + b, 140), (x0 + b, top)], "f1 s-ink sw1", True)
f.poly([(x0 + b - 10, 140), (x0 + b - 10, 130), (x0 + b, 130)], "ln thin")
f.text(x0 + b / 2, 157, "1"); f.text(x0 + b + 8, 85, "√3", anchor="start"); f.text(x0 + 21, 72, "2")
f.text(x0 + 27, 133, "60°", "ts"); f.text(x0 + b - 12, 70, "30°", "ts")
f.check()
print(f.svg("Half a square and half an equilateral triangle. Read sine, cosine and tangent straight from the sides."))
