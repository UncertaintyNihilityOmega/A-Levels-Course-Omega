# data/eng.drawings.figs.py: draws the figures of eng.drawings.
# The bracket is ONE 3-D solid (two boxes, two holes). Every view is projected from it, and a ray test decides
# which parts of each edge are visible or hidden, so the views cannot disagree.
# Run: py data/eng.drawings.figs.py [name|all]
import sys, re
from math import cos, sin, radians, sqrt, pi, atan2, degrees

def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")

class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def segments(s, segs, c, check=True):
        if not segs: return
        s.o.append(f'<path class="{c}" d="' + "".join(f"M{n(a)} {n(b)}L{n(x)} {n(y)}" for a, b, x, y in segs) + '"/>')
        if check: s.segs += segs
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check:
            q = pts + [pts[0]] if close else pts
            s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def circle(s, x, y, r, c, check=True):
        s.o.append(f'<circle class="{c}" fill="none" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
        if check:
            p = [(x + r * cos(i * pi / 12), y + r * sin(i * pi / 12)) for i in range(25)]
            s.segs += [(*p[i], *p[i + 1]) for i in range(24)]
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def vtext(s, x, y, t, c="tl"):
        """text reading upwards, centred on (x, y)"""
        s.o.append(f'<text class="{c}" transform="rotate(-90 {n(x)} {n(y)})" x="{n(x)}" y="{n(y)}" text-anchor="middle">{t}</text>')
        w = len(t) * 7; s.boxes.append((x - 10, y - w / 2, x + 3, y + w / 2, t))
    def check(s, name):
        if any(not (0 <= g[0] <= s.w and 0 <= g[2] <= s.w and 0 <= g[1] <= s.h and 0 <= g[3] <= s.h) for g in s.segs): print(name, "line off the page")
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(301):
                t = i / 300; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 2 and d[0] < b[2] + 2 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

# ------------------------------------------------------------------ the part (mm)
L, W, T = 60, 40, 10          # base length (x), width (y), thickness (z)
UT, H = 12, 50                # upright thickness (x), total height (z)
D1, Y1, Z1 = 16, 20, 32       # hole through the upright, axis along x
D2, X2, Y2 = 10, 42, 20       # hole through the base, axis along z
PROFILE = [(0, 0), (L, 0), (L, T), (UT, T), (UT, H), (0, H)]   # (x, z)

def solid(x, y, z):
    if not (0 <= y <= W): return False
    if not ((0 <= x <= L and 0 <= z <= T) or (0 <= x <= UT and 0 <= z <= H)): return False
    if 0 <= x <= UT and (y - Y1) ** 2 + (z - Z1) ** 2 < (D1 / 2) ** 2: return False
    if 0 <= z <= T and (x - X2) ** 2 + (y - Y2) ** 2 < (D2 / 2) ** 2: return False
    return True

def visible(p, d):
    """is point p seen by a viewer far away in direction d (unit vector from the part to the eye)?"""
    a = (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0)
    u = (d[1] * a[2] - d[2] * a[1], d[2] * a[0] - d[0] * a[2], d[0] * a[1] - d[1] * a[0]); l = sqrt(sum(c * c for c in u)); u = tuple(c / l for c in u)
    v = (d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0])
    for k in range(8):
        du, dv = 0.04 * cos(k * pi / 4 + 0.2), 0.04 * sin(k * pi / 4 + 0.2)
        q = [p[i] + du * u[i] + dv * v[i] for i in range(3)]
        t = 0.06
        while t < 100:
            if solid(*(q[i] + t * d[i] for i in range(3))): break
            t += 0.2 if t > 1 else 0.02
        else: return True
    return False

def edges3d():
    e = []
    for y in (0, W):
        for i in range(6):
            a, b = PROFILE[i], PROFILE[(i + 1) % 6]
            e.append(((a[0], y, a[1]), (b[0], y, b[1])))
    e += [((x, 0, z), (x, W, z)) for x, z in PROFILE]
    return e

def holes():
    """(circle point function, centre, axis index, radius, the two end coordinates along the axis)"""
    r1, r2 = D1 / 2, D2 / 2
    return [(lambda end, a: (end, Y1 + r1 * cos(a), Z1 + r1 * sin(a)), (0, Y1, Z1), 0, r1, (0, UT)),
            (lambda end, a: (X2 + r2 * cos(a), Y2 + r2 * sin(a), end), (X2, Y2, 0), 2, r2, (0, T))]

# view direction d (towards the eye) and the map from 3-D to drawing millimetres (u right, v up)
VIEWS = {
    "front": ((0, -1, 0), lambda p: (p[0], p[2])),
    "left":  ((-1, 0, 0), lambda p: (W - p[1], p[2])),     # looking along +x: the front face y = 0 is on the right
    "plan":  ((0, 0, 1), lambda p: (p[0], p[1])),          # looking down: the front face is at the bottom
}

def view_lines(name):
    """visible and hidden straight lines (merged) and circles of one orthographic view, in mm"""
    d, proj = VIEWS[name]
    lines = {"vis": {}, "hid": {}}          # (orientation, coordinate) -> set of covered 0.5 mm cells
    def add(kind, a, b):
        (u1, v1), (u2, v2) = a, b
        if abs(v1 - v2) < 1e-9: key, lo, hi = ("h", round(v1, 3)), min(u1, u2), max(u1, u2)
        else: key, lo, hi = ("v", round(u1, 3)), min(v1, v2), max(v1, v2)
        lines[kind].setdefault(key, set()).update(range(round(lo * 2), round(hi * 2)))
    def straight(p, q):
        a, b = proj(p), proj(q)
        if abs(a[0] - b[0]) < 1e-9 and abs(a[1] - b[1]) < 1e-9: return       # seen end-on
        N = round(max(abs(a[0] - b[0]), abs(a[1] - b[1])) * 2)
        for i in range(N):
            s0, s1 = i / N, (i + 1) / N
            P = tuple(p[k] + (q[k] - p[k]) * s0 for k in range(3)); Q = tuple(p[k] + (q[k] - p[k]) * s1 for k in range(3))
            M = tuple((P[k] + Q[k]) / 2 for k in range(3))
            add("vis" if visible(M, d) else "hid", proj(P), proj(Q))
    for p, q in edges3d(): straight(p, q)
    circles = []
    for circ, c, axis, r, ends in holes():
        if abs(d[axis]) > 0.5:                                   # seen face-on: a circle
            near = max(ends, key=lambda e: e * d[axis])
            seen = sum(visible(circ(near, a * pi / 8 + 0.1), d) for a in range(16))
            cu, cv = proj(circ(near, 0)); cu -= (proj(circ(near, 0))[0] - proj(circ(near, pi))[0]) / 2
            cv = (proj(circ(near, pi / 2))[1] + proj(circ(near, 3 * pi / 2))[1]) / 2
            cu = (proj(circ(near, 0))[0] + proj(circ(near, pi))[0] + proj(circ(near, pi / 2))[0] + proj(circ(near, 3 * pi / 2))[0]) / 4
            cv = (proj(circ(near, 0))[1] + proj(circ(near, pi))[1] + proj(circ(near, pi / 2))[1] + proj(circ(near, 3 * pi / 2))[1]) / 4
            assert seen in (0, 16)
            circles.append(("vis" if seen else "hid", cu, cv, r))
        else:                                                    # seen from the side: two generators
            ax = [0, 0, 0]; ax[axis] = 1
            nrm = (ax[1] * d[2] - ax[2] * d[1], ax[2] * d[0] - ax[0] * d[2], ax[0] * d[1] - ax[1] * d[0])
            for sg in (1, -1):
                p, q = list(c), list(c)
                p[axis], q[axis] = ends
                for k in range(3):
                    p[k] += sg * r * nrm[k]; q[k] += sg * r * nrm[k]
                straight(tuple(p), tuple(q))
    out = {}
    for kind in ("vis", "hid"):
        segs = []
        for key, cells in lines[kind].items():
            if kind == "hid": cells = cells - lines["vis"].get(key, set())
            run = sorted(cells); i = 0
            while i < len(run):
                j = i
                while j + 1 < len(run) and run[j + 1] == run[j] + 1: j += 1
                lo, hi = run[i] / 2, (run[j] + 1) / 2
                segs.append((lo, key[1], hi, key[1]) if key[0] == "h" else (key[1], lo, key[1], hi))
                i = j + 1
        out[kind] = segs
    return out["vis"], out["hid"], circles

def chain(x1, y1, x2, y2, long=9, gap=2.5, dot=1.5):
    """long-dash dotted line as separate segments"""
    l = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2); ux, uy = (x2 - x1) / l, (y2 - y1) / l
    k = max(1, round((l - long) / (long + 2 * gap + dot))); long = (l - k * (2 * gap + dot)) / (k + 1)
    out, t = [], 0.0
    for i in range(k + 1):
        out.append((x1 + ux * t, y1 + uy * t, x1 + ux * (t + long), y1 + uy * (t + long))); t += long + gap
        if i < k: out.append((x1 + ux * t, y1 + uy * t, x1 + ux * (t + dot), y1 + uy * (t + dot))); t += dot + gap
    return out

def centres(name, e=4):
    """centre lines of both holes in a view, in mm"""
    r1, r2 = D1 / 2, D2 / 2
    if name == "front": return [(-e, Z1, UT + e, Z1), (X2, -e, X2, T + e)]
    if name == "left": return [(W - Y1 - r1 - e, Z1, W - Y1 + r1 + e, Z1), (W - Y1, Z1 - r1 - e, W - Y1, Z1 + r1 + e), (W - Y2, -e, W - Y2, T + e)]
    return [(X2 - r2 - e, Y2, X2 + r2 + e, Y2), (X2, Y2 - r2 - e, X2, Y2 + r2 + e), (-e, Y1, UT + e, Y1)]

def draw_view(f, name, x0, y0, u, centre=True):
    """x0, y0: drawing position (px) of the bottom-left corner of the view"""
    X = lambda a: x0 + u * a; Y = lambda b: y0 - u * b
    vis, hid, circles = view_lines(name)
    f.segments([(X(a), Y(b), X(c), Y(d)) for a, b, c, d in vis], "ln sw2")
    f.segments([(X(a), Y(b), X(c), Y(d)) for a, b, c, d in hid], "ln thin dash")
    for kind, cu, cv, r in circles: f.circle(X(cu), Y(cv), u * r, "ln sw2" if kind == "vis" else "ln thin dash")
    if centre:
        for a, b, c, d in centres(name): f.segments(chain(X(a), Y(b), X(c), Y(d)), "ln thin")
    return X, Y

def symbol(f, x, y, first=True):
    """projection symbol: a truncated cone seen from the side (small end left) and from its left end"""
    cone = x if first else x + 40
    circ = x + 56 if first else x + 14
    f.poly([(cone, y - 6), (cone + 26, y - 13), (cone + 26, y + 13), (cone, y + 6)], "ln sw2", True)
    f.segments(chain(cone - 6, y, cone + 32, y, 8, 2, 1.5), "ln thin")
    f.circle(circ, y, 13, "ln sw2"); f.circle(circ, y, 6, "ln sw2")
    f.segments(chain(circ - 19, y, circ + 19, y, 8, 2, 1.5) + chain(circ, y - 19, circ, y + 19, 8, 2, 1.5), "ln thin")

# ------------------------------------------------------------------ isometric
def iso(x0, y0, u): return lambda x, y, z: (x0 + u * (x + y) * cos(radians(30)), y0 + u * ((x - y) * sin(radians(30)) - z))
D_ISO = (1 / sqrt(3), -1 / sqrt(3), 1 / sqrt(3))

def iso_edges(P, f):
    curves = [[tuple(p[k] + (q[k] - p[k]) * i / 80 for k in range(3)) for i in range(81)] for p, q in edges3d()]
    for circ, c, axis, r, ends in holes():
        far = min(ends)                                       # the far rims: drawn only if the ray test sees them
        curves.append([circ(far, i * pi / 40) for i in range(81)])
    for pts in curves:
        run = []
        for i in range(len(pts) - 1):
            M = tuple((pts[i][k] + pts[i + 1][k]) / 2 for k in range(3))
            if visible(M, D_ISO):
                if not run: run = [P(*pts[i])]
                run.append(P(*pts[i + 1]))
            elif run: f.poly(simplify(run), "ln sw2"); run = []
        if run: f.poly(simplify(run), "ln sw2")

def simplify(run):
    out = [run[0]]
    for i in range(1, len(run) - 1):
        (ax, ay), (bx, by), (cx, cy) = out[-1], run[i], run[i + 1]
        if abs((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) > 0.02: out.append(run[i])
    out.append(run[-1]); return out

@fig("iso", "The bracket in isometric: an upright with a 16 mm hole and a base with a 10 mm hole. The arrows show the two directions of view used in the drawings that follow.")
def _():
    f = Fig(340, 298, "Isometric drawing of an L-shaped bracket. A flat base 60 millimetres long, 40 wide and 10 thick carries an upright 12 thick and 50 high at its left end. The upright has a 16 millimetre hole through it and the base a 10 millimetre hole. An arrow marks the direction of the front view and another the view from the left.")
    u = 2.6
    P = iso(88, 190, u)
    f.poly([P(0, 0, 0), P(L, 0, 0), P(L, 0, T), P(UT, 0, T), P(UT, 0, H), P(0, 0, H)], "f1", True, False)
    f.poly([P(L, 0, 0), P(L, W, 0), P(L, W, T), P(L, 0, T)], "f2", True, False)
    f.poly([P(UT, 0, T), P(L, 0, T), P(L, W, T), P(UT, W, T)], "f3", True, False)
    f.poly([P(UT, 0, T), P(UT, W, T), P(UT, W, H), P(UT, 0, H)], "f2", True, False)
    f.poly([P(0, 0, H), P(UT, 0, H), P(UT, W, H), P(0, W, H)], "f3", True, False)
    for circ, c, axis, r, ends in holes():
        e = max(ends)
        assert all(visible(circ(e, a * pi / 8 + 0.1), D_ISO) for a in range(16))      # the near rim is wholly seen
        pts = [P(*circ(e, i * pi / 180)) for i in range(360)]
        cx, cy = sum(q[0] for q in pts) / 360, sum(q[1] for q in pts) / 360
        big = max(pts, key=lambda q: (q[0] - cx) ** 2 + (q[1] - cy) ** 2)
        rx = sqrt((big[0] - cx) ** 2 + (big[1] - cy) ** 2); ry = min(sqrt((q[0] - cx) ** 2 + (q[1] - cy) ** 2) for q in pts)
        ang = degrees(atan2(big[1] - cy, big[0] - cx)) % 180
        f.raw(f'<ellipse class="fp s-ink sw2" cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}" transform="rotate({n(ang)} {n(cx)} {n(cy)})"/>')
    iso_edges(P, f)
    # view arrows
    ax, ay = P(30, -34, 3); bx, by = P(30, -10, 3)
    f.line(ax, ay, bx, by, "c1 sw2", "ahs"); f.text(ax - 4, ay + 18, "front view")
    cx, cy = P(-22, 0, 20); dx, dy = P(-6, 0, 20)
    f.line(cx, cy, dx, dy, "c1 sw2", "ahs"); f.text(8, 80, "view from", "tl", "start"); f.text(8, 96, "left", "tl", "start")
    return f

# ------------------------------------------------------------------ projection sets
U = 2.4

@fig("first", "First angle: each view is drawn on the far side of the front view from the direction you looked. The view from the left goes on the right, and the view from the top goes underneath. The symbol, bottom right, says which system is used.")
def _():
    f = Fig(340, 300, "First angle projection of the bracket. Front view at top left shows the L shape with hidden lines for both holes. The view from the left is drawn to its right and shows the 16 millimetre hole as a circle. The plan view from the top is drawn below the front view and shows the 10 millimetre hole as a circle. The first angle symbol is at bottom right: a cone on the left, two circles on the right.")
    draw_view(f, "front", 22, 134, U)
    draw_view(f, "left", 216, 134, U)
    draw_view(f, "plan", 22, 270, U)
    f.text(94, 160, "front view"); f.text(264, 160, "view from left"); f.text(94, 292, "view from top")
    symbol(f, 214, 224, True); f.text(264, 264, "first angle")
    return f

@fig("third", "Third angle: each view is drawn on the side you looked from. The view from the left goes on the left, and the view from the top goes above. Compare the symbol with the first-angle one.")
def _():
    f = Fig(340, 320, "Third angle projection of the same bracket. The front view is at bottom right. The view from the top is drawn above it and the view from the left is drawn to its left. The third angle symbol is at top left: two circles on the left, a cone on the right.")
    draw_view(f, "plan", 172, 126, U)
    draw_view(f, "front", 172, 286, U)
    draw_view(f, "left", 24, 286, U)
    f.text(244, 16, "view from top"); f.text(244, 312, "front view"); f.text(72, 312, "view from left")
    symbol(f, 36, 74, False); f.text(76, 116, "third angle")
    return f

# ------------------------------------------------------------------ dimensioned drawing
def head(f, x1, y1, x2, y2):
    """a narrow dimension arrowhead with its tip at (x2, y2), pointing away from (x1, y1)"""
    l = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2); ux, uy = (x2 - x1) / l, (y2 - y1) / l
    bx, by = x2 - 7 * ux, y2 - 7 * uy
    f.poly([(x2, y2), (bx - 2.3 * uy, by + 2.3 * ux), (bx + 2.3 * uy, by - 2.3 * ux)], "fi", True, False)

def hdim(f, x1, x2, y, label, from1, from2):
    """horizontal dimension at height y; from1/from2: y of the features the extension lines start at"""
    for x, fr in ((x1, from1), (x2, from2)):
        g = 3 if y > fr else -3
        f.line(x, fr + g, x, y + g, "ln thin")
    f.line(x1, y, x2, y, "ln thin")
    head(f, x2, y, x1, y); head(f, x1, y, x2, y)
    f.text((x1 + x2) / 2, y - 5, label)

def vdim(f, y1, y2, x, label, from1, from2, inside=True):
    for y, fr in ((y1, from1), (y2, from2)):
        g = 3 if x > fr else -3
        f.line(fr + g, y, x + g, y, "ln thin")
    f.line(x, y1, x, y2, "ln thin")
    head(f, x, y2, x, y1); head(f, x, y1, x, y2)
    f.vtext(x - 5, (y1 + y2) / 2, label)

@fig("dims", "A dimensioned drawing of the bracket in first angle. Every size appears once, on the view that shows it most clearly, and positions are measured from the left face and the bottom face.")
def _():
    f = Fig(356, 438, "Dimensioned first angle drawing of the bracket. Sizes in millimetres: overall length 60, base hole 42 from the left face, upright 12 thick, height 50, base 10 thick, width 40, holes 20 from the front face, upright hole diameter 16 at 32 above the bottom face, base hole diameter 10. A title block gives the name, material, general tolerance and scale.")
    X, Y = draw_view(f, "front", 46, 160, U)
    SX, SY = draw_view(f, "left", 234, 160, U)
    PX, PY = draw_view(f, "plan", 46, 300, U)
    vdim(f, Y(H), Y(0), 24, "50", X(0), X(0))
    hdim(f, X(0), X(UT), Y(H) - 14, "12", Y(H), Y(H))
    vdim(f, Y(T), Y(0), X(L) + 24, "10", X(L), X(L))
    # plan: the base hole and the length
    hdim(f, PX(0), PX(X2), PY(0) + 22, "42", PY(0), PY(Y2 - D2 / 2 - 4))
    hdim(f, PX(0), PX(L), PY(0) + 44, "60", PY(0) + 25, PY(0))
    # left view: width, hole position, hole height
    hdim(f, SX(0), SX(W), SY(0) + 28, "40", SY(0), SY(0))
    hdim(f, SX(W - Y1), SX(W), SY(H) - 14, "20", SY(Z1 + D1 / 2 + 4), SY(H))
    vdim(f, SY(Z1), SY(0), SX(W) + 19, "32", SX(W - Y1 + D1 / 2 + 4), SX(W))
    # leaders
    cx, cy, r = SX(W - Y1), SY(Z1), U * D1 / 2
    a = (cx - r * cos(radians(45)), cy - r * sin(radians(45)))
    f.line(222, 40, a[0], a[1], "ln thin"); head(f, 222, 40, *a)
    f.line(222, 40, 196, 40, "ln thin"); f.text(209, 35, "⌀16")
    cx, cy, r = PX(X2), PY(Y2), U * D2 / 2
    b = (cx + r * cos(radians(60)), cy - r * sin(radians(60)))
    ex, ey = b[0] + (b[1] - 196) / sqrt(3), 196
    f.line(ex, ey, b[0], b[1], "ln thin"); head(f, ex, ey, *b)
    f.line(ex, ey, ex + 28, ey, "ln thin"); f.text(ex + 14, ey - 5, "⌀10")
    symbol(f, 244, 244, True)
    # title block
    y = 362
    f.raw(f'<rect class="ln" fill="none" x="8" y="{y}" width="340" height="68"/>')
    f.segs += [(8, y, 348, y), (8, y + 68, 348, y + 68)]
    f.line(8, y + 23, 348, y + 23, "ln thin"); f.line(8, y + 46, 348, y + 46, "ln thin"); f.line(196, y, 196, y + 68, "ln thin")
    for i, (a, b) in enumerate((("BRACKET", "DRG No. B-001"), ("Aluminium alloy 6082", "SCALE 1:1"), ("General tol. ±0.2", "UNITS: mm"))):
        f.text(16, y + 16 + 23 * i, a, "tl", "start"); f.text(204, y + 16 + 23 * i, b, "tl", "start")
    return f

# ------------------------------------------------------------------ section
def hatch(f, X, Y, rects, step=4):
    segs = []
    for x0, z0, x1, z1 in rects:
        c = x0 - z1 + 0.01
        c = step * round(c / step)
        while c < x1 - z0:
            lo, hi = max(z0, x0 - c), min(z1, x1 - c)
            if hi - lo > 0.3: segs.append((X(c + lo), Y(lo), X(c + hi), Y(hi)))
            c += step
    f.segments(segs, "ln thin", False)

@fig("section", "Section A–A. The bracket is cut on the plane marked A–A in the top view and the front half is removed. Hatching marks the metal that the cut passed through; the holes are left blank.")
def _():
    f = Fig(340, 412, "Top view of the bracket with a cutting plane line A to A through the centres of both holes, its arrows pointing towards the back. Below it, section A-A: the L-shaped outline with 45 degree hatching where the metal was cut, and unhatched gaps at the 16 millimetre and 10 millimetre holes.")
    u = 3.2
    PX, PY = draw_view(f, "plan", 74, 140, u)
    y = PY(Y1)
    f.segments([(PX(-10), y, PX(-4), y), (PX(L + 4), y, PX(L + 10), y)], "ln thick")
    for x in (PX(-9), PX(L + 9)):
        f.line(x, y - 2, x, y - 24, "c1 sw2", "ahs"); f.text(x, y + 18, "A", "tl tb")
    f.text(170, 162, "view from top, showing the cut")
    X = lambda a: 74 + u * a; Y = lambda b: 380 - u * b
    rects = [(0, 0, X2 - D2 / 2, T), (0, T, UT, Z1 - D1 / 2), (X2 + D2 / 2, 0, L, T), (0, Z1 + D1 / 2, UT, H)]
    hatch(f, X, Y, rects, 3.5)
    x1, x2, z1, z2 = X2 - D2 / 2, X2 + D2 / 2, Z1 - D1 / 2, Z1 + D1 / 2
    for pts in ([(0, 0), (x1, 0), (x1, T), (UT, T), (UT, z1), (0, z1)], [(x2, 0), (L, 0), (L, T), (x2, T)], [(0, z2), (UT, z2), (UT, H), (0, H)]):
        f.poly([(X(a), Y(b)) for a, b in pts], "ln sw2", True)
    # edges seen beyond the cut: the far rims of the holes
    f.segments([(X(0), Y(z1), X(0), Y(z2)), (X(UT), Y(z1), X(UT), Y(z2)), (X(x1), Y(0), X(x2), Y(0)), (X(x1), Y(T), X(x2), Y(T))], "ln sw2")
    for a, b, c, d in centres("front"): f.segments(chain(X(a), Y(b), X(c), Y(d)), "ln thin")
    f.text(150, 406, "section A–A", "tl tb")
    return f

# ------------------------------------------------------------------ line types
@fig("lines", "The five line types you will meet first. Thickness matters as much as the pattern: visible edges are drawn about twice as heavy as everything else.")
def _():
    f = Fig(340, 190, "Five sample lines with their names. Thick continuous line: visible edges and outlines. Thin dashed line: hidden edges. Thin long-dash dotted line: centre lines. Thin continuous line: dimensions, leaders and hatching. Thin continuous line with zig-zags: a break, where part of a long object is left out.")
    rows = [("visible edge", "ln sw2"), ("hidden edge", "ln thin dash"), ("centre line", "chain"), ("dimension, hatching", "ln thin"), ("break line", "zig")]
    for i, (t, c) in enumerate(rows):
        y = 26 + 35 * i
        if c == "chain": f.segments(chain(14, y, 150, y, 18, 4, 3), "ln thin")
        elif c == "zig": f.poly([(14, y), (66, y), (72, y - 9), (84, y + 9), (90, y), (150, y)], "ln thin")
        else: f.line(14, y, 150, y, c)
        f.text(166, y + 5, t, "tl", "start")
    return f

# ------------------------------------------------------------------ fits
FITS = [("clearance", 0.021, 0.0, -0.007, -0.020), ("transition", 0.021, 0.0, 0.015, 0.002), ("interference", 0.021, 0.0, 0.048, 0.035)]

@fig("fits", "Tolerance zones for a 25 mm hole and three shafts, with deviations in micrometres (thousandths of a millimetre) and the vertical scale hugely enlarged. H is the hole zone and S the shaft zone. Where S lies wholly below H there is always a gap; wholly above, the shaft is always the bigger part.")
def _():
    f = Fig(340, 262, "Three pairs of tolerance zones about the zero line at 25 millimetres. Clearance fit: hole 0 to plus 21 micrometres, shaft minus 20 to minus 7. Transition fit: hole 0 to plus 21, shaft plus 2 to plus 15. Interference fit: hole 0 to plus 21, shaft plus 35 to plus 48.")
    k = 2.6; y0 = 164
    Y = lambda um: y0 - k * um
    f.line(10, y0, 330, y0, "ax", None, False)
    for i, (name, hu, hl, su, sl) in enumerate(FITS):
        x = 24 + 108 * i
        for dx, (up, lo), cls, t in ((0, (hu, hl), "f1", "H"), (40, (su, sl), "f3", "S")):
            a, b = Y(up * 1000), Y(lo * 1000)
            f.raw(f'<rect class="{cls} s-ink sw1" x="{n(x+dx)}" y="{n(a)}" width="32" height="{n(b-a)}"/>')
            f.segs += [(x + dx, a, x + dx + 32, a), (x + dx, b, x + dx + 32, b)]
            f.o.append(f'<text class="tl tb" x="{n(x+dx+16)}" y="{n((a+b)/2+5)}" text-anchor="middle">{t}</text>')
            um_up, um_lo = round(up * 1000), round(lo * 1000)
            fmt = lambda v: "0" if v == 0 else f"{v:+d}".replace("-", "−")
            f.text(x + dx + 16, a - 6, fmt(um_up), "ts")
            if not (t == "H" and um_lo == 0): f.text(x + dx + 16, b + 14, fmt(um_lo), "ts")
        f.text(x + 36, 250, name)
    f.text(10, 14, "deviation from 25.000 mm / μm", "tl", "start")
    f.text(24 + 16, y0 + 16, "0", "ts")
    return f

# ------------------------------------------------------------------ stack-up
@fig("stack", "Four spacers in a housing. The gap is what is left over, so every tolerance in the loop finds its way into it. The gap is drawn larger than life.")
def _():
    f = Fig(340, 190, "Section of a gearbox housing with an internal length of 50.00 plus or minus 0.10 millimetres holding four spacers side by side, each 12.40 plus or minus 0.08 millimetres, leaving a small gap at the right-hand end.")
    x0, s, gap = 30, 64, 22
    x1 = x0 + 4 * s + gap
    f.poly([(x0 - 16, 46), (x0, 46), (x0, 116), (x1, 116), (x1, 46), (x1 + 16, 46), (x1 + 16, 132), (x0 - 16, 132)], "f2 s-ink sw1", True)
    for i in range(4):
        f.raw(f'<rect class="f1 s-ink sw1" x="{n(x0+i*s)}" y="62" width="{s}" height="54"/>')
        f.segs += [(x0 + i * s, 62, x0 + (i + 1) * s, 62), (x0 + i * s, 62, x0 + i * s, 116), (x0 + (i + 1) * s, 62, x0 + (i + 1) * s, 116)]
        f.o.append(f'<text class="tl" x="{n(x0+i*s+s/2)}" y="94" text-anchor="middle">{i+1}</text>')
    hdim(f, x0, x1, 26, "50.00 ± 0.10", 46, 46)
    hdim(f, x0, x0 + s, 160, "12.40 ± 0.08", 132, 132) if False else None
    f.line(x0, 119, x0, 160, "ln thin"); f.line(x0 + s, 119, x0 + s, 160, "ln thin")
    f.line(x0, 156, x0 + s, 156, "ln thin"); head(f, x0 + s, 156, x0, 156); head(f, x0, 156, x0 + s, 156)
    f.text(x0, 178, "12.40 ± 0.08 each", "tl", "start")
    gx = x0 + 4 * s + gap / 2
    f.line(gx, 160, gx, 110, "c1 sw2", "ahs"); f.text(gx + 6, 178, "gap", "tl", "end")
    return f

# ------------------------------------------------------------------ diagrams
def box(f, x, y, w, h, lines, cls="f1 s-ink sw1", rx=3):
    f.raw(f'<rect class="{cls}" x="{n(x-w/2)}" y="{n(y-h/2)}" width="{n(w)}" height="{n(h)}" rx="{rx}"/>')
    a, b, c, d = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    f.segs += [(a, b, c, b), (a, d, c, d), (a, b, a, d), (c, b, c, d)]
    for i, t in enumerate(lines):
        yy = y + 5 + 16 * (i - (len(lines) - 1) / 2)
        f.o.append(f'<text class="tl" x="{n(x)}" y="{n(yy)}" text-anchor="middle">{t}</text>')

@fig("blocks", "One fan controller drawn two ways. The block diagram (a) shows the parts and what passes between them. The flowchart (b) shows the order in which the program does things.")
def _():
    f = Fig(340, 470, "(a) Block diagram: temperature sensor, then microcontroller, then transistor switch, then fan, joined left to right by arrows. (b) Flowchart: start, read temperature, decision is temperature above 28 degrees, yes leads to fan on, no leads to fan off, then wait 1 second and loop back to read temperature.")
    f.text(8, 16, "(a) block diagram", "tl tb", "start")
    xs = [40, 128, 216, 304]
    for x, t in zip(xs, (["temp.", "sensor"], ["micro-", "controller"], ["transistor", "switch"], ["fan"])):
        box(f, x, 56, 70 if len(t) == 2 else 52, 44, t)
    for a, b in ((75, 93), (163, 181), (251, 278)): f.line(a, 56, b - 2, 56, "ln", "ahs")
    f.line(8, 96, 332, 96, "ln-m thin dash", None, False)
    f.text(8, 122, "(b) flowchart", "tl tb", "start")
    cx = 170
    f.raw(f'<rect class="f2 s-ink sw1" x="{cx-40}" y="132" width="80" height="28" rx="14"/>'); f.segs += [(cx - 40, 132, cx + 40, 132), (cx - 40, 160, cx + 40, 160)]
    f.o.append(f'<text class="tl" x="{cx}" y="151" text-anchor="middle">start</text>')
    f.line(cx, 160, cx, 184, "ln", "ahs")
    f.poly([(cx - 66, 186), (cx + 82, 186), (cx + 66, 220), (cx - 82, 220)], "f1 s-ink sw1", True)
    f.o.append(f'<text class="tl" x="{cx}" y="208" text-anchor="middle">read temperature</text>')
    f.line(cx, 220, cx, 242, "ln", "ahs")
    f.poly([(cx, 244), (cx + 62, 278), (cx, 312), (cx - 62, 278)], "f3 s-ink sw1", True)
    f.o.append(f'<text class="tl" x="{cx}" y="283" text-anchor="middle">T &gt; 28 °C?</text>')
    for side, t, x in ((-1, "fan on", 70), (1, "fan off", 270)):
        f.line(cx + side * 62, 278, x, 278, "ln"); f.line(x, 278, x, 334, "ln", "ahs")
        box(f, x, 352, 80, 32, [t], rx=0)
    f.text(96, 268, "yes"); f.text(244, 268, "no")
    f.line(70, 368, 70, 388, "ln"); f.line(270, 368, 270, 388, "ln"); f.line(70, 388, 270, 388, "ln"); f.line(cx, 388, cx, 406, "ln", "ahs")
    box(f, cx, 424, 96, 32, ["wait 1 s"], rx=0)
    f.line(cx, 440, cx, 458, "ln"); f.line(cx, 458, 16, 458, "ln"); f.line(16, 458, 16, 231, "ln"); f.line(16, 231, cx - 4, 231, "ln", "ahs")
    return f

@fig("circuit", "A circuit diagram uses agreed symbols and shows what is connected to what, not where the parts sit: a 9 V battery, a switch, a resistor and a light-emitting diode (LED) in series.")
def _():
    f = Fig(340, 180, "Series circuit diagram: a 9 volt battery, an open switch, a rectangular resistor symbol labelled 680 ohm and a light emitting diode symbol with two small arrows, joined in one loop.")
    f.line(60, 40, 110, 40); f.circle(113, 40, 3, "ln"); f.line(115, 37, 140, 22, "ln sw2"); f.circle(147, 40, 3, "ln"); f.line(150, 40, 200, 40)
    f.raw('<rect class="ln sw2" fill="none" x="200" y="31" width="50" height="18"/>'); f.segs += [(200, 31, 250, 31), (200, 49, 250, 49)]
    f.line(250, 40, 290, 40); f.line(290, 40, 290, 76)
    f.poly([(277, 76), (303, 76), (290, 98)], "ln sw2", True); f.line(277, 98, 303, 98, "ln sw2")
    f.line(290, 98, 290, 140); f.line(290, 140, 60, 140)
    f.line(60, 40, 60, 80); f.line(44, 80, 76, 80, "ln sw2"); f.line(52, 90, 68, 90, "ln thick"); f.line(60, 90, 60, 140)
    for dy in (0, 13): f.line(307, 80 + dy, 324, 90 + dy, "ln", "ahs")
    f.text(130, 62, "switch"); f.text(225, 68, "680 Ω"); f.text(86, 90, "9 V", "tl", "start"); f.text(264, 122, "LED", "tl", "end"); f.text(84, 76, "+", "tl")
    return f

# ------------------------------------------------------------------ symbols
def tick(f, x, y, kind):
    """surface texture symbol with its point at (x, y)"""
    f.poly([(x - 12, y - 21), (x, y), (x + 24, y - 42)], "ln sw2")
    if kind == "machine": f.line(x - 12, y - 21, x + 12, y - 21, "ln sw2")
    if kind == "none": f.circle(x, y - 14, 7, "ln sw2")

@fig("symbols", "Top: surface texture symbols. Bottom: a feature control frame, read left to right, and the datum it refers to.")
def _():
    f = Fig(340, 312, "Surface texture symbols: a tick alone means any process; a tick with a bar means material must be removed by machining; a tick with a circle means no material may be removed; a tick with Ra 1.6 sets a roughness of 1.6 micrometres. Below, a feature control frame with three boxes: the perpendicularity symbol, the tolerance 0.05 and datum letter A, and a datum triangle labelled A on a base face.")
    for x, kind, a in ((40, "any", ["any process"]), (116, "machine", ["machine it"]), (192, "none", ["do not", "machine"])):
        tick(f, x, 52, kind)
        for k, t in enumerate(a): f.text(x + 4, 72 + 16 * k, t)
    tick(f, 266, 52, "machine"); f.line(290, 10, 336, 10, "ln sw2"); f.text(293, 25, "Ra 1.6", "tl", "start")
    f.text(276, 72, "roughness")
    f.line(8, 104, 332, 104, "ln-m thin dash", None, False)
    y = 130
    f.raw(f'<rect class="ln sw2" fill="none" x="100" y="{y}" width="150" height="34"/>'); f.segs += [(100, y, 250, y), (100, y + 34, 250, y + 34)]
    f.line(144, y, 144, y + 34, "ln sw2"); f.line(206, y, 206, y + 34, "ln sw2")
    f.line(122, y + 8, 122, y + 27, "ln sw2"); f.line(110, y + 27, 134, y + 27, "ln sw2")
    f.text(175, y + 22, "0.05"); f.text(228, y + 22, "A")
    for x, t in ((122, "symbol"), (175, "zone"), (228, "datum")):
        f.line(x, y + 58, x, y + 40, "ln-m", "ahs"); f.text(x, y + 72, t)
    # the datum on a face
    f.line(100, 262, 250, 262, "ln sw2")
    f.poly([(163, 262), (187, 262), (175, 275)], "fi", True, False)
    f.line(175, 275, 175, 284, "ln"); f.raw('<rect class="ln sw2" fill="none" x="163" y="284" width="24" height="24"/>'); f.segs += [(163, 284, 187, 284), (163, 308, 187, 308)]
    f.o.append('<text class="tl tb" x="175" y="301" text-anchor="middle">A</text>')
    f.text(175, 253, "face used as datum A")
    return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        if want and k not in want and "all" not in want: continue
        f = fn(); f.check(k)
        if want: print("##", k); print(f.svg(cap)); print()
    print("done")
