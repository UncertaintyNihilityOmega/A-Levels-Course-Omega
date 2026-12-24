# data/eng.mock.eduqas1.figs.py: figures of eng.mock.eduqas1. Run: py data/eng.mock.eduqas1.figs.py [name ...] ["check"]
import sys, os
from math import log10, sqrt, pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eng_circ import Fig, fig, main, n, sub, subt

# ---------------- question 2: zener regulator ----------------
@fig("reg", "The zener regulator of part (b).")
def _():
    f = Fig(330, 166, "Zener regulator circuit. An unregulated supply of 11 to 16 volts feeds a series resistor R. After R the output node has a 7.5 volt zener diode to 0 volts, cathode uppermost, and a load to 0 volts.")
    f.term(34, 34); f.wire((37, 34), (84, 34)); f.res(100, 34); f.wire((116, 34), (286, 34)); f.term(289, 34)
    f.wire((168, 34), (168, 82)); f.diode(168, 88, "u", "zener"); f.wire((168, 94), (168, 140)); f.dot(168, 34); f.dot(168, 140)
    f.wire((242, 34), (242, 72)); f.box(228, 72, 28, 40); f.wire((242, 112), (242, 140)); f.dot(242, 34); f.dot(242, 140)
    f.term(34, 140); f.wire((37, 140), (286, 140)); f.term(289, 140)
    f.text(100, 20, "R"); f.text(8, 20, "11 to 16 V", "tl", "start"); f.text(8, 160, "0 V", "tl", "start")
    f.text(154, 92, "7.5 V", "tl", "end"); f.text(264, 96, "load", "tl", "start")
    f.text(308, 20, sub("V", "OUT"), "tl", "end")
    return f

# ---------------- question 3: transistor switch ----------------
def switch(done):
    lab = ("The completed switch: a 430 ohm resistor between the logic output and the base, and a diode across the solenoid with its cathode joined to the 24 volt rail."
           if done else
           "Incomplete circuit. A solenoid joins the 24 volt rail to the collector of an npn transistor, whose emitter is at 0 volts. There is a gap between the logic output terminal and the base, and nothing is connected across the solenoid.")
    f = Fig(330, 214, lab)
    f.wire((60, 24), (274, 24)); f.text(280, 28, "+24 V", "tl", "start")
    f.wire((192, 24), (192, 52)); f.coil(192, 70); f.wire((192, 88), (192, 110)); f.npn(180, 130)
    f.wire((192, 150), (192, 190)); f.wire((60, 190), (274, 190)); f.text(280, 194, "0 V", "tl", "start")
    f.text(206, 74, "solenoid", "tl", "start")
    f.term(52, 130); f.text(48, 114, "logic output", "tl", "middle")
    if done:
        f.wire((55, 130), (94, 130)); f.res(110, 130); f.wire((126, 130), (164, 130)); f.text(110, 152, "430 Ω")
        f.wire((192, 38), (142, 38), (142, 64)); f.diode(142, 70, "u"); f.wire((142, 76), (142, 102), (192, 102)); f.dot(192, 38); f.dot(192, 102)
    else:
        f.wire((55, 130), (78, 130)); f.term(81, 130); f.wire((142, 130), (164, 130)); f.term(139, 130)
    return f

@fig("switch_q", "The circuit for part (c). Two components are missing.")
def _(): return switch(False)

@fig("switch_a", "Model answer to part (c): the base resistor in the gap, and the flyback diode across the solenoid, cathode to +24 V.")
def _(): return switch(True)

# ---------------- question 4: Karnaugh map and NAND circuit ----------------
ORDER = ["00", "01", "11", "10"]
def F(o, t, h, d): return int((o and (t or h)) or (not o and not d and t and h))
def kmap(done):
    cells = {(r, c): F(int(ORDER[r][0]), int(ORDER[r][1]), int(ORDER[c][0]), int(ORDER[c][1])) for r in range(4) for c in range(4)}
    ones = [(r, c) for (r, c), v in cells.items() if v]
    loops = [{(2, c) for c in range(4)}, {(r, c) for r in (2, 3) for c in (2, 3)}, {(1, 3), (2, 3)}]
    assert set().union(*loops) == set(ones) and len(ones) == 7
    lab = ("Completed Karnaugh map. Row 01 has a 1 in column 10. Row 11 is all ones. Row 10 has ones in columns 11 and 10. Three loops: the whole of row 11; a square of four in rows 11 and 10, columns 11 and 10; a pair in column 10, rows 01 and 11."
           if done else
           "Blank Karnaugh map of sixteen cells. Rows are labelled O T in the order 00, 01, 11, 10 and columns H D in the order 00, 01, 11, 10.")
    f = Fig(300, 252, lab)
    X = lambda c: 70 + 50 * c; Y = lambda r: 56 + 44 * r
    for k in range(5):
        f.line(X(k), Y(0), X(k), Y(4), "ln thin", check=False); f.line(X(0), Y(k), X(4), Y(k), "ln thin", check=False)
    for k in range(4):
        f.text(X(k) + 25, 46, ORDER[k]); f.text(58, Y(k) + 27, ORDER[k], "tl", "end")
    f.text(170, 24, "HD"); f.text(20, 148, "OT")
    if done:
        for (r, c), v in cells.items(): f.text(X(c) + 25, Y(r) + 27, str(v))
        f.raw(f'<rect class="c1 sw3" x="{X(0) + 5}" y="{Y(2) + 9}" width="190" height="26" rx="12"/>')
        f.raw(f'<rect class="c2 sw3 dash" x="{X(2) + 9}" y="{Y(2) + 4}" width="82" height="80" rx="14"/>')
        f.raw(f'<rect class="c3 sw3" x="{X(3) + 14}" y="{Y(1) + 6}" width="22" height="76" rx="10"/>')
    return f

@fig("kmap_q", "Karnaugh map to complete.")
def _(): return kmap(False)

@fig("kmap_a", "Model answer: the loop along row 11 is O·T, the square of four is O·H, and the upright pair in column 10 is T·H·(not D).")
def _(): return kmap(True)

def nand(f, x, y, h=28):
    r = h / 2
    f.raw(f'<path class="f2 s-ink sw1" d="M{n(x)} {n(y - r)}h{n(r)}a{n(r)} {n(r)} 0 0 1 0 {n(h)}h{n(-r)}Z"/>')
    f.raw(f'<circle class="fp s-ink sw1" cx="{n(x + h + 3.5)}" cy="{n(y)}" r="3.5"/>')
    f.segs += [(x, y - r, x + r, y - r), (x, y + r, x + r, y + r), (x, y - r, x, y + r), (x + r, y - r, x + h, y), (x + h, y, x + r, y + r)]
    return x + h + 7

# the gates of the model circuit, tested against the truth table
def nd(*a): return int(not all(a))
for o in (0, 1):
    for t in (0, 1):
        for h in (0, 1):
            for d in (0, 1):
                assert nd(nd(o, t), nd(o, h), nd(t, h, nd(d, d))) == F(o, t, h, d)

@fig("nand_a", "Model answer to part (c). The small gate with its inputs joined inverts D.")
def _():
    f = Fig(340, 236, "NAND gate circuit with inputs O, T, H and D. O and T feed a two-input NAND. O and H feed a second two-input NAND. D passes through a NAND wired as an inverter and, with T and H, feeds a three-input NAND. The three NAND outputs feed a final three-input NAND whose output is F.")
    for x, name in ((22, "O"), (44, "T"), (66, "H"), (88, "D")):
        f.term(x, 26); f.text(x, 16, name)
    f.wire((22, 29), (22, 118), (170, 118)); f.wire((22, 63), (170, 63)); f.dot(22, 63)
    f.wire((44, 29), (44, 181), (170, 181)); f.wire((44, 77), (170, 77)); f.dot(44, 77)
    f.wire((66, 29), (66, 195), (170, 195)); f.wire((66, 132), (170, 132)); f.dot(66, 132)
    f.wire((88, 29), (88, 209), (98, 209)); f.wire((105, 203), (98, 203), (98, 215), (105, 215)); f.dot(98, 209)
    e = nand(f, 105, 209, 24); f.wire((e, 209), (170, 209))
    a = nand(f, 170, 70); b = nand(f, 170, 125); c = nand(f, 170, 195, 42)
    nand(f, 262, 132, 42)
    f.wire((a, 70), (246, 70), (246, 118), (262, 118)); f.wire((b, 125), (234, 125), (234, 132), (262, 132)); f.wire((c, 195), (246, 195), (246, 146), (262, 146))
    f.wire((311, 132), (320, 132)); f.term(323, 132); f.text(323, 120, "F")
    return f

# ---------------- question 5: transfer characteristic ----------------
def transfer(done):
    lab = ("Transfer characteristic: V out stays at minus 9 volts for inputs below minus 0.43 volts, rises in a straight line through the origin, and stays at plus 9 volts for inputs above plus 0.43 volts."
           if done else
           "Blank axes for a transfer characteristic. V in runs from minus 1.0 to plus 1.0 volts in steps of 0.2 volts, and V out from minus 12 to plus 12 volts in steps of 3 volts.")
    f = Fig(340, 268, lab)
    X = lambda v: 184 + 140 * v; Y = lambda v: 128 - 8.5 * v
    f.raw('<path class="gr" d="' + "".join(f"M{n(X(k / 5))} {n(Y(12))}V{n(Y(-12))}" for k in range(-5, 6))
          + "".join(f"M{n(X(-1))} {n(Y(v))}H{n(X(1))}" for v in range(-12, 13, 3)) + '"/>')
    for v in range(-12, 13, 3):
        f.text(X(-1) - 6, Y(v) + 4, str(v).replace("-", "−"), "ts", "end")
    f.line(X(-1), Y(0), X(1) + 6, Y(0), "ax", check=False); f.line(X(0), Y(-12), X(0), Y(12) - 4, "ax", check=False)
    for v, s in ((-1, "−1.0"), (-0.6, "−0.6"), (-0.2, "−0.2"), (0.2, "0.2"), (0.6, "0.6"), (1, "1.0")):
        f.text(X(v), Y(-12) + 18, s, "ts")
    f.text(X(0), Y(-12) + 34, subt("V", "IN", " / V"))
    f.text(4, 14, subt("V", "OUT", " / V"), "tl", "start")
    if done:
        c = 9 / 21
        f.poly([(X(-1), Y(-9)), (X(-c), Y(-9)), (X(c), Y(9)), (X(1), Y(9))], "c1 sw3", check=False)
    return f

@fig("transfer_q", "Axes for part (c).")
def _(): return transfer(False)

@fig("transfer_a", "Model answer to part (c): slope 21 through the origin, flat at ±9 V, with the corners at ±0.43 V.")
def _(): return transfer(True)

# ---------------- question 6: comparator timing diagram ----------------
VS = [(0, 5.0), (1, 6.0), (2, 7.0), (2.5, 7.6), (3, 6.8), (3.5, 7.7), (5, 8.4), (6, 8.0), (7.5, 6.4), (9, 5.6), (10, 5.5)]
VREF = 7.2
def crossings():
    out = []
    for (t0, v0), (t1, v1) in zip(VS, VS[1:]):
        if (v0 - VREF) * (v1 - VREF) < 0: out.append((t0 + (t1 - t0) * (VREF - v0) / (v1 - v0), int(v1 > VREF)))
    return out
assert [h for _, h in crossings()] == [1, 0, 1, 0]

def timing(done):
    lab = ("Timing diagram. V S rises past the 7.2 volt reference, dips below it briefly, rises above it again and later falls below it. V out is at 12 volts for a short pulse at the first crossing, at 0 volts during the dip, at 12 volts again for a long pulse, and at 0 volts after V S falls below the reference."
           if done else
           "Timing diagram to complete. The upper trace, V S, starts at 5 volts, rises above the dashed 7.2 volt reference line, dips briefly below it, rises above it again to a peak of 8.4 volts and then falls to 5.5 volts. The lower axes for V out, marked 0 and 12 volts, are blank.")
    f = Fig(340, 240, lab)
    X = lambda t: 44 + 28 * t; Y = lambda v: 112 - 19 * (v - 4.5); Z = lambda v: 204 - 4 * v
    f.line(X(0), 112, X(10), 112, "ax", check=False); f.line(X(0), 112, X(0), 22, "ax", check=False)
    f.line(X(0), Z(0), X(10), Z(0), "ax", check=False); f.line(X(0), Z(0), X(0), Z(12) - 8, "ax", check=False)
    f.line(X(0), Y(VREF), X(10), Y(VREF), "ln-m thin dash")
    f.line(X(0), Z(12), X(10), Z(12), "ln-m thin dash", check=False)
    f.poly([(X(t), Y(v)) for t, v in VS], "c1 sw2")
    for v in (5, 8): f.text(X(0) - 6, Y(v) + 4, str(v), "ts", "end")
    f.text(X(10), Y(VREF) - 6, "7.2 V", "tl", "end")
    f.text(4, 14, subt("V", "S", " / V"), "tl", "start")
    f.text(X(0) - 6, Z(0) + 4, "0", "ts", "end"); f.text(X(0) - 6, Z(12) + 4, "12", "ts", "end")
    f.text(4, 138, subt("V", "OUT", " / V"), "tl", "start")
    f.text(184, 232, "time")
    f.line(204, 228, 250, 228, "ln thin", "ahs")
    if done:
        pts = [(X(0), Z(0))]; level = 0
        for t, h in crossings():
            pts += [(X(t), Z(12 * level)), (X(t), Z(12 * h))]; level = h
            f.line(X(t), Y(VREF), X(t), Z(0), "ln-m thin dash", check=False)
        pts.append((X(10), Z(12 * level)))
        f.poly(pts, "c2 sw2", check=False)
    return f

@fig("timing_q", "The input to the comparator, and empty axes for part (d).")
def _(): return timing(False)

@fig("timing_a", "Model answer to part (d): the output changes at each of the four crossings.")
def _(): return timing(True)

# ---------------- question 8: frequency response ----------------
FB = 1 / (2 * pi * 2700 * 33e-9)
def bode(done):
    lab = ("Frequency response. The gain is close to 0 decibels below the break frequency of 1.8 kilohertz, is 3 decibels down there, and then falls by 20 decibels for each tenfold rise in frequency."
           if done else
           "Blank axes for a frequency response. Frequency on a logarithmic scale from 100 hertz to 100 kilohertz, and gain from plus 10 to minus 40 decibels.")
    f = Fig(340, 246, lab)
    X = lambda fr: 46 + 92 * (log10(fr) - 2); Y = lambda g: 66 - 3.4 * g
    fs = [d * m for d in (100, 1000, 10000) for m in (1, 2, 3, 5)] + [100000]
    f.raw('<path class="gr" d="' + "".join(f"M{n(X(v))} {n(Y(10))}V{n(Y(-40))}" for v in fs)
          + "".join(f"M{n(X(100))} {n(Y(g))}H{n(X(1e5))}" for g in (10, -10, -20, -30, -40)) + '"/>')
    for g in (10, 0, -10, -20, -30, -40):
        if g == 0: f.line(X(100), Y(g), X(1e5), Y(g), "ax", check=False)
        f.text(X(100) - 6, Y(g) + 4, str(g).replace("-", "−"), "ts", "end")
    for fr, s in ((100, "100 Hz"), (1000, "1 kHz"), (10000, "10 kHz"), (1e5, "100 kHz")):
        f.text(X(fr) - (6 if fr == 1e5 else 0), Y(-40) + 18, s, "ts")
    f.text(184, 238, "frequency (log scale)")
    f.text(4, 14, "gain / dB", "tl", "start")
    if done:
        f.poly([(X(100), Y(0)), (X(FB), Y(0)), (X(1e5), Y(-20 * log10(1e5 / FB)))], "ln-m thin dash", check=False)
        pts = [(X(10 ** (2 + 3 * i / 24)), Y(-10 * log10(1 + (10 ** (2 + 3 * i / 24) / FB) ** 2))) for i in range(25)]
        f.poly(pts, "c1 sw3", check=False)
        f.raw(f'<circle class="fi" cx="{n(X(FB))}" cy="{n(Y(-3.01))}" r="3.5"/>')
        f.line(X(FB), Y(-3.01) + 6, X(FB), Y(-40), "ln-m thin dash", check=False)
        f.text(X(FB) - 8, Y(-17), "1.8 kHz", "tl halo", "end")
        f.text(X(FB) - 8, Y(-6) + 4, "−3 dB", "tl halo", "end")
    return f

@fig("bode_q", "Axes for part (e).")
def _(): return bode(False)

@fig("bode_a", "Model answer to part (e): flat at 0 dB, 3 dB down at 1.8 kHz, then 20 dB down per decade. The dashed lines are the two straight-line guides.")
def _(): return bode(True)

# ---------------- question 10: spectrum of the AM wave ----------------
@fig("spectrum_a", "Model answer to part (b): a carrier with one side frequency 4 kHz each side of it.")
def _():
    f = Fig(330, 188, "Spectrum of the amplitude modulated signal: a line of amplitude 5.0 volts at 900 kilohertz, with lines of amplitude 1.5 volts at 896 and 904 kilohertz.")
    X = lambda fr: 166 + 26 * (fr - 900); Y = lambda v: 150 - 22 * v
    f.line(30, 150, 312, 150, "ax", check=False); f.line(30, 150, 30, 24, "ax", check=False)
    for fr, v, lab in ((896, 1.5, "1.5 V"), (900, 5.0, "5.0 V"), (904, 1.5, "1.5 V")):
        f.line(X(fr), 150, X(fr), Y(v), "c1 sw4")
        f.text(X(fr), Y(v) - 8, lab)
        f.text(X(fr), 166, str(fr), "ts")
    f.text(4, 14, "amplitude", "tl", "start")
    f.text(170, 184, "frequency / kHz")
    return f

if __name__ == "__main__":
    main()
