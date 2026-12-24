# data/eng.electrical.figs.py: figures of eng.electrical. Run: py data/eng.electrical.figs.py [name] [check]
from p10fig import Fig, run

def two_source():
    f = Fig(360, 186, "Circuit with two sources feeding node A. Left branch: 12 volt source. Top left: resistor R1, 3 ohms, to node A. Middle branch: resistor R3, 6 ohms, from A to the bottom rail at 0 volts. Top right: resistor R2, 6 ohms, to a 6 volt source in the right branch. Current I1 flows right towards A, I2 flows left towards A and I3 flows down from A.")
    T, B = 50, 156
    f.vsrc(62, T, 62, B); f.res(62, T, 180, T); f.res(180, T, 180, B); f.res(180, T, 298, T); f.vsrc(298, T, 298, B)
    f.line(62, B, 298, B); f.dot(180, T); f.dot(180, B); f.ground(180, B)
    f.text(121, 36, "R₁ = 3 Ω"); f.text(239, 36, "R₂ = 6 Ω"); f.text(194, 108, "R₃ = 6 Ω", anchor="start")
    f.text(42, 108, "12 V", anchor="end"); f.text(318, 108, "6 V", anchor="start"); f.text(180, 36, "A")
    f.line(76, T, 92, T, "c1 sw2", True, False); f.text(86, 67, "I₁")
    f.line(284, T, 268, T, "c1 sw2", True, False); f.text(274, 67, "I₂")
    f.line(180, 58, 180, 78, "c1 sw2", True, False); f.text(166, 76, "I₃")
    f.text(212, 176, "0 V", anchor="start")
    return f, "Two sources feed node A through R₁ and R₂; the load R₃ joins A to the 0 V rail. The arrows show the directions chosen for the currents."

def thevenin():
    f = Fig(330, 300, "Top: a box labelled any network of sources and resistors, with two terminals a and b and a load resistor R L across them. Bottom: the Thévenin equivalent, a single source V th in series with a single resistor R th, feeding the same load between terminals a and b.")
    f.raw('<rect class="fm s-ink sw1" x="24" y="24" width="142" height="94"/>')
    f.segs += [(24, 24, 166, 24), (166, 24, 166, 118), (166, 118, 24, 118), (24, 118, 24, 24)]
    f.text(95, 66, "any sources", "tl"); f.text(95, 84, "and resistors", "tl")
    f.line(166, 40, 262, 40); f.line(166, 102, 262, 102); f.res(262, 40, 262, 102); f.term(210, 40); f.term(210, 102)
    f.text(210, 30, "a"); f.text(210, 121, "b"); f.text(276, 75, "R<tspan class=\"ts\" dy=\"3\">L</tspan>", anchor="start")
    f.text(165, 148, "behaves at a and b exactly like", "ts")
    f.vsrc(60, 182, 60, 264); f.res(60, 182, 190, 182); f.line(190, 182, 262, 182); f.res(262, 182, 262, 264); f.line(60, 264, 262, 264); f.term(210, 182); f.term(210, 264)
    f.text(42, 227, "V<tspan class=\"ts\" dy=\"3\">th</tspan>", anchor="end"); f.text(125, 168, "R<tspan class=\"ts\" dy=\"3\">th</tspan>"); f.text(210, 172, "a"); f.text(210, 284, "b")
    f.text(276, 227, "R<tspan class=\"ts\" dy=\"3\">L</tspan>", anchor="start")
    return f, "Thévenin's theorem: whatever is inside the box, its terminals a and b behave like one source in series with one resistor."

def loaded():
    f = Fig(340, 190, "A potential divider on a 9 volt supply: two 10 kilohm resistors in series. A 10 kilohm load, drawn with dashed connections, is connected across the lower resistor. The output voltage is taken across the lower resistor.")
    T, M, B = 30, 98, 166
    f.vsrc(42, T, 42, B); f.line(42, T, 140, T); f.res(140, T, 140, M); f.res(140, M, 140, B); f.line(42, B, 140, B)
    f.line(140, M, 236, M, "ln dash"); f.res(236, M, 236, B); f.line(140, B, 236, B, "ln dash"); f.dot(140, M); f.dot(140, B)
    f.text(22, 103, "9 V", anchor="end"); f.text(126, 68, "10 kΩ", anchor="end"); f.text(126, 136, "10 kΩ", anchor="end")
    f.text(252, 130, "load", anchor="start"); f.text(252, 146, "10 kΩ", anchor="start")
    f.text(188, 88, "V<tspan class=\"ts\" dy=\"3\">out</tspan>")
    return f, "Connecting a load (dashed wires) puts it in parallel with the lower resistor, so the output falls."

def flyback():
    f = Fig(340, 228, "A relay coil, drawn as an inductor L with resistance R, between a 12 volt rail and a switch to 0 volts. A diode is connected across the coil and resistor, pointing from the switch side up to the 12 volt rail. A dashed arrow shows the current circulating round the coil and the diode after the switch opens.")
    T = 34
    f.line(50, T, 260, T); f.text(44, T + 4, "+12 V", anchor="end")
    f.ind(120, T, 120, 100, -1); f.res(120, 100, 120, 152); f.line(120, 152, 120, 164)
    f.line(120, 152, 220, 152); f.diode(220, 152, 220, T)
    f.dot(120, T); f.dot(220, T); f.dot(120, 152)
    # switch, open
    f.term(120, 164); f.term(120, 194); f.line(120, 191, 139, 168, "ln sw2"); f.line(120, 197, 120, 208); f.ground(120, 208)
    f.text(96, 71, "L", anchor="end"); f.text(104, 130, "R", anchor="end"); f.text(236, 98, "diode", anchor="start")
    f.text(148, 186, "switch opens", anchor="start")
    f.raw('<path class="c2 sw2 dash" d="M146 52L146 134L198 134L198 56" marker-end="url(#ahs)"/>'); f.segs += [(146, 52, 146, 134), (146, 134, 198, 134), (198, 134, 198, 56)]
    f.text(172, 92, "i")
    return f, "The flyback diode. While the switch is closed the diode is reverse biased and does nothing. When the switch opens, the coil's current carries on round the dashed loop and dies away gently."

run({"two": two_source, "thev": thevenin, "loaded": loaded, "flyback": flyback})
