# data/eng.stress.figs.py: draws every figure of eng.stress and checks the labels.
# Run: py data/eng.stress.figs.py [name|all]
import sys, os, math, importlib.util
spec = importlib.util.spec_from_file_location("beamfigs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.beams.figs.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
Fig, n, wall = B.Fig, B.n, B.wall
FIGS = {}
sys.stdout.reconfigure(encoding="utf-8")
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def rect(f, x0, y0, x1, y1, c="fm s-ink sw1"):
    f.raw(f'<rect class="{c}" x="{n(x0)}" y="{n(y0)}" width="{n(x1-x0)}" height="{n(y1-y0)}"/>')
    f.segs += [(x0, y0, x1, y0), (x1, y0, x1, y1), (x0, y1, x1, y1), (x0, y0, x0, y1)]
def arrow(f, x1, y1, x2, y2, c="c1 sw2"): f.line(x1, y1, x2, y2, c, "ahs")
def dim(f, x0, x1, y, t, ty=None):
    f.line(x0, y, x1, y, "ln-m thin"); f.line(x0, y - 4, x0, y + 4, "ln-m thin"); f.line(x1, y - 4, x1, y + 4, "ln-m thin")
    f.text((x0 + x1) / 2, ty or y + 15, t)

@fig("axial", "A bar in tension stretches by δ. Cut it anywhere: the stress is spread over the whole cut face, and the stresses add up to F.")
def _():
    f = Fig(330, 196, "Three views of a bar built into a wall. Unloaded it has length L. Pulled by a force F it stretches by delta. Cut across, the cut face carries a uniform stress sigma equal to F divided by A.")
    wall(f, 40, 32, 16); rect(f, 40, 22, 230, 42); f.text(135, 15, "unloaded"); dim(f, 40, 230, 54, "L")
    wall(f, 40, 106, 16); rect(f, 40, 96, 262, 116, "f1 s-ink sw1"); arrow(f, 264, 106, 304, 106); f.text(314, 110, "F")
    f.line(230, 46, 230, 130, "ln-m thin dash", None, False); f.line(262, 118, 262, 130, "ln-m thin dash", None, False); dim(f, 230, 262, 126, "δ")
    wall(f, 40, 167, 16); rect(f, 40, 152, 150, 182)
    for y in (156, 167, 178): arrow(f, 152, y, 188, y, "c2 sw2")
    f.text(238, 171, "σ = F / A"); f.text(100, 145, "cut here: area A"); return f

@fig("shear", "Single shear: one plane of the pin is cut. Double shear: two planes share the load, so each carries half.")
def _():
    f = Fig(330, 262, "Top: two overlapping plates joined by a pin, pulled opposite ways with force F. The pin has one shear plane where the plates meet. Bottom: a plate held in a fork by a pin. The pin has two shear planes, one above and one below the middle plate.")
    f.text(165, 15, "Single shear", "tl tb")
    rect(f, 50, 42, 200, 58); rect(f, 130, 58, 280, 74, "f1 s-ink sw1"); rect(f, 156, 32, 174, 84, "f2 s-ink sw1")
    arrow(f, 48, 50, 14, 50); f.text(24, 40, "F"); arrow(f, 282, 66, 316, 66); f.text(306, 56, "F")
    f.line(146, 58, 184, 58, "ln thick dash", None, False); f.text(165, 102, "1 shear plane")
    f.text(165, 132, "Double shear", "tl tb")
    rect(f, 130, 156, 280, 170, "f1 s-ink sw1"); rect(f, 50, 170, 200, 194); rect(f, 130, 194, 280, 208, "f1 s-ink sw1"); rect(f, 156, 146, 174, 218, "f2 s-ink sw1")
    arrow(f, 48, 182, 14, 182); f.text(24, 172, "F")
    arrow(f, 282, 163, 316, 163); f.text(306, 153, "F/2"); arrow(f, 282, 201, 316, 201); f.text(306, 222, "F/2")
    for y in (170, 194): f.line(146, y, 184, y, "ln thick dash", None, False)
    f.text(165, 240, "2 shear planes"); f.text(165, 256, "(dashed)", "ts"); return f

@fig("lap", "The lap joint of the worked example, seen from above and from the side. The plate is weakest across a bolt hole, where the net width is 47 mm.")
def _():
    f = Fig(330, 228, "Plan view: two steel plates 60 millimetres wide overlap and are joined by two bolts, one behind the other along the line of the 30 kilonewton pull. The net section passes through the first bolt hole. Side view: each plate is 6 millimetres thick, so each bolt is in single shear.")
    s = 1.2; y0, y1 = 36, 36 + 60 * s
    rect(f, 50, y0, 216, y1); rect(f, 124, y0, 290, y1, "f1 s-ink sw1")
    for x in (150, 190):
        f.raw(f'<circle class="f2 s-ink sw1" cx="{x}" cy="72" r="7.8"/>'); f.segs += [(x - 8, 64, x + 8, 64), (x - 8, 80, x + 8, 80), (x - 8, 64, x - 8, 80), (x + 8, 64, x + 8, 80)]
    f.line(150, 24, 150, 62, "c3 sw2 dash", None, False); f.line(150, 82, 150, 120, "c3 sw2 dash", None, False); f.text(150, 17, "net section")
    arrow(f, 48, 72, 12, 72); f.text(27, 62, "30 kN"); arrow(f, 292, 72, 326, 72); f.text(311, 62, "30 kN")
    dim(f, 50, 124, 122, "plate A", 137); dim(f, 216, 290, 122, "plate B", 137)
    rect(f, 50, 166, 216, 176); rect(f, 124, 176, 290, 186, "f1 s-ink sw1")
    for x in (150, 190):
        rect(f, x - 7, 166, x + 7, 186, "f2 s-ink sw1"); rect(f, x - 11, 158, x + 11, 166, "f2 s-ink sw1"); rect(f, x - 11, 186, x + 11, 194, "f2 s-ink sw1")
    arrow(f, 48, 171, 12, 171); arrow(f, 292, 181, 326, 181)
    f.text(170, 214, "one shear plane in each bolt"); return f

@fig("compound", "Heated apart, the copper would grow more than the steel. Joined end to end by rigid plates, they must finish at one length: the copper ends up squashed and the steel stretched.")
def _():
    f = Fig(330, 300, "A steel rod inside a copper tube. First panel, free to expand separately when heated: the copper grows further than the steel. Second panel, joined by rigid end plates: both finish at the same length in between, with the copper in compression and the steel in tension.")
    k = 60 / 1000e-6
    xs, xc = 230 + k * 600e-6, 230 + k * 825e-6
    xf = 230 + k * (600e-6 + 23.0488 / 210000)
    def panel(top, s_end, c_end):
        wall(f, 40, top + 34, 38)
        rect(f, 40, top, c_end, top + 20, "f2 s-ink sw1"); rect(f, 40, top + 24, s_end, top + 44, "f1 s-ink sw1"); rect(f, 40, top + 48, c_end, top + 68, "f2 s-ink sw1")
        f.text(125, top + 14, "copper", "ts"); f.text(125, top + 38, "steel", "ts"); f.text(125, top + 62, "copper", "ts")
    f.text(165, 15, "Heated, not yet joined"); panel(32, xs, xc)
    f.line(230, 24, 230, 108, "ln-m thin dash", None, False); f.text(200, 116, "cold length", "ts")
    f.text(165, 148, "Joined: one common length"); panel(162, xf, xf)
    rect(f, xf, 156, xf + 10, 236, "f3 s-ink sw1")
    f.line(230, 232, 230, 244, "ln-m thin dash", None, False)
    arrow(f, 322, 172, 290, 172); arrow(f, 290, 196, 322, 196, "c2 sw2"); arrow(f, 322, 220, 290, 220)
    f.text(165, 262, "copper: compression"); f.text(165, 282, "steel: tension"); return f

@fig("cylinder", "Cut a pressure vessel in half. Along the cylinder, the pressure on the cut area 2rL is held by two strips of wall. Across it, the pressure on the end is held by a ring of wall.")
def _():
    f = Fig(330, 344, "Top: end view of half a thin cylinder. Pressure p pushes outwards on the inside; the hoop stress in the two cut walls pulls down. Bottom: side view of one end of the cylinder cut across. Pressure pushes on the end cap; the longitudinal stress in the cut wall pulls back.")
    cx, cy, R, r = 165, 124, 96, 85
    f.raw(f'<path class="fm s-ink sw1" d="M{cx-R} {cy}A{R} {R} 0 0 1 {cx+R} {cy}H{cx+r}A{r} {r} 0 0 0 {cx-r} {cy}Z"/>')
    pts = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a in range(0, 181, 5)]
    pin = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in range(0, 181, 5)]
    for P in (pts, pin): f.segs += [(*P[i], *P[i + 1]) for i in range(len(P) - 1)]
    for a in (25, 57, 90, 123, 155):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        arrow(f, cx + 50 * c, cy - 50 * s, cx + 76 * c, cy - 76 * s, "c2 sw2")
    f.text(165, 108, "pressure p")
    f.line(cx - r, cy, cx + r, cy, "ln-m thin dash")
    f.text(165, 142, "width 2r")
    for x in (cx - 90.5, cx + 90.5): arrow(f, x, cy + 2, x, cy + 36)
    f.text(cx - 58, 160, "σₕtL"); f.text(cx + 58, 160, "σₕtL")
    rect(f, 100, 206, 232, 216); rect(f, 100, 278, 232, 288); rect(f, 232, 206, 242, 288)
    for y in (227, 247, 267): arrow(f, 196, y, 228, y, "c2 sw2")
    f.text(165, 251, "p on πr²")
    for y in (211, 283): arrow(f, 98, y, 62, y)
    f.text(46, 215, "σₗ"); f.text(46, 287, "σₗ")
    f.text(165, 312, "ring of wall, area 2πrt"); f.text(165, 332, "L is the length of the half cylinder", "ts"); return f

@fig("slant", "The pull F on a slanting cut splits into a part at right angles to the face, F cos θ, and a part along the face, F sin θ. The face is larger than the straight cross-section: A / cos θ.")
def _():
    f = Fig(330, 168, "A bar in tension cut on a slanting plane whose normal is at angle theta to the axis. The force F on the cut face is resolved into F cos theta along the normal and F sin theta along the face.")
    f.poly([(48, 36), (190, 36), (150, 116), (48, 116)], "fm s-ink sw1", True)
    arrow(f, 46, 76, 12, 76); f.text(22, 66, "F")
    mx, my, L = 170, 76, 110
    nx, ny = 2 / math.sqrt(5), 1 / math.sqrt(5)
    N = (mx + L * nx * nx, my + L * nx * ny); S = (mx + L * ny * ny, my - L * ny * nx)
    arrow(f, mx, my, mx + L, my); f.text(mx + L + 14, my + 4, "F")
    arrow(f, mx, my, N[0], N[1], "c2 sw2"); arrow(f, mx, my, S[0], S[1], "c3 sw2")
    f.line(N[0], N[1], mx + L, my, "ln-m thin dash", None, False); f.line(S[0], S[1], mx + L, my, "ln-m thin dash", None, False)
    f.text(N[0] + 6, N[1] + 18, "F cos θ"); f.text(S[0] + 26, S[1] - 6, "F sin θ")
    f.raw(f'<path class="ln thin" d="M{n(mx+34)} {my}A34 34 0 0 1 {n(mx+34*nx)} {n(my+34*ny)}"/>'); f.text(220, 89, "θ")
    f.text(95, 80, "bar"); f.text(96, 140, "slanting face"); f.text(96, 156, "area A / cos θ"); return f

@fig("hole", "A picture of how the force flows through a plate with a hole (a schematic). The lines cannot pass through the hole, so they crowd beside it, and the stress there is higher.")
def _():
    f = Fig(330, 190, "A plate pulled from left to right with a round hole in the middle. Evenly spaced lines of force bend round the hole and crowd together just above and below it, where the stress is greatest, about three times the stress far away.")
    cx, cy, a = 165, 95, 24
    f.raw(f'<rect class="fm s-ink sw1" x="45" y="20" width="240" height="150"/><circle class="fp s-ink sw1" cx="{cx}" cy="{cy}" r="{a}"/>')
    for y0 in (6, 20, 38, 60):
        for sign in (-1, 1):
            pts = []
            for x in (-120, -84, -60, -46, -36, -28, -22, -15, -8, 0, 8, 15, 22, 28, 36, 46, 60, 84, 120):
                lo, hi = math.sqrt(max(a * a - x * x, 0)) + 1e-9, 150.0
                for _ in range(60):
                    m = (lo + hi) / 2
                    if m * (1 - a * a / (x * x + m * m)) > y0: hi = m
                    else: lo = m
                pts.append((cx + x, cy + sign * lo))
            f.poly(pts, "c1", False, True)
    for y in (48, 95, 142): arrow(f, 43, y, 12, y); arrow(f, 287, y, 318, y)
    f.text(27, 36, "σ"); f.text(303, 36, "σ")
    f.text(165, 186, "crowded lines: high stress", "ts"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
