# data/ita.t4.liberation-figs.py: prints the SVG timeline (1943-1945) of ita.t4.liberation. Events are evenly spaced (not to scale).
# Dates: Sicily landing 10 Jul 1943; Grand Council vote 24-25 Jul 1943; armistice signed 3 Sep, announced 8 Sep 1943 (Cassibile);
# CLN founded in Rome 9 Sep 1943; RSI at Salo 23 Sep 1943; Four Days of Naples 27-30 Sep 1943; Fosse Ardeatine 24 Mar 1944;
# Rome liberated 4 Jun 1944; CLNAI insurrection 25 Apr 1945; Mussolini shot 28 Apr 1945; Caserta surrender signed 29 Apr, effective 2 May 1945.
import sys
sys.stdout.reconfigure(encoding='utf-8')
EVENTS = [("10 Jul 1943", "Allies land in Sicily", "Operation Husky"),
          ("25 Jul 1943", "Mussolini voted out, arrested", "Grand Council, night of 24–25 July"),
          ("8 Sep 1943", "Armistice announced", "signed on 3 September at Cassibile"),
          ("9 Sep 1943", "The CLN is founded", "Rome, six anti-Fascist parties"),
          ("23 Sep 1943", "Italian Social Republic (Salò)", "Mussolini, freed on 12 September"),
          ("27–30 Sep 1943", "Four Days of Naples", "Naples rises against the Germans"),
          ("24 Mar 1944", "Fosse Ardeatine massacre", "335 men killed near Rome"),
          ("4 Jun 1944", "Rome is liberated", "by the Allied Fifth Army"),
          ("25 Apr 1945", "Insurrection in the North", "now the Liberation Day"),
          ("28 Apr 1945", "Mussolini is shot", "captured at Dongo on 27 April"),
          ("2 May 1945", "The war in Italy ends", "German surrender signed 29 April")]
YX, DX, TX, TOP, ROW = 96, 106, 120, 40, 40
def build():
    h = TOP + ROW * (len(EVENTS) - 1) + 30
    label = "Timeline of 1943 to 1945, not to scale: " + "; ".join(f"{y}, {a}" for y, a, b in EVENTS) + "."
    out = [f'<svg viewBox="0 0 340 {h}" role="img" aria-label="{label}">']
    out.append('<text class="tl" x="6" y="20">Liberation timeline (not to scale)</text>')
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
