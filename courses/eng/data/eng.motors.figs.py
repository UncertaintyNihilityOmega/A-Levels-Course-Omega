# data/eng.motors.figs.py: figures of eng.motors. Run: py data/eng.motors.figs.py [name] [check]
from p10fig import Fig, run, n

def coil():
    f = Fig(340, 210, "A coil seen end on between a north pole on the left and a south pole on the right. The magnetic field B points from left to right. The left side of the coil carries current into the page and is pushed down; the right side carries current out of the page and is pushed up. The two forces turn the coil anticlockwise.")
    f.raw('<rect class="f1 s-ink sw1" x="10" y="56" width="38" height="100"/><rect class="f2 s-ink sw1" x="292" y="56" width="38" height="100"/>')
    f.segs += [(48, 56, 48, 156), (292, 56, 292, 156)]
    f.text(29, 111, "N", "tl tb"); f.text(311, 111, "S", "tl tb")
    for y in (64, 148): f.line(58, y, 282, y, "ln-m thin", True)
    f.text(170, 58, "field B")
    f.line(120, 106, 220, 106, "ln thick")
    for x, sym in ((120, "in"), (220, "out")):
        f.raw(f'<circle class="fp s-ink sw1" cx="{x}" cy="106" r="11"/>')
        if sym == "in": f.raw(f'<path class="ln sw2" d="M{x - 6} 100L{x + 6} 112M{x + 6} 100L{x - 6} 112"/>')
        else: f.raw(f'<circle class="fi" cx="{x}" cy="106" r="3.5"/>')
        f.segs += [(x - 11, 95, x + 11, 95), (x + 11, 95, x + 11, 117), (x + 11, 117, x - 11, 117), (x - 11, 117, x - 11, 95)]
    f.line(120, 118, 120, 184, "c1 sw3", True); f.text(106, 176, "F", anchor="end")
    f.line(220, 94, 220, 28, "c1 sw3", True); f.text(234, 40, "F", anchor="start")
    f.raw('<path class="c2 sw2" d="M184 82A28 28 0 0 0 148 90" marker-end="url(#ahs)"/>'); f.segs.append((148, 90, 184, 82))
    f.text(150, 76, "turns")
    f.text(92, 100, "I in", anchor="end"); f.text(248, 130, "I out", anchor="start")
    return f, "A motor seen end on. The current in each side of the coil is at right angles to the field, so each side feels a force F = BIL per turn. The forces are opposite and form a turning couple."

def circuit():
    f = Fig(330, 150, "Equivalent circuit of a d.c. motor: the supply voltage V drives a current I through the winding resistance R and into the motor, which behaves as a source of back e.m.f. E opposing the current. V equals E plus I R.")
    f.vsrc(46, 30, 46, 122); f.res(46, 30, 196, 30); f.line(196, 30, 268, 30)
    f.line(268, 30, 268, 58); f.line(268, 94, 268, 122); f.line(46, 122, 268, 122)
    f.raw('<circle class="fm s-ink sw2" cx="268" cy="76" r="18"/>'); f.segs += [(250, 58, 286, 58), (286, 58, 286, 94), (286, 94, 250, 94), (250, 94, 250, 58)]
    f.text(268, 81, "M", "tl tb")
    f.line(62, 30, 80, 30, "c1 sw2", True, False); f.text(72, 22, "I")
    f.text(121, 17, "R"); f.text(26, 81, "V", anchor="end")
    f.line(236, 100, 236, 52, "c2 sw2", True); f.text(228, 68, "E", anchor="end")
    return f, "The model of a d.c. motor: a winding resistance in series with a back e.m.f. E = Kω that the spinning rotor generates."

def switch(f, x, y0, y1, closed):
    """switch between (x, y0) and (x, y1)"""
    f.line(x, y0, x, y0 + 8); f.line(x, y1 - 8, x, y1); f.term(x, y0 + 8); f.term(x, y1 - 8)
    if closed: f.line(x, y0 + 11, x, y1 - 11, "ln sw3")
    else: f.line(x - 1, y1 - 10, x - 16, y0 + 12, "ln sw2")

def hbridge():
    f = Fig(340, 380, "Two H-bridge circuits, each with four switches around a motor. Top, forward: S1 (top left) and S4 (bottom right) are closed and current flows from left to right through the motor. Bottom, reverse: S2 (top right) and S3 (bottom left) are closed and current flows from right to left.")
    for oy, on, title in ((0, (1, 4), "forward: S1 and S4 closed"), (192, (2, 3), "reverse: S2 and S3 closed")):
        T, M, B = oy + 46, oy + 106, oy + 166
        f.text(170, oy + 18, title, "tl tb")
        f.line(52, T, 288, T); f.line(52, B, 288, B)
        f.text(46, T + 4, "+V", anchor="end"); f.text(46, B + 4, "0 V", anchor="end")
        for k, x, a, b in ((1, 90, T, M), (2, 250, T, M), (3, 90, M, B), (4, 250, M, B)):
            switch(f, x, a, b, k in on)
            f.text(x - 22 if x < 170 else x + 14, (a + b) / 2 + 4, f"S{k}", anchor="end" if x < 170 else "start")
        f.line(90, M, 152, M); f.line(188, M, 250, M)
        f.raw(f'<circle class="fm s-ink sw2" cx="170" cy="{M}" r="18"/>'); f.segs += [(152, M - 18, 188, M - 18), (188, M - 18, 188, M + 18), (188, M + 18, 152, M + 18), (152, M + 18, 152, M - 18)]
        f.text(170, M + 5, "M", "tl tb")
        for x in (90, 250): f.dot(x, M); f.dot(x, T); f.dot(x, B)
        if on == (1, 4):
            f.line(106, M - 12, 138, M - 12, "c1 sw3", True); f.text(122, M - 20, "I")
        else:
            f.line(234, M - 12, 202, M - 12, "c1 sw3", True); f.text(218, M - 20, "I")
    return f, "An H-bridge reverses a motor by choosing which diagonal pair of switches to close. Closing both switches of one side would short the supply."

def pwm():
    f = Fig(340, 250, "Two pulse width modulated voltages of 12 volts. Top: duty cycle 25 percent, mean 3 volts. Bottom: duty cycle 75 percent, mean 9 volts. Each mean is drawn as a dashed line.")
    for oy, d in ((0, 0.25), (122, 0.75)):
        X0, per = 44, 70; base = oy + 96; top = oy + 36
        Y = lambda v: base - v * (base - top) / 12
        pts = [(X0, Y(0))]
        for i in range(4):
            a = X0 + i * per
            pts += [(a, Y(12)), (a + d * per, Y(12)), (a + d * per, Y(0)), (a + per, Y(0))]
        f.poly(pts, "c1 sw2", False, True)
        f.line(X0 - 6, base, 332, base, "ax")
        f.line(X0, Y(12 * d), 324, Y(12 * d), "c3 sw2 dash", False, False)
        f.text(170, oy + 24, f"duty cycle {int(d * 100)}%, mean {int(12 * d)} V", "tl tb")
        f.text(34, top + 4, "12 V", anchor="end"); f.text(34, base + 4, "0", anchor="end")
        f.text(34, Y(12 * d) + 4, f"{int(12 * d)} V", anchor="end")
    f.text(332, 238, "time", anchor="end")
    return f, "Pulse width modulation. The switch is fully on or fully off; the fraction of each period spent on sets the mean voltage (dashed)."

run({"coil": coil, "circuit": circuit, "hbridge": hbridge, "pwm": pwm})
