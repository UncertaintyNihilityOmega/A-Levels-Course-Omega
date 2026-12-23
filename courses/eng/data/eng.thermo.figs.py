# data/eng.thermo.figs.py: figures of eng.thermo, computed from the gas equations.  Run: py data/eng.thermo.figs.py all
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4figs import *

def box(f, x, y, w, h, c="fm s-ink sw1"): f.raw(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
def dbox(f, x, y, w, h): f.raw(f'<rect class="ln-m dash" fill="none" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
def arr(f, x1, y1, x2, y2, c="c1 sw2"): f.line(x1, y1, x2, y2, c, "ahs")

@fig("systems", "A closed system keeps the same mass of gas. An open system (a control volume) has mass flowing through it. The dashed lines are the boundaries.")
def _():
    f = Fig(330, 190, "Left: gas in a cylinder under a piston, with a dashed boundary round the gas only: a closed system. Right: a turbine with a dashed boundary round it, mass flowing in and out: an open system.")
    box(f, 40, 70, 80, 75, "fm2 s-ink sw1")
    f.line(40, 30, 40, 145, "ln thick"); f.line(120, 30, 120, 145, "ln thick"); f.line(40, 145, 120, 145, "ln thick")
    box(f, 42, 56, 76, 12, "fm s-ink sw1"); f.line(80, 26, 80, 56, "ln thick")
    dbox(f, 46, 73, 68, 66); f.text(80, 110, "gas"); f.text(80, 168, "closed system", "tl tb")
    f.raw('<path class="fm s-ink sw1" d="M220 82L270 58V142L220 118Z"/>')
    dbox(f, 206, 44, 78, 112)
    arr(f, 174, 100, 216, 100); arr(f, 273, 100, 318, 100)
    f.text(186, 88, "in"); f.text(304, 88, "out"); f.text(245, 36, "boundary", "tl"); f.text(245, 180, "open system", "tl tb"); return f

@fig("four", "Four ways for a gas to leave the same starting state, computed for air. The adiabatic curve is steeper than the isothermal one.")
def _():
    f = Fig(330, 236, "Pressure against volume. From one starting point at 1 litre and 200 kilopascals: a horizontal line to 2 litres (constant pressure), a vertical line down to 100 kilopascals (constant volume), a curve to 100 kilopascals at 2 litres (isothermal) and a steeper curve to 76 kilopascals at 2 litres (adiabatic).")
    X = lambda v: 46 + 112 * (v - 0.5); Y = lambda p: 200 - 0.72 * p
    axes(f, 46, 200, 320, 22, [(v, f"{v:g}") for v in (1, 1.5, 2)], [(p, str(p)) for p in (50, 100, 150, 200)], X, Y)
    iso = [(X(1 + i / 20), Y(200 / (1 + i / 20))) for i in range(21)]
    adi = [(X(1 + i / 20), Y(200 * (1 + i / 20) ** -1.4)) for i in range(21)]
    assert abs(200 * 2 ** -1.4 - 75.8) < 0.1
    f.line(X(1), Y(200), X(2), Y(200), "c1 sw2"); f.line(X(1), Y(200), X(1), Y(100), "c2 sw2 dash")
    f.poly(thin(iso), "c3 sw2"); f.poly(thin(adi), "c4 sw2")
    for p in ((X(1), Y(200)), (X(2), Y(200)), (X(1), Y(100)), (X(2), Y(100)), (X(2), Y(200 * 2 ** -1.4))):
        f.raw(f'<circle class="fi" cx="{n(p[0])}" cy="{n(p[1])}" r="3"/>')
    f.text(X(1.5), Y(200) - 8, "constant p"); f.text(X(1), Y(100) + 18, "constant V")
    f.text(X(2) + 8, Y(100) + 1, "isothermal", "tl", "start"); f.text(X(2) + 8, Y(75.8) + 8, "adiabatic", "tl", "start")
    f.text(8, 14, "p / kPa", "tl", "start"); f.text(190, 232, "V / litres"); return f

@fig("area", "The work done by a gas is the area under its path on a p–V diagram. Here the pressure falls steadily as the gas expands.")
def _():
    f = Fig(330, 232, "Pressure against volume. A straight line falls from state 1, 600 kilopascals at 1 litre, to state 2, 200 kilopascals at 3 litres. The area under the line is shaded: it is 800 joules of work.")
    X = lambda v: 50 + 70 * v; Y = lambda p: 194 - 0.26 * p
    axes(f, 50, 194, 320, 22, [(v, str(v)) for v in (1, 2, 3)], [(p, str(p)) for p in (200, 400, 600)], X, Y)
    f.raw(f'<path class="f1" d="M{n(X(1))} 194V{n(Y(600))}L{n(X(3))} {n(Y(200))}V194Z"/>')
    f.line(X(1), Y(600), X(3), Y(200), "c1 sw2")
    f.line(X(1), Y(600), X(1), 194, "ln-m thin dash", None, False); f.line(X(3), Y(200), X(3), 194, "ln-m thin dash", None, False)
    for v, p, t, dx, dy in ((1, 600, "1", 8, -6), (3, 200, "2", 9, -5)):
        f.raw(f'<circle class="fi" cx="{n(X(v))}" cy="{n(Y(p))}" r="3.5"/>'); f.text(X(v) + dx, Y(p) + dy, t, "tl tb")
    assert (600 + 200) / 2 * 2 == 800
    f.text(X(1.9), Y(130), "W = area = 800 J")
    f.text(8, 14, "p / kPa", "tl", "start"); f.text(190, 228, "V / litres"); return f

@fig("sfee", "The steady-flow energy equation balances what crosses the boundary of a control volume.")
def _():
    f = Fig(330, 204, "A control volume drawn as a dashed box. Fluid enters on the left at height z1 with enthalpy h1 and speed v1, and leaves lower on the right at height z2 with h2 and v2. Heat q goes in from above and shaft work w comes out below.")
    dbox(f, 86, 50, 158, 106)
    f.raw('<path class="fm s-ink sw1" d="M110 70H220V136H110Z"/>')
    arr(f, 18, 84, 106, 84); arr(f, 224, 124, 312, 124)
    arr(f, 165, 16, 165, 66, "c2 sw2"); arr(f, 165, 140, 165, 184, "c3 sw2")
    f.text(178, 26, "q (in)", "tl", "start"); f.text(178, 180, "w (out)", "tl", "start")
    f.text(40, 72, "in"); f.text(40, 104, "h₁, v₁, z₁"); f.text(288, 112, "out"); f.text(288, 144, "h₂, v₂, z₂")
    f.text(165, 107, "machine"); f.text(84, 172, "control volume", "tl"); return f

@fig("engine", "A heat engine takes heat from a hot store, turns part of it into work and passes the rest to a cold store. A heat pump runs the arrows backwards and needs work.")
def _():
    f = Fig(330, 226, "Two diagrams. Heat engine: heat Q H flows from a hot store into the engine, work W comes out and heat Q C flows on into a cold store. Heat pump: heat Q C flows from the cold store into the pump, work W goes in and heat Q H flows into the hot store.")
    for x0, name, up in ((10, "heat engine", False), (172, "heat pump", True)):
        cx = x0 + 56
        box(f, x0, 30, 112, 28, "f3 s-ink sw1"); box(f, x0, 176, 112, 28, "fm2 s-ink sw1")
        f.text(cx, 49, "hot, T_H".replace("T_H", "T<tspan class=\"ts\" dy=\"3\">H</tspan>")); f.text(cx, 195, "cold, T<tspan class=\"ts\" dy=\"3\">C</tspan>")
        f.raw(f'<circle class="fm s-ink sw1" cx="{cx}" cy="117" r="23"/>'); f.text(cx, 122, "HP" if up else "E")
        for a, b in (((60, 92) if not up else (92, 60)), ((142, 174) if not up else (174, 142))):
            arr(f, cx, a, cx, b)
        if up: arr(f, cx + 68, 117, cx + 27, 117, "c3 sw2")
        else: arr(f, cx + 27, 117, cx + 68, 117, "c3 sw2")
        f.text(cx - 9, 80, "Q<tspan class=\"ts\" dy=\"3\">H</tspan>", "tl", "end"); f.text(cx - 9, 162, "Q<tspan class=\"ts\" dy=\"3\">C</tspan>", "tl", "end")
        f.text(cx + 50, 107, "W"); f.text(cx, 18, name, "tl tb")
    return f

if __name__ == "__main__":
    run()
