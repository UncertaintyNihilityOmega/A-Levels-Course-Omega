# data/eng.micro.figs.py: figures of eng.micro. Run: py data/eng.micro.figs.py [name] (check = label clashes only)
from eng_circ import Fig, n, fig, main

def block(f, x, y, w, h, *lines, c="f2 s-ink sw1"):
    f.box(x, y, w, h, c)
    for i, t in enumerate(lines):
        f.text(x + w / 2, y + h / 2 + 4 + 15 * (i - (len(lines) - 1) / 2), t)

@fig("block", "Inside a microcontroller. The processor reaches every other part over a shared set of wires, the bus.")
def _():
    f = Fig(330, 250, "Block diagram of a microcontroller. The CPU at the top is joined by a bus to flash program memory, SRAM, EEPROM and the clock on the left, and to input and output ports, timers, the analogue to digital converter and the serial links on the right. A reset block feeds the CPU.")
    block(f, 110, 10, 110, 34, "CPU", c="f1 s-ink sw1")
    block(f, 250, 10, 66, 34, "reset")
    f.line(250, 27, 224, 27, "ln", "ahs")
    f.line(165, 44, 165, 229, "ln thick")
    f.text(173, 62, "bus", anchor="start")
    for i, (a, b) in enumerate((("flash: program", "I/O ports"), ("SRAM: variables", "timers"), ("EEPROM: settings", "ADC"), ("clock", "serial links"))):
        y = 74 + 46 * i
        block(f, 10, y, 128, 32, a); block(f, 192, y, 124, 32, b)
        f.line(138, y + 16, 165, y + 16); f.line(165, y + 16, 192, y + 16)
    return f

def diamond(f, cx, cy, w, h, t):
    f.poly([(cx - w, cy), (cx, cy - h), (cx + w, cy), (cx, cy + h)], "f1 s-ink sw1", True)
    f.text(cx, cy + 4, t)
def term(f, cx, cy, t, w=42):
    f.raw(f'<rect class="f2 s-ink sw1" x="{n(cx - w)}" y="{n(cy - 13)}" width="{n(2 * w)}" height="26" rx="13"/>')
    f.segs += [(cx - w, cy - 13, cx + w, cy - 13), (cx - w, cy + 13, cx + w, cy + 13)]
    f.text(cx, cy + 4, t)
def io(f, cx, cy, t, w=55):
    f.poly([(cx - w + 9, cy - 13), (cx + w + 9, cy - 13), (cx + w - 9, cy + 13), (cx - w - 9, cy + 13)], "f2 s-ink sw1", True)
    f.text(cx, cy + 4, t)
def proc(f, cx, cy, t, w=45): block(f, cx - w, cy - 13, 2 * w, 26, t)
def down(f, x, y1, y2): f.line(x, y1, x, y2, "ln", "ahs")

@fig("symbols", "The four symbols you need: rounded ends for start and stop, a slanted box for input and output, a rectangle for a process, a diamond for a decision.")
def _():
    f = Fig(330, 110, "Four flowchart symbols with their names: a rounded box for start or stop, a parallelogram for input or output, a rectangle for a process and a diamond for a decision.")
    term(f, 82, 22, "Start", 40); f.text(82, 50, "start or stop", "ts")
    io(f, 246, 22, "Read pin", 44); f.text(246, 50, "input or output", "ts")
    proc(f, 82, 76, "count + 1", 42); f.text(82, 104, "process", "ts")
    diamond(f, 246, 76, 46, 17, "≥ 5?"); f.text(246, 105, "decision", "ts")
    return f

@fig("flow", "The flowchart for “LED on while the button is pressed”. The loop returns to reading the button, so a change is noticed on the next pass.")
def _():
    f = Fig(300, 318, "Flowchart. Start, set up the pins, read the button, then the decision: pressed? Yes leads down to LED on. No leads right to LED off. Both paths return to read the button.")
    x = 120
    term(f, x, 18, "Start"); down(f, x, 31, 48)
    proc(f, x, 61, "Set up pins", 52); down(f, x, 74, 106)
    io(f, x, 119, "Read button"); down(f, x, 132, 158)
    diamond(f, x, 184, 58, 26, "Pressed?"); down(f, x, 210, 252)
    f.text(x + 9, 232, "Yes", anchor="start")
    io(f, x, 265, "LED on", 40)
    f.line(178, 184, 236, 184); f.line(236, 184, 236, 252, "ln", "ahs"); f.text(207, 176, "No")
    io(f, 236, 265, "LED off", 40)
    f.line(x, 278, x, 302); f.line(236, 278, 236, 302); f.line(236, 302, 26, 302); f.line(26, 302, 26, 90); f.line(26, 90, x - 3, 90, "ln", "ahs")
    return f

@fig("pwm", "Three duty cycles from the same 5 V pin. The pin is only ever at 0 V or 5 V; the fraction of each period spent high sets the average.")
def _():
    f = Fig(340, 268, "Three square waves of the same period T between 0 and 5 volts, each shown for two periods. Duty cycle 25 percent, average 1.25 volts. Duty cycle 50 percent, average 2.5 volts. Duty cycle 75 percent, average 3.75 volts.")
    x0, T = 46, 130
    for i, (d, v) in enumerate(((25, "1.25"), (50, "2.5"), (75, "3.75"))):
        top = 34 + 80 * i; bot = top + 36
        pts = [(x0, bot)]
        for k in range(2):
            a = x0 + k * T; b = a + T * d / 100
            pts += [(a, top), (b, top), (b, bot), (a + T, bot)]
        f.text(x0, top - 12, f"duty {d}%, average {v} V", anchor="start")
        f.line(x0, bot + 0.1, x0 + 2 * T + 8, bot + 0.1, "ax")
        ya = bot - 36 * d / 100
        f.line(x0, ya, x0 + 2 * T, ya, "ln-m thin dash", None, False)
        f.poly(pts, "c1 sw2")
        f.text(x0 - 10, top + 5, "5 V", "ts", "end"); f.text(x0 - 10, bot + 4, "0", "ts", "end")
    f.line(x0, 258, x0 + T, 258, "ln-m thin"); f.line(x0, 253, x0, 263, "ln-m thin"); f.line(x0 + T, 253, x0 + T, 263, "ln-m thin")
    f.text(x0 + T + 10, 262, "one period, T", "ts", "start")
    return f

def state(f, cx, cy, t):
    f.raw(f'<rect class="f1 s-ink sw1" x="{n(cx - 45)}" y="{n(cy - 17)}" width="90" height="34" rx="10"/>')
    f.segs += [(cx - 45, cy - 17, cx + 45, cy - 17), (cx - 45, cy + 17, cx + 45, cy + 17), (cx - 45, cy - 17, cx - 45, cy + 17), (cx + 45, cy - 17, cx + 45, cy + 17)]
    f.text(cx, cy + 4, t)

@fig("state", "State diagram for an automatic lift door. Each arrow is a transition, labelled with the event that causes it. The program starts in CLOSING, which is safe whatever position the door is in.")
def _():
    f = Fig(340, 250, "State diagram with four states. CLOSED goes to OPENING on a call. OPENING goes to OPENED when the open switch is hit. OPENED goes to CLOSING after 5 seconds. CLOSING goes to CLOSED when the shut switch is hit, and back to OPENING if the doorway beam is broken. A start arrow enters CLOSING.")
    state(f, 62, 50, "CLOSED"); state(f, 278, 50, "OPENING"); state(f, 278, 190, "OPENED"); state(f, 62, 190, "CLOSING")
    f.line(109, 50, 229, 50, "ln", "ahs"); f.text(169, 40, "call")
    f.line(278, 69, 278, 169, "ln", "ahs"); f.text(270, 116, "open", anchor="end"); f.text(270, 132, "switch", anchor="end")
    f.line(231, 190, 111, 190, "ln", "ahs"); f.text(171, 208, "after 5 s")
    f.line(62, 171, 62, 71, "ln", "ahs"); f.text(54, 116, "shut", anchor="end"); f.text(54, 132, "switch", anchor="end")
    f.line(92, 171, 244, 70, "ln", "ahs"); f.text(128, 108, "beam broken")
    f.raw('<circle class="fi" cx="62" cy="236" r="4"/>'); f.line(62, 236, 62, 210, "ln", "ahs"); f.text(74, 240, "start", anchor="start")
    return f

main()
