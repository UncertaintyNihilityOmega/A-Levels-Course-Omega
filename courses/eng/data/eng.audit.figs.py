# data/eng.audit.figs.py: figures added after the specification audit (eng.digital, eng.electronics,
# eng.opamps, eng.signals). Run: py data/eng.audit.figs.py [name] ["check"]
import sys, os
from math import sin, cos, pi, exp, log, log10, asin, atan, degrees, radians, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub, subt

def curve(f, fn, t0, t1, seg, X, Y, cls, check=True):
    """y = fn(t) as cubic Bezier segments with whole-pixel coordinates"""
    h = (t1 - t0) / seg; e = 1e-6
    d = lambda t: (fn(t + e) - fn(t - e)) / (2 * e)
    r = lambda v: str(round(v))
    out = f"M{r(X(t0))} {r(Y(fn(t0)))}C"
    for i in range(seg):
        a = t0 + i * h; b = a + h
        out += f"{r(X(a + h / 3))} {r(Y(fn(a) + d(a) * h / 3))} {r(X(b - h / 3))} {r(Y(fn(b) - d(b) * h / 3))} {r(X(b))} {r(Y(fn(b)))} "
    f.raw(f'<path class="{cls}" d="{out.strip()}"/>')
    pts = [(X(t0 + (t1 - t0) * i / (4 * seg)), Y(fn(t0 + (t1 - t0) * i / (4 * seg)))) for i in range(4 * seg + 1)]
    if check: f.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]

def rect(f, x, y, w, h, c): f.box(x, y, w, h, c)
def block(f, x, y, w, h, t):
    f.box(x, y, w, h); f.o.append(f'<text class="tl" x="{n(x + w / 2)}" y="{n(y + h / 2 + 4.5)}" text-anchor="middle">{t}</text>')
    assert len(t) * 7 <= w - 4, t
def andg(f, x, y, h=32):
    r = h / 2
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(x)} {n(y - r)}h{n(r)}a{n(r)} {n(r)} 0 0 1 0 {n(h)}h{n(-r)}Z"/>')
    f.segs += [(x, y - r, x + r, y - r), (x, y + r, x + r, y + r), (x, y - r, x, y + r), (x + r, y - r, x + h, y), (x + h, y, x + r, y + r)]
    return x + h
def notg(f, x, y):   # output leaves at x + 25
    f.poly([(x, y - 9), (x, y + 9), (x + 18, y)], "f2 s-ink sw1", True)
    f.raw(f'<circle class="fp s-ink sw1" cx="{n(x + 21.5)}" cy="{n(y)}" r="3.5"/>')
    return x + 25
def steps(pts, X, lv):
    out = [(X(pts[0][0]), lv(pts[0][1]))]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]): out += [(X(t1), lv(v0)), (X(t1), lv(v1))]
    return out

# ------------------------------------------------------------------ digital
@fig("transgate", "A transition gate. The inverted copy of the clock arrives late, so for 30 ns after a rising edge both inputs of the AND gate are 1. The output X is one short pulse.")
def _():
    f = Fig(340, 270, "Top: the clock goes straight to one input of an AND gate and through three inverters in a row to the other input, B. The AND output is X. Bottom: timing diagram. The clock rises at 40 ns and falls at 140 ns. B is the inverted clock delayed by 30 ns, falling at 70 ns and rising at 170 ns. X is a single pulse from 50 to 80 ns. Nothing happens at the falling edge.")
    f.term(20, 32); f.text(20, 22, "CLK"); f.wire((23, 32), (240, 32), (240, 40), (252, 40)); f.dot(50, 32); f.wire((50, 32), (50, 68), (66, 68))
    a = notg(f, 66, 68); f.wire((a, 68), (116, 68)); b = notg(f, 116, 68); f.wire((b, 68), (166, 68)); c = notg(f, 166, 68)
    f.wire((c, 68), (236, 68), (236, 58), (252, 58)); f.text(214, 84, "B")
    e = andg(f, 252, 49); f.wire((e, 49), (314, 49)); f.term(317, 49); f.text(312, 39, "X")
    X = lambda t: 50 + t * 1.38
    for y0, lab, data, cls in ((148, "CLK", [(0, 0), (40, 1), (140, 0), (200, 0)], "c2 sw2"), (194, "B", [(0, 1), (70, 0), (170, 1), (200, 1)], "c2 sw2"), (240, "X", [(0, 0), (50, 1), (80, 0), (200, 0)], "c1 sw2")):
        f.text(38, y0 - 7, lab, "tl", "end"); f.poly(steps(data, X, lambda v, y0=y0: y0 - v * 26), cls)
    f.line(X(40), 112, X(40), 248, "ln-m thin dash", check=False)
    f.line(X(50), 249, X(80), 249, "ln thin", check=False); f.line(X(50), 245, X(50), 253, "ln thin", check=False); f.line(X(80), 245, X(80), 253, "ln thin", check=False)
    f.text(X(65), 265, "30 ns", "ts"); f.text(326, 265, "time", "ts", "end")
    return f

@fig("mux4", "A 4-to-1 multiplexer behaves like a four-way switch. Here the select inputs are 1 and 0, which is the number 2, so the output copies D2.")
def _():
    f = Fig(320, 200, "A box with four data inputs D0, D1, D2 and D3 on the left, one output Y on the right and two select inputs S1 and S0 underneath. Inside the box a switch arm joins the output to the contact of D2. S1 is 1 and S0 is 0.")
    f.box(90, 16, 140, 140, "f1 s-ink sw1")
    for i in range(4):
        y = 36 + 32 * i; f.term(40, y); f.text(28, y + 4, sub("D", i), "tl", "end"); f.wire((43, y), (124, y)); f.term(127, y)
    f.line(130, 100, 192, 86, "c1 sw3", None, False); f.term(195, 85); f.wire((198, 85), (277, 85)); f.term(280, 85); f.text(296, 89, "Y")
    for x, lab, v in ((130, "S1", 1), (190, "S0", 0)):
        f.term(x, 176); f.wire((x, 156), (x, 173)); f.text(x + 10, 180, f'{sub("S", lab[1])} = {v}' if False else f'S<tspan class="ts" dy="3">{lab[1]}</tspan><tspan dy="-3"> = {v}</tspan>', "tl", "start")
    return f

@fig("mux8", "An 8-to-1 multiplexer as the furnace alarm. Each data input is tied to the supply or to 0 V, copying one row of the truth table. The detectors choose the row.")
def _():
    f = Fig(320, 300, "An 8-to-1 multiplexer. Data inputs D3, D5, D6 and D7 are connected to the positive supply rail and D0, D1, D2 and D4 to the 0 volt rail. Detectors A, B and C drive the select inputs S2, S1 and S0. The output Y is the alarm signal V.")
    f.box(140, 20, 100, 232, "f1 s-ink sw1")
    f.line(36, 26, 36, 236, "ln"); f.line(72, 26, 72, 236, "ln"); f.text(36, 18, "+V"); f.text(72, 250, "0 V")
    for i in range(8):
        y = 38 + 25 * i; rail = 36 if i in (3, 5, 6, 7) else 72
        f.line(rail, y, 140, y, "ln", check=True); f.dot(rail, y); f.text(146, y + 4, sub("D", i), "tl", "start")
    f.text(210, 110, "8-to-1")
    f.wire((240, 130), (290, 130)); f.term(293, 130); f.text(293, 118, "V"); f.text(228, 134, "Y")
    for x, s, d in ((160, 2, "A"), (190, 1, "B"), (220, 0, "C")):
        f.wire((x, 252), (x, 272)); f.term(x, 275); f.text(x, 244, sub("S", s)); f.text(x, 294, d)
    return f

# ------------------------------------------------------------------ electronics
@fig("channel", "Inside an n-channel MOSFET. A small drain voltage leaves an even channel. A large one leaves too little gate voltage near the drain to hold the channel open there.")
def _():
    f = Fig(330, 276, "Two cross-sections of an n-channel enhancement MOSFET. Each has a p-type block with two n-type regions, source and drain, and a gate on a thin oxide layer between them. Top, small drain-source voltage: the channel joining source to drain has the same thickness all along. Bottom, large drain-source voltage: the channel is thick at the source and tapers to nothing just short of the drain.")
    for k, (top, title) in enumerate(((0, "small V<tspan class=\"ts\" dy=\"3\">DS</tspan><tspan dy=\"-3\">: even channel</tspan>"), (138, "large V<tspan class=\"ts\" dy=\"3\">DS</tspan><tspan dy=\"-3\">: pinched at the drain</tspan>"))):
        f.text(165, top + 14, title, "tl")
        f.box(30, top + 70, 270, 56, "fm s-ink sw1"); f.box(45, top + 70, 55, 24, "f2 s-ink sw1"); f.box(230, top + 70, 55, 24, "f2 s-ink sw1")
        f.box(100, top + 62, 130, 8, "fp s-ink sw1"); f.box(108, top + 46, 114, 16, "fm2 s-ink sw1")
        if k == 0: f.raw(f'<path class="fi" d="M100 {top + 70}H230V{top + 77}H100Z"/>')
        else: f.raw(f'<path class="fi" d="M100 {top + 70}H216L100 {top + 82}Z"/>')
        for x, t, y1 in ((66, "S", 70), (165, "G", 46), (268, "D", 70)):
            f.line(x, top + 30, x, top + y1, "ln"); f.text(x + 10, top + 36, t, "tl", "start")
        f.text(72, top + 87, "n", "ts"); f.text(258, top + 87, "n", "ts"); f.text(165, top + 117, "p-type silicon", "ts")
    f.text(165, 98, "channel", "ts"); f.line(216, 210, 224, 232, "ln thin"); f.text(240, 244, "pinch-off", "ts")
    return f

@fig("ivmos", "Drain current against drain–source voltage in the course's model, with gate voltages of 4, 5 and 6 V. Left of the dashed line the MOSFET is ohmic; to the right the current is level.")
def _():
    f = Fig(340, 232, "Three curves of drain current against drain-source voltage for gate-source voltages of 4, 5 and 6 volts. Each rises from zero, bends over and becomes level: at 0.5 amperes from 1 volt, 1.0 ampere from 2 volts and 1.5 amperes from 3 volts. A dashed line through the points where they level off separates the ohmic region on the left from the saturation region on the right.")
    X = lambda v: 44 + v * 34; Y = lambda i: 196 - i * 92
    f.line(X(0), Y(0), X(8.3), Y(0), "ax"); f.line(X(0), Y(0), X(0), Y(1.85), "ax")
    for v in (0, 2, 4, 6, 8): f.line(X(v), Y(0), X(v), Y(0) + 4, "ax", check=False); f.text(X(v), Y(0) + 17, str(v), "ts")
    for i, t in ((0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5")): f.line(X(0) - 4, Y(i), X(0), Y(i), "ax", check=False); f.text(X(0) - 8, Y(i) + 4, t, "ts", "end")
    for vgs in (4, 5, 6):
        vp = vgs - 3; isat = 0.5 * vp
        c = isat / (0.75 + 0.25 * vp)   # a thicker channel (larger V_GS) has a lower resistance, so a steeper start
        f.raw(f'<path class="c1 sw2" d="M{n(X(0))} {n(Y(0))}Q{n(X(c))} {n(Y(isat))} {n(X(vp))} {n(Y(isat))}H{n(X(8))}"/>')
        pts = [(X(2 * t * (1 - t) * c + t * t * vp), Y(isat * (2 * t - t * t))) for t in [j / 12 for j in range(13)]] + [(X(8), Y(isat))]
        f.segs += [(*pts[j], *pts[j + 1]) for j in range(len(pts) - 1)]
        f.text(X(8), Y(isat) - 6, f'V<tspan class="ts" dy="3">GS</tspan><tspan dy="-3"> = {vgs} V</tspan>', "tl", "end")
    f.line(X(0), Y(0), X(3.5), Y(1.75), "ln-m thin dash")
    f.text(X(1.05), Y(1.72), "ohmic", "tl"); f.text(X(3.5) + 8, Y(1.75) + 4, "saturation: level", "tl", "start")
    f.text(8, 14, 'I<tspan class="ts" dy="3">D</tspan><tspan dy="-3"> / A</tspan>', "tl", "start"); f.text(330, 228, 'V<tspan class="ts" dy="3">DS</tspan><tspan dy="-3"> / V</tspan>', "tl", "end")
    return f

@fig("commute", "Capacitor commutation. While the thyristor conducts, C charges through R. Pressing S puts the charged end of C at 0 V, which drives the anode A below the cathode.")
def _():
    f = Fig(300, 232, "A circuit between a positive rail and a 0 volt rail. Left branch: load resistor R L from the positive rail to point A, then a thyristor from A down to 0 volts, with a gate terminal. Right branch: resistor R from the positive rail to point B, then a push switch S from B to 0 volts. A capacitor C joins A to B.")
    f.term(40, 20); f.text(22, 24, "+V"); f.wire((43, 20), (210, 20)); f.term(40, 204); f.text(22, 208, "0 V"); f.wire((43, 204), (210, 204))
    f.res(90, 60, True); f.wire((90, 20), (90, 44)); f.wire((90, 76), (90, 134)); f.text(72, 64, sub("R", "L"), "tl", "end")
    f.res(210, 60, True); f.wire((210, 20), (210, 44)); f.wire((210, 76), (210, 134)); f.text(226, 64, "R", "tl", "start")
    f.cap(150, 110, False); f.wire((90, 110), (147, 110)); f.wire((153, 110), (210, 110)); f.text(150, 92, "C")
    f.dot(90, 110); f.dot(210, 110); f.dot(90, 20); f.dot(90, 204); f.text(78, 106, "A", "tl", "end"); f.text(224, 114, "B", "tl", "start")
    f.diode(90, 140, "d"); f.wire((90, 146), (90, 204)); f.line(90, 146, 70, 162, "ln"); f.wire((70, 162), (50, 162)); f.term(47, 162); f.text(47, 180, "gate")
    f.text(108, 144, "T", "tl", "start")
    f.term(210, 137); f.term(210, 171); f.wire((210, 174), (210, 204)); f.line(218, 136, 218, 172, "ln thick"); f.line(218, 154, 232, 154, "ln"); f.text(246, 158, "S", "tl", "start")
    return f

@fig("commwave", "The anode voltage when S is pressed. The thyristor stays reverse biased until the capacitor has recharged to 0 V, after 0.69 time constants of the load and capacitor.")
def _():
    f = Fig(340, 196, "Voltage of the thyristor anode against time. It is near 0 volts while the thyristor conducts. When S is pressed it jumps to minus V. It then rises exponentially towards plus V, passing through 0 after 0.69 times R L C. Until then the thyristor is reverse biased.")
    X = lambda t: 74 + t * 62; Y = lambda v: 86 - v * 48
    f.line(48, Y(0), 330, Y(0), "ax", check=False)
    for v, lab in ((1, "+V"), (0, "0"), (-1, "−V")):
        f.text(34, Y(v) + 4, lab, "tl", "end"); f.line(42, Y(v), 48, Y(v), "ax", check=False)
    f.line(48, Y(1), 330, Y(1), "ln-m thin dash", check=False)
    f.poly([(48, Y(0)), (X(0), Y(0)), (X(0), Y(-1))], "c1 sw2")
    curve(f, lambda t: 1 - 2 * exp(-t), 0, 4, 6, X, Y, "c1 sw2")
    t0 = log(2); f.dot(X(t0), Y(0))
    f.line(X(t0), Y(0), X(t0), 160, "ln-m thin dash", check=False)
    f.line(X(0), 156, X(t0), 156, "ln thin", check=False); f.line(X(0), 152, X(0), 160, "ln thin", check=False)
    f.text(X(0), 173, '0.69 R<tspan class="ts" dy="3">L</tspan><tspan dy="-3">C</tspan>', "tl", "start"); f.text(X(0), 189, "reverse biased", "ts", "start")
    f.text(X(0) + 4, 16, "S pressed", "tl", "start"); f.text(330, Y(0) + 17, "time", "ts", "end")
    return f

def diac_sym(f, cx, cy):      # horizontal leads end 7 from the centre
    f.poly([(cx - 7, cy - 12), (cx - 7, cy), (cx + 7, cy - 6)], "f2 s-ink sw1", True)
    f.poly([(cx + 7, cy), (cx + 7, cy + 12), (cx - 7, cy + 6)], "f2 s-ink sw1", True)
    for x in (cx - 7, cx + 7): f.line(x, cy - 13, x, cy + 13, "ln thick")
def triac_sym(f, cx, cy):     # vertical leads end 7 from the centre
    f.poly([(cx - 12, cy - 7), (cx, cy - 7), (cx - 6, cy + 7)], "f2 s-ink sw1", True)
    f.poly([(cx, cy + 7), (cx + 12, cy + 7), (cx + 6, cy - 7)], "f2 s-ink sw1", True)
    for y in (cy - 7, cy + 7): f.line(cx - 13, y, cx + 13, y, "ln thick")

@fig("diaccct", "Phase control with an RC network, a diac and a triac. The capacitor voltage lags the supply; when it reaches the diac's breakover voltage, the diac passes a pulse into the gate.")
def _():
    f = Fig(300, 224, "An a.c. supply of 48 volts rms feeds two branches. The first is a lamp in series with a triac. The second is a variable resistor R in series with a capacitor C. The junction X between R and C connects through a diac to the gate of the triac.")
    f.ac(34, 108); f.wire((34, 94), (34, 24), (240, 24)); f.wire((34, 122), (34, 204), (240, 204)); f.text(52, 112, "48 V", "tl", "start"); f.dot(110, 24); f.dot(110, 204)
    f.wire((110, 24), (110, 56)); f.raw('<circle class="f2 s-ink sw1" cx="110" cy="68" r="12"/><path class="ln thin" d="M101.5 59.5l17 17M118.5 59.5l-17 17"/>')
    f.segs += [(98, 68, 122, 68), (110, 56, 110, 80)]
    f.wire((110, 80), (110, 143)); triac_sym(f, 110, 150); f.wire((110, 157), (110, 204))
    f.text(90, 72, "lamp", "tl", "end"); f.text(90, 154, "triac", "tl", "end")
    f.res(240, 66, True); f.wire((240, 24), (240, 50)); f.wire((240, 82), (240, 147)); f.line(226, 86, 256, 46, "ln thin", "ahs"); f.text(264, 70, "R", "tl", "start")
    f.cap(240, 150); f.wire((240, 153), (240, 204)); f.text(264, 154, "C", "tl", "start")
    f.dot(240, 110); f.text(252, 114, "X", "tl", "start")
    diac_sym(f, 180, 110); f.wire((187, 110), (240, 110)); f.text(180, 90, "diac")
    f.wire((173, 110), (146, 110), (146, 168), (132, 168), (121, 157)); f.text(154, 186, "gate", "tl", "start")
    return f

@fig("diacwave", "The dimmer with a lag of 46° and a breakover voltage of 30 V. The diac fires when the capacitor voltage reaches 30 V either way, at 85.6° in each half cycle.")
def _():
    f = Fig(340, 300, "Two graphs on one time axis covering one and a half cycles. Top: the supply, dashed, of amplitude 68 volts, and the capacitor voltage, solid, of amplitude 47 volts, lagging by 46 degrees. Horizontal lines mark plus and minus 30 volts. The capacitor voltage reaches them at 85.6, 265.6 and 445.6 degrees. Bottom: the lamp voltage is zero from the start of each half cycle until the diac fires, then follows the supply to the end of the half cycle.")
    V0 = sqrt(2) * 48; phi = atan(3300 * 2 * pi * 50 * 1e-6); VC = V0 * cos(phi); al = phi + asin(30 / VC)
    X = lambda t: 42 + degrees(t) * 0.52; Y = lambda v: 88 - v * 0.74; Z = lambda v: 226 - v * 0.74
    f.line(36, 14, 60, 14, "c2 sw2 dash", check=False); f.text(66, 18, "supply", "tl", "start")
    f.line(140, 14, 164, 14, "c1 sw2", check=False); f.text(170, 18, "capacitor", "tl", "start")
    f.line(256, 14, 280, 14, "ln-m thin dash", check=False); f.text(286, 18, "±30 V", "tl", "start")
    f.line(36, Y(0), 334, Y(0), "ax", check=False); f.line(36, Z(0), 334, Z(0), "ax", check=False)
    for v in (30, -30): f.line(36, Y(v), 334, Y(v), "ln-m thin dash", check=False)
    curve(f, lambda t: V0 * sin(t), 0, 3 * pi, 12, X, Y, "c2 sw2 dash")
    curve(f, lambda t: VC * sin(t - phi), 0, 3 * pi, 12, X, Y, "c1 sw2")
    for k in range(3):
        a = al + k * pi; v = VC * sin(a - phi); assert abs(abs(v) - 30) < 1e-9
        f.line(X(a), Y(v), X(a), Z(0), "ln-m thin dash", check=False); f.dot(X(a), Y(v))
        f.poly([(X(k * pi), Z(0)), (X(a), Z(0)), (X(a), Z(V0 * sin(a)))], "c1 sw2")
        curve(f, lambda t: V0 * sin(t), a, (k + 1) * pi, 3, X, Z, "c1 sw2")
    f.text(186, 168, "lamp voltage", "tl", "start")
    for d in (0, 180, 360, 540): f.text(X(radians(d)), 282, f"{d}°", "ts")
    f.text(X(al / 2), Z(0) + 16, "α", "tl"); f.line(X(0), Z(0) + 22, X(al), Z(0) + 22, "ln thin", check=False)
    for x in (X(0), X(al)): f.line(x, Z(0) + 18, x, Z(0) + 26, "ln thin", check=False)
    return f

@fig("nfb", "A push–pull stage inside an op-amp's feedback loop. The output copies the input, because the op-amp's own output jumps by 1.4 V at each crossing to get over the dead band.")
def _():
    f = Fig(340, 330, "Top: an op-amp drives the two joined bases of an npn and pnp push-pull stage. The input goes to the plus input of the op-amp. The joined emitters drive the load R L and are also wired back to the minus input. Bottom: graphs against time. The output voltage, equal to the input, is a smooth sine wave. The op-amp's output, dashed, is the sine moved 0.7 volts further from zero, with a sudden step of 1.4 volts each time the sine crosses zero.")
    f.opamp(96, 70, True); f.term(30, 58); f.wire((33, 58), (70, 58)); f.text(30, 46, sub("V", "in"))
    f.wire((120, 70), (142, 70)); f.wire((142, 45), (142, 95)); f.dot(142, 70); f.wire((142, 45), (162, 45)); f.wire((142, 95), (162, 95))
    f.npn(178, 45); f.npn(178, 95, True)
    f.wire((190, 25), (190, 16)); f.term(190, 13); f.text(202, 17, "+V", "tl", "start"); f.wire((190, 115), (190, 124)); f.term(190, 127); f.text(202, 131, "−V", "tl", "start")
    f.wire((190, 65), (190, 75)); f.dot(190, 70); f.wire((190, 70), (290, 70)); f.text(268, 60, sub("V", "out"))
    f.dot(290, 70); f.wire((290, 70), (290, 84)); f.res(290, 100, True); f.gnd(290, 116); f.text(306, 104, sub("R", "L"), "tl", "start")
    f.dot(236, 70); f.wire((236, 70), (236, 148), (46, 148), (46, 82), (70, 82))
    X = lambda t: 34 + t * 46; Y = lambda v: 246 - v * 15.5
    f.line(30, Y(0), 334, Y(0), "ax", check=False)
    curve(f, lambda t: 3 * sin(t), 0, 2 * pi, 8, X, Y, "c1 sw2")
    curve(f, lambda t: 3 * sin(t) + 0.7, 1e-9, pi - 1e-9, 4, X, Y, "c2 sw2 dash"); curve(f, lambda t: 3 * sin(t) - 0.7, pi + 1e-9, 2 * pi - 1e-9, 4, X, Y, "c2 sw2 dash")
    for t, a, b in ((0, 0, 0.7), (pi, 0.7, -0.7), (2 * pi, -0.7, 0)): f.line(X(t), Y(a), X(t), Y(b), "c2 sw2", check=False)
    f.line(36, 316, 60, 316, "c1 sw2", check=False); f.text(66, 320, sub("V", "out"), "tl", "start")
    f.line(140, 316, 164, 316, "c2 sw2 dash", check=False); f.text(170, 320, "op-amp output", "tl", "start")
    return f

# ------------------------------------------------------------------ op-amps
@fig("audio", "The blocks of a simple audio system. Each source has its own preamplifier; the mixer adds them before the sound is shaped and given power.")
def _():
    f = Fig(320, 300, "A chain from top to bottom: two sources, a microphone and a music player, each with its own preamplifier; both feed a mixer, then tone controls, then a power amplifier, then a loudspeaker.")
    f.text(56, 16, "microphone"); f.text(176, 16, "music player")
    for x in (56, 176): f.line(x, 22, x, 38, "ln", "ahs"); block(f, x - 52, 38, 104, 30, "preamplifier"); f.wire((x, 68), (x, 80))
    f.wire((56, 80), (176, 80)); f.line(116, 80, 116, 96, "ln", "ahs"); f.dot(116, 80)
    y = 96
    for t, note in (("mixer", "adds the channels"), ("tone controls", "boost or cut"), ("power amplifier", "supplies current"), ("loudspeaker", "makes the sound")):
        block(f, 56, y, 120, 30, t); f.text(186, y + 19, note, "ts", "start")
        if t != "loudspeaker": f.line(116, y + 30, 116, y + 52, "ln", "ahs")
        y += 52
    return f

@fig("boost", r"Two tone controls. A capacitor in series with \(R_F\) boosts the bass; a capacitor across \(R_{in}\) boosts the treble.")
def _():
    f = Fig(310, 280, "Two inverting op-amp circuits. Bass boost: resistor R in to the minus input, and feedback made of resistor R F in series with a capacitor C. Treble boost: capacitor C in parallel with the input resistor R in, and feedback resistor R F.")
    f.text(155, 14, "bass boost", "tl tb")
    f.opamp(180, 90); f.term(20, 78); f.text(20, 69, sub("V", "in")); f.wire((23, 78), (62, 78)); f.res(78, 78); f.wire((94, 78), (154, 78)); f.text(78, 65, sub("R", "in"))
    f.dot(122, 78); f.wire((122, 78), (122, 40), (137, 40)); f.res(153, 40); f.wire((169, 40), (199, 40)); f.cap(202, 40, False); f.wire((205, 40), (232, 40), (232, 90))
    f.text(153, 28, sub("R", "F")); f.text(202, 22, "C")
    f.wire((204, 90), (283, 90)); f.dot(232, 90); f.term(286, 90); f.text(286, 81, sub("V", "out")); f.wire((154, 102), (142, 102), (142, 114)); f.gnd(142, 114)
    f.text(155, 150, "treble boost", "tl tb")
    f.opamp(180, 232); f.term(20, 220); f.text(20, 211, sub("V", "in")); f.wire((23, 220), (62, 220)); f.res(78, 220); f.wire((94, 220), (154, 220)); f.text(78, 240, sub("R", "in"))
    f.dot(45, 220); f.dot(112, 220); f.wire((45, 220), (45, 190), (75, 190)); f.cap(78, 190, False); f.wire((81, 190), (112, 190), (112, 220)); f.text(78, 172, "C")
    f.dot(134, 220); f.wire((134, 220), (134, 180), (160, 180)); f.res(176, 180); f.wire((192, 180), (232, 180), (232, 232)); f.text(176, 168, sub("R", "F"))
    f.wire((204, 232), (283, 232)); f.dot(232, 232); f.term(286, 232); f.text(286, 223, sub("V", "out")); f.wire((154, 244), (142, 244), (142, 256)); f.gnd(142, 256)
    return f

@fig("tone", "The four tone controls, each compared with its flat gain. Every one is 3 dB away from flat at its break frequency.")
def _():
    f = Fig(340, 244, "Gain in decibels, measured from the flat value, against frequency on a logarithmic scale. Bass boost rises as frequency falls below the break frequency and treble boost rises above it. Bass cut falls below the break frequency and treble cut falls above it. At the break frequency each is 3 decibels from flat.")
    X = lambda u: 176 + u * 90; Y = lambda d: 118 - d * 4.2
    f.line(36, 224, 330, 224, "ax", check=False); f.line(36, 8, 36, 224, "ax", check=False)
    f.line(36, Y(0), 330, Y(0), "ln-m thin dash", check=False); f.line(X(0), 14, X(0), 224, "ln-m thin dash", check=False)
    for d, t in ((20, "+20"), (0, "0"), (-20, "−20")): f.line(32, Y(d), 36, Y(d), "ax", check=False); f.text(30, Y(d) + 4, t, "ts", "end")
    up = lambda u: 10 * log10(1 + 10 ** (-2 * u)); top = -log10(sqrt(10 ** 2.4 - 1))
    curve(f, up, top, 1.5, 9, X, Y, "c1 sw2"); curve(f, lambda u: up(-u), -1.5, -top, 9, X, Y, "c1 sw2")
    curve(f, lambda u: -up(u), top, 1.5, 9, X, Y, "c2 sw2 dash"); curve(f, lambda u: -up(-u), -1.5, -top, 9, X, Y, "c2 sw2 dash")
    f.text(92, 24, "bass boost", "tl", "start"); f.text(260, 24, "treble boost", "tl", "end")
    f.text(96, 214, "bass cut", "tl", "start"); f.text(256, 214, "treble cut", "tl", "end")
    for u, t in ((-1, "0.1"), (0, "1"), (1, "10")): f.line(X(u), 224, X(u), 228, "ax", check=False); f.text(X(u), 238, t, "ts")
    f.text(332, 238, 'f / f<tspan class="ts" dy="3">b</tspan>', "ts", "end"); f.text(40, 14, "dB", "ts", "start")
    return f

# ------------------------------------------------------------------ signals
@fig("pulses", "One message sent three ways. PAM changes the height of each pulse, PWM its width and PPM its delay from the start of the slot.")
def _():
    f = Fig(340, 320, "Four traces over eight equal time slots. Top: a sine wave message, sampled at the start of each slot. PAM: a narrow pulse at the start of each slot whose height equals the sample. PWM: pulses of equal height starting at each slot, wide for a large sample and narrow for a small one. PPM: identical narrow pulses, each delayed from the start of its slot by an amount that grows with the sample.")
    m = lambda k: 0.5 + 0.4 * sin(2 * pi * k / 8); X = lambda k: 40 + 36 * k
    for k in range(9): f.line(X(k), 20, X(k), 312, "ln-m thin dash", check=False)
    for y, lab in ((74, "message"), (152, "PAM"), (230, "PWM"), (308, "PPM")):
        f.line(32, y, 334, y, "ax", check=False); f.text(32, y - 56, lab, "tl halo", "start")
    curve(f, m, 0, 8, 12, X, lambda v: 74 - v * 48, "c1 sw2", False)
    for k in range(8): f.dot(X(k), 74 - m(k) * 48)
    def train(y, pulses):
        d = f"M32 {y}"
        for x0, w, h in pulses: d += f"H{n(x0)}V{n(y - h)}h{n(w)}V{y}"
        f.raw(f'<path class="c1 sw2" d="{d}H334"/>')
    train(152, [(X(k), 7, 48 * m(k)) for k in range(8)])
    train(230, [(X(k), 4 + 26 * m(k), 40) for k in range(8)])
    train(308, [(X(k) + 2 + 26 * m(k), 5, 40) for k in range(8)])
    return f

if __name__ == "__main__":
    main()
