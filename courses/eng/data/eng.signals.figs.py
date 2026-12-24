# data/eng.signals.figs.py: figures of eng.signals. Run: py data/eng.signals.figs.py [name] ["check"]
import sys, os
from math import sin, cos, pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub

def curve(f, fn, t0, t1, seg, X, Y, cls):
    """smooth curve y = fn(t) as cubic Bezier segments (compact and accurate for sines); whole-pixel coordinates"""
    h = (t1 - t0) / seg; e = 1e-6
    d = lambda t: (fn(t + e) - fn(t - e)) / (2 * e)
    r = lambda v: str(round(v))
    out = f"M{r(X(t0))} {r(Y(fn(t0)))}C"
    for i in range(seg):
        a = t0 + i * h; b = a + h
        out += f"{r(X(a + h / 3))} {r(Y(fn(a) + d(a) * h / 3))} {r(X(b - h / 3))} {r(Y(fn(b) - d(b) * h / 3))} {r(X(b))} {r(Y(fn(b)))} "
    f.raw(f'<path class="{cls}" d="{out.strip()}"/>')
    pts = [(X(t0 + (t1 - t0) * i / (4 * seg)), Y(fn(t0 + (t1 - t0) * i / (4 * seg)))) for i in range(4 * seg + 1)]
    f.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]

def block(f, x, y, w, h, *lines, c="f2 s-ink sw1"):
    f.box(x, y, w, h, c)
    y0 = y + h / 2 + 4.5 - (len(lines) - 1) * 7.5
    for i, t in enumerate(lines):
        f.o.append(f'<text class="tl" x="{n(x + w / 2)}" y="{n(y0 + 15 * i)}" text-anchor="middle">{t}</text>')
        assert len(t) * 7 <= w - 4, (t, w)

def arrow(f, x1, y1, x2, y2, c="ln"): f.line(x1, y1, x2, y2, c, "ahs")

@fig("harmonics", "A square wave (dashed) built from sine waves. Each panel adds the next odd harmonic, and the sum gets squarer. The amplitudes are 4/π, then a third and a fifth of that.")
def _():
    f = Fig(340, 324, "Three panels, each showing two periods of a square wave of height 1, dashed, with a solid approximation. Top: the fundamental sine alone, amplitude 1.27. Middle: fundamental plus third harmonic. Bottom: fundamental, third and fifth harmonics, which already looks roughly square.")
    for k, (y0, terms, lab) in enumerate(((58, (1,), "f only"), (164, (1, 3), "f + 3f"), (270, (1, 3, 5), "f + 3f + 5f"))):
        X = lambda t: 24 + t * 150; Y = lambda v: y0 - v * 28
        f.line(20, y0, 330, y0, "ax", check=False)
        sq = [(0, 0), (0, 1), (.5, 1), (.5, -1), (1, -1), (1, 1), (1.5, 1), (1.5, -1), (2, -1), (2, 0)]
        f.raw('<path class="ln-m thin dash" d="M' + " ".join(f"{n(X(t))} {n(Y(v))}" for t, v in sq).replace(" ", " ") + '"/>')
        fn = lambda t, terms=terms: 4 / pi * sum(sin(2 * pi * m * t) / m for m in terms)
        curve(f, fn, 0, 2, {1: 8, 3: 18, 5: 30}[terms[-1]], X, Y, "c1 sw2")
        f.text(24, y0 - 42, lab, "tl", "start")
    f.text(328, 317, "time", "ts", "end")
    return f

@fig("aliasing", "Sampling at 10 Hz, a 7 Hz wave and a 3 Hz wave give exactly the same samples. Nothing after the sampler can tell them apart.")
def _():
    f = Fig(340, 190, "A 7 hertz cosine, solid, and a 3 hertz cosine, dashed, over one second. Eleven dots every 0.1 seconds lie on both curves at once.")
    X = lambda t: 24 + t * 300; Y = lambda v: 108 - v * 52
    f.line(20, 108, 334, 108, "ax", check=False)
    curve(f, lambda t: cos(2 * pi * 7 * t), 0, 1, 28, X, Y, "c1 sw2")
    curve(f, lambda t: cos(2 * pi * 3 * t), 0, 1, 16, X, Y, "c2 sw2 dash")
    for i in range(11):
        t = i / 10; f.raw(f'<circle class="fi" cx="{n(X(t))}" cy="{n(Y(cos(2 * pi * 7 * t)))}" r="3.6"/>')
    f.line(18, 18, 44, 18, "c1 sw2", check=False); f.text(50, 22, "7 Hz", "tl", "start")
    f.line(104, 18, 130, 18, "c2 sw2 dash", check=False); f.text(136, 22, "3 Hz", "tl", "start")
    f.raw('<circle class="fi" cx="196" cy="18" r="3.6"/>'); f.text(206, 22, "samples at 10 Hz", "tl", "start")
    for t in (0, 0.5, 1): f.text(X(t), 180, f"{t:g} s", "ts")
    return f

@fig("dac", "A 4-bit digital-to-analogue converter: a summing amplifier whose input resistors double from one bit to the next.")
def _():
    f = Fig(300, 218, "Four digital inputs b3, b2, b1 and b0 feed resistors R, 2R, 4R and 8R, which all join the minus input of an op-amp. A feedback resistor R F connects the output to the minus input. The plus input is at 0 volts.")
    f.opamp(206, 164)
    for y, lab, r in ((44, "b3", "R"), (80, "b2", "2R"), (116, "b1", "4R"), (152, "b0", "8R")):
        f.term(32, y); f.text(24, y + 4, sub("b", lab[1]), "tl", "end")
        f.wire((35, y), (64, y)); f.res(80, y); f.wire((96, y), (128, y)); f.text(80, y - 12, r)
    f.wire((128, 44), (128, 152)); f.wire((128, 152), (180, 152))
    for y in (80, 116, 152): f.dot(128, y)
    f.dot(156, 152); f.wire((156, 152), (156, 92), (180, 92)); f.res(196, 92); f.wire((212, 92), (250, 92), (250, 164)); f.text(196, 80, sub("R", "F"))
    f.dot(250, 164); f.wire((230, 164), (275, 164)); f.term(278, 164); f.text(276, 152, sub("V", "out"))
    f.wire((180, 176), (166, 176), (166, 190)); f.gnd(166, 190)
    return f

@fig("flash", "A 2-bit flash converter. A chain of equal resistors makes three reference voltages; each comparator switches high when the input is above its own one.")
def _():
    f = Fig(340, 262, "A flash converter. Four equal resistors in a chain between V ref and 0 volts give taps at three quarters, one half and one quarter of V ref. Each tap goes to the minus input of a comparator; the input voltage goes to all three plus inputs. The comparator outputs C3, C2 and C1 feed an encoder whose outputs are the two bits B1 and B0.")
    x = 72
    f.term(x, 16); f.text(x + 8, 20, sub("V", "ref"), "tl", "start"); f.wire((x, 19), (x, 34))
    for yc in (50, 102, 154, 206): f.res(x, yc, True)
    for a, b in ((66, 86), (118, 138), (170, 190)): f.wire((x, a), (x, b))
    f.wire((x, 222), (x, 236)); f.gnd(x, 236)
    for c, tap, lab, v in ((64, 76, "C3", "¾"), (116, 128, "C2", "½"), (168, 180, "C1", "¼")):
        f.opamp(196, c, plus_top=True); f.dot(x, tap); f.wire((x, tap), (170, tap))
        f.text(x - 12, tap + 4, v + " " + sub("V", "ref"), "tl", "end")
        f.wire((124, c - 12), (170, c - 12)); f.wire((220, c), (250, c)); f.text(235, c - 7, lab)
    f.wire((124, 52), (124, 242)); f.dot(124, 104); f.dot(124, 156); f.term(124, 245); f.text(134, 250, sub("V", "in"), "tl", "start")
    f.box(250, 40, 46, 150)
    f.raw('<text class="ts" x="273" y="112" text-anchor="middle">encoder</text>')
    for y, lab in ((90, "B1"), (140, "B0")): f.wire((296, y), (312, y)); f.text(316, y + 4, lab, "tl", "start")
    return f

@fig("ramp", "A digital-ramp converter. The counter counts up until the DAC's voltage passes the input; then the comparator closes the gate and the count is the answer.")
def _():
    f = Fig(330, 250, "Block diagram. A clock feeds a gate, the gate feeds a counter, the counter's binary number goes to the output and to a DAC. The DAC voltage and the input voltage feed a comparator, whose output closes the gate when the DAC voltage passes the input.")
    block(f, 14, 20, 70, 34, "clock"); block(f, 118, 20, 70, 34, "gate"); block(f, 222, 20, 80, 34, "counter")
    arrow(f, 84, 37, 118, 37); arrow(f, 188, 37, 222, 37)
    block(f, 222, 112, 80, 34, "DAC"); arrow(f, 262, 54, 262, 112)
    f.line(262, 80, 320, 80); f.dot(262, 80); arrow(f, 318, 80, 326, 80); f.text(326, 72, "out", "ts", "end")
    block(f, 118, 192, 110, 34, "comparator")
    f.wire((262, 146), (262, 209)); arrow(f, 262, 209, 228, 209)
    f.term(30, 209); f.text(30, 196, sub("V", "in")); arrow(f, 33, 209, 118, 209)
    f.wire((153, 192), (153, 130)); arrow(f, 153, 130, 153, 54)
    f.text(161, 120, "stop when", "ts", "start"); f.text(161, 134, "DAC &gt; " + sub("V", "in"), "ts", "start")
    f.text(232, 232, "DAC voltage", "ts", "start")
    return f

@fig("system", "The parts of any communication system, from a phone call to a space probe. Noise gets in on the way.")
def _():
    f = Fig(300, 270, "A chain from top to bottom: information source and input transducer, transmitter, channel, receiver, output transducer. Noise enters the channel from the side.")
    for i, (a, b) in enumerate((("input transducer", "(microphone)"), ("transmitter", "(code, modulate)"), ("channel", "(cable, fibre, air)"), ("receiver", "(recover, amplify)"), ("output transducer", "(loudspeaker)"))):
        block(f, 40, 10 + i * 52, 150, 38, a, b)
        if i < 4: arrow(f, 115, 48 + i * 52, 115, 62 + i * 52)
    arrow(f, 260, 133, 192, 133, "c2 sw2"); f.text(232, 124, "noise", "tl")
    return f

@fig("sharing", "Two ways to share one channel. FDM gives each signal its own band of frequencies all the time; TDM gives each the whole band for a short time, in turn.")
def _():
    f = Fig(330, 214, "Top: frequency division multiplexing. Three blocks, channel 1, 2 and 3, side by side along the frequency axis with gaps called guard bands between them. Bottom: time division multiplexing. Along the time axis the slots repeat in the order 1, 2, 3, 1, 2, 3; one set of three slots is a frame.")
    f.text(16, 16, "FDM", "tl", "start")
    for i in range(3):
        x = 40 + i * 92; block(f, x, 30, 78, 40, f"channel {i + 1}", c="f1 s-ink sw1")
    f.line(24, 70, 316, 70, "ax", check=False); f.text(316, 88, "frequency", "ts", "end")
    f.text(125, 88, "guard band", "ts"); f.line(125, 77, 125, 72, "ln-m thin", check=False)
    f.text(16, 118, "TDM", "tl", "start")
    for i in range(6):
        x = 28 + i * 47; f.box(x, 130, 45, 36, "f1 s-ink sw1" if i % 3 == 0 else "f2 s-ink sw1")
        f.raw(f'<text class="tl" x="{n(x + 22.5)}" y="153" text-anchor="middle">{i % 3 + 1}</text>')
    f.line(24, 166, 318, 166, "ax", check=False); f.text(316, 184, "time", "ts", "end")
    f.line(28, 192, 167, 192, "ln thin"); f.line(28, 187, 28, 197, "ln thin"); f.line(167, 187, 167, 197, "ln thin"); f.text(98, 209, "one frame", "ts")
    return f

@fig("amfm", "The same message (top) sent by amplitude modulation and by frequency modulation. In AM the height of the carrier follows the message; in FM its frequency does.")
def _():
    f = Fig(340, 282, "Three traces against time over one and a half periods of the message. The message is a slow cosine. The AM wave is a fast carrier whose envelope, dashed, follows the message, tall where the message is high and short where it is low. The FM wave has a constant height, with cycles crowded together where the message is high and spread out where it is low.")
    X = lambda t: 20 + t * 206
    msg = lambda t: cos(2 * pi * t)
    for y0, ly, lab in ((46, 12, "message"), (136, 92, "AM"), (232, 196, "FM")):
        f.line(16, y0, 332, y0, "ax", check=False); f.text(16, ly, lab, "tl", "start")
    curve(f, msg, 0, 1.5, 6, X, lambda v: 46 - v * 20, "c2 sw2")
    Y = lambda v: 136 - v * 21
    for s in (1, -1): curve(f, lambda t, s=s: s * (1 + 0.6 * msg(t)), 0, 1.5, 6, X, Y, "ln-m thin dash")
    curve(f, lambda t: (1 + 0.6 * msg(t)) * cos(2 * pi * 10 * t), 0, 1.5, 45, X, Y, "c1")
    curve(f, lambda t: cos(2 * pi * 10 * t + 4 * sin(2 * pi * t)), 0, 1.5, 54, X, lambda v: 232 - v * 28, "c1")
    f.text(330, 276, "time", "ts", "end")
    return f

@fig("pcm", "A pulse-code modulation link: down the left is the transmitter, up the right is the receiver.")
def _():
    f = Fig(340, 290, "Block diagram of a PCM link. Transmitter, top to bottom: analogue input, low-pass filter, sample and hold, ADC, parallel-in serial-out register. The serial bits travel along a line to the receiver, bottom to top: Schmitt trigger, serial-in parallel-out register, DAC, low-pass filter, analogue output.")
    f.text(78, 18, "transmitter", "tl tb"); f.text(262, 18, "receiver", "tl tb")
    L = (("low-pass", "filter"), ("sample", "and hold"), ("ADC",), ("PISO", "register"))
    R = (("low-pass", "filter"), ("DAC",), ("SIPO", "register"), ("Schmitt", "trigger"))
    for i in range(4):
        y = 54 + i * 56
        block(f, 33, y, 90, 40, *L[i]); block(f, 217, y, 90, 40, *R[i])
        if i < 3: arrow(f, 78, y + 40, 78, y + 56); arrow(f, 262, y + 56, 262, y + 40)
    arrow(f, 78, 34, 78, 54); f.text(88, 44, "input", "ts", "start")
    arrow(f, 262, 54, 262, 34); f.text(272, 44, "output", "ts", "start")
    f.wire((78, 262), (78, 276), (170, 276)); f.wire((170, 276), (262, 276)); arrow(f, 262, 276, 262, 262)
    f.text(170, 268, "serial bits", "ts")
    return f

@fig("fibre", "Light trapped in the core by total internal reflection. The ray that zigzags most travels furthest, so a sharp pulse arrives spread out.")
def _():
    f = Fig(340, 150, "A section along an optical fibre. The core, refractive index n1, lies between layers of cladding, index n2. One ray runs straight along the axis. A second ray enters and reflects from the core boundary again and again in a zigzag.")
    f.box(20, 28, 300, 22, "f2 s-ink sw1"); f.box(20, 50, 300, 56, "fp s-ink sw1"); f.box(20, 106, 300, 22, "f2 s-ink sw1")
    f.line(20, 78, 312, 78, "c2 sw2", "ahs", False)
    pts = [(20, 78), (44, 54), (92, 102), (140, 54), (188, 102), (236, 54), (284, 102), (300, 86)]
    f.raw('<path class="c1 sw2" marker-end="url(#ahs)" d="M' + " ".join(f"{x} {y}" for x, y in pts) + '"/>')
    f.raw('<text class="ts" x="170" y="44" text-anchor="middle">cladding, n₂</text><text class="ts" x="170" y="122" text-anchor="middle">cladding, n₂ &lt; n₁</text><text class="ts halo" x="92" y="71" text-anchor="middle">core, n₁</text>')
    f.text(20, 18, "straight ray and zigzag ray", "tl", "start")
    f.text(318, 144, "light travels this way →", "ts", "end")
    return f

if __name__ == "__main__":
    main()
