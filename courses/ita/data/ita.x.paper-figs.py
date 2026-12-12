# data/ita.x.paper-figs.py: prints the three timing SVGs of the paper guides (ita.x.paper1, ita.x.paper2, ita.x.paper3).
# Usage: py data/ita.x.paper-figs.py [1|2|3]. The checks files import this module and recompute the same coordinates.
# Paper 1: 50 + 50 + 20 minutes recommended (printed on the paper). Paper 2: 30 minutes for Section A, 2 h 10 min for two essays
# (65 each is our arithmetic). Paper 3: marks per minute from the marks (30, 12, 30) and the recommended times.
import sys
sys.stdout.reconfigure(encoding='utf-8')

def r(v): return round(v, 1)

def gantt(total, rows, ticks, aria, X0=20, W=300, step=60, top=22):
    """rows: (label, [(start, length, cls)], caption or None)."""
    S = W / total
    out = [f'<svg viewBox="0 0 340 {top + step * len(rows) + 40}" role="img" aria-label="{aria}">']
    boxes = []
    for i, (lab, segs, cap) in enumerate(rows):
        ly = top + i * step
        out.append(f'<text class="tl" x="{X0}" y="{ly}">{lab}</text>')
        boxes.append((X0, ly - 10, X0 + 7 * len(lab), ly + 3))
        for st, ln, cls in segs:
            out.append(f'<rect class="{cls}" x="{r(X0 + st * S)}" y="{ly + 6}" width="{r(ln * S)}" height="20"/>')
        if cap:
            out.append(f'<text class="tl" x="{X0}" y="{ly + 42}">{cap}</text>')
            boxes.append((X0, ly + 32, X0 + 7 * len(cap), ly + 45))
    ay = top + step * len(rows) + 10
    out.append(f'<line class="ax" x1="{X0}" y1="{ay}" x2="{r(X0 + total * S)}" y2="{ay}"/>')
    for m in ticks:
        x = r(X0 + m * S)
        out.append(f'<line class="ax" x1="{x}" y1="{ay}" x2="{x}" y2="{ay + 4}"/>')
        out.append(f'<text class="ts tc" x="{x}" y="{ay + 16}">{m}</text>')
    assert max(b[2] for b in boxes) <= 336, max(b[2] for b in boxes)
    out.append('</svg>')
    return '\n'.join(out), boxes

# ---- Figure 1: Paper 1, 120 minutes ----
P1_ROWS = [
    ('A Listening: 30 marks, 50 min', [(0, 50, 'f1 s-acc')], '1 min 40 s for each mark'),
    ('B Reading: 30 marks, 50 min', [(50, 50, 'f3 s-acc')], '1 min 40 s for each mark'),
    ('C Translation: 20 marks, 20 min', [(100, 20, 'f2 s-acc sw2')], '1 min for each mark'),
]
P1_TICKS = [0, 50, 100, 120]
P1_ARIA = ('Timeline of Paper 1 in minutes: Section A listening from minute 0 to 50 for 30 marks; Section B reading from 50 to 100 for 30 marks; '
           'Section C translation into English from 100 to 120 for 20 marks. A and B give 1 minute 40 seconds for each mark, C 1 minute.')
def fig1(): return gantt(120, P1_ROWS, P1_TICKS, P1_ARIA)[0]

# ---- Figure 2: Paper 2, 160 minutes ----
P2_ROWS = [
    ('Section A: translation, 20 marks, 30 min', [(0, 7, 'f3 s-acc'), (7, 15, 'f1 s-acc'), (22, 8, 'f2 s-acc')], 'read and plan 7 · write 15 · check 8'),
    ('Essay 1: 50 marks, 65 min', [(30, 10, 'f3 s-acc'), (40, 45, 'f1 s-acc'), (85, 10, 'f2 s-acc')], 'plan 10 · write 45 · check 10'),
    ('Essay 2: 50 marks, 65 min', [(95, 10, 'f3 s-acc'), (105, 45, 'f1 s-acc'), (150, 10, 'f2 s-acc')], 'plan 10 · write 45 · check 10'),
]
P2_TICKS = [0, 30, 95, 160]
P2_ARIA = ('Timeline of Paper 2 in minutes: Section A translation from minute 0 to 30 (read and plan 7, write 15, check 8); essay 1 from 30 to 95 '
           '(plan 10, write 45, check 10); essay 2 from 95 to 160 (plan 10, write 45, check 10). 30 + 65 + 65 = 160 minutes.')
def fig2(): return gantt(160, P2_ROWS, P2_TICKS, P2_ARIA)[0]

# ---- Figure 3: Paper 3, marks for each minute ----
P3_ROWS = [  # label, marks, (min minutes, max minutes)
    ('Task 1: the card, 6–7 min', 30, (6, 7), '4.3 to 5.0'),
    ('Task 2 Part 1: presentation, up to 2 min', 12, (2, 2), '6.0'),
    ('Task 2 Part 2: discussion, 8–9 min', 30, (8, 9), '3.3 to 3.75'),
]
X3, S3, STEP3, TOP3 = 24, 40, 56, 22
def rate(marks, mins): return marks / mins[1], marks / mins[0]   # (lowest, highest) marks a minute
P3_ARIA = ('Bar chart of marks for each minute of speaking in Paper 3: Task 1 earns 4.3 to 5.0 marks a minute (30 marks in 7 to 6 minutes); '
           'the Task 2 presentation earns 6.0 (12 marks in 2 minutes); the Task 2 discussion earns 3.3 to 3.75 (30 marks in 9 to 8 minutes).')
def fig3():
    out = [f'<svg viewBox="0 0 340 {TOP3 + STEP3 * 3 + 40}" role="img" aria-label="{P3_ARIA}">']
    right = 0
    for i, (lab, marks, mins, txt) in enumerate(P3_ROWS):
        ly = TOP3 + i * STEP3
        lo, hi = rate(marks, mins)
        out.append(f'<text class="tl" x="{X3}" y="{ly}">{lab}</text>')
        out.append(f'<rect class="f1 s-acc" x="{X3}" y="{ly + 6}" width="{r(lo * S3)}" height="20"/>')
        if hi > lo + 1e-9:
            out.append(f'<rect class="f2 s-acc" x="{r(X3 + lo * S3)}" y="{ly + 6}" width="{r((hi - lo) * S3)}" height="20"/>')
        vx = r(X3 + hi * S3 + 8)
        out.append(f'<text class="tl" x="{vx}" y="{ly + 21}">{txt}</text>')
        right = max(right, vx + 7 * len(txt), X3 + 7 * len(lab))
    ay = TOP3 + STEP3 * 3 - 8
    out.append(f'<line class="ax" x1="{X3}" y1="{ay}" x2="{X3 + 6 * S3}" y2="{ay}"/>')
    for m in range(0, 7):
        x = r(X3 + m * S3)
        out.append(f'<line class="ax" x1="{x}" y1="{ay}" x2="{x}" y2="{ay + 4}"/>')
        out.append(f'<text class="ts tc" x="{x}" y="{ay + 16}">{m}</text>')
    out.append(f'<text class="tl" x="{X3}" y="{ay + 34}">marks for each minute</text>')
    assert right <= 336, right
    out.append('</svg>')
    return '\n'.join(out)

if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else '1'
    print({'1': fig1, '2': fig2, '3': fig3}[w]())
