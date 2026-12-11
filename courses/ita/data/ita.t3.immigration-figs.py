# data/ita.t3.immigration-figs.py: prints the SVG of the foreign-residents bar chart in ita.t3.immigration.
# Values: ISTAT data on foreign residents by citizenship at 1 January 2025, as published by Tuttitalia (total 5,371,251).
import sys
sys.stdout.reconfigure(encoding='utf-8')
names = ["Romania", "Albania", "Morocco", "China", "Ukraine", "Bangladesh", "India", "Pakistan", "Philippines", "Nigeria"]
vals = [1053042, 414622, 412457, 311250, 287187, 213622, 171429, 171179, 153455, 132129]
X0, TOP, ROW, BH = 88, 34, 24, 16
SCALE = 190 / 1053.042        # px per thousand
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(vals)
out = ['<svg viewBox="0 0 340 320" role="img" aria-label="Bar chart of the ten largest foreign communities in Italy at 1 January 2025, in thousands of residents: '
       'Romania 1,053; Albania 415; Morocco 412; China 311; Ukraine 287; Bangladesh 214; India 171; Pakistan 171; Philippines 153; Nigeria 132.">']
out.append(f'<text class="tl" x="{X0}" y="20">Residents (thousands)</text>')
for t in (250, 500, 750, 1000):
    x = r(X0 + t * SCALE)
    out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
for t in (0, 250, 500, 750, 1000):
    x = r(X0 + t * SCALE)
    out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t:,}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 1100 * SCALE)}" y2="{rows_end}"/>')
right = 0
for i, (n, v) in enumerate(zip(names, vals)):
    y = TOP + i * ROW
    w = r(v / 1000 * SCALE)
    cls = 'f2 s-acc sw2' if n == "Romania" else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{n}</text>')
    lab = f'{round(v/1000):,}'
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 13}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right
assert ROW - BH >= 6
