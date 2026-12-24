# data/eng.manufacturing.figs.py: draws every SVG figure of eng.manufacturing and checks the labels.
# Run: py data/eng.manufacturing.figs.py [name ...]   (prints compact SVG; "check" lists label clashes only)
import sys, os, importlib.util
from math import pi, cos, sin
sys.stdout.reconfigure(encoding="utf-8")
# the Fig class is shared with eng.design.figs.py
_s = importlib.util.spec_from_file_location("d", os.path.join(os.path.dirname(os.path.abspath(__file__)), "eng.design.figs.py"))
_d = importlib.util.module_from_spec(_s); _s.loader.exec_module(_d)
Fig, n = _d.Fig, _d.n

FIGS = {}
def fig(name, cap):
    def d(fn): FIGS[name] = (fn, cap); return fn
    return d

def lead(f, x, y, tx, ty): f.line(x, y, tx, ty, "ln-m thin", "ahs")

@fig("sand", "Section through a sand mould. Metal is poured into the basin, runs down the sprue and along the runner, and fills the cavity. The riser feeds metal back as the casting shrinks, and the core leaves a hole.")
def _():
    f = Fig(340, 262, "Section through a two-part sand mould. The top box is the cope and the bottom box is the drag, meeting at the parting line. A pouring basin leads into a vertical sprue, then a runner that enters the bottom of the cavity. A sand core passes through the cavity to form a hole. An open riser rises from the top of the cavity.")
    f.rect(30, 62, 280, 68, "fm2 s-ink sw1", False); f.rect(30, 130, 280, 68, "fm2 s-ink sw1", False)
    f.raw('<path class="fp s-ink sw1" d="M54 62H94L84 74L80 148H140V108H206V62H230V108H248V162H68V74Z"/>')
    f.raw('<rect class="f3 s-ink sw1" x="124" y="121" width="140" height="18"/>')
    f.line(16, 130, 30, 130, "ln dash", None, False); f.line(310, 130, 326, 130, "ln dash", None, False)
    f.text(10, 16, "pouring basin", "tl", "start"); lead(f, 50, 22, 70, 58)
    f.text(10, 40, "sprue", "tl", "start"); lead(f, 34, 51, 68, 92)
    f.text(246, 40, "riser", "tl", "start"); lead(f, 243, 40, 223, 68)
    f.text(276, 96, "cope", "tl tb"); f.text(276, 180, "drag", "tl tb")
    f.text(170, 222, "core"); lead(f, 170, 208, 176, 134)
    f.text(250, 222, "casting cavity"); lead(f, 236, 208, 220, 156)
    f.text(70, 222, "runner"); lead(f, 76, 208, 104, 157)
    f.text(170, 252, "dashed: parting line", "ts"); return f

@fig("mould", "An injection-moulding machine. The turning screw melts and meters the plastic, then pushes forward like a plunger to fill the closed mould.")
def _():
    f = Fig(340, 214, "Injection-moulding machine, from left to right: a clamp holds the moving half of the mould against the fixed half, with the cavity between them; a nozzle joins the mould to a heated barrel; inside the barrel a screw turns; plastic granules drop from a hopper into the barrel; a drive turns and pushes the screw.")
    f.rect(12, 98, 30, 30, "fm s-ink sw1"); f.rect(42, 64, 30, 98, "f2 s-ink sw1"); f.rect(72, 64, 22, 98, "f1 s-ink sw1")
    f.raw('<rect class="fp s-ink sw1" x="66" y="98" width="12" height="30"/>')
    f.line(78, 113, 94, 113, "ln sw2", None, False)
    f.poly([(94, 107), (110, 100), (110, 126), (94, 119)], "f3 s-ink sw1", True)
    f.rect(110, 96, 168, 34, "fp s-ink sw1")
    f.line(114, 113, 278, 113, "ln sw3")
    f.raw('<path class="ln sw2" d="' + "".join(f"M{x} 100l10 26" for x in range(116, 264, 16)) + '"/>')
    for x in (116, 150, 184):
        f.rect(x, 86, 26, 10, "fr s-ink sw1"); f.rect(x, 130, 26, 10, "fr s-ink sw1")
    f.poly([(230, 52), (274, 52), (258, 96), (246, 96)], "f2 s-ink sw1", True)
    f.rect(278, 92, 46, 42, "fm s-ink sw1")
    f.text(252, 38, "hopper")
    f.text(150, 62, "heaters"); lead(f, 150, 68, 150, 82)
    f.text(301, 154, "drive")
    f.text(8, 24, "moving half", "tl", "start"); lead(f, 46, 30, 52, 60)
    f.text(78, 46, "fixed half", "tl", "start"); lead(f, 84, 55, 84, 62)
    f.text(8, 186, "clamp", "tl", "start"); lead(f, 24, 172, 24, 132)
    f.text(84, 204, "cavity"); lead(f, 82, 190, 72, 134)
    f.text(130, 176, "nozzle"); lead(f, 120, 162, 102, 126)
    f.text(212, 176, "screw in barrel"); lead(f, 210, 162, 210, 134)
    return f

def turn(f, cx, cy, rx, ry, a0, a1, sweep):
    p = lambda a: (cx + rx * cos(a), cy + ry * sin(a))
    x0, y0 = p(a0); x1, y1 = p(a1); big = 1 if abs(a1 - a0) > pi else 0
    f.raw(f'<path class="c2 sw2" d="M{n(x0)} {n(y0)}A{n(rx)} {n(ry)} 0 {big} {sweep} {n(x1)} {n(y1)}" marker-end="url(#ahs)"/>')

@fig("machines", "In turning, the work spins and the tool feeds along it. In milling, the cutter spins and the table feeds the work past it.")
def _():
    f = Fig(340, 318, "Two machines. Turning on a lathe: a chuck grips a cylinder that rotates, and a pointed tool moves along its length, cutting a smaller diameter. Milling: a rotating cutter on a vertical spindle cuts a step in a block clamped to a table that moves sideways underneath.")
    f.text(170, 16, "turning (lathe)", "tl tb")
    f.rect(28, 36, 34, 84, "f2 s-ink sw1")
    f.poly([(62, 56), (170, 56), (170, 64), (262, 64), (262, 92), (170, 92), (170, 100), (62, 100)], "fm s-ink sw1", True)
    turn(f, 282, 78, 9, 26, -pi * 0.6, pi * 0.6, 1)
    f.poly([(170, 101), (182, 118), (170, 132), (158, 118)], "f3 s-ink sw1", True)
    f.line(148, 144, 96, 144, "c1 sw2", "ahs")
    f.text(45, 138, "chuck"); f.text(212, 46, "work turns"); f.text(188, 126, "tool", "tl", "start"); f.text(122, 160, "feed")
    f.text(170, 184, "milling", "tl tb")
    f.rect(158, 196, 24, 26, "f2 s-ink sw1")
    f.rect(152, 222, 36, 36, "f3 s-ink sw1")
    f.raw('<path class="ln thin" d="M158 222l8 36M170 222l8 36"/>')
    turn(f, 170, 209, 30, 9, pi * 0.15, pi * 0.85, 1)
    f.poly([(70, 242), (152, 242), (152, 258), (266, 258), (266, 280), (70, 280)], "fm s-ink sw1", True)
    f.rect(52, 280, 236, 14, "f2 s-ink sw1")
    f.line(136, 306, 196, 306, "c1 sw2", "ahs")
    f.text(206, 206, "cutter turns", "tl", "start"); f.text(110, 266, "work"); f.text(252, 310, "table feeds")
    return f

@fig("forming", "Three ways to force solid metal into shape. Extrusion pushes it through a die, forging squeezes it between dies, and rolling thins it between rollers.")
def _():
    f = Fig(340, 384, "Three processes. Extrusion: a ram pushes a billet through a shaped hole in a die, and a long bar of constant cross-section comes out. Forging: an upper die moves down and squeezes a hot billet against a lower die. Rolling: a thick strip passes between two rollers turning in opposite directions and leaves thinner and longer.")
    f.text(170, 16, "extrusion", "tl tb")
    f.rect(50, 30, 150, 12, "f2 s-ink sw1"); f.rect(50, 82, 150, 12, "f2 s-ink sw1")
    f.rect(60, 42, 18, 40, "f3 s-ink sw1"); f.rect(78, 42, 122, 40, "fm s-ink sw1")
    f.rect(200, 30, 20, 25, "f2 s-ink sw1"); f.rect(200, 69, 20, 25, "f2 s-ink sw1")
    f.rect(220, 55, 90, 14, "fm s-ink sw1", False)
    f.line(16, 62, 56, 62, "c1 sw2", "ahs")
    f.text(30, 110, "ram"); lead(f, 44, 97, 60, 84); f.text(140, 112, "billet"); f.text(232, 112, "die"); f.text(286, 48, "product")
    f.text(170, 138, "forging", "tl tb")
    f.poly([(110, 156), (230, 156), (230, 182), (196, 182), (184, 196), (156, 196), (144, 182), (110, 182)], "f2 s-ink sw1", True)
    f.rect(140, 200, 60, 24, "fr s-ink sw1")
    f.poly([(110, 228), (144, 228), (156, 224), (184, 224), (196, 228), (230, 228), (230, 244), (110, 244)], "f2 s-ink sw1", True)
    f.line(92, 156, 92, 200, "c1 sw2", "ahs")
    f.text(276, 172, "upper die"); f.text(276, 240, "lower die"); f.text(276, 214, "hot billet"); lead(f, 224, 210, 204, 212)
    f.text(34, 270, "rolling", "tl tb", "start")
    f.raw('<circle class="f2 s-ink sw1" cx="180" cy="285" r="26"/><circle class="f2 s-ink sw1" cx="180" cy="351" r="26"/>')
    f.raw('<path class="fm s-ink sw1" d="M60 303H161.2A26 26 0 0 0 180 311H290V325H180A26 26 0 0 0 161.2 333H60Z"/>')
    f.raw('<path class="c2 sw2" d="M196 285A16 16 0 0 0 180 269" marker-end="url(#ahs)"/><path class="c2 sw2" d="M196 351A16 16 0 0 1 180 367" marker-end="url(#ahs)"/>')
    f.line(296, 318, 330, 318, "c1 sw2", "ahs")
    f.segs += [(60, 303, 161, 303), (180, 311, 290, 311), (60, 333, 161, 333), (180, 325, 290, 325)]
    f.text(92, 295, "thick in"); f.text(256, 302, "thin out")
    return f

@fig("features", "Features that let a moulded or cast part come out of the mould without damage or sink marks.")
def _():
    f = Fig(340, 216, "Cross-section of a moulded tray with its open side up. The side walls lean outwards slightly: the draft angle. The floor and walls are the same thickness. A thinner rib stands on the floor. The inside corners are rounded. The part is ejected upwards, out of the mould.")
    f.raw('<path class="fm s-ink sw2" d="M70 52L82 140Q84 158 102 158H238Q256 158 258 140L270 52H258L246 138Q245 146 236 146H176V98Q176 92 171 92Q166 92 166 98V146H104Q95 146 94 138L82 52Z"/>')
    f.line(70, 52, 70, 148, "ln-m thin dash", None, False)
    f.line(322, 120, 322, 62, "c1 sw2", "ahs")
    f.text(316, 138, "eject")
    f.text(8, 22, "draft angle", "tl", "start"); lead(f, 40, 30, 72, 78)
    f.text(171, 40, "thin rib"); lead(f, 171, 48, 171, 86)
    f.text(170, 198, "even wall thickness"); lead(f, 140, 184, 130, 162); lead(f, 236, 184, 262, 118)
    f.text(34, 198, "radius"); lead(f, 40, 184, 94, 152)
    return f

@fig("bend", "A 90° bend. The outside stretches and the inside is squashed; the neutral line between them keeps its length, so it sets the size of the flat blank.")
def _():
    f = Fig(340, 214, "A sheet of thickness t bent through 90 degrees with inside radius R. A straight flange A runs horizontally, then a quarter circle, then a straight flange B upwards. A dashed neutral line runs inside the thickness, a distance k times t from the inner face.")
    f.raw('<path class="fm s-ink sw1" d="M60 140H200A40 40 0 0 0 240 100V26H260V100A60 60 0 0 1 200 160H60Z"/>')
    f.raw('<path class="c1 sw2 dash" d="M60 148H200A48 48 0 0 0 248 100V26"/>')
    f.line(200, 100, 228, 128, "ln-m", "ahs")
    f.raw('<circle class="fi" cx="200" cy="100" r="3"/>')
    f.line(200, 100, 200, 134, "ln-m thin dash", None, False); f.line(200, 100, 234, 100, "ln-m thin dash", None, False)
    f.text(198, 128, "R", "tl", "end")
    f.line(42, 140, 42, 160, "ln thin", None, False); f.line(36, 140, 56, 140, "ln thin"); f.line(36, 160, 56, 160, "ln thin")
    f.text(24, 154, "t"); f.text(130, 128, "flange A"); f.text(290, 60, "flange B")
    f.text(110, 190, "neutral line"); lead(f, 120, 176, 134, 153)
    f.text(286, 190, "bend arc"); lead(f, 272, 176, 246, 140)
    return f

@fig("reflow", "A surface-mount line and the oven temperature a board sees. The solder paste melts above about 217 °C for lead-free SAC solder, then freezes into joints.")
def _():
    f = Fig(340, 362, "Four stages in order: 1 print solder paste through a stencil, 2 pick and place the components, 3 reflow in an oven, 4 inspect. Below, a graph of board temperature against time: a preheat ramp to about 150 degrees, a slow soak to about 180 degrees, a rise to a peak of about 245 degrees above the 217 degree melting line, then cooling.")
    for x, y, a, b in ((14, 10, "1 print paste", "(stencil)"), (188, 10, "2 place parts", "(pick-and-place)"), (188, 92, "3 reflow", "(oven)"), (14, 92, "4 inspect", "(camera)")):
        f.rect(x, y, 138, 52, "f1 s-acc sw2"); f.text(x + 69, y + 21, a, "tl tb"); f.text(x + 69, y + 40, b, "ts")
    f.line(154, 36, 184, 36, "ln sw2", "ahs"); f.line(257, 64, 257, 88, "ln sw2", "ahs"); f.line(186, 118, 156, 118, "ln sw2", "ahs")
    y0 = 334; Y = lambda T: y0 - 0.6 * T; X = lambda t: 50 + 1.0 * t
    f.line(50, y0, 330, y0, "ax", "ahs"); f.line(50, y0, 50, 160, "ax", "ahs")
    pts = [(0, 25), (60, 150), (140, 180), (180, 245), (200, 245), (265, 60)]
    f.poly([(X(t), Y(T)) for t, T in pts], "c1 sw2")
    f.line(50, Y(217), 318, Y(217), "ln-m thin dash")
    f.text(64, Y(217) - 7, "217 °C: melts", "ts", "start")
    f.text(X(30) + 38, Y(60), "preheat", "ts"); f.text(X(100), Y(150) + 24, "soak", "ts"); f.text(X(190), Y(245) - 8, "peak 245 °C", "ts"); f.text(306, 230, "cooling", "ts")
    f.text(58, 170, "T / °C", "tl", "start"); f.text(318, 352, "time", "tl")
    for T in (100, 200): f.line(46, Y(T), 50, Y(T), "ln thin", None, False); f.text(44, Y(T) + 4, str(T), "ts", "end")
    return f

if __name__ == "__main__":
    args = sys.argv[1:]
    for name, (fn, cap) in FIGS.items():
        f = fn(); f.check(name)
        if name in args: print(f"--- {name}\n" + f.svg(cap))
