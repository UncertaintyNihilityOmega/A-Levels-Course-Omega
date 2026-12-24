# data/eng.safety.figs.py: figures of eng.safety. Run: py data/eng.safety.figs.py [name|all|check]
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p15fig import Fig, registry, run, n

FIGS, fig = registry()

@fig("hierarchy", "The hierarchy of control. Work from the top: the higher the measure, the less it depends on people doing the right thing.")
def _():
    f = Fig(340, 280, "The hierarchy of control shown as five bars getting narrower from top to bottom: 1 eliminate, 2 substitute, 3 engineering controls, 4 administrative controls, 5 personal protective equipment. An arrow beside them says the top is most effective and the bottom least.")
    rows = (("1 Eliminate", "remove the hazard", "fm2 s-acc sw2"), ("2 Substitute", "use something safer", "fm s-ink sw1"),
            ("3 Engineering", "guard, enclose, extract", "fm s-ink sw1"), ("4 Administrative", "rules, training, signs", "fm s-ink sw1"),
            ("5 PPE", "goggles, gloves", "fm s-ink sw1"))
    for i, (a, b, c) in enumerate(rows):
        w = 270 - 28 * i; x = 160 - w / 2; y = 30 + 46 * i
        f.rect(x, y, w, 40, c)
        f.text(160, y + 17, a, "tl tb")
        f.text(160, y + 33, b, "ts")
    f.line(322, 40, 322, 248, "ln", "ahs")
    f.text(322, 24, "most", "ts"); f.text(322, 266, "least", "ts")
    f.text(160, 20, "effectiveness", "ts")
    return f

def block(f, x, y, name, r, w=70, c="fm s-ink sw1"):
    f.rect(x, y, w, 38, c)
    f.text(x + w / 2, y + 16, name)
    f.text(x + w / 2, y + 31, r)

@fig("blocks", "Reliability block diagrams. A signal must find a working path from left to right. Duplicating the weakest block raises the system reliability from 0.922 to 0.968.")
def _():
    f = Fig(340, 254, "Two reliability block diagrams. Top, in series: sensor 0.98, controller 0.99 and valve 0.95, system reliability 0.922. Bottom: the same sensor and controller followed by two valves of 0.95 in parallel, system reliability 0.968.")
    f.text(8, 18, "(a) series", "tl tb", "start")
    y = 34
    f.line(8, y + 19, 30, y + 19); block(f, 30, y, "sensor", "0.98")
    f.line(100, y + 19, 132, y + 19); block(f, 132, y, "control", "0.99")
    f.line(202, y + 19, 234, y + 19); block(f, 234, y, "valve", "0.95")
    f.line(304, y + 19, 330, y + 19)
    f.text(170, 94, "R = 0.98 × 0.99 × 0.95 = 0.922")
    f.text(8, 126, "(b) one spare valve", "tl tb", "start")
    y = 154
    f.line(8, y + 19, 22, y + 19); block(f, 22, y, "sensor", "0.98")
    f.line(92, y + 19, 112, y + 19); block(f, 112, y, "control", "0.99")
    f.line(182, y + 19, 212, y + 19)
    f.line(212, 143, 212, 205)
    for yy, ym in ((124, 143), (186, 205)):
        f.line(212, ym, 232, ym); block(f, 232, yy, "valve", "0.95"); f.line(302, ym, 318, ym)
    f.line(318, 143, 318, 205)
    f.line(318, 173, 334, 173)
    f.text(170, 248, "R = 0.98 × 0.99 × (1 − 0.05²) = 0.968")
    return f

def gate(f, x, y, kind):
    """OR gate (pointed) or AND gate (flat bottom), output at top (x, y), height 30."""
    if kind == "AND":
        f.raw(f'<path class="f2 s-ink sw1" d="M{n(x-20)} {n(y+30)}V{n(y+18)}A20 18 0 0 1 {n(x+20)} {n(y+18)}V{n(y+30)}Z"/>')
    else:
        f.raw(f'<path class="f2 s-ink sw1" d="M{n(x-20)} {n(y+30)}Q{n(x-18)} {n(y+8)} {n(x)} {n(y)}Q{n(x+18)} {n(y+8)} {n(x+20)} {n(y+30)}Q{n(x)} {n(y+20)} {n(x-20)} {n(y+30)}Z"/>')
    f.segs += [(x - 20, y + 30, x + 20, y + 30), (x - 20, y + 18, x - 20, y + 30), (x + 20, y + 18, x + 20, y + 30)]

def event(f, x, y, lines, w=104, c="fm s-ink sw1"):
    h = 15 * len(lines) + 8
    f.rect(x - w / 2, y, w, h, c)
    for i, t in enumerate(lines):
        f.text(x, y + 16 + 15 * i, t)
    return y + h

@fig("tree", "Fault tree for a tank overflowing in a year. The AND gate needs both of its inputs; the OR gate needs either one.")
def _():
    f = Fig(340, 322, "Fault tree. Top event: tank overflows, probability 0.0015. It comes through an AND gate from two events: inlet valve stuck open, probability 0.05, and protection fails, probability 0.0298. Protection fails comes through an OR gate from level sensor fails, 0.02, and shut-off valve fails, 0.01.")
    b = event(f, 170, 8, ["tank overflows", "P = 0.0015"], 130, "fm2 s-acc sw2")
    f.line(170, b, 170, b + 12)
    gate(f, 170, b + 12, "AND")
    f.text(198, b + 34, "AND", "tl", "start")
    g = b + 42
    f.line(170, g, 170, g + 14, check=False); f.line(80, g + 14, 252, g + 14)
    for x in (80, 252):
        f.line(x, g + 14, x, g + 30)
    y1 = g + 30
    event(f, 80, y1, ["inlet valve", "stuck open", "P = 0.05"], 108)
    b2 = event(f, 252, y1, ["protection", "fails", "P = 0.0298"], 108)
    f.line(252, b2, 252, b2 + 12)
    gate(f, 252, b2 + 12, "OR")
    f.text(280, b2 + 36, "OR", "tl", "start")
    g2 = b2 + 42
    f.line(252, g2 - 6, 252, g2 + 12, check=False); f.line(108, g2 + 12, 270, g2 + 12)
    for x in (108, 270):
        f.line(x, g2 + 12, x, g2 + 28)
    y2 = g2 + 28
    event(f, 108, y2, ["sensor fails", "P = 0.02"], 108)
    event(f, 270, y2, ["shut-off fails", "P = 0.01"], 108)
    f.h = y2 + 46
    return f

def beam(f, x, y):
    f.rect(x - 46, y, 92, 18, "f2 s-ink sw1")

@fig("hyatt", "Free-body diagrams of one fourth-floor beam connection. P is the load from one walkway. With one continuous rod the beam's nut carries P; with two offset rods it must carry 2P.")
def _():
    f = Fig(340, 236, "Two free-body diagrams of the fourth-floor walkway beam. As designed: the fourth-floor load P acts down on the beam and the nut on the continuous rod pushes up with P. As built: the fourth-floor load P and the pull P of the lower rod both act down, so the nut on the upper rod must push up with 2P.")
    f.text(82, 16, "As designed", "tl tb"); f.text(256, 16, "As built", "tl tb")
    y = 108
    # as designed: nut force up = P, walkway load down = P
    beam(f, 82, y)
    f.line(82, 176, 82, 130, "c3 sw2", "ahs")
    f.text(92, 164, "nut: P", "tl", "start")
    f.line(82, 44, 82, 104, "c1 sw2", "ahs")
    f.text(74, 66, "P", "tl", "end")
    f.text(90, 52, "floor 4", "ts", "start")
    f.text(82, 204, "N = P", "tl tb")
    # as built: the floor load and the lower rod act at equal distances from the nut, so the moments balance too
    beam(f, 256, y)
    f.line(256, 176, 256, 130, "c3 sw2", "ahs")
    f.text(248, 164, "nut: 2P", "tl", "end")
    f.line(226, 44, 226, 104, "c1 sw2", "ahs")
    f.text(218, 66, "P", "tl", "end")
    f.text(234, 52, "floor 4", "ts", "start")
    f.line(286, 126, 286, 180, "c1 sw2", "ahs")
    f.text(294, 166, "P", "tl", "start")
    f.text(286, 196, "lower rod", "ts")
    f.text(256, 220, "N = P + P = 2P", "tl tb")
    f.line(170, 30, 170, 224, "ln-m thin dash", None, True)
    return f

if __name__ == "__main__":
    run(FIGS)
