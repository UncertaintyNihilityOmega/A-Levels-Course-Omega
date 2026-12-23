/* eng-venturi: flow through a narrowing pipe. Owner: package P7 (eng.fluids).
   data-d1 (mm, pipe), data-d2 (mm, throat), data-v1 (m/s in the pipe), data-fluid="water|air".
   Ideal Bernoulli with an inlet of 100 kPa gauge; "friction" is a sketch only. Node test: data/eng-venturi.test.js. */
(function () {
  'use strict';
  const PATM = 101, P1 = 100, PVAP = 2.3;                 // kPa
  const FLUIDS = { water: 1000, air: 1.2 };               // kg/m^3

  // diameter (mm) at position s (0 to 1) along the pipe
  function diameter(s, d1, d2) {
    const ease = (t) => (1 - Math.cos(Math.PI * Math.max(0, Math.min(1, t)))) / 2;
    if (s <= 0.28) return d1;
    if (s < 0.44) return d1 + (d2 - d1) * ease((s - 0.28) / 0.16);
    if (s <= 0.56) return d2;
    if (s < 0.86) return d2 + (d1 - d2) * ease((s - 0.56) / 0.30);
    return d1;
  }

  // c = {d1, d2, v1, fluid, friction}; pressures in kPa (gauge), speeds in m/s
  function solve(c) {
    const rho = FLUIDS[c.fluid] || 1000;
    const d1 = c.d1, d2 = Math.min(c.d2, c.d1), v1 = c.v1;
    const v2 = v1 * (d1 / d2) * (d1 / d2);
    const Q = Math.PI * Math.pow(d1 / 1000, 2) / 4 * v1;   // m^3/s
    const dyn = (v) => 0.5 * rho * v * v / 1000;
    const loss = (s) => (c.friction ? 0.15 * dyn(v2) * Math.max(0, Math.min(1, (s - 0.2) / 0.7)) : 0);
    const at = (s) => {
      const d = diameter(s, d1, d2), v = v1 * (d1 / d) * (d1 / d);
      const total = P1 + dyn(v1) - loss(s);
      return { d, v, dyn: dyn(v), total, p: total - dyn(v) };
    };
    const throat = at(0.5);
    return { rho, d1, d2, v1, v2, Q: Q * 1000, drop: P1 - throat.p, throatAbs: throat.p + PATM,
      boils: c.fluid !== 'air' && throat.p + PATM < PVAP, at };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { solve, diameter }; return; }

  W.register('eng-venturi', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    const s = {
      fluid: opts.fluid === 'air' ? 'air' : 'water',
      d1: num(opts.d1, 100, 40, 200), d2: num(opts.d2, 50, 10, 200), v1: num(opts.v1, 1.5, 0.1, 30), friction: false
    };
    s.d2 = Math.min(s.d2, s.d1);
    const { body } = W.frame(el, 'Venturi: a narrowing pipe', (s.fluid === 'air' ? 'Air' : 'Water') + ' entering at 100 kPa gauge (201 kPa absolute)');
    let sol = null, phase = 0, table = null;

    const row = W.h('div', { class: 'w-row' });
    const s1 = W.slider({ label: 'Pipe diameter', min: 40, max: 200, step: 5, value: s.d1, fmt: (v) => v + ' mm', oninput: (v) => { s.d1 = +v; if (s.d2 > s.d1) { s.d2 = s.d1; s2.set(s.d2); } update(); } });
    const s2 = W.slider({ label: 'Throat diameter', min: 10, max: 200, step: 1, value: s.d2, fmt: (v) => v + ' mm', oninput: (v) => { s.d2 = Math.min(+v, s.d1); if (+v > s.d1) s2.set(s.d2); update(); } });
    const vmax = Math.max(s.fluid === 'air' ? 30 : 6, s.v1);
    const s3 = W.slider({ label: 'Speed in the pipe', min: 0.1, max: vmax, step: 0.1, value: s.v1, fmt: (v) => (+v).toFixed(1) + ' m/s', oninput: (v) => { s.v1 = +v; update(); } });
    row.append(s1.el, s2.el, s3.el);
    const cb = W.h('input', { type: 'checkbox', onchange: (e) => { s.friction = e.target.checked; update(); } });
    const cbl = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, cb, W.h('span', { class: 'w-lab', text: 'friction (sketch only)' }));
    const still = W.reducedMotion();
    let playing = false, anim = null;
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: 'Play', onclick: () => {
      playing = !playing; play.textContent = playing ? 'Pause' : 'Play';
      if (playing) anim.start(); else anim.stop();
    } });
    const bar = W.h('div', { class: 'w-row' }, cbl);
    if (!still) bar.append(play);
    body.append(row, bar);

    const kpa = (v) => (Math.abs(v) >= 1000 ? Math.round(v).toString() : Math.abs(v) >= 100 ? v.toFixed(0) : Math.abs(v) >= 1 ? v.toFixed(1) : v.toFixed(2)) + ' kPa';

    // travel time table: dots spaced evenly in time bunch where the fluid is slow
    function makeTable() {
      const T = [0];
      for (let i = 1; i <= 200; i++) T.push(T[i - 1] + (1 / 200) / (sol.at((i - 0.5) / 200).v / sol.v1));
      return T;
    }
    function posAt(t) {
      let lo = 0, hi = 200;
      while (hi - lo > 1) { const m = (lo + hi) >> 1; if (table[m] <= t) lo = m; else hi = m; }
      return (lo + (t - table[lo]) / (table[hi] - table[lo] || 1)) / 200;
    }

    const pipe = W.canvas(body, {
      height: 250, label: 'Pipe with a throat and three pressure tubes',
      describe: () => sol ? 'A pipe of ' + sol.d1 + ' millimetres narrows to ' + sol.d2 + ' millimetres and widens again. Upright tubes show a pressure of ' +
        kpa(sol.at(0.12).p) + ' before the throat, ' + kpa(sol.at(0.5).p) + ' at the throat and ' + kpa(sol.at(0.94).p) + ' after it.' : '',
      draw(ctx, w, h, c) {
        ctx.clearRect(0, 0, w, h);
        if (!sol || w < 80 || h < 80) return;
        const x0 = 8, x1 = w - 8, X = (u) => x0 + (x1 - x0) * u;
        const cy = h - 50, half = (u) => 36 * sol.at(u).d / sol.d1;
        // tubes
        const tubeTop = 30, zero = cy - 40, H = zero - tubeTop;
        const pmax = Math.max(P1, sol.at(0.12).p, sol.at(0.94).p);
        [[0.13, 'inlet'], [0.5, 'throat'], [0.93, 'outlet']].forEach(([u, name]) => {
          const x = X(u), p = sol.at(u).p, yw = cy - half(u);
          const lvl = zero - H * Math.max(0, p) / pmax;
          ctx.strokeStyle = c.ink2; ctx.lineWidth = 1.2;
          ctx.beginPath(); ctx.moveTo(x - 5, yw); ctx.lineTo(x - 5, tubeTop - 2); ctx.moveTo(x + 5, yw); ctx.lineTo(x + 5, tubeTop - 2); ctx.stroke();
          ctx.fillStyle = c.sc; ctx.globalAlpha = 0.45; ctx.fillRect(x - 4, p > 0 ? lvl : yw, 8, p > 0 ? yw - lvl : 0); ctx.globalAlpha = 1;
          if (p > 0) { ctx.strokeStyle = c.sc; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - 5, lvl); ctx.lineTo(x + 5, lvl); ctx.stroke(); }
          ctx.fillStyle = c.ink; ctx.font = '600 12px ' + c.font; ctx.textBaseline = 'alphabetic';
          ctx.textAlign = u < 0.3 ? 'left' : u > 0.7 ? 'right' : 'center';
          const tx = u < 0.3 ? x - 6 : u > 0.7 ? x + 6 : x;
          ctx.fillText(name, tx, 12);
          ctx.fillStyle = p < 0 ? c.red : c.ink2; ctx.font = '12px ' + c.font;
          ctx.fillText(p < 0 ? kpa(p) + ' (suction)' : kpa(p), tx, 25);
        });
        // pipe
        ctx.beginPath();
        for (let i = 0; i <= 100; i++) { const u = i / 100; const y = cy - half(u); if (i) ctx.lineTo(X(u), y); else ctx.moveTo(X(u), y); }
        for (let i = 100; i >= 0; i--) ctx.lineTo(X(i / 100), cy + half(i / 100));
        ctx.closePath();
        ctx.fillStyle = c.sc; ctx.globalAlpha = 0.14; ctx.fill(); ctx.globalAlpha = 1;
        ctx.strokeStyle = c.ink; ctx.lineWidth = 1.6;
        [-1, 1].forEach((sg) => {
          ctx.beginPath();
          for (let i = 0; i <= 100; i++) { const u = i / 100; const y = cy + sg * half(u); if (i) ctx.lineTo(X(u), y); else ctx.moveTo(X(u), y); }
          ctx.stroke();
        });
        // streamlines, and dots that move with the local speed
        const lanes = [-0.66, -0.22, 0.22, 0.66];
        ctx.strokeStyle = c.ink3; ctx.lineWidth = 0.8;
        lanes.forEach((f) => {
          ctx.beginPath();
          for (let i = 0; i <= 100; i++) { const u = i / 100; const y = cy + f * half(u); if (i) ctx.lineTo(X(u), y); else ctx.moveTo(X(u), y); }
          ctx.stroke();
        });
        if (!still && table) {
          const T = table[200], gap = 0.07;
          ctx.fillStyle = c.sc2;
          lanes.forEach((f, k) => {
            for (let t = ((phase + k * 0.027) % gap); t < T; t += gap) {
              const u = posAt(t);
              ctx.beginPath(); ctx.arc(X(u), cy + f * half(u), 2.6, 0, 2 * Math.PI); ctx.fill();
            }
          });
        }
        ctx.fillStyle = c.ink2; ctx.font = '12px ' + c.font; ctx.textAlign = 'center';
        ctx.fillText('flow →', X(0.5), h - 4);
      }
    });

    const graph = W.canvas(body, {
      height: 230, label: 'Graph of pressure along the pipe',
      describe: () => sol ? 'Static pressure dips from ' + kpa(sol.at(0.12).p) + ' to ' + kpa(sol.at(0.5).p) + ' at the throat, where the dynamic pressure rises to ' +
        kpa(sol.at(0.5).dyn) + '. The total ' + (s.friction ? 'falls a little along the pipe.' : 'stays flat at ' + kpa(sol.at(0.1).total) + '.') : '',
      draw(ctx, w, h, c) {
        ctx.clearRect(0, 0, w, h);
        if (!sol || w < 80 || h < 80) return;
        const pts = [];
        for (let i = 0; i <= 120; i++) pts.push(sol.at(i / 120));
        const lo = Math.min(0, Math.min.apply(null, pts.map((q) => q.p)));
        const hi = Math.max.apply(null, pts.map((q) => Math.max(q.total, q.dyn))) * 1.12;
        const g = W.axes(ctx, w, h, { x0: 0, x1: 1, y0: lo - (lo < 0 ? 0.05 * (hi - lo) : 0), y1: hi }, c,
          { pad: { l: 46, r: 10, t: 48, b: 26 }, ylabel: 'kPa', nx: 2, ny: 4, fx: () => '' });
        ctx.fillStyle = c.ink2; ctx.font = '12px ' + c.font; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
        ctx.fillText('position along the pipe →', (46 + w - 10) / 2, h - 8);
        const series = [['p', c.sc, [], 'static p (gauge)'], ['dyn', c.sc2, [6, 4], 'dynamic ½ρv²'], ['total', c.ink, [2, 3], 'total']];
        series.forEach(([key, col, dash]) => {
          ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.setLineDash(dash);
          ctx.beginPath();
          pts.forEach((q, i) => { const x = g.X(i / 120), y = g.Y(q[key]); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); });
          ctx.stroke(); ctx.setLineDash([]);
        });
        let lx = 46, ly = 26;
        ctx.font = '12px ' + c.font; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
        series.forEach(([, col, dash, name]) => {
          const tw = 28 + ctx.measureText(name).width + 12;
          if (lx + tw > w && lx > 46) { lx = 46; ly += 15; }
          ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.setLineDash(dash);
          ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(lx + 22, ly); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = c.ink; ctx.fillText(name, lx + 28, ly);
          lx += tw;
        });
      }
    });

    const rd = W.readout([['v1', 'Speed in the pipe, v1'], ['v2', 'Speed in the throat, v2'], ['q', 'Flow rate'], ['dp', 'Pressure drop, inlet to throat']]);
    const warn = W.h('p', { class: 'w-note', 'aria-live': 'polite', style: { color: 'var(--red)', fontWeight: '600' } });
    const note = W.h('p', { class: 'w-note', text: 'Try a smaller throat: the speed goes up as the diameter ratio squared and the throat pressure falls. The inlet pressure is held at 100 kPa gauge. Ideal flow (no discharge coefficient).' });
    body.append(rd.el, warn, note);

    anim = W.animate((dt) => {
      phase += Math.min(dt > 1 ? dt / 1000 : dt, 0.05) * 0.22;
      pipe.redraw();
    }, { still: () => pipe.redraw() });

    const fm = (v) => String(W.fmt(v, 3));
    function update() {
      sol = solve(s);
      table = makeTable();
      rd.set('v1', fm(sol.v1) + ' m/s');
      rd.set('v2', fm(sol.v2) + ' m/s');
      rd.set('q', fm(sol.Q) + ' L/s');
      rd.set('dp', kpa(sol.drop));
      let msg = '';
      if (sol.boils) msg = 'The throat would fall below about 2.3 kPa absolute: the water would boil here (cavitation). The ideal figures no longer apply.';
      else if (s.fluid === 'air' && sol.throatAbs <= 0) msg = 'The ideal pressure would be below a vacuum: the model has broken down.';
      else if (s.fluid === 'air' && sol.v2 > 100) msg = 'Air above about 100 m/s compresses: this simple model is no longer accurate.';
      warn.textContent = msg ? 'Warning: ' + msg : '';
      warn.style.display = msg ? '' : 'none';
      pipe.redraw(); graph.redraw();
    }
    update();
  });
})();
