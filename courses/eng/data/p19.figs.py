# data/p19.figs.py: the three figures of eng.mock.physics. Prints the SVG to paste into the chapter.
# Every label is checked against every drawn segment and every other label (boxes from the text length).
import sys

sys.stdout.reconfigure(encoding="utf-8")

class Fig:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.body, self.segs, self.texts = [], [], []

    def line(self, x1, y1, x2, y2, cls="ln", check=True):
        self.body.append(f'<path class="{cls}" d="M{x1:g} {y1:g}L{x2:g} {y2:g}"/>')
        if check: self.segs.append((x1, y1, x2, y2))

    def rect(self, x, y, w, h):
        self.body.append(f'<rect class="f1 s-ink sw1" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>')
        for s in ((x, y, x + w, y), (x, y + h, x + w, y + h), (x, y, x, y + h), (x + w, y, x + w, y + h)): self.segs.append(s)

    def dot(self, x, y, r=2.6):
        self.body.append(f'<circle class="fi" cx="{x:g}" cy="{y:g}" r="{r:g}"/>')

    def text(self, x, y, s, anchor="middle", cls="tl"):
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        self.body.append(f'<text class="{cls}" x="{x:g}" y="{y:g}"{a}>{s}</text>')
        w = 7.6 * len(s)
        x0 = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
        self.texts.append((x0, y - 10, x0 + w, y + 3, s))

    def curve(self, d, pts):
        self.body.append(f'<path class="c1 sw2" d="{d}"/>')
        self.segs += [(*p, *q) for p, q in zip(pts, pts[1:])]

    def svg(self):
        for i, (ax, ay, bx, by, s) in enumerate(self.texts):
            assert 0 <= ax and bx <= self.w and 0 <= ay and by <= self.h, ("outside", s)
            for cx, cy, dx, dy, t in self.texts[i + 1:]:
                assert bx <= cx or dx <= ax or by <= cy or dy <= ay, ("labels", s, t)
            for x1, y1, x2, y2 in self.segs:
                for k in range(201):
                    px, py = x1 + (x2 - x1) * k / 200, y1 + (y2 - y1) * k / 200
                    assert not (ax < px < bx and ay < py < by), ("label on line", s, (x1, y1, x2, y2))
        return (f'<figure class="fig small"><svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{self.label}">'
                + "".join(self.body) + "</svg><figcaption>{cap}</figcaption></figure>")

def axes(f, x0, y0, sx, sy, xmax, ymax, gx, gy, lx, ly, xname, yname, yfmt):
    """Grid every gx, gy; numbers every lx, ly. (x0, y0) is the origin on the page."""
    for k in range(1, int(xmax / gx + 1e-9) + 1):
        f.line(x0 + k * gx * sx, y0, x0 + k * gx * sx, y0 - ymax * sy, "gr", check=False)
    for k in range(1, int(ymax / gy + 1e-9) + 1):
        f.line(x0, y0 - k * gy * sy, x0 + xmax * sx, y0 - k * gy * sy, "gr", check=False)
    f.line(x0, y0, x0 + xmax * sx + 6, y0, "ax")
    f.line(x0, y0, x0, y0 - ymax * sy - 6, "ax")
    f.text(x0 - 6, y0 + 15, "0", "end")
    for k in range(1, int(xmax / lx + 1e-9) + 1): f.text(x0 + k * lx * sx, y0 + 15, f"{k * lx:g}")
    for k in range(1, int(ymax / ly + 1e-9) + 1): f.text(x0 - 7, y0 - k * ly * sy + 4, yfmt.format(k * ly), "end")
    f.text(x0 + xmax * sx / 2, y0 + 32, xname)
    f.text(8, 14, yname, "start")

# ---------- Question 2: velocity-time graph ----------
def vt():
    f = Fig(320, 220, "A velocity and time graph made of three straight lines. The velocity rises from 4 metres per second at time 0 "
                      "to 12 metres per second at 4 seconds, stays at 12 until 10 seconds, then falls to zero at 16 seconds.")
    x0, y0, sx, sy = 44, 176, 16, 10
    axes(f, x0, y0, sx, sy, 16, 14, 2, 2, 4, 4, "time / s", "velocity / m s⁻¹", "{:g}")
    pts = [(x0 + t * sx, y0 - v * sy) for t, v in ((0, 4), (4, 12), (10, 12), (16, 0))]
    f.curve("M" + "L".join(f"{x:g} {y:g}" for x, y in pts), pts)
    return f.svg().replace("{cap}", "Velocity against time.")

# ---------- Question 4: switch circuit ----------
def circuit():
    f = Fig(330, 200, "A circuit. A 12 volt battery is in series with a 4 ohm resistor. After that resistor the circuit splits into two "
                      "parallel branches. One branch holds a 12 ohm resistor. The other holds an open switch S in series with a 6 ohm resistor.")
    f.line(36, 40, 76, 40); f.rect(76, 32, 46, 16); f.line(122, 40, 272, 40)
    f.line(36, 40, 36, 94); f.line(24, 94, 48, 94); f.line(29, 106, 43, 106, "ln thick"); f.line(36, 106, 36, 166)
    f.line(36, 166, 272, 166)
    f.line(180, 40, 180, 80); f.rect(172, 80, 16, 46); f.line(180, 126, 180, 166)
    f.line(272, 40, 272, 56); f.dot(272, 58); f.line(272, 82, 258, 61); f.dot(272, 82); f.line(272, 82, 272, 104)
    f.rect(264, 104, 16, 46); f.line(272, 150, 272, 166)
    f.dot(180, 40); f.dot(180, 166)
    f.text(99, 24, "4 Ω"); f.text(56, 104, "12 V", "start"); f.text(166, 107, "12 Ω", "end")
    f.text(286, 74, "S", "start"); f.text(286, 131, "6 Ω", "start")
    return f.svg().replace("{cap}", "The switch S is shown open. The battery has no internal resistance.")

# ---------- Question 15: lamp characteristic ----------
def lamp():
    f = Fig(320, 220, "A graph of current against potential difference for a filament lamp. The curve starts at the origin and rises "
                      "steeply at first, then less steeply, up to 12 volts.")
    x0, y0, sx, sy = 46, 176, 21.5, 250
    axes(f, x0, y0, sx, sy, 12, 0.6, 1, 0.05, 2, 0.1, "potential difference / V", "current / A", "{:.1f}")
    data = [(0, 0), (1, 0.14), (2, 0.22), (4, 0.32), (6, 0.40), (8, 0.46), (10, 0.51), (12, 0.55)]
    pts = [(x0 + v * sx, y0 - i * sy) for v, i in data]
    # monotone cubic (Fritsch-Carlson) through the points, so the curve never wiggles
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    d = [(ys[k + 1] - ys[k]) / (xs[k + 1] - xs[k]) for k in range(len(pts) - 1)]
    m = [d[0]] + [2 / (1 / d[k - 1] + 1 / d[k]) for k in range(1, len(d))] + [d[-1]]
    path, dense = f"M{xs[0]:g} {ys[0]:g}", [pts[0]]
    for k in range(len(d)):
        h = (xs[k + 1] - xs[k]) / 3
        c = [pts[k], (xs[k] + h, ys[k] + m[k] * h), (xs[k + 1] - h, ys[k + 1] - m[k + 1] * h), pts[k + 1]]
        path += "C" + " ".join(f"{v:.1f}" for p in c[1:] for v in p)
        dense += [tuple((1 - t) ** 3 * c[0][j] + 3 * (1 - t) ** 2 * t * c[1][j] + 3 * (1 - t) * t * t * c[2][j] + t ** 3 * c[3][j]
                        for j in (0, 1)) for t in (0.25, 0.5, 0.75, 1)]
    assert all(q[0] > p[0] and q[1] <= p[1] + 1e-9 for p, q in zip(dense, dense[1:]))
    f.curve(path, dense)
    return f.svg().replace("{cap}", "Current in a filament lamp against the potential difference across it.")

if __name__ == "__main__":
    for make in (vt, circuit, lamp):
        print(make(), end="\n\n")
