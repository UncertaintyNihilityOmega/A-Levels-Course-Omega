# data/eng.problems.figs.py: draws the figures of eng.problems and checks the labels.
# Run: py data/eng.problems.figs.py [name ...]   (prints label clashes, then the SVG of each figure)
import sys, os, math, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("beamfigs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.beams.figs.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
Fig, pin, roller, wall, udl, n = B.Fig, B.pin, B.roller, B.wall, B.udl, B.n
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def circle(f, x, y, r, c="f2 s-ink sw1", seg=True):
    f.raw(f'<circle class="{c}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
    if seg:
        p = [(x + r * math.cos(k * math.pi / 12), y + r * math.sin(k * math.pi / 12)) for k in range(25)]
        f.segs += [(*p[i], *p[i + 1]) for i in range(24)]
def rect(f, x, y, w, h, c="f2 s-ink sw1"):
    f.raw(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
    f.segs += [(x, y, x + w, y), (x, y + h, x + w, y + h), (x, y, x, y + h), (x + w, y, x + w, y + h)]
def dim(f, x0, x1, y, t, ty=None):
    f.line(x0, y, x1, y, "ln-m thin"); f.line(x0, y - 5, x0, y + 5, "ln-m thin"); f.line(x1, y - 5, x1, y + 5, "ln-m thin")
    f.text((x0 + x1) / 2, ty if ty else y + 17, t)
def vdim(f, y0, y1, x, t, anchor="start"):
    f.line(x, y0, x, y1, "ln-m thin"); f.line(x - 5, y0, x + 5, y0, "ln-m thin"); f.line(x - 5, y1, x + 5, y1, "ln-m thin")
    f.text(x + 7 if anchor == "start" else x - 7, (y0 + y1) / 2 + 4, t, "tl", anchor)

@fig("swing", "The swing frame: front view on the left, side view of one swing on the right. The beam is a steel tube.")
def _():
    f = Fig(345, 232, "Left, front view: a 3.0 metre steel tube beam on two posts, with two swings hanging 0.9 metres in from each end. Right, side view: one swing on a 2.2 metre chain, released from 60 degrees to the vertical.")
    X = lambda m: 12 + 52 * m; y = 40
    f.line(X(0), y, X(3), y, "ln thick"); f.line(X(0), y, X(0), 190, "ln sw2"); f.line(X(3), y, X(3), 190, "ln sw2")
    for a in (0.9, 2.1):
        f.line(X(a), y, X(a), 160, "ln thin"); rect(f, X(a) - 13, 160, 26, 6)
    dim(f, X(0), X(0.9), 22, "0.9 m", 14); dim(f, X(2.1), X(3), 22, "0.9 m", 14); dim(f, X(0), X(3), 202, "3.0 m")
    px, py, L = 292, 40, 112
    f.line(px - 16, py, px + 16, py, "ln thick"); circle(f, px, py, 3.5, "fi", False)
    ex, ey = px - L * math.sin(math.pi / 3), py + L * math.cos(math.pi / 3)
    f.line(px, py, ex, ey, "ln thin"); circle(f, ex, ey, 7)
    f.line(px, py, px, py + L, "ln-m thin dash"); circle(f, px, py + L, 7, "fp s-ink sw1")
    f.raw(f'<path class="ln thin" d="M{px} {py + 34}A34 34 0 0 1 {n(px - 34 * math.sin(math.pi / 3))} {n(py + 34 * math.cos(math.pi / 3))}"/>')
    f.text(px - 17, py + 55, "60°"); f.text(px + 7, py + 70, "2.2 m", "tl", "start")
    f.text(px, 190, "lowest point", "tl"); return f

@fig("sign", "Problem B1: a shop sign on a hinged boom with a tie rod.")
def _():
    f = Fig(330, 222, "A horizontal boom 1.4 metres long, hinged to a wall at its left end. A tie rod runs from the wall down to the free end at 35 degrees to the boom. A sign hangs from the free end.")
    x0, x1, y = 50, 240, 148; h = (x1 - x0) * math.tan(math.radians(35))
    wall(f, x0, y, 12)
    f.line(x0, y, x1, y, "ln thick"); circle(f, x0 + 4, y, 4, "fp s-ink sw1", False)
    ty = y - h; f.line(x0, ty, x1, y, "c2 sw2"); wall(f, x0, ty, 9)
    f.line(x1, y, x1, 172, "ln thin"); rect(f, x1 - 34, 172, 68, 30); f.text(x1, 192, "sign")
    f.raw(f'<path class="ln thin" d="M{x1 - 52} {y}A52 52 0 0 1 {n(x1 - 52 * math.cos(math.radians(35)))} {n(y - 52 * math.sin(math.radians(35)))}"/>')
    f.text(x1 - 70, y - 10, "35°"); f.text(160, 70, "tie rod", "tl", "start")
    dim(f, x0, x1, 186 - 0, "", None) if False else None
    dim(f, x0, 200, 150, "") if False else None
    f.text(112, 170, "boom: 1.4 m"); return f

@fig("bracket", "Problem B2: a wall bracket made of two pin-jointed members.")
def _():
    f = Fig(330, 246, "A wall bracket. Pin A on the wall is 0.8 metres above pin B. A horizontal member runs 0.6 metres from A to joint C. A sloping member runs from B up to C. A 5.4 kilonewton load hangs at C.")
    ax, ay, cx, by = 60, 40, 192, 216
    f.line(44, 26, 44, 230, "ln thick"); f.raw('<path class="ln thin" d="' + "".join(f"M44 {k}l-8 7" for k in range(28, 226, 10)) + '"/>')
    f.line(44, ay, ax, ay, "ln"); f.line(44, by, ax, by, "ln")
    f.line(ax, ay, cx, ay, "ln thick"); f.line(ax, by, cx, ay, "ln thick")
    for x, y in ((ax, ay), (cx, ay), (ax, by)): circle(f, x, y, 4, "fp s-ink sw1", False)
    f.line(cx, ay + 6, cx, ay + 58, "c1 sw2", "ahs"); f.text(cx, ay + 76, "5.4 kN")
    f.text(ax + 8, ay - 9, "A"); f.text(ax + 6, by + 19, "B"); f.text(cx + 14, ay - 6, "C")
    dim(f, ax, cx, 16, "", 30) if False else None
    f.text(126, ay - 10, "0.6 m"); vdim(f, ay, by, 244, "0.8 m"); f.text(108, 172, "square tube", "tl", "start"); return f

@fig("canopy", "Problem B3: one arm of an entrance canopy, built into the wall.")
def _():
    f = Fig(330, 150, "A cantilever 1.6 metres long built into a wall at the left, carrying a uniformly distributed load of 2.2 kilonewtons per metre and a point load of 1.5 kilonewtons at the free end.")
    x0, x1, y = 40, 250, 80; wall(f, x0, y, 26); f.line(x0, y, x1, y, "ln thick"); udl(f, x0 + 2, x1, y)
    f.line(x1, 24, x1, y - 21, "c1 sw2", "ahs"); f.text(x1 + 8, 34, "1.5 kN", "tl", "start"); f.text(130, 54, "2.2 kN/m")
    dim(f, x0, x1, 118, "1.6 m"); return f

@fig("strip", "Problem B8: a motor at the end of a flat steel strip.")
def _():
    f = Fig(330, 170, "A flat steel strip 0.5 metres long, 80 millimetres wide and 10 millimetres thick, built into a wall at the left and carrying a 48 kilogram motor at its free end. The motor runs at 930 revolutions per minute.")
    x0, x1, y = 36, 220, 100; wall(f, x0, y, 24); rect(f, x0, y - 3, x1 - x0, 6, "fm2 s-ink sw1")
    rect(f, x1 - 34, y - 47, 62, 44); circle(f, x1 - 3, y - 25, 11, "fp s-ink sw1", False)
    f.text(x1 - 3, y - 56, "motor, 48 kg"); f.text(x1 + 36, y - 20, "930", "tl", "start"); f.text(x1 + 36, y - 4, "rev/min", "tl", "start")
    dim(f, x0, x1, 132, "0.5 m"); f.text(115, 90, "strip 80 × 10 mm"); return f

@fig("gears", "Problem A2: a compound gear train. B and C share a shaft. C and D lie in a plane behind A and B.")
def _():
    f = Fig(330, 190, "A compound gear train. Gear A with 16 teeth, on the motor shaft, drives gear B with 48 teeth. Gear C with 18 teeth is on the same shaft as B and drives gear D with 54 teeth, on the output shaft.")
    m = 1.5; rA, rB, rC, rD = [m * t / 2 * 1.0 for t in (16, 48, 18, 54)]
    ax, y = 50, 90; bx = ax + rA + rB; dx = bx + rC + rD
    circle(f, dx, y, rD, "fm s-ink sw1"); circle(f, ax, y, rA); circle(f, bx, y, rB, "fm s-ink sw1"); circle(f, bx, y, rC)
    for x in (ax, bx, dx): circle(f, x, y, 2.5, "fi", False)
    f.text(ax - 4, y + rA + 19, "A: 16"); f.text(bx, y - rB - 9, "B: 48"); f.text(bx, y + rB + 17, "C: 18"); f.text(dx, y - rD - 9, "D: 54")
    f.text(ax, 166, "motor"); f.text(dx, 166, "output"); return f

@fig("ramp", "Problem A4: a crate on a sloping loading ramp.")
def _():
    f = Fig(300, 140, "A crate of 65 kilograms resting on a ramp that slopes at 18 degrees to the horizontal.")
    t = math.radians(18); x0, y0, L = 20, 118, 250
    ex, ey = x0 + L * math.cos(t), y0 - L * math.sin(t); f.poly([(x0, y0), (ex, y0), (ex, ey)], "f2 s-ink sw1", True)
    s = 140; u = (math.cos(t), -math.sin(t)); v = (-math.sin(t), -math.cos(t))
    p = [(x0 + u[0] * a + v[0] * b, y0 + u[1] * a + v[1] * b) for a, b in ((s - 26, 0), (s + 26, 0), (s + 26, 36), (s - 26, 36))]
    f.poly(p, "fm s-ink sw1", True)
    f.text((p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2 + 4, "65 kg")
    f.raw(f'<path class="ln thin" d="M{x0 + 70} {y0}A70 70 0 0 0 {n(x0 + 70 * math.cos(t))} {n(y0 - 70 * math.sin(t))}"/>')
    f.text(x0 + 86, y0 - 7, "18°"); return f

@fig("crank", "Problem C2: the right-hand crank, level and pointing forwards, seen from the side (top) and from above (bottom).")
def _():
    f = Fig(340, 386, "Top, side view: a chainring of 44 teeth on the axle, and a level crank 170 millimetres long from the axle to the pedal, with the pedal force F downwards at its end. The chain leaves the top of the chainring backwards. Section X is 130 millimetres from the pedal. Bottom, view from above: the pedal spindle sticks out sideways from the end of the crank, and the pedal force acts on it 55 millimetres from the shoulder.")
    ax, y = 100, 100; px = ax + 170; r = 89
    circle(f, ax, y, r, "fm s-ink sw1"); f.raw(f'<path class="f2 s-ink sw1" d="M{ax} {y - 10}H{px}a10 10 0 0 1 0 20H{ax}a10 10 0 0 1 0 -20Z"/>'); f.segs += [(ax, y - 10, px, y - 10), (ax, y + 10, px, y + 10)]
    circle(f, ax, y, 5, "fp s-ink sw1", False); circle(f, px, y, 5, "fp s-ink sw1", False)
    f.line(ax, y - r, 8, y - r, "c2 sw2"); f.text(4, y - r + 14, "chain", "tl", "start")
    f.line(px, y + 12, px, y + 62, "c1 sw2", "ahs"); f.text(px + 10, y + 56, "F", "tl", "start")
    xs = px - 130; f.line(xs, y - 17, xs, y + 17, "ln thin dash"); f.text(xs + 2, y - 23, "X")
    dim(f, xs, px, y - 36, "", None) if False else None
    f.line(xs, 222, px, 222, "ln-m thin"); f.line(xs, 217, xs, 227, "ln-m thin"); f.line(px, 217, px, 227, "ln-m thin"); f.text((xs + px) / 2, 238, "130 mm")
    f.line(ax, 250, px, 250, "ln-m thin"); f.line(ax, 245, ax, 255, "ln-m thin"); f.line(px, 245, px, 255, "ln-m thin"); f.text((ax + px) / 2, 266, "170 mm")
    f.text(ax - 4, 54, "44 teeth")
    # view from above
    f.text(20, 290, "from above", "tl", "start")
    rect(f, 70, 300, 172, 14)  # crank
    rect(f, 232, 314, 10, 66, "fm2 s-ink sw1")  # spindle
    f.text(150, 332, "crank")
    circle(f, 237, 369, 3, "fi", False); f.text(222, 373, "F here", "tl", "end")
    f.text(256, 346, "55 mm", "tl", "start"); f.line(250, 314, 250, 369, "ln-m thin"); f.line(245, 314, 255, 314, "ln-m thin"); f.line(245, 369, 255, 369, "ln-m thin")
    f.text(222, 348, "spindle", "tl", "end"); return f

@fig("hoist", "Problem C3: the workshop hoist.")
def _():
    f = Fig(330, 240, "An electric motor drives a gearbox, which turns a drum of 200 millimetre diameter. A wire rope wound on the drum holds a load of 260 kilograms.")
    rect(f, 14, 40, 62, 46); f.text(45, 68, "motor")
    rect(f, 98, 34, 72, 58); f.text(134, 68, "gearbox")
    f.line(76, 63, 98, 63, "ln thick"); f.line(170, 63, 206, 63, "ln thick"); f.line(262, 63, 278, 63, "ln thick")
    rect(f, 206, 33, 56, 60, "fm s-ink sw1")  # the drum seen from the side: its axis lies along the shaft
    f.text(234, 22, "drum, 200 mm diameter")
    for x in (219, 224, 229): f.line(x, 33, x, 93, "c2 sw2")
    f.line(234, 33, 234, 160, "c2 sw2"); rect(f, 206, 160, 56, 40); f.text(234, 185, "260 kg")
    f.text(242, 126, "rope", "tl", "start")
    f.line(182, 190, 182, 154, "c1 sw2", "ahs"); f.text(174, 178, "lift", "tl", "end"); return f

@fig("jib", "Problem C5: a wall-mounted jib crane. All joints are pinned.")
def _():
    f = Fig(340, 236, "A wall crane. Pin B on the wall is 1.5 metres above pin A. A horizontal top chord runs from B through joint E to the tip D, 4.0 metres out. A straight sloping lower chord runs from A through joint C to D. A vertical member joins C to E and a diagonal joins B to C. E and C are half way along. The load W hangs at D.")
    X = lambda m: 44 + 66 * m; Y = lambda m: 160 - 66 * m
    f.line(30, 36, 30, 180, "ln thick"); f.raw('<path class="ln thin" d="' + "".join(f"M30 {k}l-8 7" for k in range(38, 176, 10)) + '"/>')
    P = {"A": (0, 0), "B": (0, 1.5), "C": (2, .75), "D": (4, 1.5), "E": (2, 1.5)}
    for a in ("A", "B"): f.line(30, Y(P[a][1]), X(0), Y(P[a][1]), "ln")
    for a, b in (("B", "E"), ("E", "D"), ("A", "C"), ("C", "D"), ("C", "E"), ("B", "C")):
        f.line(X(P[a][0]), Y(P[a][1]), X(P[b][0]), Y(P[b][1]), "ln sw2")
    for k, (x, y) in P.items(): circle(f, X(x), Y(y), 3.5, "fp s-ink sw1", False)
    f.text(X(0) + 4, Y(0) + 20, "A"); f.text(X(0) + 6, Y(1.5) - 9, "B"); f.text(X(2) + 6, Y(.75) + 20, "C"); f.text(X(4) + 14, Y(1.5) - 6, "D"); f.text(X(2), Y(1.5) - 9, "E")
    f.line(X(4), Y(1.5) + 6, X(4), Y(1.5) + 58, "c1 sw2", "ahs"); f.text(X(4), Y(1.5) + 76, "W")
    dim(f, X(0), X(2), 200, "2.0 m"); dim(f, X(2), X(4), 200, "2.0 m")
    vdim(f, Y(1.5), Y(0), 8, "") if False else None
    f.text(X(0) + 50, 30, "1.5 m from A to B", "tl", "start"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    out = {}
    for k, (fn, cap) in FIGS.items():
        f = fn(); f.check(k); out[k] = f.svg(cap)
    for k in want: print("=== " + k); print(out[k])
