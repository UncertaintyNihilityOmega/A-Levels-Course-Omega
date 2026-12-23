# data/eng.flow.figs.py: draws the hand figures of eng.flow and checks the labels.
# Run: PYTHONIOENCODING=utf-8 py data/eng.flow.figs.py [name|all]   (no argument: lists label clashes only)
import sys, os, re
from math import sin, cos, radians
sys.argv, args = [sys.argv[0], "none"], sys.argv[1:]
exec(open(os.path.join(os.path.dirname(__file__), "eng.fluids.figs.py"), encoding="utf-8").read().split("FIGS = {}")[0])

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

def sub(a, b): return f'{a}<tspan class="ts" dy="3">{b}</tspan>'

@fig("shear", "Oil between a moving plate and a fixed one. The oil sticks to both, so its velocity changes steadily across the gap.")
def _():
    f = Fig(330, 152, "A thin layer of oil between two flat plates. The top plate moves to the right at speed U; the bottom plate is fixed. Velocity arrows in the oil grow evenly from zero at the bottom to U at the top.")
    f.raw('<rect class="fm2" x="30" y="42" width="270" height="80"/>')
    f.raw('<rect class="f2 s-ink sw1" x="30" y="26" width="270" height="16"/><rect class="f2 s-ink sw1" x="30" y="122" width="270" height="10"/>')
    f.segs += [(30, 26, 300, 26), (30, 42, 300, 42), (30, 122, 300, 122), (30, 132, 300, 132)]
    x0 = 90
    f.line(x0, 42, x0, 122, "ln-m thin")
    for k in range(1, 6):
        y = 122 - 16 * k
        f.line(x0, y + (3 if k == 5 else 0), x0 + 22 * k, y + (3 if k == 5 else 0), "c2", "ahs", False)
    f.line(x0, 122, x0 + 110, 45, "c2 dash")
    f.line(250, 14, 296, 14, "c1 sw2", "ahs", False); f.text(242, 18, "U", anchor="end")
    f.text(30, 18, "moving plate", anchor="start"); f.text(165, 148, "fixed plate")
    dim(f, 260, 42, 260, 122); f.text(270, 86, "h", anchor="start")
    f.text(215, 100, "oil")
    return f

@fig("profiles", "Velocity across a pipe with the same mean speed V (dashed). Laminar flow is a parabola with twice the mean speed at the centre; turbulent flow is much flatter.")
def _():
    f = Fig(330, 250, "Two pipes seen from the side. Top: laminar flow, a parabolic velocity profile whose centre speed is twice the mean speed V. Bottom: turbulent flow, a flat blunt profile whose centre speed is only about 1.2 times V.")
    R, V, x0 = 42.0, 90.0, 60.0
    def lam(s): return 2 * (1 - s * s)
    def turb(s): return (60 / 49) * (1 - abs(s)) ** (1 / 7)
    for cy, u, name in ((72, lam, "laminar"), (192, turb, "turbulent")):
        f.line(20, cy - R, 310, cy - R, "ln thick"); f.line(20, cy + R, 310, cy + R, "ln thick")
        f.line(x0, cy - R, x0, cy + R, "ln-m thin")
        pts = [(x0 + V * u(s), cy + R * s) for s in [(-1 + i / 40) for i in range(81)]]
        f.poly(pts, "c1 sw2")
        for s in (-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75):
            f.line(x0, cy + R * s, x0 + V * u(s) - 2, cy + R * s, "c2", "ahs", False)
        f.line(x0 + V, cy - R, x0 + V, cy + R, "ln-m thin dash", None, False)
        f.text(306, cy + 5, name, anchor="end")
    f.text(x0 + V, 20, "V (mean)"); f.text(x0 + V, 140, "V (mean)")
    return f

@fig("bend", "A pipe bend seen from above. The water changes direction, and pressure pushes on both cut ends of the bend, so the bend is pushed outwards and needs holding.")
def _():
    f = Fig(340, 244, "A pipe bend seen from above, turning through 90 degrees. Water enters from the left with speed v1 and leaves upwards with speed v2. Pressure forces p1 A and p2 A push into the two ends of the bend. The force R of the water on the bend points outwards, down and to the right.")
    f.raw('<path class="fm" d="M40 150L150 150A50 50 0 0 0 200 100L200 40L240 40L240 100A90 90 0 0 1 150 190L40 190Z"/>')
    f.raw('<path class="ln thick" d="M40 150L150 150A50 50 0 0 0 200 100L200 40"/><path class="ln thick" d="M40 190L150 190A90 90 0 0 0 240 100L240 40"/>')
    f.segs += [(40, 150, 150, 150), (150, 150, 185, 135), (185, 135, 200, 100), (200, 100, 200, 40), (40, 190, 150, 190), (150, 190, 214, 164), (214, 164, 240, 100), (240, 100, 240, 40)]
    f.line(60, 170, 112, 170, "c2 sw2", "ahs"); f.text(128, 174, sub("v", 1))
    f.line(220, 108, 220, 72, "c2 sw2", "ahs"); f.text(220, 58, sub("v", 2))
    f.line(4, 170, 36, 170, "c1 sw2", "ahs"); f.text(18, 140, sub("p", 1) + '<tspan dy="-3">A</tspan>')
    f.line(220, 6, 220, 36, "c1 sw2", "ahs"); f.text(248, 22, sub("p", 2) + '<tspan dy="-3">A</tspan>', anchor="start")
    f.line(218, 168, 260, 210, "c3 sw3", "ahs"); f.text(264, 230, "R: force on bend")
    return f

@fig("wake", "Flow past a sphere. A turbulent boundary layer clings to the surface for longer, leaving a narrower wake and less drag. Golf-ball dimples use this.")
def _():
    f = Fig(330, 262, "Two spheres in a flow from the left. Top: the boundary layer is laminar and separates near the widest part of the sphere, leaving a wide wake behind it. Bottom: the boundary layer is turbulent and stays attached further round, leaving a narrow wake.")
    r, cx = 30.0, 110.0
    for cy, ang, endh, t1 in ((62, 82, 44, "laminar layer: wide wake"), (188, 118, 15, "turbulent layer: narrow wake")):
        sx, sy = cx - r * cos(radians(ang)), r * sin(radians(ang))
        f.raw(f'<path class="fm2" d="M{n(sx)} {n(cy - sy)}C{n(sx + 45)} {n(cy - sy - 9)} 220 {n(cy - endh)} 312 {n(cy - endh)}L312 {n(cy + endh)}C220 {n(cy + endh)} {n(sx + 45)} {n(cy + sy + 9)} {n(sx)} {n(cy + sy)}Z"/>')
        for s in (-1, 1):
            f.raw(f'<path class="c2" d="M{n(sx)} {n(cy + s * sy)}C{n(sx + 45)} {n(cy + s * (sy + 9))} 220 {n(cy + s * endh)} 312 {n(cy + s * endh)}"/>')
            f.raw(f'<path class="c2" d="M14 {n(cy + s * 22)}C70 {n(cy + s * 22)} 70 {n(cy + s * 46)} 112 {n(cy + s * 46)}C170 {n(cy + s * 46)} 220 {n(cy + s * (endh + 9))} 312 {n(cy + s * (endh + 9))}"/>')
            f.segs += [(sx, cy + s * sy, sx + 70, cy + s * (sy + (endh - sy) * 0.5)), (sx + 70, cy + s * (sy + (endh - sy) * 0.5), 312, cy + s * endh)]
            f.segs += [(14, cy + s * 22, 112, cy + s * 46), (112, cy + s * 46, 312, cy + s * (endh + 9))]
        f.line(14, cy, cx - r - 6, cy, "c2", "ahs")
        f.raw(f'<circle class="f2 s-ink sw2" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"/>')
        for s in (-1, 1):
            f.raw(f'<circle class="fi" cx="{n(sx)}" cy="{n(cy + s * sy)}" r="3"/>')
        f.text(222, cy + 5, "wake")
        f.text(165, cy + 68, t1)
    return f

want = args[0] if args else "check"
for name, (fn, cap) in FIGS.items():
    g_ = fn(); g_.check(name)
    if want == name or want == "all": print(f"== {name}\n" + g_.svg(cap))
