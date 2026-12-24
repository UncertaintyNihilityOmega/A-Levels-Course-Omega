# checks/eng.digital.py: recomputes every number and checks every piece of logic in the chapter
from math import log, isclose

def eq(label, got, want, tol=1e-9):
    assert isclose(got, want, rel_tol=0, abs_tol=tol), f"{label}: computed {got}, chapter says {want}"

def sf(x, n=3):
    return float(f"{x:.{n}g}")

def bits(v, n): return tuple((v >> i) & 1 for i in range(n))   # bit 0 first

# warm-up
eq("w1", not (1 and 1), 0); eq("w2", int("1101", 2), 13); eq("w3", 10000 * 100e-6, 1.0)
# levels
eq("nmh", 3.98 - 3.15, 0.83, 1e-9); eq("nml", 1.35 - 0.26, 1.09, 1e-9)
# LED drive
eq("src", sf((4.6 - 2) / 0.005), 520); eq("snk", sf((5 - 2 - 0.2) / 0.005), 560); eq("isrc", sf((4.6 - 2) / 560 * 1000, 2), 4.6); eq("isnk", sf(2.8 / 560 * 1000, 2), 5.0)
# pull-up
eq("leak", 1e-6 * 10000, 0.01); eq("open", 5 - 0.01, 4.99); eq("closed", 5 / 10000 * 1000, 0.5); eq("ten ohm", 5 / 10 * 1000, 500); eq("10M", 1e-6 * 10e6, 10)
# glitch and seat belt: the NAND circuit equals the sentence
def nand(*x): return 0 if all(x) else 1
ones = []
for v in range(16):
    I, B, S, P = (v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1
    want = int(I and ((not B) or (S and not P)))
    got = nand(nand(I, nand(B, B)), nand(I, S, nand(P, P)))
    assert got == want == int((I and not B) or (I and S and not P)), v
    if want: ones.append(v)
assert ones == [8, 9, 10, 11, 14]
# debounce
k = log(5 / 2.3); eq("k", sf(k), 0.777); eq("RC", sf(10e-3 / k * 1000), 12.9); eq("wait", sf(k * 15000 * 1e-6 * 1000), 11.6)
# figure: V_C crosses 2.7 V about 21 ms (tau 10 ms, released at 13.4 ms)
eq("fig", round(13.4 + 10 * k), 21)
# 555
eq("ln3", sf(log(3), 3), 1.10); R = 5 / (1.1 * 100e-6); eq("R", sf(R / 1000), 45.5); eq("T47", sf(1.1 * 47000 * 100e-6), 5.17); eq("T43", sf(1.1 * 43000 * 100e-6), 4.73)
eq("tol lo", sf(5.17 * 0.8, 2), 4.1); eq("tol hi", sf(5.17 * 1.2, 2), 6.2)
eq("ln2", sf(log(2)), 0.693); eq("144", 1 / log(2), 1.44, 0.005)
S = 1.44 / (1.0 * 10e-6); eq("sum", sf(S / 1000), 144); eq("tot", 10 + 2 * 68, 146); f = 1.44 / (146000 * 1e-5); eq("f", sf(f, 2), 0.99); eq("tH", sf(0.7 * 78000 * 1e-5, 2), 0.55); eq("tL", sf(0.7 * 68000 * 1e-5, 2), 0.48)
eq("schmitt", 1 / (10000 * 100e-9), 1000, 1e-6)
# latch
def latch(q, qb, s, r):
    for _ in range(4):
        q, qb = nand(s, qb), nand(r, q)
    return q, qb
q, qb = 0, 1
for s, r, want in ((0, 1, 1), (1, 1, 1), (0, 1, 1), (1, 1, 1), (1, 0, 0), (1, 1, 0), (0, 1, 1), (1, 1, 1)):
    q, qb = latch(q, qb, s, r); assert q == want, (s, r, q)
assert latch(0, 1, 0, 0) == (1, 1)
# dividers
eq("2^15", 2 ** 15, 32768); eq("32", 32768 / 1024, 32)
# ripple states 7 to 8
v = list(bits(7, 4)); seq = [7]
for i in range(4):
    v[i] ^= 1; seq.append(sum(b << j for j, b in enumerate(v)))
    if v[i]: break
assert seq == [7, 6, 4, 0, 8], seq
eq("rip", 4 * 30, 120); eq("fmax", sf(1 / 120e-9 / 1e6, 2), 8.3)
# modulo resets
for m, pins in ((10, (3, 1)), (6, (2, 1)), (5, (2, 0))):
    first = next(c for c in range(16) if all((c >> p) & 1 for p in pins)); assert first == m, (m, first)
# 24 hour: the reset logic fires first at 24
first = next(c for c in range(30) if ((c // 10) >> 1) & 1 and ((c % 10) >> 2) & 1); assert first == 24
# modulo-5 synchronous
def mod5(q2, q1, q0):
    return ((not q2) and q1 and q0, (not q2) and (q1 != q0), (not q2) and (not q0))
for s in range(8):
    q2, q1, q0 = (s >> 2) & 1, (s >> 1) & 1, s & 1
    d2, d1, d0 = (int(bool(x)) for x in mod5(q2, q1, q0)); nxt = 4 * d2 + 2 * d1 + d0
    assert nxt == ((s + 1) % 5 if s < 5 else 0), (s, nxt)
# segment a
for d in range(10):
    q0, q1, q2, q3 = bits(d, 4)
    a = int(bool(q3 or q1 or (q2 and q0) or ((not q2) and (not q0))))
    assert a == (0 if d in (1, 4) else 1), d
# shift register
reg = [0, 0, 0, 0]; want = [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [1, 1, 0, 1]]
for bit, w in zip((1, 0, 1, 1), want):
    reg = [bit] + reg[:3]; assert reg == w, reg
assert reg[::-1] == [1, 0, 1, 1]
# Johnson
j = (0, 0, 0); jseq = [j]
for _ in range(6):
    j = (1 - j[2], j[0], j[1]); jseq.append(j)
assert ["".join(map(str, x)) for x in jseq] == ["000", "100", "110", "111", "011", "001", "000"]
# sequence generator (the widget table 1,3,1,6,1,1,4,1)
table = [1, 3, 1, 6, 1, 1, 4, 1]
for s in range(8):
    q2, q1, q0 = (s >> 2) & 1, (s >> 1) & 1, s & 1
    d2 = q1 & (q2 ^ q0); d1 = (1 - q2) & q0; d0 = 1 - d2
    assert 4 * d2 + 2 * d1 + d0 == table[s], (s, d2, d1, d0)
assert [table[1], table[3], table[6], table[4]] == [3, 6, 4, 1]
# traffic light
for s in range(8):
    q2, q1, q0 = (s >> 2) & 1, (s >> 1) & 1, s & 1
    R, A, G = 1 - q2, q1 & q0, q2 & (1 - (q1 & q0))
    assert (R, A, G) == ((1, 0, 0) if s < 3 else (1, 1, 0) if s == 3 else (0, 0, 1) if s < 7 else (0, 1, 0))
# codes
gray = lambda b: b ^ (b >> 1)
assert [format(gray(i), "03b") for i in range(8)] == ["000", "001", "011", "010", "110", "111", "101", "100"]
assert format(179, "08b") == "10110011" and format(179, "X") == "B3"
def ungray(g):
    b = 0
    while g: b ^= g; g >>= 1
    return b
eq("ung", ungray(0b1101), 9); assert format(89, "08b") == "01011001"
# practice
eq("p1", 0.83 - 0.3, 0.53, 1e-9); eq("p4", 1.1 * 100000 * 22e-6, 2.42); eq("p5", sf(1.44 / ((4700 + 66000) * 1e-7)), 204); eq("p7", 1000 / 2, 500)
assert 2 ** 6 < 100 <= 2 ** 7; assert format(gray(5), "03b") == "111"; eq("p10", 2 * 4, 8)
# exam
Rm = (5 - 2.2 - 0.2) / 0.008; eq("x2R", sf(Rm), 325); eq("x2I", sf(2.6 / 330 * 1000, 2), 7.9)
for v in range(32):
    D, T, F, K = (v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1
    nk = nand(K, K); assert nand(nand(D, T, nk), nand(D, F, nk)) == int(D and (T or F) and not K)
eq("x4R", sf(3 / (1.1 * 47e-6) / 1000), 58.0); eq("x4T", sf(1.1 * 56000 * 47e-6), 2.90); eq("x5", 10 + 25, 35)
def x6(q1, q0): return (int((not q1) and q0), int((not q1) and (not q0)))
for s, n in ((0, 1), (1, 2), (2, 0), (3, 0)):
    d1, d0 = x6((s >> 1) & 1, s & 1); assert 2 * d1 + d0 == n
assert format(5, "04b") == "0101"
# stretch lock
def lock(q1, q0, X):
    d1 = ((not q1) and q0 and X) or (q1 and (not q0) and (not X)) or (q1 and q0)
    d0 = ((not q1) and (not q0) and X) or (q1 and (not q0) and (not X)) or (q1 and q0)
    return 2 * int(bool(d1)) + int(bool(d0))
want = {(0, 1): 1, (0, 0): 0, (1, 1): 2, (1, 0): 0, (2, 0): 3, (2, 1): 0, (3, 0): 3, (3, 1): 3}
for (s, X), n in want.items(): assert lock((s >> 1) & 1, s & 1, X) == n, (s, X)
S = 1.44 / (2000 * 10e-9); eq("s2sum", sf(S / 1000), 72); eq("s2a", 0.6 * 72, 43.2, 1e-9); eq("s2R2", 72 - 43.2, 28.8, 1e-9); eq("s2R1", 72 - 2 * 28.8, 14.4, 1e-9)
f = 1.44 / ((15000 + 54000) * 10e-9); eq("s2f", sf(f / 1000), 2.09); eq("s2d", sf((15 + 27) / (15 + 54), 2), 0.61)
# quiz
eq("q3", 1.1 * 1e6 * 10e-6, 11)
# added examples and practice
eq("path", 3 * 10, 30)
for v in range(8):
    A, B, C = (v >> 2) & 1, (v >> 1) & 1, v & 1
    assert nand(nand(A, B), nand(B, C), nand(A, C)) == int(A + B + C >= 2), v
q = 0; out = []
for k, D in enumerate((1, 1, 0, 1, 0, 0)):
    if k == 4: q = 0
    q = D; out.append(q)
assert out == [1, 1, 0, 1, 0, 0]
r = [1, 0, 1, 1]; line = []; states = ["1011"]   # Q3 first
for _ in range(4):
    line.append(r[0]); r = r[1:] + [0]; states.append("".join(map(str, r)))
assert line == [1, 0, 1, 1] and states == ["1011", "0110", "1100", "1000", "0000"]
eq("piso t", 4 / 64000 * 1e6, 62.5)
S = 1.44 / (5 * 1e-6); eq("ring sum", sf(S / 1000), 288); eq("ring tot", 22 + 2 * 130, 282); f = 1.44 / (282000 * 1e-6); eq("ring f", sf(f), 5.11); eq("trip", sf(4 / f, 2), 0.78)
def run(fn, s, n):
    seq = [s]
    for _ in range(n): s = fn((s >> 1) & 1, s & 1); seq.append(s)
    return seq
assert run(lambda q1, q0: 2 * q0 + (1 - q1), 0, 4) == [0, 1, 3, 2, 0]
m3 = lambda q1, q0: 2 * q0 + ((1 - q1) & (1 - q0))
assert run(m3, 0, 3) == [0, 1, 2, 0] and m3(1, 1) == 2
eq("base min", 100 / 200 * 5, 2.5); eq("base", sf((4.5 - 0.7) / 0.0025), 1520, 1e-6); eq("ib", sf(3.8 / 1500 * 1000, 2), 2.5)
eq("sch", sf(1 / (47000 * 10e-6), 2), 2.1); eq("hex", int("2F", 16), 47); assert format(0x2F, "08b") == "00101111"
print("ok")
# closing checks and last practice items
eq("chk gray", gray(9), 0b1101); eq("R100n", sf(5e-3 / (log(5 / 2.3) * 100e-9) / 1000), 64.4); assert format(5, "04b") + " " + format(8, "04b") == "0101 1000"
# reader fix: 24-hour counter, tens clear = NAND(T1,U2), units clear = AND(NAND(T1,U2), NAND(U3,U1)), active low
def _day():
    u, t, seen = 0, 0, []
    for _ in range(48):
        seen.append((t, u))
        old3 = (u >> 3) & 1; u = (u + 1) % 16
        for _settle in range(4):
            nt = 1 - ((t >> 1) & 1 & (u >> 2))
            nu = 1 - ((u >> 3) & (u >> 1) & 1)
            if nt == 0: t = 0
            if nt == 0 or nu == 0: u = 0
            new3 = (u >> 3) & 1
            if old3 == 1 and new3 == 0: t = (t + 1) % 16
            old3 = new3
    return seen
assert _day() == [(h // 10, h % 10) for h in range(24)] * 2, "24-hour counter wiring"
print("ok")

# specification audit: multiplexer and transition gate
def mux(sel_bits, data): return data[int("".join(map(str, sel_bits)), 2)]
def table(fn): return [i for i in range(8) if fn((i >> 2) & 1, (i >> 1) & 1, i & 1)]
vote = table(lambda a, b, c: (a & b) | (b & c) | (a & c)); assert vote == [3, 5, 6, 7]
D = [1 if i in vote else 0 for i in range(8)]
assert [mux(((i >> 2) & 1, (i >> 1) & 1, i & 1), D) for i in range(8)] == D and mux((1, 0, 1), D) == 1
odd = table(lambda p, q, r: p ^ q ^ r); assert odd == [1, 2, 4, 7]
assert all(bin(a ^ b).count("1") > 1 for a in odd for b in odd if a != b), "odd rows are never adjacent"
assert [mux((a, b), [0, 1, 1, 0]) for a in (0, 1) for b in (0, 1)] == [a ^ b for a in (0, 1) for b in (0, 1)]
assert int("10", 2) == 2 and 2 ** 2 == 4 and 2 ** 3 == 8
# transition gate: figure (10 ns gates, 3 inverters), example (12 ns, >= 50 ns), practice (NOR, 5 inverters, 8 ns)
eq("tg width", 3 * 10, 30); eq("tg pulse", 40 + 10, 50); eq("tg end", 50 + 30, 80)
eq("tg n min", sf(50 / 12), 4.17); inv = next(k for k in range(1, 20, 2) if 12 * k >= 50); assert inv == 5
eq("tg w", inv * 12, 60); eq("tg stop", 12 + inv * 12, 72); eq("tg nor", 5 * 8, 40)
def gate_out(kind, clk_fn, t, tp, k):
    a = clk_fn(t - tp); b = 1 - clk_fn(t - tp - k * tp)
    return (a & b) if kind == "and" else 1 - (a | b)
clk = lambda t: 1 if 40 <= t < 140 else 0
assert [t for t in range(200) if gate_out("and", clk, t, 10, 3)] == list(range(50, 80))
assert [t for t in range(60, 300) if gate_out("nor", clk, t, 8, 5)] == list(range(148, 188))
print("ok")
