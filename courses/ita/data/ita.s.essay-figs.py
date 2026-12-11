# data/ita.s.essay-figs.py: prints the two SVG figures of ita.s.essay (word plan and time plan for one 330-word essay).
# Run: py data/ita.s.essay-figs.py   (the chapter holds a copy; checks/ita.s.essay.py recomputes every number)
import sys
sys.stdout.reconfigure(encoding='utf-8')

def r(v): return round(v, 1)

def bars(title, aria, rows, scale, unit, x0=104, top=34, row=26, bh=18, width=340):
    """rows: (label, value). Horizontal bars; label right-aligned at x0-6; value label after the bar."""
    end = top + row * len(rows)
    out = [f'<svg viewBox="0 0 {width} {end + 22}" role="img" aria-label="{aria}">']
    out.append(f'<text class="tl" x="16" y="20">{title}</text>')
    out.append(f'<line class="ax" x1="{x0}" y1="{top - 6}" x2="{x0}" y2="{end}"/>')
    right = 0
    for i, (lab, v) in enumerate(rows):
        y = top + i * row
        w = r(v * scale)
        cls = 'f1 s-acc'
        out.append(f'<rect class="{cls}" x="{x0}" y="{y}" width="{w}" height="{bh}"/>')
        out.append(f'<text class="tl te" x="{x0 - 6}" y="{y + 14}">{lab}</text>')
        txt = f'{v} {unit}'
        out.append(f'<text class="tl" x="{r(x0 + w + 6)}" y="{y + 14}">{txt}</text>')
        right = max(right, x0 + w + 6 + 7 * len(txt))
        assert 7 * len(lab) <= x0 - 6 - 8, lab           # label fits left of the axis
    out.append('</svg>')
    assert right <= width - 4, right                      # nothing outside the viewBox
    assert row - bh >= 6                                  # gap between bars
    return '\n'.join(out)

WORDS = [('Introduction', 45), ('Paragraph 1', 80), ('Paragraph 2', 80), ('Paragraph 3', 80), ('Conclusion', 45)]
TIME = [('Plan', 10), ('Write', 45), ('Check', 10)]
assert sum(v for _, v in WORDS) == 330
assert sum(v for _, v in TIME) == 65
print(bars('Words in one 330-word essay',
           'Bar chart of a 330-word essay plan: introduction 45 words, three analytical paragraphs of 80 words each, conclusion 45 words.',
           WORDS, 2.0, 'words'))
print()
print(bars('Minutes for one essay',
           'Bar chart of 65 minutes for one essay: plan 10 minutes, write 45 minutes, check 10 minutes.',
           TIME, 3.4, 'min'))
