# data/ita.t2.festivals-figs.py: prints the SVG of Italy's UNESCO intangible heritage elements (running total by year of inscription).
# Source: UNESCO, ich.unesco.org, Italy's page (Representative List and Register of Good Safeguarding Practices), December 2026.
import sys
sys.stdout.reconfigure(encoding='utf-8')
added = [(2008, 2), (2012, 1), (2013, 2), (2014, 1), (2017, 1), (2019, 2), (2020, 2), (2021, 2), (2022, 2), (2023, 2), (2024, 2), (2025, 1), (2026, 2)]
total, run = 0, []
for y, k in added:
    total += k
    run.append((y, total))
assert total == 22
X0, TOP, ROW, BH, PXE = 50, 34, 22, 14, 200 / 24      # px per element
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(run)
out = ['<svg viewBox="0 0 340 %d" role="img" aria-label="Bar chart of the running total of Italian elements on the UNESCO intangible cultural heritage lists by year of inscription: 2008 2, 2012 3, 2013 5, 2014 6, 2017 7, 2019 9, 2020 11, 2021 13, 2022 15, 2023 17, 2024 19, 2025 20, 2026 22.">' % (rows_end + 26)]
out.append(f'<text class="tl" x="{X0}" y="20">Elements on the lists (running total)</text>')
for t in (5, 10, 15, 20):
    x = r(X0 + t * PXE)
    out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
for t in (0, 5, 10, 15, 20):
    x = r(X0 + t * PXE)
    out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 24 * PXE)}" y2="{rows_end}"/>')
right = 0
for i, (yr, tot) in enumerate(run):
    y = TOP + i * ROW
    w = r(tot * PXE)
    cls = 'f2 s-acc sw2' if yr == 2026 else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 11}">{yr}</text>')
    lab = str(tot)
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 12}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right
assert ROW - BH >= 6
