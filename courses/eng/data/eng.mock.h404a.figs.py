# data/eng.mock.h404a.figs.py: figures of eng.mock.h404a. Run: py data/eng.mock.h404a.figs.py [name|check]
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from eng_figbase import *

@fig("ramp", "The powered ramp in side view. It is shown down, and folded up (dashed). Not to scale.")
def _():
    f = Fig(340, 214, "Side view of a folding ramp. The ramp deck, 1.20 metres long, is hinged at the top of a doorstep and slopes down to the ground. A motor and worm gear box sit at the hinge. A dashed outline shows the ramp folded up vertically.")
    hx, hy = 230, 150            # hinge at the top of the step
    f.line(20, 176, 225, 176, "ln thick"); f.line(230, hy, 230, 176, "ln thick"); f.line(230, hy, 325, hy, "ln thick")
    f.line(hx, hy, 30, 175, "c1 sw3")
    f.line(hx, hy, hx, 24, "ln dash")
    f.circle(hx, hy, 6, "fi")
    f.rect(243, 108, 46, 28, "f2 s-ink sw1", 4); f.line(235, 145, 243, 133, "ln sw2", None, False)
    f.arc(hx, hy, 92, 188, 265, "c2 sw2", "ahs")
    f.text(92, 150, "deck, 1.20 m"); f.lead(95, 154, 112, 163)
    f.text(130, 62, "folds up"); f.text(222, 24, "folded", anchor="end")
    f.text(266, 88, "motor and"); f.text(266, 101, "worm gear")
    f.text(251, 170, "hinge", anchor="start"); f.lead(248, 165, 236, 154)
    f.text(120, 197, "path to the door"); f.text(314, 144, "floor")
    return f

@fig("gears", "The drive from the winding handle to the generator, seen from above. Each vertical bar is a gear wheel; the lines through them are shafts.")
def _():
    f = Fig(340, 262, "Gear train drawn from above. Shaft one carries the winding handle and gear A with 60 teeth. Gear A drives gear B with 12 teeth on shaft two. Shaft two also carries gear C with 50 teeth, which drives gear D with 10 teeth on shaft three, the generator shaft.")
    y1, y2, y3 = 82, 154, 214    # shaft heights: gaps = sum of the two radii
    ax, cx = 96, 178
    f.line(30, y1, 122, y1, "ln sw2"); f.line(70, y2, 204, y2, "ln sw2"); f.line(152, y3, 246, y3, "ln sw2")
    f.rect(ax - 7, y1 - 60, 14, 120, "f1 s-ink sw1"); f.rect(ax - 7, y2 - 12, 14, 24, "f2 s-ink sw1")
    f.rect(cx - 7, y2 - 50, 14, 100, "f1 s-ink sw1"); f.rect(cx - 7, y3 - 10, 14, 20, "f2 s-ink sw1")
    f.line(30, y1, 30, 118, "ln sw3"); f.rect(18, 118, 24, 13, "f3 s-ink sw1", 4)
    f.rect(246, 198, 82, 32, "f3 s-ink sw1", 4); f.text(287, 219, "generator", inside=True)
    f.text(30, 148, "handle")
    f.text(112, 36, "A: 60 teeth", anchor="start")
    f.text(96, 184, "B: 12 teeth")
    f.text(194, 112, "C: 50 teeth", anchor="start")
    f.text(56, 244, "D: 10 teeth", anchor="start"); f.lead(132, 236, 170, 222)
    f.text(238, 144, "shaft 2", anchor="start"); f.lead(234, 141, 206, 152)
    return f

@fig("probe", "The sensing circuit. The probe's resistance falls when the compost is wet.")
def _():
    f = Fig(300, 184, "Potential divider. A 5.0 volt supply connects through the soil probe to the output node, and a 10 kilohm fixed resistor connects the output node to 0 volts. The output goes to the microcontroller input.")
    x = 100
    f.line(60, 22, 140, 22, "ln"); f.text(148, 26, "+5.0 V", anchor="start")
    f.line(x, 22, x, 34, "ln"); f.rect(x - 11, 34, 22, 44, "f1 s-ink sw1"); f.line(x, 78, x, 106, "ln"); f.rect(x - 11, 106, 22, 44, "f2 s-ink sw1"); f.line(x, 150, x, 164, "ln")
    f.line(60, 164, 140, 164, "ln"); f.text(148, 168, "0 V", anchor="start")
    f.circle(x, 92, 3, "fi", False); f.line(x, 92, 184, 92, "ln", "ahs")
    f.text(80, 60, "soil probe", anchor="end"); f.text(80, 132, "10 kΩ", anchor="end")
    f.text(192, 89, "output, to the", anchor="start"); f.text(192, 103, "microcontroller", anchor="start")
    return f

@fig("flow", "A model flowchart for the plant waterer. Every path ends at the wait, and then the soil is read again.")
def _():
    f = Fig(340, 452, "Flowchart. Start. Read the soil probe. Decision: soil dry? If no, wait 10 minutes and read the probe again. If yes, decision: water in the tank? If no, turn the warning light on and then wait 10 minutes. If yes, turn the warning light off, run the pump for 5 seconds, then turn it off, then wait 10 minutes and read the probe again.")
    cx = 120
    def box(x, y, w, h, t, rx=0):
        f.rect(x - w/2, y - h/2, w, h, "f1 s-ink sw1", rx)
        for i, s in enumerate(t): f.text(x, y + 4 + 15*(i - (len(t)-1)/2), s, inside=True)
    def dia(x, y, a, b, t):
        f.poly([(x - a, y), (x, y - b), (x + a, y), (x, y + b)], "f3 s-ink sw1", True)
        for i, s in enumerate(t): f.text(x, y + 4 + 14*(i - (len(t)-1)/2), s, inside=True)
    def para(x, y, w, h, t):
        f.poly([(x - w/2 + 12, y - h/2), (x + w/2 + 6, y - h/2), (x + w/2 - 12, y + h/2), (x - w/2 - 6, y + h/2)], "f2 s-ink sw1", True)
        for i, s in enumerate(t): f.text(x, y + 4 + 15*(i - (len(t)-1)/2), s, inside=True)
    box(cx, 20, 80, 26, ["Start"], 13)
    para(cx, 66, 120, 28, ["read probe"])
    dia(cx, 122, 58, 26, ["soil dry?"])
    dia(cx, 196, 66, 28, ["water in", "tank?"])
    para(256, 196, 96, 40, ["warning", "light on"])
    para(cx, 258, 144, 28, ["warning light off"])
    para(cx, 314, 120, 40, ["pump on 5 s,", "then off"])
    box(cx, 384, 120, 28, ["wait 10 min"])
    f.line(cx, 33, cx, 50, "ln", "ahs"); f.line(cx, 80, cx, 94, "ln", "ahs"); f.line(cx, 148, cx, 166, "ln", "ahs")
    f.line(cx, 224, cx, 242, "ln", "ahs"); f.line(cx, 272, cx, 292, "ln", "ahs"); f.line(cx, 334, cx, 368, "ln", "ahs")
    f.line(186, 196, 205, 196, "ln", "ahs")
    f.poly([(256, 216), (256, 384)], "ln"); f.line(256, 384, 182, 384, "ln", "ahs")
    f.poly([(178, 122), (324, 122), (324, 384), (256, 384)], "ln")
    f.poly([(cx, 398), (cx, 422), (22, 422), (22, 66)], "ln"); f.line(22, 66, 54, 66, "ln", "ahs")
    f.text(196, 115, "No", anchor="start"); f.text(128, 163, "Yes", anchor="start")
    f.text(192, 186, "No"); f.text(128, 237, "Yes", anchor="start")
    return f

@fig("clamp", "A model sketch for (a): a screw clamp seen from the side, with the frame tube in its jaws.")
def _():
    f = Fig(340, 286, "Annotated sketch of a screw clamp. A frame tube sits between a fixed V-shaped jaw on the left and a moving V-shaped jaw, both lined with rubber. A screw with a knob passes through a nut fixed in the clamp body on the right and turns in a swivel on the back of the moving jaw. Two guide rods stop the moving jaw turning.")
    y = 128
    f.rect(22, 74, 18, 120, "f2 s-ink sw1")                       # fixed end of the body
    f.rect(222, 74, 22, 120, "f2 s-ink sw1")                      # nut end of the body
    f.rect(22, 194, 222, 14, "f2 s-ink sw1")                      # base of the body
    f.poly([(40, 90), (62, 90), (86, 108), (86, 112), (68, 128), (86, 144), (86, 148), (62, 166), (40, 166)], "f1 s-ink sw1", True)
    f.circle(103, y, 26, "f3 s-ink sw1")
    f.poly([(166, 90), (144, 90), (120, 108), (120, 112), (138, 128), (120, 144), (120, 148), (144, 166), (166, 166)], "f1 s-ink sw1", True)
    f.line(166, 98, 222, 98, "ln sw2"); f.line(166, 158, 222, 158, "ln sw2")
    f.rect(166, 120, 12, 16, "f3 s-ink sw1")                      # swivel
    f.line(178, y, 286, y, "ln sw4", None, False)
    for x in range(192, 280, 8): f.line(x, 122, x + 4, 134, "ln thin", None, False)
    f.segs.append((178, y, 286, y))
    f.circle(300, y, 14, "f2 s-ink sw1")
    f.arc(300, y, 24, -70, 40, "c2 sw2", "ahs")
    f.text(103, 30, "frame tube, 25 to 45 mm"); f.lead(103, 36, 103, 103)
    f.text(20, 56, "fixed V-jaw", anchor="start"); f.lead(52, 61, 56, 93)
    f.text(190, 56, "moving V-jaw"); f.lead(178, 62, 154, 93)
    f.text(276, 80, "nut fixed", anchor="start"); f.text(276, 93, "in body", anchor="start"); f.lead(272, 90, 244, 104)
    f.text(304, 172, "knob"); f.lead(302, 161, 300, 143)
    f.text(272, 34, "guide rods"); f.lead(248, 39, 201, 96)
    f.text(60, 232, "rubber liner"); f.lead(60, 220, 76, 148)
    f.text(172, 252, "swivel: screw turns, jaw does not"); f.lead(172, 239, 172, 138)
    f.text(172, 278, "M12 screw, at least 20 mm of travel")
    return f

if __name__ == "__main__":
    run()
