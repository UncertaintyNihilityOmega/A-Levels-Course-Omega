"""Figures of bus.breakeven. py data/breakeven_fig.py prints the two SVG strings (paste into the chapter)."""
def fig(ymax, lines, pts, label, cap, xt, extra, yt):
    X = lambda q: 52 + q * .3
    Y = lambda d: 250 - d * 220 / ymax
    s = f'<figure class="fig small"><svg viewBox="0 0 388 292" role="img" aria-label="{label}"><path class="ax" d="M52 24V250H300"/>'
    for d in range(0, ymax + 1, yt): s += f'<path class="ln-m thin" d="M48 {Y(d):.1f}H52"/><text class="ts te" x="46" y="{Y(d)+4:.1f}">${d:,}</text>'
    for q in xt: s += f'<path class="ln-m thin" d="M{X(q):.0f} 250V254"/><text class="ts tc" x="{X(q):.0f}" y="267">{q}</text>'
    s += '<text class="tl" x="56" y="16">Costs and revenue ($)</text><text class="tl te" x="300" y="286">Output (candles a month)</text>'
    for cls, a, b, name in lines: s += f'<path class="{cls}" d="M52 {Y(a):.1f}L292 {Y(a+b*800):.1f}"/><text class="tl" x="298" y="{Y(a+b*800)+4:.1f}">{name}</text>'
    for q, d in pts: s += f'<path class="ln-m dash" d="M{X(q):.0f} {Y(d):.1f}V250"/><circle class="fi" cx="{X(q):.0f}" cy="{Y(d):.1f}" r="{4 if q < 600 else 0}"/>'
    return s.replace('<circle class="fi" cx="232" cy="85.0" r="0"/>', '') + extra + f'</svg><figcaption>{cap}</figcaption></figure>'
print(fig(16000, [('ln-m dash', 4800, 0, 'Fixed costs'), ('c2 sw2', 4800, 8, 'Total costs'), ('c1 sw2', 0, 20, 'Revenue')], [(400, 8000), (600, 12000)],
  'Break-even chart for Lamara Candles. Output from 0 to 800 candles across, dollars from 0 to 16,000 up. Fixed costs are flat at $4,800. Total costs rise from $4,800 to $11,200. Revenue rises from 0 to $16,000. Revenue and total costs cross at 400 candles and $8,000. The margin of safety runs from 400 to the planned output of 600.',
  "Lamara's break-even chart. Left of 400 candles total costs are above revenue; right of it revenue is above total costs. The gap between the two lines is the loss or the profit.", [0, 200, 400, 600, 800],
  '<text class="tb te" x="164" y="101">Break-even:</text><text class="tl te" x="164" y="117">400 candles</text><text class="tl tc" x="76" y="203">Loss</text><text class="tl tc" x="268" y="86">Profit</text>'
  '<path class="ln" d="M174 233H230M174 228V238M230 228V238"/><text class="tl" x="238" y="237">margin of safety</text>', 4000))
print(fig(20000, [('c2 sw2', 4800, 8, 'Total costs'), ('ln-m dash', 0, 20, 'Revenue, $20'), ('c1 sw2', 0, 23, 'Revenue, $23')], [(400, 8000), (320, 7360)],
  'Break-even chart with two revenue lines and one total cost line. At a price of $20 revenue meets total costs at 400 candles. At $23 the revenue line is steeper and meets total costs at 320 candles.',
  'A higher price makes the revenue line steeper, so it meets the same total cost line sooner: the new break-even point is at 320 candles, the old one at 400.', [0, 320, 400, 600, 800],
  '<text class="tl te" x="142" y="156">new</text><text class="tl" x="180" y="184">old</text>', 5000))
