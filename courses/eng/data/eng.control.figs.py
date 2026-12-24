# data/eng.control.figs.py: figures of eng.control. Run: py data/eng.control.figs.py [name] (check = label clashes only)
from math import exp, log
from eng_circ import Fig, n, fig, main

def junction(f, x, y):
    f.raw(f'<circle class="fp s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="11"/>')
    f.raw(f'<path class="ln thin" d="M{n(x - 7.8)} {n(y - 7.8)}L{n(x + 7.8)} {n(y + 7.8)}M{n(x + 7.8)} {n(y - 7.8)}L{n(x - 7.8)} {n(y + 7.8)}"/>')
def blk(f, x, y, w, h, t, c="f1 s-ink sw1"):
    f.box(x, y - h / 2, w, h, c); f.text(x + w / 2, y + 4, t)

@fig("loop", "The standard feedback loop. The sensor's signal is subtracted from the reference; the difference, the error, drives the controller.")
def _():
    f = Fig(340, 190, "Block diagram of a feedback loop. The reference r enters a summing junction with a plus sign. The error e goes to the controller C, whose output u is added to a disturbance d and goes to the plant G, giving output y. The output passes back through the sensor H to the summing junction with a minus sign.")
    y = 62
    f.line(6, y, 33, y, "ln", "ahs"); f.text(12, y - 9, "r")
    junction(f, 44, y); f.line(55, y, 76, y, "ln", "ahs"); f.text(65, y - 9, "e")
    blk(f, 76, y, 52, 36, "C"); f.line(128, y, 157, y, "ln", "ahs"); f.text(141, y - 9, "u")
    junction(f, 168, y); f.line(168, 16, 168, y - 11, "ln", "ahs"); f.text(178, 18, "d, disturbance", "tl", "start")
    f.line(179, y, 208, y, "ln", "ahs")
    blk(f, 208, y, 52, 36, "G"); f.line(260, y, 328, y, "ln", "ahs"); f.text(310, y - 9, "y")
    f.dot(290, y); f.line(290, y, 290, 140); f.line(290, 140, 196, 140, "ln", "ahs")
    blk(f, 144, 140, 52, 36, "H"); f.line(144, 140, 44, 140); f.line(44, 140, 44, y + 11, "ln", "ahs")
    f.text(32, y + 30, "−", "tl", "end"); f.text(28, y + 17, "+", "tl", "end")
    f.text(102, y - 26, "controller"); f.text(234, y - 26, "plant"); f.text(170, 176, "sensor")
    return f

@fig("reduce", "Reducing a loop in two steps: blocks in series multiply, then the feedback loop collapses into one block.")
def _():
    f = Fig(330, 292, "Three block diagrams in order. First, blocks C and G in series inside a loop with feedback H. Second, one block C G with feedback H. Third, a single block C G divided by 1 plus C G H between r and y.")
    for i, (y, series) in enumerate(((34, True), (142, False))):
        f.text(8, y - 22, "1" if series else "2", "tl", "start")
        f.line(8, y, 39, y, "ln", "ahs"); f.text(16, y - 8, "r", "tl", "start")
        junction(f, 50, y)
        if series:
            f.line(61, y, 82, y, "ln", "ahs"); blk(f, 82, y, 44, 30, "C"); f.line(126, y, 154, y, "ln", "ahs"); blk(f, 154, y, 44, 30, "G"); x1 = 198
        else:
            f.line(61, y, 110, y, "ln", "ahs"); blk(f, 110, y, 60, 30, "CG"); x1 = 170
        f.line(x1, y, 300, y, "ln", "ahs"); f.text(286, y - 8, "y", "tl", "start")
        f.dot(250, y); f.line(250, y, 250, y + 56); f.line(250, y + 56, 162, y + 56, "ln", "ahs")
        blk(f, 118, y + 56, 44, 30, "H"); f.line(118, y + 56, 50, y + 56); f.line(50, y + 56, 50, y + 11, "ln", "ahs")
        f.text(36, y + 30, "−", "tl", "end")
    f.text(8, 244, "3", "tl", "start")
    y = 262
    f.line(8, y, 74, y, "ln", "ahs"); f.text(24, y - 8, "r", "tl", "start")
    f.box(74, y - 24, 182, 48, "f1 s-ink sw1")
    f.text(165, y - 6, "CG"); f.line(120, y + 1, 210, y + 1, "ln", None, False); f.text(165, y + 17, "1 + CGH")
    f.line(256, y, 318, y, "ln", "ahs"); f.text(300, y - 8, "y", "tl", "start")
    return f

def onoff():
    tau, ta, tf, lo, hi = 30.0, 10.0, 30.0, 19.5, 20.5
    t, th, on, pts, sw = 0.0, 16.0, True, [(0.0, 16.0)], []
    while t < 24:
        target = tf if on else ta; edge = hi if on else lo
        t_edge = t + tau * log((target - th) / (target - edge))
        end = min(t_edge, 24.0)
        for k in range(1, 13):
            s = t + (end - t) * k / 12; pts.append((s, target + (th - target) * exp(-(s - t) / tau)))
        sw.append((t, end, on))
        th = pts[-1][1]; t = end; on = not on
    return pts, sw

@fig("onoff", "On–off control with hysteresis, computed for the room of the worked example. The heater runs on the thick bars.")
def _():
    f = Fig(340, 246, "Graph of temperature against time in minutes. Starting at 16 degrees the temperature rises to 20.5, then falls to 19.5 and rises again, cycling between the two thresholds every 6 minutes. Bars under the graph show when the heater is on.")
    pts, sw = onoff()
    X = lambda t: 46 + 11.5 * t
    Y = lambda th: 26 + (21 - th) * 28
    f.line(46, Y(15.6), 46, 14, "ax"); f.line(46, Y(15.6), 326, Y(15.6), "ax")
    for th, lab in ((20.5, "20.5 off"), (19.5, "19.5 on")):
        f.line(46, Y(th), 322, Y(th), "ln-m thin dash", None, False)
    for th in (16, 18, 20): f.text(40, Y(th) + 4, str(th), "ts", "end")
    for t in (0, 6, 12, 18, 24):
        f.line(X(t), Y(15.6), X(t), Y(15.6) + 4, "ax"); f.text(X(t), Y(15.6) + 18, str(t), "ts")
    f.poly([(X(t), Y(th)) for t, th in pts], "c1 sw2")
    f.text(52, 14, "θ / °C", "tl", "start"); f.text(326, Y(15.6) + 34, "t / min", "tl", "end")
    f.text(160, Y(20.5) - 10, "off above 20.5 °C"); f.text(248, Y(19.5) + 20, "on below 19.5 °C")
    for a, b, on in sw:
        if on: f.line(X(a), 223, X(b), 223, "c2 sw3", None, False)
    f.text(46, 240, "heater on", "tl", "start")
    return f

def second(z, w, T, m=1200):
    from math import cos, sin, sqrt
    wd = w * sqrt(1 - z * z)
    return [(T * k / m, 1 - exp(-z * w * T * k / m) * (cos(wd * T * k / m) + z / sqrt(1 - z * z) * sin(wd * T * k / m))) for k in range(m + 1)]

@fig("step", "A step response with ζ = 0.4 and a natural frequency of 2 rad/s, with the four measures marked. The two close dashed lines are 2% above and below the final value.")
def _():
    f = Fig(340, 262, "Step response rising from 0, overshooting to 1.25 at 1.7 seconds and settling towards 1. Marked are the rise time from 10 percent to 90 percent, about 0.73 seconds, the overshoot of 25 percent, the settling time of 4.2 seconds into the 2 percent band and the final value 1.")
    o = second(0.4, 2.0, 6.0)
    X = lambda t: 40 + 47 * t
    Y = lambda y: 210 - 130 * y
    f.line(40, 210, 40, 30, "ax"); f.line(40, 210, 328, 210, "ax")
    for t in (0, 1, 2, 3, 4, 5, 6):
        f.line(X(t), 210, X(t), 214, "ax"); f.text(X(t), 228, str(t), "ts")
    f.text(34, Y(1) + 4, "1", "ts", "end"); f.text(34, Y(0) + 4, "0", "ts", "end")
    f.text(40, 20, "y", "tl"); f.text(328, 244, "t / s", "tl", "end")
    for v in (1.02, 0.98): f.line(40, Y(v), 326, Y(v), "ln-m thin dash", None, False)
    f.poly([(X(t), Y(y)) for t, y in o[::30]], "c1 sw2", False, False)
    f.segs += [(X(o[i][0]), Y(o[i][1]), X(o[i + 10][0]), Y(o[i + 10][1])) for i in range(0, 1200, 10)]
    t10 = next(t for t, y in o if y >= 0.1); t90 = next(t for t, y in o if y >= 0.9)
    peak = max(o, key=lambda p: p[1])
    ts = [t for t, y in o if abs(y - 1) > 0.02][-1]
    f.line(X(t10), Y(0.1), X(t10), 172, "ln-m thin dash", None, False); f.line(X(t90), Y(0.9), X(t90), 172, "ln-m thin dash", None, False)
    f.line(X(t10), 172, X(t90), 172, "ln", None, False)
    f.text(X(t90) + 8, 176, "rise time", "tl", "start")
    f.line(X(peak[0]), Y(peak[1]), X(peak[0]), Y(1), "c2 sw2", None, False)
    f.text(X(peak[0]) + 8, 39, "overshoot 25%", "tl", "start")
    f.line(X(ts), Y(1.0), X(ts), 196, "ln-m thin dash", None, False)
    f.text(X(ts) + 8, 144, "settling time", "tl", "start")
    f.text(X(ts) + 8, 160, "4.2 s", "tl", "start")
    return f

def mass(kp, ki, kd, T=12.0, dt=0.002):
    y = v = I = 0.0; out = []
    def d(y, v, I): return v, kp * (1 - y) + ki * I - kd * v - 0.5 * v - y, 1 - y
    for k in range(int(T / dt) + 1):
        out.append((k * dt, y))
        a = d(y, v, I); b = d(y + dt / 2 * a[0], v + dt / 2 * a[1], I + dt / 2 * a[2])
        c = d(y + dt / 2 * b[0], v + dt / 2 * b[1], I + dt / 2 * b[2]); e = d(y + dt * c[0], v + dt * c[1], I + dt * c[2])
        y, v, I = [s + dt / 6 * (p + 2 * q + 2 * r + w) for s, p, q, r, w in zip((y, v, I), a, b, c, e)]
    return out

def panel(f, top, other, name):
    X = lambda t: 40 + 23.5 * t
    Y = lambda y: top + 130 - 70 * y
    f.line(40, Y(0), 40, top + 6, "ax"); f.line(40, Y(0), 326, Y(0), "ax")
    f.line(40, Y(1), 324, Y(1), "ln-m thin dash", None, False)
    f.text(34, Y(1) + 4, "1", "ts", "end"); f.text(34, Y(0) + 4, "0", "ts", "end")
    for t in (0, 4, 8, 12): f.line(X(t), Y(0), X(t), Y(0) + 4, "ax"); f.text(X(t), Y(0) + 17, str(t), "ts")
    for cls, data in (("c1 sw2", mass(8, 0, 0)), (name[1], other)):
        f.poly([(X(t), Y(y)) for t, y in data[::90]], cls, False, False)

@fig("pid", "A lightly damped 1 kg slider on a spring under three controllers. Solid: P only, in both panels. Dashed: PI above, PID below.")
def _():
    f = Fig(340, 356, "Two graphs of position against time in seconds for a step to 1. Both show P control with Kp 8, which oscillates and settles below the target at 0.89. The upper graph adds integral action, PI, which ends at 1 but oscillates even more. The lower graph shows PID, which overshoots by about 14 percent and settles on 1 in about 4 seconds.")
    f.text(40, 14, "P (solid) and PI (dashed)", "tl", "start")
    panel(f, 24, mass(8, 2, 0), ("PI", "c2 sw2 dash"))
    f.text(40, 186, "P (solid) and PID (dashed)", "tl", "start")
    panel(f, 190, mass(8, 4, 3.7), ("PID", "c2 sw2 dash"))
    f.text(328, 351, "t / s", "tl", "end")
    return f

main()
