# data/eng.statics.figs.py: draws every figure of eng.statics from the solved statics and checks the labels.
# Run: py data/eng.statics.figs.py [name ...|all]   (prints compact SVG to paste; with no name lists label clashes only)
import sys, re
from math import sin, cos, tan, radians, hypot, pi, atan2, degrees

def n(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=False, check=True):
        a = ' marker-end="url(#ahs)"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check:
            p = pts + [pts[0]] if close else pts
            s.segs += [(*p[i], *p[i + 1]) for i in range(len(p) - 1)]
    def raw(s, t): s.o.append(t)
    def circle(s, x, y, r, c): s.o.append(f'<circle class="{c}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
    def text(s, x, y, t, c="tl", anchor="middle"):
        if not t: return
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (6 if "ts" in c else 7)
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

def force(f, x, y, fx, fy, k, c="c1 sw2", head=False):
    """arrow for force (fx right, fy up) at scale k px per unit; tail at (x, y), or head there if head=True"""
    dx, dy = fx * k, -fy * k
    if head: f.line(x - dx, y - dy, x, y, c, True)
    else: f.line(x, y, x + dx, y + dy, c, True)
def pin(f, x, y): f.poly([(x, y), (x - 8, y + 13), (x + 8, y + 13)], "f2 s-ink sw1", True); f.line(x - 13, y + 13, x + 13, y + 13, "ln thin")
def roller(f, x, y): f.circle(x, y + 6.5, 6, "f2 s-ink sw1"); f.line(x - 13, y + 13, x + 13, y + 13, "ln thin")
def hatch(f, x0, x1, y, up=False):
    f.line(x0, y, x1, y, "ln")
    d = -7 if up else 7
    f.raw('<path class="ln thin" d="' + "".join(f"M{n(x)} {n(y)}l-6 {d}" for x in range(int(x0) + 6, int(x1) + 1, 9)) + '"/>')
def wall(f, x, y0, y1, left=True):
    f.line(x, y0, x, y1, "ln thick")
    d = -7 if left else 7
    f.raw('<path class="ln thin" d="' + "".join(f"M{n(x)} {n(y)}l{d} 6" for y in range(int(y0) + 2, int(y1) - 3, 9)) + '"/>')
def dim(f, x0, x1, y, t, ticks=True):
    f.line(x0, y, x1, y, "ln-m thin")
    if ticks:
        for x in (x0, x1): f.line(x, y - 5, x, y + 5, "ln-m thin")
    f.text((x0 + x1) / 2, y + 15, t)
def vdim(f, x, y0, y1, t, side=1):
    f.line(x, y0, x, y1, "ln-m thin")
    for y in (y0, y1): f.line(x - 5, y, x + 5, y, "ln-m thin")
    f.text(x + 8 * side, (y0 + y1) / 2 + 4, t, "tl", "start" if side > 0 else "end")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("supports", "The common supports, and the forces each one can put on the body. Count the arrows: that is the number of unknowns the support brings.")
def _():
    f = Fig(340, 476, "Table of six supports. Roller: one force at right angles to the surface. Pin: two forces, H and V. Fixed support: two forces H and V and a moment M. Cable: one tension T along the cable. Smooth surface: one normal force N. Rough surface: normal force N and friction F.")
    rows = [("Roller", "1 unknown"), ("Pin", "2 unknowns"), ("Fixed (built in)", "3 unknowns"), ("Cable", "1 unknown"), ("Smooth surface", "1 unknown"), ("Rough surface", "2 unknowns")]
    for i, (name, count) in enumerate(rows):
        t = 6 + i * 78
        f.text(8, t + 12, name, "tl tb", "start"); f.text(332, t + 12, count, "ts", "end")
        y = t + 40
        if i == 0:
            f.line(40, y, 120, y, "ln thick"); roller(f, 52, y)
            f.line(200, y, 280, y, "ln thick"); force(f, 212, y + 3, 0, 1, 27, head=True); f.text(222, y + 24, "R", "tl", "start")
        if i == 1:
            f.line(52, y, 120, y, "ln thick"); pin(f, 52, y)
            f.line(204, y, 280, y, "ln thick"); force(f, 201, y, 1, 0, 30, head=True); force(f, 204, y + 3, 0, 1, 27, head=True); f.text(178, y - 7, "H"); f.text(214, y + 24, "V", "tl", "start")
        if i == 2:
            wall(f, 46, y - 18, y + 18); f.line(46, y, 120, y, "ln thick")
            f.line(208, y, 280, y, "ln thick"); force(f, 205, y, 1, 0, 30, head=True); force(f, 208, y + 3, 0, 1, 27, head=True)
            f.raw(f'<path class="c2 sw2" d="M222 {n(y + 17)}A19 19 0 0 0 222 {n(y - 17)}" marker-end="url(#ahs)"/>'); f.text(248, y - 9, "M"); f.text(181, y - 7, "H"); f.text(198, y + 24, "V", "tl", "end")
        if i == 3:
            hatch(f, 58, 98, y - 26, True); f.line(74, y - 26, 74, y, "ln"); f.line(74, y, 120, y, "ln thick")
            f.line(212, y, 280, y, "ln thick"); force(f, 212, y - 2, 0, 1, 28); f.text(222, y - 14, "T", "tl", "start")
        if i == 4:
            hatch(f, 40, 120, y + 8); f.poly([(62, y - 16), (98, y - 16), (98, y + 8), (62, y + 8)], "fm s-ink sw1", True)
            f.poly([(222, y - 16), (258, y - 16), (258, y + 8), (222, y + 8)], "fm s-ink sw1", True); force(f, 240, y + 9, 0, 1, 24, head=True); f.text(250, y + 27, "N", "tl", "start")
        if i == 5:
            hatch(f, 40, 120, y + 8); f.poly([(62, y - 16), (98, y - 16), (98, y + 8), (62, y + 8)], "fm s-ink sw1", True); f.line(30, y - 4, 58, y - 4, "ln-m sw2", True); f.text(30, y - 12, "push", "ts", "start")
            f.poly([(222, y - 16), (258, y - 16), (258, y + 8), (222, y + 8)], "fm s-ink sw1", True); force(f, 240, y + 9, 0, 1, 24, head=True); f.text(250, y + 27, "N", "tl", "start"); force(f, 256, y + 8, -1, 0, 30, "c2 sw2"); f.text(208, y + 15, "F")
    return f

# --- moment of an inclined force about A: B is 0.60 m right and 0.40 m up, F = 250 N at 40 degrees
@fig("moment", "The moment of the 250 N force about A, found two ways: force times the perpendicular distance d, or the moments of its two components.")
def _():
    f = Fig(340, 260, "Point A and point B, 0.60 metres to the right of A and 0.40 metres above it. A 250 newton force acts at B at 40 degrees above the horizontal. Its components, F cos 40 to the right and F sin 40 up, are shown dashed. The dashed line of action passes just below and to the right of A, and d is the perpendicular distance from A to that line.")
    ax, ay, k = 60, 200, 290
    bx, by = ax + 0.6 * k, ay - 0.4 * k
    c, s = cos(radians(40)), sin(radians(40))
    t = -0.6 * c - 0.4 * s; fx, fy = ax + (0.6 + t * c) * k, ay - (0.4 + t * s) * k
    f.line(bx, by, fx - 14 * c, fy + 14 * s, "ln-m thin dash")
    f.line(ax, ay, fx, fy, "ln thin")
    force(f, bx, by, 250 * c, 250 * s, 0.32); f.text(bx + 250 * c * 0.32 + 4, by - 250 * s * 0.32 - 4, "250 N", "tl", "start")
    force(f, bx, by, 250 * c, 0, 0.32, "c2 sw2 dash"); force(f, bx, by, 0, 250 * s, 0.32, "c2 sw2 dash")
    f.text(bx + 34, by + 18, "F cos 40°", "tl", "start"); f.text(bx - 6, by - 250 * s * 0.32 + 4, "F sin 40°", "tl", "end")
    f.circle(ax, ay, 4, "fi"); f.circle(bx, by, 4, "fi"); f.text(ax - 8, ay + 4, "A", "tl", "end"); f.text(bx - 6, by - 7, "B", "tl", "end")
    f.text((ax + fx) / 2 - 6, (ay + fy) / 2 + 12, "d", "tl", "end")
    dim(f, ax, bx, 232, "0.60 m"); f.line(ax, ay + 12, ax, 232, "ln-m thin dot", check=False)
    f.line(bx, by + 8, bx, ay, "ln-m thin dot", check=False); f.text(bx + 8, (ay + by) / 2 + 12, "0.40 m", "tl", "start")
    return f

@fig("shift", "Moving a force. Add two equal and opposite forces at A (dashed); they change nothing. The force at B and the upward force at A are then a couple, leaving the same force at A plus a couple Fd.")
def _():
    f = Fig(340, 300, "Three stages. First: a bar with point A at the left and a downward force F at point B, a distance d to the right. Second: two equal and opposite forces F are added at A, drawn dashed. Third: the force F now acts downward at A, together with a clockwise couple of size F times d.")
    for i, y in enumerate((48, 158, 250)):
        f.line(80, y, 260, y, "ln thick"); f.circle(80, y, 4, "fi"); f.circle(260, y, 4, "fi")
    y = 48; force(f, 260, y - 3, 0, -1, 36, head=True); f.text(270, y - 22, "F", "tl", "start"); f.text(68, y + 5, "A", "tl", "end"); f.text(272, y + 5, "B", "tl", "start"); dim(f, 80, 260, y + 18, "d")
    y = 158; force(f, 260, y - 3, 0, -1, 36, head=True); f.text(270, y - 22, "F", "tl", "start")
    force(f, 80, y + 3, 0, 1, 36, "c2 sw2 dash", head=True); force(f, 80, y - 3, 0, -1, 36, "c2 sw2 dash", head=True); f.text(70, y - 22, "F", "tl", "end"); f.text(70, y + 30, "F", "tl", "end")
    y = 250; force(f, 80, y - 3, 0, -1, 36, head=True); f.text(70, y - 22, "F", "tl", "end")
    f.raw(f'<path class="c2 sw2" d="M80 {y - 22}A22 22 0 0 1 80 {y + 22}" marker-end="url(#ahs)"/>'); f.text(110, y + 26, "couple Fd", "tl", "start")
    f.text(170, 118, "add a pair at A", "ts"); f.text(170, 212, "regroup", "ts")
    return f

# --- wall bracket: beam 1.2 m, tie at 35 deg, load 2.0 kN at 0.9 m, beam weight 0.40 kN at 0.6 m
T = (2.0 * 0.9 + 0.4 * 0.6) / (1.2 * sin(radians(35))); HA = T * cos(radians(35)); VA = 2.4 - T * sin(radians(35))
@fig("bracket", "Above: the bracket as built. Below: the free-body diagram of the arm AB alone, with every force drawn to the same scale.")
def _():
    f = Fig(340, 428, f"Top: a horizontal arm AB, 1.2 metres long, pinned to a wall at A, with a tie from B up to the wall at 35 degrees and a 2.0 kilonewton load hanging 0.9 metres from A. Bottom: free-body diagram of the arm: tension {T:.2f} kilonewtons along the tie at B, wall forces {HA:.2f} kilonewtons to the right and {VA:.2f} upwards at A, the 2.0 kilonewton load and the 0.40 kilonewton weight of the arm downwards.")
    X = lambda x: 60 + 180 * x; y = 196
    c, s = cos(radians(35)), sin(radians(35))
    f.text(8, 16, "(a) the bracket", "tl tb", "start")
    cy = y - 180 * 1.2 * tan(radians(35))
    wall(f, 50, 30, y + 24)
    f.line(X(0), y, X(1.2), y, "ln thick"); f.line(X(1.2), y, X(0), cy, "c2 sw2")
    f.circle(X(0), y, 4, "fp s-ink sw1"); f.circle(X(1.2), y, 4, "fp s-ink sw1"); f.circle(X(0), cy, 4, "fp s-ink sw1")
    f.line(X(0.9), y, X(0.9), y + 14, "ln thin"); f.poly([(X(0.9) - 12, y + 14), (X(0.9) + 12, y + 14), (X(0.9) + 12, y + 34), (X(0.9) - 12, y + 34)], "fm s-ink sw1", True)
    f.text(X(0.9) + 18, y + 30, "2.0 kN", "tl", "start")
    f.text(X(0) + 8, y + 18, "A", "tl", "start"); f.text(X(1.2) + 8, y + 5, "B", "tl", "start"); f.text(X(0) + 12, cy - 5, "C", "tl", "start")
    f.text(180, 120, "tie", "tl", "start")
    f.raw(f'<path class="ln thin" d="M{n(X(1.2) - 36)} {y}A36 36 0 0 1 {n(X(1.2) - 36 * c)} {n(y - 36 * s)}"/>'); f.text(X(1.2) - 44, y - 8, "35°", "tl", "end")
    f.text(8, 246, "(b) free-body diagram of the arm", "tl tb", "start")
    y = 352; X = lambda x: 100 + 180 * x; k = 34
    f.line(X(0), y, X(1.2), y, "ln thick")
    force(f, X(1.2), y, -T * c, T * s, k); f.text(X(1.2) - T * c * k + 6, y - T * s * k - 8, f"T = {T:.2f} kN", "tl", "start")
    force(f, X(0) - 3, y, HA, 0, k, "c3 sw2", head=True); f.text(X(0) - HA * k / 2 - 3, y - 9, f"H = {HA:.2f} kN")
    force(f, X(0), y + 3, 0, VA, k, "c3 sw2", head=True); f.text(X(0) - 8, y + 22, f"V = {VA:.2f} kN", "tl", "end")
    force(f, X(0.6), y + 2, 0, -0.4, k); f.text(X(0.6), y + 30, "0.40 kN")
    force(f, X(0.9), y + 2, 0, -2.0, k); f.text(X(0.9) + 8, y + 66, "2.0 kN", "tl", "start")
    f.text(X(0) - 2, y - 26, "A", "tl", "middle"); f.text(X(1.2) + 10, y + 5, "B", "tl", "start")
    f.raw(f'<path class="ln thin" d="M{n(X(1.2) - 40)} {y}A40 40 0 0 1 {n(X(1.2) - 40 * c)} {n(y - 40 * s)}"/>'); f.text(X(1.2) - 48, y - 8, "35°", "tl", "end")
    dim(f, X(0), X(0.6), 434, "0.60 m"); dim(f, X(0.6), X(0.9), 434, "0.30 m"); dim(f, X(0.9), X(1.2), 434, "0.30 m")
    f.h = 456
    return f

@fig("three", "Three forces in equilibrium: their lines of action meet at one point P, and the three arrows placed nose to tail close into a triangle.")
def _():
    T3 = 2.0 * 0.9 / (1.2 * sin(radians(35))); H3 = T3 * cos(radians(35)); V3 = 2.0 - T3 * sin(radians(35))
    f = Fig(340, 290, "The bracket arm with its own weight ignored. The line of the tie, the line of the 2 kilonewton load and the line of the pin force at A, all dashed, meet at one point P above the arm. Below, the load, the tie tension and the pin force are drawn nose to tail and form a closed triangle.")
    X = lambda x: 40 + 190 * x; y = 100; k = 22; c, s = cos(radians(35)), sin(radians(35))
    px, py = X(0.9), y - 190 * 0.3 * tan(radians(35))
    f.line(X(0), y, X(1.2), y, "ln thick")
    f.line(X(1.2), y, px - 46 * c, py - 46 * s, "ln-m thin dash"); f.line(px, py - 40, px, y, "ln-m thin dash")
    f.line(X(0), y, px + 46 * (px - X(0)) / hypot(px - X(0), py - y), py + 46 * (py - y) / hypot(px - X(0), py - y), "ln-m thin dash")
    force(f, X(1.2), y, -T3 * c, T3 * s, k); force(f, X(0), y, H3, V3, k, "c3 sw2"); force(f, X(0.9), y + 2, 0, -2.0, k)
    f.circle(px, py, 4, "fi"); f.text(px - 9, py + 18, "P", "tl", "end")
    f.text(X(1.2) - 42, y - 8, "T", "tl", "end"); f.text(X(0) + 34, y + 17, "R", "tl", "middle"); f.text(X(0.9) + 8, y + 34, "W", "tl", "start")
    f.text(X(0) - 9, y + 5, "A", "tl", "end"); f.text(X(1.2) + 9, y + 5, "B", "tl", "start")
    # force triangle
    k = 36; ox, oy = 214, 188
    p1 = (ox, oy + 2.0 * k); p2 = (p1[0] - T3 * c * k, p1[1] - T3 * s * k)
    f.line(ox, oy, *p1, "c1 sw2", True); f.line(*p1, *p2, "c1 sw2", True); f.line(*p2, ox, oy, "c3 sw2", True)
    f.text(ox + 8, oy + 40, "W = 2.00 kN", "tl", "start"); f.text(p2[0] + 24, p1[1] - 2, f"T = {T3:.2f} kN", "tl", "end"); f.text((p2[0] + ox) / 2 - 8, (p2[1] + oy) / 2 - 8, f"R = {hypot(H3, V3):.2f} kN", "tl", "end")
    return f

# --- pliers: hand force 80 N at 120 mm, nut at 25 mm from the pin
P, a1, b1 = 80, 120, 25; Q = P * a1 / b1; RP = P + Q
@fig("pliers", "Taking the pliers apart. One half feels the hand force P, the push Q of the nut, and the force of the pin, which is larger than either.")
def _():
    f = Fig(340, 296, f"Top: pliers with two crossing halves joined by a pin, gripping a nut while a hand squeezes the handles. Bottom: the free-body diagram of one half: hand force {P} newtons down at the end of the handle, 120 millimetres from the pin; the nut pushes down with {Q:.0f} newtons 25 millimetres from the pin; the pin pushes up with {RP:.0f} newtons.")
    px = 228; X = lambda mm: px + 1.5 * mm
    f.text(8, 16, "(a) the whole tool", "tl tb", "start")
    f.line(X(-120), 42, px, 62, "c2 sw3"); f.line(px, 62, X(25), 74, "c2 sw3"); f.line(X(-120), 82, px, 62, "ln sw3"); f.line(px, 62, X(25), 50, "ln sw3")
    f.circle(X(25), 62, 9, "fm s-ink sw1"); f.circle(px, 62, 4.5, "fp s-ink sw1")
    f.line(X(-116), 22, X(-116), 38, "c1 sw2", True); f.line(X(-116), 102, X(-116), 86, "c1 sw2", True)
    f.text(X(-116) + 8, 32, "squeeze", "ts", "start"); f.text(px, 90, "pin", "ts"); f.text(X(25) + 14, 66, "nut", "ts", "start")
    f.text(8, 124, "(b) one half alone", "tl tb", "start")
    y = 170; k = 0.2
    f.line(X(-120), y - 8, px, y, "c2 sw3"); f.line(px, y, X(25), y + 8, "c2 sw3")
    force(f, X(-120), y - 11, 0, -P, k, head=True); f.text(X(-120) + 8, y - 18, f"P = {P} N", "tl", "start")
    force(f, X(25), y + 10, 0, -Q, k); f.text(X(25) + 7, y + 80, f"Q = {Q:.0f} N", "tl", "start")
    force(f, px, y + 2, 0, RP, k, "c3 sw2", head=True); f.text(px - 8, y + 96, f"pin {RP:.0f} N", "tl", "end")
    f.circle(px, y, 4.5, "fp s-ink sw1")
    dim(f, X(-120), px, 272, "120 mm"); dim(f, px, X(25), 272, ""); f.text(X(25) + 8, 276, "25 mm", "tl", "start")
    return f

@fig("lshape", "An L-shaped plate split into two rectangles. Each has its centroid at its middle; the centroid C of the whole lies on the line joining them, nearer the larger part.")
def _():
    f = Fig(340, 290, "An L-shaped plate made of a tall rectangle 20 millimetres wide and 100 tall, centroid C1, and a rectangle 60 wide and 20 tall to its right, centroid C2. The centroid C of the whole plate is 25 millimetres from the left edge and 35 millimetres above the bottom, on the dashed line joining C1 and C2, outside the material.")
    X = lambda v: 70 + 2.2 * v; Y = lambda v: 246 - 2.2 * v
    f.poly([(X(0), Y(0)), (X(20), Y(0)), (X(20), Y(100)), (X(0), Y(100))], "f1 s-ink sw1", True)
    f.poly([(X(20), Y(0)), (X(80), Y(0)), (X(80), Y(20)), (X(20), Y(20))], "f2 s-ink sw1", True)
    f.line(X(10), Y(50), X(50), Y(10), "ln-m thin dash", check=False)
    for x, y, t in ((10, 50, "C1"), (50, 10, "C2")): f.circle(X(x), Y(y), 3.5, "fi")
    f.circle(X(25), Y(35), 5, "fr")
    f.text(X(10), Y(50) - 8, "C1"); f.text(X(50) + 14, Y(10) - 4, "C2"); f.text(X(25) + 9, Y(35) - 2, "C (25, 35)", "tl", "start")
    dim(f, X(0), X(20), 262, "20"); dim(f, X(20), X(80), 262, "60")
    vdim(f, 48, Y(100), Y(0), "100", -1); vdim(f, 270, Y(20), Y(0), "20", 1)
    f.text(330, 20, "dimensions in mm", "ts", "end")
    return f

@fig("triangle", "A load that grows evenly from zero to w per metre has a total of half w L, acting two thirds of the way from the thin end.")
def _():
    f = Fig(340, 250, "Top: a beam of length L carrying a distributed load that rises evenly from zero at the left end to w at the right end. Bottom: the same beam with a single force of one half w L, two thirds of L from the left end and one third of L from the right end.")
    x0, x1, y = 50, 290, 92; hmax = 62
    f.line(x0, y, x1, y, "ln thick"); f.line(x0, y - 2, x1, y - hmax, "c2")
    for i in range(1, 9):
        x = x0 + 30 * i; h = hmax * i / 8
        if h > 12: f.line(x, y - h, x, y - 4, "c2", True)
    f.text(x1 + 8, y - hmax + 6, "w", "tl", "start")
    y = 190; f.line(x0, y, x1, y, "ln thick")
    xr = x0 + 2 * (x1 - x0) / 3
    f.line(xr, y - 62, xr, y - 4, "c1 sw3", True); f.text(xr + 9, y - 46, "½wL", "tl", "start")
    dim(f, x0, xr, 212, "2L/3"); dim(f, xr, x1, 212, "L/3")
    f.text(170, 118, "same total, same moment", "ts")
    return f

# --- water gate 1.5 m wide, hinge 0.3 m above the water, 2.0 m of water, stop at the bottom
F = 0.5 * 9.81 * 2.0 * 1.5 * 2.0; RS = F * (0.3 + 4 / 3) / 2.3; RH = F - RS
@fig("gate", "The sluice gate. Water pressure grows with depth, so the load is a triangle; its resultant acts one third of the water depth above the bottom.")
def _():
    f = Fig(340, 320, f"Side view of a vertical gate hinged at the top, 0.3 metres above the water surface, with water 2.0 metres deep on its left. Pressure arrows grow from zero at the surface to a maximum at the bottom. The resultant {F:.1f} kilonewtons acts two thirds of a metre above the bottom. The stop at the bottom pushes back with {RS:.1f} kilonewtons and the hinge with {RH:.1f} kilonewtons.")
    gx = 210; top = 30; surf = top + 30; bot = top + 230; k = 1.7
    f.line(20, surf, gx - 4, surf, "c2 sw2"); f.text(24, surf - 6, "water surface", "ts", "start")
    f.line(gx, top, gx, bot, "ln thick"); f.circle(gx, top, 5, "fp s-ink sw1"); f.text(gx, top - 12, "hinge", "ts")
    hatch(f, 20, gx + 40, bot + 6)
    f.line(gx - 4, surf, gx - 84, bot, "c2")
    for i in range(2, 9):
        yy = surf + 25 * i; L = 80 * i / 8
        f.line(gx - L, yy, gx - 4, yy, "c2", True)
    yr = bot - 200 / 3
    force(f, gx + 3, yr, F, 0, k, "c1 sw2 dash"); f.text(gx + F * k + 8, yr + 4, f"{F:.1f} kN", "tl", "start")
    force(f, gx + 3, bot, -RS, 0, k, "c3 sw2", head=True); f.text(gx + RS * k + 10, bot + 4, f"{RS:.1f} kN", "tl", "start")
    force(f, gx + 3, top, -RH, 0, k * 1.6, "c3 sw2", head=True); f.text(gx + RH * k * 1.6 + 10, top + 4, f"{RH:.1f} kN", "tl", "start")
    f.text(gx + 8, bot - 6, "stop", "ts", "start")
    vdim(f, 44, surf, bot, "2.0 m", 1); vdim(f, gx - 16, top, surf, "0.3 m", -1)
    f.h = bot + 20
    return f

# --- ladder 5.0 m at 70 deg, weight 150 N, person 785 N at 4.0 m
th = radians(70); Wl, Wp = 150, 80 * 9.81; Nf = Wl + Wp; Hw = (Wl * 2.5 + Wp * 4.0) * cos(th) / (5.0 * sin(th))
@fig("ladder", "Free-body diagram of the ladder with the person 4.0 m up it. All five forces are drawn to the same scale.")
def _():
    f = Fig(340, 456, f"A ladder leaning at 70 degrees from a rough floor to a smooth wall. Forces: its weight 150 newtons at the middle, the person's weight {Wp:.0f} newtons four fifths of the way up, the floor's normal force {Nf:.0f} newtons upwards and friction {Hw:.0f} newtons towards the wall at the foot, and the wall's force {Hw:.0f} newtons horizontally away from the wall at the top.")
    s = 62; ax, ay = 100, 330; k = 0.11
    P = lambda d: (ax + d * s * cos(th), ay - d * s * sin(th))
    bx, by = P(5)
    hatch(f, 30, bx, ay); wall(f, bx, 22, ay, left=False)
    f.line(ax, ay, bx, by, "ln sw3")
    for d, W, t in ((2.5, Wl, "150 N"), (4.0, Wp, f"{Wp:.0f} N")):
        x, y = P(d); f.circle(x, y, 3.5, "fi"); force(f, x, y, 0, -W, k)
        if W == Wl: f.text(x - 10, y + 16, t, "tl", "end")
        else: f.text(x - 3, y + W * k + 14, t)
    force(f, ax, ay + 2, 0, Nf, k, head=True); f.text(ax + 8, ay + 80, f"N = {Nf:.0f} N", "tl", "start")
    force(f, ax - 3, ay - 1, Hw, 0, k, "c3 sw2", head=True); f.text(ax - 8, ay - 9, f"F = {Hw:.0f} N", "tl", "end")
    force(f, bx - 2, by, -Hw, 0, k, "c3 sw2"); f.text(bx - 6, by - 9, f"H = {Hw:.0f} N", "tl", "end")
    f.raw(f'<path class="ln thin" d="M{ax + 26} {ay}A26 26 0 0 0 {n(ax + 26 * cos(th))} {n(ay - 26 * sin(th))}"/>'); f.text(ax + 32, ay - 8, "70°", "tl", "start")
    f.text(ax - 14, ay + 18, "A", "tl", "end"); f.text(bx + 16, by + 4, "B", "tl", "start")
    return f

# --- filing cabinet 0.45 m wide, 1.32 m high, 350 N, mu = 0.4
W0, mu = 350, 0.4
@fig("topple", "The same cabinet pushed low and pushed high. Pushed low, it reaches the friction limit first and slides. Pushed high, the normal force reaches the far edge first and it tips.")
def _():
    f = Fig(340, 300, "Two filing cabinets, each 0.45 metres deep and 1.32 metres high, weight 350 newtons. Left: pushed 0.40 metres above the floor, about to slide, push 140 newtons, friction 140 newtons, normal force 350 newtons acting 0.16 metres towards the far side of the centre. Right: pushed 1.10 metres above the floor, about to topple, push and friction 72 newtons, normal force 350 newtons at the far edge.")
    m = 130; k = 0.18; base = 204
    for x0, h, P, e, head, sub in ((70, 0.40, mu * W0, mu * W0 * 0.40 / W0, "(a) push low", "slides first"), (230, 1.10, W0 * 0.225 / 1.10, 0.225, "(b) push high", "tips first")):
        w = 0.45 * m; top = base - 1.32 * m; cx = x0 + w / 2
        f.text(cx, 14, head, "tl tb")
        f.poly([(x0, top), (x0 + w, top), (x0 + w, base), (x0, base)], "fm s-ink sw1", True)
        hatch(f, x0 - 24, x0 + w + 34, base)
        force(f, x0 - 3, base - h * m, P, 0, k, "c1 sw2", head=True); f.text(x0 - 4, base - h * m - 7, f"{P:.0f} N", "tl", "end")
        f.circle(cx, (top + base) / 2, 3, "fi"); force(f, cx, (top + base) / 2, 0, -W0, k); f.text(cx - 6, (top + base) / 2 + 40, "W", "tl", "end")
        force(f, cx + e * m, base + 1, 0, W0, k, "c3 sw2", head=True); f.text(cx + e * m + 8, base + 52, "N", "tl", "start")
        force(f, x0 + w + 4 + P * k, base - 5, -P, 0, k, "c2 sw2")
        f.text(x0 + w + 8, base - 12, f"F", "tl", "start")
        f.text(x0 - 4, base - h * m + 15, f"{h:.2f} m up", "ts", "end")
        f.text(cx, 288, sub, "tl")
    return f

# --- wedge 8 deg, mu 0.25, load 5 kN, smooth guide
al = radians(8); mw = 0.25; N1 = 5 / (cos(al) - mw * sin(al)); G = N1 * (sin(al) + mw * cos(al)); Pw = G + mw * 5
@fig("wedge", "A wedge driven to the left lifts the block. The two free-body diagrams share the contact forces: equal in size, opposite in direction.")
def _():
    f = Fig(340, 444, f"Top: free-body diagram of the block: its 5 kilonewton weight down, the guide force {G:.2f} kilonewtons to the right, and from the wedge a normal force {N1:.2f} kilonewtons tilted up and left with friction {mw * N1:.2f} kilonewtons down the slope. Bottom: free-body diagram of the wedge: push P {Pw:.2f} kilonewtons to the left, floor forces 5.00 up and 1.25 to the right, and the block's normal and friction forces reversed.")
    k = 14
    f.text(8, 16, "(a) the block", "tl tb", "start")
    x0, x1 = 130, 260
    yb = lambda x: 160 - (x - x0) * tan(al)
    f.poly([(x0, 90), (x1, 90), (x1, yb(x1)), (x0, yb(x0))], "fm s-ink sw1", True)
    cx = 185; cy = yb(cx)
    force(f, cx, 112, 0, -5, k * 0.6); f.text(cx + 8, 128, "W = 5.00", "tl", "start")
    force(f, x0 - 3, 112, G, 0, k, "c3 sw2", head=True); f.text(x0 - G * k - 8, 116, f"G = {G:.2f}", "tl", "end")
    force(f, cx, cy + 2, -N1 * sin(al), N1 * cos(al), k * 0.9, "c3 sw2", head=True); f.text(cx + 14, cy + 66, f"N = {N1:.2f}", "tl", "start")
    force(f, x1 + 2, yb(x1) + 5, -mw * N1 * cos(al), -mw * N1 * sin(al), k * 2.2, "c2 sw2"); f.text(x1 + 8, yb(x1) + 6, f"f = {mw * N1:.2f}", "tl", "start")
    f.text(332, 16, "forces in kN", "ts", "end")
    f.text(8, 254, "(b) the wedge", "tl tb", "start")
    xl, xr, fl = 80, 250, 364
    ys = lambda x: fl - 16 - (x - xl) * tan(al)
    f.poly([(xl, fl - 16), (xr, ys(xr)), (xr, fl), (xl, fl)], "f1 s-ink sw1", True)
    cx = 165; cy = ys(cx)
    force(f, cx, cy - 2, N1 * sin(al), -N1 * cos(al), k * 0.9, "c3 sw2", head=True); f.text(cx - 14, cy - 56, f"N = {N1:.2f}", "tl", "end")
    force(f, 188, ys(188) - 6, mw * N1 * cos(al), mw * N1 * sin(al), k * 2.2, "c2 sw2"); f.text(196, ys(188) - 22, f"f = {mw * N1:.2f}", "tl", "start")
    force(f, xr + 3, fl - 20, -Pw, 0, k, "c1 sw2", head=True); f.text(xr + 6, fl - 30, f"P = {Pw:.2f}", "tl", "start")
    force(f, 150, fl + 2, 0, 5, k * 0.9, "c3 sw2", head=True); f.text(142, fl + 56, "5.00", "tl", "end")
    force(f, xr - 60, fl + 10, mw * 5, 0, k * 2, "c2 sw2"); f.text(xr - 60 + mw * 5 * k * 2 + 8, fl + 15, "1.25", "tl", "start")
    return f

@fig("determinate", "Count the unknown forces and compare with the three equations. The last beam has three unknowns and is still free to move, so counting alone is not enough.")
def _():
    f = Fig(340, 330, "Four beams. A pin and a roller: 3 unknowns, statically determinate. Two pins: 4 unknowns, statically indeterminate. Two rollers: 2 unknowns, a mechanism that can slide. Three rollers on level ground: 3 unknowns but all the forces are vertical, so it is still a mechanism.")
    rows = [("pr", "pin + roller: 3, determinate"), ("pp", "two pins: 4, indeterminate"), ("rr", "two rollers: 2, can slide"), ("rrr", "three rollers: 3, still slides")]
    for i, (kind, t) in enumerate(rows):
        y = 26 + i * 80
        f.line(60, y, 260, y, "ln thick")
        xs = [60, 260] if len(kind) == 2 else [60, 160, 260]
        for x, ch in zip(xs, kind):
            (pin if ch == "p" else roller)(f, x, y)
        if i >= 2: f.line(268, y, 300, y, "c1 sw2", True)
        f.text(170, y + 34, t)
    return f

# --- mobile crane: carrier 180 kN at x = 0, counterweight 60 kN at -3.5, boom 20 kN at 3, load 50 kN at 10; outriggers at -2.5 and 2.5
RB = (180 * 2.5 - 60 * 1.0 + 20 * 5.5 + 50 * 12.5) / 5; RA = 310 - RB
@fig("crane", "Above: a mobile crane on its outriggers. Below: its free-body diagram. The outrigger on the load side carries far more than the other.")
def _():
    f = Fig(340, 602, f"Top: a truck crane standing on two outriggers 5 metres apart, with a counterweight behind, a boom rising to the right and a load hanging 10 metres from the centre. Bottom: the free-body diagram: weights of 60 kilonewtons at 3.5 metres behind the centre, 180 kilonewtons at the centre, 20 kilonewtons at 3 metres and 50 kilonewtons at 10 metres ahead, and ground forces of {RA:.0f} and {RB:.0f} kilonewtons upwards under the outriggers.")
    X = lambda x: 98 + 21.5 * x
    def body(g, ghost):
        c = "ln-m thin" if ghost else "ln"
        fill = "fm s-ink sw1"
        if not ghost:
            hatch(f, 8, 332, g)
            f.poly([(X(-3.2), g - 60), (X(2.9), g - 60), (X(2.9), g - 30), (X(-3.2), g - 30)], fill, True)
            f.poly([(X(-4.2), g - 76), (X(-2.8), g - 76), (X(-2.8), g - 60), (X(-4.2), g - 60)], "f2 s-ink sw1", True)
            for x in (-1.3, 1.3): f.circle(X(x), g - 24, 12, "fm2 s-ink sw1")
            for x in (-2.5, 2.5): f.line(X(x), g - 30, X(x), g - 5, "ln sw3"); f.line(X(x) - 11, g - 4, X(x) + 11, g - 4, "ln sw3")
            f.line(X(0), g - 60, X(10), g - 176, "c2 sw3"); f.line(X(10), g - 176, X(10), g - 80, "ln thin")
            f.poly([(X(10) - 11, g - 80), (X(10) + 11, g - 80), (X(10) + 11, g - 58), (X(10) - 11, g - 58)], "f1 s-ink sw1", True)
        else:
            f.poly([(X(-3.2), g - 60), (X(2.9), g - 60), (X(2.9), g - 30), (X(-3.2), g - 30)], "ln-m thin dash", True, False)
            f.line(X(0), g - 60, X(10), g - 176, "ln-m thin dash", check=False)
    f.text(8, 16, "(a) the crane", "tl tb", "start")
    body(220, False)
    f.text(8, 134, "counterweight", "ts", "start"); f.text(X(6) - 6, 80, "boom", "tl", "end"); f.text(X(10) - 14, 176, "load", "tl", "end"); f.text(X(2.5) + 8, 208, "outrigger", "ts", "start")
    f.raw('<g transform="translate(0 30)">'); f.text(8, 252, "(b) free-body diagram", "tl tb", "start")
    g = 408; body(g, True); k = 0.5
    def down(x, y, W, t, an="start", dx=7):
        force(f, X(x), y, 0, -W, k); f.text(X(x) + dx, y + W * k, t, "tl", an)
    force(f, X(-3.5), g - 68, 0, -60, k); f.text(X(-3.5), g - 74, "60 kN"); down(0, g - 45, 180, "", "start"); f.text(X(0) + 7, g + 34, "180 kN", "tl", "start")
    down(3, g - 95, 20, "20 kN at 3 m"); force(f, X(10), g - 176, 0, -50, k); f.text(X(10), g - 137, "50 kN")
    force(f, X(-2.5), g - 28, 0, RA, k, "c3 sw2", head=True); f.text(X(-2.5) - 7, g + 8, f"{RA:.0f} kN", "tl", "end")
    force(f, X(2.5), g - 28, 0, RB, k, "c3 sw2", head=True); f.text(X(2.5) + 7, g + 56, f"{RB:.0f} kN", "tl", "start")
    y = 514
    dim(f, X(-2.5), X(0), y, "2.5 m"); dim(f, X(0), X(2.5), y, "2.5 m")
    y = 548
    dim(f, X(-3.5), X(0), y, "3.5 m"); dim(f, X(0), X(10), y, "10 m")
    f.text(X(-2.5) + 11, g - 14, "A", "tl", "start"); f.text(X(2.5) + 7, g - 16, "B", "tl", "start"); f.raw("</g>")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
