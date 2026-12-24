# data/eng.acpower.figs.py: figures of eng.acpower. Run: py data/eng.acpower.figs.py [name] [check]
import math
from p10fig import Fig, run, n

def arrow(f, x1, y1, x2, y2, c="c1 sw2"):
    f.line(x1, y1, x2, y2, c, True)

def sub(a, b): return f'{a}<tspan class="ts" dy="3">{b}</tspan>'

def phasors():
    f = Fig(340, 440, "Three phasor diagrams with the current drawn horizontally. Series R L: V R along the current, V L upwards from its tip, the supply phasor V closes the triangle above the current. Series R C: V C points downwards, so V lies below the current. Series R L C: V L up then V C down from its tip; the supply phasor goes from the start to the final point, above the current because V L is larger than V C.")
    u = 30
    # RL: V_R = 4, V_L = 3
    ox, oy = 60, 118
    f.text(170, 16, "series R and L", "tl tb")
    f.line(ox, oy, 300, oy, "ln-m thin dash", True); f.text(314, oy + 4, "I")
    arrow(f, ox, oy - 0.01, ox + 4 * u, oy - 0.01); arrow(f, ox + 4 * u, oy, ox + 4 * u, oy - 3 * u); arrow(f, ox, oy, ox + 4 * u, oy - 3 * u, "c3 sw2")
    f.text(ox + 2 * u, oy + 16, sub("V", "R")); f.text(ox + 4 * u + 20, oy - 45, sub("V", "L")); f.text(ox + 2 * u - 14, oy - 52, "V")
    # RC: V_R = 4, V_C = 3
    oy = 184
    f.text(170, 156, "series R and C", "tl tb")
    f.line(ox, oy, 300, oy, "ln-m thin dash", True); f.text(314, oy + 4, "I")
    arrow(f, ox, oy, ox + 4 * u, oy); arrow(f, ox + 4 * u, oy, ox + 4 * u, oy + 3 * u); arrow(f, ox, oy, ox + 4 * u, oy + 3 * u, "c3 sw2")
    f.text(ox + 2 * u, oy - 7, sub("V", "R")); f.text(ox + 4 * u + 20, oy + 51, sub("V", "C")); f.text(ox + 2 * u - 16, oy + 62, "V")
    # RLC: V_R = 4, V_L = 5, V_C = 2
    oy = 424
    f.text(170, 298, "series R, L and C", "tl tb")
    f.line(ox, oy, 300, oy, "ln-m thin dash", True); f.text(314, oy + 4, "I")
    arrow(f, ox, oy, ox + 4 * u, oy); arrow(f, ox + 4 * u, oy, ox + 4 * u, oy - 3.6 * u * 5 / 5)
    top = oy - 3.6 * u
    # scale of this panel: 3.6 u stands for V_L = 5 units; V_C = 2 units; supply ends at 3 units
    k = 3.6 * u / 5
    end = oy - 3 * k
    f.line(ox + 4 * u + 7, top, ox + 4 * u + 7, end, "c2 sw2", True)
    f.line(ox + 4 * u, end, ox + 4 * u + 7, end, "ln-m thin", False, False)
    arrow(f, ox, oy, ox + 4 * u, end, "c3 sw2")
    f.text(ox + 2 * u, oy - 7, sub("V", "R")); f.text(ox + 4 * u - 20, oy - 88, sub("V", "L")); f.text(ox + 4 * u + 30, oy - 82, sub("V", "C")); f.text(ox + 2 * u - 18, oy - 46, "V")
    return f, "Phasor diagrams for series circuits. The current is the same everywhere, so it is drawn first. In each case the voltages add as arrows, tip to tail, to give the supply voltage V."

def triangles():
    f = Fig(340, 256, "Two similar right-angled triangles. Impedance triangle: base R, upright side X equal to X L minus X C, slope Z, angle phi at the left. Power triangle: base P in watts, upright side Q in var, slope S in volt amps, the same angle phi.")
    for oy, a, b, c in ((106, "R", "X", "Z"), (232, "P / W", "Q / var", "S / V A")):
        x0, x1, h = 60, 220, 80
        f.poly([(x0, oy), (x1, oy), (x1, oy - h)], "ln sw2", True)
        f.poly([(x1 - 10, oy), (x1 - 10, oy - 10), (x1, oy - 10)], "ln-m thin", False, False)
        r = 36; t = math.atan2(h, x1 - x0)
        f.raw(f'<path class="ln thin" d="M{n(x0 + r)} {n(oy)}A{r} {r} 0 0 0 {n(x0 + r * math.cos(t))} {n(oy - r * math.sin(t))}"/>')
        f.text(x0 + 49, oy - 8, "φ")
        f.text((x0 + x1) / 2, oy + 15, a); f.text(x1 + 8, oy - h / 2 + 4, b, anchor="start"); f.text((x0 + x1) / 2 - 24, oy - h / 2 - 8, c)
    f.text(12, 18, "impedance", "tl tb", "start"); f.text(12, 144, "power", "tl tb", "start")
    return f, "Multiplying every side of the impedance triangle by I² gives the power triangle: the two have the same angle φ."

def waves():
    f = Fig(340, 214, "Three sinusoidal voltages of equal size, 120 degrees apart, over one and a half cycles. v1 starts at zero and rises, v2 peaks 120 degrees after v1, and v3 another 120 degrees later. At any instant the three add to zero.")
    X = lambda th: 36 + th * 290 / 540; Y = lambda v: 108 - 74 * v
    for ph, c in ((0, "c1 sw2"), (-120, "c2 sw2 dash"), (120, "c3 sw2 dot")):
        pts = [(X(th), Y(math.sin(math.radians(th + ph)))) for th in range(0, 541, 9)]
        f.poly(pts, c, False, False)
    f.line(32, 108, 334, 108, "ax"); f.line(36, 26, 36, 190, "ax")
    f.text(X(90), 27, sub("v", "1")); f.text(X(210), 27, sub("v", "2")); f.text(X(330), 27, sub("v", "3"))
    for th in (0, 180, 360, 540):
        f.line(X(th), 190, X(th), 194, "ln-m thin", False, False); f.text(X(th), 208, f"{th}°" if th else "0", "ts", "middle" if th < 540 else "end")
    f.line(36, 190, 326, 190, "ln-m thin", False, False)
    f.text(28, 37, "V₀", "tl", "end"); f.text(28, 185, "−V₀", "tl", "end"); f.text(27, 112, "0", "ts", "end")
    return f, "The three phases, v₁ (solid), v₂ (dashed) and v₃ (dotted). Each reaches its peak one third of a cycle after the one before."

def res_line(f, x1, y1, x2, y2):
    """resistor on a slanted line"""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    f.line(x1, y1, cx - 14 * ux, cy - 14 * uy); f.line(cx + 14 * ux, cy + 14 * uy, x2, y2)
    pts = [(cx + a * 14 * ux - b * 6 * uy, cy + a * 14 * uy + b * 6 * ux) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f.poly(pts, "fp s-ink sw1", True)

def stardelta():
    f = Fig(340, 196, "Left: star connection, three resistors joined at a common neutral point N, their other ends to lines L1, L2 and L3. Each resistor has the phase voltage across it and carries the line current. Right: delta connection, three resistors joined in a triangle with the lines at its corners. Each resistor has the full line voltage across it.")
    c = (84, 106); ends = [(84, 36), (23, 141), (145, 141)]
    for e in ends:
        res_line(f, c[0], c[1], e[0], e[1]); f.term(*e)
    f.dot(*c)
    f.text(84, 24, "L1"); f.text(14, 160, "L2"); f.text(154, 160, "L3"); f.text(84, 134, "N")
    f.text(84, 188, "star (Y)", "tl tb")
    top, bl, br = (254, 36), (197, 135), (311, 135)
    for a, b in ((top, bl), (bl, br), (br, top)): res_line(f, *a, *b)
    for p in (top, bl, br): f.dot(*p)
    f.text(254, 24, "L1"); f.text(188, 154, "L2"); f.text(320, 154, "L3")
    f.text(254, 188, "delta (Δ)", "tl tb")
    return f, "The same three loads connected in star and in delta. In star each load has the phase voltage across it; in delta each has the line voltage."

def currents():
    """parallel branches: heater + capacitor; then the workshop's correction (numbers from the worked examples)"""
    f = Fig(340, 330, "Two current phasor diagrams with the voltage drawn horizontally. Top, heater and capacitor in parallel: the heater current of 5.00 amps lies along the voltage, the capacitor current of 2.89 amps points straight up from its tip, and the supply current of 5.78 amps closes the triangle, 30 degrees ahead of the voltage. Bottom, power factor correction: the workshop current of 74.5 amps lags the voltage by 45.6 degrees, the capacitor current of 36.1 amps points straight up from its tip, and the supply current of 54.9 amps lags by only 18.2 degrees.")
    ox = 50
    f.text(170, 16, "heater and capacitor", "tl tb")
    u, oy = 36, 142
    f.line(ox, oy, 304, oy, "ln-m thin dash", True); f.text(317, oy + 4, "V")
    a, b = 5.0 * u, 230 * 2 * math.pi * 50 * 40e-6 * u
    arrow(f, ox, oy, ox + a, oy); arrow(f, ox + a, oy, ox + a, oy - b); arrow(f, ox, oy, ox + a, oy - b, "c3 sw2")
    f.text(ox + a / 2, oy + 16, sub("I", "R") + '<tspan dy="-3"> = 5.00 A</tspan>' ); f.text(ox + a + 8, oy - b / 2, sub("I", "C") + '<tspan dy="-3"> = 2.89 A</tspan>', "tl", "start"); f.text(ox + a / 2 - 14, oy - b / 2 - 16, "5.78 A", "tl", "end")
    f.text(170, 184, "correcting a workshop", "tl tb")
    u, oy = 3.0, 206
    f.line(ox, oy, 304, oy, "ln-m thin dash", True); f.text(317, oy + 4, "V")
    I1 = 12000 / 230 / .7; p1 = math.acos(.7); p2 = math.acos(.95); x = 12000 / 230 * u; y1 = I1 * math.sin(p1) * u; y2 = x * math.tan(p2)
    assert abs((y1 - y2) / u - 8298 / 230) < .05
    # draw at an enlarged horizontal scale of 1 : 1 (same u both ways), so the angles are true
    u2 = 2.05 / 3.0; x, y1, y2 = x * u2 * 1.0, y1 * u2, y2 * u2
    arrow(f, ox, oy, ox + x, oy + y1); arrow(f, ox + x, oy + y1, ox + x, oy + y2, "c2 sw2"); arrow(f, ox, oy, ox + x, oy + y2, "c3 sw2")
    f.text(ox + x / 2 - 8, oy + y1 / 2 + 22, "74.5 A", "tl", "end"); f.text(ox + x + 8, oy + (y1 + y2) / 2 + 4, sub("I", "C") + '<tspan dy="-3"> = 36.1 A</tspan>', "tl", "start"); f.text(ox + x + 8, oy + y2 - 8, "54.9 A (new supply)", "tl", "start")
    return f, "Current phasors for loads in parallel, with the voltage as the reference. Top: the heater and capacitor of the first example. Bottom: a capacitor turns the workshop's lagging current of 74.5 A into a supply current of 54.9 A, as worked out under power factor correction."

run({"phasors": phasors, "triangles": triangles, "waves": waves, "stardelta": stardelta, "currents": currents})
