# data/eng.torsion.figs.py: draws every SVG figure of eng.torsion from computed shapes and checks the labels.
# Run: py data/eng.torsion.figs.py [name|all]
import sys, os, math, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
spec = importlib.util.spec_from_file_location("beamfigs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.beams.figs.py"))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
Fig, n, wall = B.Fig, B.n, B.wall
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def arrow(f, x1, y1, x2, y2, c="c1 sw2"): f.line(x1, y1, x2, y2, c, "ahs")

@fig("twist", "A line drawn along a round shaft becomes part of a helix when the shaft is twisted. The far end turns through the angle of twist θ; the line tilts by the shear strain γ.")
def _():
    f = Fig(330, 176, "A round shaft held at its left end and twisted at its right end by a torque T. A straight line along the surface, shown dashed, moves to a sloping curve. At the free end a radius turns through the angle theta. The slope of the line near the wall is the shear strain gamma. The shaft has length L.")
    x0, x1, cy, R, rx = 50, 240, 80, 44, 13
    wall(f, x0, cy, 56)
    f.raw(f'<path class="fm s-ink sw1" d="M{x0} {cy-R}H{x1}A{rx} {R} 0 0 1 {x1} {cy+R}H{x0}Z"/>')
    f.raw(f'<ellipse class="f2 s-ink sw1" cx="{x1}" cy="{cy}" rx="{rx}" ry="{R}"/>')
    f.segs += [(x0, cy - R, x1, cy - R), (x0, cy + R, x1, cy + R)]
    a0, th = math.radians(55), math.radians(70)
    f.line(x0, cy - R * math.cos(a0), x1, cy - R * math.cos(a0), "ln-m dash", None, False)
    f.poly([(x0 + (x1 - x0) * i / 24, cy - R * math.cos(a0 + th * i / 24)) for i in range(25)], "c1 sw2", False, False)
    P = lambda a: (x1 + rx * math.sin(a), cy - R * math.cos(a))
    f.line(x1, cy, *P(a0), "ln-m dash", None, False); f.line(x1, cy, *P(a0 + th), "c1 sw2", None, False)
    f.text(x1 + 26, cy + 8, "θ")
    f.raw(f'<path class="c2 sw2" d="M{x1+40} {cy-34}A18 40 0 0 1 {x1+40} {cy+34}" marker-end="url(#ahs)"/>'); f.segs += [(x1 + 58, cy - 20, x1 + 58, cy + 20)]
    f.text(x1 + 72, cy + 4, "T")
    f.text(x0 + 40, cy + 6, "γ")
    f.line(x0, 150, x1, 150, "ln-m thin"); f.line(x0, 145, x0, 155, "ln-m thin"); f.line(x1, 145, x1, 155, "ln-m thin"); f.text((x0 + x1) / 2, 168, "L"); return f

@fig("tstress", "Shear stress in a twisted shaft grows in proportion to the distance from the centre. The middle of a solid shaft does little, so a hollow shaft loses little by leaving it out.")
def _():
    f = Fig(330, 182, "Two cross-sections. Solid circle: arrows along a radius grow from zero at the centre to the greatest value at the outer surface. Hollow circle: the arrows start at the inner surface with a value above zero and reach the greatest value at the outer surface.")
    for cx, ri, name in ((75, 0, "solid"), (230, 36, "hollow")):
        f.raw(f'<circle class="fm s-ink sw1" cx="{cx}" cy="80" r="60"/>')
        if ri: f.raw(f'<circle class="fp s-ink sw1" cx="{cx}" cy="80" r="{ri}"/>')
        f.line(cx, 80, cx + 60, 80, "ln thin", None, False)
        for r in ((30, 45, 60) if not ri else (36, 48, 60)): arrow(f, cx + r, 80, cx + r, 80 + 46 * r / 60)
        f.line(cx + ri, 80 + 46 * ri / 60, cx + 60, 126, "c1 thin dash", None, False)
        f.text(cx, 170, name, "tl tb")
    f.text(75, 62, "centre τ = 0", "ts"); f.text(146, 140, "τ max"); f.text(300, 140, "τ max"); return f

@fig("ends", "The four end conditions, with the shape each strut takes as it buckles. Each measure marked KL spans one half wave, the length of the equivalent pinned strut. Dots mark points of zero moment. The dashed curve under the fixed and free strut is its mirror image.")
def _():
    f = Fig(350, 386, "Four vertical struts under a downward load, each bowed sideways, with its half wave measured and marked KL. Pinned at both ends: the half wave is the whole strut, K equals 1. Fixed at both ends: the half wave is the middle half, between points of inflexion a quarter of the length from each end, K equals 0.5. Fixed at the bottom and pinned at the top: the half wave runs from the pinned top down about 0.7 of the length, K equals 0.7. Fixed at the bottom and free at the top: the half wave is the strut plus its mirror image below the base, twice the length, K equals 2.")
    top, bot = 50, 180; L = bot - top
    k = 4.493409
    mix = lambda u: math.sin(k * u) - k * u + k * (1 - math.cos(k * u))
    m = max(mix(i / 200) for i in range(201))
    ui = math.atan(k) / k  # fixed-pinned point of inflexion, measured from the fixed end
    assert abs(ui - 0.3008) < 1e-3
    shapes = [("K = 1", "pin, pin", lambda u: 16 * math.sin(math.pi * u), "pin", "pin", (0, 1)),
              ("K = 0.5", "fix, fix", lambda u: 16 * (1 - math.cos(2 * math.pi * u)) / 2, "fix", "fix", (0.25, 0.75)),
              ("K = 0.7", "fix, pin", lambda u: 16 * mix(u) / m, "fix", "pin", (ui, 1)),
              ("K = 2", "fix, free", lambda u: 22 * (1 - math.cos(math.pi * u / 2)), "fix", "free", (-1, 1))]
    for j, (K, name, v, lo, hi, (u0, u1)) in enumerate(shapes):
        x = 44 + 86 * j
        f.line(x, top, x, bot, "ln-m thin dash", None, False)
        pts = [(x + v(i / 30), bot - L * i / 30) for i in range(31)]
        f.poly(pts, "c1 sw2", False, False)
        xt = pts[-1][0]
        arrow(f, xt, 9 if hi == "fix" else 14, xt, top - (11 if hi == "fix" else 6))
        for end, y, s, px in ((lo, bot, 1, x), (hi, top, -1, xt)):
            if end == "pin": f.raw(f'<circle class="f2 s-ink sw1" cx="{n(px)}" cy="{n(y)}" r="4.5"/>')
            elif end == "fix": f.line(px - 16, y, px + 16, y, "ln thick"); f.raw('<path class="ln thin" d="' + "".join(f"M{n(px-14+i*8)} {n(y)}l{-6 if s>0 else -6} {7*s}" for i in range(5)) + '"/>')
        if u0 < 0:  # mirror image below the base
            f.poly([(x + v(i / 30), bot + L * i / 30) for i in range(31)], "c1 dash", False, False)
        for u in (u0, u1):  # zero-moment points
            f.raw(f'<circle class="fi" cx="{n(x + v(abs(u)))}" cy="{n(bot - L * u)}" r="3"/>')
        ya, yb, xd = bot - L * u1, bot - L * u0, x - 30
        ym = (ya + yb) / 2
        f.line(xd, ya, xd, ym - 11, "ln thin"); f.line(xd, ym + 11, xd, yb, "ln thin")
        f.line(xd - 5, ya, xd + 5, ya, "ln thin"); f.line(xd - 5, yb, xd + 5, yb, "ln thin")
        f.text(xd, ym + 4, "KL")
        f.text(x, 336, K, "tl tb"); f.text(x, 356, name)
    f.text(175, 376, "bottom end, top end", "ts"); return f

@fig("spring", "A helical spring under an axial load F. The wire is twisted, so the shear modulus G, not E, sets the stiffness.")
def _():
    f = Fig(330, 236, "A helical coil spring seen from the side with six coils, loaded by a force F along its axis. D is the mean coil diameter, measured between wire centres, and d is the diameter of the wire.")
    cx, y0, R, p, N = 140, 52, 50, 22, 6
    pts = [(cx + R * math.sin(2 * math.pi * i / 16), y0 + p * i / 16) for i in range(16 * N + 1)]
    f.poly(pts, "c1 sw3", False, False)
    arrow(f, cx, 14, cx, y0 - 3); f.text(cx + 14, 26, "F")
    f.line(cx - R, 204, cx + R, 204, "ln-m thin"); f.line(cx - R, 198, cx - R, 210, "ln-m thin"); f.line(cx + R, 198, cx + R, 210, "ln-m thin"); f.text(cx, 222, "D (mean)")
    x, y = pts[16 + 4]
    f.line(x + 6, y, x + 42, y, "ln thin", None, False); f.text(x + 46, y + 4, "wire, dia. d", "tl", "start")
    f.text(40, 122, "n coils"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
