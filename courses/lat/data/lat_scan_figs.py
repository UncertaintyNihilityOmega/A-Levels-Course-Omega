"""data/lat_scan_figs.py: prints the two SVG figures of lat.s.scansion (the hexameter and the pentameter), after checking that every label fits its box.
  py data/lat_scan_figs.py        (paste the output into the chapter; the check compares the chapter's figures with these)"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
CW = 7          # a 13 px label is about 7 px wide per character
def label_ok(txt, w): assert len(txt) * CW <= w - 10, f'label too wide for its box: {txt!r} {len(txt) * CW} > {w - 10}'

def fig(boxes, rows, vb_w, vb_h, aria, cap, bar_after=None):
    """boxes: list of (x, w, [text lines]); rows: [(y_text, [text per box]), ...]"""
    out = [f'<figure class="fig"><svg viewBox="0 0 {vb_w} {vb_h}" role="img" aria-label="{aria}">']
    for i, (x, w, lines) in enumerate(boxes):
        out.append(f'<rect class="f1 s-acc sw2" x="{x}" y="22" width="{w}" height="64" rx="6"/>')
        for j, t in enumerate(lines):
            label_ok(t, w); out.append(f'<text class="tl" x="{x + w / 2:g}" y="{40 + 17 * j}" text-anchor="middle">{t}</text>')
    for y, texts in rows:
        for (x, w, _), t in zip(boxes, texts):
            label_ok(t, w); out.append(f'<text class="tl" x="{x + w / 2:g}" y="{y}" text-anchor="middle">{t}</text>')
            out.append(f'<path class="ln-m thin dash" d="M{x + w / 2:g} {88} V{rows[0][0] - 16}"/>') if y == rows[0][0] else None
    if bar_after is not None:
        x = bar_after; out.append(f'<path class="ln thick" d="M{x} 14 V94"/>')
    out.append(f'</svg><figcaption>{cap}</figcaption></figure>')
    return '\n'.join(o for o in out if o)

# hexameter: six boxes of 96, gap 8
hx = [(8 + i * 104, 96) for i in range(6)]
boxes = [(x, w, t) for (x, w), t in zip(hx, [['foot 1', '– ˘ ˘', 'or – –'], ['foot 2', '– ˘ ˘', 'or – –'], ['foot 3', '– ˘ ˘', 'or – –'], ['foot 4', '– ˘ ˘', 'or – –'], ['foot 5', '– ˘ ˘', 'usually'], ['foot 6', '– ×', 'last two']])]
rows = [(120, ['ar ma vi', 'rum que ca', 'nō Trō', 'iae quī', 'pri mus ab', 'ō ris']), (146, ['– ˘ ˘', '– ˘ ˘', '– –', '– –', '– ˘ ˘', '– ×'])]
F1 = fig(boxes, rows, 640, 164,
         'The pattern of a hexameter: six boxes, foot 1 to foot 6. Feet 1 to 4 are a long syllable followed by two short ones or by one long one. Foot 5 is nearly always long, short, short. Foot 6 is long and then either. Below the boxes, the line arma virumque cano Troiae qui primus ab oris is cut into syllables: ar ma vi, rum que ca, no Tro, iae qui, pri mus ab, o ris, and marked long short short, long short short, long long, long long, long short short, long either.',
         'The six feet of a hexameter. The top row is the pattern, the middle row is the first line of the Aeneid cut into syllables, and the bottom row says how each syllable counts.')
# pentameter: feet 1, 2 (96), the long syllable (60), a gap, feet 4, 5 (96), the last syllable (60)
px = [(8, 96), (112, 96), (216, 60), (308, 96), (412, 96), (516, 60)]
boxes2 = [(x, w, t) for (x, w), t in zip(px, [['foot 1', '– ˘ ˘', 'or – –'], ['foot 2', '– ˘ ˘', 'or – –'], ['foot 3', '–', 'long'], ['foot 4', '– ˘ ˘', 'always'], ['foot 5', '– ˘ ˘', 'always'], ['foot 6', '×', 'last']])]
rows2 = [(120, ['tem po ra', 'sī fu e', 'rint', 'nū bi la', 'sō lus e', 'ris']), (146, ['– ˘ ˘', '– ˘ ˘', '–', '– ˘ ˘', '– ˘ ˘', '×'])]
F2 = fig(boxes2, rows2, 584, 164,
         'The pattern of a pentameter: six boxes. Feet 1 and 2 are long short short or long long. Foot 3 is one long syllable, and a heavy bar after it marks the word break in the middle of the line. Feet 4 and 5 are always long short short. Foot 6 is the last syllable, marked with a cross. Below the boxes, the line tempora si fuerint nubila solus eris is cut into syllables: tem po ra, si fu e, rint, nu bi la, so lus e, ris.',
         'The pentameter is two halves: two feet and a long syllable, then a break, then two dactyls and a last syllable. The middle row is a line of Ovid.', bar_after=292)
if __name__ == '__main__':
    print(F1); print(); print(F2)
