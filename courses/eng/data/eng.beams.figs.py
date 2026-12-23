# data/eng.beams.figs.py: draws every figure of eng.beams from the beam's numbers and checks the labels.
# Run: py data/eng.beams.figs.py [name]   (prints compact SVG to paste into the chapter; "check" lists label clashes only)
import sys
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        if check: s.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        import re; t = re.sub("<[^>]+>", "", t); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3
            for i in range(41):
                t = i / 40; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")
def pin(f, x, y): f.poly([(x, y), (x - 8, y + 13), (x + 8, y + 13)], "f2 s-ink sw1", True); f.line(x - 13, y + 13, x + 13, y + 13, "ln thin")
def roller(f, x, y): f.raw(f'<circle class="f2 s-ink sw1" cx="{n(x)}" cy="{n(y + 6.5)}" r="6"/>'); f.line(x - 13, y + 13, x + 13, y + 13, "ln thin"); f.segs.append((x, y, x, y + 13))
def wall(f, x, y, h=22):
    f.line(x, y - h, x, y + h, "ln thick"); f.raw('<path class="ln thin" d="' + "".join(f"M{n(x)} {n(y - h + k)}l-8 7" for k in range(0, 2 * h - 4, 8)) + '"/>')
def udl(f, x0, x1, y, h=17, c="c2"):
    k = max(3, round((x1 - x0) / 44)); f.line(x0, y - h, x1, y - h, c)
    for i in range(k + 1): x = x0 + (x1 - x0) * i / k; f.line(x, y - h, x, y - 4, c, "ahs")
def down(f, x, y, h=34): f.line(x, y - h, x, y - 4, "c1 sw2", "ahs")
def up(f, x, y, h=28): f.line(x, y + h, x, y + 17, "c3 sw2", "ahs", True)
def diag(f, X, ys, y0, sy, pts, unit, name, labels, cls="c1", d=None):
    """pts: (x, value) polyline; y0: zero line; sy: px per unit; d: the same curve as exact Bezier path data (shorter)"""
    P = [(X(x), y0 - sy * v) for x, v in pts]; a, b = X(pts[0][0]), X(pts[-1][0])
    if d:
        f.raw(f'<path class="f1" d="{d}Z"/><path class="{cls} sw2" d="{d}"/>'); f.segs += [(*P[i], *P[i + 1]) for i in range(len(P) - 1)]
    else: f.poly([(a, y0)] + P + [(b, y0)], "f1", True, False); f.poly([(a, y0)] + P + [(b, y0)], cls + " sw2")
    f.line(a - 6, y0, b + 10, y0, "ax")
    for x, y, t, an in labels: f.text(x, y, t, "tl", an)
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("types", "Three common beams. A pin or roller lets the beam tilt; a built-in end does not.")
def _():
    f = Fig(330, 292, "Three beams. Simply supported: pin at one end, roller at the other, point load W. Overhanging: supports at A and B with the beam continuing past B, uniformly distributed load w. Cantilever: built into a wall at the left end, point load W at the free end.")
    y = 62; f.text(165, 16, "Simply supported", "tl tb"); f.line(50, y, 280, y, "ln thick"); pin(f, 50, y); roller(f, 280, y); down(f, 165, y); f.text(178, 40, "W", anchor="start"); f.text(30, y + 14, "A"); f.text(302, y + 14, "B")
    y = 160; f.text(165, 112, "Overhanging", "tl tb"); f.line(50, y, 280, y, "ln thick"); pin(f, 50, y); roller(f, 215, y); udl(f, 50, 280, y); f.text(296, 146, "w", anchor="start"); f.text(30, y + 14, "A"); f.text(237, y + 14, "B")
    y = 252; f.text(165, 204, "Cantilever", "tl tb"); wall(f, 50, y); f.line(50, y, 280, y, "ln thick"); down(f, 280, y); f.text(291, 230, "W", anchor="start")
    f.text(165, 280, "free to move at the right-hand end", "ts"); return f

@fig("load1", "The beam of the first worked example: a uniformly distributed load of 3 kN/m and a point load of 10 kN.")
def _():
    f = Fig(340, 142, "Beam AB, 8 metres long, on a pin at A and a roller at B, carrying 3 kilonewtons per metre along its whole length and a 10 kilonewton point load 2 metres from A. Upward reactions R A and R B at the supports.")
    X = lambda x: 40 + 32 * x; y = 72; f.line(X(0), y, X(8), y, "ln thick"); pin(f, X(0), y); roller(f, X(8), y); udl(f, X(0), X(8), y)
    f.line(X(2), 22, X(2), y - 4, "c1 sw2", "ahs"); f.text(X(2) + 8, 30, "10 kN", anchor="start"); f.text(X(6), 45, "3 kN/m")
    f.text(X(0) - 24, y + 5, "A"); f.text(X(8) + 24, y + 5, "B")
    for a, b, t in ((0, 2, "2 m"), (2, 8, "6 m")):
        f.line(X(a), 118, X(b), 118, "ln-m thin"); f.text((X(a) + X(b)) / 2, 133, t)
    for a in (0, 2, 8): f.line(X(a), 113, X(a), 123, "ln-m thin")
    f.line(X(0), 108, X(0), 91, "c3 sw2", "ahs"); f.line(X(8), 108, X(8), 91, "c3 sw2", "ahs"); f.text(X(0) + 9, 105, 'R<tspan class="ts" dy="3">A</tspan>', anchor="start"); f.text(X(8) - 9, 105, 'R<tspan class="ts" dy="3">B</tspan>', anchor="end"); return f

def arc(f, cx, cy, r, side):
    # moment arrows: side "L" sits on the right-hand face of the left part (anticlockwise drawn upward), "R" mirrored
    s = 1 if side == "L" else -1
    f.raw(f'<path class="c2 sw2" d="M{n(cx + s * 3)} {n(cy + r)}A{r} {r} 0 0 {0 if s > 0 else 1} {n(cx + s * 3)} {n(cy - r)}" marker-end="url(#ahs)"/>')
@fig("cut", "Cut the beam and each part needs a force V and a moment M on its cut face. All the arrows are drawn in the positive directions; the pairs are equal and opposite.")
def _():
    f = Fig(340, 128, "A beam cut into two parts. On the cut face of the left part the shear force V points down and the bending moment M turns anticlockwise. On the cut face of the right part V points up and M turns clockwise.")
    y = 58
    f.raw(f'<rect class="fm s-ink sw1" x="10" y="{y - 11}" width="98" height="22"/><rect class="fm s-ink sw1" x="232" y="{y - 11}" width="98" height="22"/>')
    f.text(59, y + 5, "left part", "ts"); f.text(281, y + 5, "right part", "ts")
    f.line(114, y - 18, 114, y + 28, "c1 sw2", "ahs"); f.line(226, y + 18, 226, y - 28, "c1 sw2", "ahs")
    arc(f, 121, y, 21, "L"); arc(f, 219, y, 21, "R"); f.segs += [(141, y - 12, 141, y + 12), (199, y - 12, 199, y + 12)]
    f.text(114, y + 48, "V"); f.text(226, y - 38, "V"); f.text(155, y + 5, "M"); f.text(185, y + 5, "M")
    f.text(59, 112, "cut at x", "ts"); f.text(281, 112, "same cut", "ts"); return f

@fig("sag", "Positive bending moment sags; negative bending moment hogs. The stretched side is where a concrete beam needs its steel bars.")
def _():
    f = Fig(330, 128, "Two short lengths of beam. Sagging: ends turned up, bottom face stretched, top face squashed, M positive. Hogging: ends turned down, top face stretched, M negative.")
    for x0, s, t, a, b in ((20, 1, "sagging, M &gt; 0", "squashed", "stretched"), (180, -1, "hogging, M &lt; 0", "stretched", "squashed")):
        m = 14 * s; ya, yb = 50 - m / 2, 74 - m / 2
        f.raw(f'<path class="fm s-ink sw1" d="M{x0} {n(ya)}Q{x0 + 65} {n(ya + 2 * m)} {x0 + 130} {n(ya)}V{n(yb)}Q{x0 + 65} {n(yb + 2 * m)} {x0} {n(yb)}Z"/>')
        mid = lambda yy: yy + m
        f.segs += [(x0 + 20, mid(ya) - (3 if s > 0 else -3), x0 + 110, mid(ya) - (3 if s > 0 else -3)), (x0 + 20, mid(yb), x0 + 110, mid(yb))]
        f.text(x0 + 65, mid(ya) - 9, a, "ts"); f.text(x0 + 65, mid(yb) + 17, b, "ts"); f.text(x0 + 65, 118, t)
    return f

@fig("point", "A 12 kN load 2 m from A on a 6 m span. The shear force is constant between loads and jumps by 12 kN at the load; the bending moment is made of straight lines and peaks under the load.")
def _():
    f = Fig(340, 330, "Three diagrams in line. Loading: 12 kilonewtons at 2 metres on a 6 metre beam, reactions 8 at A and 4 at B. Shear force: plus 8 from 0 to 2 metres, then minus 4 to 6 metres. Bending moment: rises in a straight line from 0 to 16 kilonewton metres at 2 metres, then falls in a straight line to 0 at 6 metres.")
    X = lambda x: 60 + 40 * x; y = 58; f.line(X(0), y, X(6), y, "ln thick"); pin(f, X(0), y); roller(f, X(6), y); down(f, X(2), y, 40); f.text(X(2) + 9, 28, "12 kN", anchor="start")
    f.line(X(0), 97, X(0), 77, "c3 sw2", "ahs"); f.line(X(6), 97, X(6), 77, "c3 sw2", "ahs"); f.text(X(0) + 8, 95, "8 kN", anchor="start"); f.text(X(6) - 8, 95, "4 kN", anchor="end")
    diag(f, X, 0, 160, 4.4, [(0, 8), (2, 8), (2, -4), (6, -4)], "", "", [(X(1), 118, "+8", "middle"), (X(4), 192, "−4", "middle")]); f.text(8, 118, "V / kN", "tl", "start")
    diag(f, X, 0, 296, 4.4, [(0, 0), (2, 16), (6, 0)], "", "", [(X(2) + 8, 220, "16", "start")]); f.text(8, 224, "M / kN m", "tl", "start")
    f.line(X(2), 66, X(2), 296, "ln-m thin dash", None, False)
    for k in (0, 2, 4, 6): f.text(X(k), 313, str(k), "ts")
    f.text(X(5) if "4 kN" in str(f.o) else X(4.5), 313, "x / m", "ts"); return f

@fig("udl", "A uniformly distributed load of 5 kN/m on a 6 m span. V falls steadily through zero at mid-span; M is a parabola whose peak is exactly there.")
def _():
    f = Fig(340, 330, "Three diagrams in line. Loading: 5 kilonewtons per metre on a 6 metre beam, reactions 15 at each end. Shear force: a straight line from plus 15 at A through zero at 3 metres to minus 15 at B. Bending moment: a parabola from 0 up to 22.5 kilonewton metres at 3 metres and back to 0.")
    X = lambda x: 60 + 40 * x; y = 52; f.line(X(0), y, X(6), y, "ln thick"); pin(f, X(0), y); roller(f, X(6), y); udl(f, X(0), X(6), y); f.text(X(3), 24, "5 kN/m")
    f.line(X(0), 91, X(0), 71, "c3 sw2", "ahs"); f.line(X(6), 91, X(6), 71, "c3 sw2", "ahs"); f.text(X(0) + 8, 89, "15 kN", anchor="start"); f.text(X(6) - 8, 89, "15 kN", anchor="end")
    diag(f, X, 0, 152, 2.4, [(0, 15), (6, -15)], "", "", [(X(0) + 26, 117, "+15", "start"), (X(6) + 8, 192, "−15", "start")]); f.text(4, 113, "V / kN", "tl", "start")
    diag(f, X, 0, 296, 3.2, [(k / 4, 15 * k / 4 - 2.5 * (k / 4) ** 2) for k in range(25)], "", "", [(X(3) + 8, 216, "22.5", "start")], d="M60 296Q180 152 300 296"); f.text(4, 224, "M / kN m", "tl", "start")
    f.line(X(3), 60, X(3), 296, "ln-m thin dash", None, False)
    for k in (0, 3, 6): f.text(X(k), 313, str(k), "ts")
    f.text(X(5) if "4 kN" in str(f.o) else X(4.5), 313, "x / m", "ts"); return f

@fig("element", "A short length of beam, δx long, in equilibrium. The load on it is w δx.")
def _():
    f = Fig(330, 150, "A short element of beam of length delta x. On its left face the shear force V acts up and the moment M clockwise; on its right face V plus delta V acts down and M plus delta M anticlockwise. The load w delta x acts down on top.")
    f.raw('<rect class="fm s-ink sw1" x="125" y="52" width="80" height="44"/>'); udl(f, 128, 202, 52, 18)
    f.text(165, 26, "w"); f.line(118, 96, 118, 50, "c1 sw2", "ahs"); f.line(212, 52, 212, 98, "c1 sw2", "ahs")
    f.text(118, 40, "V"); f.text(222, 112, "V + δV")
    f.raw('<path class="c2 sw2" d="M105 95A21 21 0 0 1 105 53" marker-end="url(#ahs)"/><path class="c2 sw2" d="M225 95A21 21 0 0 0 225 53" marker-end="url(#ahs)"/>'); f.segs += [(84, 60, 84, 88), (246, 60, 246, 88)]
    f.text(70, 79, "M"); f.text(252, 79, "M + δM", "tl", "start")
    f.line(125, 124, 205, 124, "ln-m thin"); f.line(125, 119, 125, 129, "ln-m thin"); f.line(205, 119, 205, 129, "ln-m thin"); f.text(165, 141, "δx"); return f

@fig("over", "The overhanging beam. The bending moment is zero at 5 m, where the beam changes from sagging to hogging: the point of contraflexure.")
def _():
    f = Fig(340, 352, "Overhanging beam with supports at 0 and 6 metres and a free end at 8 metres, carrying 4 kilonewtons per metre and 2 kilonewtons at the tip. Shear force: from plus 10 at A down to minus 14 just before B, up to plus 10 just after B, down to plus 2 at the tip. Bending moment: up to 12.5 at 2.5 metres, zero at 5 metres, minus 12 at B, back to zero at the tip.")
    X = lambda x: 56 + 31 * x; y = 52; f.line(X(0), y, X(8), y, "ln thick"); pin(f, X(0), y); roller(f, X(6), y); udl(f, X(0), X(8), y); f.text(X(3), 24, "4 kN/m"); f.line(X(8), 10, X(8), y - 4, "c1 sw2", "ahs"); f.text(X(8) - 8, 20, "2 kN", anchor="end")
    f.line(X(0), 91, X(0), 71, "c3 sw2", "ahs"); f.line(X(6), 91, X(6), 71, "c3 sw2", "ahs"); f.text(X(0) + 8, 89, "10 kN", anchor="start"); f.text(X(6) - 8, 89, "24 kN", anchor="end")
    diag(f, X, 0, 152, 3, [(0, 10), (6, -14), (6, 10), (8, 2)], "", "", [(X(0) + 24, 122, "+10", "start"), (X(6) - 12, 209, "−14", "middle"), (X(6) + 14, 116, "+10", "start"), (X(8) + 8, 141, "+2", "start")]); f.text(4, 113, "V / kN", "tl", "start")
    pts = [(k / 4, 10 * k / 4 - 2 * (k / 4) ** 2) for k in range(25)] + [(6 + k / 4, -(2 * (2 - k / 4) + 2 * (2 - k / 4) ** 2)) for k in range(1, 9)]
    diag(f, X, 0, 272, 3.4, pts, "", "", [(X(2.5), 221, "12.5", "middle"), (X(6) - 16, 317, "−12", "end")], d="M56 272Q149 170 242 312.8Q273 278.8 304 272"); f.text(4, 224, "M / kN m", "tl", "start")
    f.raw(f'<circle class="fi" cx="{n(X(5))}" cy="272" r="3.5"/>')
    for k in (0, 5, 6, 8): f.line(X(k), 326, X(k), 331, "ln-m thin", None, False); f.text(X(k), 344, str(k), "ts")
    f.line(X(0), 326, X(8), 326, "ln-m thin"); f.text(X(3), 344, "x / m", "ts"); f.text(X(5) - 2, 260, "M = 0", anchor="start"); return f

if __name__ == "__main__":
    want = sys.argv[1:]
    for k, (fn, cap) in FIGS.items():
        f = fn()
        f.check(k)
        if want and (k in want or "all" in want): print("##", k); print(f.svg(cap)); print()
    print("checked", len(FIGS), "figures")
