# data/ita.sp.card-figs.py: prints the two SVGs of ita.sp.card (the 21-23 minute timeline and the 72 marks of Paper 3).
# Usage: py data/ita.sp.card-figs.py [1|2]. The checks file recomputes the same coordinates.
import sys
sys.stdout.reconfigure(encoding='utf-8')
def r(v): return round(v, 1)

# ---- Figure 1: the test in minutes (Gantt) ----
X0, S = 20, 13           # x of minute 0; px per minute
def fig1():
    rows = [  # (label, [(start, length, cls)])
        ('Preparation: 5 min, notes on one side of A4', [(0, 5, 'f3 s-acc')]),
        ('Task 1 on the card: 6–7 min · 30 marks', [(5, 6, 'f1 s-acc'), (11, 1, 'f2 s-acc')]),
        ('Task 2, your research: 10–11 min · 42 marks', [(12, 2, 'f3 s-acc'), (14, 8, 'f1 s-acc'), (22, 1, 'f2 s-acc')]),
    ]
    out = ['<svg viewBox="0 0 340 214" role="img" aria-label="Timeline of Paper 3 in minutes: preparation from minute 0 to 5; Task 1 from minute 5 to 11, with a possible seventh minute to 12; Task 2 from minute 12, a presentation of at most 2 minutes then 8 to 9 minutes of discussion, ending at minute 22 or 23. Total 21 to 23 minutes.">']
    boxes = []
    for i, (lab, segs) in enumerate(rows):
        ly = 24 + i * 50
        out.append(f'<text class="tl" x="{X0}" y="{ly}">{lab}</text>')
        boxes.append((X0, ly - 10, X0 + 7 * len(lab), ly + 3))
        for st, ln, cls in segs:
            out.append(f'<rect class="{cls}" x="{r(X0 + st * S)}" y="{ly + 6}" width="{r(ln * S)}" height="20"/>')
    # labels under the Task 2 bar
    out.append(f'<text class="tl" x="{r(X0 + 12 * S)}" y="{24 + 100 + 42}">2 min presentation</text>')
    out.append(f'<text class="tl" x="{r(X0 + 14 * S)}" y="{24 + 100 + 58}">8–9 min discussion</text>')
    boxes.append((X0 + 12 * S, 24 + 100 + 32, X0 + 12 * S + 7 * 18, 24 + 100 + 45))
    boxes.append((X0 + 14 * S, 24 + 100 + 48, X0 + 14 * S + 7 * 18, 24 + 100 + 61))
    ay = 190
    out.append(f'<line class="ax" x1="{X0}" y1="{ay}" x2="{r(X0 + 23 * S)}" y2="{ay}"/>')
    for m in (0, 5, 10, 15, 20, 23):
        x = r(X0 + m * S)
        out.append(f'<line class="ax" x1="{x}" y1="{ay}" x2="{x}" y2="{ay + 4}"/>')
        out.append(f'<text class="ts tc" x="{x}" y="{ay + 16}">{m}</text>')
    right = max(b[2] for b in boxes)
    assert right <= 336, right
    out.append('</svg>')
    return '\n'.join(out)

# ---- Figure 2: the 72 marks ----
GROUPS = [('Task 1: the card (30 marks)', [('AO4 culture', 12), ('AO3 language', 12), ('AO1 interaction', 6)], 'f1 s-acc'),
          ('Task 2: your research (42 marks)', [('AO2 presentation', 12), ('AO4 culture', 12), ('AO3 language', 12), ('AO1 interaction', 6)], 'f2 s-acc sw2')]
assert sum(m for _, rows, _ in GROUPS for _, m in rows) == 72
assert sum(m for _, m in GROUPS[0][1]) == 30 and sum(m for _, m in GROUPS[1][1]) == 42
LX, BX, MS, ROW, BH = 126, 132, 12, 26, 18   # label right edge, bar x, px per mark, row step, bar height
def fig2():
    out = ['<svg viewBox="0 0 340 246" role="img" aria-label="Bar chart of the 72 marks of Paper 3: Task 1 has AO4 12, AO3 12 and AO1 6 marks, 30 in all; Task 2 has AO2 12, AO4 12, AO3 12 and AO1 6 marks, 42 in all.">']
    y = 20
    for head, rows, cls in GROUPS:
        out.append(f'<text class="tl" x="14" y="{y}">{head}</text>')
        y += 10
        for lab, m in rows:
            out.append(f'<text class="ts te" x="{LX}" y="{y + 13}">{lab}</text>')
            out.append(f'<rect class="{cls}" x="{BX}" y="{y}" width="{r(m * MS)}" height="{BH}"/>')
            out.append(f'<text class="tl" x="{r(BX + m * MS + 6)}" y="{y + 14}">{m}</text>')
            y += ROW
        y += 16
    out.append('</svg>')
    return '\n'.join(out)

if __name__ == '__main__':
    w = sys.argv[1] if len(sys.argv) > 1 else '1'
    print(fig1() if w == '1' else fig2())
