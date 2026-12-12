# data/ita.w.civetta-figs.py: prints the character map of ita.w.civetta and checks every coordinate.
# Run: py data/ita.w.civetta-figs.py   (the chapter holds a copy; checks/ita.w.civetta.py re-parses it)
import sys
sys.stdout.reconfigure(encoding='utf-8')

W, H = 340, 320
BW, BH = 110, 28
LX, RX = 16, 214                      # left and right column x
TOP = 36                              # the wide box at the top
ROWS = [96, 156, 216, 276]            # box tops (pitch 60, gap 32)
LEFT = ['Bellodi', 'Dibella', 'Rosa Nicolosi', 'Paolo Nicolosi']
RIGHT = ['Mariano Arena', 'Pizzuco', 'Diego Marchica', 'Colasberna']
HLAB = {0: 'il dialogo', 1: 'il nome di', 2: 'il nome di'}     # horizontal edges (row i, left to right)
VL = {(0, 1): 'informatore', (2, 3): 'moglie di'}              # vertical edges in the left column
VR = {(0, 1): 'ordina', (1, 2): 'manda', (2, 3): 'spara a'}    # vertical edges in the right column

out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Character map of Il giorno della civetta. Top: the politicians in Rome (Mancuso, Livigni) put pressure on Bellodi and protect Mariano Arena. Left column, the law and the witnesses: Bellodi, his informer Dibella, Rosa Nicolosi and her husband Paolo Nicolosi. Right column, the Mafia and its victim: Mariano Arena orders Pizzuco, Pizzuco sends Diego Marchica, who shoots Colasberna. Bellodi talks with Arena; Dibella gives Bellodi the name of Pizzuco; Rosa Nicolosi gives Bellodi the name of Marchica.">']
out.append('<rect class="fm s-acc sw2" x="16" y="36" width="308" height="28"/>')
out.append('<text class="tl tc" x="170" y="55">Politici a Roma (Mancuso, Livigni)</text>')
boxes, lines, labels = [(16, 36, 324, 64)], [], []
assert 7 * len('Politici a Roma (Mancuso, Livigni)') <= 308 - 8

def box(x, y, t):
    out.append(f'<rect class="fm s-acc sw2" x="{x}" y="{y}" width="{BW}" height="{BH}"/>')
    out.append(f'<text class="tl tc" x="{x + BW / 2:g}" y="{y + 19}">{t}</text>')
    boxes.append((x, y, x + BW, y + BH))
    assert 7 * len(t) <= BW - 8, t

def line(x1, y1, x2, y2):
    out.append(f'<line class="ln" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
    lines.append((min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)))

def label(x, y, t, anchor='start'):
    w = 7 * len(t)
    if anchor == 'middle':
        out.append(f'<text class="tl tc" x="{x}" y="{y}">{t}</text>')
        labels.append((x - w / 2, y - 10, x + w / 2, y + 3))
    else:
        out.append(f'<text class="tl" x="{x}" y="{y}">{t}</text>')
        labels.append((x, y - 10, x + w, y + 3))

out.insert(1, '<text class="tl" x="16" y="20">I personaggi di Il giorno della civetta</text>')
labels.append((16, 10, 16 + 7 * len('I personaggi di Il giorno della civetta'), 23))
for i, y in enumerate(ROWS):
    box(LX, y, LEFT[i]); box(RX, y, RIGHT[i])
for i, t in HLAB.items():
    y = ROWS[i]
    line(LX + BW, y + BH // 2, RX, y + BH // 2)
    label((LX + BW + RX) // 2, y + BH // 2 - 8, t, 'middle')
for col, x0 in ((VL, LX), (VR, RX)):
    for (a, b), t in col.items():
        cx = x0 + BW // 2
        line(cx, ROWS[a] + BH, cx, ROWS[b])
        label(cx + 8, (ROWS[a] + BH + ROWS[b]) // 2 + 4, t)
# the two edges from the top box
for cx, t in ((LX + BW // 2, 'pressioni'), (RX + BW // 2, 'protegge')):
    line(cx, TOP + BH, cx, ROWS[0])
    label(cx + 8, (TOP + BH + ROWS[0]) // 2 + 4, t)

def clear(a, b, gap=4):
    return a[2] + gap <= b[0] or b[2] + gap <= a[0] or a[3] + gap <= b[1] or b[3] + gap <= a[1]

for lb in labels:
    assert lb[0] >= 4 and lb[2] <= W - 4 and lb[1] >= 4 and lb[3] <= H - 4, ('outside', lb)
    for o in boxes + lines:
        assert clear(lb, o), ('label too close', lb, o)
for i, a in enumerate(labels):
    for b in labels[i + 1:]:
        assert clear(a, b), ('labels collide', a, b)
out.append('</svg>')
print('\n'.join(out))
