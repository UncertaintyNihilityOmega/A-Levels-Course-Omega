"""data/lat_scan_figs.py: prints the two SVG figures of lat.s.scansion (the hexameter and the pentameter), after checking that every label fits its box.
Two rows of three feet in a 340-wide viewBox, so that the labels stay readable on a phone.
  py data/lat_scan_figs.py        (paste the output into the chapter; the check compares the chapter's figures with these)"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
CW = 7          # a 13 px label is about 7 px wide per character
ROW = 146       # height of one row of feet: box, syllables, marks
def label_ok(txt, w): assert len(txt) * CW <= w - 10, f'label too wide for its box: {txt!r} {len(txt) * CW} > {w - 10}'

def fig(feet, aria, cap, bar=None):
    """feet: six of (x, w, [text lines], syllables, marks), three to a row; bar: x of the heavy bar that ends the first row"""
    out = [f'<figure class="fig small"><svg viewBox="0 0 340 {2 * ROW - 8}" role="img" aria-label="{aria}">']
    for i, (x, w, lines, syl, marks) in enumerate(feet):
        y, c = 8 + ROW * (i // 3), f'{x + w / 2:g}'
        out.append(f'<rect class="f1 s-acc sw2" x="{x}" y="{y}" width="{w}" height="64" rx="6"/>')
        for dy, t in [(18, lines[0]), (35, lines[1]), (52, lines[2]), (94, syl), (118, marks)]:
            label_ok(t, w); out.append(f'<text class="tl" x="{c}" y="{y + dy}" text-anchor="middle">{t}</text>')
        out.append(f'<path class="ln-m thin dash" d="M{c} {y + 66} V{y + 80}"/>')
    if bar is not None: out.append(f'<path class="ln thick" d="M{bar} 2 V132"/>')
    out.append(f'</svg><figcaption>{cap}</figcaption></figure>')
    return '\n'.join(out)

D, S = '– ˘ ˘', '– –'
X = [(8, 102), (119, 102), (230, 102)]
F1 = fig([(*X[0], ['foot 1', D, 'or – –'], 'ar ma vi', D), (*X[1], ['foot 2', D, 'or – –'], 'rum que ca', D), (*X[2], ['foot 3', D, 'or – –'], 'nō Trō', S),
          (*X[0], ['foot 4', D, 'or – –'], 'iae quī', S), (*X[1], ['foot 5', D, 'usually'], 'prī mus ab', D), (*X[2], ['foot 6', '– ×', 'last two'], 'ō ris', '– ×')],
         'The pattern of a hexameter: six boxes in two rows, feet 1 to 3 above feet 4 to 6. Feet 1 to 4 are a long syllable followed by two short ones or by one long one. Foot 5 is nearly always long, short, short. Foot 6 is long and then either. Below the boxes, the line arma virumque cano Troiae qui primus ab oris is cut into syllables: ar ma vi, rum que ca, no Tro, iae qui, pri mus ab, o ris, and marked long short short, long short short, long long, long long, long short short, long either.',
         'The six feet of a hexameter, read along the top row and then the bottom row. Each box is the pattern. Under it is that foot of the first line of the Aeneid, cut into syllables, and how each syllable counts.')
F2 = fig([(*X[0], ['foot 1', D, 'or – –'], 'tem po ra', D), (*X[1], ['foot 2', D, 'or – –'], 'sī fu e', D), (230, 66, ['foot 3', '–', 'long'], 'rint', '–'),
          (*X[0], ['foot 4', D, 'always'], 'nū bi la', D), (*X[1], ['foot 5', D, 'always'], 'sō lus e', D), (230, 66, ['foot 6', '×', 'last'], 'ris', '×')],
         'The pattern of a pentameter: six boxes in two rows, one row for each half of the line. Feet 1 and 2 are long short short or long long. Foot 3 is one long syllable, and a heavy bar after it marks the word break in the middle of the line. Feet 4 and 5 are always long short short. Foot 6 is the last syllable, marked with a cross. Below the boxes, the line tempora si fuerint nubila solus eris is cut into syllables: tem po ra, si fu e, rint, nu bi la, so lus e, ris.',
         'The pentameter is two halves, one to a row: two feet and a long syllable, then a break (the heavy bar), then two dactyls and a last syllable. Under the boxes is a line of Ovid.', bar=310)
if __name__ == '__main__':
    print(F1); print(); print(F2)
