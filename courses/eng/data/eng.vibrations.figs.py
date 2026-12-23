# data/eng.vibrations.figs.py: draws the hand figures of eng.vibrations and checks the labels.
# Run: py data/eng.vibrations.figs.py [name|check]   (the plots in the chapter are :::plot blocks)
import sys, io, os
from math import pi
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "eng.mechanics.figs.py"), encoding="utf-8").read()
ns = {"__name__": "figlib"}; exec(src.split("FIGS = {}")[0], ns)   # reuse the Fig class only
Fig, n = ns["Fig"], ns["n"]

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

def spring(f, x, y0, y1, w=9, coils=6, c="ln"):
    lead = 8; h = (y1 - y0 - 2 * lead) / (coils * 2)
    pts = [(x, y0), (x, y0 + lead)]
    for i in range(coils * 2): pts.append((x + (w if i % 2 == 0 else -w), y0 + lead + h * (i + 0.5)))
    pts += [(x, y1 - lead), (x, y1)]
    f.poly(pts, c)

def damper(f, x, y0, y1):
    m = (y0 + y1) / 2
    f.line(x, y0, x, m, "ln"); f.line(x - 8, m, x + 8, m, "ln thick")
    f.poly([(x - 12, m - 14), (x - 12, m + 16), (x + 12, m + 16), (x + 12, m - 14)], "ln")
    f.line(x, m + 16, x, y1, "ln")

def hatch(f, x0, x1, y, up=True):
    f.line(x0, y, x1, y, "ln thick")
    d = -7 if up else 7
    f.raw('<path class="ln thin" d="' + "".join(f"M{n(x)} {n(y)}l7 {d}" for x in range(int(x0), int(x1) - 6, 12)) + '"/>')

@fig("model", "The mass–spring–damper model. One coordinate x, measured from the resting position, says where the mass is.")
def _():
    f = Fig(300, 226, "A mass hanging from a fixed support by a spring of stiffness k and, beside it, a damper with damping coefficient c. A force F of t acts downwards on the mass, and the displacement x is measured downwards from the equilibrium position.")
    hatch(f, 60, 190, 18)
    spring(f, 95, 18, 118); damper(f, 155, 18, 118)
    f.raw('<rect class="fm s-ink sw1" x="70" y="118" width="110" height="44" rx="4"/>'); f.segs += [(70, 118, 180, 118), (70, 162, 180, 162), (70, 118, 70, 162), (180, 118, 180, 162)]
    f.text(125, 145, "mass m")
    f.text(67, 72, "k"); f.text(184, 72, "c")
    f.line(125, 164, 125, 202, "c1 sw2", "ahs"); f.text(134, 196, "F(t)", anchor="start")
    f.line(187, 140, 232, 140, "ln-m thin dash", None, False)
    f.line(222, 140, 222, 186, "c3 sw2", "ahs"); f.text(231, 172, "x", anchor="start")
    f.text(236, 138, "rest", "ts", "start"); f.text(236, 151, "position", "ts", "start")
    return f

@fig("springs", "Springs in parallel share the load, so their stiffnesses add. Springs in series each carry the whole load, so their deflections add.")
def _():
    f = Fig(340, 196, "Left: two springs side by side, in parallel, both joining a support to the same mass; the total stiffness is k1 plus k2. Right: two springs one below the other, in series; one over the total stiffness equals one over k1 plus one over k2.")
    hatch(f, 30, 130, 16); spring(f, 55, 16, 122); spring(f, 105, 16, 122)
    f.raw('<rect class="fm s-ink sw1" x="34" y="122" width="92" height="24" rx="3"/>'); f.segs += [(34, 122, 126, 122)]
    f.text(34, 70, 'k<tspan class="ts" dy="3">1</tspan>'); f.text(127, 70, 'k<tspan class="ts" dy="3">2</tspan>')
    f.text(80, 168, "parallel", "tl tb"); f.text(80, 186, "k = k₁ + k₂")
    hatch(f, 210, 290, 16); spring(f, 250, 16, 68, coils=3); spring(f, 250, 68, 122, coils=3); f.circle(250, 68, 2.5, "fi", False)
    f.raw('<rect class="fm s-ink sw1" x="222" y="122" width="56" height="24" rx="3"/>'); f.segs += [(222, 122, 278, 122)]
    f.text(274, 46, 'k<tspan class="ts" dy="3">1</tspan>'); f.text(274, 100, 'k<tspan class="ts" dy="3">2</tspan>')
    f.text(250, 168, "series", "tl tb"); f.text(250, 186, "1/k = 1/k₁ + 1/k₂")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        if want and want[0] != "check" and k not in want: continue
        f = fn(); f.check(k)
        if want[:1] != ["check"]: print(f"=== {k}"); print(f.svg(cap))
