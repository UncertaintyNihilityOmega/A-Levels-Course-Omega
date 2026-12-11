# data/ita.t3.northsouth-figs.py: prints the two SVG figures of ita.t3.northsouth.
# Figure 1: GDP per head 2024 by area (ISTAT, Conti economici territoriali 2022-2024, 22 Dec 2025), thousand euro.
# Figure 2: three rates, Mezzogiorno and North, same 0-80 per cent scale:
#   employment rate 20-64, 2025 (ISTAT, BES 2026: 54.2 and 75.3); NEET 15-29 (ISTAT annual report 2026: 20.2 and 8.7);
#   early school leavers 18-24, 2025 (ISTAT, Livelli di istruzione e ritorni occupazionali 2025: 10.1 and 6.9).
# Usage: py data/ita.t3.northsouth-figs.py 1   or   ... 2
import sys
sys.stdout.reconfigure(encoding='utf-8')
def r(v): return round(v, 1)

GDP = [("Nord-ovest", 46.1), ("Nord-est", 43.6), ("Centro", 40.0), ("Mezzogiorno", 24.8)]
RATES = [("Employment rate, ages 20–64 (2025)", [("Mezzogiorno", 54.2), ("Nord", 75.3)]),
         ("NEET, ages 15–29 (ISTAT annual report 2026)", [("Mezzogiorno", 20.2), ("Nord", 8.7)]),
         ("Early school leavers, 18–24 (2025)", [("Mezzogiorno", 10.1), ("Nord", 6.9)])]

def fig1():
    X0, TOP, ROW, BH, SC = 92, 40, 30, 20, 4.4       # px per thousand euro
    rows_end = TOP + ROW * len(GDP)
    out = ['<svg viewBox="0 0 340 %d" role="img" aria-label="Bar chart of GDP per head in 2024 by area of Italy, in thousand euro: Nord-ovest 46.1, Nord-est 43.6, Centro 40.0, Mezzogiorno 24.8.">' % (rows_end + 30)]
    out.append(f'<text class="tl" x="{X0}" y="20">GDP per head, 2024 (thousand euro)</text>')
    for t in (10, 20, 30, 40, 50):
        x = r(X0 + t * SC)
        out.append(f'<line class="ax" x1="{x}" y1="{rows_end}" x2="{x}" y2="{rows_end + 4}"/>')
    for t in (0, 10, 20, 30, 40, 50):
        x = r(X0 + t * SC)
        out.append(f'<text class="ts tc" x="{x}" y="{rows_end + 16}">{t}</text>')
    out.append(f'<line class="ax" x1="{X0}" y1="{TOP - 6}" x2="{X0}" y2="{rows_end}"/>')
    out.append(f'<line class="ax" x1="{X0}" y1="{rows_end}" x2="{r(X0 + 50 * SC)}" y2="{rows_end}"/>')
    right = 0
    for i, (name, v) in enumerate(GDP):
        y = TOP + i * ROW
        w = r(v * SC)
        cls = 'f2 s-acc sw2' if name == "Mezzogiorno" else 'f1 s-acc'
        out.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
        out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 14}">{name}</text>')
        lab = f'{v:.1f}'
        out.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 15}">{lab}</text>')
        right = max(right, X0 + w + 6 + 7 * len(lab))
    out.append('</svg>')
    assert right <= 336
    return '\n'.join(out)

def fig2():
    X0, SC = 84, 2.5                                   # px per percentage point
    top, BH, GAP, GROUP = 34, 18, 6, 26
    out = []
    y = top
    body = []
    right = 0
    for title, bars in RATES:
        body.append(f'<text class="tl" x="10" y="{y + 11}">{title}</text>')
        y += 20
        body.append(f'<line class="ax" x1="{X0}" y1="{y - 2}" x2="{X0}" y2="{y + 2 * BH + GAP + 2}"/>')
        for name, v in bars:
            w = r(v * SC)
            cls = 'f2 s-acc sw2' if name == "Mezzogiorno" else 'f1 s-acc'
            body.append(f'<rect class="{cls}" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
            body.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 13}">{name}</text>')
            lab = f'{v:.1f}%'
            body.append(f'<text class="tl" x="{r(X0 + w + 6)}" y="{y + 14}">{lab}</text>')
            right = max(right, X0 + w + 6 + 7 * len(lab))
            y += BH + GAP
        y += GROUP - GAP
    end = y - GROUP + GAP
    out.append('<svg viewBox="0 0 340 %d" role="img" aria-label="Bar chart comparing the Mezzogiorno with the North on three rates, same scale 0 to 80 per cent: employment rate 54.2 against 75.3; young people neither in work nor in education 20.2 against 8.7; early school leavers 10.1 against 6.9.">' % (end + 30))
    out.append(f'<text class="tl" x="10" y="20">Mezzogiorno and North on one scale (per cent)</text>')
    for t in (20, 40, 60, 80):
        x = r(X0 + t * SC)
        out.append(f'<line class="ax" x1="{x}" y1="{end}" x2="{x}" y2="{end + 4}"/>')
    for t in (0, 20, 40, 60, 80):
        x = r(X0 + t * SC)
        out.append(f'<text class="ts tc" x="{x}" y="{end + 16}">{t}</text>')
    out.append(f'<line class="ax" x1="{X0}" y1="{end}" x2="{r(X0 + 80 * SC)}" y2="{end}"/>')
    out += body
    out.append('</svg>')
    assert right <= 336, right
    return '\n'.join(out)

if __name__ == '__main__':
    print(fig1() if sys.argv[1:] == ['1'] else fig2())
