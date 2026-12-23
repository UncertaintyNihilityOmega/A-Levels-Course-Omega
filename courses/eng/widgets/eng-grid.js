/* eng-grid: a simplified 24-hour electricity system. Owner: package P9 (eng.energy).
   Optional data-wind, data-solar, data-nuclear (GW) and data-storage (GWh). Demand, wind and solar shapes are an
   invented example day. Node test: data/eng-grid.test.js. */
(function () {
  'use strict';
  // hour 0 to 23
  const DEMAND = [28, 26, 25, 25, 26, 29, 33, 38, 40, 39, 38, 37, 37, 36, 36, 37, 40, 44, 45, 43, 40, 37, 33, 30];   // GW
  const WIND = [0.45, 0.47, 0.50, 0.52, 0.50, 0.48, 0.44, 0.40, 0.36, 0.33, 0.30, 0.28, 0.27, 0.28, 0.29, 0.28, 0.24, 0.18, 0.12, 0.10, 0.12, 0.18, 0.25, 0.30];   // fraction of capacity
  const SOLAR = [0, 0, 0, 0, 0, 0.02, 0.08, 0.20, 0.35, 0.50, 0.60, 0.66, 0.68, 0.66, 0.60, 0.50, 0.36, 0.22, 0.10, 0.02, 0, 0, 0, 0];
  const RT = 0.8;                       // storage round trip (model value), split equally between charge and discharge
  const GASKG = 0.40;                   // kg CO2 per kWh from the gas plant (given value)
  const LIMITS = { wind: [0, 80, 1], solar: [0, 80, 1], nuclear: [0, 20, 0.5], storage: [0, 200, 5] };
  const PRESETS = {
    'Wind only': { wind: 60, solar: 0, nuclear: 0, storage: 0 },
    'A mix': { wind: 60, solar: 40, nuclear: 6, storage: 50 }
  };

  // one day, starting with `start` GWh in the store
  function runDay(s, start) {
    const eff = Math.sqrt(RT);
    let soc = Math.min(start, s.storage);
    const hours = DEMAND.map((dem, h) => {
      let left = dem;
      const take = (avail) => { const u = Math.min(avail, left); left -= u; return u; };
      const nAv = s.nuclear, wAv = s.wind * WIND[h], sAv = s.solar * SOLAR[h];
      const nuclear = take(nAv), wind = take(wAv), solar = take(sAv);
      const spare = nAv + wAv + sAv - nuclear - wind - solar;
      let charge = 0, discharge = 0;
      if (spare > 1e-9) {
        charge = Math.min(spare, (s.storage - soc) / eff);      // GW for one hour = GWh
        soc += charge * eff;
      } else {
        discharge = Math.min(left, soc * eff);
        soc -= discharge / eff;
        left -= discharge;
      }
      return { dem, nuclear, wind, solar, discharge, gas: Math.max(0, left), spare, charge, exported: spare - charge, soc };
    });
    return { hours, end: soc };
  }

  // repeat the day until the store ends the day as it began
  function compute(s) {
    let start = 0, day = runDay(s, start);
    for (let i = 0; i < 60 && Math.abs(day.end - start) > 1e-6; i++) { start = day.end; day = runDay(s, start); }
    const sum = (k) => day.hours.reduce((a, h) => a + h[k], 0);
    const demand = sum('dem'), gas = sum('gas');
    return {
      hours: day.hours, start, end: day.end, demand, gas, discharge: sum('discharge'), charge: sum('charge'),
      spare: sum('spare'), exported: sum('exported'),
      surplusHours: day.hours.filter((h) => h.spare > 0.005).length,
      lowShare: (demand - gas) / demand, kg: GASKG * gas / demand
    };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { compute, DEMAND, WIND, SOLAR, PRESETS, LIMITS }; return; }

  // fill styles: theme colour name, pattern
  const KINDS = [
    ['nuclear', 'Nuclear', 'ink3', 'solid'],
    ['wind', 'Wind', 'sc', 'diag'],
    ['solar', 'Solar', 'sc2', 'dots'],
    ['discharge', 'From storage', 'ok', 'cross'],
    ['gas', 'Gas', 'red', 'vert']
  ];
  const CSSVAR = { ink3: 'var(--ink-3)', sc: 'var(--sc)', sc2: 'var(--sc2)', ok: 'var(--ok)', red: 'var(--red)', ink2: 'var(--ink-2)' };

  W.register('eng-grid', function (el, opts) {
    const bad = [];
    const num = (key, def) => {
      if (opts[key] === undefined) return def;
      const x = parseFloat(opts[key]), [lo, hi] = LIMITS[key];
      if (!isFinite(x) || x < lo || x > hi) { bad.push('data-' + key + '="' + opts[key] + '"'); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; }
      return x;
    };
    const mix = PRESETS['A mix'];
    const s = { wind: num('wind', mix.wind), solar: num('solar', mix.solar), nuclear: num('nuclear', mix.nuclear), storage: num('storage', mix.storage) };
    const { body } = W.frame(el, 'One day on a model grid', 'A simplified model with an example day, not the real grid');
    if (bad.length) body.append(W.h('div', { class: 'w-err', text: 'Values outside the sliders were adjusted: ' + bad.join(', ') + '.' }));

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Presets' });
    const presetBtns = Object.keys(PRESETS).map((name) => {
      const b = W.h('button', { class: 'w-tab', type: 'button', text: name, 'aria-pressed': 'false', onclick: () => {
        Object.assign(s, PRESETS[name]);
        Object.keys(sl).forEach((k) => sl[k].set(s[k]));
        update(); W.say(el, name + ': ' + summary());
      } });
      tabs.append(b); return [name, b];
    });
    const sl = {};
    const row = W.h('div', { class: 'w-row' });
    [['wind', 'Wind capacity (GW)'], ['solar', 'Solar capacity (GW)'], ['nuclear', 'Nuclear capacity (GW)'], ['storage', 'Storage capacity (GWh)']].forEach(([k, label]) => {
      const [min, max, step] = LIMITS[k];
      sl[k] = W.sliderNum({ label, min, max, step, value: s[k], oninput: (v) => { const x = parseFloat(v); if (!isFinite(x)) return; s[k] = Math.min(max, Math.max(min, x)); update(); } });
      sl[k].el.style.flex = '1 1 220px';
      row.append(sl[k].el);
    });
    body.append(tabs, row);

    // legend: one item per line, patterns as well as colours
    const NS = 'http://www.w3.org/2000/svg';
    const swatch = (col, pat) => {
      const svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('width', '22'); svg.setAttribute('height', '14'); svg.setAttribute('aria-hidden', 'true');
      const add = (tag, at) => { const e = document.createElementNS(NS, tag); Object.keys(at).forEach((k) => e.setAttribute(k, at[k])); svg.appendChild(e); return e; };
      const v = CSSVAR[col];
      if (pat === 'line') { add('path', { d: 'M1 7H21', style: 'stroke:var(--ink);stroke-width:3' }); return svg; }
      add('rect', { x: 1, y: 1, width: 20, height: 12, style: 'fill:' + v + ';fill-opacity:' + (pat === 'none' ? 0.05 : 0.28) + ';stroke:' + v + (pat === 'none' ? ';stroke-dasharray:3 2' : '') });
      const d = { diag: 'M1 9L9 1M5 13L17 1M13 13L21 5', cross: 'M1 9L9 1M7 13L19 1M5 1L17 13M13 1L21 9', vert: 'M5 1V13M11 1V13M17 1V13', none: 'M3 13L15 1' }[pat];
      if (d) add('path', { d, style: 'stroke:' + v + ';stroke-width:1.2;fill:none' });
      if (pat === 'dots') [[5, 4], [11, 9], [17, 4]].forEach(([cx, cy]) => add('circle', { cx, cy, r: 1.8, style: 'fill:' + v }));
      return svg;
    };
    const legend = W.h('ul', { style: { listStyle: 'none', margin: '0', padding: '0', display: 'flex', flexWrap: 'wrap', gap: '4px 16px' } });
    KINDS.map((k) => [k[1], k[2], k[3]]).concat([['Spare: stored or exported', 'ink2', 'none'], ['Demand', 'ink2', 'line']]).forEach(([label, col, pat]) => {
      legend.append(W.h('li', { style: { display: 'flex', alignItems: 'center', gap: '6px' } }, swatch(col, pat), W.h('span', { class: 'w-lab', text: label })));
    });

    let res = compute(s);
    const cv = W.canvas(body, { height: 280, label: 'Stacked chart of the supply meeting demand in each hour of the day', describe: () => summary(), draw: (ctx, w, h, c) => draw(ctx, w, h, c) });
    body.append(legend);
    const out = W.readout([['low', 'Demand met without gas'], ['gas', 'Gas used in the day'], ['sh', 'Hours with a surplus'], ['sp', 'Surplus stored / exported'], ['kg', 'Average CO₂ per kWh']]);
    body.append(out.el, W.h('p', { class: 'w-note', text: 'Try: press Wind only and look at the early evening, then add storage. Model rules: nuclear runs flat out, spare power charges the store (80% round trip), gas fills every gap. CO₂ counts only the gas burnt, 0.40 kg per kWh (gas plant, given value). No network limits, imports or weather changes.' }));

    function summary() {
      return Math.round(res.lowShare * 100) + '% of demand met without gas; gas ' + Math.round(res.gas) + ' GWh; surplus in ' + res.surplusHours + ' hours; ' + W.fix(res.kg, 3) + ' kg of CO₂ per kWh.';
    }

    function pattern(ctx, x, y, wd, ht, col, pat) {
      if (ht <= 0.2) return;
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, wd, ht); ctx.clip();
      ctx.globalAlpha = 0.28; ctx.fillStyle = col; ctx.fillRect(x, y, wd, ht); ctx.globalAlpha = 1;
      ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 1.1; ctx.beginPath();
      // patterns are tied to the canvas, so neighbouring hours join up
      if (pat === 'diag' || pat === 'cross') for (let k = Math.floor((x + y) / 9) * 9; k <= x + wd + y + ht; k += 9) { ctx.moveTo(k - y, y); ctx.lineTo(k - y - ht, y + ht); }
      if (pat === 'cross') for (let k = Math.floor((x - y - ht) / 9) * 9; k <= x + wd - y; k += 9) { ctx.moveTo(k + y, y); ctx.lineTo(k + y + ht, y + ht); }
      if (pat === 'vert') for (let k = Math.ceil(x / 6) * 6; k <= x + wd; k += 6) { ctx.moveTo(k, y); ctx.lineTo(k, y + ht); }
      ctx.stroke();
      if (pat === 'dots') for (let v = Math.floor(y / 8) * 8; v <= y + ht; v += 8) for (let u = Math.floor(x / 8) * 8 + ((v / 8) % 2) * 4; u <= x + wd; u += 8) { ctx.beginPath(); ctx.arc(u, v, 1.5, 0, 2 * Math.PI); ctx.fill(); }
      ctx.restore();
    }

    function draw(ctx, w, h, c) {
      ctx.clearRect(0, 0, w, h);
      if (!(w > 80) || !(h > 80)) return;
      const left = 34, right = 6, top = 24, bot = h - 34;
      const peak = Math.max(...res.hours.map((r) => r.dem + r.spare));
      const ymax = Math.ceil(Math.max(peak, 50) / 10) * 10;
      const X = (t) => left + (w - left - right) * t / 24, Y = (v) => bot - (bot - top) * v / ymax;
      ctx.font = '12px ' + c.font; ctx.textBaseline = 'middle';
      ctx.strokeStyle = c.rule; ctx.fillStyle = c.ink2; ctx.lineWidth = 1; ctx.textAlign = 'right';
      const step = ymax > 80 ? 20 : 10;
      for (let v = 0; v <= ymax; v += step) { ctx.beginPath(); ctx.moveTo(left, Y(v)); ctx.lineTo(w - right, Y(v)); ctx.stroke(); ctx.fillText(String(v), left - 5, Y(v)); }
      ctx.textAlign = 'left'; ctx.fillText('GW', 4, 11);
      ctx.textAlign = 'center';
      [0, 6, 12, 18, 24].forEach((t) => ctx.fillText(String(t), Math.min(w - 8, X(t)), bot + 12));
      ctx.fillText('hour of the day', (left + w) / 2, h - 7);
      res.hours.forEach((r, i) => {
        const x = X(i), wd = X(i + 1) - x;
        let base = 0;
        KINDS.forEach(([key, , col, pat]) => {
          const v = r[key];
          if (v > 0) pattern(ctx, x, Y(base + v), wd, Y(base) - Y(base + v), c[col], pat);
          base += v;
        });
        if (r.spare > 0.005) {
          const y = Y(r.dem + r.spare), ht = Y(r.dem) - y;
          ctx.save(); ctx.beginPath(); ctx.rect(x, y, wd, ht); ctx.clip(); ctx.strokeStyle = c.ink2; ctx.lineWidth = 0.8; ctx.beginPath();
          for (let k = Math.floor((x + y) / 14) * 14; k <= x + wd + y + ht; k += 14) { ctx.moveTo(k - y, y); ctx.lineTo(k - y - ht, y + ht); }
          ctx.stroke(); ctx.restore();
          ctx.strokeStyle = c.ink2; ctx.setLineDash([3, 2]); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + wd, y); ctx.stroke(); ctx.setLineDash([]);
        }
      });
      ctx.strokeStyle = c.ink; ctx.lineWidth = 2.5; ctx.beginPath();
      res.hours.forEach((r, i) => { if (i) ctx.lineTo(X(i), Y(r.dem)); else ctx.moveTo(X(i), Y(r.dem)); ctx.lineTo(X(i + 1), Y(r.dem)); });
      ctx.stroke();
    }

    function update() {
      res = compute(s);
      out.set('low', Math.round(res.lowShare * 100) + '%');
      out.set('gas', Math.round(res.gas) + ' GWh');
      out.set('sh', res.surplusHours + ' of 24');
      out.set('sp', Math.round(res.charge) + ' / ' + Math.round(res.exported) + ' GWh');
      out.set('kg', W.fix(res.kg, 3) + ' kg');
      presetBtns.forEach(([name, b]) => b.setAttribute('aria-pressed', String(Object.keys(PRESETS[name]).every((k) => PRESETS[name][k] === s[k]))));
      cv.redraw();
    }
    update();
  });
})();
