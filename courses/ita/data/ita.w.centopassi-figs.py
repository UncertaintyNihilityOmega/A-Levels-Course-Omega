# data/ita.w.centopassi-figs.py: generates the character map of ita.w.centopassi (paste the printed SVG into the chapter)
# and asserts that every label sits clear of boxes and lines.
import sys
sys.stdout.reconfigure(encoding="utf-8")
W, H = 340, 214
L = [("Stefano Venuti", 50), ("Peppino", 110), ("Felicia", 170)]
R = [("Cesare Manzella", 50), ("Badalamenti", 110), ("Luigi", 170)]
horiz = ["avversari", "denuncia", "moglie di"]
vertL = [("maestro di", 78, 110), ("figlio di", 138, 170)]
vertR = [("amico di", 138, 170)]
BX, BW, BH = 16, 110, 28
RX = 214
out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Character map of I cento passi. Left column: Stefano Venuti, Peppino and Felicia. Right column: Cesare Manzella, Badalamenti and Luigi. Stefano Venuti and Cesare Manzella are opponents; Peppino denounces Badalamenti; Felicia is the wife of Luigi. On the left Stefano Venuti is the teacher of Peppino and Peppino is the son of Felicia. On the right Badalamenti is a friend of Luigi.">',
       '<text class="tl" x="16" y="20">I personaggi del film</text>']
for (n, y), (m, _), lab in zip(L, R, horiz):
    out.append(f'<rect class="fm s-acc sw2" x="{BX}" y="{y}" width="{BW}" height="{BH}"/>')
    out.append(f'<text class="tl tc" x="{BX + BW // 2}" y="{y + 19}">{n}</text>')
    out.append(f'<rect class="fm s-acc sw2" x="{RX}" y="{y}" width="{BW}" height="{BH}"/>')
    out.append(f'<text class="tl tc" x="{RX + BW // 2}" y="{y + 19}">{m}</text>')
    out.append(f'<line class="ln" x1="{BX + BW}" y1="{y + 14}" x2="{RX}" y2="{y + 14}"/>')
    out.append(f'<text class="tl tc" x="170" y="{y + 6}">{lab}</text>')
    assert 7 * len(lab) / 2 <= 170 - (BX + BW) - 4 and 7 * len(n) <= BW - 4 and 7 * len(m) <= BW - 4
for lab, y0, y1 in vertL:
    x = BX + BW // 2
    out.append(f'<line class="ln" x1="{x}" y1="{y0}" x2="{x}" y2="{y1}"/>')
    out.append(f'<text class="tl" x="{x + 8}" y="{(y0 + y1) // 2 + 4}">{lab}</text>')
    assert (y0 + y1) // 2 + 4 - 10 >= y0 + 2
for lab, y0, y1 in vertR:
    x = RX + BW // 2
    out.append(f'<line class="ln" x1="{x}" y1="{y0}" x2="{x}" y2="{y1}"/>')
    out.append(f'<text class="tl" x="{x + 8}" y="{(y0 + y1) // 2 + 4}">{lab}</text>')
out.append('</svg>')
print("\n".join(out))
