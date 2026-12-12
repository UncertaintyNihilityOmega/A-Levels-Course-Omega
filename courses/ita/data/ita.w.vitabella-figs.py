# data/ita.w.vitabella-figs.py: generates the structure figure of ita.w.vitabella (paste the printed SVG into the chapter)
# and asserts that every label sits inside its box and the arrows are clear of the labels.
W, H = 340, 330
boxes = [
    (40, ["Parte 1 · Arezzo, 1939", "commedia: Guido conquista Dora", "il cavallo; «Buongiorno principessa!»"]),
    (150, ["Parte 2 · il lager, 1944", "tragedia: il gioco per Giosuè", "il carro armato; la Barcarolle"]),
    (260, ["Finale · 1945", "la fine della guerra", "«Abbiamo vinto!»"]),
]
BH = 62
arrows = [(40 + BH, 150, "l'arresto"), (150 + BH, 260, "la liberazione")]
out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Structure of La vita è bella in three steps, from top to bottom. Part 1, Arezzo 1939, comedy: Guido wins Dora; the horse and Buongiorno principessa. An arrow labelled l\'arresto (the arrest) leads to Part 2, the camp 1944, tragedy: the game for Giosuè; the tank and the Barcarolle. An arrow labelled la liberazione (the liberation) leads to the finale, 1945: the end of the war and Abbiamo vinto.">',
       '<text class="tl" x="16" y="22">La struttura del film</text>']
for y, lines in boxes:
    out.append(f'<rect class="fm s-acc sw2" x="16" y="{y}" width="308" height="{BH}"/>')
    for i, t in enumerate(lines):
        yy = y + 18 + i * 18
        assert 7 * len(t) <= 296, t
        assert yy + 3 <= y + BH - 4
        out.append(f'<text class="tl tc" x="170" y="{yy}">{t}</text>')
for y0, y1, t in arrows:
    assert y1 - y0 >= 40
    out.append(f'<line class="ln" x1="170" y1="{y0}" x2="170" y2="{y1 - 3}" marker-end="url(#ah)"/>')
    xl = 180
    yl = (y0 + y1) // 2 + 4
    assert xl + 7 * len(t) <= W - 4 and yl - 10 > y0 + 4 and yl + 3 < y1 - 4
    out.append(f'<text class="tl" x="{xl}" y="{yl}">{t}</text>')
out.append('</svg>')
print("\n".join(out))
