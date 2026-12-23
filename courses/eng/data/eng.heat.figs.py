# data/eng.heat.figs.py: draws the figures of eng.heat from the chapter's numbers and checks the labels.
# Run: py data/eng.heat.figs.py [name|all]   (prints compact SVG; with no name it only lists label clashes)
import sys, re
from math import exp, log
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
        if check: s.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
    def raw(s, t): s.o.append(t)
    def rect(s, x, y, w, h, c): s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); t = re.sub("&[a-z]+;", "x", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(81):
                t = i / 80; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")
def res(f, x0, x1, y, w=None, h=10):
    """IEC resistor between two nodes"""
    w = w or min(34, (x1 - x0) * 0.62); m = (x0 + x1) / 2
    f.line(x0, y, m - w / 2, y, "ln"); f.line(m + w / 2, y, x1, y, "ln")
    f.rect(m - w / 2, y - h / 2, w, h, "f2 s-ink sw1")
    f.segs += [(m - w / 2, y - h / 2, m + w / 2, y - h / 2), (m - w / 2, y + h / 2, m + w / 2, y + h / 2)]
def node(f, x, y): f.raw(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="2.8"/>')
FIGS = {}
def fig(name, cap, cls="fig small"):
    def d(fn): FIGS[name] = (fn, cap, cls); return fn
    return d

@fig("wall", "Temperature through the insulated cavity wall, 20 °C inside and 0 °C outside, with the chain of resistances of one square metre (m² K/W) underneath. The biggest resistance takes the biggest share of the temperature drop.")
def _():
    f = Fig(344, 268, "Section through a wall, outside on the left: brick 102.5 mm, cavity 50 mm, mineral wool 100 mm, block 100 mm. The temperature line rises from 0 degrees outside to 0.2 at the brick face, 1.1 and 2.1 across brick and cavity, climbs steeply to 15.7 across the wool, then 19.3 at the inside face and 20 in the room. The 12 degree dew point line crosses it inside the wool. Below, six resistances in series: 0.04, 0.17, 0.18, 2.50, 0.67 and 0.13.")
    k = 0.72; film = 26; x0 = 30
    widths = [film, 102.5 * k, 50 * k, 100 * k, 100 * k, film]
    xs = [x0]
    for w in widths: xs.append(xs[-1] + w)
    top, bot = 40, 190
    Y = lambda T: bot - 8 - (bot - 8 - top - 8) * T / 20
    for i, c in ((1, "fm2"), (3, "f2"), (4, "fm")):
        f.rect(xs[i], top, widths[i], bot - top, c + " s-ink sw1")
    f.line(xs[2], top, xs[3], top, "ln thin", check=False); f.line(xs[2], bot, xs[3], bot, "ln thin", check=False)
    for x in xs[1:6]: f.line(x, top, x, bot, "ln thin", check=False)
    for i, t, y in ((1, "brick", 32), (2, "cavity", 18), (3, "wool", 32), (4, "block", 18)):
        f.text((xs[i] + xs[i + 1]) / 2, y, t)
    f.text(xs[0] + 8, 18, "outside"); f.text(xs[6] - 2, 34, "inside", "tl", "end")
    R = [0.04, 0.1025 / 0.6, 0.18, 2.5, 0.1 / 0.15, 0.13]; q = 20 / sum(R); T = [0]
    for r in R: T.append(T[-1] + q * r)
    f.poly([(xs[i], Y(T[i])) for i in range(7)], "c1 sw2")
    for i in range(1, 6): node(f, xs[i], Y(T[i]))
    f.line(xs[0], Y(12), xs[6], Y(12), "ln-m thin dash", check=False)
    f.text(xs[1] + 10, Y(12) - 6, "dew point", "tl", "start")
    f.text(24, Y(0) + 4, "0", "ts", "end"); f.text(24, Y(12) + 4, "12", "ts", "end"); f.text(24, Y(20) + 4, "20", "ts", "end")
    f.line(27, top, 27, bot, "ax", check=False); f.text(4, 36, "°C", "ts", "start")
    f.text(xs[3] - 4, Y(T[3]) - 8, "2.1", "tl", "end"); f.text(xs[4] + 8, Y(T[4]) + 17, "15.7", "tl", "start"); f.text(xs[5] + 3, Y(T[5]) + 18, "19.3", "tl", "start")
    y = 222
    for i in range(6):
        res(f, xs[i], xs[i + 1], y, w=min(34, widths[i] * 0.62))
    for i in range(7): node(f, xs[i], y)
    for i, t in enumerate(["0.04", "0.17", "0.18", "2.50", "0.67", "0.13"]):
        f.text((xs[i] + xs[i + 1]) / 2 + (-2 if i == 0 else 2 if i == 5 else 0), y + (36 if i in (0, 5, 2) else 22), t)
    return f

@fig("par", "Heat through a stud wall has two routes side by side. The two ends of both routes are at the same temperatures, so the resistances are in parallel.")
def _():
    f = Fig(330, 150, "Two resistances in parallel between a warm face on the right and a cold face on the left. Top route through mineral wool, 88 per cent of the area, 2.50 square metre kelvin per watt. Bottom route through timber studs, 12 per cent of the area, 0.83.")
    a, b = 60, 270
    for y, t1, t2 in ((45, "wool, 88% of area", "2.50"), (105, "studs, 12% of area", "0.83")):
        res(f, a + 20, b - 20, y, w=60, h=14)
        f.text(165, y - 14, t1); f.text(165, y + 24, t2)
    for x in (a + 20, b - 20): f.line(x, 45, x, 105, "ln")
    f.line(a - 20, 75, a + 20, 75, "ln"); f.line(b - 20, 75, b + 20, 75, "ln")
    for x in (a - 20, a + 20, b - 20, b + 20): node(f, x, 75)
    f.text(a - 24, 66, "cold"); f.text(b + 24, 66, "warm")
    return f

@fig("pipe", "A lagged pipe seen end on. Heat flows outwards through shells whose area grows with the radius.")
def _():
    f = Fig(330, 208, "Cross section of a pipe of inner radius r1 and outer radius r2 wrapped in insulation of outer radius r3. Arrows point outwards in the radial direction. Radii are labelled from the centre.")
    cx, cy = 130, 104; r1, r2, r3 = 38, 48, 94
    f.raw(f'<circle class="f2 s-ink sw1" cx="{cx}" cy="{cy}" r="{r3}"/><circle class="fm2 s-ink sw1" cx="{cx}" cy="{cy}" r="{r2}"/><circle class="fp s-ink sw1" cx="{cx}" cy="{cy}" r="{r1}"/>')
    node(f, cx, cy)
    from math import cos, sin, radians
    for ang, r, name in ((200, r1, "r₁"), (90, r2, "r₂"), (-25, r3, "r₃")):
        a = radians(ang); f.line(cx, cy, cx + r * cos(a), cy - r * sin(a), "ln thin", "ahs", check=False)
    f.text(cx - 14, cy - 2, "r₁"); f.text(cx + 9, cy - 24, "r₂", "tl", "start"); f.text(cx + 66, cy + 20, "r₃")
    for ang in (45, 135, 225, 315):
        a = radians(ang); f.line(cx + (r2 + 8) * cos(a), cy - (r2 + 8) * sin(a), cx + (r3 - 8) * cos(a), cy - (r3 - 8) * sin(a), "c1 sw2", "ahs", check=False)
    for r, ang, t, y in ((r1 - 14, 270, "steam", 170),):
        pass
    f.text(cx, cy + 24, "steam")
    f.line(cx + 40, cy - 20, 240, 44, "ln-m thin", check=False); f.text(244, 40, "steel wall", "tl", "start")
    f.line(cx + 78, cy + 40, 242, 168, "ln-m thin", check=False); f.text(244, 184, "insulation", "tl", "start")
    return f

@fig("hx", "The oil cooler with the same inlet temperatures and the same heat transferred, computed along its length. Counter-flow keeps the temperature difference more even, and larger on average.")
def _():
    f = Fig(340, 392, "Two graphs of temperature against position along a heat exchanger. Parallel flow: oil falls from 100 to 60 degrees while water rises from 20 to 44; the gap shrinks from 80 to 16 degrees. Counter flow: oil falls from 100 to 60 while water, flowing the other way, goes from 44 at the oil inlet end down to 20; the gap changes only from 56 to 40 degrees.")
    Ch, Cc = 1000, 0.4 * 4180; Q = 40000; tco = 20 + Q / Cc
    X = lambda s: 48 + 250 * s
    for panel, title, y0 in (("par", "Parallel flow", 0), ("counter", "Counter-flow", 196)):
        Y = lambda T: y0 + 170 - 1.35 * (T - 10)
        f.text(170, y0 + 16, title, "tl tb")
        f.line(48, y0 + 26, 48, y0 + 170, "ax"); f.line(48, y0 + 170, 308, y0 + 170, "ax")
        for T in (20, 60, 100): f.line(44, Y(T), 48, Y(T), "ax", check=False); f.text(40, Y(T) + 4, str(T), "ts", "end")
        hot, cold = [], []
        for i in range(31):
            s = i / 30
            if panel == "par":
                d0 = 80; k = log(80 / (60 - tco)); d = d0 * exp(-k * s)
                th = 100 - (d0 - d) / (1 + Ch / Cc); tc = th - d
            else:
                d0 = 100 - tco; k = log(d0 / 40); d = d0 * exp(-k * s)
                th = 100 - (d0 - d) / (1 - Ch / Cc); tc = th - d
            hot.append((X(s), Y(th))); cold.append((X(s), Y(tc)))
        f.poly(hot, "c1 sw2", arrow="ahs")
        if panel == "par": f.poly(cold, "c2 sw2 dash", arrow="ahs")
        else: f.poly(cold[::-1], "c2 sw2 dash", arrow="ahs")
        f.text(X(0.5), hot[15][1] - 9, "oil", "tl")
        f.text(X(0.5), cold[15][1] + 19, "water", "tl")
        if panel == "par":
            f.text(X(0) + 10, Y(100) - 4, "100", "tl", "start"); f.text(X(1) + 6, Y(60) - 3, "60", "tl", "start")
            f.text(X(1) + 6, Y(tco) + 12, "44", "tl", "start")
        else:
            f.text(X(0) + 10, Y(100) - 4, "100", "tl", "start"); f.text(X(1) + 6, Y(60) - 1, "60", "tl", "start")
            f.text(X(0) + 8, Y(tco) + 16, "44", "tl", "start"); f.text(X(1) + 6, Y(20) + 2, "20", "tl", "start")
    f.text(170, 386, "position along the exchanger", "ts")
    return f

@fig("sink", "The heat from the chip passes through three resistances in series on its way to the air. Each takes a temperature step of P times its resistance.")
def _():
    f = Fig(340, 200, "A chain from junction to air carrying 12 watts. Junction 121.6 degrees, then R jc 1.5 to the case at 103.6 degrees, then R cs 0.5 to the sink at 97.6 degrees, then R sa 4.8 to the air at 40 degrees. Above, a sketch of the chip bolted through a pad to a finned heat sink.")
    for k in range(7): f.rect(120 + 17 * k, 16, 7, 34, "f2 s-ink sw1")
    f.rect(120, 50, 109, 10, "f2 s-ink sw1"); f.rect(148, 60, 52, 6, "fa s-ink sw1"); f.rect(150, 66, 48, 20, "fi")
    f.text(108, 34, "heat sink", "tl", "end"); f.line(112, 30, 118, 30, "ln-m thin", check=False)
    f.text(240, 66, "pad", "tl", "start"); f.line(202, 63, 236, 63, "ln-m thin", check=False)
    f.text(240, 84, "chip", "tl", "start"); f.line(200, 79, 236, 79, "ln-m thin", check=False)
    xs = [30, 123, 216, 310]; y = 140
    for i, (name, val) in enumerate((("R_jc", "1.5"), ("R_cs", "0.5"), ("R_sa", "4.8"))):
        res(f, xs[i], xs[i + 1], y, w=40, h=12)
        m = (xs[i] + xs[i + 1]) / 2
        a, b = name.split("_")
        f.text(m, y - 13, f'{a}<tspan class="ts" dy="3">{b}</tspan>'); f.text(m, y + 22, val)
    for i, (name, T) in enumerate((("junction", "121.6"), ("case", "103.6"), ("sink", "97.6"), ("air", "40"))):
        node(f, xs[i], y); f.text(xs[i], y + 40, name); f.text(xs[i], y + 56, T + " °C")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap, cls) in FIGS.items():
        f = fn(); f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap, cls)); print()
    print("checked", len(FIGS), "figures")
