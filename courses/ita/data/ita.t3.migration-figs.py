# data/ita.t3.migration-figs.py: prints the SVG of the sea-arrivals bar chart in ita.t3.migration.
# Values: Interior Ministry (Viminale) counts of migrants landed in Italy by sea, as published by Sky TG24 (2014-2022),
# and by ANSA / L'Adige and Notizie.it (2023-2025, Viminale year-end data of 31 December 2025).
import sys
sys.stdout.reconfigure(encoding='utf-8')
years = list(range(2014, 2026))
vals = [170100, 153842, 181436, 119369, 23370, 11471, 34154, 67040, 104061, 157651, 66617, 66296]
X0, TOP, ROW, BH = 50, 34, 24, 16
SCALE = 1.0               # px per thousand
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(vals)
out = ['<svg viewBox="0 0 340 354" role="img" aria-label="Bar chart of migrants landed in Italy by sea each year from 2014 to 2025, in thousands: '
       '170.1, 153.8, 181.4 in 2016 (the highest), 119.4, 23.4, 11.5, 34.2, 67.0, 104.1, 157.7 in 2023, 66.6 and 66.3 in 2025.">']
out.append(f'<text class="tl" x="{X0}" y="20">Sea arrivals (thousands)</text>')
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
    cls = 'f2 s-acc sw2' if yr == 2016 else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{yr}</text>')
    lab = f'{v/1000:.1f}' + (' · peak' if yr == 2016 else '')
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 13}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right
assert ROW - BH >= 6
