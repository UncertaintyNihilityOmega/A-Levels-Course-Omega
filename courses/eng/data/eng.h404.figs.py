# data/eng.h404.figs.py: figures added after the OCR H404 specification audit (eng.design, eng.dynamics,
# eng.manufacturing). Run: py data/eng.h404.figs.py [name] ["check"]
import sys, os
from math import sin, cos, pi, radians, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n

def button(f, x, y, w, h, t, c="f2 s-ink sw1"):
    f.box(x, y, w, h, c); f.text(x + w / 2, y + h / 2 + 4.5, t)
    assert len(t) * 7 <= w - 4, t

@fig("panel", "The same microwave oven controls, before and after. After: a display shows what is set, related buttons are grouped and numbered in order of use, and Start and Stop carry both a word and a shape.")
def _():
    f = Fig(340, 250, "Two control panels for a microwave oven. Before: two unlabelled lamps and nine identical small round buttons in a square, labelled P plus, P minus, T plus, T minus, M1, M2, DF, ST and SP. After: a display reading 800 W and 2 minutes, a row 1 power with minus and plus buttons, a row 2 time with minus and plus buttons, a large button 3 Start with a triangle, and a Stop button with a square.")
    f.text(85, 18, "before"); f.text(255, 18, "after")
    f.box(8, 26, 154, 216, "f1 s-ink sw1"); f.box(178, 26, 154, 216, "f1 s-ink sw1")
    for x in (64, 106): f.raw(f'<circle class="fm s-ink sw1" cx="{x}" cy="48" r="5"/>')
    f.text(85, 72, "two lamps", "ts")
    labels = ["P+", "P−", "T+", "T−", "M1", "M2", "DF", "ST", "SP"]
    for i, t in enumerate(labels):
        x, y = 40 + 45 * (i % 3), 96 + 48 * (i // 3)
        f.raw(f'<circle class="f2 s-ink sw1" cx="{x}" cy="{y}" r="10"/>'); f.text(x, y + 25, t)
    f.box(192, 36, 126, 34, "fp s-ink sw1"); f.text(255, 58, "800 W · 2:00", "tl tb")
    for y, lab in ((94, "1 power"), (132, "2 time")):
        button(f, 188, y, 32, 26, "−"); button(f, 290, y, 32, 26, "+"); f.text(255, y + 17.5, lab)
    button(f, 192, 170, 126, 34, "3 Start ▶", "fm2 s-acc sw2")
    button(f, 192, 212, 126, 22, "Stop ■")
    return f

@fig("projectile", "Parts leaving a tilted conveyor. Horizontal motion is steady and vertical motion has acceleration g; the time of flight links the two.")
def _():
    f = Fig(350, 300, "A conveyor tilted upwards releases a part, which follows a curved path down into a bin. The drop h is measured from the release point to the top of the bin, and x is the horizontal distance travelled. A small triangle shows the launch velocity v at angle theta split into v cos theta horizontally and v sin theta vertically.")
    s = 300; X0, Y0 = 50, 60; v, th, h = 2.0, radians(20), 0.60; g = 9.81
    T = (v * sin(th) + sqrt((v * sin(th)) ** 2 + 2 * g * h)) / g; x = v * cos(th) * T
    X2, Y2 = X0 + x * s, Y0 + h * s; Xc = (X0 + X2) / 2; Yc = Y0 - (X2 - X0) / 2 * sin(th) / cos(th)
    f.line(X0 - 46 * cos(th), Y0 + 46 * sin(th), X0, Y0, "ln thick")
    f.raw(f'<path class="c1 sw2 dash" d="M{n(X0)} {n(Y0)}Q{n(Xc)} {n(Yc)} {n(X2)} {n(Y2)}"/>')
    P = lambda u: ((1-u)**2*X0 + 2*u*(1-u)*Xc + u*u*X2, (1-u)**2*Y0 + 2*u*(1-u)*Yc + u*u*Y2)
    f.segs += [(*P(i / 20), *P((i + 1) / 20)) for i in range(20)]
    f.raw(f'<circle class="fi" cx="{n(X0)}" cy="{n(Y0)}" r="4"/>')
    f.poly([(245, Y2), (245, Y2 + 28), (335, Y2 + 28), (335, Y2)], "ln thick"); f.text(290, Y2 + 19, "bin")
    f.line(X0, Y0 + 8, X0, Y2, "ln-m thin dash"); f.text(X0 + 8, 160, "h", "tl", "start")
    f.line(X0, Y2, 240, Y2, "ln-m thin dash", check=False)
    f.line(X0, Y2 + 40, X2, Y2 + 40, "ln thin"); f.line(X0, Y2 + 35, X0, Y2 + 45, "ln thin"); f.line(X2, Y2 + 35, X2, Y2 + 45, "ln thin")
    f.text((X0 + X2) / 2, Y2 + 56, "x")
    ox, oy, L = 215, 75, 80; ex, ey = ox + L * cos(th), oy - L * sin(th)
    f.line(ox, oy, ex, ey, "c2 sw2", "ahs"); f.line(ox, oy, ex, oy, "ln thin", "ahs"); f.line(ex, oy, ex, ey, "ln thin", "ahs")
    f.text(248, 52, "v"); f.text(255, 91, "v cos θ"); f.text(ex + 5, 66, "v sin θ", "tl", "start"); f.raw('<path class="ln thin" d="M249 75A34 34 0 0 0 246.9 63.4"/>'); f.text(258, 72.5, "θ")
    return f

@fig("nesting", "The same 450 mm by 350 mm panels on a 2440 mm by 1220 mm sheet. Turning them decides how many fit; blank areas are waste.")
def _():
    f = Fig(340, 376, "Two drawings of a sheet 2440 mm by 1220 mm. Layout A, with the 450 mm side along the length, holds 5 columns and 3 rows of panels, 15 parts. Layout B, with the 350 mm side along the length, holds 6 columns and 2 rows, 12 parts. The unused strips are waste.")
    s = 310 / 2440; X = 15
    for y0, lab, w, h, cols, rows in ((28, "A: 450 mm along the length, 15 parts", 450, 350, 5, 3), (216, "B: 350 mm along the length, 12 parts", 350, 450, 6, 2)):
        assert cols * w <= 2440 and rows * h <= 1220 and (cols + 1) * w > 2440 and (rows + 1) * h > 1220
        f.text(X, y0 - 9, lab, "tl", "start")
        f.raw(f'<rect class="fp s-ink sw2" x="{X}" y="{y0}" width="310" height="{n(1220 * s)}"/>')
        for i in range(cols):
            for j in range(rows):
                f.raw(f'<rect class="fm2 s-acc sw1" x="{n(X + i * w * s)}" y="{n(y0 + j * h * s)}" width="{n(w * s)}" height="{n(h * s)}"/>')
    return f

if __name__ == "__main__":
    main()
