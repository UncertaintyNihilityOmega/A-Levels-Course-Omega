# data/ita.t1.family-figs.py: prints the SVG of the marriages bar chart in ita.t1.family (ISTAT 2024 report values).
import sys
sys.stdout.reconfigure(encoding='utf-8')
# Horizontal bars in a 'fig small' viewBox so the labels stay readable on phones.
vals = [189765, 194377, 203258, 191287, 195778, 184088, 96841, 180416, 189140, 184207, 173272]
years = list(range(2014, 2025))
X0, TOP, ROW, BH, SCALE = 50, 34, 24, 16, 230 / 220   # px per thousand
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(vals)
out = ['<svg viewBox="0 0 340 330" role="img" aria-label="Bar chart of marriages in Italy from 2014 to 2024, in thousands: '
       '189.8, 194.4, 203.3, 191.3, 195.8, 184.1, then 96.8 in 2020 during Covid, 180.4, 189.1, 184.2 and 173.3 in 2024.">']
out.append(f'<text class="tl" x="{X0}" y="20">Marriages (thousands)</text>')
for t in (50, 100, 150, 200):
    x = r(X0 + t * SCALE)
    out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
for t in (0, 50, 100, 150, 200):
    x = r(X0 + t * SCALE)
    out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 220 * SCALE)}" y2="{rows_end}"/>')
right = 0
for i, (v, yr) in enumerate(zip(vals, years)):
    y = TOP + i * ROW
    w = r(v / 1000 * SCALE)
    cls = 'f2 s-acc sw2' if yr == 2020 else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{yr}</text>')
    lab = f'{v/1000:.1f}' + (' · Covid' if yr == 2020 else '')
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 13}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right                     # labels inside the viewBox
assert ROW - BH >= 6                               # gap between bars
