/* eng-cycle: air-standard Otto, Diesel and Brayton cycles on p-V and T-s diagrams. Owner: package P8 (eng.cycles).
   data-cycle="otto|diesel|brayton", data-r (compression or pressure ratio), data-q (heat in, kJ/kg), data-t1 (K), data-view="pv|ts" (default pv).
   All values come from the ideal gas equations for 1 kg of air. Node test: data/eng-cycle.test.js. */
(function () {
  'use strict';
  const CV = 0.718, G = 1.4, CP = G * CV, R = CP - CV, P1 = 101; // kJ, kg, K, kPa. c_p and R follow from c_v and gamma, so the loops close exactly
  const A = (G - 1) / G;
  const RANGE = { otto: [4, 14, 0.5, 8], diesel: [12, 24, 0.5, 18], brayton: [3, 40, 1, 10] };
  const NAMES = {
    otto: ['compression', 'heat added at constant volume', 'expansion (power stroke)', 'heat rejected at constant volume'],
    diesel: ['compression', 'heat added at constant pressure', 'expansion (power stroke)', 'heat rejected at constant volume'],
    brayton: ['in the compressor', 'in the combustion chamber', 'in the turbine', 'cooling in the atmosphere']
  };

  function model(cycle, r, q, t1) {
    const v1 = R * t1 / P1;
    const c = [];
    let v2, p2, T2, T3, p3, v3, v4, p4, T4, eta;
    if (cycle === 'brayton') {
      p2 = P1 * r; T2 = t1 * Math.pow(r, A); v2 = R * T2 / p2;
      T3 = T2 + q / CP; p3 = p2; v3 = R * T3 / p3;
      p4 = P1; T4 = T3 / Math.pow(r, A); v4 = R * T4 / p4;
      eta = 1 - Math.pow(r, -A);
    } else {
      v2 = v1 / r; T2 = t1 * Math.pow(r, G - 1); p2 = P1 * Math.pow(r, G);
      if (cycle === 'diesel') { T3 = T2 + q / CP; p3 = p2; v3 = v2 * T3 / T2; }
      else { T3 = T2 + q / CV; p3 = p2 * T3 / T2; v3 = v2; }
      v4 = v1; T4 = T3 * Math.pow(v3 / v1, G - 1); p4 = P1 * T4 / t1;
      eta = 1 - CV * (T4 - t1) / q;
    }
    const s3 = cycle === 'otto' ? CV * Math.log(T3 / T2) : CP * Math.log(T3 / T2);
    c.push({ p: P1, v: v1, T: t1, s: 0 }, { p: p2, v: v2, T: T2, s: 0 }, { p: p3, v: v3, T: T3, s: s3 }, { p: p4, v: v4, T: T4, s: s3 });

    // state a fraction u of the way along process i (0: 1 to 2, ... 3: 4 to 1)
    function point(i, u) {
      const a = c[i], b = c[(i + 1) % 4];
      if (i === 0 || i === 2) { // reversible adiabatic, equal ratios of volume per step
        const v = a.v * Math.pow(b.v / a.v, u);
        return { v, p: a.p * Math.pow(a.v / v, G), T: a.T * Math.pow(a.v / v, G - 1), s: a.s };
      }
      const T = a.T * Math.pow(b.T / a.T, u);
      const constP = cycle === 'brayton' || (cycle === 'diesel' && i === 1);
      if (constP) return { T, p: a.p, v: a.v * T / a.T, s: a.s + CP * Math.log(T / a.T) };
      return { T, v: a.v, p: a.p * T / a.T, s: a.s + CV * Math.log(T / a.T) };
    }
    const w = eta * q;
    return { cycle, r, q, t1, corners: c, point, eta, w, qout: q - w, carnot: 1 - t1 / T3 };
  }

  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
  if (typeof module !== 'undefined' && module.exports) { module.exports = { model, RANGE }; return; }

  W.register('eng-cycle', function (el, opts) {
    const { body } = W.frame(el, 'Engine cycles for 1 kg of air', 'Change the cycle and watch the loop');
    const bad = [];
    const num = (raw, def, lo, hi, name) => {
      if (raw === undefined) return def;
      const x = Number(raw);
      if (!isFinite(x) || String(raw).trim() === '') { bad.push(name + ' is not a number'); return def; }
      if (x < lo || x > hi) bad.push(name + ' is limited to ' + lo + ' to ' + hi);
      return clamp(x, lo, hi);
    };
    const cycle = Object.prototype.hasOwnProperty.call(RANGE, String(opts.cycle || '').toLowerCase()) ? String(opts.cycle).toLowerCase() : 'otto';
    if (opts.cycle !== undefined && cycle !== String(opts.cycle).toLowerCase()) bad.push('unknown cycle');
    const s = { cycle, view: opts.view === 'ts' ? 'ts' : 'pv', log: false, r: { otto: 8, diesel: 18, brayton: 10 }, q: 0, t1: 0, u: 0 };
    s.r[cycle] = num(opts.r, RANGE[cycle][3], RANGE[cycle][0], RANGE[cycle][1], 'data-r');
    s.q = num(opts.q, 1200, 200, 2500, 'data-q');
    s.t1 = num(opts.t1, 300, 250, 400, 'data-t1');
    let m = model(s.cycle, s.r[s.cycle], s.q, s.t1);

    const tabs = (label, items, get, set) => {
      const box = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': label });
      const btns = items.map(([k, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(get() === k), onclick: () => { set(k); btns.forEach((b, i) => b.setAttribute('aria-pressed', String(items[i][0] === k))); update(); } }));
      box.append(...btns);
      return box;
    };
    const logBox = W.h('input', { type: 'checkbox', onchange: () => { s.log = logBox.checked; update(); } });
    const logLab = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, logBox, W.h('span', { class: 'w-lab', text: 'Logarithmic pressure axis' }));
    body.append(W.h('div', { class: 'w-row' },
      tabs('Cycle', [['otto', 'Otto'], ['diesel', 'Diesel'], ['brayton', 'Brayton']], () => s.cycle, (k) => { s.cycle = k; }),
      tabs('Diagram', [['pv', 'p–V'], ['ts', 'T–s']], () => s.view, (k) => { s.view = k; }),
      logLab));

    const rSliders = {};
    const row = W.h('div', { class: 'w-row' });
    Object.keys(RANGE).forEach((k) => {
      const [lo, hi, step] = RANGE[k];
      rSliders[k] = W.slider({ label: k === 'brayton' ? 'Pressure ratio rₚ' : 'Compression ratio r', min: lo, max: hi, step, value: s.r[k], fmt: (v) => String(+v), oninput: (v) => { s.r[k] = +v; update(); } });
      row.append(rSliders[k].el);
    });
    const sq = W.slider({ label: 'Heat added', min: 200, max: 2500, step: 50, value: s.q, fmt: (v) => v + ' kJ/kg', oninput: (v) => { s.q = +v; update(); } });
    const st = W.slider({ label: 'Starting temperature T₁', min: 250, max: 400, step: 5, value: s.t1, fmt: (v) => v + ' K', oninput: (v) => { s.t1 = +v; update(); } });
    row.append(sq.el, st.el);
    body.append(row);
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + bad.join('; ') + '.' }));

    const sig = (v, n) => W.fmt(v, n || 3);
    const stage = () => Math.min(3, Math.floor(s.u));
    const now = () => m.point(stage(), s.u - stage());

    const diagram = W.canvas(body, {
      height: 320, label: 'Cycle diagram',
      describe: () => (s.view === 'pv' ? 'Pressure against volume' : 'Temperature against entropy') + ' for the ' + s.cycle + ' cycle. ' + m.corners.map((c, i) => 'Point ' + (i + 1) + ': ' + sig(c.p) + ' kilopascals, ' + sig(c.T) + ' kelvin').join('. ') + '.',
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 120 || h < 120) return;
        const pv = s.view === 'pv', log = pv && s.log, cs = m.corners;
        const ys = (p) => (log ? Math.log10(p) : p);
        const xOf = (q) => (pv ? q.v : q.s), yOf = (q) => (pv ? ys(q.p) : q.T);
        const xmax = Math.max.apply(null, cs.map(xOf));
        const ymax = pv ? Math.max.apply(null, cs.map((c) => c.p)) : cs[2].T;
        // room under the loop for the label of point 1: no tick labels below zero
        const view = { x0: pv ? 0 : -0.12 * xmax, x1: xmax * 1.14, y0: log ? Math.log10(P1) - 0.3 : -0.08 * ymax, y1: log ? Math.log10(ymax) + 0.25 : ymax * 1.18 };
        const ax = W.axes(ctx, w, h, view, col, {
          ylabel: pv ? (log ? 'p / kPa (log)' : 'p / kPa') + ' against volume / m³' : 'T / K against s − s₁ / kJ kg⁻¹ K⁻¹',
          fy: log ? (v) => W.fmt(Math.pow(10, v), 2) : (v) => (v < 0 ? '' : W.fmt(v, 3)), nx: w < 420 ? 4 : 6, ny: 4
        });
        const pts = [];
        for (let i = 0; i < 4; i++) for (let k = 0; k <= 40; k++) { const q = m.point(i, k / 40); pts.push([ax.X(xOf(q)), ax.Y(yOf(q))]); }
        ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.closePath();
        ctx.save(); ctx.globalAlpha = 0.16; ctx.fillStyle = col.sc; ctx.fill(); ctx.restore();
        ctx.strokeStyle = col.sc; ctx.lineWidth = 2.2; ctx.lineJoin = 'round'; ctx.stroke();
        const P = cs.map((c) => [ax.X(xOf(c)), ax.Y(yOf(c))]);
        const gx = P.reduce((a, p) => a + p[0], 0) / 4, gy = P.reduce((a, p) => a + p[1], 0) / 4;
        const L = P.map((p) => { const dx = p[0] - gx, dy = p[1] - gy, d = Math.hypot(dx, dy) || 1; return [clamp(p[0] + 15 * dx / d, 10, w - 10), clamp(p[1] + 15 * dy / d, 12, h - 12)]; });
        if (!pv) L[1] = [P[1][0] + 13, P[1][1] - 13]; // right of the axis, clear of the temperature tick labels
        for (let k = 0; k < 4; k++) for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
          const dx = L[j][0] - L[i][0], dy = L[j][1] - L[i][1];
          if (Math.abs(dx) < 14 && Math.abs(dy) < 15) { const push = (15 - Math.abs(dy)) / 2, dir = (dy || P[j][1] - P[i][1]) >= 0 ? 1 : -1; L[i][1] -= dir * push; L[j][1] += dir * push; }
        }
        ctx.font = 'bold 13px ' + col.font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        P.forEach((p, i) => {
          ctx.fillStyle = col.ink; ctx.beginPath(); ctx.arc(p[0], p[1], 3.5, 0, 7); ctx.fill();
          ctx.fillText(String(i + 1), L[i][0], L[i][1]);
        });
        const q = now();
        ctx.fillStyle = col.red; ctx.beginPath(); ctx.arc(ax.X(xOf(q)), ax.Y(yOf(q)), 6, 0, 7); ctx.fill();
      }
    });

    const piston = W.canvas(body, {
      height: 92, decorative: true,
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 120 || h < 60) return;
        const q = now(), vmax = Math.max.apply(null, m.corners.map((c) => c.v));
        const x0 = 10, y0 = 14, len = Math.min(w - 90, 420), ht = 56;
        const x = x0 + len * q.v / vmax;
        ctx.save();
        ctx.globalAlpha = 0.08 + 0.62 * clamp((q.T - s.t1) / (m.corners[2].T - s.t1), 0, 1);
        ctx.fillStyle = col.red; ctx.fillRect(x0, y0, x - x0, ht);
        ctx.restore();
        ctx.strokeStyle = col.ink; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(x0 + len + 8, y0); ctx.lineTo(x0, y0); ctx.lineTo(x0, y0 + ht); ctx.lineTo(x0 + len + 8, y0 + ht); ctx.stroke();
        ctx.fillStyle = col.ink2; ctx.fillRect(x, y0 + 2, 9, ht - 4);
        ctx.fillRect(x + 9, y0 + ht / 2 - 3, Math.min(40, w - x - 14), 6);
      }
    });
    const caption = W.h('p', { class: 'w-note' });
    body.append(caption);

    const bar = W.h('div', { class: 'w-row' });
    const still = W.reducedMotion();
    let playing = false;
    const pos = W.slider({ label: 'Position round the cycle', min: 0, max: 4, step: 0.05, value: 0, fmt: (v) => 'point ' + W.fix(1 + (+v % 4), 1), oninput: (v) => { stop(); s.u = +v % 4; frame(); } });
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: still ? 'Next point' : 'Play', onclick: () => {
      if (still) { s.u = (Math.floor(s.u + 1e-9) + 1) % 4; pos.set(s.u); frame(); W.say(el, caption.textContent); return; }
      if (playing) stop(); else { playing = true; play.textContent = 'Pause'; anim.start(); }
    } });
    bar.append(play, pos.el);
    body.append(bar);
    const anim = W.animate((dt) => {
      if (!playing) return false;
      s.u = (s.u + Math.min(dt > 1 ? dt / 1000 : dt, 0.05) * 0.7) % 4;
      pos.set(s.u); frame();
      return true;
    }, { still: () => frame() });
    function stop() { if (!playing) return; playing = false; play.textContent = 'Play'; anim.stop(); }

    const out = W.readout([['w', 'Net work per kg'], ['e', 'Efficiency'], ['qo', 'Heat rejected per kg'], ['c', 'Carnot limit between lowest and highest T']]);
    body.append(out.el);
    const tbody = W.h('tbody');
    const table = W.h('table', null, W.h('thead', null, W.h('tr', null, ...['Point', 'p / kPa', 'V / m³', 'T / K'].map((t) => W.h('th', { scope: 'col', text: t })))), tbody);
    body.append(table);
    body.append(W.h('p', { class: 'w-note', text: 'Ideal air cycle: no friction, no heat loss, constant specific heats. Point 1 is at 101 kPa. Try moving the heat added: which efficiencies change?' }));

    function frame() {
      const q = now(), i = stage();
      const what = s.cycle === 'brayton' ? 'A 1 kg parcel of air ' : 'Gas in the cylinder, ';
      caption.textContent = what + (i + 1) + ' to ' + (((i + 1) % 4) + 1) + ': ' + NAMES[s.cycle][i] + '. p = ' + sig(q.p) + ' kPa, T = ' + sig(q.T) + ' K.';
      diagram.redraw(); piston.redraw();
    }
    function update() {
      m = model(s.cycle, s.r[s.cycle], s.q, s.t1);
      Object.keys(rSliders).forEach((k) => { rSliders[k].el.style.display = k === s.cycle ? '' : 'none'; });
      logLab.style.display = s.view === 'pv' ? 'flex' : 'none';
      out.set('w', sig(m.w) + ' kJ'); out.set('e', W.fix(100 * m.eta, 1) + '%'); out.set('qo', sig(m.qout) + ' kJ'); out.set('c', W.fix(100 * m.carnot, 1) + '%');
      tbody.textContent = '';
      m.corners.forEach((c, i) => tbody.append(W.h('tr', null, W.h('th', { scope: 'row', text: String(i + 1) }), W.h('td', { text: sig(c.p) }), W.h('td', { text: sig(c.v) }), W.h('td', { text: sig(c.T) }))));
      frame();
    }
    update();
  });
})();
