# data/ita.w.paura-figs.py: prints the character map of ita.w.paura and checks every coordinate.
# Run: py data/ita.w.paura-figs.py   (the chapter holds a copy; checks/ita.w.paura.py re-parses it)
import sys
sys.stdout.reconfigure(encoding='utf-8')

W, H = 340, 276
BW, BH = 110, 28
LX, RX = 16, 214                     # left and right column x
ROWS = [50, 110, 170, 230]           # box tops (pitch 60, gap 32)
LEFT = ['Filippo', 'Michele', 'Salvatore', 'Maria']
RIGHT = ['Sergio', 'Pino', 'Felice', 'La madre']
HLAB = ['ostaggio', 'figlio di', 'il segreto', 'figlia di']   # label of each horizontal edge (row i, left to right)
VL = {(0, 1): 'amicizia', (1, 2): 'tradimento'}               # vertical edges in the left column
VR = {(0, 1): 'amico di', (1, 2): 'la banda'}                  # vertical edges in the right column

out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Character map of Io non ho paura. Left column, the children: Filippo, Michele, Salvatore and Maria. Right column, the adults: Sergio, Pino, Felice and the mother. Filippo is the hostage of Sergio; Michele is the son of Pino; Salvatore passes the secret to Felice; Maria is the daughter of the mother. Between the children: Filippo and Michele are friends, Salvatore betrays Michele. Between the adults: Sergio is a friend of Pino, and Pino and Felice belong to the same gang.">']
out.append('<text class="tl" x="16" y="20">I personaggi di Io non ho paura</text>')
boxes, lines, labels = [], [], []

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

for i, y in enumerate(ROWS):
    box(LX, y, LEFT[i]); box(RX, y, RIGHT[i])
    line(LX + BW, y + BH // 2, RX, y + BH // 2)
    label((LX + BW + RX) // 2, y + BH // 2 - 8, HLAB[i], 'middle')
for col, x0 in ((VL, LX), (VR, RX)):
    for (a, b), t in col.items():
        cx = x0 + BW // 2
        line(cx, ROWS[a] + BH, cx, ROWS[b])
        label(cx + 8, (ROWS[a] + BH + ROWS[b]) // 2 + 4, t)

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
