# data/ita.t1.work-figs.py: prints the SVG of the employment-rate bar chart in ita.t1.work.
# Source: Eurostat, datasets lfsi_emp_a (Italy, EU) and lfst_r_lfe2emprt (regions), employment rate 20-64, 2025.
import sys
sys.stdout.reconfigure(encoding='utf-8')
rows = [("Italy, men", 77.1, "ref"), ("Bolzano, women", 74.3, "reg"), ("EU, women", 71.3, "reg"),
        ("Lombardia, women", 66.9, "reg"), ("Italy, women", 58.0, "it"), ("Calabria, women", 37.7, "reg"),
        ("Sicilia, women", 37.5, "reg"), ("Campania, women", 36.8, "reg")]
X0, TOP, ROW, BH, S = 108, 34, 24, 16, 2.4         # S = px per percentage point
def r(v): return round(v, 1)
end = TOP + ROW * len(rows)
out = ['<svg viewBox="0 0 340 252" role="img" aria-label="Bar chart of employment rates of 20 to 64 year-olds in 2025, in percent: Italian men 77.1, women in Bolzano 74.3, women in the EU 71.3, women in Lombardia 66.9, Italian women 58.0, women in Calabria 37.7, Sicilia 37.5 and Campania 36.8.">']
out.append(f'<text class="tl" x="10" y="20">Employment rate, % of 20–64 year-olds</text>')
for t in (20, 40, 60, 80):
    out.append(f'<line class="ax" x1="{r(X0 + t * S)}" y1="{end}" x2="{r(X0 + t * S)}" y2="{end + 4}"/>')
for t in (0, 20, 40, 60, 80):
    out.append(f'<text class="ts tc" x="{r(X0 + t * S)}" y="{end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{end}" x2="{r(X0 + 80 * S)}" y2="{end}"/>')
right = 0
for i, (lab, v, k) in enumerate(rows):
    y = TOP + i * ROW
    w = r(v * S)
    cls = 'f2 s-acc sw2' if k == 'it' else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{lab}</text>')
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 13}">{v:.1f}</text>')
    right = max(right, X0 + w + 6 + 7 * 4)
out.append('</svg>')
print('\n'.join(out))
assert right <= 336, right
