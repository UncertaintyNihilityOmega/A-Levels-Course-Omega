# data/eng.cycles.figs.py: figures of eng.cycles.  Run: py data/eng.cycles.figs.py all
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4figs import *

def box(f, x, y, w, h, t, c="fm s-ink sw1"):
    f.raw(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
    if t: f.text(x + w / 2, y + h / 2 + 4, t)
def path(f, pts, c="c1 sw2", arrow=True):
    d = "M" + "L".join(f"{n(x)} {n(y)}" for x, y in pts)
    f.raw(f'<path class="{c}" d="{d}"' + (' marker-end="url(#ahs)"' if arrow else "") + '/>')
    f.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
def num(f, x, y, t): f.raw(f'<circle class="fp s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="9"/>'); f.text(x, y + 4, t)

@fig("otto", "The air-standard Otto cycle to scale, for a compression ratio of 6 and 800 kJ per kg of heat added. The shaded loop is the net work of one cycle.")
def _():
    f = Fig(340, 282, "Pressure against volume for the Otto cycle. From point 1 at large volume and low pressure, a curve rises to point 2 at small volume (compression), a vertical line rises to point 3 (heat added), a curve falls to point 4 at large volume (expansion) and a vertical line drops back to point 1 (heat rejected). The enclosed loop is shaded.")
    R, cv, g = 287, 718, 1.4; r, q, T1, p1 = 6, 800e3, 300, 101e3
    v1 = R * T1 / p1; v2 = v1 / r; T2 = T1 * r ** (g - 1); T3 = T2 + q / cv
    p2 = p1 * r ** g; p3 = p2 * T3 / T2; T4 = T3 / r ** (g - 1); p4 = p1 * T4 / T1
    X = lambda v: 52 + 300 * v; Y = lambda p: 240 - 0.056 * p / 1000
    comp = [(v, p1 * (v1 / v) ** g) for v in [v2 + (v1 - v2) * (i / 40) ** 1.5 for i in range(41)]]
    exp = [(v, p3 * (v2 / v) ** g) for v in [v2 + (v1 - v2) * (i / 40) ** 1.5 for i in range(41)]]
    axes(f, 52, 240, 332, 22, [(v, f"{v:g}") for v in (0.2, 0.4, 0.6, 0.8)], [(p * 1000, str(p)) for p in (1000, 2000, 3000)], X, Y)
    P = lambda v, p: (X(v), Y(p))
    loop = [P(*a) for a in exp] + [P(*a) for a in comp[::-1]]
    f.raw('<path class="f1" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in thin(loop)) + 'Z"/>')
    f.poly(thin([P(*a) for a in comp]), "c1 sw2"); f.poly(thin([P(*a) for a in exp]), "c1 sw2")
    f.line(*P(v2, p2), *P(v2, p3), "c1 sw2"); f.line(*P(v1, p4), *P(v1, p1), "c1 sw2")
    for (v, p, t, dx, dy) in ((v1, p1, "1", 12, -2), (v2, p2, "2", -10, 4), (v2, p3, "3", -10, 4), (v1, p4, "4", 12, -8)):
        f.raw(f'<circle class="fi" cx="{n(X(v))}" cy="{n(Y(p))}" r="3"/>'); f.text(X(v) + dx, Y(p) + dy, t, "tl tb")
    f.text(8, 14, "p / kPa", "tl", "start"); f.text(190, 276, "volume of 1 kg / m³")
    f.text(X(0.36), Y(2500e3), "3 to 4: expansion", "tl", "start"); f.text(X(0.36), Y(2150e3), "1 to 2: compression", "tl", "start")
    print(f"# otto fig p2={p2/1000:.0f} p3={p3/1000:.0f} p4={p4/1000:.0f} T3={T3:.0f}", file=sys.stderr)
    return f

@fig("sankey", "Where the energy of the fuel goes in a petrol engine, per 100 units (typical sample figures). Only the brake power reaches the output shaft.")
def _():
    f = Fig(340, 250, "An energy flow diagram. 100 units of fuel energy enter. 33 units leave in the exhaust gases and 30 to the cooling system. Of the 37 units of indicated work, 7 are lost to friction and 30 leave as brake work at the shaft.")
    k = 1.2; x0, y0 = 14, 66
    ex, co, fr, br = 33, 30, 7, 30
    assert ex + co + fr + br == 100
    yb = y0 + 100 * k
    # exhaust peels upwards, coolant downwards, friction downwards, brake straight on
    f.raw(f'<path class="f3 s-ink sw1" d="M{x0} {y0}H100C150 {y0} 150 {y0-22} 186 {y0-22}V{n(y0-22+ex*k)}C160 {n(y0-22+ex*k)} 150 {n(y0+ex*k)} 100 {n(y0+ex*k)}H{x0}Z"/>')
    y1 = y0 + ex * k; y2 = y1 + (fr + br) * k
    f.raw(f'<path class="fm2 s-ink sw1" d="M{x0} {n(y2)}H100C150 {n(y2)} 150 {n(y2+18)} 186 {n(y2+18)}V{n(y2+18+co*k)}C160 {n(y2+18+co*k)} 150 {n(yb)} 100 {n(yb)}H{x0}Z"/>')
    f.raw(f'<path class="fm s-ink sw1" d="M{x0} {n(y1)}H236V{n(y1-7)}L262 {n(y1+br*k/2)}L236 {n(y1+br*k+7)}V{n(y1+br*k)}H{x0}Z"/>')
    y3 = y1 + br * k
    f.raw(f'<path class="fm2 s-ink sw1" d="M{x0} {n(y3)}H150C172 {n(y3)} 178 {n(y3+10)} 196 {n(y3+10)}V{n(y3+10+fr*k)}C178 {n(y3+10+fr*k)} 172 {n(y2)} 150 {n(y2)}H{x0}Z"/>')
    f.text(x0 + 4, y0 - 10, "fuel 100", "tl", "start"); f.text(194, y0 - 1, "exhaust 33", "tl", "start")
    f.text(268, y1 + br * k / 2 + 4, "brake 30", "tl", "start"); f.text(204, y3 + 20, "friction 7", "tl", "start")
    f.text(194, y2 + 18 + co * k / 2 + 8, "cooling 30", "tl", "start"); return f

@fig("brayton", "A simple gas turbine. The turbine drives the compressor along a shaft; what is left over is the useful work.")
def _():
    f = Fig(340, 200, "A gas turbine. Air at state 1 enters a compressor and leaves at state 2. It passes through a combustion chamber where heat is added, reaching state 3, then expands through a turbine to state 4. A shaft joins the turbine to the compressor, and net work leaves to the right.")
    f.raw('<path class="fm s-ink sw1" d="M70 96L122 116V152L70 172Z"/><path class="fm s-ink sw1" d="M214 116L266 96V172L214 152Z"/>')
    box(f, 120, 30, 96, 32, "combustion", "f3 s-ink sw1")
    f.line(122, 134, 214, 134, "ln thick"); f.line(266, 134, 312, 134, "c3 sw2", "ahs", False)
    path(f, [(20, 108), (68, 108)]); path(f, [(100, 106), (100, 46), (118, 46)]); path(f, [(218, 46), (236, 46), (236, 102)]); path(f, [(266, 164), (312, 164)])
    path(f, [(168, 4), (168, 28)], "c2 sw2")
    num(f, 34, 90, "1"); num(f, 84, 72, "2"); num(f, 254, 72, "3"); num(f, 290, 182, "4")
    f.text(96, 188, "compressor"); f.text(224, 188, "turbine"); f.text(180, 18, "heat in", "tl", "start")
    f.text(314, 124, "net W", "tl", "end"); f.text(168, 152, "shaft"); return f

@fig("rankine", "The steam plant loop. Water is pumped into the boiler, the steam drives a turbine, and the condenser turns it back into water.")
def _():
    f = Fig(340, 236, "A steam power plant drawn as a loop. State 1, water leaving the condenser, enters a pump and leaves at state 2. The boiler heats it to steam at state 3. The steam expands through a turbine to state 4 and returns to the condenser, which rejects heat.")
    box(f, 118, 30, 104, 34, "boiler", "f3 s-ink sw1"); box(f, 118, 176, 104, 34, "condenser", "fm2 s-ink sw1")
    f.raw('<path class="fm s-ink sw1" d="M254 102L304 84V156L254 138Z"/><circle class="fm s-ink sw1" cx="62" cy="120" r="21"/>'); f.text(62, 124, "pump")
    path(f, [(116, 193), (62, 193), (62, 143)]); path(f, [(62, 99), (62, 47), (116, 47)])
    path(f, [(224, 47), (278, 47), (278, 90)]); path(f, [(278, 150), (278, 193), (224, 193)])
    path(f, [(170, 4), (170, 28)], "c2 sw2"); path(f, [(170, 212), (170, 232)], "c2 sw2")
    f.line(306, 120, 334, 120, "c3 sw2", "ahs", False)
    num(f, 94, 176, "1"); num(f, 94, 66, "2"); num(f, 248, 66, "3"); num(f, 248, 176, "4")
    f.text(182, 18, "heat in", "tl", "start"); f.text(182, 228, "heat out", "tl", "start")
    f.text(318, 110, "W"); f.text(248, 124, "turbine", "tl", "end"); return f

@fig("heatpump", "The vapour-compression loop of a heat pump or refrigerator. Its four parts are an evaporator, a compressor, a condenser and an expansion valve.")
def _():
    f = Fig(340, 236, "A loop with four parts. In the evaporator a cold refrigerant takes in heat and boils. The compressor, driven by work W, raises its pressure and temperature. In the condenser it gives out heat and turns to liquid. The expansion valve drops its pressure and it turns cold again.")
    box(f, 112, 30, 116, 34, "condenser", "f3 s-ink sw1"); box(f, 112, 176, 116, 34, "evaporator", "fm2 s-ink sw1")
    f.raw('<circle class="fm s-ink sw1" cx="278" cy="120" r="21"/><path class="fm s-ink sw1" d="M50 106H74L50 134H74Z"/>')
    path(f, [(230, 193), (278, 193), (278, 143)]); path(f, [(278, 99), (278, 47), (230, 47)])
    path(f, [(110, 47), (62, 47), (62, 104)]); path(f, [(62, 136), (62, 193), (110, 193)])
    path(f, [(170, 28), (170, 6)], "c2 sw2"); path(f, [(170, 234), (170, 212)], "c2 sw2")
    f.line(334, 120, 302, 120, "c3 sw2", "ahs", False)
    num(f, 250, 176, "1"); num(f, 250, 66, "2"); num(f, 90, 66, "3"); num(f, 90, 176, "4")
    f.text(182, 18, "heat out", "tl", "start"); f.text(182, 230, "heat in", "tl", "start"); f.text(318, 108, "W")
    f.text(254, 124, "compressor", "tl", "end"); f.text(80, 124, "valve", "tl", "start"); return f

if __name__ == "__main__":
    run()
