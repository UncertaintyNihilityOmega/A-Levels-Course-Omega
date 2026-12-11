# data/ita.t2.media-figs.py: prints the SVG of Italy's RSF World Press Freedom Index rank, 2020-2026, in ita.t2.media.
# Sources: RSF (2026 and 2025 ranks and scores, rsf.org/en/country/italy); Sky TG24 3 May 2021 (2021 and 2020: 41st);
# Il Fatto Quotidiano 3 May 2023 (2023: 41st; 17 places up, so 2022: 58th); Sky TG24 3 May 2024 (2024: 46th).
import sys
sys.stdout.reconfigure(encoding='utf-8')
ranks = [(2020, 41), (2021, 41), (2022, 58), (2023, 41), (2024, 46), (2025, 49), (2026, 56)]
X0, TOP, ROW, BH, PX = 50, 34, 28, 18, 2.5          # px per rank place
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(ranks)
out = ['<svg viewBox="0 0 340 %d" role="img" aria-label="Bar chart of Italy\'s rank in the Reporters Without Borders World Press Freedom Index out of 180 countries; a shorter bar is a better rank: 2020 41st, 2021 41st, 2022 58th, 2023 41st, 2024 46th, 2025 49th, 2026 56th.">' % (rows_end + 26)]
out.append(f'<text class="tl" x="{X0}" y="20">Rank out of 180 (lower is better)</text>')
for t in (20, 40, 60, 80):
    x = r(X0 + t * PX)
    out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
for t in (0, 20, 40, 60, 80):
    x = r(X0 + t * PX)
    out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 80 * PX)}" y2="{rows_end}"/>')
right = 0
for i, (yr, rk) in enumerate(ranks):
    y = TOP + i * ROW
    w = r(rk * PX)
    cls = 'f2 s-acc sw2' if yr == 2026 else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 13}">{yr}</text>')
    lab = f'{rk}th' if rk not in (41,) else '41st'
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 14}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right
assert ROW - BH >= 6
