# data/eng.exam.design.figs.py: figures of eng.exam.design. Run: py data/eng.exam.design.figs.py [name|check]
import sys, re
from math import sin, cos, radians, sqrt, pi
sys.stdout.reconfigure(encoding="utf-8")
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".")
class Fig:
    def __init__(s, w, h, label): s.w, s.h, s.label, s.o, s.boxes, s.segs = w, h, label, [], [], []
    def line(s, x1, y1, x2, y2, c="ln", arrow=None, check=True):
        a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"{a}/>')
        if check: s.segs.append((x1, y1, x2, y2))
    def poly(s, pts, c, close=False, check=True):
        s.o.append(f'<path class="{c}" d="M' + "L".join(f"{n(x)} {n(y)}" for x, y in pts) + ("Z" if close else "") + '"/>')
        q = pts + [pts[0]] if close else pts
        if check: s.segs += [(*q[i], *q[i + 1]) for i in range(len(q) - 1)]
    def raw(s, t): s.o.append(t)
    def rect(s, x, y, w, h, c, rx=0, check=True):
        r = f' rx="{n(rx)}"' if rx else ""
        s.o.append(f'<rect class="{c}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}"{r}/>')
        if check: s.segs += [(x, y, x + w, y), (x + w, y, x + w, y + h), (x, y + h, x + w, y + h), (x, y, x, y + h)]
    def circle(s, cx, cy, r, c, check=True):
        s.o.append(f'<circle class="{c}" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"/>')
        if check: s.segs += [(cx + r*cos(radians(a)), cy + r*sin(radians(a)), cx + r*cos(radians(a+15)), cy + r*sin(radians(a+15))) for a in range(0, 360, 15)]
    def arc(s, cx, cy, r, a0, a1, c, arrow=None):
        p0 = (cx + r*cos(radians(a0)), cy + r*sin(radians(a0))); p1 = (cx + r*cos(radians(a1)), cy + r*sin(radians(a1)))
        sw = 1 if a1 > a0 else 0; a = f' marker-end="url(#{arrow})"' if arrow else ""
        s.o.append(f'<path class="{c}" d="M{n(p0[0])} {n(p0[1])}A{n(r)} {n(r)} 0 {int(abs(a1-a0)>180)} {sw} {n(p1[0])} {n(p1[1])}"{a}/>')
        k = 12
        P = [(cx + r*cos(radians(a0+(a1-a0)*i/k)), cy + r*sin(radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
        s.segs += [(*P[i], *P[i+1]) for i in range(k)]
    def text(s, x, y, t, c="tl", anchor="middle", inside=False):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        s.o.append(f'<text class="{c}" x="{n(x)}" y="{n(y)}"{a}>{t}</text>')
        t = re.sub("<[^>]+>", "", t); w = len(t) * (6.6 if "ts" not in c else 6)
        x0 = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
        s.boxes.append((x0, y - 10, x0 + w, y + 3, t, inside))
    def lead(s, x1, y1, x2, y2): s.o.append(f'<path class="ln-m thin" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}"/>')
    def check(s, name):
        def hit(b, g):
            x0, y0, x1, y1 = b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2
            for i in range(81):
                t = i / 80; x = g[0] + t * (g[2] - g[0]); y = g[1] + t * (g[3] - g[1])
                if x0 < x < x1 and y0 < y < y1: return True
        for i, b in enumerate(s.boxes):
            if b[0] < 1 or b[2] > s.w - 1 or b[1] < 1 or b[3] > s.h - 1: print(name, "label off the page:", b[4], [round(v) for v in b[:4]])
            for g in s.segs:
                if hit(b, g): print(name, "label on a line:", b[4], [round(v) for v in g], [round(v) for v in b[:4]]); break
            for d in s.boxes[i + 1:]:
                if b[0] < d[2] + 3 and d[0] < b[2] + 3 and b[1] < d[3] and d[1] < b[3]: print(name, "labels touch:", b[4], "/", d[4])
    def svg(s, cap, cls="fig small"):
        return (f'<figure class="{cls}"><svg viewBox="0 0 {n(s.w)} {n(s.h)}" role="img" aria-label="{s.label}">' + "".join(s.o) + f"</svg><figcaption>{cap}</figcaption></figure>")
FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

@fig("arch", "The roof panel of the shelter in question 3.")
def _():
    f = Fig(330, 128, "A curved roof panel in side view: a circular arc standing on a straight chord 1.80 metres long, rising 0.30 metres above the middle of the chord.")
    s = 240 / 1.8; y = 80; r = 1.5 * s; h = 0.3 * s
    assert abs((r - h) ** 2 + 120 ** 2 - r ** 2) < 1e-6
    f.raw(f'<path class="c1 sw3" d="M45 {n(y)}A{n(r)} {n(r)} 0 0 1 285 {n(y)}"/>')
    f.line(45, y, 285, y, "ln-m thin dash")
    f.line(165, y - 2, 165, y - h + 3, "ln thin", "ahs"); f.text(172, 66, "0.30 m", anchor="start")
    f.line(45, 100, 285, 100, "ln-m thin"); f.line(45, 93, 45, 107, "ln-m thin"); f.line(285, 93, 285, 107, "ln-m thin")
    f.text(165, 118, "chord 1.80 m")
    f.text(92, 30, "curved panel")
    return f

@fig("clamp", "Model sketch 1: a quick-release clamp that holds a rescue lamp on a 30 mm pole, seen looking down the pole.")
def _():
    f = Fig(340, 262, "Annotated sketch of a pole clamp seen from above. A round pole sits inside two half-ring jaws with a rubber liner. The jaws turn about a hinge pin on the left. On the right a stud passes through two ears; a lock nut is on one end and a cam lever on the other. The lever is drawn closed, and dashed in its open position, with an arrow showing the closing movement.")
    cx, cy = 130, 105
    f.circle(cx, cy, 30, "f2 s-ink sw1")
    for up in (1, -1):
        y = cy - 2 * up; sw = 1 if up == 1 else 0
        f.raw(f'<path class="f3 s-ink sw1" d="M{cx-50} {y}A50 50 0 0 {sw} {cx+50} {y}L{cx+36} {y}A36 36 0 0 {1-sw} {cx-36} {y}Z"/>')
        f.raw(f'<path class="c3 sw3" d="M{cx-33} {y}A33 33 0 0 {sw} {cx+33} {y}"/>')
        f.segs += [(cx + 50*cos(radians(a)), cy - up*50*sin(radians(a)), cx + 50*cos(radians(a+12)), cy - up*50*sin(radians(a+12))) for a in range(0, 180, 12)]
    f.rect(cx - 18, 38, 36, 19, "f3 s-ink sw1")
    f.circle(cx - 50, cy, 6, "fi")
    f.rect(cx + 48, 89, 34, 14, "f3 s-ink sw1"); f.rect(cx + 48, 107, 34, 14, "f3 s-ink sw1")
    f.line(200, 78, 200, 140, "ln sw3")
    f.rect(192, 79, 16, 10, "f2 s-ink sw1")
    f.circle(200, 134, 13, "f1 s-ink sw1")
    f.raw('<path class="f1 s-ink sw1" d="M200 134L292 135Q299 140 292 146L200 147Z"/>'); f.segs += [(200,134,296,136),(200,147,292,146)]
    f.circle(200, 140, 3, "fi", check=False)
    f.line(193, 147, 193, 228, "ln dash"); f.line(207, 147, 207, 228, "ln dash"); f.line(193, 228, 207, 228, "ln dash")
    f.arc(200, 140, 62, 76, 17, "c1 sw2", "ahs")
    f.text(130, 30, "to lamp body")
    f.text(225, 42, "jaws: moulded", anchor="start"); f.text(225, 57, "nylon (PA66)", anchor="start"); f.lead(222, 50, 172, 75)
    f.text(225, 82, "stud + lock nut", anchor="start"); f.lead(222, 80, 210, 84)
    f.text(8, 50, "rubber", anchor="start"); f.text(8, 65, "liner", anchor="start"); f.lead(52, 62, 104, 84)
    f.text(8, 108, "hinge", anchor="start"); f.text(8, 123, "pin", anchor="start"); f.lead(48, 105, 72, 105)
    f.text(130, 109, "pole", inside=True)
    f.text(20, 180, "moving jaw", anchor="start"); f.lead(60, 167, 98, 141)
    f.text(222, 124, "cam lever, closed", anchor="start")
    f.text(180, 222, "open", anchor="end")
    f.text(268, 208, "close", anchor="start"); f.lead(266, 203, 248, 190)
    return f

@fig("winch", "Model sketch 2: a hand winch with a ratchet, seen along the drum shaft. The pawl lets the wheel turn the winding way only.")
def _():
    f = Fig(340, 300, "Annotated sketch of a hand winch seen along its shaft. A ratchet wheel with sloping teeth is fixed to the drum shaft. A pawl pivoted above and to the left rests against the steep face of a tooth. A crank with a handle turns the shaft; an arrow shows the winding direction, clockwise. A rope leaves the left side of the hidden drum and carries a water container.")
    cx, cy, ro, ri, N = 140, 110, 44, 34, 14
    P = []
    for k in range(N):
        a = radians(k * 360 / N); b = radians((k + 1) * 360 / N)
        P += [(cx + ri*sin(a), cy - ri*cos(a)), (cx + ro*sin(a), cy - ro*cos(a))]
    f.poly(P, "f2 s-ink sw1", True)
    f.raw(f'<circle class="ln thin dash" cx="{cx}" cy="{cy}" r="20"/>')
    yo = cy + sqrt(ro**2 - 20**2)
    f.line(cx - 20, cy, cx - 20, yo - 4, "ln dash"); f.line(cx - 20, yo - 4, cx - 20, 232, "ln sw2")
    f.rect(95, 232, 50, 40, "f1 s-ink sw1")
    f.circle(cx, cy, 5, "fi", check=False)
    hx, hy = cx + 92*cos(radians(30)), cy + 92*sin(radians(30))
    f.line(cx, cy, hx, hy, "ln sw4")
    f.circle(hx, hy, 8, "f3 s-ink sw1")
    f.arc(cx, cy, 108, 38, 68, "c1 sw2", "ahs")
    # pawl: tip just left of the steep face at the top
    piv = (84, 46); tip = (cx - 1, cy - 35)
    f.line(piv[0], piv[1], tip[0], tip[1], "ln sw4")
    f.circle(piv[0], piv[1], 5, "f3 s-ink sw1", check=False)
    f.line(cx - 1, cy - ri, cx, cy - ro, "c1 sw2", check=False)
    f.poly([(112, 32), (108, 37), (116, 42), (108, 47), (116, 52), (112, 57)], "ln thin")
    for k in (1, 2):  # the pawl bar clears the tooth tips behind its own end
        a = radians(-k * 360 / N); x, y = cx + ro*sin(a), cy - ro*cos(a)
        yl = piv[1] + (tip[1]-piv[1]) * (x-piv[0])/(tip[0]-piv[0]); assert yl + 3 < y + 0.5 or x < piv[0], (k, yl, y)
    f.text(70, 30, "pawl", anchor="end"); f.lead(66, 32, 80, 43)
    f.text(124, 24, "light spring", anchor="start")
    f.text(195, 62, "ratchet wheel,", anchor="start"); f.text(195, 77, "keyed to shaft", anchor="start"); f.lead(192, 72, 181, 90)
    f.text(10, 100, "drum", anchor="start"); f.text(10, 115, "(behind)", anchor="start"); f.lead(68, 105, 122, 102)
    f.text(233, 138, "steel crank,", anchor="start"); f.text(233, 153, "r = 200 mm", anchor="start")
    f.text(222, 208, "wind", anchor="start"); f.lead(219, 204, 204, 196)
    f.text(108, 190, "wire rope", anchor="end")
    f.text(155, 250, "water, 200 N", anchor="start")
    f.text(155, 292, "shaft in bushes in two side plates", "tl")
    return f

@fig("flow", "The flowchart of the flood alarm. Each decision has two labelled exits, and every loop returns to a point that does the work again.")
def _():
    f = Fig(340, 418, "Flowchart. Start. Read water sensor. Decision: water high? If no, wait 1 second and go back to read the sensor. If yes, set count to 0, sound the buzzer on for 0.5 seconds and off for 0.5 seconds, add 1 to count, then decision: count equals 3? If no, sound the buzzer again. If yes, go back to read the sensor.")
    cx = 140
    def box(x, y, w, h, t, rx=0):
        f.rect(x - w/2, y - h/2, w, h, "f1 s-ink sw1", rx); 
        for i, s in enumerate(t): f.text(x, y + 4 + 15*(i - (len(t)-1)/2), s, inside=True)
    def dia(x, y, a, b, t):
        f.poly([(x - a, y), (x, y - b), (x + a, y), (x, y + b)], "f3 s-ink sw1", True); f.text(x, y + 4, t, inside=True)
    box(cx, 22, 90, 28, ["Start"], 14)
    f.poly([(cx-58, 58), (cx+72, 58), (cx+58, 88), (cx-72, 88)], "f2 s-ink sw1", True); f.text(cx, 77, "read sensor", inside=True)
    dia(cx, 130, 68, 26, "water high?")
    box(285, 130, 80, 30, ["wait 1 s"])
    box(cx, 194, 130, 28, ["count = 0"])
    # an output, so a parallelogram; its sloping sides cross y = 245 where the old box's sides were
    f.poly([(cx-58, 226), (cx+72, 226), (cx+58, 264), (cx-72, 264)], "f2 s-ink sw1", True)
    f.text(cx, 241.5, "buzzer on 0.5 s,", inside=True); f.text(cx, 256.5, "off 0.5 s", inside=True)
    box(cx, 296, 130, 28, ["add 1 to count"])
    dia(cx, 350, 65, 24, "count = 3?")
    f.line(cx, 36, cx, 56, "ln", "ahs"); f.line(cx, 88, cx, 102, "ln", "ahs"); f.line(cx, 156, cx, 178, "ln", "ahs")
    f.line(cx, 208, cx, 224, "ln", "ahs"); f.line(cx, 264, cx, 280, "ln", "ahs"); f.line(cx, 310, cx, 324, "ln", "ahs")
    f.line(208, 130, 243, 130, "ln", "ahs")
    f.poly([(285, 115), (285, 73)], "ln"); f.line(285, 73, 207, 73, "ln", "ahs")
    f.poly([(75, 350), (40, 350), (40, 245)], "ln"); f.line(40, 245, 73, 245, "ln", "ahs")
    f.poly([(cx, 374), (cx, 398), (15, 398), (15, 73)], "ln"); f.line(15, 73, 73, 73, "ln", "ahs")
    f.text(225, 122, "No"); f.text(152, 171, "Yes", anchor="start"); f.text(62, 342, "No"); f.text(152, 390, "Yes", anchor="start")
    return f

@fig("float", "A tethered float switch. The long swing between the two positions stops the pump from switching on and off rapidly.")
def _():
    f = Fig(340, 236, "Annotated sketch of a float switch on a pump. A float on a flexible cable is tied to the side of the pump. When the water is high the float rises to 45 degrees above the tie point and switches the pump on. When the water is low the float hangs 45 degrees below, dashed, and switches the pump off, while the intake strainer is still under water.")
    ax, ay, L = 100, 115, 100
    f.rect(46, 62, 54, 136, "f2 s-ink sw1", 6)
    f.rect(40, 198, 66, 16, "f3 s-ink sw1")
    for x in range(48, 102, 8): f.line(x, 201, x, 211, "ln thin")
    f.line(20, 216, 320, 216, "ln thick")
    d = L*cos(radians(45)); up = (ax + d, ay - d); lo = (ax + d, ay + d)
    f.raw(f'<path class="ln sw2" d="M{ax} {ay}Q{n(ax+30)} {n(ay-8)} {n(up[0]-13)} {n(up[1]+9)}"/>')
    f.raw(f'<path class="ln dash" d="M{ax} {ay}Q{n(ax+30)} {n(ay+8)} {n(lo[0]-13)} {n(lo[1]-9)}"/>')
    f.raw(f'<ellipse class="f1 s-ink sw1" cx="{n(up[0])}" cy="{n(up[1])}" rx="19" ry="12" transform="rotate(-45 {n(up[0])} {n(up[1])})"/>')
    f.raw(f'<ellipse class="ln dash" cx="{n(lo[0])}" cy="{n(lo[1])}" rx="19" ry="12" transform="rotate(45 {n(lo[0])} {n(lo[1])})"/>')
    f.circle(ax, ay, 4, "fi", check=False)
    f.arc(ax, ay, 84, 32, -32, "c1 sw2", "ahs")
    f.line(192, up[1], 298, up[1], "c2 dash"); f.line(192, lo[1], 298, lo[1], "c2 dash")
    f.line(286, up[1] + 3, 286, lo[1] - 3, "ln thin", "ahs"); f.line(286, lo[1] - 3, 286, up[1] + 3, "ln thin", "ahs", False)
    f.text(245, up[1] + 16, "on level"); f.text(245, lo[1] - 8, "off level")
    f.text(280, 145, "212 mm", anchor="end")
    f.text(170, 22, "float: sealed shell, ball + microswitch")
    f.text(192, 105, "150 mm cable", anchor="start")
    f.text(73, 90, "pump", inside=True)
    f.text(150, 232, "intake strainer", "tl", anchor="middle"); f.lead(100, 228, 82, 214)
    return f

if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "check"
    for k, (fn, cap) in FIGS.items():
        f = fn()
        if a == "check": f.check(k)
        elif a == k or a == "all": print(f.svg(cap))
