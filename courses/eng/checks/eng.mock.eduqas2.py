# checks/eng.mock.eduqas2.py: recomputes every number in the mock, runs the two assembler programs
# on a small PIC simulator, and checks the marks and figures
import os, re, sys, io, runpy, contextlib
from math import pi, sqrt, log, log10, sin, tan, atan, degrees, radians, isclose
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "data"))
from eng_mockcheck import chapter, check_marks
TEXT = chapter("eng.mock.eduqas2")
def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"
def has(*ss):
    for s in ss: assert s in TEXT, f"chapter does not say: {s}"
E24 = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91]
ALL = [v * 10 ** k / 10 for v in E24 for k in range(0, 8)]
def below(x): return max(v for v in ALL if v <= x * (1 + 1e-9))
def above(x): return min(v for v in ALL if v >= x * (1 - 1e-9))

# ---- marks ----
qs = check_marks(TEXT, [9, 13, 12, 14, 15, 11, 15, 15, 14, 13, 9], 140)
assert TEXT.count("(quality of extended response)") == 1
has("Question 8(c) assesses", "**all eleven** questions", "**140 marks** in **2 hours 45 minutes**")
before6 = 9 + 13 + 12 + 14 + 15
assert 65 * 60 >= before6 * 60 and before6 * 70 / 60 <= 74

# ---- Q1 RC and Schmitt ----
tau = 82e3 * 150e-6; eq("1a", tau, 12.3)
eq("1b ratio", 1 - 3.2 / 5.0, 0.36); eq("1b", -tau * log(0.36), 12.6, 0.05)
eq("1c", 5 * tau, 62, 0.6)
eq("1d kHz", 1 / (39e3 * 22e-9) / 1000, 1.2, 0.05)

# ---- Q2 555 ----
rmin = 90 / (1.1 * 220e-6); eq("2a min k", rmin / 1000, 372, 0.5); r = above(rmin); eq("2a E24", r, 390e3)
T = 1.1 * r * 220e-6; eq("2a T", T, 94.4, 0.05); eq("2b", 0.8 * T, 75.5, 0.05); assert 0.8 * T < 90
assert 0.8 * 1.1 * 470e3 * 220e-6 >= 90   # "470 k gives at least 91 s"
eq("2b 470", 0.8 * 1.1 * 470e3 * 220e-6, 91, 0.5)
eq("2c sum", 1.44 / (800 * 100e-9) / 1000, 18.0); eq("2c R2", (18.0 - 1.0) / 2, 8.5)
freq = lambda r2: 1.44 / ((1000 + 2 * r2) * 100e-9)
ok = [v for v in ALL if 760 <= freq(v) <= 840]; assert ok == [8200], f"R2 choices {ok}"
eq("2c f", freq(8200), 828, 0.5); eq("2c pct", (freq(8200) / 800 - 1) * 100, 3.4, 0.1)
eq("2c 9.1", freq(9100), 750, 0.5); eq("2c 9.1 pct", (1 - freq(9100) / 800) * 100, 6.3, 0.1)
eq("2d tH ms", 0.7 * 9200 * 100e-9 * 1000, 0.64, 0.005); eq("2d tL ms", 0.7 * 8200 * 100e-9 * 1000, 0.57, 0.005)

# ---- figures: the chapter's SVGs are the generator's, with no label clashes ----
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(os.path.join(HERE, "..", "data", "eng.mock.eduqas2.figs.py"), run_name="figs")
import eng_circ
assert len(eng_circ.FIGS) == 10
for name, (fn, cap, cls) in eng_circ.FIGS.items():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        f = fn(); f.check(name)
    assert not buf.getvalue(), buf.getvalue()
    assert f.svg(cap, cls) in TEXT, f"figure {name} in the chapter differs from the generator"

# ---- Q3 D-type and shift register ----
# independent simulation in steps of 0.1 time unit
def dval(t): return 0 if t < 0.5 else 1 if t < 3.6 else 0 if t < 5.5 else 1 if t < 10.4 else 0
def clrlow(t): return 7.5 <= t < 8.4
q, trace = 0, []
for i in range(0, 122):
    t = i / 10
    if i % 20 == 10: q = dval(t - 0.01)
    if clrlow(t): q = 0
    if not trace or trace[-1][1] != q: trace.append((t, q))
assert trace == g["q_wave"](), (trace, g["q_wave"]())
assert [x for x in trace] == [(0, 0), (1.0, 1), (5.0, 0), (7.0, 1), (7.5, 0), (9.0, 1), (11.0, 0)]
assert 12800 / 100 == 2 ** 7
reg, seen = [0, 0, 0, 0], []
for b in (1, 1, 0, 1):
    reg = [b] + reg[:-1]; seen.append("".join(map(str, reg)))
assert seen == ["1000", "1100", "0110", "1011"], seen
for s in seen: has(s)

# ---- Q4 counters ----
assert [c for c in range(16) if (c >> 3) & 1 and (c >> 2) & 1][0] == 12
nxt = {1: 2, 2: 5, 5: 6, 6: 3, 3: 1, 0: 1, 4: 1, 7: 1}
for s, want in nxt.items():
    q2, q1, q0 = (s >> 2) & 1, (s >> 1) & 1, s & 1
    d2 = ((not q2) and q1 and (not q0)) or (q2 and (not q1) and q0)
    d1 = ((not q1) and q0) or (q2 and q1 and (not q0))
    d0 = q1 or (not q0)
    assert 4 * bool(d2) + 2 * bool(d1) + bool(d0) == want, f"state {s}"
assert g["SEQ"] == [1, 2, 5, 6, 3] and g["UNUSED"] == [0, 4, 7]
for s, d in nxt.items():
    if s not in (0, 4, 7): has(f"| {s:03b} | {d:03b} |")

# ---- a small simulator of the PIC instructions used ----
def program(block, fills=()):
    text = block
    for old, new in fills:
        assert text.count(old) >= 1, f"no blank {old!r}"
        text = text.replace(old, new, 1)
    prog, labels, at = {}, {}, 0
    for line in text.splitlines():
        line = line.split(";")[0].rstrip()
        if not line.strip(): continue
        parts = line.split()
        if not line[0].isspace(): labels[parts.pop(0)] = at
        if not parts: continue
        if parts[0] == "org": at = int(parts[1], 16); continue
        prog[at] = (parts[0], " ".join(parts[1:]).replace(" ", "").split(",") if len(parts) > 1 else [])
        at += 1
    return prog, labels

BITS = {"RP0": 5, "INTE": 4, "GIE": 7, "INTF": 1}
def lit(s):
    if s.startswith("b'"): return int(s[2:-1], 2)
    if s.startswith("d'"): return int(s[2:-1])
    return int(s, 0)

class Pic:
    def __init__(s, prog, labels, ext=None):
        s.p, s.l, s.w, s.pc, s.stack, s.cyc = prog, labels, 0, 0, [], 0
        s.f = {}; s.ext = ext or (lambda cyc: {}); s.trisb = 0xFF
    def reg(s, name):
        if name == "TRISB": return "TRISB"
        return name
    def read(s, name):
        if name == "PORTB":
            v = s.f.get("PORTB", 0)
            for bit, lv in s.ext(s.cyc).items(): v = v & ~(1 << bit) | (lv << bit)
            return v
        return s.f.get(name, 0)
    def write(s, name, v):
        if name in ("PORTB", "TRISB"):
            bank = s.f.get("STATUS", 0) >> 5 & 1
            assert bank == (name == "TRISB"), f"{name} written in the wrong bank"
        s.f[name] = v & 0xFF
    def bit(s, b): return BITS[b] if b in BITS else int(b)
    def step(s):
        ins, a = s.p[s.pc]; nextpc = s.pc + 1; cost = 1
        if ins == "movlw": s.w = lit(a[0])
        elif ins == "movwf": s.write(a[0], s.w)
        elif ins == "clrf": s.write(a[0], 0)
        elif ins in ("bsf", "bcf"):
            v = s.f.get(a[0], 0); b = 1 << s.bit(a[1]); s.write(a[0], v | b if ins == "bsf" else v & ~b)
        elif ins in ("btfsc", "btfss"):
            v = s.read(a[0]) >> s.bit(a[1]) & 1
            if v == (ins == "btfss"): nextpc += 1; cost = 2
        elif ins == "decfsz":
            v = (s.f.get(a[0], 0) - 1) & 0xFF; assert a[1] == "f"; s.f[a[0]] = v
            if v == 0: nextpc += 1; cost = 2
        elif ins == "xorwf": assert a[1] == "f"; s.write(a[0], s.f.get(a[0], 0) ^ s.w)
        elif ins == "goto": nextpc = s.l[a[0]]; cost = 2
        elif ins == "call": s.stack.append(s.pc + 1); nextpc = s.l[a[0]]; cost = 2
        elif ins == "return": nextpc = s.stack.pop(); cost = 2
        elif ins == "retfie": nextpc = s.stack.pop(); s.f["INTCON"] |= 0x80; cost = 2
        else: raise AssertionError(f"instruction not used in the course: {ins}")
        s.pc = nextpc; s.cyc += cost
    def interrupt_check(s, rising):
        ic = s.f.get("INTCON", 0)
        if rising: s.f["INTCON"] = ic = ic | 0x02
        if ic & 0x80 and ic & 0x10 and ic & 0x02:
            s.stack.append(s.pc); s.pc = 4; s.f["INTCON"] = ic & ~0x80

blocks = re.findall(r"^```\n(.*?)^```", TEXT, re.S | re.M)
assert len(blocks) == 2
TAUGHT = {"movlw", "movwf", "bsf", "bcf", "btfsc", "btfss", "decfsz", "goto", "call", "return", "retfie", "org", "clrf", "xorwf"}

# ---- Q5: fill the blanks with the mark scheme's answers and run it ----
fills = [("______               ; (1)", "bcf INTCON, INTF ;"), ("b'________'", "b'00000011'"), ("____  ; (3)", "GIE ;"),
         ("d'____'", "d'6'"), ("______ PORTB, 1      ; (5)", "btfss PORTB, 1"), ("______ count, f", "decfsz count, f"),
         ("goto   ______", "goto wait1"), ("______ PORTB, 4      ; (8)", "bsf PORTB, 4")]
src = blocks[0] + "delay   movlw d'200'\n        movwf dly\nd1      decfsz dly, f\n        goto d1\n        return\n"
prog, labels = program(src, fills)
assert {i for i, a in prog.values()} <= TAUGHT
# 14 bottles, each present for 3000 cycles with 3000 cycles between them
sensor = lambda c: {1: int(c > 200 and ((c - 200) % 6000) < 3000), 0: 0}
def run(ext, cycles, press=None):
    m = Pic(prog, labels, ext); arm, count_at, prev, was = [], [], 0, 0
    while m.cyc < cycles:
        btn = ext(m.cyc)[0]; m.interrupt_check(rising=btn and not was); was = btn
        m.step()
        now = m.f.get("PORTB", 0) >> 4 & 1
        if now and not prev: arm.append((ext(m.cyc), m.cyc))
        prev = now
    return m, arm
m, arm = run(sensor, 200 + 14 * 6000)
assert m.f["TRISB"] == 0b00000011 and m.f["INTCON"] & 0x90 == 0x90
assert len(arm) == 2, f"arm moved {len(arm)} times for 14 bottles"
assert [(c - 200) // 6000 + 1 for _, c in arm] == [6, 12]
# stop button pressed while the arm is moving: the interrupt switches the arm off and clears its flag
first = arm[0][1]
m2, arm2 = run(lambda c: {1: sensor(c)[1], 0: int(first + 20 <= c < first + 100)}, first + 60)
assert m2.f["PORTB"] >> 4 & 1 == 0 and not m2.f["INTCON"] & 0x02

# ---- Q6: trace and delay ----
prog, labels = program(blocks[1])
assert {i for i, a in prog.values()} <= TAUGHT
m = Pic(prog, labels); passes, start, calls = [], None, []
while m.cyc < 5000:
    ins, a = m.p[m.pc]
    if ins == "call": c0 = m.cyc
    if ins == "movwf" and a == ["PORTB"]:
        m.step(); start = (m.f["PORTB"], m.f["count"]); continue
    if ins == "goto" and a == ["stop"]: break
    m.step()
    if ins == "return": calls.append(m.cyc - c0)
    if ins == "decfsz" and a[0] == "count": passes.append((m.f["PORTB"], m.f["count"]))
assert start == (0b00000011, 3)
assert passes == [(0b00000101, 2), (0b00000011, 1), (0b00000101, 0)], passes
assert m.f["PORTB"] == 0b10000101 and m.f["TRISB"] == 0
assert calls == [431, 431, 431], calls
assert 3 * 142 + 5 == 431 and 2 + 1 + 1 + 141 * 3 + 2 + 2 == 431
for p, c in passes: has(f"{p:08b}, count {c}")
has("10000101", "RB7, RB2 and RB0", "431\\,\\mathrm{\\mu s}")

# ---- Q7 power supply ----
v0 = 16 * sqrt(2); vp = v0 - 1.4; eq("7a V0", v0, 22.6, 0.05); eq("7a", vp, 21.2, 0.05)
cmin = 0.25 / (100 * 1.5); eq("7b C", cmin * 1e6, 1670, 5); C = above(cmin * 1e6); eq("7b E24", C, 1800)
vr = 0.25 / (100 * C * 1e-6); eq("7b Vr", vr, 1.39, 0.005); assert vr <= 1.5 and 16 < vp < 25
vlow = vp - vr; eq("7c", vlow, 19.8, 0.05)
rf = (15.0 / 6.2 - 1) * 9.1; eq("7d RF", rf, 12.9, 0.05)
okrf = [v / 1000 for v in ALL if abs(6.2 * (1 + v / 9100) - 15.0) <= 0.2]; assert okrf == [13.0], okrf
vout = 6.2 * (1 + 13 / 9.1); eq("7d V", vout, 15.06, 0.005)
rz = (vlow - 6.2) / 0.005; eq("7e", rz / 1000, 2.73, 0.005); eq("7e E24", below(rz), 2700)
assert below((19.8 - 6.2) / 0.005) == 2700
eq("7f", (vp - vout) * 0.25, 1.54, 0.005); eq("7f rounded", (21.2 - 15.06) * 0.25, 1.54, 0.006)
eq("7g", (15.06 - 14.97) / 14.97 * 100, 0.60, 0.005)

# ---- Q8 phase control ----
xc = 1 / (2 * pi * 50 * 0.47e-6); eq("8b i", xc / 1000, 6.77, 0.005)
rr = xc * tan(radians(60)); eq("8b ii", rr / 1000, 11.7, 0.05)
best = min(ALL, key=lambda v: abs(degrees(atan(v / xc)) - 60)); eq("8b E24", best, 12000)
alpha = degrees(atan(12000 / xc)); eq("8b 12k", alpha, 60.6, 0.05); eq("8b 11k", degrees(atan(11000 / xc)), 58.4, 0.05)
eq("8b iii", alpha / 360 * 20, 3.36, 0.005)
frac = 1 - alpha / 180 + sin(2 * radians(alpha)) / (2 * pi); eq("8b iv", frac, 0.80, 0.005)
eq("8b iv 121", 2 * alpha, 121, 0.5)
# the printed formula matches a numerical average of sin squared
N = 100000
num = sum(sin(radians(alpha) + (pi - radians(alpha)) * (i + 0.5) / N) ** 2 for i in range(N)) * (pi - radians(alpha)) / N
eq("8 numeric", num / (pi / 2), frac, 1e-6)

# ---- Q9 communications ----
eq("9a mV", 4.096 / 2 ** 10 * 1000, 4.0); rate = 4 * 500 * 10; eq("9b", rate, 20000)
eq("9c us", 1e6 / rate, 50); eq("9c BW", rate / 2, 10000)
loss = 6.0 * 2.4 + 2 * 0.8; eq("9d loss", loss, 16); p = 1.0 * 10 ** (-loss / 10) * 1000; eq("9d uW", p, 25, 0.5)
assert p > 20; eq("9d margin", 10 * log10(p / 20), 1.0, 0.05)
dt = 6000 * 1.500 / 3.00e8 * (1.500 / 1.488 - 1); eq("9e ns", dt * 1e9, 242, 0.5); assert dt < 50e-6 / 100
assert [s for _, s in g["switches"]()] == [1, 0, 1, 0]
state, changes = 0, 0
for _, v in g["VIN"]:
    new = 1 if v > 3.0 else 0 if v < 2.0 else state
    changes += new != state; state = new
assert changes == 4 and state == 0
assert any(2.0 < v < 3.0 for _, v in g["VIN"])

# ---- Q10 audio ----
eq("10 mic", 120 / (1.0 / 0.025), 3.0); assert 3.0e3 in ALL
eq("10 music", 120 / (0.50 / 0.200), 48)
nearest = min(ALL, key=lambda v: abs(v - 48000)); eq("10 E24", nearest, 47000)
peak = 120 / 3.0 * 0.025 + 120 / 47 * 0.200; eq("10c", peak, 1.51, 0.005); eq("10c music", 120 / 47 * 0.2, 0.51, 0.005)
c = 1 / (2 * pi * 120e3 * 16e3); eq("10d pF", c * 1e12, 83, 0.5)
eq("10d E24", min(ALL, key=lambda v: abs(v - c * 1e12)), 82)
eq("10e", 36 ** 2 / (8 * 8.0), 20, 0.3)

# ---- Q11 frost heater ----
vb = 12 * 10 / 43; eq("11b", vb, 2.79, 0.005); eq("11b A", 12 * 10 / (33 + 10), vb)
assert 12 * 10 / (34 + 10) < vb < 12 * 10 / (32 + 10)
i = 30 / 12; eq("11c I", i, 2.5); eq("11c V", 3 + i / 1.2, 5.1, 0.05)
eq("11d", i ** 2 * 0.060, 0.38, 0.006); eq("11e W", 0.35 * 30, 10.5); eq("11e kJ", 10.5 * 9.0 * 3600 / 1000, 340, 0.5)

print("ok")
