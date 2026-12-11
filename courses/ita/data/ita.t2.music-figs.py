# data/ita.t2.music-figs.py: prints the SVG of the Sanremo 2026 audience bar chart in ita.t2.music.
# Source: Il Fatto Quotidiano, 1 March 2026, Auditel total audience on Rai 1 (viewers and share by evening).
import sys
sys.stdout.reconfigure(encoding='utf-8')
nights = [("24 Feb", 9_600_000, 58.0), ("25 Feb", 9_053_000, 59.5), ("26 Feb", 9_336_000, 60.3),
          ("27 Feb", 10_789_000, 65.6), ("28 Feb", 11_022_000, 68.8)]
X0, TOP, ROW, BH, PXM = 50, 34, 28, 18, 200 / 12      # px per million viewers
def r(v): return round(v, 1)
rows_end = TOP + ROW * len(nights)
out = ['<svg viewBox="0 0 340 %d" role="img" aria-label="Bar chart of the Sanremo 2026 television audience on Rai 1 by evening, in millions of viewers and percentage share: 24 February 9.6 million, 58.0 percent; 25 February 9.1 million, 59.5 percent; 26 February 9.3 million, 60.3 percent; 27 February 10.8 million, 65.6 percent; 28 February, the final, 11.0 million, 68.8 percent.">' % (rows_end + 26)]
out.append(f'<text class="tl" x="{X0}" y="20">Viewers (millions) and share</text>')
for t in (4, 8, 12):
    x = r(X0 + t * PXM)
    out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
for t in (0, 4, 8, 12):
    x = r(X0 + t * PXM)
    out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t}</text>')
out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 12 * PXM)}" y2="{rows_end}"/>')
right = 0
for i, (d, v, s) in enumerate(nights):
    y = TOP + i * ROW
    w = r(v / 1e6 * PXM)
    cls = 'f2 s-acc sw2' if i == len(nights) - 1 else 'f1 s-acc'
    out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
    out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 13}">{d}</text>')
    lab = f'{v/1e6:.1f} · {s:.1f}%'
    out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 14}">{lab}</text>')
    right = max(right, X0 + w + 6 + 7 * len(lab))
out.append('</svg>')
print('\n'.join(out))
assert right <= 340 - 4, right
assert ROW - BH >= 6
