# data/eng.problems2.figs.py: draws the figures of eng.problems2 and checks the labels.
# Run: py data/eng.problems2.figs.py [name ...]   (prints label clashes, then the named SVGs)
import sys, os, importlib.util
sys.stdout.reconfigure(encoding="utf-8")
def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(os.path.abspath(__file__)), file))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
P = load("p1figs", "eng.problems.figs.py")
Fig, rect, dim, circle = P.Fig, P.rect, P.dim, P.circle
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d
def wire(f, *pts):
    for i in range(len(pts) - 1): f.line(*pts[i], *pts[i + 1])
def res_v(f, x, y0, y1):  # IEC resistor, vertical, leads from y0 to y1
    m = (y0 + y1) / 2; wire(f, (x, y0), (x, m - 16)); wire(f, (x, m + 16), (x, y1)); rect(f, x - 6, m - 16, 12, 32, "fp s-ink sw1")
def res_h(f, x0, x1, y):
    m = (x0 + x1) / 2; wire(f, (x0, y), (m - 16, y)); wire(f, (m + 16, y), (x1, y)); rect(f, m - 16, y - 6, 32, 12, "fp s-ink sw1")
def cap_v(f, x, y0, y1):
    m = (y0 + y1) / 2; wire(f, (x, y0), (x, m - 4)); wire(f, (x, m + 4), (x, y1)); f.line(x - 12, m - 4, x + 12, m - 4, "ln sw2"); f.line(x - 12, m + 4, x + 12, m + 4, "ln sw2")
def node(f, x, y, c="fi"): circle(f, x, y, 3, c, False)
def block(f, x, y, w, h, *lines):
    rect(f, x, y, w, h)
    for i, t in enumerate(lines): f.text(x + w / 2, y + h / 2 + 4 + 15 * (i - (len(lines) - 1) / 2), t)

@fig("drain", "Problem B2: a tank drained through a long pipe.")
def _():
    f = Fig(340, 190, "A water tank with its free surface 4.2 metres above the outlet of a pipe. The pipe is 30 metres long and 32 millimetres in diameter and ends open to the air.")
    wire(f, (20, 20), (20, 80), (90, 80), (90, 20)); f.line(20, 36, 90, 36, "c2 sw2"); f.text(55, 60, "tank")
    f.line(90, 76, 130, 76, "ln thick"); f.line(130, 76, 130, 160, "ln thick"); f.line(130, 160, 310, 160, "ln thick")
    f.line(94, 36, 312, 36, "ln-m thin dash", None, False); P.vdim(f, 36, 160, 270, "4.2 m")
    f.text(196, 150, "30 m of 32 mm pipe"); f.text(310, 180, "outlet", "tl", "end"); return f

@fig("ntc", "Problem B4: a thermistor in a potential divider, read by a microcontroller.")
def _():
    f = Fig(320, 196, "A 4.7 kilohm resistor from plus 5 volts to a junction, and a thermistor from the junction to 0 volts. The junction connects to the input of a 10-bit analogue to digital converter.")
    wire(f, (60, 20), (130, 20)); f.text(52, 24, "+5 V", "tl", "end"); node(f, 130, 20, "fp s-ink sw1")
    wire(f, (100, 20), (100, 30)); res_v(f, 100, 20, 92); node(f, 100, 92); res_v(f, 100, 92, 164)
    f.line(88, 144, 112, 112, "ln thin"); wire(f, (100, 164), (100, 172)); wire(f, (86, 172), (114, 172))
    f.text(86, 60, "4.7 kΩ", "tl", "end"); f.text(80, 132, "thermistor", "tl", "end")
    wire(f, (100, 92), (190, 92)); block(f, 190, 68, 110, 48, "10-bit ADC", "0 to 5 V"); return f

@fig("rc", "Problem B5: a first-order low-pass filter before an analogue to digital converter.")
def _():
    f = Fig(330, 150, "A resistor R in series from the input to the output, and a 10 nanofarad capacitor from the output to 0 volts. The output feeds a converter that samples at 8 kilohertz.")
    node(f, 30, 40, "fp s-ink sw1"); res_h(f, 33, 140, 40); node(f, 140, 40); cap_v(f, 140, 40, 116); wire(f, (30, 116), (250, 116)); node(f, 30, 116, "fp s-ink sw1")
    wire(f, (140, 40), (200, 40)); block(f, 200, 20, 100, 40, "ADC, 8 kHz"); wire(f, (250, 60), (250, 116))
    f.text(86, 24, "R"); f.text(160, 82, "10 nF", "tl", "start"); f.text(30, 24, "signal"); f.text(140, 138, "0 V"); return f

@fig("rain", "Problem C1: rainwater pumped from a ground tank to a roof tank, with a solar panel charging a battery.")
def _():
    f = Fig(340, 256, "A ground tank feeds a pump placed low beside it. A pipe 38 metres long rises to a tank in the roof, whose water surface is 14 metres above the ground tank surface. A solar panel charges a battery that runs the pump motor.")
    wire(f, (14, 180), (14, 228), (70, 228), (70, 180)); f.line(14, 194, 70, 194, "c2 sw2"); f.text(42, 215, "ground")
    f.line(70, 222, 96, 222, "ln thick"); circle(f, 110, 222, 14); f.text(110, 252, "pump")
    f.line(124, 222, 150, 222, "ln thick"); f.line(150, 222, 150, 30, "ln thick"); f.line(150, 30, 186, 30, "ln thick")
    wire(f, (186, 22), (186, 70), (250, 70), (250, 22)); f.line(186, 46, 250, 46, "c2 sw2"); f.text(218, 16, "roof tank")
    f.line(74, 194, 318, 194, "ln-m thin dash", None, False); f.line(254, 46, 318, 46, "ln-m thin dash", None, False); P.vdim(f, 46, 194, 306, "14 m", "end")
    f.text(158, 120, "38 m, 25 mm", "tl", "start")
    block(f, 172, 206, 70, 36, "battery"); f.line(120, 232, 172, 232, "ln-m thin")
    block(f, 262, 206, 66, 36, "solar", "panel"); f.line(242, 224, 262, 224, "ln-m thin"); return f

@fig("wall", "Problem C2: the solid wall before and after internal insulation, inside on the left.")
def _():
    f = Fig(340, 200, "Two wall sections. Before: 13 millimetres of plaster then 220 millimetres of brick. After: 90 millimetres of mineral wool added inside the same plaster and brick. Inside is 20 degrees Celsius on the left of each, outside minus 3 on the right.")
    def brick(x): rect(f, x, 34, 60, 124, "fm s-ink sw1")
    rect(f, 40, 34, 8, 124, "f2 s-ink sw1"); brick(48); f.text(72, 20, "before"); f.text(78, 100, "brick")
    rect(f, 186, 34, 40, 124, "f1 s-ink sw1"); rect(f, 226, 34, 8, 124, "f2 s-ink sw1"); brick(234); f.text(240, 20, "after"); f.text(264, 100, "brick"); f.text(206, 100, "wool")
    f.text(8, 178, "20 °C", "tl", "start"); f.text(128, 178, "−3 °C", "tl", "end"); f.text(166, 178, "20 °C", "tl", "start"); f.text(322, 178, "−3 °C", "tl", "end")
    f.text(72, 194, "13 + 220 mm"); f.text(240, 194, "90 mm wool added"); return f

@fig("cell", "Problem C3: the load cell beam with a gauge above and below, and the half bridge they form.")
def _():
    f = Fig(340, 250, "Top: an aluminium cantilever 20 millimetres wide, fixed at the left, with one strain gauge on top and one underneath near the fixed end, and a load 120 millimetres from the gauges. Bottom: the two gauges form one side of a bridge across 5 volts and two fixed resistors form the other; the output V is taken between the two mid-points.")
    P.wall(f, 30, 40, 24); rect(f, 30, 36, 210, 8, "fm s-ink sw1")
    rect(f, 44, 30, 24, 6, "fi"); rect(f, 44, 44, 24, 6, "fi")
    f.text(58, 20, "R1"); f.text(58, 66, "R2")
    f.line(236, 46, 236, 76, "c1 sw2", "ahs"); f.text(252, 72, "mg", "tl", "start")
    dim(f, 56, 236, 86, "120 mm")
    wire(f, (90, 124), (250, 124)); wire(f, (90, 236), (250, 236)); f.text(82, 128, "5 V", "tl", "end"); f.text(82, 240, "0 V", "tl", "end")
    res_v(f, 130, 124, 180); res_v(f, 130, 180, 236); res_v(f, 210, 124, 180); res_v(f, 210, 180, 236); node(f, 130, 180); node(f, 210, 180)
    wire(f, (130, 180), (154, 180)); wire(f, (186, 180), (210, 180)); f.text(170, 184, "V")
    f.text(116, 156, "R1", "tl", "end"); f.text(116, 214, "R2", "tl", "end"); f.text(224, 156, "R", "tl", "start"); f.text(224, 214, "R", "tl", "start"); return f

@fig("psu", "Problem C4: the parts of the power supply.")
def _():
    f = Fig(340, 160, "A 15 volt rms transformer secondary feeds a bridge rectifier. A reservoir capacitor C sits across the rectifier output, followed by a 12 volt linear regulator on a heat sink and a load taking 0.60 amps.")
    block(f, 8, 40, 66, 48, "15 V", "rms a.c."); wire(f, (74, 50), (90, 50)); wire(f, (74, 78), (90, 78))
    block(f, 90, 40, 60, 48, "bridge"); wire(f, (150, 50), (206, 50)); wire(f, (150, 130), (316, 130)); wire(f, (120, 88), (120, 98)) if False else None
    wire(f, (150, 78), (160, 78), (160, 130)); node(f, 182, 50); cap_v(f, 182, 50, 130); node(f, 182, 130); f.text(200, 110, "C", "tl", "start")
    block(f, 206, 34, 72, 34, "12 V reg"); wire(f, (242, 68), (242, 130)); node(f, 242, 130); f.text(242, 20, "on a heat sink")
    wire(f, (278, 50), (316, 50)); res_v(f, 316, 50, 130); f.text(300, 150, "load 0.60 A"); return f

@fig("tank", "Problem C5: an electrically heated water tank with a temperature sensor and a controller.")
def _():
    f = Fig(340, 200, "An insulated tank holding 60 litres of water with a heating element near the bottom and a temperature sensor. The sensor feeds a controller that switches the heater.")
    rect(f, 40, 30, 120, 140, "f1 s-ink sw2"); f.text(100, 84, "60 L water")
    wire(f, (60, 150), (68, 140), (80, 160), (92, 140), (104, 160), (116, 140), (124, 150)); f.text(100, 128, "heater")
    circle(f, 138, 56, 6, "fp s-ink sw1"); f.text(100, 52, "sensor")
    block(f, 230, 42, 90, 36, "controller"); wire(f, (144, 56), (230, 56))
    wire(f, (275, 78), (275, 150), (124, 150)); f.text(268, 120, "power", "tl", "end")
    f.text(100, 190, "room at 18 °C"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    out = {}
    for k, (fn, cap) in FIGS.items():
        f = fn(); f.check(k); out[k] = f.svg(cap)
    for k in want: print("=== " + k); print(out[k])
