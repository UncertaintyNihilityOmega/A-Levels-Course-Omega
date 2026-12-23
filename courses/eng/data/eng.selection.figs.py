# data/eng.selection.figs.py: figures of eng.selection.  Run: py data/eng.selection.figs.py all
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4figs import *

# typical values from COURSE.md: density kg/m3, E GPa
MAT = {"steel": (7850, 210), "aluminium": (2700, 70), "titanium": (4430, 114), "copper": (8930, 120), "cast iron": (7200, 110),
       "CFRP": (1550, 110), "GFRP": (1850, 20), "wood": (650, 12), "concrete": (2400, 30), "glass": (2460, 70),
       "alumina": (3800, 350), "nylon": (1130, 2.9), "HDPE": (950, 0.8)}

@fig("loads", "The three standard cases. In each, the span or length is fixed by the design and one dimension of the section is free.")
def _():
    f = Fig(330, 312, "Three loaded parts. A tie: a rod of fixed length pulled at both ends, its area free. A beam: a square bar on two supports with a load at mid-span, its side b free. A panel: a wide flat plate of fixed width on two supports, its thickness t free.")
    f.text(165, 16, "tie: area A free", "tl tb")
    f.raw('<rect class="fm s-ink sw1" x="80" y="32" width="170" height="14"/>')
    f.line(76, 39, 34, 39, "c1 sw2", "ahs"); f.line(254, 39, 296, 39, "c1 sw2", "ahs"); f.text(40, 30, "F"); f.text(290, 30, "F")
    f.line(80, 62, 250, 62, "ln-m thin"); f.line(80, 57, 80, 67, "ln-m thin"); f.line(250, 57, 250, 67, "ln-m thin"); f.text(165, 77, "L fixed")
    f.text(165, 104, "beam: square side b free", "tl tb")
    f.raw('<rect class="fm s-ink sw1" x="60" y="146" width="190" height="14"/>')
    for x in (66, 244): f.raw(f'<path class="f2 s-ink sw1" d="M{x} 160l-8 13h16Z"/>')
    f.line(155, 116, 155, 143, "c1 sw2", "ahs"); f.text(170, 128, "F", "tl", "start")
    f.raw('<rect class="fm s-ink sw1" x="274" y="139" width="28" height="28"/>'); f.text(288, 182, "b"); f.text(311, 157, "b")
    f.text(155, 193, "span L fixed", "ts")
    f.text(165, 218, "panel: thickness t free", "tl tb")
    f.raw('<path class="fm s-ink sw1" d="M60 258L90 236H280L250 258Z"/><path class="fm2 s-ink sw1" d="M60 258H250V265H60ZM250 258L280 236V243L250 265Z"/>')
    for x in (68, 240): f.raw(f'<path class="f2 s-ink sw1" d="M{x} 265l-8 13h16Z"/>')
    f.line(170, 224, 170, 245, "c1 sw2", "ahs", False); f.text(185, 232, "F", "tl", "start")
    f.text(155, 296, "span L fixed", "ts"); f.text(305, 258, "width w", "ts", "middle"); f.text(46, 266, "t"); f.line(56, 258, 56, 265, "ln-m thin", None, False)
    return f

X0, X1, Y0, Y1 = 300, 20000, 0.5, 500
def X(r): return 48 + 282 * (math.log10(r) - math.log10(X0)) / (math.log10(X1) - math.log10(X0))
def Y(e): return 270 - 248 * (math.log10(e) - math.log10(Y0)) / (math.log10(Y1) - math.log10(Y0))

@fig("chart", "Young modulus against density on log scales, typical values. The three dashed lines pass through aluminium with slopes 1, 2 and 3 (in factors of ten), numbered at the top.")
def _():
    f = Fig(340, 306, "Log-log chart of Young modulus against density. Alumina, steel, titanium, copper and cast iron sit high and to the right; CFRP and wood sit to the left; nylon and polyethylene low down. Dashed lines of slope 1, 2 and 3, numbered at the top, through aluminium: steel lies on the slope 1 line, and below the slope 2 and slope 3 lines.")
    axes(f, 48, 270, 332, 22, [(v, t) for v, t in ((300, "300"), (1000, "1000"), (3000, "3000"), (10000, "10 000"))], [(v, str(v)) for v in (1, 10, 100)], X, Y)
    for k, name in ((1, "slope 1"), (2, "slope 2"), (3, "slope 3")):
        e = lambda r, k=k: 70 * (r / 2700) ** k
        lo = max(X0, 2700 * (Y0 / 70) ** (1 / k)); hi = min(X1, 2700 * (Y1 / 70) ** (1 / k))
        f.line(X(lo), Y(e(lo)), X(hi), Y(e(hi)), "ln-m thin dash")
    lab = {"steel": (6, 17, "start"), "titanium": (6, 17, "start"), "CFRP": (-7, 4, "end"), "wood": (-4, 19, "end"), "GFRP": (8, 18, "start"),
           "nylon": (7, 4, "start"), "HDPE": (7, 4, "start"), "alumina": (-7, 2, "end"), "concrete": (10, 14, "start"), "aluminium": (8, 17, "start")}
    for name, (dx, dy, a) in lab.items():
        r, e = MAT[name]
        f.raw(f'<circle class="fi" cx="{n(X(r))}" cy="{n(Y(e))}" r="3.5"/>')
        f.text(X(r) + dx, Y(e) + dy, name, "tl", a)
    for k in (1, 2, 3): f.text(min(326, X(2700 * (500 / 70) ** (1 / k))), 16, str(k), "tl")
    f.text(8, 14, "E / GPa (log scale)", "tl", "start"); f.text(190, 302, "density / kg m⁻³ (log scale)"); return f

S0, S1 = 5, 2000
def YS(v): return 270 - 248 * (math.log10(v) - math.log10(S0)) / (math.log10(S1) - math.log10(S0))
STRENGTH = {"steel": (7850, 275), "aluminium": (2700, 260), "titanium": (4430, 880), "CFRP": (1550, 600), "GFRP": (1850, 180), "wood": (650, 40), "nylon": (1130, 60)}

@fig("strength", "Failure stress against density on log scales, for materials in the table. The dashed line is the square-beam strength index equal to 15, of slope 1.5. Materials above it make a lighter strong beam than aluminium 6082-T6, which sits on it.")
def _():
    f = Fig(340, 306, "Log-log chart of failure stress against density. Titanium, CFRP, GFRP and wood lie above a dashed line of slope 1.5. Aluminium lies on the line, nylon just below it and steel far below it.")
    axes(f, 48, 270, 332, 22, [(v, t) for v, t in ((300, "300"), (1000, "1000"), (3000, "3000"), (10000, "10 000"))], [(v, str(v)) for v in (10, 100, 1000)], X, YS)
    line = lambda r: (15 * r / 1000) ** 1.5
    lo, hi = max(X0, 1000 * S0 ** (2 / 3) / 15), 1000 * S1 ** (2 / 3) / 15
    assert line(lo) >= S0 and abs(line(hi) - S1) < 1e-6
    f.line(X(lo), YS(line(lo)), X(hi), YS(S1), "ln-m thin dash")
    lab = {"steel": (6, 17, "start"), "titanium": (-7, -2, "end"), "CFRP": (-7, 4, "end"), "wood": (-7, -2, "end"), "GFRP": (-7, 2, "end"),
           "nylon": (7, 14, "start"), "aluminium": (8, 12, "start")}
    for name, (dx, dy, a) in lab.items():
        r, v = STRENGTH[name]
        f.raw(f'<circle class="fi" cx="{n(X(r))}" cy="{n(YS(v))}" r="3.5"/>')
        f.text(X(r) + dx, YS(v) + dy, name, "tl", a)
    f.text(X(hi) - 28, 32, "slope 1.5", "tl", "end")
    f.text(8, 14, "failure stress / MPa (log scale)", "tl", "start"); f.text(190, 302, "density / kg m⁻³ (log scale)"); return f

BARS = [("cast iron", 7200, 110), ("nylon", 1130, 2.9), ("steel", 7850, 210), ("titanium", 4430, 114), ("GFRP", 1850, 20),
        ("aluminium", 2700, 70), ("wood", 650, 12), ("CFRP", 1550, 110)]

@fig("bars", "Mass of a square beam needed for the same bending stiffness, compared with steel. Shorter is better.")
def _():
    f = Fig(330, 250, "Bar chart of beam mass for equal bending stiffness, steel equal to 1.00: cast iron 1.27, nylon 1.22, titanium 0.77, GFRP 0.76, aluminium 0.60, wood 0.35, CFRP 0.27.")
    for i, (name, r, e) in enumerate(BARS):
        m = (r / 7850) * math.sqrt(210 / e); y = 14 + 28 * i
        f.text(82, y + 12, name, "tl", "end")
        f.raw(f'<rect class="{"fa" if name == "steel" else "f1"} s-ink sw1" x="90" y="{y}" width="{n(150 * m)}" height="16"/>')
        f.text(96 + 150 * m, y + 12, f"{m:.2f}", "tl", "start")
    f.line(90, 8, 90, 236, "ax"); return f

run()
