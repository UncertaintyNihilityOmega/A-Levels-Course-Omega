# data/eng.quality.figs.py: figures of eng.quality. Run: py data/eng.quality.figs.py [name|all|check]
import os, sys
from math import exp, pi, sqrt
from statistics import NormalDist
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p15fig import Fig, registry, run, n

FIGS, fig = registry()
LSL, USL, SIG = 24.980, 25.020, 0.007

@fig("spec", "The same process spread, centred and shifted. Shifting the mean by 0.006 mm toward the upper limit multiplies the rejects by more than five.")
def _():
    out = lambda m: 100 * (NormalDist(m, SIG).cdf(LSL) + 1 - NormalDist(m, SIG).cdf(USL))
    a, b = out(25.000), out(25.006)
    f = Fig(340, 318, f"Two normal curves of shaft diameter drawn between the specification limits, lower limit 24.980 mm and upper limit 25.020 mm, standard deviation 0.007 mm. Top: centred on 25.000 mm, {a:.2f} per cent outside. Bottom: centred on 25.006 mm, {b:.2f} per cent outside, almost all above the upper limit.")
    X = lambda x: 170 + (x - 25.000) * 4600          # 0.02 mm = 92 px
    for base, m, title, pct in ((138, 25.000, "Centred: mean 25.000 mm", a), (278, 25.006, "Shifted: mean 25.006 mm", b)):
        top = base - 92
        y = lambda x: base - 92 * exp(-0.5 * ((x - m) / SIG) ** 2)
        xs = [24.970 + 0.001 * i for i in range(61)]
        for lo, hi in ((24.970, LSL), (USL, 25.030)):
            pts = [x for x in xs if lo - 1e-9 <= x <= hi + 1e-9]
            f.poly([(X(pts[0]), base)] + [(X(x), y(x)) for x in pts] + [(X(pts[-1]), base)], "fr", True, False)
        f.poly([(X(x), y(x)) for x in xs], "c1 sw2")
        f.line(28, base, 312, base, "ax")
        for lim, t in ((LSL, "LSL"), (USL, "USL")):
            f.line(X(lim), base - 74, X(lim), base, "ln-m thin dash")
            f.text(X(lim), base - 79, t)
        f.text(170, top - 14, title, "tl tb")
        f.text(334, base - 36, f"{pct:.2f}%", "tl", "end")
        f.text(334, base - 22, "rejected", "tl", "end")
    for x in (24.980, 25.000, 25.020):
        f.text(X(x), 294, f"{x:.3f}", "ts")
    f.text(170, 312, "diameter / mm", "ts")
    return f

CHART = [2.5, -3.0, 1.0, -4.5, 12.0, -1.5, 2.0, -2.0, 1.5, 3.0, 2.5, 5.0, 4.5, 7.0, 8.5]   # sample means, micrometres from 25.000

@fig("chart", "The 15 sample means of the table. Sample 5 is outside a control limit. Samples 9 to 15 are a run of seven above the centre line.")
def _():
    f = Fig(340, 236, "Control chart of 15 sample means of shaft diameter. Centre line 25.000 mm, upper control limit 25.0105 mm, lower control limit 24.9895 mm. Sample 5, at 25.012 mm, is above the upper limit. Samples 9 to 15 all lie above the centre line and climb towards the upper limit.")
    X = lambda i: 46 + 17 * i                          # i = 1..15
    Y = lambda v: 118 - 6.4 * v                        # v in micrometres
    for v, c, t in ((10.5, "ln-m dash", "UCL"), (0, "ax", "CL"), (-10.5, "ln-m dash", "LCL")):
        f.line(52, Y(v), 310, Y(v), c)
        f.text(318, Y(v) + 4, t, "tl", "start")
    f.poly([(X(i), Y(v)) for i, v in enumerate(CHART, 1)], "c1", False, False)
    for i, v in enumerate(CHART, 1):
        if v > 10.5:
            f.raw(f'<path class="c3 sw2" d="M{n(X(i)-5)} {n(Y(v)-5)}l10 10M{n(X(i)+5)} {n(Y(v)-5)}l-10 10"/>')
        else:
            f.raw(f'<circle class="fi" cx="{n(X(i))}" cy="{n(Y(v))}" r="3"/>')
        f.segs.append((X(i), Y(v) - 4, X(i), Y(v) + 4))
    for v, t in ((10.5, "25.010"), (0, "25.000"), (-10.5, "24.990")):
        pass
    f.text(46, Y(10.5) + 4, "25.0105", "ts", "end")
    f.text(46, Y(0) + 4, "25.000", "ts", "end")
    f.text(46, Y(-10.5) + 4, "24.9895", "ts", "end")
    f.text(X(5) + 12, Y(12) - 6, "outside", "tl", "start")
    f.line(X(9), 138, X(15), 138, "ln thin")
    f.line(X(9), 133, X(9), 138, "ln thin"); f.line(X(15), 133, X(15), 138, "ln thin")
    f.text(X(12), 154, "run of 7")
    for i in (1, 5, 10, 15):
        f.text(X(i), 206, str(i), "ts")
    f.text(180, 226, "sample number", "ts")
    f.text(4, 20, "mean diameter / mm", "tl", "start")
    return f

@fig("gauge", "A double-ended plug gauge for a hole of 10.000 to 10.022 mm. The GO end must enter the hole; the NO-GO end must not.")
def _():
    f = Fig(340, 150, "A double-ended plug gauge. Left end, the GO plug, is long and has diameter 10.000 millimetres, the smallest allowed hole. Right end, the NO-GO plug, is short and has diameter 10.022 millimetres, the largest allowed hole.")
    f.rect(40, 50, 92, 34, "f1 s-ink sw1")
    f.rect(132, 56, 30, 22, "fm2 s-ink sw1")
    f.rect(162, 48, 70, 38, "fm s-ink sw1")
    f.rect(232, 56, 30, 22, "fm2 s-ink sw1")
    f.rect(262, 49.5, 38, 35, "f3 s-ink sw1")
    f.text(197, 72, "handle")
    f.text(86, 34, "GO (long)"); f.text(281, 34, "NO-GO (short)", "tl")
    f.text(86, 108, "10.000 mm"); f.text(281, 108, "10.022 mm")
    f.text(170, 138, "the two ends test the two limits", "ts")
    return f

@fig("line", "Three operations in a row. The slowest one, milling, sets the pace of the whole line.")
def _():
    f = Fig(340, 118, "A line of three machines. Sawing takes 40 seconds per part, milling 90 seconds, drilling 55 seconds. Milling is the bottleneck, so the line makes one part every 90 seconds.")
    for i, (name, t, c) in enumerate((("saw", 40, "fm s-ink sw1"), "mill", 90, "fm2 s-acc sw2"), ("drill", 55, "fm s-ink sw1"))):
        x = 22 + 112 * i
        f.rect(x, 28, 72, 46, c)
        f.text(x + 36, 47, name, "tl tb")
        f.text(x + 36, 65, f"{t} s")
        if i < 2:
            f.line(x + 76, 51, x + 108, 51, "ln", "ahs")
    f.text(170, 96, "bottleneck")
    f.line(170, 84, 170, 78, "ln", "ahs", False)
    f.text(170, 112, "one finished part every 90 s", "ts")
    return f

if __name__ == "__main__":
    run(FIGS)
