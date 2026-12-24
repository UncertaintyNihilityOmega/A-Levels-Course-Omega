# data/eng.opamps.figs.py: figures of eng.opamps. Run: py data/eng.opamps.figs.py [name] ["check"]
import sys, os
from math import sin, pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub

def term(f, x, y, label, side="above"):
    f.term(x, y)
    if side == "above": f.text(x, y - 9, label)
    else: f.text(x, y + 20, label)

def output(f, x0, y, x1, label="V" + '<tspan class="ts" dy="3">out</tspan>'):
    f.wire((x0, y), (x1 - 3, y)); f.term(x1, y); f.text(x1, y - 9, label)

@fig("inverting", "Inverting amplifier. The input current flows on through the feedback resistor, and the − input stays at 0 V.")
def _():
    f = Fig(280, 140, "Inverting amplifier. V in connects through resistor R in to the minus input. A feedback resistor R F connects the output to the minus input. The plus input is connected to 0 volts.")
    f.opamp(160, 80)
    term(f, 24, 68, sub("V", "in")); f.wire((28, 68), (54, 68)); f.res(70, 68); f.wire((86, 68), (134, 68)); f.text(70, 55, sub("R", "in"))
    f.dot(110, 68); f.wire((110, 68), (110, 26), (154, 26)); f.res(170, 26); f.wire((186, 26), (212, 26), (212, 80)); f.text(170, 13, sub("R", "F"))
    f.dot(212, 80); output(f, 184, 80, 254)
    f.wire((134, 92), (122, 92), (122, 110)); f.gnd(122, 110)
    return f

@fig("noninverting", "Non-inverting amplifier. The − input receives a fraction of the output from the divider R(F) over R(1).")
def _():
    f = Fig(280, 196, "Non-inverting amplifier. V in connects directly to the plus input. The output is divided by resistors R F and R 1 down to 0 volts, and the junction of the two resistors connects to the minus input.")
    f.opamp(160, 60, plus_top=True)
    term(f, 24, 48, sub("V", "in")); f.wire((28, 48), (134, 48))
    f.dot(212, 60); output(f, 184, 60, 254)
    f.wire((212, 60), (212, 108), (186, 108)); f.res(170, 108); f.text(170, 96, sub("R", "F"))
    f.wire((154, 108), (110, 108)); f.wire((134, 72), (110, 72), (110, 108)); f.dot(110, 108)
    f.wire((110, 108), (110, 124)); f.res(110, 140, True); f.text(96, 144, sub("R", "1"), "tl", "end"); f.wire((110, 156), (110, 170)); f.gnd(110, 170)
    return f

@fig("follower", "Voltage follower. All of the output is fed back, so the output equals the input.")
def _():
    f = Fig(280, 120, "Voltage follower. V in connects to the plus input and the output is connected straight back to the minus input.")
    f.opamp(160, 56, plus_top=True)
    term(f, 24, 44, sub("V", "in")); f.wire((28, 44), (134, 44))
    f.dot(212, 56); output(f, 184, 56, 254)
    f.wire((212, 56), (212, 100), (112, 100), (112, 68), (134, 68))
    return f

@fig("summing", "Summing amplifier with three inputs. The − input is held at 0 V, so each input current depends only on its own voltage.")
def _():
    f = Fig(280, 160, "Summing amplifier. Three inputs V 1, V 2 and V 3 connect through resistors R 1, R 2 and R 3 to the minus input. A feedback resistor R F connects the output to the minus input. The plus input is at 0 volts.")
    f.opamp(170, 80)
    for y, k in ((34, "1"), (68, "2"), (102, "3")):
        f.term(36, y); f.text(26, y + 4, sub("V", k), "tl", "end"); f.wire((40, y), (64, y)); f.res(80, y); f.wire((96, y), (118, y)); f.text(80, y - 13, sub("R", k))
    f.wire((118, 16), (118, 102)); f.dot(118, 34); f.dot(118, 68); f.wire((118, 68), (144, 68))
    f.wire((118, 16), (164, 16)); f.res(180, 16); f.wire((196, 16), (222, 16), (222, 80)); f.text(212, 36, sub("R", "F"), "tl", "end")
    f.dot(222, 80); output(f, 194, 80, 260)
    f.wire((144, 92), (132, 92), (132, 122)); f.gnd(132, 122)
    return f

@fig("difference", "Difference amplifier. With matched pairs of resistors, only the difference between the two inputs is amplified.")
def _():
    f = Fig(280, 186, "Difference amplifier. V 1 connects through resistor R 1 to the minus input, with R F from the output to the minus input. V 2 connects through an equal resistor R 1 to the plus input, with an equal R F from the plus input to 0 volts.")
    f.opamp(170, 80)
    f.term(34, 68); f.text(24, 72, sub("V", "1"), "tl", "end"); f.wire((38, 68), (62, 68)); f.res(78, 68); f.wire((94, 68), (144, 68)); f.text(78, 56, sub("R", "1"))
    f.term(34, 92); f.text(24, 96, sub("V", "2"), "tl", "end"); f.wire((38, 92), (62, 92)); f.res(78, 92); f.wire((94, 92), (144, 92)); f.text(78, 112, sub("R", "1"))
    f.dot(120, 68); f.wire((120, 68), (120, 26), (164, 26)); f.res(180, 26); f.wire((196, 26), (222, 26), (222, 80)); f.text(180, 13, sub("R", "F"))
    f.dot(222, 80); output(f, 194, 80, 260)
    f.dot(120, 92); f.wire((120, 92), (120, 120)); f.res(120, 136, True); f.text(134, 140, sub("R", "F"), "tl", "start"); f.wire((120, 152), (120, 164)); f.gnd(120, 164)
    return f

@fig("comparator", "A fridge alarm. The − input follows the thermistor divider and the + input is a fixed 4.5 V. The op-amp runs from ±9 V.")
def _():
    f = Fig(330, 250, "Comparator fridge alarm. A plus 9 volt rail feeds two dividers to 0 volts. Left: a 22 kilohm resistor above a thermistor, its junction joined to the minus input. Middle: two 10 kilohm resistors, their junction, 4.5 volts, joined to the plus input. The output drives a silicon diode, a 470 ohm resistor and a red LED to 0 volts.")
    f.line(40, 24, 160, 24, "ln thick"); f.text(168, 28, "+9 V", "tl", "start")
    f.wire((56, 24), (56, 44)); f.res(56, 60, True); f.text(43, 64, "22k", "tl", "end"); f.wire((56, 76), (56, 148)); f.res(56, 164, True); f.wire((56, 180), (56, 192)); f.gnd(56, 192)
    f.line(40, 176, 72, 152, "ln"); f.text(32, 202, "th", "ts")
    f.wire((128, 24), (128, 44)); f.res(128, 60, True); f.text(115, 64, "10k", "tl", "end"); f.wire((128, 76), (128, 140)); f.res(128, 156, True); f.text(115, 160, "10k", "tl", "end"); f.wire((128, 172), (128, 192)); f.gnd(128, 192)
    f.opamp(224, 100, plus_top=False)
    f.dot(56, 88); f.wire((56, 88), (198, 88)); f.dot(128, 112); f.wire((128, 112), (198, 112))
    f.text(96, 80, "V" + '<tspan class="ts" dy="3">th</tspan>'); f.text(162, 128, "4.5 V")
    f.wire((248, 100), (282, 100)); f.term(286, 100); f.text(290, 90, sub("V", "out")); f.dot(266, 100)
    f.wire((266, 100), (266, 114)); f.diode(266, 120, "d"); f.wire((266, 126), (266, 134)); f.res(266, 150, True); f.text(280, 154, "470 Ω", "tl", "start")
    f.wire((266, 166), (266, 182)); f.diode(266, 188, "d", "led"); f.wire((266, 194), (266, 206)); f.gnd(266, 206); f.text(292, 196, "LED", "tl", "start")
    return f

@fig("bridge", "A quarter bridge. One arm is a strain gauge, and the output is the small difference between the two midpoint voltages.")
def _():
    f = Fig(280, 210, "Wheatstone bridge supplied by V s. Left column: two equal resistors R. Right column: a resistor R above a strain gauge of resistance R plus delta R. The midpoints of the two columns are the outputs V 1 on the left and V 2 on the right.")
    f.line(60, 26, 220, 26, "ln thick"); f.text(232, 30, sub("V", "s"), "tl", "start"); f.line(60, 188, 220, 188, "ln thick"); f.text(232, 192, "0 V", "tl", "start")
    for x in (90, 190):
        f.wire((x, 26), (x, 48)); f.res(x, 64, True); f.wire((x, 80), (x, 134)); f.res(x, 150, True); f.wire((x, 166), (x, 188)); f.dot(x, 26); f.dot(x, 188); f.dot(x, 106)
    f.line(174, 164, 206, 136, "ln", "ahs")
    f.text(76, 68, "R", "tl", "end"); f.text(76, 154, "R", "tl", "end"); f.text(204, 68, "R", "tl", "start"); f.text(212, 154, "gauge", "tl", "start")
    f.wire((90, 106), (126, 106)); f.term(130, 106); f.wire((190, 106), (156, 106)); f.term(152, 106)
    f.text(130, 96, sub("V", "1")); f.text(152, 96, sub("V", "2")); f.text(216, 172, "R + ΔR", "tl", "start")
    return f

@fig("inamp", "Instrumentation amplifier. Two non-inverting amplifiers share one gain resistor R(G), and a difference amplifier follows.")
def _():
    f = Fig(340, 246, "Instrumentation amplifier. Input V 1 drives the plus input of op-amp A 1 and input V 2 drives the plus input of op-amp A 2. Their outputs are joined by a chain of resistors R, R G and R, and each minus input connects to one end of R G. A third op-amp A 3, wired as a difference amplifier with resistors R 2 and R 3, subtracts the two outputs.")
    f.opamp(80, 50, plus_top=True); f.opamp(80, 190, plus_top=False); f.opamp(270, 120, plus_top=False)
    term(f, 22, 38, sub("V", "1")); f.wire((26, 38), (54, 38)); f.term(22, 202); f.text(22, 222, sub("V", "2")); f.wire((26, 202), (54, 202))
    f.wire((104, 50), (130, 50)); f.wire((104, 190), (130, 190)); f.dot(130, 50); f.dot(130, 190)
    f.wire((130, 50), (130, 61)); f.res(130, 77, True); f.wire((130, 93), (130, 104)); f.res(130, 120, True); f.wire((130, 136), (130, 147)); f.res(130, 163, True); f.wire((130, 179), (130, 190))
    f.wire((54, 62), (44, 62), (44, 104), (130, 104)); f.dot(130, 104); f.wire((54, 178), (44, 178), (44, 136), (130, 136)); f.dot(130, 136)
    f.text(143, 81, "R", "tl", "start"); f.text(143, 124, sub("R", "G"), "tl", "start"); f.text(143, 167, "R", "tl", "start")
    f.wire((130, 50), (164, 50)); f.res(180, 50); f.wire((196, 50), (220, 50), (220, 108), (244, 108)); f.text(180, 37, sub("R", "2"))
    f.wire((130, 190), (164, 190)); f.res(180, 190); f.wire((196, 190), (220, 190), (220, 132), (244, 132)); f.text(180, 210, sub("R", "2"))
    f.dot(220, 80); f.wire((220, 80), (244, 80)); f.res(260, 80); f.wire((276, 80), (312, 80), (312, 120)); f.text(260, 67, sub("R", "3"))
    f.dot(220, 164); f.wire((220, 164), (244, 164)); f.res(260, 164); f.wire((276, 164), (300, 164), (300, 176)); f.gnd(300, 176); f.text(260, 186, sub("R", "3"))
    f.dot(312, 120); f.wire((294, 120), (325, 120)); f.term(328, 120); f.text(324, 140, sub("V", "out"))
    f.text(80, 20, "A1"); f.text(80, 232, "A2"); f.text(266, 124, "A3")
    return f

@fig("clip", "A gain of 10 on a 1.2 V peak input asks for 12 V peaks. With ±9 V supplies the output flattens at ±9 V.")
def _():
    f = Fig(340, 196, "Graph of voltage against time over two cycles. The small dashed sine of 1.2 volts is the input. A large dashed sine of 12 volts is the output asked for. The solid output follows it only up to plus or minus 9 volts and is flat beyond.")
    X = lambda a: 30 + a * 0.41; Y = lambda v: 98 - v * 6.5
    f.line(30, 98, 334, 98, "ax", "ahs"); f.line(30, 186, 30, 12, "ax", "ahs")
    for v in (-9, 9): f.line(30, Y(v), 326, Y(v), "ln-m thin dot", None, False); f.text(25, Y(v) + 4, "+9" if v > 0 else "−9", "ts", "end")
    for v in (-12, 12): f.line(27, Y(v), 30, Y(v), "ax", None, False); f.text(25, Y(v) + 4, "+12" if v > 0 else "−12", "ts", "end")
    A = list(range(0, 721, 10))
    f.poly([(X(a), Y(12 * sin(a * pi / 180))) for a in A], "ln-m thin dash", False, False)
    f.poly([(X(a), Y(1.2 * sin(a * pi / 180))) for a in A], "c2", False, False)
    f.poly([(X(a), Y(max(-9, min(9, 12 * sin(a * pi / 180))))) for a in A], "c1 sw2", False, False)
    f.text(36, 14, "V / V", "tl", "start"); f.text(334, 192, "time", "tl", "end")
    f.text(80, 22, "asked for, dashed", "tl", "start"); f.text(176, 176, "output, solid", "tl", "start"); f.text(322, 86, "input", "tl", "end")
    return f

@fig("schmitt", "An inverting Schmitt trigger. The + input takes a fraction of the output, so the switching point moves when the output switches.")
def _():
    f = Fig(280, 196, "Inverting Schmitt trigger. V in connects to the minus input. The output is divided by R F and R 1 down to 0 volts, and the junction connects to the plus input.")
    f.opamp(160, 60)
    term(f, 24, 48, sub("V", "in")); f.wire((28, 48), (134, 48))
    f.dot(212, 60); output(f, 184, 60, 254)
    f.wire((212, 60), (212, 108), (186, 108)); f.res(170, 108); f.text(170, 96, sub("R", "F"))
    f.wire((154, 108), (110, 108)); f.wire((134, 72), (110, 72), (110, 108)); f.dot(110, 108)
    f.wire((110, 108), (110, 124)); f.res(110, 140, True); f.text(96, 144, sub("R", "1"), "tl", "end"); f.wire((110, 156), (110, 170)); f.gnd(110, 170)
    return f

@fig("loop", "The transfer loop of the inverting Schmitt trigger. Follow the arrows: rising input switches at the upper threshold, falling input at the lower one.")
def _():
    f = Fig(330, 210, "Output voltage against input voltage. With the input low the output is at plus V S. As the input rises the output stays there until the upper threshold V UT, then drops to minus V S. As the input falls it stays at minus V S until the lower threshold V LT, then rises back to plus V S.")
    X = lambda v: 165 + v * 62; Y = lambda o: 105 - o * 7.4
    f.line(14, 105, 316, 105, "ax", "ahs"); f.line(165, 200, 165, 12, "ax", "ahs")
    vl, vu = -1.0, 1.0
    f.line(X(-2.3), Y(9), X(vu), Y(9), "c1 sw2"); f.line(X(vu), Y(9), X(vu), Y(-9), "c1 sw2")
    f.line(X(vu), Y(-9) , X(2.3), Y(-9), "c1 sw2"); f.line(X(vl), Y(-9), X(vu), Y(-9), "c1 sw2"); f.line(X(vl), Y(-9), X(vl), Y(9), "c1 sw2")
    f.line(X(-1.9), Y(9) - 9, X(-1.3), Y(9) - 9, "c1 sw2", "ahs"); f.line(X(vu) + 9, Y(5), X(vu) + 9, Y(1.5), "c1 sw2", "ahs")
    f.line(X(1.9), Y(-9) + 9, X(1.3), Y(-9) + 9, "c1 sw2", "ahs"); f.line(X(vl) - 9, Y(-5), X(vl) - 9, Y(-1.5), "c1 sw2", "ahs")
    f.text(X(0) + 9, Y(9) - 8, "+V" + '<tspan class="ts" dy="3">S</tspan>', "tl", "start"); f.text(X(0) - 9, Y(-9) + 16, "−V" + '<tspan class="ts" dy="3">S</tspan>', "tl", "end")
    f.text(X(vl), 119, sub("V", "LT"), "tl", "start") if False else None
    f.text(X(vl) + 6, 120, sub("V", "LT"), "tl", "start"); f.text(X(vu) - 6, 120, sub("V", "UT"), "tl", "end")
    f.text(316, 122, sub("V", "in"), "tl", "end"); f.text(174, 14, sub("V", "out"), "tl", "start")
    return f

@fig("rc", "First-order RC filters. The output is taken across the capacitor in the low-pass filter and across the resistor in the high-pass filter.")
def _():
    f = Fig(340, 140, "Two passive filters. Low-pass: resistor R in series from V in to the output, capacitor C from the output to 0 volts. High-pass: capacitor C in series from V in to the output, resistor R from the output to 0 volts.")
    f.text(85, 14, "low-pass", "tl tb"); f.text(255, 14, "high-pass", "tl tb")
    y = 56
    for x0, low in ((0, True), (170, False)):
        term(f, x0 + 20, y, sub("V", "in")); f.term(x0 + 150, y); f.text(x0 + 150, y - 9, sub("V", "out"))
        if low:
            f.wire((x0 + 24, y), (x0 + 54, y)); f.res(x0 + 70, y); f.wire((x0 + 86, y), (x0 + 147, y)); f.text(x0 + 70, y - 12, "R")
            f.wire((x0 + 110, y), (x0 + 110, 83)); f.cap(x0 + 110, 86); f.wire((x0 + 110, 89), (x0 + 110, 112)); f.text(x0 + 126, 90, "C", "tl", "start")
        else:
            f.wire((x0 + 24, y), (x0 + 67, y)); f.cap(x0 + 70, y, False); f.wire((x0 + 73, y), (x0 + 147, y)); f.text(x0 + 70, y - 16, "C")
            f.wire((x0 + 110, y), (x0 + 110, 70)); f.res(x0 + 110, 86, True); f.wire((x0 + 110, 102), (x0 + 110, 112)); f.text(x0 + 124, 90, "R", "tl", "start")
        f.dot(x0 + 110, y); f.gnd(x0 + 110, 112)
    return f

def active(f, dy, low):
    f.opamp(180, dy + 80)
    term(f, 20, dy + 68, sub("V", "in")); f.dot(220 + 12, dy + 80); output(f, 204, dy + 80, 286)
    f.wire((154, dy + 92), (142, dy + 92), (142, dy + 108)); f.gnd(142, dy + 108)
    if low:
        f.wire((24, dy + 68), (62, dy + 68)); f.res(78, dy + 68); f.wire((94, dy + 68), (154, dy + 68)); f.text(78, dy + 55, sub("R", "in"))
    else:
        f.wire((24, dy + 68), (47, dy + 68)); f.cap(50, dy + 68, False); f.wire((53, dy + 68), (68, dy + 68)); f.res(84, dy + 68); f.wire((100, dy + 68), (154, dy + 68))
        f.text(50, dy + 52, "C"); f.text(84, dy + 55, sub("R", "in"))
    y = dy + (23 if low else 30)   # the low-pass resistor is lifted clear of the capacitor plates
    f.dot(122, dy + 68); f.wire((122, dy + 68), (122, y), (174, y)); f.res(190, y); f.wire((206, y), (232, y), (232, dy + 80))
    if low:
        f.dot(122, dy + 44); f.dot(232, dy + 44); f.wire((122, dy + 44), (187, dy + 44)); f.cap(190, dy + 44, False); f.wire((193, dy + 44), (232, dy + 44))
        f.text(220, dy + 16, sub("R", "F")); f.text(204, dy + 60, "C")
    else:
        f.text(190, dy + 18, sub("R", "F"))

@fig("active", "First-order active filters. A capacitor across R(F) makes a low-pass filter; a capacitor in series with R(in) makes a high-pass filter.")
def _():
    f = Fig(310, 275, "Two inverting amplifiers. Low-pass: a capacitor C is connected across the feedback resistor R F. High-pass: a capacitor C is in series with the input resistor R in.")
    f.text(155, 14, "low-pass", "tl tb"); active(f, 14, True)
    f.text(155, 152, "high-pass", "tl tb"); active(f, 151, False)
    return f

def hcoil(f, x, y):
    f.raw(f'<path class="ln sw2" d="M{n(x - 18)} {n(y)}a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0a4.5 4.5 0 0 1 9 0"/>')
    f.segs.append((x - 18, y - 4, x + 18, y - 4))

@fig("tuned", "A tuned amplifier. The feedback is a parallel LC circuit; r(L) is the resistance of the coil's wire.")
def _():
    f = Fig(310, 170, "Inverting amplifier with input resistor R in. The feedback from output to minus input is a capacitor C in parallel with a branch containing an inductor L in series with its resistance r L. The plus input is at 0 volts.")
    f.opamp(180, 116)
    term(f, 20, 104, sub("V", "in")); f.wire((24, 104), (62, 104)); f.res(78, 104); f.wire((94, 104), (154, 104)); f.text(78, 91, sub("R", "in"))
    f.dot(232, 116); output(f, 204, 116, 286)
    f.wire((154, 128), (142, 128), (142, 144)); f.gnd(142, 144)
    f.dot(122, 104); f.wire((122, 104), (122, 26), (174, 26)); f.cap(177, 26, False); f.wire((180, 26), (232, 26), (232, 116))
    f.dot(122, 62); f.wire((122, 62), (133, 62)); f.res(149, 62); f.wire((165, 62), (174, 62)); hcoil(f, 192, 62); f.wire((210, 62), (232, 62)); f.dot(232, 62)
    f.text(177, 11, "C"); f.text(149, 80, sub("r", "L")); f.text(192, 80, "L")
    return f

if __name__ == "__main__": main()
