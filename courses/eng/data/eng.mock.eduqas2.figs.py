# data/eng.mock.eduqas2.figs.py: figures of eng.mock.eduqas2. Run: py data/eng.mock.eduqas2.figs.py [name ...] ["check"]
import sys, os
from math import sin, cos, radians, degrees, atan2, pi, atan, tan
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub, subt

# ---------------- question 3: D-type timing diagram ----------------
EDGES = [1, 3, 5, 7, 9, 11]
D = [(0, 0), (0.5, 1), (3.6, 0), (5.5, 1), (10.4, 0)]          # (time, new level)
CLR = [(0, 1), (7.5, 0), (8.4, 1)]
TEND = 12.2
def level(w, t):
    return [v for tt, v in w if tt <= t][-1]
def q_wave():
    """Q of a rising-edge D-type with active-low clear: list of (time, level)."""
    events = sorted([(e, "edge") for e in EDGES] + [(t, "clr") for t, v in CLR if v == 0])
    out = [(0, 0)]
    for t, kind in events:
        q = 0 if kind == "clr" else (level(D, t) if level(CLR, t) else 0)
        if q != out[-1][1]: out.append((t, q))
    return out
assert q_wave() == [(0, 0), (1, 1), (5, 0), (7, 1), (7.5, 0), (9, 1), (11, 0)], q_wave()

def steps(w, X, lo, hi):
    pts = [(X(0), hi if w[0][1] else lo)]; lv = w[0][1]
    for t, v in w[1:]:
        pts += [(X(t), hi if lv else lo), (X(t), hi if v else lo)]; lv = v
    pts.append((X(TEND), hi if lv else lo))
    return pts

def ff(done):
    lab = ("Model answer. Q starts at 0, goes high at the first rising clock edge, goes low at the third edge, goes high at the fourth, is cleared to 0 as soon as the clear input goes low, goes high at the fifth edge and low at the sixth."
           if done else
           "Timing diagram to complete. A clock with six rising edges, a D input that changes between edges, and an active-low clear input with one low pulse between the fourth and fifth edges. The Q trace is blank apart from its starting level of 0.")
    f = Fig(340, 214, lab)
    X = lambda t: 48 + 23 * t
    for e in EDGES:
        f.line(X(e), 8, X(e), 190, "ln-m thin dash", check=False)
    clock = [(0, 0)] + [(t, 1 if i % 2 == 0 else 0) for i, t in enumerate(range(1, 13))]
    f.poly(steps(clock, X, 40, 16), "c2 sw2")
    f.poly(steps(D, X, 88, 64), "c1 sw2")
    f.poly(steps(CLR, X, 136, 112), "c1 sw2")
    f.text(40, 33, "clock", "tl", "end"); f.text(40, 81, "D", "tl", "end")
    f.text(40, 129, '<tspan text-decoration="overline">CLR</tspan>', "tl", "end"); f.text(40, 177, "Q", "tl", "end")
    if done:
        f.poly(steps(q_wave(), X, 184, 160), "c3 sw3")
    else:
        f.line(X(0), 184, X(0.8), 184, "c3 sw3")
    f.text(188, 208, "time")
    return f

@fig("ff_q", "The inputs for part (a). Complete Q. The dashed lines mark the rising clock edges.")
def _(): return ff(False)
@fig("ff_a", "Model answer to part (a): Q copies D at each dashed edge, and the clear acts at once.")
def _(): return ff(True)

# ---------------- question 4: state diagram ----------------
SEQ = [1, 2, 5, 6, 3]
UNUSED = [0, 4, 7]
@fig("state_a", "Model answer to part (c)(i): five states in the loop, and each unused state (dashed arrows) leading to 001.")
def _():
    f = Fig(330, 276, "State diagram. A loop of five states, 001 to 010 to 101 to 110 to 011 and back to 001. The unused states 000, 100 and 111 each have a dashed arrow to 001.")
    pos = {1: (165, 108), 2: (237, 160), 5: (210, 244), 6: (120, 244), 3: (93, 160), 0: (62, 34), 4: (165, 26), 7: (268, 34)}
    def arrow(a, b, c):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5; u, v = (x2 - x1) / d, (y2 - y1) / d
        f.line(x1 + 23 * u, y1 + 23 * v, x2 - 25 * u, y2 - 25 * v, c, "ahs")
    for i, s in enumerate(SEQ): arrow(s, SEQ[(i + 1) % len(SEQ)], "c1 sw2")
    for s in UNUSED: arrow(s, 1, "ln dash")
    for s, (x, y) in pos.items():
        f.raw(f'<circle class="{"f1" if s in SEQ else "fp"} s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="21"/>')
        f.text(x, y + 5, format(s, "03b"))
    return f

# ---------------- question 5: flowchart ----------------
@fig("flow", "The flowchart of the bottle counter. The stop button works by interrupt, so it does not appear in it.")
def _():
    f = Fig(330, 458, "Flowchart. Start, then set up the ports and the interrupt, then set count to 6. Decision: bottle present? If no, ask again. If yes, decision: bottle gone? If no, ask again. If yes, subtract 1 from count. Decision: count equals 0? If no, go back to bottle present. If yes, move the arm, wait, move it back, and return to set count to 6.")
    def box(y, h, *lines, rx=0):
        f.raw(f'<rect class="f2 s-ink sw1" x="70" y="{n(y)}" width="160" height="{n(h)}"' + (f' rx="{rx}"' if rx else "") + "/>")
        f.segs += [(70, y, 230, y), (70, y + h, 230, y + h), (70, y, 70, y + h), (230, y, 230, y + h)]
        for i, t in enumerate(lines): f.text(150, y + h / 2 + 4 + 15 * (i - (len(lines) - 1) / 2), t)
    def diamond(y, t):
        f.poly([(150, y - 28), (240, y), (150, y + 28), (60, y)], "f1 s-ink sw1", True)
        f.text(150, y + 4, t)
    def down(a, b): f.line(150, a, 150, b - 1, "ln", "ahs")
    box(6, 26, "start", rx=13); down(32, 46)
    box(46, 28, "set ports, interrupt"); down(74, 90)
    box(90, 28, "count = 6"); down(118, 144)
    diamond(172, "bottle present?"); down(200, 220)
    diamond(248, "bottle gone?"); down(276, 292)
    box(292, 28, "count = count − 1"); down(320, 336)
    diamond(364, "count = 0?"); down(392, 414)
    box(414, 38, "move arm, wait,", "move it back")
    # loops back
    def loop(pts): f.wire(*pts[:-1]); f.line(*pts[-2], *pts[-1], "ln", "ahs")
    f.wire((240, 172), (258, 172), (258, 132)); f.dot(258, 132)
    loop([(240, 248), (258, 248), (258, 210), (152, 210)])
    loop([(240, 364), (306, 364), (306, 132), (152, 132)])
    loop([(70, 433), (30, 433), (30, 104), (68, 104)])
    f.text(140, 214, "yes", "tl", "end"); f.text(140, 286, "yes", "tl", "end"); f.text(140, 405, "yes", "tl", "end")
    f.text(248, 189, "no"); f.text(248, 265, "no"); f.text(262, 381, "no")
    return f

# ---------------- question 7: series regulator ----------------
@fig("reg", "The regulator of question 7, fed from the smoothed supply.")
def _():
    f = Fig(340, 222, "Series regulator. The smoothed input feeds the collector of an npn transistor and, through a resistor R, a 6.2 volt zener diode. The zener voltage goes to the plus input of an op-amp. The op-amp output drives the transistor base. The emitter is the output. A resistor R F joins the output to the minus input, and a 9.1 kilohm resistor R 1 joins the minus input to 0 volts. The load is from the output to 0 volts.")
    f.wire((20, 24), (212, 24), (212, 60)); f.wire((60, 24), (60, 30)); f.res(60, 46, True)
    f.wire((60, 62), (60, 134)); f.dot(60, 24); f.dot(60, 68); f.wire((60, 68), (124, 68))
    f.diode(60, 140, "u", "zener"); f.wire((60, 146), (60, 200))
    f.opamp(150, 80, plus_top=True); f.wire((174, 80), (184, 80)); f.npn(200, 80)
    f.wire((212, 100), (212, 130), (302, 130)); f.term(305, 130); f.dot(212, 130); f.dot(270, 130)
    f.wire((212, 130), (186, 130)); f.res(170, 130); f.wire((154, 130), (104, 130)); f.dot(104, 130)
    f.wire((124, 92), (104, 92), (104, 144)); f.res(104, 160, True); f.wire((104, 176), (104, 200))
    f.wire((270, 130), (270, 149)); f.res(270, 165, True); f.wire((270, 181), (270, 200))
    f.wire((20, 200), (302, 200)); f.term(305, 200); f.dot(60, 200); f.dot(104, 200); f.dot(270, 200)
    f.text(20, 15, "smoothed input", "tl", "start"); f.text(48, 50, "R", "tl", "end")
    f.text(48, 144, "6.2 V", "tl", "end"); f.text(170, 154, sub("R", "F"))
    f.text(116, 174, sub("R", "1") + '<tspan dy="-3"> 9.1 kΩ</tspan>', "tl", "start")
    f.text(308, 118, sub("V", "OUT"), "tl", "end"); f.text(282, 169, "load", "tl", "start"); f.text(20, 215, "0 V", "tl", "start")
    return f

# ---------------- question 8: phase control ----------------
ALPHA = degrees(atan(12000 / (1 / (2 * pi * 50 * 0.47e-6))))
@fig("phase_a", "The lamp voltage with the triac fired about 61° after each zero (solid), and the supply (dashed).")
def _():
    f = Fig(340, 196, "Voltage against angle over one cycle. The dashed sine is the supply. The solid lamp voltage is zero from 0 to 61 degrees, follows the supply from 61 to 180 degrees, is zero from 180 to 241 degrees and follows the supply from 241 to 360 degrees.")
    X = lambda a: 34 + 0.78 * a; Y = lambda a: 82 - 56 * sin(radians(a))
    f.line(34, 82, 328, 82, "ax", "ahs", False); f.line(34, 148, 34, 14, "ax", "ahs", False)
    f.poly([(X(a), Y(a)) for a in range(0, 361, 10)], "ln-m thin dash", check=False)
    pts = [(X(0), 82)]
    for k in (0, 180):
        a0 = k + ALPHA
        pts += [(X(a0), 82), (X(a0), Y(a0))] + [(X(a), Y(a)) for a in range(k + 70, k + 181, 10)]
    f.poly(pts, "c1 sw2", check=False)
    f.line(X(0), 160, X(360), 160, "ax", check=False)
    for a in (0, 180, 360):
        f.line(X(a), 157, X(a), 163, "ax", check=False); f.text(X(a), 176, f"{a}°", "ts")
    f.line(X(0), 144, X(ALPHA), 144, "ln thin", check=False); f.line(X(ALPHA), 139, X(ALPHA), 149, "ln thin", check=False)
    f.text(X(ALPHA) + 8, 148, "delay α", "tl", "start")
    f.text(40, 14, "voltage", "tl", "start"); f.text(328, 192, "angle", "tl", "end")
    return f

# ---------------- question 9: Schmitt trigger timing ----------------
VIN = [(0, 0.6), (1, 1.4), (1.7, 2.6), (2.1, 2.2), (2.8, 3.5), (3.4, 2.5), (4, 3.8), (5, 4.2), (5.6, 2.3), (6.2, 3.3),
       (7.4, 1.3), (8, 2.5), (8.6, 0.8), (9.4, 3.6), (10, 2.7), (10.6, 3.9), (11.4, 1.0), (12, 0.7)]
def switches(hi=3.0, lo=2.0):
    out, state = [], 0
    for (t0, v0), (t1, v1) in zip(VIN, VIN[1:]):
        th = lo if state else hi
        if (not state and v0 < th <= v1) or (state and v0 > th >= v1):
            state = 1 - state; out.append((t0 + (t1 - t0) * (th - v0) / (v1 - v0), state))
    return out
assert [s for _, s in switches()] == [1, 0, 1, 0]

def schmitt(done):
    lab = ("Model answer. The output is 0 volts until the input first rises above 3.0 volts, then 5 volts until the input falls below 2.0 volts, then 0 volts until it next rises above 3.0 volts, then 5 volts until it falls below 2.0 volts again."
           if done else
           "Timing diagram to complete. A noisy input rises and falls several times between 0.6 and 4.2 volts, crossing dashed lines at 3.0 and 2.0 volts. The axes for the output, from 0 to 5 volts, are blank.")
    f = Fig(340, 238, lab)
    X = lambda t: 44 + 23.5 * t; Y = lambda v: 118 - 18 * v; Z = lambda v: 204 - 11 * v
    f.line(X(0), Y(0), X(12), Y(0), "ax", check=False); f.line(X(0), Y(0), X(0), Y(5) - 2, "ax", check=False)
    f.line(X(0), Z(0), X(12), Z(0), "ax", check=False); f.line(X(0), Z(0), X(0), Z(5) - 6, "ax", check=False)
    for v in (2, 3): f.line(X(0), Y(v), X(12), Y(v), "ln-m thin dash")
    f.poly([(X(t), Y(v)) for t, v in VIN], "c1 sw2")
    for v in (0, 2, 3, 5): f.text(X(0) - 6, Y(v) + 4, str(v), "ts", "end")
    f.text(4, 14, subt("V", "IN", " / V"), "tl", "start")
    for v in (0, 5): f.text(X(0) - 6, Z(v) + 4, str(v), "ts", "end")
    f.text(4, 139, subt("V", "OUT", " / V"), "tl", "start")
    f.text(184, 232, "time")
    f.line(204, 228, 250, 228, "ln thin", "ahs")
    if done:
        pts = [(X(0), Z(0))]; lv = 0
        for t, s in switches():
            f.line(X(t), Y(3 if s else 2), X(t), Z(0), "ln-m thin dash", check=False)
            pts += [(X(t), Z(5 * lv)), (X(t), Z(5 * s))]; lv = s
        pts.append((X(12), Z(5 * lv)))
        f.poly(pts, "c2 sw2", check=False)
    return f

@fig("schmitt_q", "The received signal, and empty axes for the output.")
def _(): return schmitt(False)
@fig("schmitt_a", "Model answer to part (f): one clean change at each real crossing.")
def _(): return schmitt(True)

# ---------------- question 10: mixer ----------------
@fig("mixer_a", "Model answer to part (a): an inverting summing amplifier with a resistor for each source.")
def _():
    f = Fig(330, 168, "Summing amplifier. The microphone signal connects through 3.0 kilohms and the music signal through 47 kilohms to the minus input. A 120 kilohm feedback resistor joins the output to the minus input. The plus input is at 0 volts.")
    for y, name, val in ((40, "mic", "3.0 kΩ"), (92, "music", "47 kΩ")):
        f.term(56, y); f.text(46, y + 4, name, "tl", "end"); f.wire((59, y), (86, y)); f.res(102, y); f.wire((118, y), (150, y))
        f.text(102, y - 12, val)
    f.wire((150, 16), (150, 92)); f.dot(150, 40); f.dot(150, 92); f.wire((150, 92), (172, 92))
    f.opamp(198, 104); f.dot(150, 92)
    f.wire((172, 116), (160, 116), (160, 136)); f.gnd(160, 136)
    f.wire((150, 16), (184, 16)); f.res(200, 16); f.wire((216, 16), (250, 16), (250, 104)); f.dot(250, 104)
    f.wire((222, 104), (288, 104)); f.term(291, 104)
    f.text(200, 38, "120 kΩ"); f.text(291, 93, sub("V", "OUT"))
    return f

# ---------------- question 11: frost heater ----------------
@fig("heater", "The frost heater of question 11.")
def _():
    f = Fig(340, 222, "Circuit from a 12 volt supply. A thermistor R T from plus 12 volts to point A, and 10 kilohms from A to 0 volts. A reference divider of 33 kilohms over 10 kilohms gives point B. A goes to the minus input of a comparator and B to the plus input. The comparator output drives the gate of a MOSFET. The heater is between plus 12 volts and the drain, and the source is at 0 volts.")
    f.wire((20, 24), (262, 24)); f.text(268, 28, "+12 V", "tl", "start")
    f.wire((40, 24), (40, 44)); f.res(40, 60, True); f.line(27, 76, 53, 46, "ln thin", check=False); f.wire((40, 76), (40, 124)); f.res(40, 140, True); f.wire((40, 156), (40, 196))
    f.wire((96, 24), (96, 44)); f.res(96, 60, True); f.wire((96, 76), (96, 144)); f.res(96, 160, True); f.wire((96, 176), (96, 196))
    f.dot(40, 24); f.dot(96, 24); f.dot(40, 100); f.dot(96, 124)
    f.wire((40, 100), (144, 100)); f.wire((96, 124), (144, 124))
    f.opamp(170, 112); f.wire((194, 112), (212, 112)); f.mosfet(230, 112)
    f.wire((242, 24), (242, 42)); f.box(236, 42, 12, 32); f.wire((242, 74), (242, 92)); f.wire((242, 132), (242, 196)); f.dot(242, 24)
    f.wire((20, 196), (262, 196)); f.text(268, 200, "0 V", "tl", "start"); f.dot(40, 196); f.dot(96, 196); f.dot(242, 196)
    f.text(24, 58, sub("R", "T"), "tl", "end"); f.text(50, 144, "10 kΩ", "tl", "start"); f.text(34, 95, "A", "tl", "end")
    f.text(106, 64, "33 kΩ", "tl", "start"); f.text(106, 164, "10 kΩ", "tl", "start"); f.text(104, 139, "B", "tl", "start")
    f.text(254, 62, "heater", "tl", "start"); f.text(256, 116, "MOSFET", "tl", "start")
    return f

if __name__ == "__main__":
    main()
