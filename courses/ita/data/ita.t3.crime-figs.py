# data/ita.t3.crime-figs.py: prints the SVG timeline of the anti-mafia story in ita.t3.crime.
# Dates: law 646 of 13 Sep 1982 (Rognoni-La Torre); maxiprocesso 10 Feb 1986 - 16 Dec 1987; Capaci 23 May 1992, via D'Amelio 19 Jul 1992,
# decree-law 306 of 8 Jun 1992 (41-bis); Libera 25 Mar 1995; law 109 of 7 Mar 1996; law 20 of 8 Mar 2017 (21 March);
# arrest of Messina Denaro 16 Jan 2023 (he died 25 Sep 2023). Events are evenly spaced (not drawn to scale).
import sys
sys.stdout.reconfigure(encoding='utf-8')
EVENTS = [("1982", "Rognoni–La Torre law", "law 646: mafia association, art. 416-bis"),
          ("1986–87", "The maxiprocesso in Palermo", "10 Feb 1986 to 16 Dec 1987"),
          ("1992", "Falcone and Borsellino killed", "23 May and 19 July; 41-bis from 8 June"),
          ("1995", "Libera is founded", "25 March, by don Luigi Ciotti"),
          ("1996", "Law 109 on confiscated assets", "7 March: reuse for social purposes"),
          ("2017", "National day of memory", "21 March, by law 20 of 8 March"),
          ("2023", "Arrest of Messina Denaro", "16 January, after 30 years on the run")]
YX, DX, TX, TOP, ROW = 56, 66, 80, 40, 40
def build():
    h = TOP + ROW * (len(EVENTS) - 1) + 30
    label = "Timeline of the anti-mafia story, not to scale: " + "; ".join(f"{y} {a}" for y, a, b in EVENTS) + "."
    out = [f'<svg viewBox="0 0 340 {h}" role="img" aria-label="{label}">']
    out.append(f'<text class="tl" x="{YX - 46}" y="20">Anti-mafia timeline (not to scale)</text>')
    out.append(f'<line class="ln-m" x1="{DX}" y1="{TOP}" x2="{DX}" y2="{TOP + ROW * (len(EVENTS) - 1)}"/>')
    right = 0
    for i, (yr, a, b) in enumerate(EVENTS):
        y = TOP + i * ROW
        out.append(f'<circle class="f1 s-acc sw2" cx="{DX}" cy="{y}" r="5"/>')
        out.append(f'<text class="ts te" x="{YX}" y="{y + 4}">{yr}</text>')
        out.append(f'<text class="tl" x="{TX}" y="{y - 1}">{a}</text>')
        out.append(f'<text class="ts" x="{TX}" y="{y + 16}">{b}</text>')
        right = max(right, TX + 7 * len(a), TX + 6.2 * len(b))
    out.append('</svg>')
    assert right <= 336, right
    return '\n'.join(out)
if __name__ == '__main__':
    print(build())
