# data/p15fig.py: the small figure class used by the P15 generators (copied from data/eng.beams.figs.py).
import re, sys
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
    def rect(s, x, y, w, h, c="fm s-ink sw1", check=True):
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"/>')
        if check: s.segs += [(x, y, x + w, y), (x + w, y, x + w, y + h), (x, y + h, x + w, y + h), (x, y, x, y + h)]
    def raw(s, t): s.o.append(t)
    def text(s, x, y, t, c="tl", anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); t = re.sub(r"&\w+;", "x", t); w = len(t) * (6 if c.startswith("ts") else 7)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t))
    def check(s, name):
        bad = 0
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(201):
                t = i / 200; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4]); bad += 1
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g]); bad += 1; break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4]); bad += 1
        return bad
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o)
                + f"</svg><figcaption>{cap}</figcaption></figure>")

def run(FIGS):
    """py data/x.figs.py [name|check]"""
    sys.stdout.reconfigure(encoding="utf-8")
    want = sys.argv[1] if len(sys.argv) > 1 else "check"
    bad = 0
    for name, (fn, cap) in FIGS.items():
        f = fn()
        bad += f.check(name)
        if want in (name, "all"): print(f"--- {name}\n" + f.svg(cap))
    print("label problems:", bad)

def registry():
    FIGS = {}
    def fig(name, cap):
        def d(fn): FIGS[name] = (fn, cap); return fn
        return d
    return FIGS, fig
