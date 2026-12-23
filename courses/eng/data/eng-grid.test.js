// data/eng-grid.test.js: node test of widgets/eng-grid.js (energy balance and the claims eng.energy makes about it)
const assert = require('assert');
const fs = require('fs');
const { compute, DEMAND, WIND, SOLAR, PRESETS, LIMITS } = require('../widgets/eng-grid.js');
const near = (got, want, tol, label) => assert(Math.abs(got - want) <= tol, label + ': ' + got + ' not ' + want);
assert(DEMAND.length === 24 && WIND.length === 24 && SOLAR.length === 24);
assert(Math.min(...DEMAND) === 25 && Math.max(...DEMAND) === 45, 'demand range');

const none = compute({ wind: 0, solar: 0, nuclear: 0, storage: 0 });
near(none.gas, DEMAND.reduce((a, b) => a + b, 0), 1e-9, 'all gas'); near(none.kg, 0.40, 1e-12, 'kg'); near(none.lowShare, 0, 1e-12, 'share');

const check = (s) => {
  const r = compute(s);
  r.hours.forEach((h, i) => {
    near(h.nuclear + h.wind + h.solar + h.discharge + h.gas, DEMAND[i], 1e-9, 'demand met, hour ' + i);
    near(h.charge + h.exported, h.spare, 1e-9, 'surplus split');
    assert(h.gas >= 0 && h.charge >= -1e-9 && h.exported >= -1e-9 && h.soc >= -1e-9 && h.soc <= s.storage + 1e-9, 'bounds');
  });
  near(r.end, r.start, 1e-5, 'store ends as it began');
  near(r.discharge, 0.8 * r.charge, 1e-4, 'round trip');
  return r;
};
for (const w of [0, 40, 80]) for (const so of [0, 30, 80]) for (const n of [0, 20]) for (const st of [0, 50, 200]) check({ wind: w, solar: so, nuclear: n, storage: st });

// what the chapter says the reader will see
const windy = check(PRESETS['Wind only']), more = check({ wind: 80, solar: 0, nuclear: 0, storage: 0 });
assert(more.surplusHours > windy.surplusHours && more.hours[18].gas > 30, 'surplus at night, gas in the still evening');
assert(check({ wind: 0, solar: 80, nuclear: 0, storage: 0 }).hours[19].gas > 40, 'solar helps only in daylight');
const g = [0, 50, 100, 150, 200].map((st) => check({ ...PRESETS['A mix'], storage: st }).gas);
assert(g[1] < g[0], 'storage saves gas');
assert(g[0] - g[1] > 40 && (g[3] - g[4]) < 0.5 * (g[0] - g[1]), 'diminishing returns');
assert(LIMITS.storage[1] === 200);
console.log('ok', 'mix', check(PRESETS['A mix']).lowShare.toFixed(3), 'gas by storage', g.map((x) => x.toFixed(1)).join(' '), 'surplus hours', windy.surplusHours, more.surplusHours);
