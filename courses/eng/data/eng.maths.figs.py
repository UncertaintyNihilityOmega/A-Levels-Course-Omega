# data/eng.maths.figs.py: draws the hand SVG figures of eng.maths from their numbers and checks the labels.
# Run: py data/eng.maths.figs.py [name|all]   (prints SVG to paste into the chapter)
import sys, re
from math import sin, cos, radians, log10, pi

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
        t = re.sub("<[^>]+>", "", t); t = t.replace("&gt;", ">").replace("&lt;", "<"); w = len(t) * (7 if "ts" not in c else 6)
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

TH = radians(25); C, S = cos(TH), sin(TH)
W = 500.0; R = W * C; F = W * S; K = 0.2   # px per newton

def slope(f, y0):
    """slope rising to the right at 25 degrees with a block; returns the block centre"""
    ax, ay = 40, y0 + 150
    bx, by = ax + 250 * C, ay - 250 * S
    f.line(ax, ay, bx, by, "ln thick"); f.line(ax, ay, bx, ay, "ln thin")
    f.raw(f'<path class="ln thin" d="M{n(ax+40)} {n(ay)}A40 40 0 0 0 {n(ax+40*C)} {n(ay-40*S)}"/>')
    f.text(ax + 52, ay - 8, "25°", "tl", "start")
    d = 122
    px, py = ax + d * C, ay - d * S                      # contact point
    cx, cy = px - 16 * S, py - 16 * C                    # block centre
    q = lambda u, v: (cx + u * C - v * S, cy - u * S - v * C)
    f.poly([q(-24, -16), q(24, -16), q(24, 16), q(-24, 16)], "fm s-ink sw1", True)
    f.raw(f'<circle class="fi" cx="{n(cx)}" cy="{n(cy)}" r="3"/>')
    return cx, cy

@fig("axes", "The same block on the same slope. With horizontal and vertical axes both unknowns appear in both equations. With axes along and across the slope, only the weight needs resolving and each equation has one unknown.")
def _():
    f = Fig(330, 494, "A 500 newton block at rest on a 25 degree slope, drawn twice. First drawing: weight W downwards, normal force R at right angles to the slope and friction F up the slope, with horizontal and vertical axes. Second drawing: the same forces with axes along and across the slope, and the weight replaced by dashed components W sin 25 down the slope and W cos 25 into the slope.")
    for y0, kind in ((14, 0), (272, 1)):
        f.text(165, y0 + 2, ("(a) axes horizontal and vertical" if kind == 0 else "(b) axes along and across the slope"), "tl tb")
        cx, cy = slope(f, y0 + 16)
        rx, ry = cx - K * R * S, cy - K * R * C
        fx, fy = cx + K * F * C, cy - K * F * S
        f.line(cx, cy, rx, ry, "c3 sw2", "ahs"); f.text(rx - 8, ry + 2, "R", "tl", "end")
        f.line(cx, cy, fx, fy, "c2 sw2", "ahs"); f.text(fx + 6, fy - 4, "F", "tl", "start")
        if kind == 0:
            f.line(cx, cy, cx, cy + K * W, "c1 sw2", "ahs"); f.text(cx + 9, cy + K * W, "W", "tl", "start")
            ox, oy = 268, y0 + 80
            f.line(ox, oy, ox + 34, oy, "ln-m", "ahs"); f.line(ox, oy, ox, oy - 34, "ln-m", "ahs")
            f.text(ox + 42, oy + 5, "x", "tl", "start"); f.text(ox, oy - 42, "y")
        else:
            a = (cx - K * W * S * C, cy + K * W * S * S)      # W sin25 down the slope
            b = (cx + K * W * C * S, cy + K * W * C * C)      # W cos25 into the slope
            f.line(cx, cy, *a, "c1 sw2 dash", "ahs"); f.line(cx, cy, *b, "c1 sw2 dash", "ahs")
            f.text(a[0] - 10, a[1] - 22, "W sin 25°", "tl", "end")
            f.text(b[0] + 8, b[1] + 2, "W cos 25°", "tl", "start")
            ox, oy = 268, y0 + 80
            f.line(ox, oy, ox + 34 * C, oy - 34 * S, "ln-m", "ahs"); f.line(ox, oy, ox - 34 * S, oy - 34 * C, "ln-m", "ahs")
            f.text(ox + 34 * C + 8, oy - 34 * S + 2, "x", "tl", "start"); f.text(ox - 34 * S - 2, oy - 34 * C - 8, "y")
    f.text(165, 236, "x: F cos 25° = R sin 25°", "ts"); f.text(165, 253, "y: R cos 25° + F sin 25° = W", "ts")
    f.text(165, 470, "along: F = W sin 25°", "ts"); f.text(165, 487, "across: R = W cos 25°", "ts")
    return f

# log-log data: cantilever tip deflection against length
L_DATA = [0.2, 0.4, 0.6, 0.8]; D_DATA = [0.097, 0.76, 2.62, 6.10]

@fig("loglog", "Tip deflection of a cantilever against its length, both on log scales. The points lie on a straight line, so the law is a power law, and the slope of the line is the power.")
def _():
    f = Fig(340, 300, "Log-log graph of tip deflection in millimetres against length in metres. Four points at 0.2, 0.4, 0.6 and 0.8 metres with deflections 0.097, 0.76, 2.62 and 6.10 millimetres lie on a straight line. A slope triangle from the first to the last point has a run of 0.602 and a rise of 1.80, both in decades.")
    X = lambda L: 58 + (log10(L) - log10(0.1)) * 262            # one decade = 262 px
    Y = lambda d: 250 - (log10(d) - log10(0.05)) * 96           # one decade = 96 px
    f.line(58, 250, 326, 250, "ax"); f.line(58, 250, 58, 20, "ax")
    for L, t in ((0.1, "0.1"), (0.2, "0.2"), (0.4, "0.4"), (0.6, "0.6"), (1.0, "1")):
        f.line(X(L), 250, X(L), 255, "ln-m thin", None, False); f.text(X(L), 268, t, "ts")
    for d, t in ((0.1, "0.1"), (1, "1"), (10, "10")):
        f.line(53, Y(d), 58, Y(d), "ln-m thin", None, False); f.text(48, Y(d) + 4, t, "ts", "end")
    x0, y0, x1, y1 = X(0.2), Y(D_DATA[0]), X(0.8), Y(D_DATA[-1])
    f.line(x0, y0, x1, y1, "c1 sw2")
    for L, d in zip(L_DATA, D_DATA):
        f.raw(f'<circle class="fi" cx="{n(X(L))}" cy="{n(Y(d))}" r="3.5"/>')
    f.line(x0, y0, x1, y0, "ln-m thin dash"); f.line(x1, y0, x1, y1, "ln-m thin dash")
    f.text((x0 + x1) / 2, y0 - 7, "run 0.602")
    f.text(x1 - 7, (y0 + y1) / 2 + 24, "rise 1.80", "tl", "end")
    f.text(192, 292, "length L / m (log scale)")
    f.text(66, 20, "deflection δ / mm (log scale)", "tl", "start")
    return f

@fig("phasor", "An arrow of length V₀ turning at a steady rate. Its height at each moment, plotted against the angle turned, is the sine wave V₀ sin ωt.")
def _():
    f = Fig(340, 196, "Left: an arrow of length V0 drawn from the centre of a circle at 50 degrees to the horizontal, turning anticlockwise. Right: a graph of its height against the angle turned from 0 to 360 degrees, a sine wave. A dashed line joins the tip of the arrow to the point at 50 degrees on the wave.")
    cx, cy, r, th = 68, 100, 56, radians(50)
    f.raw(f'<circle class="ln-m thin" fill="none" cx="{cx}" cy="{cy}" r="{r}"/>')
    f.line(cx - r - 6, cy, cx + r + 6, cy, "ax", None, False)
    tx, ty = cx + r * cos(th), cy - r * sin(th)
    f.line(cx, cy, tx, ty, "c1 sw2", "ahs")
    f.text(cx + 2, cy - 30, "V₀", "tl", "end")
    f.raw(f'<path class="ln thin" d="M{n(cx+20)} {n(cy)}A20 20 0 0 0 {n(cx+20*cos(th))} {n(cy-20*sin(th))}"/>')
    f.text(cx + 24, cy - 6, "ωt", "tl", "start")
    gx = lambda deg: 146 + deg * 0.5
    f.line(146, cy, 332, cy, "ax", None, False); f.line(146, 30, 146, 170, "ax", None, False)
    f.poly([(gx(a), cy - r * sin(radians(a))) for a in range(0, 361, 6)], "c2 sw2")
    f.line(tx, ty, gx(50), ty, "ln-m thin dash", None, False)
    f.raw(f'<circle class="fi" cx="{n(gx(50))}" cy="{n(ty)}" r="3.5"/>')
    for a, t in ((180, "180°"), (360, "360°")):
        f.line(gx(a), cy - 3, gx(a), cy + 3, "ln-m thin", None, False); f.text(gx(a) - 6, cy + 16 if a == 180 else cy - 6, t, "ts", "end")
    f.text(152, 24, "height = V₀ sin ωt", "tl", "start")
    f.text(240, 186, "angle turned ωt", "ts")
    f.text(cx, 186, "turning arrow", "ts")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn(); f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
