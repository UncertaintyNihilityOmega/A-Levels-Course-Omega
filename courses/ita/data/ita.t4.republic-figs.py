# data/ita.t4.republic-figs.py: prints the two SVG figures of ita.t4.republic.
#   timeline   : 1946-1957 events, evenly spaced (not to scale).
#   employment : employed people by sector, 1951 and 1961 (census figures: shares 42.2/32.1/25.7 and 29.0/40.4/30.6 %;
#                millions 8.261/6.290/5.026 and 5.657/7.886/5.976, summarised in the University of Turin handout "Il miracolo economico italiano").
# Dates: referendum 2-3 Jun 1946; Cassation 18 Jun 1946; De Nicola 28 Jun 1946; Constitution approved 22 Dec 1947, in force 1 Jan 1948;
# elections 18 Apr 1948; ERP law 3 Apr 1948; NATO 4 Apr 1949; Schuman 9 May 1950; Treaty of Paris 18 Apr 1951 (in force 23 Jul 1952);
# Treaties of Rome 25 Mar 1957 (in force 1 Jan 1958).
import sys
sys.stdout.reconfigure(encoding='utf-8')
EVENTS = [("2 Jun 1946", "Referendum: Republic wins", "and the Constituent Assembly"),
          ("22 Dec 1947", "The Constitution is approved", "453 votes to 62"),
          ("3 Apr 1948", "Marshall Plan law signed", "Italy receives about $1.2 billion"),
          ("18 Apr 1948", "General election", "Christian Democrats win 48.5%"),
          ("4 Apr 1949", "Italy joins NATO", "founding member, Washington"),
          ("1950", "Land reform and Southern Fund", "Cassa per il Mezzogiorno"),
          ("18 Apr 1951", "Treaty of Paris: the ECSC", "six founding states sign"),
          ("25 Mar 1957", "Treaties of Rome: EEC, Euratom", "in force on 1 January 1958")]
YX, DX, TX, TOP, ROW = 96, 106, 120, 40, 40
def timeline():
    h = TOP + ROW * (len(EVENTS) - 1) + 30
    label = "Timeline of 1946 to 1963, not to scale: " + "; ".join(f"{y}, {a}" for y, a, b in EVENTS) + "."
    out = [f'<svg viewBox="0 0 340 {h}" role="img" aria-label="{label}">']
    out.append('<text class="tl" x="6" y="20">Republic timeline (not to scale)</text>')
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

# grouped horizontal bars: for each sector two bars (1951, 1961); scale 5 px per 1 percentage point
SECTORS = [("Agriculture", 42.2, 29.0), ("Industry", 32.1, 40.4), ("Services and other", 25.7, 30.6)]
X0, TOPB, BH, GAP, GROUP, SCALE = 124, 54, 16, 4, 62, 4.0
def employment():
    h = TOPB + GROUP * len(SECTORS) + 34
    out = [f'<svg viewBox="0 0 340 {h}" role="img" aria-label="Bar chart of the share of employed people by sector in Italy, 1951 and 1961. '
           f'Agriculture 42.2 per cent then 29.0; industry 32.1 then 40.4; services and other activities 25.7 then 30.6.">']
    out.append('<text class="tl" x="6" y="20">Share of jobs by sector (%)</text>')
    out.append(f'<rect class="f1 s-acc" x="{X0}" y="30" width="12" height="10"/>')
    out.append(f'<text class="ts" x="{X0 + 18}" y="39">1951</text>')
    out.append(f'<rect class="f2 s-acc sw2" x="{X0 + 66}" y="30" width="12" height="10"/>')
    out.append(f'<text class="ts" x="{X0 + 84}" y="39">1961</text>')
    out.append(f'<line class="ax" x1="{X0}" y1="{TOPB - 6}" x2="{X0}" y2="{TOPB + GROUP * len(SECTORS) - 10}"/>')
    right = 0
    for i, (name, a, b) in enumerate(SECTORS):
        y = TOPB + i * GROUP
        out.append(f'<text class="ts te" x="{X0 - 6}" y="{y + 24}">{name}</text>')
        wa, wb = round(a * SCALE, 1), round(b * SCALE, 1)
        out.append(f'<rect class="f1 s-acc" x="{X0}" y="{y}" width="{wa}" height="{BH}"/>')
        out.append(f'<text class="tl" x="{round(X0 + wa + 6, 1)}" y="{y + 13}">{a}</text>')
        out.append(f'<rect class="f2 s-acc sw2" x="{X0}" y="{y + BH + GAP}" width="{wb}" height="{BH}"/>')
        out.append(f'<text class="tl" x="{round(X0 + wb + 6, 1)}" y="{y + BH + GAP + 13}">{b}</text>')
        right = max(right, X0 + wa + 6 + 7 * len(str(a)), X0 + wb + 6 + 7 * len(str(b)))
    out.append('</svg>')
    assert right <= 336, right
    return '\n'.join(out)
if __name__ == '__main__':
    print(timeline() if len(sys.argv) < 2 or sys.argv[1] == 'timeline' else employment())
