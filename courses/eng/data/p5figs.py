# data/p5figs.py: draws the figures of eng.dynamics and eng.rotation from their numbers and checks the labels.
# Run: py data/p5figs.py name [name ...]   (prints compact SVG to paste into the chapter; clashes are listed first)
import re
import sys
from math import sin, cos, pi, atan2, hypot, radians

def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def arrow(s, x1, y1, x2, y2, c="c1 sw2"): s.line(x1, y1, x2, y2, c, "ahs")
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check:
            q = list(pts) + ([pts[0]] if close else [])
            s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def rect(s, x, y, w, h, c="fm s-ink sw1"):
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
        s.segs += [(x, y, x + w, y), (x + w, y, x + w, y + h), (x + w, y + h, x, y + h), (x, y + h, x, y)]
    def circle(s, x, y, r, c="fm s-ink sw1", check=True):
        s.o.append(f'<circle class="{c}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
        if check:
            p = [(x + r * cos(k * pi / 18), y + r * sin(k * pi / 18)) for k in range(37)]
            s.segs += [(*p[i], *p[i + 1]) for i in range(36)]
    def ellipse(s, x, y, rx, ry, c="fm s-ink sw1"):
        s.o.append(f'<ellipse class="{c}" cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}"/>')
        p = [(x + rx * cos(k * pi / 18), y + ry * sin(k * pi / 18)) for k in range(37)]
        s.segs += [(*p[i], *p[i + 1]) for i in range(36)]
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

def sub(a, b, rest=""):
    return a + f'<tspan class="ts" dy="3">{b}</tspan>' + (f'<tspan dy="-3">{rest}</tspan>' if rest else "")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

# ---------------- eng.dynamics ----------------
@fig("fbd", "A crate pulled along a floor. The free-body diagram shows only the real forces; the mass × acceleration diagram shows what they add up to.")
def _():
    f = Fig(340, 274, "Two diagrams of a crate joined by an equals sign. Free-body diagram: pull P to the right, friction F to the left, normal force N upwards, weight mg downwards. Mass times acceleration diagram: a single arrow ma to the right.")
    f.text(170, 16, "Free-body diagram", "tl tb"); f.rect(130, 62, 80, 46)
    f.arrow(210, 85, 278, 85); f.text(262, 77, "P"); f.arrow(130, 108, 74, 108); f.text(90, 99, "F")
    f.arrow(170, 62, 170, 30); f.text(182, 44, "N"); f.arrow(170, 108, 170, 144); f.text(186, 136, "mg")
    f.text(170, 170, "=", "tl tb")
    f.text(170, 196, "Mass × acceleration diagram", "tl tb"); f.rect(130, 212, 80, 46)
    f.arrow(210, 235, 278, 235, "c3 sw2"); f.text(250, 225, "ma")
    return f

@fig("vehicle", "Forces on a vehicle driving up a slope: the tractive force at the tyres works against rolling resistance, drag and the part of the weight that acts down the slope.")
def _():
    f = Fig(340, 215, "A vehicle on a slope of angle theta. The tractive force F t points up the slope; rolling resistance plus drag, labelled R and D, point down the slope; the weight mg points vertically down; the normal force N is at right angles to the slope.")
    th = atan2(78, 290); ux, uy = cos(th), -sin(th); nx, ny = -sin(th), -cos(th)
    P = lambda a, b: (25 + a * ux + b * nx, 190 + a * uy + b * ny)
    f.line(25, 190, 315, 112, "ln thick"); f.line(25, 190, 150, 190, "ln-m thin dash")
    f.raw(f'<path class="ln-m thin" d="M{n(25 + 62)} 190A62 62 0 0 0 {n(25 + 62 * ux)} {n(190 + 62 * uy)}"/>'); f.text(118, 183, "θ")
    for a in (120, 186): c = P(a, 9); f.circle(*c, 9, "f2 s-ink sw1")
    f.poly([P(100, 17), P(206, 17), P(206, 38), P(182, 56), P(124, 56), P(100, 38)], "fm s-ink sw1", True)
    a, b = P(208, 30), P(268, 30); f.arrow(*a, *b, "c3 sw2"); f.text(b[0] + 6, b[1] - 3, sub("F", "t"), anchor="start")
    a, b = P(98, 30), P(36, 30); f.arrow(*a, *b, "c2 sw2"); f.text(b[0] - 2, b[1] - 14, "R + D")
    g = P(153, 36); f.circle(*g, 3, "fi", False); f.arrow(*g, g[0], g[1] + 74); f.text(g[0] + 9, g[1] + 76, "mg", anchor="start")
    a, b = P(153, 58), P(153, 108); f.arrow(*a, *b); f.text(b[0] - 12, b[1] + 6, "N")
    return f

@fig("lift", "A lift with a counterweight. The motor turns the drive wheel and only has to supply the difference between the two rope tensions.")
def _():
    f = Fig(340, 280, "A rope over a drive wheel holds a lift car of mass m 1 on the left and a counterweight of mass m 2 on the right. Each mass has its tension, T 1 or T 2, upwards and its weight downwards. The car accelerates upwards and the counterweight accelerates downwards.")
    f.text(170, 16, "drive wheel (motor)", "tl"); f.circle(170, 62, 32); f.circle(170, 62, 3, "fi", False)
    f.line(138, 62, 138, 150, "ln"); f.line(202, 62, 202, 182, "ln")
    f.rect(108, 150, 60, 66); f.text(138, 188, sub("m", "1"))
    f.rect(182, 182, 40, 46); f.text(202, 210, sub("m", "2"))
    f.arrow(94, 172, 94, 120); f.text(80, 140, sub("T", "1")); f.arrow(94, 194, 94, 246); f.text(74, 236, sub("m", "1", "g"))
    f.arrow(246, 200, 246, 148); f.text(262, 166, sub("T", "2")); f.arrow(246, 212, 246, 260); f.text(266, 250, sub("m", "2", "g"))
    f.arrow(40, 196, 40, 154, "c3 sw2"); f.text(26, 178, "a"); f.arrow(306, 186, 306, 228, "c3 sw2"); f.text(320, 210, "a")
    return f

@fig("crash", "The same change of momentum, 1050 N s, delivered in 0.05 s and in 0.15 s. The two areas are equal; spreading the impulse over three times as long cuts the force to a third.")
def _():
    f = Fig(340, 232, "Force against time for two impacts with equal areas. A stiff impact lasting 0.05 seconds peaks at 33 kilonewtons. A crumpling impact lasting 0.15 seconds peaks at 11 kilonewtons.")
    X = lambda t: 44 + 1800 * t; Y = lambda F: 196 - 4.8 * F
    for T, Fp, fill, cls in ((0.05, pi * 1050 / 0.1 / 1000, "f1", "c1 sw2"), (0.15, pi * 1050 / 0.3 / 1000, "f2", "c2 sw2")):
        pts = [(X(T * i / 30), Y(Fp * sin(pi * i / 30))) for i in range(31)]
        f.poly(pts, fill, True, False); f.poly(pts, cls)
    f.line(44, 196, 326, 196, "ax"); f.line(44, 196, 44, 30, "ax")
    f.text(8, 18, "F / kN", anchor="start"); f.text(130, 40, "stiff: peak 33 kN", anchor="start"); f.text(228, 130, "crumpling: 11 kN")
    for t in (0, 0.05, 0.1, 0.15): f.line(X(t), 196, X(t), 200, "ax"); f.text(X(t), 213, f"{t:g}", "ts")
    f.text(312, 228, "t / s", "ts")
    return f

# ---------------- eng.rotation ----------------
def axis(f, x, y0, y1): f.line(x, y0, x, y1, "c3 dash")

@fig("shapes", "Mass moments of inertia of common shapes about the dashed axis, and the parallel-axis theorem. Here m is the whole mass of each body, r its radius and L its length.")
def _():
    f = Fig(340, 392, "Six bodies with their axes. Thin hoop about its central axis: m r squared. Solid disc or cylinder about its central axis: half m r squared. Thin rod about its centre: m L squared over 12. Thin rod about one end: m L squared over 3. Solid sphere about a diameter: two fifths m r squared. Parallel axis theorem: I equals I G plus m d squared.")
    I = lambda t: sub("I", "m", " = " + t)
    # hoop
    axis(f, 85, 12, 30); f.ellipse(85, 52, 44, 17, "f1 s-ink sw2"); f.ellipse(85, 52, 37, 12, "fp s-ink sw1"); axis(f, 85, 66, 88)
    f.text(85, 106, "thin hoop"); f.text(85, 124, I("mr²"))
    # disc
    axis(f, 255, 12, 34); f.raw('<path class="fm s-ink sw1" d="M211 48V60A44 16 0 0 0 299 60V48"/>'); f.ellipse(255, 48, 44, 16); axis(f, 255, 76, 88)
    f.text(255, 106, "solid disc or cylinder"); f.text(255, 124, I("½mr²"))
    # rod centre
    axis(f, 85, 142, 210); f.rect(35, 172, 100, 9, "f2 s-ink sw1"); f.text(85, 228, "rod, about centre"); f.text(85, 246, I("mL²/12"))
    # rod end
    axis(f, 205, 142, 210); f.rect(205, 172, 100, 9, "f2 s-ink sw1"); f.text(255, 228, "rod, about one end"); f.text(255, 246, I("mL²/3"))
    # sphere
    axis(f, 85, 262, 284); f.circle(85, 314, 30); f.raw('<path class="ln thin" d="M55 314A30 9 0 0 0 115 314"/>'); axis(f, 85, 344, 352)
    f.text(85, 368, "solid sphere"); f.text(85, 386, I("⅖mr²"))
    # parallel axis
    f.ellipse(232, 314, 38, 22); axis(f, 232, 270, 346); axis(f, 298, 270, 346)
    f.text(232, 264, "G"); f.line(232, 336, 298, 336, "ln-m thin", None, False); f.text(282, 329, "d", "tl halo")
    f.text(255, 368, "parallel axis"); f.text(255, 386, sub("I", "m", " = ") + sub("I", "G", " + md²"))
    return f

@fig("turning", "Turning-moment diagram of an engine whose torque is 80(1 + 1.5 sin 2θ) N m, driving a steady 80 N m load. Area above the load line speeds the shaft up; area below slows it down.")
def _():
    f = Fig(340, 254, "Torque against crank angle over one revolution. The engine torque is a wave between minus 40 and 200 newton metres around a steady load of 80 newton metres. Areas above the load line are 120 joules each and speed the shaft up; areas below are 120 joules each and slow it down.")
    X = lambda d: 46 + 0.75 * d; Y = lambda T: 182 - 0.75 * T
    T = lambda d: 80 * (1 + 1.5 * sin(2 * radians(d)))
    for a, fill in ((0, "f1"), (90, "f2"), (180, "f1"), (270, "f2")):
        f.poly([(X(a + 3 * i), Y(T(a + 3 * i))) for i in range(31)], fill, True, False)
    f.poly([(X(3 * i), Y(T(3 * i))) for i in range(121)], "c1 sw2")
    f.line(46, Y(80), 316, Y(80), "c2 sw2 dash"); f.line(46, Y(0), 324, Y(0), "ax"); f.line(46, 228, 46, 20, "ax")
    for v in (0, 80, 200): f.text(38, Y(v) + 4, str(v), "ts", "end")
    f.text(4, 12, "T / N m", anchor="start")
    f.text(X(58), 22, "speeds up"); f.text(X(225), 20, "speeds up"); f.text(X(135), 232, "slows"); f.text(X(315), 232, "slows")
    f.text(X(45), Y(108), "+120 J", "tl halo"); f.text(X(135), Y(52), "−120 J", "tl halo")
    f.text(324, Y(80) - 9, "load", "tl", "end")
    for d in (0, 90, 180, 270, 360): f.text(X(d), 248, f"{d}°", "ts")
    f.text(335, 186, "θ", "tl", "end")
    return f

@fig("winch", "The winch and its load drawn as two free bodies. The same rope tension F pulls up on the load and turns the drum backwards.")
def _():
    f = Fig(340, 200, "Two free-body diagrams. Drum: motor torque T turning it one way and the rope tension F pulling down at radius r, angular acceleration alpha. Load: tension F upwards, weight mg downwards, acceleration a upwards.")
    f.text(90, 16, "drum", "tl tb"); f.circle(90, 92, 46); f.circle(90, 92, 3, "fi", False)
    f.line(90, 92, 136, 92, "ln thin"); f.text(113, 86, "r")
    f.arrow(136, 92, 136, 162); f.text(150, 150, "F")
    f.raw('<path class="c2 sw2" d="M50 130A55 55 0 0 1 50 54" marker-end="url(#ahs)"/>'); f.text(18, 96, "T, α")
    f.segs += [(50, 130, 36, 92), (36, 92, 50, 54)]
    f.text(260, 16, "load", "tl tb"); f.rect(232, 76, 56, 40)
    f.arrow(260, 76, 260, 34); f.text(272, 52, "F"); f.arrow(260, 116, 260, 164); f.text(278, 154, "mg")
    f.arrow(312, 120, 312, 76, "c3 sw2"); f.text(324, 100, "a")
    return f

@fig("balance", "Two out-of-balance masses and the mass that balances them. Added head to tail, the three mr vectors form a closed triangle.")
def _():
    f = Fig(340, 214, "Left: a rotor seen along its axis with 40 grams at 0 degrees and 30 grams at 90 degrees, both at 120 millimetres, and a balance mass at 217 degrees and 150 millimetres. Right: the vectors m r of 4.8, 3.6 and 6.0 gram metres form a closed right-angled triangle.")
    cx, cy = 84, 98; f.circle(cx, cy, 68, "fm s-ink sw1", False); f.circle(cx, cy, 3, "fi", False)
    for r, ang, name, dx, dy in ((48, 0, "40 g", 0, -13), (48, 90, "30 g", 26, 4), (60, 216.87, "?", 16, 12)):
        x, y = cx + r * cos(radians(ang)), cy - r * sin(radians(ang))
        f.line(cx, cy, x, y, "ln thin"); f.circle(x, y, 6, "f2 s-ink sw1", False); f.text(x + dx, y + dy, name, "tl halo")
    f.text(84, 192, "rotor", "tl tb")
    k = 17; ax, ay = 208, 138; bx, by = ax + 4.8 * k, ay; tx, ty = bx, by - 3.6 * k
    f.arrow(ax, ay, bx, by); f.arrow(bx, by, tx, ty, "c2 sw2"); f.arrow(tx, ty, ax, ay, "c3 sw2")
    f.text((ax + bx) / 2, by + 18, "4.8"); f.text(bx + 8, (by + ty) / 2 + 4, "3.6", anchor="start"); f.text(228, 98, "6.0")
    f.text(252, 192, "mr / g m", "tl tb")
    return f

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for name in sys.argv[1:] or list(FIGS):
        fn, cap = FIGS[name]; f = fn(); f.check(name)
        if sys.argv[1:]: print(f.svg(cap))
