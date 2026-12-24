# data/eng.mock.h404b.figs.py: figures of eng.mock.h404b. Run: py data/eng.mock.h404b.figs.py [name|check]
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from eng_figbase import *

# temperature logger trace of one outreach day: (hour, degrees C). The check file reads this list.
LOG = [(7, 6), (7.5, -2), (8.5, -1), (9.5, 3), (10.5, 4), (11, 4), (12, 8), (13, 9.5), (14, 10), (15, 7), (16, 6), (17, 6)]

@fig("map", "Figure 1: the outreach villages (invented data). Distances are by road; the figures in brackets are in a straight line. Not to scale.")
def _():
    f = Fig(340, 280, "Sketch map. The health centre is in the middle. Village A is 9 km away by road and 7 km in a straight line, village B 14 km and 11 km, village C 22 km and 16 km across a river ford, village D 6 km by road then 2 km on foot and 7 km in a straight line, village E 31 km and 24 km over hills.")
    hx, hy = 165, 140
    def village(x, y, name, dist, tx, ty, anchor="middle", cls="ln"):
        f.circle(x, y, 7, "f2 s-ink sw1"); f.text(tx, ty, name, anchor=anchor); f.text(tx, ty + 14, dist, anchor=anchor)
    f.poly([(14, 62), (74, 80), (104, 56), (150, 40), (170, 14)], "c1 sw2", False)        # river
    f.text(30, 98, "river", anchor="middle")
    f.line(hx - 9, hy - 5, 70, 108, "ln"); village(63, 105, "A", "9 km (7)", 48, 134)
    f.line(hx - 3, hy - 9, 118, 80, "ln"); f.line(118, 80, 92, 36, "ln"); village(88, 29, "C", "22 km (16)", 46, 25)
    f.text(124, 68, "ford", anchor="start"); f.lead(121, 63, 108, 58)
    f.line(hx + 10, hy - 3, 270, 92, "ln"); village(277, 89, "B", "14 km (11)", 292, 58)
    f.line(hx + 7, hy + 7, 225, 196, "ln"); f.line(225, 196, 252, 218, "ln dash"); village(257, 223, "D", "6 km + 2 on foot (7)", 250, 248)
    f.line(hx - 7, hy + 7, 112, 188, "ln"); f.line(112, 188, 66, 214, "ln"); village(59, 217, "E", "31 km (24)", 60, 244)
    f.rect(hx - 10, hy - 10, 20, 20, "f3 s-ink sw1"); f.text(214, 159, "Health Centre", anchor="start"); f.lead(211, 154, 178, 146)
    return f

@fig("carrier", "Figure 2: Product A, the hand vaccine carrier, cut down the middle (invented design).")
def _():
    f = Fig(340, 262, "Cross-section of a vaccine carrier. A plastic outer shell and an inner liner hold 30 millimetres of polyurethane foam between them. Inside, an ice pack stands against each side wall, vaccine vials stand in the middle, and a foam pad lies over them under the insulated lid.")
    f.rect(60, 30, 180, 36, "f2 s-ink sw1", 4)                       # lid
    f.rect(60, 70, 180, 170, "f2 s-ink sw1", 4)                      # body
    f.rect(84, 70, 132, 146, "fp s-ink sw1")                          # inner space
    f.rect(88, 92, 24, 120, "f1 s-ink sw1", 3); f.rect(188, 92, 24, 120, "f1 s-ink sw1", 3)
    f.rect(114, 92, 72, 16, "f3 s-ink sw1", 3)                        # foam pad
    for x in (122, 143, 164):
        f.rect(x, 172, 14, 40, "fa s-ink sw1", 3); f.rect(x + 3, 164, 8, 8, "fi")
    f.line(60, 252, 240, 252, "ln-m thin"); f.line(60, 246, 60, 258, "ln-m thin"); f.line(240, 246, 240, 258, "ln-m thin")
    f.text(278, 256, "300 mm")
    f.text(150, 18, "insulated lid")
    f.text(248, 112, "ice pack", anchor="start"); f.lead(245, 109, 208, 128)
    f.text(248, 144, "30 mm foam,", anchor="start"); f.text(248, 158, "k = 0.025", anchor="start"); f.lead(245, 146, 228, 150)
    f.text(248, 196, "vials", anchor="start"); f.lead(245, 193, 176, 190)
    f.text(48, 62, "foam", anchor="end"); f.text(48, 76, "pad", anchor="end"); f.lead(51, 70, 118, 98)
    f.text(52, 180, "HDPE", anchor="end"); f.text(52, 194, "shell", anchor="end"); f.lead(52, 186, 61, 190)
    return f

@fig("log", "Figure 3: temperature logger in the vaccine space of one carrier on one outreach day (invented data). The dashed lines mark 2 °C and 8 °C.")
def _():
    f = Fig(340, 246, "Graph of temperature against time of day from 07:00 to 17:00. The temperature starts at 6 degrees, falls to minus 2 at half past seven, stays below zero until about nine, rises to 4 by half past ten, climbs to 10 by two o'clock during the vaccination session, and falls back to 6 by four o'clock.")
    X = lambda h: 44 + (h - 7) * 28; Y = lambda T: 170 - 11 * T
    for h in range(7, 18, 2): f.line(X(h), Y(-4), X(h), Y(12), "gr", None, False); f.text(X(h), 232, f"{h:02d}:00", "ts")
    for T in (-4, 0, 4, 8, 12): f.text(36, Y(T) + 4, str(T).replace("-", "−"), "ts", "end")
    f.line(44, Y(-4), 330, Y(-4), "ax", None, False); f.line(44, Y(-4), 44, Y(12) - 4, "ax", None, False)
    f.line(44, Y(0), 328, Y(0), "ln-m thin", None, False)
    f.line(44, Y(2), 328, Y(2), "ln dash"); f.line(44, Y(8), 328, Y(8), "ln dash")
    f.poly([(X(h), Y(T)) for h, T in LOG], "c1 sw2")
    f.text(8, 14, "temperature / °C", anchor="start")
    f.text(X(12), Y(12) - 2, "session 11:00 to 14:00")
    f.line(X(11), Y(11), X(14), Y(11), "ln thin"); f.line(X(11), Y(11) - 4, X(11), Y(11) + 4, "ln thin"); f.line(X(14), Y(11) - 4, X(14), Y(11) + 4, "ln thin")
    return f

@fig("mount", "A model sketch for Question 3: a quick-release sprung tray on the rear rack, seen from the side.")
def _():
    f = Fig(340, 322, "Annotated sketch. A base plate is held to the two tubes of a motorcycle rear rack by U-bolts. Four rubber mounts stand on the base plate and carry a tray with a raised lip. The vaccine carrier sits in the tray. A strap passes over the lid and is pulled tight by an over-centre latch with a safety clip. A reflective cover stands over the carrier with a gap for air.")
    f.circle(108, 276, 7, "fm2 s-ink sw1"); f.circle(232, 276, 7, "fm2 s-ink sw1")            # rack tubes
    f.rect(84, 260, 172, 8, "f2 s-ink sw1")                                                     # base plate
    for x in (108, 232): f.poly([(x - 10, 260), (x - 10, 278), (x - 6, 286), (x + 6, 286), (x + 10, 278), (x + 10, 260)], "ln sw2")
    for x in (130, 196): f.rect(x, 240, 16, 20, "fi")                                           # isolators (two seen)
    f.poly([(96, 206), (106, 206), (106, 230), (234, 230), (234, 206), (244, 206), (244, 240), (96, 240)], "f3 s-ink sw1", True)
    f.rect(108, 122, 124, 108, "f1 s-ink sw1", 6); f.line(108, 148, 232, 148, "ln")          # carrier and lid line
    f.poly([(100, 214), (100, 114), (240, 114), (240, 172)], "c1 sw3")                         # strap
    f.rect(234, 174, 12, 30, "f2 s-ink sw1", 3); f.line(240, 172, 254, 196, "ln sw3"); f.circle(240, 172, 3, "fi")
    f.poly([(80, 196), (80, 94), (260, 94), (260, 148)], "ln dash")
    f.text(170, 40, "reflective cover, 20 mm air gap"); f.lead(170, 46, 170, 93)
    f.text(62, 78, "strap over lid"); f.lead(62, 84, 99, 130)
    f.text(170, 190, "carrier", inside=True)
    f.text(264, 172, "over-centre", anchor="start"); f.text(264, 186, "latch and", anchor="start"); f.text(264, 200, "safety clip", anchor="start"); f.lead(261, 182, 256, 184)
    f.text(72, 214, "tray with", anchor="end"); f.text(72, 228, "40 mm lip", anchor="end"); f.lead(75, 218, 95, 218)
    f.text(68, 252, "4 rubber", anchor="end"); f.text(68, 266, "mounts", anchor="end"); f.lead(70, 252, 128, 250)
    f.text(270, 262, "base plate", anchor="start"); f.lead(267, 260, 258, 263)
    f.text(170, 309, "U-bolts round the rack tubes"); f.lead(150, 297, 117, 285)
    return f

@fig("alarm", "A model sketch for Question 4: a temperature alarm that clips on the side of the carrier.")
def _():
    f = Fig(340, 322, "Annotated sketch in section. The carrier has an insulated lid and body. A sensor in a small capsule hangs among the vials, away from the ice packs. A thin flat cable runs from it up the inside wall and out under the lid seal to a sealed box clipped outside the carrier. The box holds a microcontroller, two AA cells, a light marked warm, a light marked cold, a buzzer and a button.")
    f.rect(16, 40, 184, 36, "f2 s-ink sw1", 4); f.rect(16, 80, 184, 180, "f2 s-ink sw1", 4); f.rect(40, 80, 136, 156, "fp s-ink sw1")
    f.rect(44, 100, 22, 130, "f1 s-ink sw1", 3); f.rect(148, 100, 22, 130, "f1 s-ink sw1", 3)
    for x in (80, 100, 120): f.rect(x, 190, 14, 42, "fa s-ink sw1", 3)
    f.rect(100, 158, 16, 18, "f3 s-ink sw1", 5)                                                    # sensor capsule
    f.poly([(116, 167), (136, 167), (136, 78), (214, 78), (214, 106), (232, 106)], "c1 sw2")
    f.rect(232, 92, 92, 150, "f3 s-ink sw1", 8)
    f.circle(252, 118, 8, "f1 s-ink sw1"); f.circle(252, 148, 8, "f1 s-ink sw1")
    f.circle(252, 182, 11, "f2 s-ink sw1"); f.rect(244, 208, 16, 16, "fi", 3)
    f.text(266, 122, "WARM", anchor="start", inside=True); f.text(266, 152, "COLD", anchor="start", inside=True)
    f.text(268, 186, "buzzer", anchor="start", inside=True); f.text(266, 220, "button", anchor="start", inside=True)
    f.text(108, 28, "lid")
    f.text(170, 24, "flat cable under lid seal", anchor="start"); f.lead(216, 31, 208, 76)
    f.text(278, 264, "sealed box:"); f.text(278, 278, "microcontroller,"); f.text(278, 292, "2 AA cells")
    f.text(108, 278, "sensor capsule among vials,"); f.text(108, 292, "not touching ice packs"); f.raw('<path class="ln-m thin" d="M97 264L97 168L100 168"/>')
    return f

if __name__ == "__main__":
    run()
