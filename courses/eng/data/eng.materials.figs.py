# data/eng.materials.figs.py: figures of eng.materials.  Run: py data/eng.materials.figs.py all
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4figs import *

# the test data of the first worked example: 6082 aluminium, diameter 10.0 mm, gauge length 50 mm
DATA = [(0, 0), (5.5, 0.050), (11.0, 0.100), (16.5, 0.150), (20.0, 0.188), (22.0, 0.300), (23.5, 0.700)]

@fig("curves", "Five engineering stress–strain curves to one scale (typical shapes). Cast iron and glass break at strains too small to see.")
def _():
    f = Fig(340, 262, "Stress against strain from 0 to 60 percent. Mild steel rises almost vertically to 275 megapascals, climbs to 410 and breaks at 25 percent. Aluminium alloy reaches 310 and breaks at 10 percent. Grey cast iron reaches 250 and glass 33, both breaking below 1 percent. Nylon stays below 100 but stretches to 60 percent.")
    X = lambda e: 48 + 4.6 * e * 100; Y = lambda s: 224 - 0.42 * s
    axes(f, 48, 224, 332, 22, [(v / 100, str(v)) for v in (0, 10, 20, 30, 40, 50, 60)], [(v, str(v)) for v in (100, 200, 300, 400)], X, Y)
    for name, c in (("steel", "c1 sw2"), ("aluminium", "c2 sw2"), ("castiron", "c3 sw2"), ("glass", "c4 sw2"), ("nylon", "ln sw2")):
        pts = thin([(X(e), Y(s)) for e, s in samples(name, npts=80)]); f.poly(pts, c)
        x, y = pts[-1]; f.raw(f'<path class="ln thin" d="M{n(x-3)} {n(y-3)}l6 6M{n(x-3)} {n(y+3)}l6 -6"/>')
    f.text(X(.17), Y(410) - 8, "mild steel"); f.text(X(.105), Y(285) + 18, "aluminium alloy", "tl", "start")
    f.text(X(.037), Y(240) + 40, "cast iron", "tl", "start"); f.line(X(.037) - 3, Y(240) + 36, X(.006), Y(225), "ln-m thin", None, False)
    f.text(X(.07), 217.5, "glass", "tl", "start"); f.line(X(.07) - 6, 213, X(.001), Y(25), "ln-m thin", None, False)
    f.text(X(.47), Y(75) - 10, "nylon")
    f.text(8, 14, "stress / MPa", "tl", "start"); f.text(190, 256, "strain / %"); return f

@fig("zoom", "The first 1% of strain. Only here can you see the slopes: steel is the stiffest, nylon by far the least stiff.")
def _():
    f = Fig(340, 262, "Stress against strain from 0 to 1 percent. Steel has the steepest straight line, then yields flat at 275 megapascals. Cast iron curves gently and breaks at 0.6 percent. Aluminium alloy is less steep, then bends over above 260. Glass is a short straight line ending at 33 megapascals. Nylon is a low, shallow line.")
    X = lambda e: 48 + 270 * e * 100; Y = lambda s: 224 - 0.6 * s
    axes(f, 48, 224, 332, 22, [(v / 1000, f"{v/10:g}") for v in (0, 2, 4, 6, 8, 10)], [(v, str(v)) for v in (100, 200, 300)], X, Y)
    for name, c in (("steel", "c1 sw2"), ("aluminium", "c2 sw2"), ("castiron", "c3 sw2"), ("glass", "c4 sw2"), ("nylon", "ln sw2")):
        pts = thin([(X(e), Y(s)) for e, s in samples(name, upto=0.01, npts=80)]); f.poly(pts, c)
        x, y = pts[-1]
        if name in ("castiron", "glass"): f.raw(f'<path class="ln thin" d="M{n(x-3)} {n(y-3)}l6 6M{n(x-3)} {n(y+3)}l6 -6"/>')
    f.text(X(.0022), Y(300) + 4, "steel"); f.text(X(.0062), Y(232), "cast iron", "tl", "start")
    f.text(X(.0078), Y(300) - 6, "aluminium"); f.text(X(.0011), Y(33) + 0, "glass", "tl", "start"); f.text(X(.0078), Y(22) - 8, "nylon")
    f.text(8, 14, "stress / MPa", "tl", "start"); f.text(190, 256, "strain / %"); return f

@fig("anatomy", "Mild steel. The solid curve divides the load by the original area; the dashed true stress divides by the area the test piece really has.")
def _():
    f = Fig(340, 270, "Mild steel stress against strain to 25 percent. A steep elastic rise to the yield stress of 275 megapascals, a short flat plateau, a rise to the tensile strength of 410 at 17 percent where necking starts, then a fall to fracture at 25 percent. A dashed true stress curve keeps rising above the solid curve.")
    X = lambda e: 48 + 1080 * e; Y = lambda s: 232 - 0.36 * s
    axes(f, 48, 232, 332, 22, [(v / 100, str(v)) for v in (0, 5, 10, 15, 20, 25)], [(v, str(v)) for v in (100, 200, 300, 400, 500)], X, Y)
    f.poly(thin([(X(e), Y(s)) for e, s in samples("steel", npts=80)]), "c1 sw2")
    tr = [(e, steel(e) * (1 + e)) for e, _s in samples("steel", upto=0.17, npts=40) if e >= 0.015]
    tr += [(0.19, 510), (0.21, 545), (0.23, 578), (0.25, 610)]
    f.poly(thin([(X(e), Y(s)) for e, s in tr]), "c2 sw2 dash")
    for e, s in ((0.0013, 275), (0.17, 410), (0.25, 310)): f.raw(f'<circle class="fi" cx="{n(X(e))}" cy="{n(Y(s))}" r="3.5"/>')
    f.text(X(.02), Y(275) + 20, "yield, 275", "tl", "start")
    f.text(X(.17) - 7, Y(410) + 32, "tensile", "tl", "end"); f.text(X(.17) - 7, Y(410) + 48, "strength, 410", "tl", "end")
    f.line(X(.17), Y(410) - 3, X(.17), 232, "ln-m thin dash", None, False)
    f.text(X(.085), Y(120), "uniform stretch"); f.text(X(.211), Y(120), "necking")
    f.text(X(.25) + 2, Y(310) + 20, "fracture", "tl", "end")
    f.text(X(.16), Y(540), "true stress", "tl", "end")
    f.text(8, 14, "stress / MPa", "tl", "start"); f.text(190, 264, "strain / %"); return f

@fig("proof", "Finding the 0.2% proof stress: a line parallel to the elastic part starts at an extension of 0.10 mm, which is 0.2% of 50 mm, and meets the curve at 22.0 kN.")
def _():
    f = Fig(340, 262, "Load against extension for the aluminium test piece: a straight line from zero to 16.5 kilonewtons at 0.15 millimetres, then the curve bends. A dashed line parallel to the straight part starts at 0.10 millimetres and meets the curve at 0.30 millimetres and 22.0 kilonewtons.")
    X = lambda x: 48 + 350 * x; Y = lambda p: 224 - 7.6 * p
    axes(f, 48, 224, 332, 22, [(v / 10, f"{v/10:.1f}") for v in (0, 2, 4, 6, 8)], [(v, str(v)) for v in (5, 10, 15, 20, 25)], X, Y)
    pts = [(X(x), Y(p)) for p, x in DATA]
    mid = [(X(.17), Y(18.5)), (X(.188), Y(20)), (X(.215), Y(21.1)), (X(.25), Y(21.7))]
    f.raw('<path class="c1 sw2" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in [pts[0], pts[3]] + mid + [pts[5]]) + f'Q{n(X(.48))} {n(Y(22.9))} {n(X(.70))} {n(Y(23.5))}"/>')
    f.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
    for x, y in pts: f.raw(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="3"/>')
    f.line(X(.10), Y(0), X(.33), Y(25.3), "c2 dash")
    f.line(48, Y(22), X(.30), Y(22), "ln-m thin dash", None, False)
    f.text(X(.30) + 8, Y(22) + 20, "proof point", "tl", "start")
    f.text(X(.10) + 22, Y(0) - 8, "0.10 mm offset", "tl", "start")
    f.text(8, 14, "load / kN", "tl", "start"); f.text(190, 256, "extension / mm"); return f

@fig("micro", "Top: a metal is made of many grains. Bottom: an extra half-column of atoms is a dislocation. Under shear it moves one atom spacing at a time, like a ruck crossing a carpet.")
def _():
    f = Fig(330, 330, "Top: irregular grains separated by grain boundaries. Middle: rows of atoms with one extra half column above the slip plane, the dislocation. Bottom: a carpet with a ruck that is pushed along the floor.")
    f.text(165, 16, "grains", "tl tb")
    f.raw('<path class="fm s-ink sw1" d="M55 30H275V110H55Z"/><path class="ln thin" d="M55 62L92 55L112 30M92 55L118 82L96 110M118 82L165 76L172 30M165 76L196 98L188 110M196 98L232 72L222 30M232 72L275 80"/>')
    f.text(72, 46, "A", "ts"); f.text(140, 56, "B", "ts"); f.text(197, 62, "C", "ts"); f.text(254, 52, "D", "ts")
    f.text(165, 134, "a dislocation in the lattice", "tl tb")
    for y in (150, 170):
        for x in (95, 118, 141, 165, 189, 212, 235): f.raw(f'<circle class="f1 s-ink sw1" cx="{x}" cy="{y}" r="6"/>')
    for y in (196, 216):
        for x in (98, 125, 152, 178, 205, 232): f.raw(f'<circle class="f1 s-ink sw1" cx="{x}" cy="{y}" r="6"/>')
    f.line(80, 183, 250, 183, "ln-m thin dash", None, False)
    f.line(262, 160, 292, 160, "c1 sw2", "ahs", False); f.line(68, 206, 38, 206, "c1 sw2", "ahs", False)
    f.text(277, 146, "shear"); f.text(52, 230, "shear")
    f.text(165, 254, "extra half-column above the slip plane", "ts")
    f.raw('<path class="ln sw2" d="M40 300H120Q138 300 146 284Q154 268 162 284Q170 300 188 300H290"/>')
    f.line(34, 305, 296, 305, "ln-m thin", None, False)
    f.line(178, 278, 222, 278, "c1 sw2", "ahs", False); f.text(228, 282, "ruck moves", "tl", "start")
    f.text(165, 324, "the carpet analogy", "ts"); return f

def chain(f, x0, y0, x1, amp, phase, c="ln sw2", steps=6):
    d = f"M{n(x0)} {n(y0)}"
    w = (x1 - x0) / steps
    for k in range(steps):
        a = amp if (k + phase) % 2 == 0 else -amp
        d += f"Q{n(x0 + w * (k + .5))} {n(y0 + 2 * a)} {n(x0 + w * (k + 1))} {n(y0)}"
    f.raw(f'<path class="{c}" d="{d}"/>')

@fig("chains", "Cross-links decide the behaviour. No links: the chains slide when hot. Many links: they cannot. A few links on coiled chains: the material stretches and springs back.")
def _():
    f = Fig(330, 348, "Three panels of long polymer chains. Thermosoftening: separate wavy chains with no links. Thermosetting: chains joined by many short cross-links. Elastomer: coiled chains joined by a few cross-links.")
    f.text(165, 16, "thermosoftening", "tl tb")
    for i, y in enumerate((36, 58, 80)): chain(f, 45, y, 285, 9, i)
    f.text(165, 108, "no cross-links", "ts")
    f.text(165, 130, "thermosetting", "tl tb")
    for i, y in enumerate((150, 172, 194)): chain(f, 45, y, 285, 4, 0, steps=8)
    f.raw('<path class="c1 sw2" d="' + "".join(f"M{x} 154V176" for x in (60, 120, 180, 240)) + "".join(f"M{x} 168V190" for x in (90, 150, 210, 270)) + '"/>')
    f.text(165, 220, "many cross-links", "ts")
    f.text(165, 244, "elastomer", "tl tb")
    for i, y in enumerate((266, 290, 314)): chain(f, 45, y, 285, 11, i, steps=10)
    f.raw('<path class="c1 sw2" d="M93 266V290M237 290V314"/>')
    f.text(165, 342, "a few cross-links, coiled chains", "ts"); return f

@fig("fibre", "Loaded along the fibres, both parts stretch by the same amount, so the stiff fibres carry most of the load. Loaded across them, the soft matrix stretches and the composite is far less stiff.")
def _():
    f = Fig(330, 286, "Two blocks of fibre composite with fibres running left to right. Top: pulled from the left and right ends, along the fibres, equal strain. Bottom: pulled from top and bottom, across the fibres, the matrix stretches.")
    def block(y):
        f.raw(f'<rect class="f1 s-ink sw1" x="75" y="{y}" width="180" height="70"/>')
        f.raw('<path class="c1 sw3" d="' + "".join(f"M75 {y + 12 + 16 * k}H255" for k in range(4)) + '"/>')
    f.text(165, 16, "along the fibres: stiff", "tl tb"); block(28)
    f.line(72, 63, 30, 63, "c2 sw2", "ahs"); f.line(258, 63, 300, 63, "c2 sw2", "ahs"); f.text(36, 54, "F"); f.text(294, 54, "F")
    f.text(165, 120, "fibres (thick lines) in a matrix", "ts")
    f.text(165, 144, "across the fibres: much less stiff", "tl tb"); block(188)
    f.line(165, 186, 165, 158, "c2 sw2", "ahs"); f.line(165, 260, 165, 282, "c2 sw2", "ahs"); f.text(180, 168, "F"); f.text(180, 280, "F")
    return f

run()
