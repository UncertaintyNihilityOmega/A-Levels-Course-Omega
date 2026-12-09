# data/ita.overview-figs.py: prints the SVG of the weighting chart in ita.overview (FACTS.md: papers and AOs).
import sys
sys.stdout.reconfigure(encoding='utf-8')
X0, ROW, BH, PX = 50, 24, 16, 4          # px per percent
def r(v): return round(v, 1)
papers = [("Paper 1", 40, "80 marks"), ("Paper 2", 30, "120 marks"), ("Paper 3", 30, "72 marks")]
aos = [("AO1", 20, ""), ("AO2", 30, ""), ("AO3", 30, ""), ("AO4", 20, "")]
T1, T2 = 32, 140
out = ['<svg viewBox="0 0 340 250" role="img" aria-label="Two bar charts. Weight of each paper in the A Level: Paper 1 40 percent (80 marks), Paper 2 30 percent (120 marks), Paper 3 30 percent (72 marks). Weight of each assessment objective: AO1 20 percent, AO2 30 percent, AO3 30 percent, AO4 20 percent.">']
def block(title, ty, top, rows):
    out.append(f'<text class="tl" x="{X0}" y="{ty}">{title}</text>')
    end = top + ROW * len(rows) - (ROW - BH)
    out.append(f'<line class="ax" x1="{X0}" y1="{top - 4}" x2="{X0}" y2="{end + 4}"/>')
    for i, (name, pc, extra) in enumerate(rows):
        y = top + i * ROW
        w = pc * PX
        out.append(f'<rect class="f1 s-acc" x="{X0}" y="{y}" width="{w}" height="{BH}"/>')
        out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 12}">{name}</text>')
        lab = f'{pc}%' + (f' · {extra}' if extra else '')
        out.append(f'<text class="tl" x="{X0 + w + 6}" y="{y + 13}">{lab}</text>')
        assert X0 + w + 6 + 7 * len(lab) <= 336, lab
block("Weight of each paper", 20, T1, papers)
block("Weight of each assessment objective", T2 - 12, T2, aos)
out.append('</svg>')
print('\n'.join(out))
