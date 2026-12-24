# data/eng_circ.py: the Fig class (copied from eng.beams.figs.py) with circuit symbols, shared by the P11 figure
# scripts (eng.electronics.figs.py, eng.opamps.figs.py). Wires at right angles, a dot at every junction,
# IEC rectangular resistors. check() lists labels that touch a line or each other.
import re, sys
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def sub(main, s): return f'{main}<tspan class="ts" dy="3">{s}</tspan>'
def subt(main, s, tail): return f'{main}<tspan class="ts" dy="3">{s}</tspan><tspan dy="-3">{tail}</tspan>'
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c="ln", close=False, check=True):
        q = [f"{n(x)} {n(y)}" for x, y in pts]
        s.o.append(f'<path class="{c}" d="M' + q[0] + "L" + " ".join(q[1:]) + ("Z" if close else "") + '"/>')
        if check: s.segs += [(*pts[i], *pts[i + 1]) for i in range(len(pts) - 1)]
        if check and close: s.segs.append((*pts[-1], *pts[0]))
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t).replace("&gt;", ">").replace("&lt;", "<"); w = len(t) * (7 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(81):
                t = i / 80; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")

    # ---- circuit symbols ----
    def wire(s, *pts): s.poly(list(pts))
    def dot(s, x, y): s.o.append(f'<circle class="fi" cx="{n(x)}" cy="{n(y)}" r="2.8"/>')
    def term(s, x, y): s.o.append(f'<circle class="fp s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="3"/>')
    def box(s, x, y, w, h, c="f2 s-ink sw1"):
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
        s.segs += [(x, y, x + w, y), (x, y + h, x + w, y + h), (x, y, x, y + h), (x + w, y, x + w, y + h)]
    def res(s, x, y, vert=False):   # centred at (x, y); leads end 16 from the centre
        if vert: s.box(x - 6, y - 16, 12, 32)
        else: s.box(x - 16, y - 6, 32, 12)
    def cap(s, x, y, vert=True):    # leads end 3 from the centre
        if vert: s.line(x - 10, y - 3, x + 10, y - 3, "ln thick"); s.line(x - 10, y + 3, x + 10, y + 3, "ln thick")
        else: s.line(x - 3, y - 10, x - 3, y + 10, "ln thick"); s.line(x + 3, y - 10, x + 3, y + 10, "ln thick")
    def diode(s, x, y, d="r", kind="d"):   # d = direction of conventional current; leads end 6 from the centre
        u, v = {"r": (1, 0), "l": (-1, 0), "u": (0, -1), "d": (0, 1)}[d]
        P = lambda a, b: (x + a * u - b * v, y + a * v + b * u)
        s.poly([P(-6, -7), P(-6, 7), P(6, 0)], "f2 s-ink sw1", True)
        if kind == "zener": s.poly([P(3, -9), P(6, -7), P(6, 7), P(9, 9)], "ln")
        else: s.line(*P(6, -7), *P(6, 7))
        if kind in ("led", "photo"):
            for off in (-4, 3):
                a, b = (x + 10, y + off - 2), (x + 18, y + off - 10)
                if d in "rl": a, b = (x + off - 2, y - 10), (x + off + 6, y - 18)
                if kind == "photo": a, b = b, a
                s.line(*a, *b, "ln thin", "ahs")
    def npn(s, x, y, pnp=False):   # base (x-16, y); upper lead ends (x+12, y-20); lower lead ends (x+12, y+20)
        s.line(x - 16, y, x, y); s.line(x, y - 11, x, y + 11, "ln thick")
        s.poly([(x, y - 4), (x + 12, y - 12), (x + 12, y - 20)]); s.poly([(x, y + 4), (x + 12, y + 12), (x + 12, y + 20)])
        if pnp: s.line(x + 12, y - 12, x + 3, y - 6, "ln", "ahs", False)
        else: s.line(x + 1, y + 4.7, x + 10, y + 10.7, "ln", "ahs", False)
    def mosfet(s, x, y):          # gate (x-18, y); drain (x+12, y-20); source (x+12, y+20)
        s.line(x - 18, y, x - 6, y); s.line(x - 6, y - 11, x - 6, y + 11, "ln thick")
        for a, b in ((-13, -6), (-3, 3), (6, 13)): s.line(x, y + a, x, y + b, "ln thick")
        s.poly([(x, y - 9.5), (x + 12, y - 9.5), (x + 12, y - 20)]); s.poly([(x, y + 9.5), (x + 12, y + 9.5), (x + 12, y + 20)])
        s.line(x + 12, y + 9.5, x + 12, y); s.line(x + 12, y, x + 2, y, "ln", "ahs", False)
    def opamp(s, x, y, plus_top=False):   # inputs (x-26, y-12) and (x-26, y+12); output (x+24, y)
        s.poly([(x - 26, y - 24), (x + 24, y), (x - 26, y + 24)], "f1 s-ink sw1", True)
        s.text(x - 17, y - 8, "+" if plus_top else "−"); s.text(x - 17, y + 16, "−" if plus_top else "+")
        del s.boxes[-2:]
    def gnd(s, x, y):
        s.line(x, y, x, y + 7)
        for i, w in enumerate((9, 5.5, 2)): s.line(x - w, y + 7 + 4 * i, x + w, y + 7 + 4 * i)
    def ac(s, x, y):
        s.o.append(f'<circle class="f2 s-ink sw1" cx="{n(x)}" cy="{n(y)}" r="14"/><path class="ln" d="M{n(x - 8)} {n(y)}q4 -9 8 0t8 0"/>')
        s.segs += [(x - 14, y, x, y - 14), (x, y - 14, x + 14, y), (x + 14, y, x, y + 14), (x, y + 14, x - 14, y)]
    def coil(s, x, y):            # vertical inductor, leads end 18 from the centre
        s.o.append(f'<path class="ln sw2" d="M{n(x)} {n(y - 18)}a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9a4.5 4.5 0 0 1 0 9"/>')
        s.segs.append((x + 4, y - 18, x + 4, y + 18))

FIGS = {}
def fig(name, cap, cls="fig small"):
    def d(fn): FIGS[name] = (fn, cap, cls); return fn
    return d

def main():
    args = sys.argv[1:]
    quiet = "check" in args
    want = [a for a in args if a != "check"] or list(FIGS)
    sys.stdout.reconfigure(encoding="utf-8")
    for name in want:
        fn, cap, cls = FIGS[name]; f = fn(); f.check(name)
        if not quiet: print(f"=== {name} ===\n" + f.svg(cap, cls))
