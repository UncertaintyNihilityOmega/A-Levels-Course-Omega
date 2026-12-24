# checks/eng.micro.py: recomputes every number in the chapter and runs the programs' logic in Python
from math import isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def sf(x, n=3): return float(f"{x:.{n}g}")

# warm-up
eq("w1", int("10100110", 2), 166); eq("w2", (5.0 - 2.0) / 0.010, 300)
eq("adc codes", 2 ** 10, 1024)
# UART
eq("msg", 30 * 10 / 9600, 0.03125); eq("frac", round(100 * 0.03125, 1), 3.1); eq("fast", round(1000 * 300 / 115200, 1), 2.6)
# EEPROM
one = 100_000 * 10; eq("same", sf(one / 86400), 11.6); eq("slots", 1024 // 2, 512)
eq("spread", 512 * one, 5.12e8); eq("years", sf(512 * one / (365.25 * 86400)), 16.2)

# button LED: flowchart trace (pull-up: pressed reads 0)
def led(pressed): return "on" if pressed else "off"
assert [led(p) for p in (False, True, True, False)] == ["off", "on", "on", "off"]
def arduino_led(read): return "HIGH" if read == "LOW" else "LOW"
assert [arduino_led(v) for v in ("HIGH", "LOW", "HIGH")] == ["LOW", "HIGH", "LOW"]

# a tiny PIC simulator: enough instructions for the chapter's programs, counting cycles
def run(prog, regs, start=0, limit=10_000_000, stop_at=None):
    labels = {l: i for i, (l, *_) in enumerate(prog) if l}
    pc, cyc, stack, log, w = start, 0, [], [], 0
    steps = 0
    while steps < limit:
        steps += 1
        _, op, *a = prog[pc]
        log.append((op, *a, dict(regs))); nxt = pc + 1
        if op == "movlw": w = a[0]; cyc += 1
        elif op == "movwf": regs[a[0]] = w; cyc += 1
        elif op == "bsf": regs[a[0]] = regs.get(a[0], 0) | (1 << a[1]); cyc += 1
        elif op == "bcf": regs[a[0]] = regs.get(a[0], 0) & ~(1 << a[1]); cyc += 1
        elif op in ("btfsc", "btfss"):
            bit = (regs.get(a[0], 0) >> a[1]) & 1
            skip = bit == (0 if op == "btfsc" else 1)
            cyc += 2 if skip else 1; nxt += 1 if skip else 0
        elif op == "decfsz":
            regs[a[0]] = (regs.get(a[0], 0) - 1) % 256
            skip = regs[a[0]] == 0; cyc += 2 if skip else 1; nxt += 1 if skip else 0
        elif op == "goto": nxt = labels[a[0]]; cyc += 2
        elif op == "call": stack.append(pc + 1); nxt = labels[a[0]]; cyc += 2
        elif op == "return":
            cyc += 2
            if not stack: return cyc, log, regs
            nxt = stack.pop()
        pc = nxt
        if stop_at is not None and pc == labels[stop_at] and steps > 1: return cyc, log, regs
    return cyc, log, regs

BUTTON = [(None, "bsf", "STATUS", 5), (None, "movlw", 1), (None, "movwf", "TRISB"), (None, "bcf", "STATUS", 5),
          ("loop", "btfsc", "PORTB", 0), (None, "goto", "off"), (None, "bsf", "PORTB", 1), (None, "goto", "loop"),
          ("off", "bcf", "PORTB", 1), (None, "goto", "loop")]
for rb0, want in ((1, 0), (0, 1)):
    _, log, r = run(BUTTON, {"PORTB": rb0}, start=4, stop_at="loop")
    eq(f"led with RB0={rb0}", (r["PORTB"] >> 1) & 1, want); eq("rb0 untouched", r["PORTB"] & 1, rb0)
ops = [x[0] for x in run(BUTTON, {"PORTB": 1}, start=4, stop_at="loop")[1]]
assert ops == ["btfsc", "goto", "bcf", "goto"], ops
ops = [x[0] for x in run(BUTTON, {"PORTB": 0}, start=4, stop_at="loop")[1]]
assert ops == ["btfsc", "bsf", "goto"], ops

# temperature fan
res = 5 / 1024; eq("res mV", sf(res * 1000), 4.88); eq("30C", sf(0.300 / res), 61.4)
temp = lambda n: n * 5.0 / 1024 / 0.010
eq("51", sf(temp(51)), 24.9); eq("61", sf(temp(61)), 29.8); eq("62", sf(temp(62)), 30.3); assert temp(61) < 30 < temp(62)
eq("res degC", sf(res / 0.010, 2), 0.49)
eq("int division", 600 // 1023 * 5, 0); assert 1000 * 5000 > 32767
# blink loop
assert [i for i in range(3)] == [0, 1, 2]
# PWM
for d, v in ((25, 1.25), (50, 2.5), (75, 3.75)): eq("avg", 5 * d / 100, v)
eq("600/4", 600 // 4, 150); eq("duty", sf(150 / 255 * 100), 58.8); eq("avg", sf(5 * 150 / 255), 2.94); eq("max", 1023 // 4, 255)

# blink without delay
last, on, rows = 0, False, []
for now in (0, 300, 500, 800, 1000):
    d = now - last
    if d >= 500: last, on = now, not on
    rows.append((now, d, d >= 500, on, last))
assert rows == [(0, 0, False, False, 0), (300, 300, False, False, 0), (500, 500, True, True, 500), (800, 300, False, True, 500), (1000, 500, True, False, 1000)], rows
eq("unsigned long max", sf(2 ** 32 / 1e9), 4.29)

# debounce trace
stable, lastRaw, changed, presses, rows = "H", "H", 0, 0, []
for t, raw in ((0, "H"), (10, "L"), (12, "H"), (13, "L"), (32, "L"), (33, "L")):
    if raw != lastRaw: changed, lastRaw = t, raw
    if t - changed >= 20 and raw != stable:
        stable = raw
        if stable == "L": presses += 1
    rows.append((t, raw, changed, stable, presses))
assert rows == [(0, "H", 0, "H", 0), (10, "L", 10, "H", 0), (12, "H", 12, "H", 0), (13, "L", 13, "H", 0), (32, "L", 13, "H", 0), (33, "L", 13, "L", 1)], rows

# polling a 2 ms pulse every 8 ms with a 30 ms loop
def polled(start_ms, seconds=120):
    prev, count, t = False, 0, start_ms
    while t < seconds * 1000:
        low = (t % 8) < 2
        if low and not prev: count += 1
        prev = low; t += 30
    return count / seconds
for phase in (0.5, 1.5, 3.5): assert 7.5 < polled(phase) < 9, polled(phase)
eq("rate", 1000 / 8, 125); eq("isr time", 125 * 5e-3, 0.625); assert 0.625 / 1000 < 0.001

# PIC interrupt program: bsf and bcf in the routine
ISR = [("isr", "bsf", "PORTB", 1), (None, "bcf", "INTCON", 1), (None, "return")]
_, log, r = run(ISR, {"PORTB": 0, "INTCON": 0b10010010})
eq("latched", (r["PORTB"] >> 1) & 1, 1); eq("flag cleared", (r["INTCON"] >> 1) & 1, 0)

# delay loops
def single(N): return [("main", "call", "delay"), (None, "return"), ("delay", "movlw", N), (None, "movwf", "count"),
                        ("d1", "decfsz", "count"), (None, "goto", "d1"), (None, "return")]
def cycles(prog): # cycles of call + subroutine, without main's own return
    return run(prog, {})[0] - 2
for N in (1, 3, 100, 165, 250): eq(f"3N+5 {N}", cycles(single(N)), 3 * N + 5)
_, log, _ = run(single(3), {})
trace = [(x[0], y[-1].get("count")) for x, y in zip(log, log[1:]) if x[0] in ("decfsz", "goto")]
assert trace == [("decfsz", 2), ("goto", 2), ("decfsz", 1), ("goto", 1), ("decfsz", 0)], trace
eq("250", 3 * 250 + 5, 755)
def nested(N, M): return [("main", "call", "delay"), (None, "return"), ("delay", "movlw", M), (None, "movwf", "outer"),
    ("d2", "movlw", N), (None, "movwf", "inner"), ("d1", "decfsz", "inner"), (None, "goto", "d1"), (None, "decfsz", "outer"), (None, "goto", "d2"), (None, "return")]
eq("nested", cycles(nested(249, 200)), 150205); eq("formula", 200 * (3 * 249 + 4) + 5, 150205)
eq("inner", 3 * 249 - 1, 746); eq("sum", 199 * 751 + 750, 150199); eq("approx", 200 * 250 * 3, 150000)
def triple(N, M, P): return [("main", "call", "delay"), (None, "return"), ("delay", "movlw", P), (None, "movwf", "a"),
    ("d3", "movlw", M), (None, "movwf", "b"), ("d2", "movlw", N), (None, "movwf", "c"), ("d1", "decfsz", "c"), (None, "goto", "d1"),
    (None, "decfsz", "b"), (None, "goto", "d2"), (None, "decfsz", "a"), (None, "goto", "d3"), (None, "return")]
eq("triple", cycles(triple(207, 200, 4)), 500021); eq("formula3", 4 * (200 * (3 * 207 + 4) + 4) + 5, 500021)
eq("small triple", cycles(triple(5, 4, 3)), 3 * (4 * (3 * 5 + 4) + 4) + 5)
eq("timer0", 256 * 256 * 1e-6 * 1000, 65.536)

# state machine
def step(state, call=False, opensw=False, beam=False, shut=False, waited=0.0):
    if state == "CLOSED": return "OPENING" if call else state
    if state == "OPENING": return "OPENED" if opensw else state
    if state == "OPENED": return "CLOSING" if waited >= 5 else state
    if beam: return "OPENING"
    return "CLOSED" if shut else state
cases = [("CLOSED", dict(call=True), "OPENING"), ("OPENING", dict(opensw=True), "OPENED"), ("OPENED", dict(waited=4.9), "OPENED"),
         ("OPENED", dict(waited=5.0), "CLOSING"), ("CLOSING", dict(beam=True), "OPENING"), ("CLOSING", dict(beam=True, shut=True), "OPENING"),
         ("CLOSED", dict(beam=True), "CLOSED")]
for s, ev, want in cases: assert step(s, **ev) == want, (s, ev)
# watchdog
eq("worst loop", 120 + 300, 420); eq("margin", sf(1000 / 420, 2), 2.4); eq("0.5 margin", 500 - 420, 80)

# practice
eq("p3", sf(400 * 3.3 / 1024), 1.29); eq("p4", 0.40 * 255, 102); eq("p4v", 0.4 * 5, 2.0); eq("p6", 3 * 100 + 5, 305)
# exam
eq("e2 res", sf(5 / 1024 * 1000), 4.88); eq("e2", sf(1.80 / (5 / 1024), 4), 368.6)
eq("e3a", 255 - 200 // 4, 205); eq("e3b", 255 - 800 // 4, 55)
# PIC guard program
GUARD = [("loop", "btfsc", "PORTB", 1), (None, "goto", "stop"), (None, "btfsc", "PORTB", 2), (None, "goto", "stop"),
         (None, "bsf", "PORTB", 3), (None, "goto", "loop"), ("stop", "bcf", "PORTB", 3), (None, "goto", "loop")]
for rb1 in (0, 1):
    for rb2 in (0, 1):
        r = run(GUARD, {"PORTB": rb1 << 1 | rb2 << 2}, stop_at="loop")[2]
        eq("motor", (r["PORTB"] >> 3) & 1, 1 if rb1 == 0 and rb2 == 0 else 0)
eq("tris", 0b00000110, (1 << 1) | (1 << 2))
eq("e5 N", (500 - 5) / 3, 165); eq("e5 8MHz", 500 * 0.5e-3, 0.25)
# ticket machine
def ticket(paid, coin):
    total = paid + coin
    return (total, False, 0) if total < 2 else (0, True, total - 2)
assert ticket(0, 1) == (1, False, 0) and ticket(0, 2) == (0, True, 0) and ticket(1, 1) == (0, True, 0) and ticket(1, 2) == (0, True, 1)
# stretch: millis rollover
eq("days", sf(2 ** 32 / (1000 * 86400)), 49.7); eq("wrap", (400 - (2 ** 32 - 100)) % 2 ** 32, 500)
assert not (400 >= (2 ** 32 - 100 + 500))
# quiz
eq("quiz tris", 0b00000011, 3)
print("ok")
