# data/eng.failure.figs.py: figures of eng.failure.  Run: py data/eng.failure.figs.py all
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4figs import *

@fig("dbtt", "Impact energy against temperature (typical shapes). The steel loses its toughness when cold; aluminium does not.")
def _():
    f = Fig(330, 232, "Graph of Charpy impact energy against temperature. The curve for a structural steel is low and flat at low temperature, rises steeply through a transition zone and is high and flat when warm. The curve for aluminium is nearly level at all temperatures.")
    X = lambda t: 40 + 2.3 * (t + 60); Y = lambda e: 190 - 1.4 * e
    axes(f, 40, 190, 316, 22, [(v, str(v).replace("-", "−")) for v in (-60, -40, -20, 0, 20, 40, 60)], [(v, str(v)) for v in (20, 60, 100)], X, Y)
    st = [(t, 8 + 92 / (1 + math.exp(-(t + 8) / 10))) for t in range(-60, 61, 4)]
    f.poly(thin([(X(t), Y(e)) for t, e in st]), "c1 sw2")
    f.poly([(X(-60), Y(38)), (X(60), Y(43))], "c2 sw2 dash")
    f.text(X(36), Y(100) - 8, "steel"); f.text(X(38), Y(43) + 18, "aluminium")
    f.text(X(-56), Y(100) + 4, "transition zone", "tl", "start"); f.line(X(-18), Y(92), X(-12), Y(55), "ln-m thin", "ahs", False)
    f.text(8, 14, "impact energy / J", "tl", "start"); f.text(186, 226, "temperature / °C"); return f

@fig("goodman", "The Goodman line for the chapter's steel, with a safety factor of 1. A cycle whose mean and amplitude plot below the line should not fail by fatigue.")
def _():
    f = Fig(330, 222, "Graph of stress amplitude against mean stress. A straight line falls from 200 megapascals at zero mean to zero at a mean of 410 megapascals, the tensile strength. A point on the line at mean 100 has amplitude 151. Safe cycles lie below the line.")
    X = lambda m: 46 + 0.62 * m; Y = lambda a: 180 - 0.66 * a
    axes(f, 46, 180, 316, 22, [(v, str(v)) for v in (0, 100, 200, 300, 400)], [(v, str(v)) for v in (50, 100, 150, 200)], X, Y)
    a100 = 200 * (1 - 100 / 410); assert round(a100) == 151
    f.line(X(0), Y(200), X(410), Y(0), "c1 sw2")
    f.line(X(100), Y(0), X(100), Y(a100), "ln-m thin dash", None, False); f.line(X(0), Y(a100), X(100), Y(a100), "ln-m thin dash", None, False)
    f.raw(f'<circle class="fi" cx="{n(X(100))}" cy="{n(Y(a100))}" r="3.5"/>')
    f.text(X(100) + 8, Y(a100) - 8, "(100, 151)", "tl", "start")
    f.text(X(215), Y(30), "safe"); f.text(X(300), Y(105), "fails")
    f.text(8, 14, "amplitude / MPa", "tl", "start"); f.text(186, 216, "mean stress / MPa"); return f

@fig("cracks", "Two standard cracks in a wide plate under tension. An edge crack of depth a has Y = 1.12; a central crack of total length 2a has Y = 1.")
def _():
    f = Fig(330, 190, "Two plates pulled from top and bottom. Left: a crack of depth a running in from the edge. Right: a crack of total length 2a in the middle of the plate.")
    for x0 in (30, 190):
        f.raw(f'<rect class="fm s-ink sw1" x="{x0}" y="42" width="110" height="104"/>')
        for dx in (25, 55, 85):
            f.line(x0 + dx, 40, x0 + dx, 22, "c1 sw2", "ahs"); f.line(x0 + dx, 148, x0 + dx, 166, "c1 sw2", "ahs")
    f.text(85, 14, "σ"); f.text(245, 14, "σ")
    f.raw('<path class="ln thick" d="M30 94H68"/><path class="ln thick" d="M225 94H265"/>')
    f.line(30, 108, 68, 108, "ln-m thin"); f.line(30, 103, 30, 113, "ln-m thin"); f.line(68, 103, 68, 113, "ln-m thin"); f.text(49, 126, "a")
    f.line(225, 108, 265, 108, "ln-m thin"); f.line(225, 103, 225, 113, "ln-m thin"); f.line(265, 103, 265, 113, "ln-m thin"); f.text(245, 126, "2a")
    f.text(85, 184, "edge crack"); f.text(245, 184, "central crack"); return f

@fig("cycle", "A repeated stress cycle. The mean stress is the middle of the swing, the amplitude is half of it, and the range is the whole of it.")
def _():
    f = Fig(330, 220, "A wave of stress against time between a minimum of 20 and a maximum of 180 megapascals. A dashed line marks the mean, 100. The amplitude of 80 is the distance from the mean to a peak; the range of 160 is from trough to peak.")
    Y = lambda s: 190 - 0.85 * s; X = lambda t: 46 + 200 * t
    f.line(46, 190, 310, 190, "ax"); f.line(46, 190, 46, 22, "ax")
    pts = [(X(k / 80), Y(100 - 80 * math.cos(k / 80 * 2 * math.pi * 1.5))) for k in range(81)]
    f.poly(thin(pts), "c1 sw2")
    f.line(46, Y(100), 300, Y(100), "ln-m thin dash")
    for s in (20, 100, 180): f.line(42, Y(s), 46, Y(s), "ln-m thin", None, False); f.text(39, Y(s) + 4, str(s), "ts", "end")
    f.line(X(1 / 3), Y(100), X(1 / 3), Y(180) + 2, "c2 sw2", "ahs"); f.text(X(1 / 3), 28, "amplitude 80")
    f.line(276, Y(20), 276, Y(180), "c2 sw2", "ahs"); f.text(281, Y(60), "range", "tl", "start")
    f.text(X(2 / 3), Y(100) - 7, "mean 100")
    f.text(8, 12, "σ / MPa", "tl", "start"); f.text(180, 212, "time"); return f

A, B = 360, 0.085
def sn(N, a=A, b=B, lim=200): return max(a * (N / 1000) ** (-b), lim)
@fig("sn", "S–N curves (invented but typical). The steel levels off at its fatigue limit; the aluminium alloy keeps falling.")
def _():
    f = Fig(340, 250, "Stress amplitude against number of cycles on a log scale from a thousand to a hundred million. The steel curve falls from 360 megapascals to 200 at about a million cycles and then stays level. The aluminium curve falls from 250 and keeps falling, to about 63.")
    X = lambda N: 48 + 56 * (math.log10(N) - 3); Y = lambda s: 204 - 0.45 * s
    axes(f, 48, 204, 332, 22, [(10 ** k, "10" + "³⁴⁵⁶⁷⁸"[k - 3]) for k in range(3, 9)], [(v, str(v)) for v in (100, 200, 300, 400)], X, Y)
    Ns = [10 ** (3 + k / 8) for k in range(41)]
    f.poly(thin([(X(N), Y(sn(N))) for N in Ns]), "c1 sw2")
    f.poly(thin([(X(N), Y(sn(N, 250, 0.12, 0))) for N in Ns]), "c2 sw2 dash")
    f.text(X(1e7), Y(200) - 8, "steel"); f.text(X(3e5), Y(100) + 24, "aluminium alloy")
    f.text(X(2.2e6), Y(272), "fatigue limit", "tl", "start"); f.line(X(2.1e6), Y(264), X(1.3e6), Y(206), "ln-m thin", "ahs", False)
    f.text(8, 14, "stress amplitude / MPa", "tl", "start"); f.text(190, 242, "cycles to failure, N (log scale)"); return f

@fig("beach", "A fatigue fracture surface on a shaft. Beach marks curve around the starting point; the rough zone is where the last of the metal tore apart.")
def _():
    f = Fig(330, 210, "Cross-section of a broken round shaft. A crack starts at a point on the lower edge. Curved beach marks spread out from it over a smooth area. The upper part is rough, the final fast fracture.")
    cx, cy, R = 120, 105, 80
    f.raw(f'<circle class="fm s-ink sw1" cx="{cx}" cy="{cy}" r="{R}"/>')
    ox, oy = cx, cy + R
    # rough zone: the cap above the last beach mark (arc of radius 112 about the origin)
    r = 112
    hy = oy - (r * r) / (2 * R); hx = math.sqrt(R * R - (hy - cy) ** 2)
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(cx - hx)} {n(hy)}A{R} {R} 0 0 1 {n(cx + hx)} {n(hy)}A{r} {r} 0 0 0 {n(cx - hx)} {n(hy)}Z"/>')
    import random; random.seed(3)
    dots = []
    while len(dots) < 40:
        x, yy = random.uniform(cx - R, cx + R), random.uniform(cy - R, cy + R)
        if math.hypot(x - cx, yy - cy) < R - 6 and math.hypot(x - ox, yy - oy) > r + 6: dots.append((x, yy))
    f.raw('<path class="ln thin" d="' + "".join(f"M{n(x)} {n(y_)}l3 -4l2 3" for x, y_ in dots) + '"/>')
    for rr in (22, 40, 60, 84):
        yy = oy - rr * rr / (2 * R); xx = math.sqrt(R * R - (yy - cy) ** 2)
        f.raw(f'<path class="ln thin" d="M{n(cx - xx)} {n(yy)}A{rr} {rr} 0 0 1 {n(cx + xx)} {n(yy)}"/>')
    f.raw(f'<circle class="fi" cx="{ox}" cy="{oy}" r="4"/>')
    f.line(214, 186, ox + 8, oy, "ln-m thin", "ahs", False); f.text(218, 190, "crack starts", "tl", "start")
    f.line(214, 130, 160, 138, "ln-m thin", "ahs", False); f.text(218, 130, "beach marks", "tl", "start")
    f.line(214, 46, 160, 56, "ln-m thin", "ahs", False); f.text(218, 46, "rough, fast", "tl", "start"); f.text(218, 62, "final fracture", "tl", "start")
    return f

# creep test of the worked example: hours, strain %
CREEP = [(0, 0.15), (500, 0.50), (1000, 0.63), (2000, 0.78), (4000, 1.08), (6000, 1.38), (7000, 1.62), (7600, 2.05), (7800, 2.45)]
@fig("creep", "A creep test at constant load and temperature: the data of the worked example below. The strain jumps on loading, then creeps in three stages.")
def _():
    f = Fig(340, 250, "Strain against time in hours. An instant strain of 0.15 percent, a primary stage where the curve rises quickly then slows, a long straight secondary stage, and a tertiary stage that bends sharply upwards to rupture at 7800 hours.")
    X = lambda t: 46 + 0.035 * t; Y = lambda e: 204 - 62 * e
    axes(f, 46, 204, 332, 22, [(t, str(t)) for t in (0, 2000, 4000, 6000, 8000)], [(v, f"{v:.1f}") for v in (0.5, 1.0, 1.5, 2.0, 2.5)], X, Y)
    p = [(X(t), Y(e)) for t, e in CREEP]
    f.raw(f'<path class="c1 sw2" d="M{n(p[0][0])} {n(p[0][1])}Q{n(X(60))} {n(Y(0.42))} {n(p[1][0])} {n(p[1][1])}Q{n(X(750))} {n(Y(0.565))} {n(p[2][0])} {n(p[2][1])}Q{n(X(1500))} {n(Y(0.71))} {n(p[3][0])} {n(p[3][1])}L{n(p[5][0])} {n(p[5][1])}Q{n(X(7000))} {n(Y(1.53))} {n(p[6][0])} {n(p[6][1])}Q{n(X(7450))} {n(Y(1.78))} {n(p[7][0])} {n(p[7][1])}L{n(p[8][0])} {n(p[8][1])}"/>')
    for x, y in p: f.raw(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="3"/>')
    f.segs += [(*p[i], *p[i + 1]) for i in range(len(p) - 1)]
    for t in (1500, 6200): f.line(X(t), 204, X(t), 40, "ln-m thin dash", None, False)
    f.text(X(750), 34, "primary", "ts"); f.text(X(3850), 34, "secondary", "ts"); f.text(X(7200), 34, "tertiary", "ts")
    x, y = p[-1]; f.raw(f'<path class="ln sw2" d="M{n(x-4)} {n(y-4)}l8 8M{n(x-4)} {n(y+4)}l8 -8"/>')
    f.text(x - 8, y + 2, "rupture", "tl", "end")
    f.text(8, 14, "strain / %", "tl", "start"); f.text(190, 242, "time / hours"); return f

run()
