# data/eng.trusses.figs.py: solves every truss of eng.trusses and draws its figures from the solution.
# Run: py data/eng.trusses.figs.py [name ...|all]   (prints compact SVG; with no name lists label clashes only)
import sys, os, importlib.util
from math import hypot

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("st", os.path.join(here, "eng.statics.figs.py"))
st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)   # Fig class and support symbols
Fig, n, force, pin, roller, hatch, wall, dim, vdim = st.Fig, st.n, st.force, st.pin, st.roller, st.hatch, st.wall, st.dim, st.vdim

def solve(nodes, members, supports, loads):
    """nodes {name:(x,y)}, members ['AB',...], supports {name:'pin'|'roller'}, loads {name:(Fx,Fy)} with Fy up positive.
    Returns (member forces, tension positive; reactions {name:(Rx,Ry)}), or None for a mechanism."""
    names = list(nodes); unk = [("m", m) for m in members]
    for s, kind in supports.items():
        if kind == "pin": unk.append(("x", s))
        unk.append(("y", s))
    N = 2 * len(names)
    if len(unk) != N: return None
    A = [[0.0] * (N + 1) for _ in range(N)]
    for k, (kind, v) in enumerate(unk):
        if kind == "m":
            a, b = v[0], v[1]; dx, dy = nodes[b][0] - nodes[a][0], nodes[b][1] - nodes[a][1]; L = hypot(dx, dy)
            A[2 * names.index(a)][k] += dx / L; A[2 * names.index(a) + 1][k] += dy / L
            A[2 * names.index(b)][k] -= dx / L; A[2 * names.index(b) + 1][k] -= dy / L
        else: A[2 * names.index(v) + (kind == "y")][k] = 1
    for s, (fx, fy) in loads.items():
        A[2 * names.index(s)][N] -= fx; A[2 * names.index(s) + 1][N] -= fy
    for c in range(N):
        p = max(range(c, N), key=lambda r: abs(A[r][c]))
        if abs(A[p][c]) < 1e-9: return None
        A[c], A[p] = A[p], A[c]
        for r in range(N):
            if r != c and A[r][c]:
                f = A[r][c] / A[c][c]; A[r] = [u - f * v for u, v in zip(A[r], A[c])]
    x = [A[i][N] / A[i][i] for i in range(N)]
    F, R = {}, {s: [0.0, 0.0] for s in supports}
    for k, (kind, v) in enumerate(unk):
        if kind == "m": F[v] = 0.0 if abs(x[k]) < 1e-9 else x[k]
        else: R[v][kind == "y"] = x[k]
    return F, R

# ---- the trusses of the chapter ----
def roof(h=3.0):      # 3-4-5 roof: A, C, B along the bottom, D at the apex
    return dict(A=(0, 0), C=(4, 0), B=(8, 0), D=(4, h)), ["AD", "DB", "AC", "CB", "CD"], {"A": "pin", "B": "roller"}
def fink():           # roof with inner members, for zero-force members
    nodes = dict(A=(0, 0), G=(2, 0), H=(4, 0), I=(6, 0), B=(8, 0), E=(2, 1.5), D=(4, 3), F=(6, 1.5))
    return nodes, ["AG", "GH", "HI", "IB", "AE", "ED", "DF", "FB", "GE", "HD", "IF", "EH", "FH"], {"A": "pin", "B": "roller"}
def warren(h=2.6):    # footbridge: 4 panels of 3 m
    nodes = dict(A=(0, 0), B=(3, 0), C=(6, 0), D=(9, 0), E=(12, 0), F=(1.5, h), G=(4.5, h), H=(7.5, h), I=(10.5, h))
    return nodes, ["AB", "BC", "CD", "DE", "FG", "GH", "HI", "AF", "FB", "BG", "GC", "CH", "HD", "DI", "IE"], {"A": "pin", "E": "roller"}
def cantilever():     # wall truss: 2 m panels, 1.5 m deep, load at the tip C
    nodes = dict(A=(0, 1.5), B=(2, 1.5), C=(4, 1.5), D=(2, 0), E=(0, 0))
    return nodes, ["AB", "BC", "CD", "BD", "AD", "ED"], {"A": "pin", "E": "pin"}
def layout(kind, h=2.6):   # 6 panels of 2 m
    bot = "ABCDEFG"; nodes = {c: (2 * i, 0) for i, c in enumerate(bot)}
    mem = [bot[i] + bot[i + 1] for i in range(6)]
    if kind == "warren":
        top = "HIJKLM"; nodes.update({c: (2 * i + 1, h) for i, c in enumerate(top)})
        mem += [top[i] + top[i + 1] for i in range(5)]
        for i, c in enumerate(top): mem += [bot[i] + c, c + bot[i + 1]]
    else:
        top = "HIJKL"; nodes.update({c: (2 * (i + 1), h) for i, c in enumerate(top)})
        mem += [top[i] + top[i + 1] for i in range(4)] + ["AH", "LG"] + [top[i] + bot[i + 1] for i in range(5)]
        mem += ["HC", "ID", "KD", "LE"] if kind == "pratt" else ["BI", "CJ", "JE", "KF"]
    return nodes, mem, {"A": "pin", "G": "roller"}

def sol(t, loads): return solve(t[0], t[1], t[2], loads)
ROOF = sol(roof(), {"D": (0, -12)}); ROOF2 = sol(roof(), {"D": (0, -12), "C": (0, -6)})
FINK = sol(fink(), {"D": (0, -12)})
WAR = sol(warren(), {j: (0, -12) for j in "BCD"})
CAN = sol(cantilever(), {"C": (0, -10)})
LAY = {k: sol(layout(k), {j: (0, -10) for j in "BCDEF"}) for k in ("warren", "pratt", "howe")}

def tc(v): return "0" if abs(v) < 0.05 else f"{abs(v):.1f} {'T' if v > 0 else 'C'}"
def style(v, big):
    """class and width: solid = tension, dashed = compression, thin grey = no force; thicker = larger"""
    if abs(v) < 0.05: return "ln-m", 1.2
    return ("c1" if v > 0 else "c2 dash"), 1.6 + 3.4 * abs(v) / big

def draw(f, t, F, X, Y, big, joints=True):
    nodes, mem, sup = t
    for m in mem:
        c, w = style(F[m], big); a, b = nodes[m[0]], nodes[m[1]]
        x1, y1, x2, y2 = X(a[0]), Y(a[1]), X(b[0]), Y(b[1])
        f.raw(f'<path class="{c}" style="stroke-width:{w:.1f}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>'); f.segs.append((x1, y1, x2, y2))
    if joints:
        for name, p in nodes.items(): f.circle(X(p[0]), Y(p[1]), 3, "fp s-ink sw1")

def supports_of(f, t, X, Y):
    nodes, _, sup = t
    for s, kind in sup.items(): (pin if kind == "pin" else roller)(f, X(nodes[s][0]), Y(nodes[s][1]) + 3)

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("square", "Four pinned bars can fold flat. A fifth bar along a diagonal makes two triangles, and a triangle cannot change shape unless a bar changes length.")
def _():
    f = Fig(340, 190, "Left: a square of four bars joined by pins, pushed sideways at the top; it leans over into a parallelogram, drawn dashed. Right: the same square with one diagonal bar, pushed the same way; it holds its shape.")
    for x0, brace, head in ((36, False, "four bars"), (206, True, "with a diagonal")):
        top, bot = 50, 140; x1 = x0 + 90
        f.text((x0 + x1) / 2, 16, head, "tl tb")
        hatch(f, x0 - 14, x1 + 24, bot + 8)
        if not brace:
            f.poly([(x0, bot), (x0 + 34, top + 7), (x1 + 34, top + 7), (x1, bot)], "ln-m thin dash", False, False)
        f.poly([(x0, bot), (x0, top), (x1, top), (x1, bot)], "ln sw3", False, False)
        f.line(x0, bot, x1, bot, "ln sw3", check=False)
        if brace: f.line(x0, bot, x1, top, "c1 sw3", check=False)
        for x, y in ((x0, top), (x1, top), (x0, bot), (x1, bot)): f.circle(x, y, 4.5, "fp s-ink sw1")
        f.line(x0 - 28, top, x0 - 7, top, "c2 sw2", True)
    f.text(99, 176, "a mechanism", "tl"); f.text(251, 176, "stiff", "tl")
    return f

@fig("count", "Both frames have 9 members, 3 reactions and 6 joints, so both pass the count. Only the first is stiff: in the second, one panel has a spare bar and the other can still fold.")
def _():
    f = Fig(340, 250, "Two frames, each of two square panels on a pin and a roller. First: one diagonal in each panel; it is stiff. Second: two diagonals in the left panel and none in the right; the right panel can fold, shown dashed.")
    for y0, bad in ((20, False), (135, True)):
        X = lambda x: 90 + 75 * x; Y = lambda y: y0 + 62 * (1 - y)
        if bad: f.poly([(X(1), Y(0)), (X(1), Y(1)), (X(2) + 2, Y(1) + 24), (X(2), Y(0))], "ln-m thin dash", False, False)
        for a, b in (((0, 0), (1, 0)), ((1, 0), (2, 0)), ((0, 1), (1, 1)), ((1, 1), (2, 1)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1))):
            f.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), "ln sw2", check=False)
        for a, b in (((0, 0), (1, 1)), ((0, 1), (1, 0)) if bad else ((1, 1), (2, 0))):
            f.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), "c1 sw2", check=False)
        for i in range(3):
            for j in range(2): f.circle(X(i), Y(j), 3.5, "fp s-ink sw1")
        pin(f, X(0), Y(0) + 3); roller(f, X(2), Y(0) + 3)
        f.text(12, y0 + 36, "folds" if bad else "stiff", "tl tb", "start")
    return f

def roof_fig(F, label, loadC):
    f = Fig(340, 232 if not loadC else 244, label)
    t = roof(); X = lambda x: 34 + 34 * x; Y = lambda y: 160 - 34 * y
    draw(f, t, F[0], X, Y, 15); supports_of(f, t, X, Y)
    k = 2.4
    force(f, X(4), Y(3) - 3 - 12 * k, 0, -12, k, "ln sw2"); f.text(X(4) + 8, Y(3) - 3 - 12 * k + 12, "12 kN", "tl", "start")
    for s, x in (("A", 0), ("B", 8)):
        r = F[1][s][1]; force(f, X(x), Y(0) + 19, 0, r, k, "c3 sw2", head=True); f.text(X(x), Y(0) + 33 + r * k, f"{r:.0f} kN")
    f.text(X(0) - 10, Y(0), "A", "tl", "end"); f.text(X(8) + 10, Y(0), "B", "tl", "start"); f.text(X(4) - 10, Y(3) - 2, "D", "tl", "end"); f.text(X(4) - 6, Y(0) + 17, "C", "tl", "end")
    f.text(X(2) - 8, Y(1.5) - 10, tc(F[0]["AD"]), "tl", "end"); f.text(X(6) + 8, Y(1.5) - 10, tc(F[0]["DB"]), "tl", "start")
    f.text(X(2.2), Y(0) + 17, tc(F[0]["AC"])); f.text(X(5.8), Y(0) + 17, tc(F[0]["CB"]))
    f.text(X(4) + 7, Y(1.0), tc(F[0]["CD"]), "tl", "start")
    if loadC:
        force(f, X(4), Y(0) + 5, 0, -6, k * 1.4, "ln sw2"); f.text(X(4), Y(0) + 5 + 6 * k * 1.4 + 15, "6 kN")
    return f

@fig("roof", "The 3-4-5 roof truss solved. Solid members are in tension (T), dashed members in compression (C), and the thin vertical carries nothing under this load.")
def _():
    return roof_fig(ROOF, "Roof truss with span 8 metres and height 3 metres carrying 12 kilonewtons at the apex D. Reactions 6 kilonewtons at A and B. Rafters AD and DB carry 10 kilonewtons compression, bottom members AC and CB 8 kilonewtons tension, and the vertical CD carries nothing.", False)

@fig("zero", "With 12 kN at the apex, five of the thirteen members carry nothing: the thin lines. The rest behave as one plain triangle.")
def _():
    f = Fig(340, 190, "A roof truss with rafters, a bottom chord, three verticals and two inner diagonals, loaded at the apex D. Members GE, IF, HD, EH and FH carry no force and are drawn thin. The rafters are in compression and the bottom chord in tension.")
    t = fink(); X = lambda x: 34 + 34 * x; Y = lambda y: 150 - 34 * y
    draw(f, t, FINK[0], X, Y, 14); supports_of(f, t, X, Y)
    force(f, X(4), Y(3) - 34, 0, -12, 2.4, "ln sw2"); f.text(X(4) + 8, Y(3) - 22, "12 kN", "tl", "start")
    f.text(X(0) - 10, Y(0), "A", "tl", "end"); f.text(X(8) + 10, Y(0), "B", "tl", "start"); f.text(X(4) - 10, Y(3) - 2, "D", "tl", "end")
    for c, x in (("G", 2), ("H", 4), ("I", 6)): f.text(X(x), Y(0) + 17, c)
    f.text(X(2) - 8, Y(1.5) - 6, "E", "tl", "end"); f.text(X(6) + 8, Y(1.5) - 6, "F", "tl", "start")
    return f

@fig("warren", "The left half of the footbridge truss with its forces in kN; the right half is a mirror image. Solid: tension. Dashed: compression. Thicker lines carry more.")
def _():
    f = Fig(340, 262, "Left half of a Warren footbridge truss, 2.6 metres deep with 3 metre panels, carrying 12 kilonewtons at each inner bottom joint, reaction 18 kilonewtons at A. Forces: AF 20.8 compression, FB 20.8 tension, BG 6.9 compression, GC 6.9 tension, AB 10.4 tension, BC 24.2 tension, FG 20.8 compression, GH 27.7 compression.")
    nodes, mem, sup = warren(); F = WAR[0]
    X = lambda x: 28 + 47 * x; Y = lambda y: 170 - 47 * y
    half = {k: v for k, v in nodes.items() if k in "ABCFG"}
    half["H"] = (6, 2.6)
    ml = ["AB", "BC", "FG", "GH", "AF", "FB", "BG", "GC"]
    draw(f, (half, ml, sup), F, X, Y, 28, joints=False)
    for k in "ABCFG": f.circle(X(nodes[k][0]), Y(nodes[k][1]), 3, "fp s-ink sw1")
    pin(f, X(0), Y(0) + 3)
    f.line(X(6), 24, X(6), 224, "ln-m thin dot"); f.text(X(6) - 4, 18, "line of symmetry", "ts", "end")
    k = 1.8
    force(f, X(0), Y(0) + 19, 0, 18, k, "c3 sw2", head=True); f.text(X(0) + 7, Y(0) + 48, "18 kN", "tl", "start")
    for c in "BC":
        x = nodes[c][0]; force(f, X(x), Y(0) + 5, 0, -12, k, "ln sw2"); f.text(X(x) - 6, Y(0) + 44, "12 kN", "tl", "end")
    f.text(X(0) - 9, Y(0) - 3, "A", "tl", "end"); f.text(X(3) - 5, Y(0) + 17, "B", "tl", "end"); f.text(X(6) + 9, Y(0) + 4, "C", "tl", "start")
    f.text(X(1.5), Y(2.6) - 8, "F"); f.text(X(4.5), Y(2.6) - 8, "G")
    f.text(X(1.5) + 6, Y(0) + 17, "10.4 T"); f.text(X(4.5), Y(0) + 17, "24.2 T")
    f.text(X(3), Y(2.6) - 9, "20.8 C"); f.text(X(5.4), Y(2.6) - 9, "27.7 C")
    mid = lambda a, b: ((X(nodes[a][0]) + X(nodes[b][0])) / 2, (Y(nodes[a][1]) + Y(nodes[b][1])) / 2)
    x, y = mid("A", "F"); f.text(x - 9, y - 4, "20.8 C", "tl", "end")
    x, y = mid("F", "B"); f.text(x - 9, y + 18, "20.8 T", "tl", "end")
    x, y = mid("B", "G"); f.text(x - 7, y - 10, "6.9 C", "tl", "end")
    x, y = mid("G", "C"); f.text(x - 12, y + 16, "6.9 T", "tl", "end")
    f.text(170, 250, "forces in kN", "ts")
    return f

@fig("section", "The part of the truss to the left of the cut, as a free body. The three cut members now act as external forces, drawn here in their true directions and to scale.")
def _():
    f = Fig(340, 240, "The footbridge truss cut through GH, GC and BC. The left part has the reaction 18 kilonewtons up at A, 12 kilonewtons down at B, a force of 27.7 kilonewtons at G pushing left along GH, 6.9 kilonewtons at G pulling down and right along GC, and 24.2 kilonewtons at B-side pulling right along BC.")
    nodes, mem, sup = warren(); X = lambda x: 26 + 36 * x; Y = lambda y: 150 - 36 * y
    for m in ("AB", "AF", "FB", "BG", "FG"):
        a, b = nodes[m[0]], nodes[m[1]]; f.line(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), "ln sw2")
    for c in "ABFG": f.circle(X(nodes[c][0]), Y(nodes[c][1]), 3, "fp s-ink sw1")
    Gx, Gy = X(4.5), Y(2.6)
    cut = 5.25
    f.line(Gx, Gy, X(cut), Gy, "ln sw2", check=False); f.line(X(3), Y(0), X(cut), Y(0), "ln sw2", check=False); f.line(Gx, Gy, X(cut), Y(1.3), "ln sw2", check=False)
    f.line(X(cut) + 3, 24, X(cut) - 14, 176, "ln-m dash", check=False); f.text(X(cut) + 12, 186, "cut", "ts", "start")
    k = 2.4
    force(f, X(cut) + 2, Gy, WAR[0]["GH"], 0, k, "c2 sw2", head=False) if False else force(f, Gx + 4, Gy, WAR[0]["GH"], 0, k, "c2 sw2", head=True)
    dx, dy = 1.5 / hypot(1.5, 2.6), -2.6 / hypot(1.5, 2.6)
    v = WAR[0]["GC"]; force(f, X(cut), Y(1.3), v * dx, v * dy, k, "c1 sw2")
    force(f, X(cut), Y(0), WAR[0]["BC"], 0, k, "c1 sw2")
    force(f, X(0), Y(0) + 5, 0, 18, k, "c3 sw2", head=True); force(f, X(3), Y(0) + 4, 0, -12, k, "ln sw2")
    f.text(X(0) + 8, Y(0) + 40, "18 kN", "tl", "start"); f.text(X(3) - 7, Y(0) + 30, "12 kN", "tl", "end")
    f.text(Gx + 40, Gy - 9, "27.7 kN", "tl", "start"); f.text(X(cut) + 16, Y(0.75), "6.9 kN", "tl", "start"); f.text(X(cut) + 30, Y(0) + 17, "24.2 kN", "tl", "start")
    f.text(X(0) - 7, Y(0) - 4, "A", "tl", "end"); f.text(X(3) + 6, Y(0) + 17, "B", "tl", "start"); f.text(X(1.5) - 7, Y(2.6), "F", "tl", "end"); f.text(Gx - 4, Gy - 9, "G", "tl", "end")
    return f

@fig("cantilever", "A wall truss with 10 kN at its tip. The vertical BD carries nothing; the pins on the wall pull at the top and push at the bottom.")
def _():
    f = Fig(340, 206, "Cantilever truss fixed to a wall by pins at A (top) and E (bottom), 1.5 metres apart, reaching 4 metres out to the tip C, which carries 10 kilonewtons. AB and BC are in 13.3 kilonewtons tension, AD in 16.7 tension, CD in 16.7 compression, ED in 26.7 compression, and BD carries nothing.")
    t = cantilever(); F = CAN[0]; X = lambda x: 74 + 56 * x; Y = lambda y: 138 - 56 * y
    wall(f, X(0) - 16, 30, 166)
    draw(f, t, F, X, Y, 28)
    for c in "AE": f.line(X(0) - 16, Y(t[0][c][1]), X(0) - 3, Y(t[0][c][1]), "ln sw2", check=False)
    force(f, X(4), Y(1.5) + 5, 0, -10, 4.2, "ln sw2"); f.text(X(4) + 4, Y(1.5) + 28, "10 kN", "tl", "start")
    for c, x, y, a in (("A", 0, 1.5, "s"), ("B", 2, 1.5, "s"), ("C", 4, 1.5, "s")): f.text(X(x), Y(y) - 27, c)
    f.text(X(2), Y(0) + 18, "D"); f.text(X(0), Y(0) + 18, "E")
    f.text(X(1), Y(1.5) - 9, tc(F["AB"])); f.text(X(3), Y(1.5) - 9, tc(F["BC"]))
    f.text(X(1) - 12, Y(0.75) + 16, tc(F["AD"]), "tl", "end"); f.text(X(3) + 6, Y(0.75) + 18, tc(F["CD"]), "tl", "start")
    f.text(X(1), Y(0) + 18, tc(F["ED"])); f.text(X(2) + 6, Y(0.75), "0", "tl", "start")
    return f

@fig("layouts", "Three layouts with the same span, depth and loads. Solid: tension. Dashed: compression. Thicker means a larger force; thin lines carry nothing.")
def _():
    f = Fig(340, 404, "Warren, Pratt and Howe trusses, each with six panels and 10 kilonewtons at every inner bottom joint. Warren: the diagonals alternate between tension and compression. Pratt: the inner diagonals are in tension and the inner verticals in compression. Howe: the inner diagonals are in compression and the verticals in tension.")
    for i, (kind, head) in enumerate((("warren", "Warren"), ("pratt", "Pratt"), ("howe", "Howe"))):
        y0 = 92 + i * 134
        t = layout(kind); F = LAY[kind][0]; X = lambda x: 26 + 24 * x; Y = lambda y: y0 - 24 * y
        f.text(8, y0 - 74, head, "tl tb", "start")
        draw(f, t, F, X, Y, 60); supports_of(f, t, X, Y)
        for c in "BCDEF":
            x = t[0][c][0]; f.line(X(x), Y(0) + 5, X(x), Y(0) + 22, "ln", True)
        if kind == "pratt":
            f.text(X(3) + 6, Y(2.6) - 8, "diagonals T", "tl")
        if kind == "howe":
            f.text(X(3) + 6, Y(2.6) - 8, "diagonals C", "tl")
    f.text(332, 18, "10 kN at each arrow", "ts", "end")
    return f

# ---- A-frame trestle: feet 1.2 m apart, 1.8 m high, tie at 0.6 m, 700 N on a step 1.2 m up leg AC
RBf = 700 * 0.4 / 1.2; RAf = 700 - RBf; Tt = RBf * 0.6 / 1.2
@fig("aframe", "An A-frame with a person on one leg, and the free-body diagram of the other leg, BC. Leg BC carries forces at three points, so it can be solved on its own.")
def _():
    f = Fig(340, 250, f"Left: an A-frame with legs AC and BC pinned at the top C, a tie DE between them near the bottom and a 700 newton load on a step of leg AC. Right: leg BC alone, with the floor force {RBf:.0f} newtons up at B, the tie force {Tt:.0f} newtons to the left at E, and at C the pin force components {Tt:.0f} newtons to the right and {RBf:.0f} newtons down.")
    S = 90; X = lambda x: 24 + S * x; Y = lambda y: 204 - S * y
    hatch(f, 8, 148, 208)
    f.line(X(0), Y(0), X(0.6), Y(1.8), "ln sw3", check=False); f.line(X(1.2), Y(0), X(0.6), Y(1.8), "ln sw3", check=False); f.line(X(0.2), Y(0.6), X(1.0), Y(0.6), "c2 sw2", check=False)
    f.line(X(0.4) - 12, Y(1.2), X(0.4) + 4, Y(1.2), "ln sw3", check=False)
    for x, y in ((0.6, 1.8), (0.2, 0.6), (1.0, 0.6)): f.circle(X(x), Y(y), 3.5, "fp s-ink sw1")
    force(f, X(0.4) - 9, Y(1.2) - 44, 0, -700, 0.06, "c1 sw2"); f.text(X(0.4) - 14, Y(1.2) - 28, "700 N", "tl", "end")
    f.text(X(0), 228, "A"); f.text(X(1.2), 228, "B"); f.text(X(0.6), Y(1.8) - 9, "C"); f.text(X(0.2) - 10, Y(0.6) + 4, "D", "tl", "end"); f.text(X(1.0) + 10, Y(0.6) + 4, "E", "tl", "start")
    X2 = lambda x: 160 + S * x; k = 0.2
    f.line(X2(1.2), Y(0), X2(0.6), Y(1.8), "ln sw3", check=False)
    for x, y in ((0.6, 1.8), (1.0, 0.6), (1.2, 0)): f.circle(X2(x), Y(y), 3.5, "fp s-ink sw1")
    force(f, X2(1.2), Y(0) + 4, 0, RBf, k, "c3 sw2", head=True); f.text(X2(1.2) - 7, Y(0) + 36, f"{RBf:.0f} N", "tl", "end")
    force(f, X2(1.0) - 4, Y(0.6), -Tt, 0, k * 1.6, "c2 sw2"); f.text(X2(1.0) - 46, Y(0.6) - 9, f"{Tt:.0f} N", "tl")
    force(f, X2(0.6) + 4, Y(1.8), Tt, 0, k * 1.6, "c1 sw2"); f.text(X2(0.6) + 46, Y(1.8) - 3, f"{Tt:.0f} N", "tl", "start")
    force(f, X2(0.6), Y(1.8) + 4, 0, -RBf, k, "c1 sw2"); f.text(X2(0.6) - 7, Y(1.8) + 46, f"{RBf:.0f} N", "tl", "end")
    f.text(X2(1.2) + 10, Y(0) - 2, "B", "tl", "start"); f.text(X2(0.6) - 6, Y(1.8) - 9, "C", "tl", "end"); f.text(X2(1.0) + 9, Y(0.6), "E", "tl", "start")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
