"""data/p9_fig_rel.py: builds the indented diagram of Livy 1.6.1 for lat.g.relatives. Prints the <svg>; exits non-zero if two label boxes come within 4 px."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
W, DY = 340, 20
# (depth, tag, text, gap before the line)
L = [(0, 'main clause', 'Numitor', 0), (1, '', 'inter primum tumultum', 0), (1, 'stmt', 'hostes invasisse urbem', 0), (1, 'part', 'atque adortos regiam dictitans,', 0),
     (2, 'cum', 'cum pubem Albanam in arcem', 0), (2, '', 'praesidio armisque', 0), (2, '', 'obtinendam avocasset,', 0),
     (1, 'post', 'postquam iuvenes perpetrata caede', 10), (1, '', 'pergere ad se gratulantes vidit,', 0), (1, 'abl', 'extemplo advocato concilio', 10),
     (1, 'obj1', 'scelera in se fratris,', 10), (1, 'obj2', 'originem nepotum,', 0), (2, 'how', 'ut geniti, ut educati,', 0), (2, '', 'ut cogniti essent,', 0),
     (1, 'obj3', 'caedem deinceps tyranni', 10), (1, 'obj4', 'seque eius auctorem', 0), (0, 'main verb', 'ostendit.', 10)]
y = 22; items = []; boxes = []
for d, tag, t, gap in L:
    y += gap
    x = 14 if d == 0 else 56 + 14 * (d - 1)
    items.append(f'<text class="tl" x="{x}" y="{y}">{t}</text>'); boxes.append((x, x + 7.2 * len(t), y - 10, y + 3, t))
    if tag:
        if d == 0: items.append(f'<text class="tl" x="326" y="{y}" text-anchor="end">{tag}</text>'); boxes.append((326 - 7.2 * len(tag), 326, y - 10, y + 3, tag))
        else: items.append(f'<text class="tl" x="14" y="{y}">{tag}</text>'); boxes.append((14, 14 + 7.2 * len(tag), y - 10, y + 3, tag))
    last = y; y += DY
H = last + 16
bad = 0
for i, a in enumerate(boxes):
    if a[1] > W - 2 or a[0] < 2: print('EDGE', a, file=sys.stderr); bad += 1
    for b in boxes[i + 1:]:
        if a[0] - 4 < b[1] and b[0] - 4 < a[1] and a[2] - 4 < b[3] and b[2] - 4 < a[3]: print('OVERLAP', a[4], '|', b[4], file=sys.stderr); bad += 1
label = ('Livy 1.6.1 drawn as an indented diagram. The main clause is at the left edge: Numitor at the top and ostendit, the main verb, on the last line. Between them, indented, are three groups of earlier actions: '
         'a participle phrase dictitans with an indirect statement and a cum clause, a postquam clause, and an ablative absolute. At the same indent come the four things he showed: his brother\'s crimes, the origin of his grandsons '
         'with three ut-clauses, the killing of the tyrant, and himself as its author.')
svg = f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><path class="ln-m thin dash" d="M48 32V{last - 20}"/>' + ''.join(items) + '</svg>'
print(svg); print(f'H={H} boxes={len(boxes)} bad={bad}', file=sys.stderr); sys.exit(1 if bad else 0)
