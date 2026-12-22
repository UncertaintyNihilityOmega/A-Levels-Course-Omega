# data/p21_figs.py: the figure of lat.v.dido (Aeneid 4 in 705 lines, who reads what). Prints the SVG; run: py data/p21_figs.py
S = 0.5; Y0 = 30; X3, X4, W = 150, 214, 56
G3 = [(1, 128, 'L'), (129, 528, 'N'), (529, 629, 'L'), (630, 705, 'N')]
G4 = [(1, 258, 'E'), (259, 396, 'L'), (397, 415, 'E'), (416, 503, 'L'), (504, 705, 'E')]
BLOCKS = [(1, 89, 'Love grows'), (90, 172, 'Gods, cave'), (173, 218, 'Rumour'), (219, 295, 'Mercury'), (296, 396, 'The quarrel'),
          (397, 449, 'Anna sent'), (450, 503, 'Omens'), (504, 583, 'Last night'), (584, 629, 'The curse'), (630, 705, 'Death')]
CLS = {'L': 'f1 s-acc sw2', 'E': 'f2 s-acc sw2', 'N': 'ln-m thin dash'}; WORD = {'L': 'Latin', 'E': 'English', 'N': 'not set'}
def y(line): return Y0 + (line - 1) * S
def build():
    o = []; boxes = []
    def seg(x, a, b, k):
        top, h = y(a), (b - a + 1) * S
        o.append(f'<rect class="{CLS[k]}" x="{x}" y="{top:.1f}" width="{W}" height="{h:.1f}"/>')
        if h >= 26:
            o.append(f'<text class="tl" x="{x + W / 2}" y="{top + h / 2 + 4:.1f}" text-anchor="middle">{WORD[k]}</text>')
            boxes.append((x + W / 2 - 3.5 * len(WORD[k]), top + h / 2 - 6, x + W / 2 + 3.5 * len(WORD[k]), top + h / 2 + 7))
    o.append(f'<text class="tl" x="{X3 + W / 2}" y="20" text-anchor="middle">Group 3</text><text class="tl" x="{X4 + W / 2}" y="20" text-anchor="middle">Group 4</text>')
    for a, b, k in G3: seg(X3, a, b, k)
    for a, b, k in G4: seg(X4, a, b, k)
    for a, b, name in BLOCKS:
        mid = (y(a) + y(b + 1)) / 2
        lab = f'{a}–{b} {name}'; o.append(f'<text class="tl" x="140" y="{mid + 4:.1f}" text-anchor="end">{lab}</text>')
        boxes.append((140 - 7 * len(lab), mid - 6, 140, mid + 7))
        o.append(f'<path class="ln-m sw2" d="M146 {y(a) + 1:.1f}V{y(b + 1) - 1:.1f}"/>')
    ly = y(705) + 24
    for x, k in ((20, 'L'), (100, 'E'), (190, 'N')):
        o.append(f'<rect class="{CLS[k]}" x="{x}" y="{ly - 10:.1f}" width="12" height="12"/><text class="tl" x="{x + 18}" y="{ly:.1f}">{WORD[k]}</text>')
    H = ly + 12
    return f'<svg viewBox="0 0 300 {H:.0f}"', o, boxes, H
if __name__ == '__main__':
    head, o, boxes, H = build()
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            assert a[2] + 4 <= b[0] or b[2] + 4 <= a[0] or a[3] + 4 <= b[1] or b[3] + 4 <= a[1], (a, b)
    assert min(b[0] for b in boxes) >= 0 and max(b[2] for b in boxes) <= 300, [b for b in boxes if b[0] < 0]
    print(head, round(H)); print('\n'.join(o))
