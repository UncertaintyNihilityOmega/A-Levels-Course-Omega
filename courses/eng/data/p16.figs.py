# data/p16.figs.py: figures of eng.what, eng.routes and eng.university (P16).
# Run: py data/p16.figs.py [name|all|check]
import os, sys
from math import cos, sin, pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p15fig import Fig, registry, run, n

FIGS, fig = registry()

# ---------------------------------------------------------------- eng.what
@fig("branches", "One bicycle, seen by eight branches of engineering. Each branch looks after a different part of the same job, and they all have to agree.")
def _():
    f = Fig(340, 396, "A drawing of a bicycle above eight boxes joined to one trunk line, one box for each branch of engineering and the part of a bicycle it studies: civil, the cycle lane; mechanical, gears, brakes and bearings; electrical and electronic, lights and e-bike motor; chemical, tyre rubber, paint and battery cells; aerospace, air drag; materials, a light strong frame; biomedical, the rider's knees; software and systems, the ride computer.")
    for cx in (110, 230):
        f.raw(f'<circle class="ln" fill="none" cx="{cx}" cy="78" r="34"/>')
    for a, b in [((110, 78), (164, 78)), ((164, 78), (148, 40)), ((148, 40), (110, 78)),
                 ((148, 40), (212, 40)), ((164, 78), (212, 40)), ((212, 40), (230, 78))]:
        f.line(*a, *b, "ln thick", check=False)
    f.line(148, 40, 146, 30, "ln", check=False)
    f.line(134, 29, 158, 29, "ln thick", check=False)
    f.line(212, 40, 208, 24, "ln", check=False)
    f.line(198, 24, 218, 24, "ln thick", check=False)
    f.raw('<circle class="f2 s-ink sw1" cx="164" cy="78" r="9"/>')
    boxes = [("Civil", "the cycle lane", "and its bridges"), ("Mechanical", "gears, brakes,", "bearings"),
             ("Electrical", "and electronic:", "lights, e-bike motor"), ("Chemical", "tyre rubber,", "paint, battery cells"),
             ("Aerospace", "air drag on", "rider and wheels"), ("Materials", "a frame that is", "light and strong"),
             ("Biomedical", "the rider's knees,", "a helmet that fits"), ("Software", "and systems:", "the ride computer")]
    f.line(170, 120, 170, 132 + 66 * 3 + 29, "ln-m")
    for i, (t, a, b) in enumerate(boxes):
        col, row = i % 2, i // 2
        x = 6 if col == 0 else 182
        y = 132 + 66 * row
        f.rect(x, y, 152, 58, "fm s-ink sw1")
        f.text(x + 76, y + 18, t, "tl tb")
        f.text(x + 76, y + 34, a, "ts")
        f.text(x + 76, y + 49, b, "ts")
        if col == 0: f.line(158, y + 29, 170, y + 29, "ln-m", check=False)
        else: f.line(170, y + 29, 182, y + 29, "ln-m", check=False)
    return f

@fig("loop", "The engineer's loop. If the decision is “not yet”, you go back to the sketch, change the design and go round again.")
def _():
    f = Fig(340, 374, "Five boxes in a column joined by downward arrows: 1 Sketch, 2 Model, 3 Calculate, 4 Check, 5 Decide. From Decide an arrow marked not yet, change it, returns up to Sketch. Below Decide an arrow marked yes leads to build and test it.")
    steps = [("1 Sketch", "draw it, with sizes and loads"), ("2 Model", "simplify and state assumptions"),
             ("3 Calculate", "use the physics, keep units"), ("4 Check", "units, limits, size of answer"),
             ("5 Decide", "safe? good enough? build it?")]
    for i, (t, d) in enumerate(steps):
        y = 8 + 68 * i
        f.rect(16, y, 220, 40, "fm s-ink sw1")
        f.text(126, y + 17, t, "tl tb")
        f.text(126, y + 33, d, "ts")
        if i < 4: f.line(126, y + 42, 126, y + 64, "ln", arrow="ahs", check=False)
    f.line(236, 300, 262, 300, "c1 sw2")
    f.line(262, 300, 262, 28, "c1 sw2")
    f.line(262, 28, 240, 28, "c1 sw2", arrow="ahs")
    f.text(270, 156, "not yet:", "tl", "start")
    f.text(270, 172, "change", "tl", "start")
    f.text(270, 188, "it", "tl", "start")
    f.line(126, 322, 126, 346, "ln", arrow="ahs", check=False)
    f.text(140, 338, "yes", "tl", "start")
    f.text(126, 366, "build it and test it", "tl")
    return f

@fig("shelf", "Side view of one shelf bracket. The weight W tries to turn the bracket about its bottom edge (the pivot). The top screw pulls with force F to stop it, and the wall pushes back with R at the bottom.")
def _():
    f = Fig(340, 274, "Side view of a shelf on a bracket fixed to a wall. Books on the shelf give a weight W acting down 110 millimetres from the wall. The top screw, 140 millimetres above the bottom edge of the bracket, pulls the bracket towards the wall with force F. The wall pushes the bottom edge away with force R.")
    f.line(120, 40, 120, 268, "ln thick")
    for y in range(48, 220, 14):
        f.line(112, y + 8, 120, y, "ln thin", check=False)
    f.rect(120, 70, 200, 6, "f2 s-ink sw1")
    x = 134
    for w, h in [(22, 34), (18, 30), (26, 36), (20, 28), (24, 34), (18, 32), (26, 30), (18, 35)]:
        f.rect(x, 70 - h, w - 2, h, "fm s-ink sw1", check=False)
        x += w
    f.rect(122, 76, 7, 164, "fm s-ink sw1", check=False)
    f.line(129, 228, 204, 78, "ln sw2", check=True)
    f.line(120, 20, 230, 20, "ln-m thin")
    for xx in (120, 230):
        f.line(xx, 15, xx, 25, "ln-m thin")
    f.text(175, 13, "110 mm")
    f.line(230, 78, 230, 128, "c1 sw2", arrow="ahs")
    f.text(244, 116, "W", "tl", "start")
    f.line(180, 100, 133, 100, "c3 sw2", arrow="ahs")
    f.text(156, 93, "F")
    f.line(80, 240, 115, 240, "c3 sw2", arrow="ahs")
    f.text(100, 258, "R")
    f.line(64, 100, 64, 240, "ln-m thin")
    for yy in (100, 240):
        f.line(59, yy, 69, yy, "ln-m thin")
    f.text(58, 174, "140 mm", "tl", "end")
    f.raw('<circle class="fi" cx="122" cy="240" r="4"/>')
    f.text(130, 258, "pivot", "tl", "start")
    return f

# ---------------------------------------------------------------- eng.routes
@fig("levels", "Qualification levels in England. A higher step is a higher level, and you can climb from one step to the next: an HNC can be topped up to a degree.")
def _():
    f = Fig(340, 292, "A staircase of five levels. Level 3: A Level, BTEC, T Level, advanced apprenticeship. Level 4: HNC, higher apprenticeship. Level 5: HND, foundation degree. Level 6: bachelor's degree such as BEng, degree apprenticeship. Level 7: master's degree such as MEng, Level 7 apprenticeship.")
    rows = [("Level 7", "MEng and other master's degrees", "Level 7 apprenticeship"),
            ("Level 6", "BEng and other bachelor's degrees", "degree apprenticeship"),
            ("Level 5", "HND, foundation degree", "higher apprenticeship"),
            ("Level 4", "HNC", "higher apprenticeship"),
            ("Level 3", "A Level, BTEC, T Level", "advanced apprenticeship")]
    for i, (lv, a, b) in enumerate(rows):
        y = 8 + 56 * i
        x = 8 + 14 * (4 - i)
        f.rect(x, y, 334 - x, 50, "fm s-ink sw1")
        f.text(x + 8, y + 18, lv, "tl tb", "start")
        f.text(x + 8, y + 32, a, "ts", "start")
        f.text(x + 8, y + 45, b, "ts", "start")
    return f

@fig("decide", "A decision path. Answer the questions from the top; each path ends at a route you can start to research. You can change route later.")
def _():
    f = Fig(340, 344, "Flowchart of three questions. Question 1: Level 3 maths, have it or taking it? No leads to foundation year, BTEC, T Level or apprenticeship first. Yes leads to question 2: do you want to be paid and learn at work? Yes leads to degree or higher apprenticeship. No leads to question 3: do you want the theory in depth, full time? No leads to HNC or HND and top up later. Yes leads to a degree, BEng or MEng.")
    def box(x, y, w, lines, cls):
        f.rect(x, y, w, 56, cls)
        top = y + 28 - (len(lines) - 1) * 8 + 4
        for k, t in enumerate(lines):
            f.text(x + w / 2, top + 16 * k, t)
    Q = "fm s-ink sw1"; A = "f2 s-acc sw2"
    box(6, 8, 176, ["Level 3 maths:", "have it, or", "taking it?"], Q)
    box(6, 100, 176, ["Do you want to be", "paid and learn", "at work?"], Q)
    box(6, 192, 176, ["Do you want the", "theory in depth,", "full time?"], Q)
    box(6, 284, 176, ["Degree:", "BEng or MEng"], A)
    box(218, 8, 116, ["Foundation", "year, BTEC,", "apprentice"], A)
    box(218, 100, 116, ["Degree or", "higher", "apprenticeship"], A)
    box(218, 192, 116, ["HNC or HND;", "top up", "later"], A)
    for y, side, down in [(36, "no", "yes"), (128, "yes", "no"), (220, "no", "yes")]:
        f.line(183, y, 214, y, "ln", arrow="ahs", check=False)
        f.text(199, y - 7, side)
        f.line(94, y + 29, 94, y + 61, "ln", arrow="ahs", check=False)
        f.text(108, y + 50, down, "tl", "start")
    return f

# ---------------------------------------------------------------- eng.university
def board_shape():
    # beam: pin A at x = 0, fulcrum B at x = l, load P at tip C (x = l + a). Deflection upwards positive, EI = 1, P = 1.
    l, a = 1.6, 3.2
    def v(x):
        if x <= l: return a / (6 * l) * x * (l * l - x * x)
        s = x - l
        return -(s / 6) * (2 * a * l + 3 * a * s - s * s)
    return v, l, a

@fig("board", "The diving board with a diver at the tip: the deflected shape (the movement is exaggerated) above its bending moment diagram. The curve is sharpest over the fulcrum B, where the moment is largest.")
def _():
    f = Fig(340, 262, "Above, a diving board held by a pin at A and resting on a fulcrum at B, with the diver's weight W at the tip C. The deflected shape rises slightly between A and B and bends down from B to C, curving the same way everywhere. Below, the bending moment diagram is a triangle of hogging moment, zero at A and C and greatest at B.")
    v, l, a = board_shape()
    X = lambda x: 34 + 58 * x
    k = 46 / abs(v(l + a))
    y0 = 66
    f.line(X(0), y0, X(l + a), y0, "ln-m thin dash")
    pts = [(X(x), y0 - k * v(x)) for x in [(l + a) * i / 96 for i in range(97)]]
    f.poly(pts, "ln thick")
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(X(0))} {n(y0 - 1)}l-8 -12l16 0Z"/>')
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(X(l))} {n(y0 + 3)}l-9 15l18 0Z"/>')
    f.text(X(0), 40, "A")
    f.text(X(l), 100, "B")
    tip = pts[-1]
    f.line(X(l + a), 52, X(l + a), tip[1] - 4, "c1 sw2", arrow="ahs")
    f.text(X(l + a), 40, "W")
    f.text(X(l + a) - 2, 134, "C")
    base = 182
    f.line(X(0), base, X(l + a), base, "ax")
    f.poly([(X(0), base), (X(l), base + 46), (X(l + a), base)], "c2 sw2")
    f.text(X(0), 174, "A")
    f.text(X(l), 174, "B")
    f.text(X(l + a), 174, "C")
    f.text(X(l), 246, "greatest M, hogging")
    f.text(X(3.7), 228, "M = 0 at A and C", "ts")
    return f

@fig("lids", "Turned and tilted, a square lid can slip through its own hole, because the hole's diagonal is longer than the lid's side. A round lid is the same width in every direction.")
def _():
    f = Fig(340, 186, "On the left, a square hole of side s with its diagonal, which is 1.41 s long, so a lid edge of length s fits along it easily. On the right, a round hole of diameter d: every straight line across it through the centre is d long.")
    f.rect(30, 34, 100, 100, "fm s-ink sw1")
    f.line(30, 134, 130, 34, "c1 sw2")
    f.text(80, 24, "side s")
    f.text(80, 154, "diagonal 1.41 s")
    f.text(80, 176, "square hole")
    f.raw('<circle class="fm s-ink sw1" cx="250" cy="84" r="52"/>')
    for ang in (0, 60, 120):
        t = ang * pi / 180
        f.line(250 - 52 * cos(t), 84 - 52 * sin(t), 250 + 52 * cos(t), 84 + 52 * sin(t), "c1 sw2")
    f.text(250, 24, "width d")
    f.text(250, 154, "every width is d")
    f.text(250, 176, "round hole")
    return f

run(FIGS)
