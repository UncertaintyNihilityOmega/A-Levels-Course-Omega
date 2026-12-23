# data/eng.bending.figs.py: draws every figure of eng.bending from computed shapes and checks the labels.
# Run: py data/eng.bending.figs.py [name|all]
import sys, os, math, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("beamfigs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.beams.figs.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
Fig, n, pin, roller = B.Fig, B.n, B.pin, B.roller
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def rect(f, x0, y0, x1, y1, c="fm s-ink sw1"):
    f.raw(f'<rect class="{c}" x="{n(x0)}" y="{n(y0)}" width="{n(x1-x0)}" height="{n(y1-y0)}"/>')
    f.segs += [(x0, y0, x1, y0), (x1, y0, x1, y1), (x0, y1, x1, y1), (x0, y0, x0, y1)]
def arrow(f, x1, y1, x2, y2, c="c1 sw2"): f.line(x1, y1, x2, y2, c, "ahs")

@fig("stress", "Bending stress grows in proportion to the distance y from the neutral axis: zero on the axis, greatest at the top and bottom faces. Here the beam sags, so the top is squashed and the bottom stretched.")
def _():
    f = Fig(330, 214, "Left: a rectangular cross-section with the neutral axis across its middle and a fibre at distance y below it. Right: the stress over the depth, two triangles. Compression above the neutral axis, tension below, zero on the axis and greatest at the top and bottom faces.")
    rect(f, 40, 40, 100, 180)
    f.line(24, 110, 130, 110, "ln-m dash", None, False)
    rect(f, 40, 140, 100, 150, "f1 s-ink sw1")
    f.line(114, 112, 114, 145, "ln thin", "ahs"); f.text(121, 132, "y")
    f.text(70, 30, "section")
    zx = 210
    f.poly([(zx, 40), (zx - 60, 40), (zx, 110)], "f1", True, False); f.poly([(zx, 110), (zx + 60, 180), (zx, 180)], "f2", True, False)
    f.line(zx - 60, 40, zx + 60, 180, "c1 sw2", None, False); f.line(zx, 34, zx, 186, "ax")
    for k in (0, 1, 2):
        y = 40 + 23 * k; L = 60 * (110 - y) / 70
        arrow(f, zx - 3, y, zx - L, y)
        y2 = 220 - y; arrow(f, zx + 3, y2, zx + L, y2, "c2 sw2")
    f.line(146, 110, 274, 110, "ln-m dash", None, False); f.text(278, 105, "neutral", "tl", "start"); f.text(278, 119, "axis", "tl", "start")
    f.text(264, 45, "compression"); f.text(160, 176, "tension")
    f.text(zx - 30, 24, "σ max"); f.text(zx + 40, 204, "σ max"); return f

@fig("curve", "A short length of beam bent to a radius R. The neutral surface keeps its length, Rθ. A fibre a distance y further from the centre of curvature has length (R + y)θ: it has been stretched.")
def _():
    f = Fig(330, 290, "A bent segment of beam seen from the side, subtending an angle theta at the centre of curvature O. The neutral surface is at radius R from O. A fibre at distance y below the neutral surface is at radius R plus y and is longer.")
    ox, oy, R = 165, 26, 180
    P = lambda r, a: (ox + r * math.sin(math.radians(a)), oy + r * math.cos(math.radians(a)))
    def arc(r, a0, a1, c, check=True):
        f.poly([P(r, a0 + (a1 - a0) * i / 24) for i in range(25)], c, False, check)
    top, bot, a = R - 34, R + 46, 30
    pts = [P(top, -a + 2 * a * i / 24) for i in range(25)] + [P(bot, a - 2 * a * i / 24) for i in range(25)]
    f.poly(pts, "fm s-ink sw1", True)
    arc(R, -a, a, "ln-m thick dash")
    arc(R + 24, -a, a, "c1 sw2")
    for s in (-a, a): f.line(*P(0, 0), *P(top, s), "ln-m thin dash")
    f.raw(f'<circle class="fi" cx="{ox}" cy="{oy}" r="3"/>'); f.text(ox, 17, "O")
    arc(34, -a, a, "ln thin"); f.text(ox, oy + 50, "θ")
    f.line(ox, oy + 60, ox, oy + R - 4, "ln thin", "ahs", False); f.text(ox + 10, 140, "R")
    x1, y1 = P(R, a); f.text(x1 + 22, y1 - 14, "neutral", "tl", "start"); f.text(x1 + 22, y1, "surface", "tl", "start")
    x2, y2 = P(R + 24, 16); f.line(x2, y2 + 1, x2, 270, "ln thin", None, False); f.text(x2 - 4, 283, "fibre: length (R + y)θ")
    x3, y3 = P(R, -a); x4, y4 = P(R + 24, -a); f.line(x3 - 12, y3 + 7, x4 - 12, y4 + 7, "ln thin"); f.text((x3 + x4) / 2 - 30, (y3 + y4) / 2 + 8, "y"); return f

@fig("sections", "Three sections with the same area of steel, 3200 mm², drawn to the same scale. Moving material away from the neutral axis raises I and Z many times over.")
def _():
    f = Fig(340, 246, "Three cross-sections of equal area on a common neutral axis. A solid square 57 millimetres: I 85 centimetres to the fourth, Z 30 cubic centimetres. A rectangle 40 by 80 millimetres standing upright: I 171, Z 43. A universal beam 203 by 133: I 2340, Z 230.")
    k, cy = 0.8, 96
    a = math.sqrt(3200) * k
    rect(f, 45 - a / 2, cy - a / 2, 45 + a / 2, cy + a / 2, "f1 s-ink sw1")
    rect(f, 134 - 16, cy - 32, 134 + 16, cy + 32, "f1 s-ink sw1")
    D, W, T, t = 203.2 * k, 133.2 * k, 7.8 * k, 5.7 * k; x = 265
    pts = [(x - W / 2, cy - D / 2), (x + W / 2, cy - D / 2), (x + W / 2, cy - D / 2 + T), (x + t / 2, cy - D / 2 + T), (x + t / 2, cy + D / 2 - T), (x + W / 2, cy + D / 2 - T), (x + W / 2, cy + D / 2), (x - W / 2, cy + D / 2), (x - W / 2, cy + D / 2 - T), (x - t / 2, cy + D / 2 - T), (x - t / 2, cy - D / 2 + T), (x - W / 2, cy - D / 2 + T)]
    f.poly(pts, "f1 s-ink sw1", True)
    f.line(8, cy, 332, cy, "ln-m thin dash", None, False)
    for cx, nm, I, Z in ((45, "square", "85", "30"), (134, "40 × 80", "171", "43"), (265, "I-beam", "2340", "230")):
        f.text(cx, 200, nm, "tl tb"); f.text(cx, 220, "I " + I + " cm⁴"); f.text(cx, 238, "Z " + Z + " cm³")
    return f

@fig("deflect", "The bent shape of a simply supported beam, much exaggerated. δ is the deflection at distance x, and the slope of the bent beam is dδ/dx.")
def _():
    f = Fig(330, 182, "A simply supported beam under a distributed load, drawn in its deflected shape below the straight unloaded line. At distance x from the left end the deflection downwards is delta. A tangent at the left end shows the slope.")
    x0, x1, y0, A = 40, 290, 60, 70
    X = lambda u: x0 + (x1 - x0) * u
    d = lambda u: A * (u - 2 * u ** 3 + u ** 4) * 16 / 5
    f.line(x0, y0, x1, y0, "ln-m thin dash", None, False)
    f.poly([(X(i / 24), y0 + d(i / 24)) for i in range(25)], "ln thick")
    pin(f, x0, y0); roller(f, x1, y0)
    m = A * 16 / 5 / (x1 - x0)
    f.line(x0, y0, x0 + 100, y0 + 100 * m, "c3 sw2 dash")
    f.text(x0 + 74, y0 + 100 * m + 16, "slope at A")
    u = 0.66
    arrow(f, X(u), y0 + 2, X(u), y0 + d(u) - 2); f.text(X(u) + 10, y0 + d(u) / 2 + 4, "δ")
    f.line(x0, 30, X(u), 30, "ln-m thin"); f.line(x0, 25, x0, 35, "ln-m thin"); f.line(X(u), 25, X(u), 35, "ln-m thin"); f.text((x0 + X(u)) / 2, 22, "x")
    f.text(x0 - 22, y0 + 5, "A"); f.text(x1 + 22, y0 + 5, "B"); return f

@fig("tee", "The T-section of the worked example. Its centroid, where the neutral axis lies, is 90 mm above the bottom: nearer the flange, where most of the area is far from the web's middle.")
def _():
    f = Fig(330, 272, "A T-shaped cross-section: a flange 100 millimetres wide and 12 thick on top of a web 12 millimetres wide and 120 tall. The neutral axis is 90 millimetres above the bottom. The flange centre is 36 millimetres above it and the web centre 30 millimetres below it.")
    k = 1.5; bot = 240; cx = 130
    top = bot - 132 * k
    f.poly([(cx - 75, top), (cx + 75, top), (cx + 75, top + 18), (cx + 9, top + 18), (cx + 9, bot), (cx - 9, bot), (cx - 9, top + 18), (cx - 75, top + 18)], "fm s-ink sw1", True)
    na = bot - 90 * k
    f.line(40, na, 232, na, "ln-m dash", None, False)
    for y, lab in ((bot - 126 * k, "flange centre"), (bot - 60 * k, "web centre")):
        f.raw(f'<circle class="fi" cx="{cx}" cy="{n(y)}" r="3"/>')
    f.text(245, na + 4, "neutral axis", "tl", "start")
    f.line(cx - 75, top - 14, cx + 75, top - 14, "ln-m thin"); f.line(cx - 75, top - 19, cx - 75, top - 9, "ln-m thin"); f.line(cx + 75, top - 19, cx + 75, top - 9, "ln-m thin"); f.text(cx, top - 20, "100")
    f.text(cx + 110, top + 13, "12 thick")
    f.text(cx + 40, bot - 20, "12 wide")
    f.line(30, na, 30, bot, "ln thin", "ahs"); f.text(12, (na + bot) / 2 + 4, "90")
    f.line(cx - 40, bot - 60 * k, cx - 40, na + 2, "ln thin"); f.text(cx - 58, bot - 60 * k - 18, "30")
    f.line(cx - 46, bot - 60 * k, cx - 34, bot - 60 * k, "ln-m thin")
    f.line(cx - 90, bot - 126 * k, cx - 90, na - 2, "ln thin"); f.text(cx - 104, (bot - 126 * k + na) / 2 + 4, "36")
    f.line(cx - 96, bot - 126 * k, cx - 84, bot - 126 * k, "ln-m thin")
    f.text(cx, 262, "dimensions in mm", "ts"); return f

@fig("shear", "Shear stress down the depth of an I-section. The web carries almost all of it; the flanges, being wide, carry very little.")
def _():
    f = Fig(330, 232, "Left: an I-shaped cross-section. Right: the shear stress plotted against height. It is small in the flanges, jumps up where the web begins, rises in a gentle curve to its greatest value at the neutral axis, and falls again.")
    D, Bf, T, t = 203.2, 133.2, 7.8, 5.7
    k = 0.9; cx, cy = 75, 116
    X = lambda v: cx + v * k; Y = lambda y: cy - y * k
    h = D / 2; hw = h - T
    pts = [(-Bf/2, h), (Bf/2, h), (Bf/2, hw), (t/2, hw), (t/2, -hw), (Bf/2, -hw), (Bf/2, -h), (-Bf/2, -h), (-Bf/2, -hw), (-t/2, -hw), (-t/2, hw), (-Bf/2, hw)]
    f.poly([(X(a), Y(b)) for a, b in pts], "fm s-ink sw1", True)
    def Q(y):
        if abs(y) >= hw: return Bf * (h * h - y * y) / 2
        return Bf * (h * h - hw * hw) / 2 + t * (hw * hw - y * y) / 2
    I = (Bf * D ** 3 - (Bf - t) * (D - 2 * T) ** 3) / 12
    width = lambda y: Bf if abs(y) > hw else t
    ys = [h, (h + hw) / 2, hw + 1e-9] + [hw - 1e-9 - (2 * hw - 2e-9) * i / 20 for i in range(21)] + [-hw - 1e-9, -(h + hw) / 2, -h]
    tau = [Q(y) / (I * width(y)) for y in ys]
    m = max(tau); zx = 185
    P = [(zx + 105 * v / m, Y(y)) for v, y in zip(tau, ys)]
    f.poly([(zx, Y(h))] + P + [(zx, Y(-h))], "f1", True, False)
    f.poly(P, "c1 sw2")
    f.line(zx, Y(h) - 8, zx, Y(-h) + 8, "ax")
    f.line(8, cy, 165, cy, "ln-m thin dash", None, False)
    f.text(248, 20, "shear stress τ")
    f.text(zx + 52, cy + 4, "greatest at axis", "ts")
    f.text(75, 226, "section"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
