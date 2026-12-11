# data/ita.w.pantaloni-figs.py: prints the character map of ita.w.pantaloni and checks every coordinate.
# Run: py data/ita.w.pantaloni-figs.py   (the chapter holds a copy; checks/ita.w.pantaloni.py re-parses it)
import sys
sys.stdout.reconfigure(encoding='utf-8')

W = 340
AX, AY, AW, AH = 16, 34, 110, 28          # the Annetta box
GX, GW, GH = 100, 224, 80                   # group boxes: x, width, height
GY = [84, 178, 272]                         # group tops (gap 14)
H = GY[-1] + GH + 14
GROUPS = [
    ("In casa: l'ordine", ["il padre: violento, comanda", "la madre: giudica", "il fratello: protetto"]),
    ("Fuori: la libertà", ["Angelina: l'amica libera", "Nicola: ragazzo, poi marito", "una libertà breve"]),
    ("Gli zii: la trappola", ["zia Vannina: l'alleata", "zio Vincenzino: il pericolo", "la denuncia alla polizia"]),
]
SPX = AX + AW // 2                           # the spine

out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Character map of Volevo i pantaloni. Annetta, at the top left, is joined by a vertical line to three boxes. In the home, the order: the father is violent and commands, the mother judges, the brother is protected. Outside, freedom: Angelina is the free friend, Nicola is the boy and later the husband, a brief freedom. The aunt and uncle, the trap: zia Vannina is the ally, zio Vincenzino is the danger, and Annetta reports him to the police.">']
out.append('<text class="tl" x="16" y="20">I personaggi di Volevo i pantaloni</text>')
out.append(f'<rect class="fm s-acc sw2" x="{AX}" y="{AY}" width="{AW}" height="{AH}"/>')
out.append(f'<text class="tl tc" x="{AX + AW // 2}" y="{AY + 19}">Annetta</text>')
out.append(f'<line class="ln" x1="{SPX}" y1="{AY + AH}" x2="{SPX}" y2="{GY[-1] + GH // 2}"/>')
texts = []
for y, (head, lines) in zip(GY, GROUPS):
    out.append(f'<line class="ln" x1="{SPX}" y1="{y + GH // 2}" x2="{GX}" y2="{y + GH // 2}"/>')
    out.append(f'<rect class="fm s-acc sw2" x="{GX}" y="{y}" width="{GW}" height="{GH}"/>')
    out.append(f'<text class="tl tb" x="{GX + 12}" y="{y + 20}">{head}</text>')
    texts.append((head, GX + 12, y + 20))
    for k, t in enumerate(lines):
        yy = y + 38 + 16 * k
        out.append(f'<text class="tl" x="{GX + 12}" y="{yy}">{t}</text>')
        texts.append((t, GX + 12, yy))
out.append('</svg>')
for t, x, y in texts:
    assert x + 7.4 * len(t) <= GX + GW - 6, ('text wider than its box', t)
    assert y <= max(g for g in GY) + GH - 6
for g in GY:                                  # every text baseline stays inside its box
    inside = [(t, y) for t, x, y in texts if g < y <= g + GH]
    assert len(inside) == 4 and max(y for _, y in inside) <= g + GH - 6, inside
assert GX - SPX >= 20 and AY + AH + 6 <= GY[0]
assert 7 * len("I personaggi di Volevo i pantaloni") + 16 <= W - 4
print('\n'.join(out))
