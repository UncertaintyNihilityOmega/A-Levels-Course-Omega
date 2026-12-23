# data/eng.fluids.figs.py: draws the hand figures of eng.fluids and checks the labels.
# Run: py data/eng.fluids.figs.py [name]   (prints compact SVG to paste into the chapter; "check" lists label clashes only)
import sys, re
from math import sin, cos, tan, radians, pi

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
        t2 = re.sub("<[^>]+>", "", t); w = len(t2) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t2))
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

def dim(f, x1, y1, x2, y2):
    f.line(x1, y1, x2, y2, "ln-m thin")
    if x1 == x2:
        f.line(x1 - 5, y1, x1 + 5, y1, "ln-m thin"); f.line(x2 - 5, y2, x2 + 5, y2, "ln-m thin")
    else:
        f.line(x1, y1 - 5, x1, y1 + 5, "ln-m thin"); f.line(x2, y2 - 5, x2, y2 + 5, "ln-m thin")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("lift", "A hydraulic lift. The same pressure acts on both pistons, so the force on each is in proportion to its area.")
def _():
    f = Fig(330, 190, "Two cylinders of oil joined by a pipe at the bottom. A small piston of area a on the left is pushed down with force f. A large piston of area A on the right carries the load and pushes up with force F.")
    # oil
    f.poly([(50, 90), (80, 90), (80, 150), (170, 150), (170, 90), (290, 90), (290, 174), (50, 174)], "fm2", True, False)
    # walls
    f.poly([(50, 58), (50, 174), (290, 174), (290, 58)], "ln thick")
    f.poly([(80, 58), (80, 150), (170, 150), (170, 58)], "ln thick")
    f.raw('<rect class="f2 s-ink sw1" x="52" y="80" width="26" height="10"/><rect class="f2 s-ink sw1" x="172" y="80" width="116" height="10"/>')
    f.line(65, 30, 65, 76, "c1 sw2", "ahs"); f.text(76, 44, "f", anchor="start")
    f.line(230, 76, 230, 24, "c3 sw2", "ahs"); f.text(241, 38, "F", anchor="start")
    f.text(125, 166, "oil, pressure p")
    f.text(96, 76, "area a", anchor="start"); f.text(284, 70, "area A", anchor="end")
    return f

@fig("gate", "The pressure on a vertical wall grows with depth, so the force arrows form a triangle. The single resultant F acts two thirds of the way down.")
def _():
    f = Fig(340, 226, "A vertical wall holding water of depth H on its left side. Pressure arrows push on the wall and grow steadily from zero at the surface to rho g H at the base, forming a triangle. The resultant force F is drawn two thirds of the depth below the surface.")
    top, base, x = 36, 192, 200
    H = base - top
    f.line(30, top, x, top, "c2"); f.text(80, top - 8, "water surface")
    f.line(x, 22, x, base, "ln thick")
    f.line(30, base, 240, base, "ln thick")
    L = 95
    f.line(x, top, x - L, base - 0.5, "c1", None, True)
    for k in range(1, 6):
        y = top + H * k / 5 - (3 if k == 5 else 0); ln = L * k / 5
        f.line(x - ln, y, x - 3, y, "c1", "ahs", False)
    yf = top + 2 * H / 3
    f.line(x + 4, yf, x + 62, yf, "c3 sw3", "ahs"); f.text(x + 70, yf + 4, "F", "tl tb", "start")
    dim(f, 46, top, 46, base); f.text(58, (top + base) / 2 + 4, "H", anchor="start")
    dim(f, 296, top, 296, yf); f.text(304, (top + yf) / 2 + 4, "⅔H", anchor="start")
    f.line(x + 4, top, 290, top, "ln-m thin dash", None, True)
    f.text(120, 212, "pressure ρgH at the base")
    return f

@fig("manometer", "A mercury manometer across a water pipe. Mercury is pushed down on the high-pressure side; the level difference h gives the pressure difference.")
def _():
    f = Fig(340, 256, "A horizontal water pipe with tappings A and B joined to a U-tube below it. The water is at higher pressure at A, so the mercury in the left limb is pushed down and stands a height h lower than the mercury in the right limb. Water fills both limbs above the mercury.")
    f.poly([(20, 30), (320, 30), (320, 70), (20, 70)], "fm", True, False)
    f.line(20, 30, 320, 30, "ln"); f.line(20, 70, 114, 70, "ln"); f.line(126, 70, 224, 70, "ln"); f.line(236, 70, 320, 70, "ln")
    f.line(44, 50, 84, 50, "c2 sw2", "ahs"); f.text(170, 55, "water, flowing")
    # water in limbs
    f.poly([(114, 70), (126, 70), (126, 178), (114, 178)], "fm", True, False)
    f.poly([(224, 70), (236, 70), (236, 128), (224, 128)], "fm", True, False)
    # mercury
    f.poly([(114, 178), (126, 178), (126, 214), (224, 214), (224, 128), (236, 128), (236, 226), (114, 226)], "fm2", True, False)
    f.poly([(114, 70), (114, 226), (236, 226), (236, 70)], "ln")
    f.poly([(126, 70), (126, 214), (224, 214), (224, 70)], "ln")
    f.line(126, 178, 196, 178, "ln-m thin dash"); f.line(160, 128, 224, 128, "ln-m thin dash")
    dim(f, 180, 128, 180, 178); f.text(170, 157, "h")
    f.text(120, 20, "A"); f.text(230, 20, "B")
    f.text(175, 244, "mercury")
    f.text(104, 122, "water", anchor="end")
    return f

@fig("tube", "A stream tube that narrows. What goes in per second must come out per second, so the fluid speeds up where the area is smaller.")
def _():
    f = Fig(340, 154, "A tube that narrows from area A1 on the left to area A2 on the right, with streamlines crowding together. The velocity arrow v2 in the narrow part is longer than the arrow v1 in the wide part.")
    y = 76
    def edge(s):
        return f"M20 {y - 44 * s}L90 {y - 44 * s}C150 {y - 44 * s} 160 {y - 20 * s} 220 {y - 20 * s}L320 {y - 20 * s}"
    f.raw(f'<path class="fm" d="M20 {y-44}L90 {y-44}C150 {y-44} 160 {y-20} 220 {y-20}L320 {y-20}L320 {y+20}L220 {y+20}C160 {y+20} 150 {y+44} 90 {y+44}L20 {y+44}Z"/>')
    f.raw(f'<path class="ln thick" d="{edge(1)}"/><path class="ln thick" d="{edge(-1)}"/>')
    f.segs += [(20, y - 44, 90, y - 44), (90, y - 44, 155, y - 32), (155, y - 32, 220, y - 20), (220, y - 20, 320, y - 20)]
    f.segs += [(20, y + 44, 90, y + 44), (90, y + 44, 155, y + 32), (155, y + 32, 220, y + 20), (220, y + 20, 320, y + 20)]
    for s in (1, -1):
        f.raw(f'<path class="c2 thin dash" d="M20 {y-22*s}L90 {y-22*s}C150 {y-22*s} 160 {y-10*s} 220 {y-10*s}L320 {y-10*s}"/>')
    f.line(50, y - 44, 50, y + 44, "ln-m thin dash"); f.line(270, y - 20, 270, y + 20, "ln-m thin dash")
    f.line(58, y, 90, y, "c1 sw2", "ahs"); f.text(104, y + 4, "v<tspan class=\"ts\" dy=\"3\">1</tspan>", anchor="start")
    f.line(176, y, 248, y, "c1 sw2", "ahs"); f.text(286, y + 4, "v<tspan class=\"ts\" dy=\"3\">2</tspan>", anchor="start")
    f.text(50, 142, "area A<tspan class=\"ts\" dy=\"3\">1</tspan>"); f.text(270, 142, "area A<tspan class=\"ts\" dy=\"3\">2</tspan>")
    f.line(50, y + 48, 50, 128, "ln-m thin", None, False); f.line(270, y + 24, 270, 128, "ln-m thin", None, False)
    return f

@fig("pitot", "A Pitot-static tube. The nose hole brings the flow to rest and feels the total pressure; the side holes feel only the static pressure.")
def _():
    f = Fig(340, 224, "A tube facing into a flow. A hole in its nose, at the stagnation point, connects to one side of a gauge and feels total pressure p zero. Small holes in the side of the tube connect to the other side of the gauge and feel static pressure p. The gauge reads p zero minus p.")
    for y in (30, 110):
        f.line(14, y, 74, y, "c2 sw2", "ahs")
    f.text(44, 20, "flow")
    # outer tube with round nose
    f.raw('<path class="fm s-ink sw1" d="M135 56L262 56L262 140L238 140L238 84L135 84A14 14 0 0 1 135 56Z"/>')
    f.segs += [(121, 70, 135, 56), (135, 56, 262, 56), (262, 56, 262, 140), (238, 140, 238, 84), (238, 84, 135, 84), (135, 84, 121, 70)]
    f.line(121, 70, 250, 70, "c1 sw2"); f.line(250, 70, 250, 162, "c1 sw2")
    for x in (170,):
        f.raw(f'<circle class="fi" cx="{x}" cy="56" r="2.5"/><circle class="fi" cx="{x}" cy="84" r="2.5"/>')
    f.line(256, 100, 256, 120, "c2 sw2", None, False); f.line(256, 120, 292, 120, "c2 sw2"); f.line(292, 120, 292, 162, "c2 sw2")
    f.raw('<rect class="f2 s-ink sw1" x="232" y="162" width="78" height="30" rx="5"/>')
    f.segs += [(232, 162, 310, 162), (232, 192, 310, 192), (232, 162, 232, 192), (310, 162, 310, 192)]
    f.text(271, 182, "gauge")
    f.text(271, 210, "p<tspan class=\"ts\" dy=\"3\">0</tspan><tspan dy=\"-3\"> − p</tspan>")
    f.text(100, 100, "nose: p<tspan class=\"ts\" dy=\"3\">0</tspan>")
    f.line(108, 88, 119, 76, "ln-m thin", None, False)
    f.text(170, 36, "side holes: p")
    f.line(170, 41, 170, 50, "ln-m thin", None, False)
    return f

@fig("stab", "A floating box tilted to one side. The centre of buoyancy B moves towards the low side. Here M is above G, so weight and upthrust turn the box back upright.")
def _():
    f = Fig(340, 226, "A box floating tilted with its right side lower. Weight acts down through the centre of gravity G. Upthrust acts up through the centre of buoyancy B, which has moved to the right. The line of the upthrust crosses the centre line of the box at the metacentre M, above G.")
    b, d, D, th = 200.0, 50.0, 90.0, radians(12)
    t = tan(th); cx, y0 = 160.0, 180.0
    def W(x, y): return (cx + x * cos(th) + y * sin(th), y0 - (-x * sin(th) + y * cos(th)))
    wl = y0 - d * cos(th)
    f.raw(f'<rect class="fm" x="14" y="{n(wl)}" width="312" height="{n(216 - wl)}"/>')
    box = [W(-b / 2, 0), W(b / 2, 0), W(b / 2, D), W(-b / 2, D)]
    f.poly(box, "f2 s-ink sw2", True)
    xl, xr = W(-b / 2, d - b / 2 * t)[0], W(b / 2, d + b / 2 * t)[0]
    f.line(14, wl, xl, wl, "c2 sw2"); f.line(xr, wl, 326, wl, "c2 sw2")
    f.line(*W(0, 0), *W(0, D + 22), "ln-m thin dash", None, False)
    G = W(0, 55); B = W(t * b * b / (12 * d), d / 2 + t * t * b * b / (24 * d))
    M = W(0, d / 2 + b * b / (12 * d) * (1 + t * t / 2))
    assert abs(M[0] - B[0]) < 0.01 and M[1] < G[1]
    f.line(B[0], B[1], M[0], M[1], "ln-m thin dash", None, False)
    f.line(G[0], G[1], G[0], G[1] + 46, "c1 sw2", "ahs")
    f.line(B[0], B[1], B[0], B[1] - 34, "c3 sw2", "ahs")
    for P in (G, B, M):
        f.raw(f'<circle class="fi" cx="{n(P[0])}" cy="{n(P[1])}" r="3.5"/>')
    f.text(G[0] - 14, G[1] + 2, "G", "tl tb"); f.text(B[0] + 14, B[1] + 6, "B", "tl tb"); f.text(M[0] + 14, M[1] - 1, "M", "tl tb")
    f.text(G[0] - 12, G[1] + 40, "W", anchor="end"); f.text(B[0] + 8, B[1] - 20, "U", anchor="start")
    f.text(16, wl - 8, "water", "tl", "start")
    return f

want = sys.argv[1] if len(sys.argv) > 1 else "check"
for name, (fn, cap) in FIGS.items():
    g = fn(); g.check(name)
    if want == name or want == "all": print(f"== {name}\n" + g.svg(cap))
