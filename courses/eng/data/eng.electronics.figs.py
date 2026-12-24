# data/eng.electronics.figs.py: figures of eng.electronics. Run: py data/eng.electronics.figs.py [name] ["check"]
import sys, os
from math import sin, cos, pi, exp, sqrt, log, atan
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub, subt, FIGS

@fig("junction", "A p–n junction. Forward bias narrows the depletion layer and current flows. Reverse bias widens it, and only a tiny leakage current crosses.")
def _():
    f = Fig(340, 342, "Two p-n junctions. Forward bias: the positive terminal of the battery is joined to the p side, the depletion layer is narrow, holes move right and electrons move left across it, and current flows. Reverse bias: the positive terminal is joined to the n side, the depletion layer is wide and only a tiny leakage current flows.")
    for y, title, half, forward in ((0, "Forward bias: current flows", 16, True), (176, "Reverse bias: almost none", 42, False)):
        f.text(170, y + 14, title, "tl tb")
        x0, x1, top, h = 50, 290, y + 34, 56
        f.box(x0, top, 120 - half, h, "f1 s-ink sw1"); f.box(170 + half, top, 120 - half, h, "f3 s-ink sw1")
        f.box(170 - half, top, 2 * half, h, "fp s-ink sw1")
        f.text(64, top + 14, "p"); f.text(276, top + 14, "n")
        cols = 1 if forward else 3
        for i in range(cols):
            xa = 170 - half + (i + 0.5) * half / cols; xb = 170 + (i + 0.5) * half / cols
            for k in range(3):
                yy = top + 12 + 16 * k
                f.raw(f'<path class="ln thin" d="M{n(xa - 4)} {n(yy)}h8"/><path class="ln thin" d="M{n(xb - 4)} {n(yy)}h8M{n(xb)} {n(yy - 4)}v8"/>')
        xs = (84, 104, 124) if forward else (68, 86, 104)
        for k, xx in enumerate(xs):
            f.raw(f'<circle class="fp s-ink sw1" cx="{xx}" cy="{n(top + 26 + 12 * (k % 2))}" r="3.5"/>')
            f.raw(f'<circle class="fi" cx="{340 - xx}" cy="{n(top + 26 + 12 * (k % 2))}" r="3.5"/>')
        # leads and battery
        by = top + h + 30
        f.wire((x0, top + h / 2), (26, top + h / 2), (26, by), (152, by)); f.wire((188, by), (314, by), (314, top + h / 2), (x1, top + h / 2))
        longx, shortx = (152, 188) if forward else (188, 152)
        f.line(longx, by - 13, longx, by + 13, "ln"); f.line(shortx, by - 7, shortx, by + 7, "ln thick")
        f.line(152, by, 188, by, "ln-m dot")
        f.text(longx + (-9 if forward else 9), by - 10, "+"); f.text(shortx + (9 if forward else -9), by - 10, "−")
        if forward:
            f.line(100, by - 9, 62, by - 9, "c1 sw2", "ahs"); f.text(80, by + 16, "current")
        else:
            f.text(248, by + 16, "leakage only")
    return f

@fig("iv", "Characteristics on true scales. A silicon diode conducts from about 0.7 V, this red LED from about 2 V, and the 5.1 V zener also conducts backwards once the reverse voltage reaches 5.1 V.")
def _():
    f = Fig(340, 262, "Graph of current against voltage from minus 6.5 to plus 3 volts. The silicon diode curve is flat near zero until about 0.6 volts, then rises steeply through 10 milliamps at 0.7 volts. The red LED curve rises steeply near 2 volts. The zener follows the silicon diode when forward, stays near zero in reverse until minus 5.1 volts, then the current falls steeply negative.")
    X = lambda v: 30 + (v + 6.5) * 32; Y = lambda i: 128 - i * 3.6
    f.line(X(-6.5), Y(0), X(2.95), Y(0), "ax", "ahs"); f.line(X(0), 244, X(0), 12, "ax", "ahs")
    for v in (-6, -5, -4, -3, -2, -1, 1, 2):
        f.line(X(v), Y(0) - 3, X(v), Y(0) + 3, "ax", None, False)
        if v != -5: f.text(X(v), Y(0) + 15, str(v).replace("-", "−"), "ts")
    for i in (-30, -20, -10, 10, 20, 30):
        f.line(X(0) - 3, Y(i), X(0) + 3, Y(i), "ax", None, False); f.text(X(0) - 6, Y(i) + 4, str(i).replace("-", "−"), "ts", "end")
    f.text(X(2.95) - 2, Y(0) + 30, "V / V", "tl", "end"); f.text(X(0) - 8, 11, "I / mA", "tl", "end")
    Is = 10 / (exp(0.7 / 0.05) - 1)
    d = [(v / 100, Is * (exp(v / 100 / 0.05) - 1)) for v in (0, 40, 50, 55, 60, 62, 64, 66, 68, 70, 72, 74, 75)]
    f.poly([(X(v), Y(i)) for v, i in d if i <= 30], "c1 sw2")
    d = [(v / 100, 15 * exp((v / 100 - 2.0) / 0.09)) for v in (130, 170, 180, 185, 190, 194, 197, 200, 203, 205, 207)]
    f.poly([(X(v), Y(i)) for v, i in d if i <= 30], "c2 sw2")
    d = [(-v / 100, -5 * exp((v / 100 - 5.1) / 0.1)) for v in (440, 470, 485, 495, 503, 510, 515, 519, 523, 526, 528)]
    f.poly([(X(v), Y(i)) for v, i in d if i >= -30], "c3 sw2")
    f.text(X(0.76), 14, "diode")
    f.text(X(2.05) + 8, 50, "red", "tl", "start"); f.text(X(2.05) + 8, 64, "LED", "tl", "start")
    f.text(X(-5.1) + 14, 222, "zener, 5.1 V", "tl", "start")
    return f

@fig("switches", "Two low-side switches. The load sits between the supply and the switch, and the control signal is measured from 0 V. The MOSFET has a resistor R(G) that holds its gate at 0 V when nothing drives it.")
def _():
    f = Fig(340, 190, "Left: npn transistor switch. The input drives the base through resistor R B, the load connects the supply to the collector, the emitter goes to 0 volts. Right: n-channel MOSFET switch. The input drives the gate, a resistor R G connects the gate to 0 volts, the load connects the supply to the drain and the source goes to 0 volts.")
    # npn
    y = 108
    f.text(85, 14, "npn switch", "tl tb"); f.text(255, 14, "MOSFET switch", "tl tb")
    f.wire((109, 36), (109, 52)); f.line(95, 36, 123, 36, "ln thick"); f.text(130, 40, "+V" + '<tspan class="ts" dy="3">S</tspan>', "tl", "start")
    f.res(109, 68, True); f.text(122, 72, "load", "tl", "start"); f.wire((109, 84), (109, y - 20))
    f.npn(97, y); f.wire((109, y + 20), (109, 158)); f.gnd(109, 158)
    f.res(58, y); f.wire((74, y), (81, y)); f.wire((42, y), (24, y)); f.term(20, y)
    f.text(58, y - 14, sub("R", "B")); f.text(20, y + 22, sub("V", "in"))
    f.text(133, y - 14, "C", "ts"); f.text(133, y + 22, "E", "ts"); f.text(88, y - 9, "B", "ts")
    f.text(84, 182, "0 V", "tl")
    # mosfet
    f.wire((279, 36), (279, 52)); f.line(265, 36, 293, 36, "ln thick"); f.text(300, 40, "+V" + '<tspan class="ts" dy="3">S</tspan>', "tl", "start")
    f.res(279, 68, True); f.text(292, 72, "load", "tl", "start"); f.wire((279, 84), (279, y - 20))
    f.mosfet(267, y); f.wire((279, y + 20), (279, 158)); f.gnd(279, 158)
    f.wire((249, y), (194, y)); f.term(190, y); f.text(190, y - 12, sub("V", "in"))
    f.dot(222, y); f.wire((222, y), (222, 120)); f.res(222, 136, True); f.wire((222, 152), (222, 158)); f.gnd(222, 158)
    f.text(235, 140, sub("R", "G"), "tl", "start")
    f.text(303, y - 14, "D", "ts"); f.text(303, y + 22, "S", "ts"); f.text(252, y - 9, "G", "ts")
    return f

@fig("nightlight", "A night light. In the dark the LDR's resistance rises, the base voltage climbs to 0.7 V, and the transistor lights the LED.")
def _():
    f = Fig(320, 216, "Night light circuit on a 9 volt supply. A 10 kilohm resistor from plus 9 volts and a light dependent resistor to 0 volts form a potential divider. Their junction drives the base of an npn transistor. In the collector, a 330 ohm resistor and an LED connect to plus 9 volts. The emitter goes to 0 volts.")
    f.wire((60, 28), (236, 28)); f.text(250, 32, "+9 V", "tl", "start"); f.term(240, 28)
    f.dot(60, 28); f.wire((60, 28), (60, 48)); f.res(60, 64, True); f.text(47, 68, "10 kΩ", "tl", "end")
    f.wire((60, 80), (60, 132)); f.dot(60, 116); f.res(60, 148, True)
    for off in (-6, 5): f.line(30, 130 + off, 46, 142 + off, "ln thin", "ahs")
    f.text(46, 172, "LDR", "tl", "end"); f.wire((60, 164), (60, 184)); f.gnd(60, 184)
    f.wire((60, 116), (174, 116))
    f.npn(190, 116)
    f.res(202, 52, True); f.text(216, 56, "330 Ω", "tl", "start"); f.dot(202, 28); f.wire((202, 28), (202, 36)); f.wire((202, 68), (202, 76))
    f.diode(202, 82, "d", "led"); f.text(228, 88, "LED", "tl", "start"); f.wire((202, 88), (202, 96))
    f.wire((202, 136), (202, 184)); f.gnd(202, 184)
    f.text(116, 108, "0.7 V when on")
    return f

@fig("flyback", "When the transistor switches off, the coil's current cannot stop at once. It circulates through the diode until it dies away.")
def _():
    f = Fig(320, 200, "Relay coil between plus 12 volts and the collector of an npn transistor, with a diode across the coil, its cathode to plus 12 volts. An arrow loop shows that after switch off, current flows from the bottom of the coil through the diode back to the top of the coil.")
    f.line(120, 26, 236, 26, "ln thick"); f.text(246, 30, "+12 V", "tl", "start")
    f.wire((150, 26), (150, 62)); f.dot(150, 46); f.coil(150, 80); f.wire((150, 98), (150, 130)); f.dot(150, 112)
    f.text(137, 84, "relay coil", "tl", "end")
    f.wire((150, 46), (206, 46), (206, 74)); f.diode(206, 80, "u"); f.wire((206, 86), (206, 112), (150, 112))
    f.text(222, 84, "diode", "tl", "start")
    f.npn(138, 150); f.res(94, 150); f.wire((110, 150), (122, 150)); f.wire((78, 150), (48, 150)); f.term(44, 150)
    f.text(94, 136, sub("R", "B")); f.text(44, 172, sub("V", "in") + '<tspan dy="-3"> = 0</tspan>')
    f.wire((150, 170), (150, 178)); f.gnd(150, 178)
    f.line(166, 100, 195, 100, "c1 sw2", "ahs"); f.line(218, 70, 218, 52, "c1 sw2", "ahs"); f.line(192, 36, 164, 36, "c1 sw2", "ahs")
    return f

@fig("bridge", "The bridge rectifier in each half cycle. A and B are the two ends of the low-voltage a.c. supply. Whichever end is positive, the current goes down through the load.")
def _():
    f = Fig(340, 372, "Bridge rectifier drawn twice. Four diodes in two columns between a positive rail and a negative rail, with the a.c. supply between the middle points A and B and a load resistor between the rails. When A is positive the current flows from A up through D1 to the positive rail, down through the load, along the negative rail and up through D4 to B. When B is positive it flows from B up through D2, down through the load and up through D3 to A.")
    for y0, title, pos in ((0, "Half cycle with A positive", "A"), (190, "Half cycle with B positive", "B")):
        f.text(170, y0 + 14, title, "tl tb")
        top, mid, bot = y0 + 46, y0 + 106, y0 + 160
        f.wire((80, top), (280, top)); f.wire((80, bot), (280, bot))
        for x, name_u, name_l in ((80, "D1", "D3"), (200, "D2", "D4")):
            f.wire((x, top), (x, mid - 36)); f.diode(x, mid - 30, "u"); f.wire((x, mid - 24), (x, mid + 21)); f.diode(x, mid + 27, "u"); f.wire((x, mid + 33), (x, bot))
            f.dot(x, mid)
            dx = 22 if x == 80 else -22
            f.text(x + dx, mid - 27, name_u); f.text(x + dx, mid + 30, name_l)
        f.dot(200, top); f.dot(200, bot)
        f.wire((80, mid), (126, mid)); f.ac(140, mid); f.wire((154, mid), (200, mid))
        f.text(96, mid - 8, "A"); f.text(184, mid - 8, "B")
        f.wire((280, top), (280, mid - 16)); f.res(280, mid, True); f.wire((280, mid + 16), (280, bot)); f.text(268, mid + 4, "load", "tl", "end")
        f.text(296, top + 4, "+", "tl", "start"); f.text(296, bot + 4, "−", "tl", "start")
        a = "c1 sw2"
        xu, xl = (66, 214) if pos == "A" else (214, 66)
        f.line(xu, mid - 20, xu, mid - 44, a, "ahs"); f.line(xl, mid + 46, xl, mid + 22, a, "ahs")
        f.line(222, top - 9, 258, top - 9, a, "ahs"); f.line(297, mid - 14, 297, mid + 18, a, "ahs")
        f.line(258, bot + 9, 222, bot + 9, a, "ahs")
    return f

def ripple_wave(vrms=12.0, C=2200e-6, I=0.5, f0=50.0, drop=1.4, t_end=0.045, dt=5e-6):
    vp = vrms * sqrt(2); v = 0.0; out = []
    for k in range(int(round(t_end / dt)) + 1):
        t = k * dt; r = max(0.0, abs(vp * sin(2 * pi * f0 * t)) - drop)
        v = max(r, v - I * dt / C); out.append((t, r, v))
    return out

@fig("ripple", "Computed for a 12 V rms bridge supply, 2200 µF and a steady 0.5 A load. The capacitor tops up near each peak and supplies the load in between.")
def _():
    f = Fig(340, 206, "Graph of voltage against time from 0 to 30 milliseconds. The dashed rectified wave reaches 15.6 volts every 10 milliseconds. The solid capacitor voltage falls gently from 15.6 volts to about 13.6 volts between peaks, a ripple of about 1.9 volts.")
    w = ripple_wave()
    X = lambda t: 36 + (t - 0.005) * 1000 * 10.6; Y = lambda v: 170 - v * 8.4
    f.line(36, 170, 326, 170, "ax", "ahs"); f.line(36, 170, 36, 14, "ax", "ahs")
    for v in (5, 10, 15): f.line(33, Y(v), 36, Y(v), "ax", None, False); f.text(30, Y(v) + 4, str(v), "ts", "end")
    for ms in (5, 10, 15, 20, 25, 30): f.line(X(ms / 1000), 170, X(ms / 1000), 173, "ax", None, False); f.text(X(ms / 1000), 186, str(ms), "ts")
    f.text(42, 16, "V / V", "tl", "start"); f.text(326, 201, "t / ms", "tl", "end")
    sel = [p for p in w if 0.005 <= p[0] <= 0.032]
    f.poly([(X(t), Y(r)) for t, r, v in sel[::100]], "ln-m thin dash", False, False)
    f.poly([(X(t), Y(v)) for t, r, v in sel[::100]], "c1 sw2", False, False)
    vmax = max(v for t, r, v in sel); vmin = min(v for t, r, v in sel)
    f.line(X(0.005), Y(vmax), X(0.0315), Y(vmax), "ln-m thin dash", None, False); f.line(X(0.005), Y(vmin), X(0.0315), Y(vmin), "ln-m thin dash", None, False)
    f.text(186, Y(vmax) - 9, f"ripple {vmax - vmin:.1f} V, from {vmax:.1f} to {vmin:.1f}")
    return f

@fig("zener", "A zener regulator. The series resistor R drops the spare voltage. The current through R splits between the zener and the load.")
def _():
    f = Fig(330, 164, "Zener regulator. The unregulated input V in feeds a series resistor R. After it, a zener diode, cathode upwards, and the load resistor are connected in parallel down to 0 volts. Currents are labelled I R through the resistor, I Z down through the zener and I L down through the load.")
    f.term(30, 46); f.wire((34, 46), (84, 46)); f.res(100, 46); f.wire((116, 46), (270, 46), (270, 74))
    f.dot(180, 46); f.wire((180, 46), (180, 84)); f.diode(180, 90, "u", "zener"); f.wire((180, 96), (180, 136))
    f.res(270, 90, True); f.wire((270, 106), (270, 136)); f.wire((34, 136), (270, 136)); f.term(30, 136); f.dot(180, 136); f.gnd(180, 136)
    f.text(30, 34, sub("V", "in")); f.text(100, 32, "R"); f.text(165, 94, "zener", "tl", "end"); f.text(256, 94, "load", "tl", "end")
    f.line(46, 36, 72, 36, "c1 sw2", "ahs"); f.text(59, 24, sub("I", "R"))
    f.line(190, 60, 190, 76, "c1 sw2", "ahs"); f.text(196, 70, sub("I", "Z"), "tl", "start")
    f.line(280, 54, 280, 70, "c1 sw2", "ahs"); f.text(286, 66, sub("I", "L"), "tl", "start")
    f.text(225, 34, sub("V", "Z"))
    return f

@fig("series", "A series regulator. The zener fixes the base voltage, and the emitter follows it 0.7 V lower. The transistor, not the zener, carries the load current.")
def _():
    f = Fig(330, 176, "Series voltage regulator. The input V in feeds the collector of an npn transistor, and through a resistor R also its base. A zener diode connects the base to 0 volts. The emitter is the output, V L, with the load from the output to 0 volts.")
    f.term(26, 42); f.wire((30, 42), (178, 42)); f.dot(96, 42)
    # pass transistor drawn with collector on the left and emitter on the right
    f.line(176, 56, 200, 56, "ln thick"); f.line(188, 56, 188, 80)
    f.poly([(182, 56), (178, 50), (178, 42)]); f.poly([(194, 56), (210, 42), (270, 42)]); f.line(196, 54, 206, 45.5, "ln", "ahs", False)
    f.wire((96, 42), (96, 64)); f.res(96, 80, True); f.wire((96, 96), (188, 96), (188, 80)); f.dot(96, 96)
    f.wire((96, 96), (96, 108)); f.diode(96, 114, "u", "zener"); f.wire((96, 120), (96, 148))
    f.res(270, 92, True); f.wire((270, 42), (270, 76)); f.wire((270, 108), (270, 148)); f.wire((30, 148), (270, 148)); f.term(26, 148); f.dot(96, 148); f.gnd(96, 148)
    f.dot(270, 42); f.wire((270, 42), (298, 42)); f.term(302, 42)
    f.text(30, 30, sub("V", "in")); f.text(302, 30, sub("V", "L")); f.text(82, 84, "R", "tl", "end"); f.text(82, 118, "zener", "tl", "end")
    f.text(256, 96, "load", "tl", "end"); f.text(152, 112, sub("V", "Z"))
    return f

@fig("latch", "A thyristor latch. A short press sends a gate pulse; the buzzer then stays on until the reset switch breaks the current.")
def _():
    f = Fig(320, 190, "Thyristor alarm. From plus 9 volts, a normally closed reset switch and a buzzer in series lead to the anode of a thyristor whose cathode is at 0 volts. A push switch and a gate resistor R G connect plus 9 volts to the gate.")
    f.line(56, 24, 244, 24, "ln thick"); f.text(252, 28, "+9 V", "tl", "start")
    f.wire((220, 24), (220, 36)); f.term(220, 39); f.term(220, 57); f.line(216.6, 37, 216.6, 59, "ln thick"); f.wire((220, 60), (220, 68))
    f.text(232, 52, "reset", "tl", "start")
    f.box(206, 68, 28, 26, "f1 s-ink sw1"); f.text(244, 85, "buzzer", "tl", "start"); f.wire((220, 94), (220, 118))
    f.diode(220, 124, "d"); f.wire((220, 130), (220, 164)); f.gnd(220, 164)
    f.wire((216, 130), (190, 150), (150, 150))
    f.res(134, 150); f.wire((118, 150), (80, 150), (80, 100)); f.term(80, 97); f.term(80, 75); f.line(72, 74, 72, 98, "ln"); f.line(62, 86, 72, 86, "ln")
    f.wire((80, 72), (80, 24)); f.dot(80, 24)
    f.text(56, 72, "press", "tl", "end"); f.text(134, 138, sub("R", "G")); f.text(184, 168, "gate"); f.text(232, 128, "thyristor", "tl", "start")
    return f

@fig("phase", "Phase control with a triac, here delayed by 60° in every half cycle. The load receives only the part of each half cycle after the gate fires.")
def _():
    f = Fig(340, 190, "Voltage against angle over one and a half cycles. The dashed curve is the sine supply. The solid load voltage is zero from 0 to 60 degrees, follows the sine from 60 to 180 degrees, is zero from 180 to 240 degrees, follows the negative half from 240 to 360 degrees, and repeats.")
    X = lambda a: 30 + a * 0.55; Y = lambda v: 92 - v * 62
    f.line(30, 92, 334, 92, "ax", "ahs"); f.line(30, 164, 30, 16, "ax", "ahs")
    f.text(36, 14, "voltage", "tl", "start"); f.text(334, 184, "angle", "tl", "end")
    A = [k * 10 for k in range(55)]
    f.poly([(X(a), Y(sin(a * pi / 180))) for a in A], "ln-m thin dash", False, False)
    seg = []
    for h in (0, 180, 360):
        seg += [(X(h), Y(0)), (X(h + 60), Y(0))] + [(X(a), Y(sin(a * pi / 180))) for a in range(h + 60, h + 181, 10)]
    f.poly(seg, "c1 sw2", False, False)
    for a in (60, 180, 360): f.text(X(a), 184, f"{a}°", "ts")
    for a in (60, 180, 360): f.line(X(a), 167, X(a), 172, "ax", None, False)
    f.line(X(0), 156, X(60), 156, "ln-m thin", None, False); f.line(X(0), 151, X(0), 161, "ln-m thin", None, False); f.line(X(60), 151, X(60), 161, "ln-m thin", None, False)
    f.text(X(60) + 8, 160, "delay α", "tl", "start")
    return f

@fig("pushpull", "A push–pull output stage. The npn transistor supplies current to the load on positive half cycles; the pnp takes it on negative ones.")
def _():
    f = Fig(320, 210, "Push-pull stage. An npn transistor with its collector at plus V and a pnp transistor with its collector at minus V have their emitters joined. Both bases are joined to the input. The load connects the joined emitters to 0 volts.")
    f.line(136, 22, 188, 22, "ln thick"); f.text(196, 26, "+V", "tl", "start")
    f.wire((162, 22), (162, 46)); f.npn(150, 66); f.npn(150, 144, pnp=True)
    f.wire((162, 86), (162, 124)); f.dot(162, 105); f.wire((162, 164), (162, 188)); f.line(136, 188, 188, 188, "ln thick"); f.text(196, 192, "−V", "tl", "start")
    f.wire((134, 66), (100, 66), (100, 144), (134, 144)); f.dot(100, 105); f.wire((100, 105), (44, 105)); f.term(40, 105); f.text(40, 92, "input")
    f.wire((162, 105), (256, 105), (256, 126)); f.res(256, 142, True); f.wire((256, 158), (256, 168)); f.gnd(256, 168)
    f.text(242, 146, "load", "tl", "end"); f.text(214, 96, "output"); f.text(184, 60, "npn", "tl", "start"); f.text(184, 154, "pnp", "tl", "start")
    return f

@fig("crossover", "Crossover distortion. Neither transistor conducts while the input is within 0.7 V of zero, so the output (solid) is flat there.")
def _():
    f = Fig(340, 196, "Two cycles of a 3 volt sine input, dashed, and the output of an unbiased push-pull stage, solid. The output is the input moved 0.7 volts towards zero, and it stays at zero while the input is between minus 0.7 and plus 0.7 volts.")
    X = lambda a: 30 + a * 0.41; Y = lambda v: 98 - v * 24
    f.line(30, 98, 334, 98, "ax", "ahs"); f.line(30, 184, 30, 14, "ax", "ahs")
    for v in (-3, -0.7, 0.7, 3): f.line(27, Y(v), 30, Y(v), "ax", None, False)
    for v, t in ((-3, "−3"), (3, "3"), (0.7, "0.7"), (-0.7, "−0.7")): f.text(25, Y(v) + (2 if v == 0.7 else 7 if v == -0.7 else 4), t, "ts", "end")
    f.line(30, Y(0.7), 326, Y(0.7), "ln-m thin dot", None, False); f.line(30, Y(-0.7), 326, Y(-0.7), "ln-m thin dot", None, False)
    A = list(range(0, 721, 10))
    vin = lambda a: 3 * sin(a * pi / 180)
    out = lambda v: v - 0.7 if v > 0.7 else v + 0.7 if v < -0.7 else 0.0
    f.poly([(X(a), Y(vin(a))) for a in A], "ln-m thin dash", False, False)
    f.poly([(X(a), Y(out(vin(a)))) for a in A], "c1 sw2", False, False)
    f.text(36, 14, "V / V", "tl", "start"); f.text(122, 22, "input, dashed", "tl", "start"); f.text(230, 180, "output, solid", "tl")
    return f

if __name__ == "__main__": main()
