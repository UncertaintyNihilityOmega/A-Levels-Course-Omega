# data/eng.mechanics.figs.py: draws the figures of eng.mechanics and checks the labels.
# Run: py data/eng.mechanics.figs.py [name]   (prints SVG to paste; "check" lists label clashes only)
import sys, re
from math import sin, cos, asin, acos, atan2, sqrt, pi, radians, degrees, hypot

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
    def circle(s, x, y, r, c, check=True):
        s.o.append(f'<circle class="{c}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
        if check: s.segs += [(x + r * cos(k * pi / 12), y + r * sin(k * pi / 12), x + r * cos((k + 1) * pi / 12), y + r * sin((k + 1) * pi / 12)) for k in range(24)]
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name, skip=()):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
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

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

def arc(f, cx, cy, r, a0, a1, c, head=True, check=True):
    """arc from angle a0 to a1 (degrees, anticlockwise positive, y up)"""
    p = lambda a: (cx + r * cos(radians(a)), cy - r * sin(radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    m = ' marker-end="url(#ahs)"' if head else ""
    f.raw(f'<path class="{c}" d="M{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 {large} {sweep} {n(x1)} {n(y1)}"{m}/>')
    if check:
        pts = [p(a0 + (a1 - a0) * i / 16) for i in range(17)]
        f.segs += [(*pts[i], *pts[i + 1]) for i in range(16)]

@fig("motion", "The four basic types of motion. A mechanism takes one of them in and gives another out.")
def _():
    f = Fig(330, 196, "Four types of motion. Linear: a single straight arrow, as on a conveyor. Rotary: a circular arrow, as on a motor shaft. Reciprocating: a straight arrow with a head at each end, as for a piston. Oscillating: a curved arrow with a head at each end, as for a windscreen wiper.")
    f.line(45, 40, 125, 40, "c1 sw2", "ahs"); f.text(85, 74, "linear", "tl tb"); f.text(85, 90, "conveyor belt", "ts")
    arc(f, 250, 38, 24, 100, -220, "c1 sw2"); f.text(250, 80, "rotary", "tl tb"); f.text(250, 96, "motor shaft", "ts")
    f.line(85, 135, 125, 135, "c1 sw2", "ahs"); f.line(85, 135, 45, 135, "c1 sw2", "ahs"); f.text(85, 163, "reciprocating", "tl tb"); f.text(85, 179, "piston", "ts")
    arc(f, 250, 170, 46, 90, 45, "c1 sw2"); arc(f, 250, 170, 46, 90, 135, "c1 sw2")
    f.text(250, 163, "oscillating", "tl tb"); f.text(250, 179, "wiper blade", "ts")
    return f

@fig("levers", "The three classes of lever. What matters is which of the three points is in the middle.")
def _():
    f = Fig(330, 310, "Three levers. First class: the fulcrum is between the effort and the load, as in a crowbar. Second class: the load is between the fulcrum and the effort, as in a wheelbarrow. Third class: the effort is between the fulcrum and the load, as in the forearm.")
    def ful(x, y): f.poly([(x, y + 1), (x - 9, y + 16), (x + 9, y + 16)], "f2 s-ink sw1", True)
    def load(x, y): f.line(x, y - 30, x, y - 4, "c1 sw2", "ahs"); f.text(x, y - 40, "load")
    def down(x, y): f.line(x, y - 30, x, y - 4, "c3 sw2", "ahs"); f.text(x, y - 40, "effort")
    def up(x, y): f.line(x, y + 30, x, y + 5, "c3 sw2", "ahs"); f.text(x, y + 46, "effort")
    y = 56; f.line(40, y, 230, y, "ln thick"); ful(100, y); load(45, y); down(225, y); f.text(284, y - 2, "1st class"); f.text(284, y + 14, "crowbar", "ts")
    y = 134; f.line(40, y, 230, y, "ln thick"); ful(45, y); load(115, y); up(225, y); f.text(284, y - 2, "2nd class"); f.text(284, y + 14, "wheelbarrow", "ts")
    y = 260; f.line(40, y, 230, y, "ln thick"); ful(45, y); up(105, y); load(225, y); f.text(284, y - 2, "3rd class"); f.text(284, y + 14, "forearm", "ts")
    return f

@fig("tackle", "A rope tackle, drawn simply. Four lengths of rope hold up the lower block, so the effort end must move four times as far as the load.")
def _():
    f = Fig(300, 232, "Pulley tackle with a fixed upper block and a moving lower block carrying the load. Four vertical lengths of rope join the blocks. The free end of the rope is pulled down with the effort.")
    f.line(50, 14, 200, 14, "ln thick")
    f.raw('<rect class="fm s-ink sw1" x="70" y="15" width="100" height="26" rx="6"/>'); f.segs += [(70, 41, 170, 41), (70, 15, 70, 41), (170, 15, 170, 41)]
    f.raw('<rect class="fm s-ink sw1" x="70" y="150" width="100" height="26" rx="6"/>'); f.segs += [(70, 150, 170, 150), (70, 176, 170, 176), (70, 150, 70, 176), (170, 150, 170, 176)]
    for k, x in enumerate((84, 108, 132, 156)): f.line(x, 41, x, 150, "ln")
    f.line(170, 28, 230, 28, "ln"); f.line(230, 28, 230, 100, "ln"); f.line(230, 100, 230, 130, "c3 sw2", "ahs")
    f.text(230, 147, "effort E")
    f.line(120, 176, 120, 210, "c1 sw2", "ahs"); f.text(131, 204, "load W", anchor="start")
    f.text(38, 92, "4 lengths", "ts"); f.text(38, 106, "of rope", "ts")
    return f

def gear(f, x, y, N, m, c):
    """drawing convention for a gear: outside circle, pitch circle dashed"""
    f.circle(x, y, N * m / 2 + m, c, False); f.circle(x, y, N * m / 2, "ln-m thin dash", False)

@fig("compound", "A compound train, drawn as on an engineering drawing with pitch circles dashed. Gears 2 and 3 are fixed to one shaft, so they turn together; gears 3 and 4 are in front of gears 1 and 2.")
def _():
    f = Fig(352, 246, "Compound gear train seen end on. Gear 1 with 15 teeth turns clockwise and drives gear 2 with 45 teeth anticlockwise. Gear 3 with 15 teeth is on the same shaft as gear 2 and turns anticlockwise with it. Gear 3 drives gear 4 with 60 teeth clockwise.")
    m = 3; y = 112
    x1 = 30; x2 = x1 + m * (15 + 45) / 2; x4 = x2 + m * (15 + 60) / 2
    gear(f, x1, y, 15, m, "fm s-ink sw1"); gear(f, x2, y, 45, m, "f2 s-ink sw1"); gear(f, x4, y, 60, m, "f1 s-ink sw1"); gear(f, x2, y, 15, m, "fm s-ink sw1")
    for x in (x1, x2, x4): f.circle(x, y, 3.5, "fi", False)
    arc(f, x1, y, 34, 140, 40, "c1 sw2")
    arc(f, x2, y, 44, 60, 120, "c1 sw2")
    arc(f, x4, y, 40, 140, 40, "c1 sw2")
    f.text(x1, 168, "1: 15"); f.text(x2 - 30, 196, "2: 45"); f.text(x2, y + 40, "3: 15", "tl halo"); f.text(x4 + 36, y + 30, "4: 60", "tl halo")
    f.text(x1, 182, "driver", "ts"); f.text(x4, 226, "output", "ts")
    return f

@fig("epicyclic", "An epicyclic (planetary) gear set, drawn with pitch circles dashed. The planets are carried round by the carrier and mesh with both the sun and the ring.")
def _():
    f = Fig(360, 276, "Epicyclic gear set. A sun gear in the centre, three planet gears around it, a ring gear with internal teeth around the planets, and a carrier joining the centres of the planets to the central axis.")
    m = 3; cx, cy = 136, 138; Ns, Np, Nr = 30, 24, 78
    R = Nr * m / 2 + 3 * m
    psis = [radians(a) for a in (90, 210, 330)]
    d = (Ns + Np) * m / 2
    f.circle(cx, cy, R, "f2 s-ink sw1", False); f.circle(cx, cy, Nr * m / 2 - m, "fp s-ink sw1", False); f.circle(cx, cy, Nr * m / 2, "ln-m thin dash", False)
    gear(f, cx, cy, Ns, m, "f1 s-ink sw1")
    cents = []
    for a in psis:
        x, y = cx + d * cos(a), cy - d * sin(a); cents.append((x, y))
        gear(f, x, y, Np, m, "fm s-ink sw1")
    for x, y in cents: f.line(cx, cy, x, y, "c1 sw3", None, False)
    for x, y in cents: f.circle(x, y, 5, "fp s-ink sw1", False)
    f.circle(cx, cy, 7, "fp s-ink sw1", False)
    def lead(px, py, lx, ly, t):
        f.line(px, py, lx - 12, ly - 4, "ln thin", None, False); f.circle(px, py, 2.5, "fi", False)
        f.text(lx - 6, ly, t, "tl", "start")
    a = radians(38); lead(cx + (R - 4) * cos(a), cy - (R - 4) * sin(a), 300, 40, "ring")
    lead(cents[0][0] + 18, cents[0][1] - 4, 310, 92, "planet")
    lead(cx + 30, cy - 6, 310, 146, "sun")
    mx, my = (cx + cents[2][0]) / 2, (cy + cents[2][1]) / 2
    lead(mx, my, 300, 230, "carrier")
    return f

@fig("belt", "A belt drive. The driver pulls the lower side of the belt, which is the tight side, with tension T₁. The upper, slack side has the smaller tension T₂.")
def _():
    f = Fig(352, 208, "Belt drive with a small driving pulley on the left turning clockwise and a large driven pulley on the right. The lower, tight side of the belt has tension T1 and the upper, slack side has tension T2, both pulling the small pulley towards the large one. The angle theta b is the angle of wrap on the small pulley.")
    cx1, cx2, cy, r, R = 74, 254, 104, 32, 66
    al = asin((R - r) / (cx2 - cx1))
    def P(cx, rad, ang): return (cx + rad * cos(ang), cy - rad * sin(ang))
    top1, bot1 = P(cx1, r, pi / 2 + al), P(cx1, r, -pi / 2 - al)
    top2, bot2 = P(cx2, R, pi / 2 + al), P(cx2, R, -pi / 2 - al)
    f.circle(cx1, cy, r - 1.5, "fm s-ink sw1", False); f.circle(cx2, cy, R - 1.5, "fm s-ink sw1", False)
    f.raw(f'<path class="ln thick" d="M{n(top1[0])} {n(top1[1])}L{n(top2[0])} {n(top2[1])}A{R} {R} 0 1 1 {n(bot2[0])} {n(bot2[1])}L{n(bot1[0])} {n(bot1[1])}A{r} {r} 0 0 1 {n(top1[0])} {n(top1[1])}"/>')
    f.segs += [(*top1, *top2), (*bot1, *bot2)]
    f.circle(cx1, cy, 3, "fi", False); f.circle(cx2, cy, 3, "fi", False)
    def beside(p, q, off, t0, t1, c):
        ux, uy = q[0] - p[0], q[1] - p[1]; L = hypot(ux, uy); ux, uy = ux / L, uy / L
        nx, ny = -uy, ux
        a = (p[0] + ux * t0 + nx * off, p[1] + uy * t0 + ny * off); b = (p[0] + ux * t1 + nx * off, p[1] + uy * t1 + ny * off)
        f.line(*a, *b, c, "ahs")
    beside(top1, top2, -10, 16, 66, "c1 sw2"); beside(bot1, bot2, 10, 16, 66, "c1 sw2")
    f.text(92, 40, 'T<tspan class="ts" dy="3">2</tspan><tspan dy="-3"> slack</tspan>')
    f.text(92, 174, 'T<tspan class="ts" dy="3">1</tspan><tspan dy="-3"> tight</tspan>')
    # wrap angle on the small pulley
    a0 = degrees(pi / 2 + al); a1 = 360 - a0
    arc(f, cx1, cy, 22, a0, a1, "c3", False, False)
    f.text(cx1 - 12, cy + 4, 'θ<tspan class="ts" dy="3">b</tspan>')
    f.text(20, 72, "driver", "ts", "middle")
    arc(f, cx1, cy, 42, 205, 155, "c2 sw2", True, False)
    f.text(cx2, cy + 30, "driven", "ts")
    f.text(176, 199, "belt speed v", "ts")
    return f

def cam_s(deg, h=20.0):
    d = deg % 360
    if d < 120: return h / 2 * (1 - cos(pi * d / 120))
    if d < 180: return h
    if d < 300: return h / 2 * (1 + cos(pi * (d - 180) / 120))
    return 0.0

@fig("cam", "A plate cam with a knife-edge follower, and its displacement diagram. Both are drawn from the same function: at angle θ the follower sits s higher than at the start.")
def _():
    f = Fig(340, 300, "Top: a cam turning anticlockwise under a knife-edge follower that slides in a guide. Bottom: the displacement diagram of the follower. It rises 20 millimetres from 0 to 120 degrees, dwells from 120 to 180 degrees, returns from 180 to 300 degrees and dwells again from 300 to 360 degrees.")
    cx, cy, k, rb = 112, 104, 1.3, 30.0
    pts = []
    for th in range(0, 360, 6):
        a = radians(90 - th); r = k * (rb + cam_s(th))
        pts.append((cx + r * cos(a), cy - r * sin(a)))
    f.poly(pts, "fm s-ink sw1", True)
    f.circle(cx, cy, k * rb, "ln-m thin dash", False)
    f.circle(cx, cy, 4, "fi", False)
    tip = cy - k * rb
    f.poly([(cx, tip), (cx - 6, tip - 12), (cx - 6, 14), (cx + 6, 14), (cx + 6, tip - 12)], "f2 s-ink sw1", True)
    for x in (cx - 15, cx + 7): f.raw(f'<rect class="fm2 s-ink sw1" x="{x}" y="26" width="8" height="18"/>'); f.segs += [(x, 26, x + 8, 26), (x, 44, x + 8, 44)]
    arc(f, cx, cy, 62, 150, 215, "c1 sw2")
    f.text(146, 22, "knife-edge follower", "tl", "start"); f.text(146, 38, "in a guide", "ts", "start")
    f.text(182, 106, "cam", "tl", "start"); f.text(182, 122, "dashed: base circle", "ts", "start")
    f.text(30, 100, "ω", "tl")
    # displacement diagram
    X = lambda d: 44 + d * 0.78; Y = lambda s: 264 - s * 3.0
    f.line(44, Y(0), X(360) + 8, Y(0), "ax", None, False); f.line(44, Y(0), 44, Y(20) - 22, "ax", None, False)
    P = [(X(d), Y(cam_s(d))) for d in range(0, 361, 10)]
    f.poly(P, "c1 sw2")
    for d in (120, 180, 300): f.line(X(d), Y(0), X(d), Y(20) - 14, "ln-m thin dash", None, False)
    for d, t in ((60, "rise"), (150, "dwell"), (240, "return"), (330, "dwell")): f.text(X(d), Y(20) - 9, t, "ts")
    for d in (0, 120, 180, 300, 360): f.text(X(d), 280, str(d), "ts")
    f.text(38, Y(20) + 4, "20", "ts", "end"); f.text(38, Y(0) + 4, "0", "ts", "end")
    f.text(8, 172, "s / mm", "tl", "start"); f.text(X(180), 296, "cam angle θ / °", "ts")
    return f

def cam2_s(d):
    """the model answer of the displacement-diagram exam question: SHM rise 30 mm, dwell, SHM return, dwell"""
    if d <= 150: return 15 * (1 - cos(pi * d / 150))
    if d <= 210: return 30.0
    if d <= 300: return 15 * (1 + cos(pi * (d - 210) / 90))
    return 0.0

@fig("camq", "The displacement diagram for the cam of this question.")
def _():
    f = Fig(340, 190, "Displacement diagram. The follower rises 30 millimetres with simple harmonic motion from 0 to 150 degrees, dwells to 210 degrees, returns with simple harmonic motion from 210 to 300 degrees and dwells to 360 degrees.")
    X = lambda d: 44 + d * 0.78
    Y = lambda v: 150 - v * 3.0
    f.line(44, 150, X(360) + 8, 150, "ax", check=False); f.line(44, 150, 44, 36, "ax", check=False)
    f.poly([(X(d), Y(cam2_s(d))) for d in range(0, 361, 5)], "c1 sw2")
    for d, v in ((150, 30), (210, 30), (300, 0)):
        if v: f.line(X(d), 150, X(d), Y(v) + 3, "ln-m thin dash")
    f.line(44, Y(30), X(150) - 3, Y(30), "ln-m thin dash")
    for d in (0, 150, 210, 300, 360): f.text(X(d), 166, str(d), "ts")
    f.text(38, Y(30) + 4, "30", "ts", "end"); f.text(38, 154, "0", "ts", "end")
    f.text(8, 24, "s / mm", "tl", "start"); f.text(X(180), 184, "cam angle θ / °", "ts")
    f.text(X(75), 52, "rise", "ts"); f.text(X(180), 52, "dwell", "ts"); f.text(X(268), 52, "return", "ts"); f.text(X(332), 140, "dwell", "ts")
    return f

@fig("crank", "The slider-crank. The crank of radius r turns through θ; the connecting rod of length l pushes the slider, whose distance from the crank centre is x.")
def _():
    f = Fig(340, 172, "Slider-crank mechanism. A crank of length r rotates about O at angle theta to the horizontal. A connecting rod of length l joins the crank pin to a piston sliding along the horizontal line through O. The distance from O to the piston pin is x.")
    ox, oy, r, l, th = 62, 92, 44.0, 150.0, radians(52)
    ax, ay = ox + r * cos(th), oy - r * sin(th)
    bx = ox + r * cos(th) + sqrt(l * l - (r * sin(th)) ** 2)
    f.line(ox - 10, oy, 318, oy, "ln-m thin dash", None, False)
    f.circle(ox, oy, r, "ln-m thin dash", False)
    f.raw(f'<rect class="fm s-ink sw1" x="{n(bx - 20)}" y="{oy - 17}" width="40" height="34"/>')
    f.line(bx - 40, oy - 21, 326, oy - 21, "ln", None, False); f.line(bx - 40, oy + 21, 326, oy + 21, "ln", None, False)
    f.line(ox, oy, ax, ay, "ln thick"); f.line(ax, ay, bx, oy, "c1 sw3")
    for x, y in ((ox, oy), (ax, ay), (bx, oy)): f.circle(x, y, 4, "fp s-ink sw1", False)
    arc(f, ox, oy, 17, 0, 52, "c3", False, False)
    f.text(ox + 25, oy - 6, "θ"); f.text((ox + ax) / 2 - 11, (oy + ay) / 2 - 4, "r"); f.text((ax + bx) / 2 + 8, (ay + oy) / 2 - 8, "l")
    f.text(ox - 12, oy + 16, "O"); f.text(bx, oy - 30, "slider (piston)")
    for x in (ox, bx): f.line(x, oy + 30, x, 156, "ln-m thin", None, False)
    f.line((ox + bx) / 2 - 12, 150, ox, 150, "ln-m thin", "ahs", False); f.line((ox + bx) / 2 + 12, 150, bx, 150, "ln-m thin", "ahs", False)
    f.text((ox + bx) / 2, 154, "x")
    return f

def circle_cross(c0, r0, c1, r1, upper=True):
    dx, dy = c1[0] - c0[0], c1[1] - c0[1]; d = hypot(dx, dy)
    a = (r0 * r0 - r1 * r1 + d * d) / (2 * d); h = sqrt(r0 * r0 - a * a)
    mx, my = c0[0] + a * dx / d, c0[1] + a * dy / d
    p = (mx - h * dy / d, my + h * dx / d); q = (mx + h * dy / d, my - h * dx / d)
    return max(p, q, key=lambda v: v[1]) if upper else min(p, q, key=lambda v: v[1])

@fig("fourbar", "A four-bar linkage: three moving links and the fixed frame. Here the crank turns fully and the rocker swings to and fro.")
def _():
    f = Fig(340, 196, "Four-bar linkage with ground link 100 millimetres between two fixed pivots, crank 40, coupler 120 and rocker 80 millimetres. The crank turns, the coupler connects the crank to the rocker, and the rocker swings about the second pivot.")
    k = 1.55; g, a, b, c = 100, 40, 120, 80; th = radians(65)
    O2 = (0, 0); O4 = (g, 0); A = (a * cos(th), a * sin(th)); B = circle_cross(A, b, O4, c)
    T = lambda p: (78 + k * p[0], 160 - k * p[1])
    o2, o4, pa, pb = T(O2), T(O4), T(A), T(B)
    f.line(*o2, *o4, "ln-m thick")
    arc(f, o2[0], o2[1], 26, 175, 95, "c2 sw2", True, False)
    f.line(*o2, *pa, "c1 sw3"); f.line(*pa, *pb, "ln thick"); f.line(*o4, *pb, "c3 sw3")
    for p in (o2, o4):
        f.poly([(p[0], p[1]), (p[0] - 9, p[1] + 14), (p[0] + 9, p[1] + 14)], "f2 s-ink sw1", True, False)
    for p in (o2, o4, pa, pb): f.circle(p[0], p[1], 4, "fp s-ink sw1", False)
    f.text((o2[0] + o4[0]) / 2, 178, "ground 100")
    f.text(pa[0] - 38, pa[1] - 4, "crank 40")
    f.text((pa[0] + pb[0]) / 2 - 10, (pa[1] + pb[1]) / 2 - 17, "coupler 120")
    f.text((o4[0] + pb[0]) / 2 + 46, (o4[1] + pb[1]) / 2, "rocker 80")
    return f

@fig("cylinder", "A double-acting pneumatic cylinder. On the return stroke the rod takes up part of the piston face, so the same pressure gives less force.")
def _():
    f = Fig(340, 214, "Two views of a double-acting pneumatic cylinder. Extending: air pushes on the whole back face of the piston, diameter D. Retracting: air pushes on the rod side, where the rod of diameter d takes up part of the face.")
    for y, ext in ((46, True), (150, False)):
        px = 130 if ext else 150
        f.raw(f'<rect class="{"f1" if ext else "fp"}" x="30" y="{y - 22}" width="{px - 30}" height="44"/>')
        f.raw(f'<rect class="{"fp" if ext else "f1"}" x="{px}" y="{y - 22}" width="{230 - px}" height="44"/>')
        f.raw(f'<rect class="f2 s-ink sw1" x="{px - 7}" y="{y - 22}" width="14" height="44"/>')
        f.raw(f'<rect class="fm s-ink sw1" x="{px + 7}" y="{y - 7}" width="{276 - px - 7}" height="14"/>')
        f.line(30, y - 22, 230, y - 22, "ln thick", None, False); f.line(30, y + 22, 230, y + 22, "ln thick", None, False)
        f.line(30, y - 22, 30, y + 22, "ln thick", None, False); f.line(230, y - 22, 230, y - 7, "ln thick", None, False); f.line(230, y + 7, 230, y + 22, "ln thick", None, False)
        if ext:
            f.line(70, 90, 70, y + 26, "c1 sw2", "ahs"); f.text(82, 86, "air in", "ts", "start")
            f.line(282, y, 312, y, "c3 sw2", "ahs"); f.text(304, y - 12, "F", "tl")
            f.text(130, 14, "extend: area πD²/4")
        else:
            f.line(196, 196, 196, y + 26, "c1 sw2", "ahs"); f.text(208, 192, "air in", "ts", "start")
            f.line(316, y, 286, y, "c3 sw2", "ahs"); f.text(304, y - 12, "F", "tl")
            f.text(150, 118, "retract: area π(D² − d²)/4")
    f.text(248, 70, "rod d", "ts", "start"); f.text(22, 50, "D", "tl", "end")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        if want and want[0] != "check" and k not in want: continue
        f = fn()
        f.check(k)
        if want[:1] != ["check"]:
            print(f"=== {k}"); print(f.svg(cap))
