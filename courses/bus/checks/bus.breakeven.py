# checks/bus.breakeven.py: recomputes every number in the chapter
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'))
from buscheck import Chapter, eq, up, money, pct, num
c = Chapter('bus.breakeven')

# warm-up
eq('warm-up rolls', .40 * 3000, 1200); eq('warm-up lamps', 50 / 250 * 100, 20)

# Lamara Candles (LC): price 20, variable cost 8, fixed costs 4,800, plan 600, capacity 800
fc = 1900 + 2400 + 500; vc = 3.5 + 2.5 + 1.2 + .8; p = 20
eq('LC fixed', fc, 4800); eq('LC variable', vc, 8)
for q, rev, var, tc, pr in [(0, 0, 0, 4800, -4800), (200, 4000, 1600, 6400, -2400), (400, 8000, 3200, 8000, 0), (600, 12000, 4800, 9600, 2400), (800, 16000, 6400, 11200, 4800)]:
    eq(f'LC revenue {q}', p * q, rev); eq(f'LC variable {q}', vc * q, var); eq(f'LC total {q}', fc + vc * q, tc); eq(f'LC profit {q}', p * q - fc - vc * q, pr)
eq('LC be', up(fc / 12), 400); eq('LC mos %', round(200 / 600 * 100, 1), 33.3); c.has('33.3%')
eq('rent up', round(5000 / 12, 2), 416.67); eq('417', up(5000 / 12), 417); eq('416 short', 5000 - 416 * 12, 8); eq('417 over', 417 * 12 - 5000, 4)
eq('350 candles', 50 * 12, 600); eq('one shop', 600 - 250 < 400, True)
eq('target 3,600', (fc + 3600) / 12, 700)
eq('widget 2', 6000 / 12, 500); eq('widget 3', 4800 / 10, 480)
# price 23
eq('c 23', 23 - 8, 15); eq('be 23', fc / 15, 320); eq('mos 23', 520 - 320, 200); eq('mos% 23', round(200 / 520 * 100, 1), 38.5); eq('profit 23', 520 * 15 - fc, 3000)
eq('460 at 23', 460 * 15 - fc, 2100); eq('match', (fc + 2400) / 15, 480); c.has('38.5%', '$2,100')
eq('20 a working day', 400 / 20, 20); eq('hotel contribution', 16 - 8, 8)

# coffee cart, Sunbird Bikes, phone stands
eq('cart', up(1260 / (3.2 - 1.1)), 600); eq('cart slip', round(1260 / 2.2, 1), 572.7); eq('cart slip up', up(1260 / 2.2), 573)
eq('SB be', 4320 / 24, 180); eq('SB mos', 240 - 180, 60); eq('SB %', 60 / 240 * 100, 25)
eq('stands price', 15000 / 1000, 15); eq('stands vc', (11000 - 6000) / 1000, 5); eq('stands be', 6000 / 10, 600); eq('stands profit', 1000 * 10 - 6000, 4000)
eq('hair 25', 6000 / 20, 300); eq('hair 20', 6000 / 15, 400)

# Bako River Tours
eq('BRT be1', 36000 / 30, 1200); eq('BRT be2', 45000 / 30, 1500); eq('BRT profit1', 1500 * 30 - 36000, 9000); eq('BRT profit2', 1500 * 30 - 45000, 0); eq('BRT mos', 300 / 1500 * 100, 20)
avg = .7 * 30 + .3 * (36 - 15); eq('BRT avg', avg, 27.3); eq('BRT mixed', round(45000 / avg, 1), 1648.4); eq('BRT mixed up', up(45000 / avg), 1649); c.has('1,649', '1,648.4', '$27.30')
eq('BRT growth about 10%', round((1650 / 1500 - 1) * 100), 10); eq('about 150 more', 1649 - 1500 > 145, True)

# spot the error
eq('tutor', round(2100 / 9, 2), 233.33); eq('tutor 233', 233 * 9, 2097); eq('tutor up', up(2100 / 9), 234); eq('by price', 2100 / 24, 87.5); eq('by vc', 2100 / 15, 140)

# practice
eq('case', 14 - 5.2, 8.8); eq('wash', 1700 / 8.5, 200); eq('wash rev', 200 * 12, 2400)
eq('pottery', round(950 / 27, 2), 35.19); eq('pottery up', up(950 / 27), 36); eq('pottery profit', 50 * 27 - 950, 400)
eq('stall', 3500 / 3.5, 1000); eq('chart', 3000 / (10000 / 500 - 5000 / 500), 300); eq('office', 600 / 4, 150)

# Ripple Soaps
v = 2.6 + 1.1 + .8; f = 1400 + 3100 + 450; k = 9 - v
eq('RS v', v, 4.5); eq('RS f', f, 4950); eq('RS be', up(f / k), 1100); eq('RS mos', 1500 - 1100, 400); eq('RS wrong mos', 2000 - 1100, 900)
eq('RS price 10', f / 5.5, 900); eq('RS rent 950', (f - 1400 + 950), 4500); eq('RS rent be', 4500 / 4.5, 1000)
v2 = 1.7 + 1.1 + .8; f2 = f + 1350; k2 = 9 - v2
eq('RS v2', v2, 3.6); eq('RS k2', k2, 5.4); eq('RS f2', f2, 6300); eq('RS be2', round(f2 / k2, 1), 1166.7); eq('RS be2 up', up(f2 / k2), 1167)
for q, a, b in [(1150, 225, -90), (1500, 1800, 1800), (2000, 4050, 4500)]:
    eq(f'RS now {q}', q * k - f, a); eq(f'RS machine {q}', q * k2 - f2, b); c.has(money(a, 0), money(b, 0))
eq('RS gain', 4500 - 4050, 450); eq('RS 0.90', k2 - k, .9)

# stretch
eq('step 1', 6000 / 15, 400); eq('step 2', 9000 / 15, 600); eq('step loss', 9000 - 501 * 15, 1485); eq('step profit', 500 * 15 - 6000, 1500); eq('step match', (9000 + 1500) / 15, 700)
for n, kk, ff, be, lo, hi in [('A', 8, 40000, 5000, 20000, 60000), ('B', 20, 160000, 8000, -10000, 90000)]:
    eq(n + ' be', ff / kk, be); eq(n + ' now', 10000 * kk - ff, 40000); eq(n + ' -25%', 7500 * kk - ff, lo); eq(n + ' +25%', 12500 * kk - ff, hi)
# quiz
eq('q2', 7200 / 6, 1200); eq('q2 a', 7200 / 16, 450); eq('q2 b', 7200 / 10, 720); eq('q2 c', up(7200 / 26), 277); eq('q4', 225 / 900 * 100, 25); eq('q4 wrong', round(225 / 675 * 100, 1), 33.3)

# figures: the generator's own points
import subprocess
svg = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'breakeven_fig.py')], capture_output=True, text=True, encoding='utf8', env={**os.environ, 'PYTHONIOENCODING': 'utf8'}).stdout.strip().split('\n')
eq('two figures', len(svg), 2)
for s in svg: eq('figure in the chapter is the generated one', s in c.t, True)
c.marks(); c.done()
