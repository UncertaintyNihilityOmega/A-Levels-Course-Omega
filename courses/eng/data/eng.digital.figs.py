# data/eng.digital.figs.py: figures of eng.digital. Run: py data/eng.digital.figs.py [name] ["check"]
import sys, os
from math import exp, log, pi, cos, sin, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub

def nand(f, x, y, h=28):
    """NAND gate, left edge at x, centred on y; inputs at x (y +- h/4), output at x + h/2 + h/2 + 7"""
    r = h / 2
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(x)} {n(y - r)}h{n(r)}a{n(r)} {n(r)} 0 0 1 0 {n(h)}h{n(-r)}Z"/>')
    f.raw(f'<circle class="fp s-ink sw1" cx="{n(x + h + 3.5)}" cy="{n(y)}" r="3.5"/>')
    f.segs += [(x, y - r, x + r, y - r), (x, y + r, x + r, y + r), (x, y - r, x, y + r), (x + r, y - r, x + h, y), (x + h, y, x + r, y + r)]
    return x + h + 7

def steps(pts, X, Y):
    """pts: list of (t, level) where level holds from t onwards; the last entry only closes the trace"""
    out = [(X(pts[0][0]), Y(pts[0][1]))]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        out += [(X(t1), Y(v0)), (X(t1), Y(v1))]
    return out

def dim(f, x0, x1, y, label):
    f.line(x0, y, x1, y, "ln thin", check=False); f.line(x0, y - 4, x0, y + 4, "ln thin", check=False); f.line(x1, y - 4, x1, y + 4, "ln thin", check=False)
    f.text((x0 + x1) / 2, y + 16, label, "ts")

@fig("warning", "The seat-belt warning built from NAND gates only. A gate with its inputs joined is an inverter.")
def _():
    f = Fig(330, 190, "NAND gate circuit. Input B passes through a NAND wired as an inverter and, with input I, feeds a two-input NAND. Input P passes through another inverter and, with inputs I and S, feeds a three-input NAND. The two NAND outputs feed a final NAND whose output is W.")
    for y, lab in ((22, "I"), (60, "B"), (112, "S"), (164, "P")):
        f.term(20, y); f.text(10, y + 4, lab)
    # inverters for B and P
    e = nand(f, 62, 60); f.wire((23, 60), (44, 60), (44, 53), (62, 53)); f.wire((44, 60), (44, 67), (62, 67)); f.dot(44, 60)
    e2 = nand(f, 62, 164); f.wire((23, 164), (44, 164), (44, 157), (62, 157)); f.wire((44, 164), (44, 171), (62, 171)); f.dot(44, 164)
    # NAND(I, not B)
    g1 = nand(f, 176, 48); f.wire((23, 22), (140, 22), (140, 41), (176, 41)); f.wire((e, 60), (160, 60), (160, 55), (176, 55))
    # NAND(I, S, not P)
    g2 = nand(f, 176, 126, 40); f.wire((140, 41), (140, 112), (176, 112)); f.dot(140, 41); f.wire((23, 112), (120, 112), (120, 126), (176, 126)); f.wire((e2, 164), (150, 164), (150, 140), (176, 140))
    g3 = nand(f, 262, 87)
    f.wire((g1, 48), (240, 48), (240, 80), (262, 80)); f.wire((g2, 126), (240, 126), (240, 94), (262, 94))
    f.wire((g3, 87), (314, 87)); f.term(317, 87); f.text(317, 76, "W")
    return f

@fig("bounce", "A switch bounces (top). The capacitor smooths the voltage (middle) and the Schmitt inverter turns it into one clean pulse (bottom).")
def _():
    f = Fig(340, 300, "Three traces over 25 milliseconds. Top: the switch voltage jumps between 5 and 0 volts several times as the switch is pressed at 2 milliseconds and again as it is released at 12 milliseconds. Middle: with the capacitor, the voltage drops to 0 when the switch is pressed, rises only slightly during the bounces, and after release climbs slowly, crossing the upper threshold of 2.7 volts at about 21 milliseconds. Bottom: the output of the Schmitt inverter is a single clean pulse from 2 to 21 milliseconds.")
    X = lambda t: 36 + t * 11.6
    sw = [(0, 5), (2, 0), (2.4, 5), (2.9, 0), (3.3, 5), (4, 0), (12, 5), (12.3, 0), (12.8, 5), (13.1, 0), (13.4, 5), (25, 5)]
    for y0, ly, lab in ((62, 14, "switch alone"), (166, 102, "with capacitor"), (262, 214, "Schmitt output")):
        f.line(32, y0, 330, y0, "ax", check=False); f.text(36, ly, lab, "tl", "start")
    f.poly(steps(sw, X, lambda v: 62 - v * 7), "c1 sw2")
    # capacitor voltage: discharges at once on contact, charges through R (tau = 10 ms) while open
    Y = lambda v: 166 - v * 11; pts = [(X(0), Y(5))]; v = 5.0; tau = 10.0
    for (t0, s), (t1, _) in zip(sw, sw[1:]):
        if s == 0: v = 0.0; pts += [(X(t0), Y(0)), (X(t1), Y(0))]
        else:
            v0 = v
            for i in range(1, 9):
                t = t0 + (t1 - t0) * i / 8; v = 5 - (5 - v0) * exp(-(t - t0) / tau); pts.append((X(t), Y(v)))
    f.poly(pts, "c1 sw2")
    for val, lab in ((2.7, "2.7 V"), (1.8, "1.8 V")):
        f.line(36, Y(val), 330, Y(val), "ln-m thin dash", check=False); f.text(4, Y(val) + (1 if val > 2 else 7), lab, "ts", "start")
    up = 13.4 + tau * log(5 / 2.3)
    f.poly(steps([(0, 0), (2, 5), (up, 0), (25, 0)], X, lambda v: 262 - v * 7), "c2 sw2")
    for t in (0, 5, 10, 15, 20, 25): f.text(X(t), 280, str(t), "ts")
    f.text(170, 296, "time / ms", "ts")
    return f

def chip(f, x, y, w, h):
    f.box(x, y, w, h)
    f.raw(f'<text class="tl tb" x="{n(x + w / 2)}" y="{n(y + h / 2 + 5)}" text-anchor="middle">555</text>')

def pin(f, x, y, lab, side):
    d = {"l": (7, 4, "start"), "r": (-7, 4, "end"), "t": (0, 14, "middle"), "b": (0, -6, "middle")}[side]
    f.raw(f'<text class="ts" x="{n(x + d[0])}" y="{n(y + d[1])}" text-anchor="{d[2]}">{lab}</text>')

def timer_frame(f):
    f.wire((20, 24), (270, 24)); f.text(24, 14, "+" + sub("V", "S"), "tl", "start")
    f.wire((20, 252), (270, 252)); f.text(24, 268, "0 V", "tl", "start")
    chip(f, 150, 66, 90, 140)
    f.wire((175, 24), (175, 66)); f.wire((215, 24), (215, 66)); pin(f, 175, 66, "8", "t"); pin(f, 215, 66, "4", "t"); f.dot(175, 24); f.dot(215, 24)
    f.wire((195, 206), (195, 252)); pin(f, 195, 206, "1", "b"); f.dot(195, 252)
    f.wire((240, 136), (286, 136)); pin(f, 240, 136, "3", "r"); f.term(289, 136); f.text(292, 124, "out")

@fig("monostable", "The 555 as a monostable: one pulse of length T = 1.1RC each time the trigger pin is pulled low.")
def _():
    f = Fig(312, 278, "555 monostable circuit. A resistor R runs from the positive supply to pins 7 and 6, which are joined, and a capacitor C runs from pin 6 to 0 volts. Pin 2, the trigger, is held high by a 10 kilohm pull-up resistor and pulled to 0 volts by a push switch. Pins 8 and 4 go to the supply, pin 1 to 0 volts and pin 3 is the output.")
    timer_frame(f)
    f.wire((110, 24), (110, 44)); f.res(110, 60, True); f.dot(110, 24); f.text(96, 64, "R", "tl", "end")
    f.wire((110, 76), (110, 136)); f.wire((110, 92), (150, 92)); pin(f, 150, 92, "7", "l"); f.wire((110, 120), (150, 120)); pin(f, 150, 120, "6", "l"); f.dot(110, 92); f.dot(110, 120)
    f.wire((110, 136), (110, 217)); f.cap(110, 220); f.wire((110, 223), (110, 252)); f.dot(110, 252); f.text(92, 224, "C", "tl", "end")
    f.wire((150, 176), (60, 176)); pin(f, 150, 176, "2", "l")
    f.wire((60, 24), (60, 100)); f.res(60, 116, True); f.wire((60, 132), (60, 196)); f.dot(60, 176); f.dot(60, 24); f.text(46, 120, "10 kΩ", "ts", "end")
    f.wire((60, 222), (60, 252)); f.term(60, 199); f.term(60, 219); f.line(48, 194, 48, 224, "ln thick"); f.line(34, 209, 48, 209, "ln"); f.dot(60, 252)
    f.text(44, 190, "press", "ts", "end")
    return f

@fig("astable", "The 555 as an astable: it switches on its own. The capacitor charges through R1 and R2, and discharges through R2 only.")
def _():
    f = Fig(312, 278, "555 astable circuit. Resistor R 1 runs from the positive supply to pin 7, resistor R 2 from pin 7 to pins 6 and 2, which are joined, and capacitor C from there to 0 volts. Pins 8 and 4 go to the supply, pin 1 to 0 volts and pin 3 is the output.")
    timer_frame(f)
    f.wire((100, 24), (100, 40)); f.res(100, 56, True); f.dot(100, 24); f.text(86, 60, sub("R", "1"), "tl", "end")
    f.wire((100, 72), (100, 108)); f.wire((100, 92), (150, 92)); pin(f, 150, 92, "7", "l"); f.dot(100, 92)
    f.res(100, 124, True); f.text(86, 128, sub("R", "2"), "tl", "end")
    f.wire((100, 140), (100, 217)); f.wire((100, 150), (150, 150)); pin(f, 150, 150, "6", "l"); f.wire((100, 176), (150, 176)); pin(f, 150, 176, "2", "l"); f.dot(100, 150); f.dot(100, 176)
    f.cap(100, 220); f.wire((100, 223), (100, 252)); f.dot(100, 252); f.text(82, 224, "C", "tl", "end")
    return f

@fig("waves555", "Voltages in the astable with R1 = R2. The capacitor swings between a third and two thirds of the supply; the output is high while it charges.")
def _():
    f = Fig(340, 214, "Two traces against time. The capacitor voltage rises along a curve from one third to two thirds of the supply and falls back along a second curve, repeating. The output is high during each rise, lasting t H, and low during each fall, lasting t L, which is half as long.")
    tH, tL = 0.693 * 2, 0.693 * 1; T = tH + tL
    X = lambda t: 46 + t * 130 / T * 1.0 * 1.08; Y = lambda v: 110 - v * 84
    for v, lab in ((2 / 3, "⅔ "), (1 / 3, "⅓ "), (1.0, "")):
        f.line(46, Y(v), 330, Y(v), "ln-m thin dash", check=False); f.text(40, Y(v) + 4, lab + sub("V", "S"), "ts", "end")
    f.line(46, Y(0), 330, Y(0), "ax", check=False)
    pts = []
    for k in range(2):
        t0 = k * T
        pts += [(X(t0 + tH * i / 24), Y(1 - (2 / 3) * exp(-tH * i / 24 / 2))) for i in range(25)]
        pts += [(X(t0 + tH + tL * i / 12), Y((2 / 3) * exp(-tL * i / 12 / 1))) for i in range(13)]
    f.poly(pts, "c1 sw2")
    f.poly(steps([(0, 1), (tH, 0), (T, 1), (T + tH, 0), (2 * T, 0)], X, lambda v: 166 - v * 30), "c2 sw2")
    f.line(46, 166, 330, 166, "ax", check=False); f.text(40, 140, "output", "ts", "end")
    dim(f, X(0), X(tH), 180, sub("t", "H")); dim(f, X(tH), X(T), 180, sub("t", "L"))
    f.text(328, 12, "capacitor voltage", "ts", "end")
    return f

@fig("srlatch", "An SR latch from two NAND gates. Each output feeds an input of the other gate, so the pair remembers which input was last pulled low.")
def _():
    f = Fig(300, 172, "Two NAND gates. The top gate has input S bar and, as its second input, the output of the bottom gate. The bottom gate has input R bar and the output of the top gate. The top output is Q and the bottom output is Q bar.")
    nand(f, 120, 44, 32); nand(f, 120, 128, 32)
    f.term(40, 36); f.text(30, 40, '<tspan text-decoration="overline">S</tspan>'); f.wire((43, 36), (120, 36))
    f.term(40, 136); f.text(30, 140, '<tspan text-decoration="overline">R</tspan>'); f.wire((43, 136), (120, 136))
    f.wire((159, 44), (250, 44)); f.term(253, 44); f.text(268, 48, "Q"); f.wire((159, 128), (250, 128)); f.term(253, 128); f.text(268, 132, '<tspan text-decoration="overline">Q</tspan>')
    f.wire((206, 44), (206, 68), (100, 104), (100, 120), (120, 120)); f.dot(206, 44)
    f.wire((188, 128), (188, 104), (84, 68), (84, 52), (120, 52)); f.dot(188, 128)
    return f

@fig("dtiming", "A D-type flip-flop copies D to Q only at each rising edge of the clock (dashed lines). Changes of D between edges are ignored.")
def _():
    f = Fig(340, 190, "Timing diagram. The clock is a square wave with rising edges at 1, 3, 5 and 7 time units. D changes at 0.4, 2.3, 3.6, 4.4 and 6.2. Q takes the value of D only at the rising edges: it goes high at 1, low at 3, stays low at 5 and goes high at 7.")
    X = lambda t: 46 + t * 35
    clk = [(0, 0), (1, 1), (2, 0), (3, 1), (4, 0), (5, 1), (6, 0), (7, 1), (8, 0)]
    d = [(0, 0), (0.4, 1), (2.3, 0), (3.6, 1), (4.4, 0), (6.2, 1), (8, 1)]
    q = [(0, 0)];
    dval = lambda t: [v for tt, v in d if tt <= t][-1]
    for e in (1, 3, 5, 7): q.append((e, dval(e)))
    q.append((8, q[-1][1]))
    assert [v for _, v in q[1:-1]] == [1, 0, 0, 1]
    for y0, lab, data, c in ((46, "clock", clk, "c2 sw2"), (104, "D", d, "c1 sw2"), (162, "Q", q, "c1 sw2")):
        f.text(36, y0 - 7, lab, "tl", "end"); f.poly(steps(data, X, lambda v, y0=y0: y0 - v * 28), c)
    for e in (1, 3, 5, 7): f.line(X(e), 8, X(e), 172, "ln-m thin dash", check=False)
    f.text(326, 186, "time", "ts", "end")
    return f

@fig("ripple", "A 3-bit ripple up counter: D-types wired to toggle, each clocked by the inverted output of the one before.")
def _():
    f = Fig(340, 150, "Three D-type flip-flops in a row. In each, the inverted output Q bar is wired back to its own D input. The input clock drives the first; the Q bar output of each drives the clock of the next. The Q outputs Q0, Q1 and Q2 are the count.")
    for i in range(3):
        x = 58 + i * 100
        f.box(x, 40, 44, 66)
        for lab, px, py, a in (("D", x + 5, 58, "start"), ("Q", x + 39, 58, "end"), ('<tspan text-decoration="overline">Q</tspan>', x + 39, 98, "end")):
            f.raw(f'<text class="ts" x="{px}" y="{py}" text-anchor="{a}">{lab}</text>')
        f.raw(f'<path class="ln" d="M{x} 86l8 6l-8 6"/>')
        f.wire((x + 44, 54), (x + 56, 54), (x + 56, 26)); f.text(x + 56, 17, sub("Q", str(i)))
        f.wire((x + 44, 94), (x + 56, 94), (x + 56, 122), (x - 12, 122), (x - 12, 54), (x, 54)); f.dot(x + 56, 94)
        if i < 2: f.wire((x + 56, 94), (x + 78, 94), (x + 78, 92), (x + 100, 92))
    f.term(16, 92); f.wire((19, 92), (58, 92)); f.text(22, 80, "clock", "ts")
    return f

@fig("glitch", "The count going from 7 to 8 in a 4-bit ripple counter, with each stage 30 ns behind the one before. For a moment it shows 6, 4 and then 0.")
def _():
    f = Fig(340, 268, "Timing diagram. After a clock edge at 0 nanoseconds, Q0 falls at 30, Q1 falls at 60, Q2 falls at 90 and Q3 rises at 120. The count read at each moment is 7, then 6, then 4, then 0, then 8.")
    X = lambda t: 62 + (t + 20) * 1.6
    edges = [("clock", [(-20, 0), (0, 1), (80, 0), (150, 0)]), ("Q0", [(-20, 1), (30, 0), (150, 0)]), ("Q1", [(-20, 1), (60, 0), (150, 0)]), ("Q2", [(-20, 1), (90, 0), (150, 0)]), ("Q3", [(-20, 0), (120, 1), (150, 1)])]
    for i, (lab, data) in enumerate(edges):
        y0 = 34 + i * 40
        f.text(50, y0 - 5, lab if lab == "clock" else sub("Q", lab[1]), "tl", "end")
        f.poly(steps(data, X, lambda v, y0=y0: y0 - v * 22), "c2 sw2" if lab == "clock" else "c1 sw2")
    states = [(-20, 30, 7), (30, 60, 6), (60, 90, 4), (90, 120, 0), (120, 150, 8)]
    for a, b, v in states:
        f.text(X((a + b) / 2), 224, str(v), "tl tb")
    for t in (0, 30, 60, 90, 120):
        f.line(X(t), 6, X(t), 232, "ln-m thin dash", check=False); f.text(X(t), 248, str(t), "ts")
    f.text(12, 224, "count", "ts", "start"); f.text(330, 264, "time / ns", "ts", "end")
    return f

@fig("states", "The state diagram of the sequence generator. The four states in the square repeat; each unused state leads into the sequence on the next clock edge.")
def _():
    f = Fig(330, 280, "State diagram with states shown as three-bit numbers. The main cycle goes 001 to 011 to 110 to 100 and back to 001. The unused states 000, 010, 101 and 111 each have an arrow leading to 001.")
    pos = {"001": (110, 100), "011": (230, 100), "110": (230, 210), "100": (110, 210), "000": (36, 40), "010": (130, 30), "101": (36, 140), "111": (230, 30)}
    def circle(k, c):
        x, y = pos[k]; f.raw(f'<circle class="{c}" cx="{x}" cy="{y}" r="22"/><text class="tl" x="{x}" y="{y + 5}" text-anchor="middle">{k}</text>')
    def arrow(a, b, c="ln"):
        (x0, y0), (x1, y1) = pos[a], pos[b]; L = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        f.line(x0 + ux * 22, y0 + uy * 22, x1 - ux * 25, y1 - uy * 25, c, "ahs")
    for a, b in (("001", "011"), ("011", "110"), ("110", "100"), ("100", "001")): arrow(a, b, "c1 sw2")
    for a in ("000", "010", "101", "111"): arrow(a, "001", "ln dash")
    for k in pos: circle(k, "f1 s-ink sw1" if k in ("001", "011", "110", "100") else "fp s-ink sw1")
    f.text(170, 254, "solid: the sequence", "ts"); f.text(170, 270, "dashed: recovery from unused states", "ts")
    return f

@fig("seven", "The seven segments of a display, labelled a to g, and the digit 4 as it is shown: b, c, f and g lit.")
def _():
    f = Fig(300, 170, "Two seven-segment displays. The left one has its segments labelled: a on top, b upper right, c lower right, d bottom, e lower left, f upper left and g in the middle. The right one shows the digit 4, with segments b, c, f and g lit.")
    segs = {"a": (10, 0, 50, 10), "b": (60, 10, 10, 54), "c": (60, 74, 10, 54), "d": (10, 128, 50, 10), "e": (0, 74, 10, 54), "f": (0, 10, 10, 54), "g": (10, 64, 50, 10)}
    for x0, lit in ((40, None), (190, "bcfg")):
        for k, (x, y, w, h) in segs.items():
            c = "f2 s-ink sw1" if lit is None else ("fi" if k in lit else "fp s-ink sw1")
            f.box(x0 + x, 16 + y, w, h, c)
    for k, (x, y) in {"a": (75, 42), "b": (123, 57), "c": (123, 121), "d": (75, 139), "e": (27, 121), "f": (27, 57), "g": (75, 104)}.items():
        f.text(x, y, k)
    return f

if __name__ == "__main__":
    main()
