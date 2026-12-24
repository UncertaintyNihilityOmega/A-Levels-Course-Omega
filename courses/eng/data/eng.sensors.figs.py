# data/eng.sensors.figs.py: figures of eng.sensors. Run: py data/eng.sensors.figs.py [name] (check = label clashes only)
from math import sin, cos, pi, radians
from eng_circ import Fig, n, fig, main

@fig("chain", "A measurement chain for a weighing platform. Each stage changes the form of the signal and can add its own error.")
def _():
    f = Fig(330, 318, "Measurement chain shown as five boxes joined by arrows, top to bottom: quantity, a force in newtons; sensor, a strain gauge bridge giving millivolts; signal conditioning, an amplifier and filter giving volts; ADC giving a whole number; processing, which turns the number back into newtons.")
    rows = (("quantity: force", "newtons"), ("sensor: bridge", "millivolts"), ("conditioning", "volts, 0 to 5"), ("ADC", "a count, 0 to 1023"), ("processing", "newtons on a screen"))
    for i, (a, b) in enumerate(rows):
        y = 10 + 64 * i
        f.box(14, y, 150, 38, "f1 s-ink sw1" if i else "f2 s-ink sw1")
        f.text(89, y + 23, a)
        f.text(182, y + 23, b, "tl", "start")
        if i < 4: f.line(89, y + 38, 89, y + 64, "ln", "ahs")
    return f

def arrowpts(f, x, y): pass

@fig("bridge", "A quarter bridge with a dummy gauge. Both gauges feel the same temperature; only the active one is stretched, so temperature cancels and strain remains.")
def _():
    f = Fig(320, 236, "Wheatstone bridge. Left column: two equal fixed resistors R. Right column: a dummy gauge above an active gauge. The output voltage V out is measured between the two midpoints. The supply V s is across the top and bottom.")
    f.line(70, 24, 230, 24, "ln thick"); f.text(246, 28, "V<tspan class=\"ts\" dy=\"3\">s</tspan>", "tl", "start")
    f.line(70, 214, 230, 214, "ln thick"); f.text(246, 218, "0 V", "tl", "start")
    for x in (90, 210):
        f.line(x, 24, x, 48); f.res(x, 64, True); f.line(x, 80, x, 154); f.res(x, 170, True); f.line(x, 186, x, 214)
        f.dot(x, 24); f.dot(x, 214); f.dot(x, 117)
    f.line(196, 184, 225, 156, "ln", "ahs", False)
    f.line(90, 117, 122, 117); f.term(126, 117); f.line(210, 117, 178, 117); f.term(174, 117)
    f.text(150, 107, "V<tspan class=\"ts\" dy=\"3\">out</tspan>")
    f.text(76, 68, "R", "tl", "end"); f.text(76, 174, "R", "tl", "end")
    f.text(224, 68, "dummy", "tl", "start"); f.text(234, 174, "active", "tl", "start")
    return f

def sector(cx, cy, r0, r1, a0, a1):
    P = lambda r, a: (cx + r * sin(radians(a)), cy - r * cos(radians(a)))
    x1, y1 = P(r1, a0); x2, y2 = P(r1, a1); x3, y3 = P(r0, a1); x4, y4 = P(r0, a0)
    return f"M{n(x1)} {n(y1)}A{r1} {r1} 0 0 1 {n(x2)} {n(y2)}L{n(x3)} {n(y3)}A{r0} {r0} 0 0 0 {n(x4)} {n(y4)}Z"

@fig("gray", "A 3-bit Gray-code disc. A filled segment reads 1. The inner ring is the most significant bit. Going round, only one ring changes at each boundary.")
def _():
    f = Fig(280, 268, "A disc with three concentric rings divided into eight equal sectors of 45 degrees. Reading clockwise from the top, the sectors give the Gray codes 000, 001, 011, 010, 110, 111, 101 and 100, with the inner ring as the first bit.")
    cx, cy = 140, 134
    for k in range(8):
        g = k ^ (k >> 1)
        for bit, (r0, r1) in enumerate(((68, 88), (48, 68), (28, 48))):
            cls = "fi" if (g >> bit) & 1 else "fp s-ink sw1"
            f.raw(f'<path class="{cls}" d="{sector(cx, cy, r0, r1, 45 * k, 45 * (k + 1))}"/>')
        a = radians(45 * k + 22.5)
        f.text(cx + 108 * sin(a), cy + 4 - 108 * cos(a), format(g, "03b"))
    for r in (28, 48, 68, 88):
        f.raw(f'<circle class="ln thin" cx="{cx}" cy="{cy}" r="{r}" fill="none"/>')
    for k in range(8):
        a = radians(45 * k)
        f.raw(f'<path class="ln thin" d="M{n(cx + 28 * sin(a))} {n(cy - 28 * cos(a))}L{n(cx + 88 * sin(a))} {n(cy - 88 * cos(a))}"/>')
    f.text(cx, cy + 4, "disc")
    return f

@fig("targets", "Accuracy is about being near the true value (the centre); precision is about repeated readings agreeing with each other.")
def _():
    f = Fig(320, 330, "Four targets. Accurate and precise: a tight group of dots at the centre. Precise but not accurate: a tight group away from the centre. Accurate but not precise: dots scattered widely around the centre. Neither: dots scattered widely away from the centre.")
    tight = ((-4, -2), (3, -4), (5, 3), (-2, 5), (0, -1), (-6, 2))
    wide = ((-24, -10), (18, -22), (27, 14), (-10, 26), (4, -4), (-19, 9))
    mean = lambda p: (sum(a for a, b in p) / len(p), sum(b for a, b in p) / len(p))
    for i, (t1, t2, pts, off) in enumerate((("accurate", "and precise", tight, (0, 0)), ("precise,", "not accurate", tight, (24, -20)),
                                         ("accurate,", "not precise", wide, (0, 0)), ("neither", "", wide, (19, -13)))):
        cx, cy = 80 + 160 * (i % 2), 60 + 166 * (i // 2)
        for r in (50, 33, 16):
            f.raw(f'<circle class="{"f1" if r == 16 else "fp"} s-ink sw1" cx="{cx}" cy="{cy}" r="{r}"/>')
        mx, my = mean(pts)
        for a, b in pts:
            f.raw(f'<circle class="fi" cx="{n(cx + off[0] + a - mx)}" cy="{n(cy + off[1] + b - my)}" r="2.8"/>')
        f.text(cx, cy + 70, t1)
        if t2: f.text(cx, cy + 86, t2)
    return f

@fig("pneu", "A double-acting cylinder driven by a 5/2 valve. A and B are one-way flow controls. Compressed air pushes the piston one way while the other side empties through a restrictor, which sets the speed.")
def _():
    f = Fig(330, 300, "Pneumatic circuit. At the top a double acting cylinder with a piston and rod. A pipe from each end of the cylinder passes through a one way flow control, a restrictor, to a 5 by 2 valve. The valve is fed with compressed air at 6 bar and has two exhaust ports.")
    f.box(40, 24, 200, 44, "f2 s-ink sw1")
    f.box(120, 24, 12, 44, "fm s-ink sw1")
    f.box(132, 40, 164, 12, "fm s-ink sw1")
    f.text(206, 16, "cylinder")
    f.text(302, 34, "rod")
    for x, lab, an, tx in ((56, "A", "start", 70), (224, "B", "end", 210)):
        f.line(x, 68, x, 120)
        f.box(x - 8, 120, 16, 30, "f1 s-ink sw1"); f.line(x - 16, 150, x + 16, 120, "ln", "ahs", False)
        f.line(x, 150, x, 180)
        f.text(tx + (8 if an == "start" else -8), 139, lab, "tl", an)
    f.line(56, 180, 116, 180); f.line(116, 180, 116, 200); f.line(224, 180, 164, 180); f.line(164, 180, 164, 200)
    f.box(90, 200, 100, 40, "f1 s-ink sw1"); f.text(140, 224, "5/2 valve")
    f.line(140, 264, 140, 244, "ln", "ahs"); f.text(140, 280, "supply, 6 bar")
    for x in (104, 176):
        f.line(x, 240, x, 260, "ln", "ahs")
    f.text(86, 276, "exhaust", "tl", "end"); f.text(194, 276, "exhaust", "tl", "start")
    f.text(140, 139, "flow controls")
    return f

main()
