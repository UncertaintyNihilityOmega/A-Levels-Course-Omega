# data/ita_t4_timefig.py: shared builder for the vertical timeline figures of the Theme 4 chapters (P12).
# build(title, aria, rows) returns the SVG text; every coordinate is computed here, so the checks files can rebuild it.
# rows = [(date text, label, highlight)]
W_VB = 340
X_DATE = 78      # right edge of the date column (text-anchor end)
X_LINE = 88      # the vertical line and the markers
X_LABEL = 100    # left edge of the labels
TOP = 40
ROW = 24
CH_DATE = 6.2    # about px per character of a 'ts' label
CH_LABEL = 7.0   # about px per character of a 'tl' label


def r(v):
    return round(v, 1)


def build(title, aria, rows):
    n = len(rows)
    height = TOP + ROW * (n - 1) + 28
    out = [f'<svg viewBox="0 0 {W_VB} {height}" role="img" aria-label="{aria}">']
    out.append(f'<text class="tl" x="10" y="20">{title}</text>')
    y_first = TOP
    y_last = TOP + ROW * (n - 1)
    out.append(f'<line class="ax" x1="{X_LINE}" y1="{y_first - 12}" x2="{X_LINE}" y2="{y_last + 12}"/>')
    for i, (date, label, hi) in enumerate(rows):
        y = TOP + ROW * i
        assert len(date) * CH_DATE <= X_DATE - 4, ("date too wide", date)
        assert X_LABEL + len(label) * CH_LABEL <= W_VB - 4, ("label too wide", label)
        cls = 'f2 s-acc sw2' if hi else 'f1 s-acc'
        rad = 5 if hi else 4
        out.append(f'<circle class="{cls}" cx="{X_LINE}" cy="{y}" r="{rad}"/>')
        out.append(f'<text class="ts te" x="{X_DATE}" y="{y + 4}">{date}</text>')
        out.append(f'<text class="tl" x="{X_LABEL}" y="{y + 5}">{label}</text>')
    # label boxes (13 px tall) of neighbouring rows must stay 4 px apart
    assert ROW - 13 >= 4
    out.append('</svg>')
    return '\n'.join(out)
