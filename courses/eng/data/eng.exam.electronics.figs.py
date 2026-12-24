# data/eng.exam.electronics.figs.py: figures of eng.exam.electronics. Run: py data/eng.exam.electronics.figs.py [check|all|name]
import sys, os, runpy
base = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.exam.design.figs.py"), run_name="base")
Fig, n = base["Fig"], base["n"]
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

CLK = [(k, k + 1) for k in (1, 3, 5, 7, 9)]
D = [(0.5, 2.5), (4.5, 5.6), (6.4, 8.5)]
def val(high, t): return int(any(a <= t < b for a, b in high))
Q = []
prev = 0
for t in (1, 3, 5, 7, 9):
    Q.append((t, val(D, t)))
QH = []
state, start = 0, 0
for t, v in Q:
    if v != state:
        if state: QH.append((start, t))
        state, start = v, t
if state: QH.append((start, 10))
assert QH == [(1, 3), (5, 9)], QH

@fig("timing", "A rising-edge D-type flip-flop. Q copies D only at the dashed rising edges of CLK.")
def _():
    f = Fig(340, 158, "Timing diagram with three traces. CLK has five pulses. D changes between the pulses, including one short dip. Q takes the value of D at each rising edge of CLK and holds it until the next: high after the first edge, low after the second, high after the third and fourth, low after the fifth. The dip in D between edges does not reach Q.")
    X = lambda t: 50 + 27 * t
    for t in (1, 3, 5, 7, 9): f.line(X(t), 10, X(t), 134, "ln-m thin dash", check=False)
    for name, high, top, c in (("CLK", CLK, 18, "ln sw2"), ("D", D, 62, "c2 sw2"), ("Q", QH, 106, "c1 sw2")):
        lo = top + 24; pts = [(X(0), lo)]
        for a, b in high:
            pts += [(X(a), lo), (X(a), top), (X(b), top)]
            if b < 10: pts += [(X(b), lo)]
        if pts[-1][0] < X(10): pts += [(X(10), pts[-1][1])]
        f.poly(pts, c)
        f.text(40, top + 16, name, anchor="end")
    f.text(185, 152, "time")
    f.line(204, 148, 250, 148, "ln thin", "ahs")
    return f

@fig("kmap", "A four-variable Karnaugh map with a group of four (the corners) and a group of two.")
def _():
    f = Fig(300, 262, "Karnaugh map with rows A B in the order 00, 01, 11, 10 and columns C D in the same order. Ones are in the four corner cells and in row 11, columns 00 and 01. The corners form one group of four; the two cells in row 11 form a group of two. All other cells are zero.")
    x0, y0, s = 80, 56, 44
    order = [(0,0), (0,1), (1,1), (1,0)]
    ones = {0, 2, 8, 10, 12, 13}
    for i in range(5):
        f.line(x0, y0 + i*s, x0 + 4*s, y0 + i*s, "ln thin", check=False); f.line(x0 + i*s, y0, x0 + i*s, y0 + 4*s, "ln thin", check=False)
    for r, (a, b) in enumerate(order):
        f.text(x0 - 12, y0 + r*s + 27, f"{a}{b}", anchor="end")
        for c, (cc, d) in enumerate(order):
            m = 8*a + 4*b + 2*cc + d
            f.text(x0 + c*s + 22, y0 + r*s + 27, "1" if m in ones else "0", inside=True)
    for c, (cc, d) in enumerate(order): f.text(x0 + c*s + 22, y0 - 10, f"{cc}{d}")
    f.text(x0 + 2*s, 24, "CD"); f.text(28, y0 + 2*s + 4, "AB")
    g = 4*s
    for d_ in (f"M{x0+5} {y0+40}Q{x0+44} {y0+42} {x0+40} {y0+5}", f"M{x0+g-5} {y0+40}Q{x0+g-44} {y0+42} {x0+g-40} {y0+5}",
               f"M{x0+5} {y0+g-40}Q{x0+44} {y0+g-42} {x0+40} {y0+g-5}", f"M{x0+g-5} {y0+g-40}Q{x0+g-44} {y0+g-42} {x0+g-40} {y0+g-5}"):
        f.raw(f'<path class="c1 sw3" d="{d_}"/>')
    f.raw(f'<rect class="c2 sw3" x="{x0+5}" y="{y0+2*s+6}" width="{2*s-10}" height="{s-12}" rx="12"/>')
    f.text(x0 + 2*s, y0 + 4*s + 22, "corners: one group of four")
    return f

@fig("opamp", "An inverting amplifier drawn with its supplies left off. The feedback resistor goes to the inverting input.")
def _():
    f = Fig(330, 176, "Circuit of an inverting amplifier. V in connects through a 10 kilohm resistor to the inverting input, marked minus. A 47 kilohm feedback resistor joins the output to that input. The non-inverting input, marked plus, goes to 0 volts. The output is V out.")
    f.line(18, 80, 52, 80); f.rect(52, 73, 48, 14, "f1 s-ink sw1"); f.line(100, 80, 180, 80)
    f.poly([(180, 62), (180, 142), (252, 102)], "f2 s-ink sw1", True)
    f.line(160, 122, 180, 122); f.line(160, 122, 160, 144); f.line(148, 144, 172, 144, "ln sw3")
    f.line(252, 102, 308, 102)
    f.line(132, 80, 132, 30); f.line(132, 30, 166, 30); f.rect(166, 23, 48, 14, "f1 s-ink sw1"); f.line(214, 30, 278, 30); f.line(278, 30, 278, 102)
    for x, y in ((132, 80), (278, 102)): f.circle(x, y, 3, "fi", check=False)
    for x, y in ((18, 80), (308, 102)): f.circle(x, y, 3.5, "f1 s-ink sw1", check=False)
    f.text(190, 85, "−", inside=True); f.text(190, 127, "+", inside=True)
    f.text(76, 66, "10 kΩ"); f.text(190, 16, "47 kΩ")
    f.text(8, 68, "V<tspan class=\"ts\" dy=\"3\">IN</tspan>", anchor="start"); f.text(322, 124, "V<tspan class=\"ts\" dy=\"3\">OUT</tspan>", anchor="end")
    f.text(160, 162, "0 V")
    return f

@fig("transfer", "Transfer characteristic of an inverting amplifier with gain −5 and saturation at ±12 V.")
def _():
    f = Fig(330, 230, "Graph of V out against V in for an inverting amplifier. V out stays at plus 12 volts for inputs below minus 2.4 volts, falls in a straight line through the origin, and stays at minus 12 volts for inputs above plus 2.4 volts.")
    X = lambda v: 170 + 34 * v; Y = lambda v: 112 - 6.5 * v
    assert abs(-5 * 2.4 + 12) < 1e-9
    f.line(X(-4.2), Y(0), X(4.4), Y(0), "ax", check=True); f.line(X(0), Y(-15), X(0), Y(15), "ax")
    f.poly([(X(-4), Y(12)), (X(-2.4), Y(12)), (X(2.4), Y(-12)), (X(4), Y(-12))], "c1 sw3")
    for v in (-2.4, 2.4):
        f.line(X(v), Y(0) - 4, X(v), Y(0) + 4, "ln thin", check=False)
    f.line(X(2.4), Y(0) + 6, X(2.4), Y(-12) - 4, "ln-m thin dash"); f.line(X(-2.4), Y(12) + 4, X(-2.4), Y(0) - 6, "ln-m thin dash")
    f.text(X(2.4), Y(0) - 10, "2.4", "ts"); f.text(X(-2.4), Y(0) + 18, "−2.4", "ts")
    f.line(X(0) - 4, Y(12), X(0) + 4, Y(12), "ln thin", check=False); f.line(X(0) - 4, Y(-12), X(0) + 4, Y(-12), "ln thin", check=False)
    f.text(X(0) + 8, Y(12) + 4, "12", "ts", anchor="start"); f.text(X(0) - 8, Y(-12) + 4, "−12", "ts", anchor="end")
    f.text(X(0) + 8, 16, "V<tspan class=\"ts\" dy=\"3\">OUT</tspan><tspan dy=\"-3\"> / V</tspan>", anchor="start")
    f.text(X(4.4), Y(0) - 10, "V<tspan class=\"ts\" dy=\"3\">IN</tspan><tspan dy=\"-3\"> / V</tspan>", anchor="end")
    f.text(X(-3.3), Y(12) - 8, "saturated"); f.text(X(3.3), Y(-12) + 20, "saturated")
    f.text(X(0.6), Y(4.5), "slope −5", anchor="start")
    return f

@fig("schmitt", "Transfer characteristic of an inverting Schmitt trigger. The arrows show which path is followed as the input rises and as it falls.")
def _():
    f = Fig(330, 236, "Graph of V out against V in for an inverting Schmitt trigger. As V in rises, V out stays at plus 12 volts until V in reaches plus 3 volts, then drops to minus 12 volts. As V in falls, V out stays at minus 12 volts until V in reaches minus 3 volts, then jumps to plus 12 volts. Arrows mark the direction round the loop.")
    X = lambda v: 165 + 24 * v; Y = lambda v: 116 - 6 * v
    assert abs(12 * 10 / (10 + 30) - 3) < 1e-9
    f.line(X(-6.2), Y(0), X(6.4), Y(0), "ax"); f.line(X(0), Y(-16), X(0), Y(16), "ax")
    f.line(X(-6), Y(12), X(3), Y(12), "c1 sw3"); f.line(X(-3), Y(-12), X(6), Y(-12), "c1 sw3")
    f.line(X(3), Y(12), X(3), Y(-12), "c1 sw3"); f.line(X(-3), Y(-12), X(-3), Y(12), "c1 sw3")
    f.line(X(-5), Y(12), X(-4), Y(12), "c1 sw3", "ahs"); f.line(X(5), Y(-12), X(4), Y(-12), "c1 sw3", "ahs")
    f.line(X(3), Y(7), X(3), Y(4), "c1 sw3", "ahs"); f.line(X(-3), Y(-7), X(-3), Y(-4), "c1 sw3", "ahs")
    f.text(X(3) + 8, Y(0) - 8, "+3", "ts", anchor="start"); f.text(X(-3) - 8, Y(0) + 17, "−3", "ts", anchor="end")
    f.text(X(0) + 7, Y(12) - 7, "12", "ts", anchor="start"); f.text(X(0) - 7, Y(-12) + 16, "−12", "ts", anchor="end")
    f.text(X(0) + 8, 14, "V<tspan class=\"ts\" dy=\"3\">OUT</tspan><tspan dy=\"-3\"> / V</tspan>", anchor="start")
    f.text(X(6.4), Y(0) + 20, "V<tspan class=\"ts\" dy=\"3\">IN</tspan><tspan dy=\"-3\"> / V</tspan>", anchor="end")
    f.text(X(-4.5), Y(12) - 10, "rising"); f.text(X(4.5), Y(-12) + 22, "falling")
    return f

if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "check"
    for k, (fn, cap) in FIGS.items():
        f = fn()
        if a == "check": f.check(k)
        elif a == k or a == "all": print(f.svg(cap))
