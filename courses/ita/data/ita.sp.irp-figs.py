# data/ita.sp.irp-figs.py: prints the SVG of the 2-minute presentation plan in ita.sp.irp.
# The word counts are those of the model presentation in the chapter (checked by checks/ita.sp.irp.py); seconds = words / 2 (about 120 words a minute).
import sys
sys.stdout.reconfigure(encoding='utf-8')
def r(v): return round(v, 1)
PARTS = [('1 Topic and the two sources', 73), ('2 Source 1: summary, reaction', 72), ('3 Source 2: summary, reaction', 66), ('4 Your own conclusion', 28)]
RATE = 2.0                  # words per second
X0, S = 22, 2.5             # x of 0:00; px per second (120 s = 300 px)
def secs(w): return w / RATE
def fig():
    out = ['<svg viewBox="0 0 340 236" role="img" aria-label="Plan of the two-minute presentation: part 1, the topic and the names of the two sources, about 73 words in the first 36 seconds; part 2, source 1 with a summary and a reaction, 72 words to about 1:12; part 3, source 2 with a summary and a reaction, 66 words to about 1:45; part 4, your own conclusion, 28 words to the 2:00 limit. Total 239 words.">']
    t = 0.0
    for i, (lab, w) in enumerate(PARTS):
        ly = 22 + i * 46
        d = secs(w)
        out.append(f'<text class="tl" x="{X0}" y="{ly}">{lab} · {w} words</text>')
        out.append(f'<rect class="{"f1 s-acc" if i % 2 == 0 else "f2 s-acc sw2"}" x="{r(X0 + t * S)}" y="{ly + 6}" width="{r(d * S)}" height="18"/>')
        t += d
    assert t <= 120, t
    ay = 22 + 4 * 46 - 6
    out.append(f'<line class="ax" x1="{X0}" y1="{ay}" x2="{r(X0 + 120 * S)}" y2="{ay}"/>')
    for s in (0, 30, 60, 90, 120):
        x = r(X0 + s * S)
        out.append(f'<line class="ax" x1="{x}" y1="{ay}" x2="{x}" y2="{ay + 4}"/>')
        out.append(f'<text class="ts tc" x="{x}" y="{ay + 16}">{s // 60}:{s % 60:02d}</text>')
    out.append('</svg>')
    return '\n'.join(out)
if __name__ == '__main__':
    print(fig())
