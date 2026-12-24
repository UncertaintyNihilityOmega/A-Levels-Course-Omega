# data/p10fig.py: shared figure helpers for package P10 (eng.electrical, eng.acpower, eng.motors).
# Fig keeps a box for every label and a list of line segments, and check() reports labels that touch a line or each other.
import math, re, sys

def n(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s

class Fig:
    def __init__(s, w, h, label):
        s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def raw(s, t):
        s.o.append(t)
    def line(s, x1, y1, x2, y2, c="ln", arrow=False, check=True):
        a = ' marker-end="url(#ahs)"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c="ln", close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check:
            q = pts + [pts[0]] if close else pts
            s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        u = re.sub("<[^>]+>", "", t).replace("&gt;", ">").replace("&lt;", "<")
        w = len(u) * (6 if "ts" in c else 6.8)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, u))
    # ---------- circuit symbols ----------
    def dot(s, x, y):
        s.raw(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="3"/>')
    def term(s, x, y):
        s.raw(f'<circle class="fp s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="3.5"/>')
    def _two(s, x1, y1, x2, y2, half):
        """wires from each end up to a symbol of half-length `half` at the middle; returns centre and unit vector"""
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        s.line(x1, y1, cx - ux * half, cy - uy * half); s.line(cx + ux * half, cy + uy * half, x2, y2)
        return cx, cy, ux, uy
    def res(s, x1, y1, x2, y2):
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 16)
        w, h = (32, 13) if abs(ux) > abs(uy) else (13, 32)
        s.raw(f'<rect class="fp s-ink sw1" x="{n(cx - w / 2)}" y="{n(cy - h / 2)}" width="{w}" height="{h}"/>')
        a, b, c, d = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
        s.segs += [(a, b, c, b), (c, b, c, d), (c, d, a, d), (a, d, a, b)]
    def vsrc(s, x1, y1, x2, y2, ac=False):
        """voltage source; the + terminal is towards (x1, y1)"""
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 13)
        s.raw(f'<circle class="fp s-ink sw1" cx="{n(cx)}" cy="{n(cy)}" r="13"/>')
        if ac:
            s.raw(f'<path class="ln thin" d="M{n(cx - 8)} {n(cy)}q4 -8 8 0t8 0"/>')
        else:
            px, py = cx - ux * 6.5, cy - uy * 6.5; mx, my = cx + ux * 6.5, cy + uy * 6.5
            s.raw(f'<path class="ln thin" d="M{n(px - 4)} {n(py)}h8M{n(px)} {n(py - 4)}v8M{n(mx - (4 if abs(uy) > 0.5 else 0))} {n(my - (0 if abs(uy) > 0.5 else 4))}{"h8" if abs(uy) > 0.5 else "v8"}"/>')
        s.segs += [(cx - 13, cy - 13, cx + 13, cy - 13), (cx + 13, cy - 13, cx + 13, cy + 13), (cx + 13, cy + 13, cx - 13, cy + 13), (cx - 13, cy + 13, cx - 13, cy - 13)]
    def isrc(s, x1, y1, x2, y2):
        """current source driving current from (x1, y1) to (x2, y2)"""
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 13)
        s.raw(f'<circle class="fp s-ink sw1" cx="{n(cx)}" cy="{n(cy)}" r="13"/>')
        s.line(cx - ux * 8, cy - uy * 8, cx + ux * 9, cy + uy * 9, "ln thin", True, False)
        s.segs += [(cx - 13, cy - 13, cx + 13, cy - 13), (cx + 13, cy - 13, cx + 13, cy + 13), (cx + 13, cy + 13, cx - 13, cy + 13), (cx - 13, cy + 13, cx - 13, cy - 13)]
    def cap(s, x1, y1, x2, y2):
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 4)
        for k in (-4, 4):
            px, py = cx + ux * k, cy + uy * k
            s.line(px - uy * 11, py + ux * 11, px + uy * 11, py - ux * 11, "ln thick")
    def ind(s, x1, y1, x2, y2, side=1):
        """coil of four half-circles; side chooses which way the bumps face"""
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 20)
        d = f"M{n(cx - ux * 20)} {n(cy - uy * 20)}"
        for i in range(4):
            px, py = cx + ux * (-20 + 10 * (i + 1)), cy + uy * (-20 + 10 * (i + 1))
            d += f"A5 5 0 0 {1 if side > 0 else 0} {n(px)} {n(py)}"
        s.raw(f'<path class="ln" d="{d}"/>')
        ox, oy = (uy * 6 * side, -ux * 6 * side)
        s.segs.append((cx - ux * 20 + ox, cy - uy * 20 + oy, cx + ux * 20 + ox, cy + uy * 20 + oy))
    def diode(s, x1, y1, x2, y2):
        """conducts from (x1, y1) to (x2, y2)"""
        cx, cy, ux, uy = s._two(x1, y1, x2, y2, 8)
        ax, ay = cx - ux * 8, cy - uy * 8; tx, ty = cx + ux * 8, cy + uy * 8
        s.poly([(ax - uy * 9, ay + ux * 9), (ax + uy * 9, ay - ux * 9), (tx, ty)], "fm s-ink sw1", True)
        s.line(tx - uy * 9, ty + ux * 9, tx + uy * 9, ty - ux * 9, "ln thick")
    def ground(s, x, y):
        s.line(x, y, x, y + 8)
        for i, w in enumerate((10, 6.5, 3)):
            s.line(x - w, y + 8 + 4 * i, x + w, y + 8 + 4 * i)
    # ---------- output ----------
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2.5, b[1] - 1.5, b[2] + 2.5, b[3] + 1.5
            for i in range(61):
                t = i / 60; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        bad = 0
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4], [round(v) for v in b[:4]]); bad += 1
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in b[:4]], [round(v) for v in g]); bad += 1; break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4]); bad += 1
        return bad
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

def run(figs):
    """figs: {name: function returning (Fig, caption)}; prints the SVG of the figures named on the command line"""
    names = [a for a in sys.argv[1:] if a != "check"] or list(figs)
    for name in names:
        f, cap = figs[name]()
        bad = f.check(name)
        if "check" not in sys.argv:
            print(f"<!-- {name}{' PROBLEMS' if bad else ''} -->"); print(f.svg(cap))
