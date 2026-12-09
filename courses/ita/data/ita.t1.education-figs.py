# data/ita.t1.education-figs.py: prints the SVG of the early-leavers bar chart in ita.t1.education.
# Source: Eurostat, dataset edat_lfse_14 (early leavers from education and training, 18-24, total), values for 2004, 2014, 2025.
import sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [("Italy 2004", 23.1, "it"), ("EU 2004", 16.0, "eu"), ("Italy 2014", 15.0, "it"),
        ("EU 2014", 11.1, "eu"), ("Italy 2025", 8.2, "it"), ("EU 2025", 9.1, "eu")]
X0, TOP, ROW, BH, S = 84, 34, 24, 16, 9.0          # S = px per percentage point
def r(v): return round(v, 1)
end = TOP + ROW * len(rows)
out = ['<svg viewBox="0 0 340 204" role="img" aria-label="Bar chart of early school leavers aged 18 to 24 as a percentage: Italy 23.1 in 2004, 15.0 in 2014 and 8.2 in 2025; EU average 16.0 in 2004, 11.1 in 2014 and 9.1 in 2025.">']
out.append(f'<text class="tl" x="10" y="20">Early leavers, % of 18–24 year-olds</text>')
for t in (5, 10, 15, 20, 25):
    out.append(f'<line class="ax" x1="{r(X0 + t * S)}" y1="{end}" x2="{r(X0 + t * S)}" y2="{end + 4}"/>')
for t in (0, 5, 10, 15, 20, 25):
    out.append(f'<text class="ts tc" x="{r(X0 + t * S)}" y="{end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{end}" x2="{r(X0 + 25 * S)}" y2="{end}"/>')
right = 0
for i, (lab, v, k) in enumerate(rows):
    y = TOP + i * ROW
    w = r(v * S)
    cls = 'f1 s-acc' if k == 'it' else 'f2 s-acc sw2'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{lab}</text>')
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 13}">{v:.1f}</text>')
    right = max(right, X0 + w + 6 + 7 * 4)
out.append('</svg>')
print('\n'.join(out))
assert right <= 336, right
