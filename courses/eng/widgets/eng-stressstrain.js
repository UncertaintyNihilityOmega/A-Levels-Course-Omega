/* eng-stressstrain: pull a test piece. Owner: package P4, chapter eng.materials.
   data-material="steel|aluminium|castiron|polymer|cfrp", data-compare="1" (start with a second curve).
   "Typical shape" curves built from the course values: elastic slope E, then a smooth plastic part to the
   tensile strength and fracture strain. The same shapes draw the chapter figures (data/p4figs.py). */
(function () {
  'use strict';
  const invert = (strainOf, top, e) => {
    let lo = 0, hi = top;
    for (let i = 0; i < 50; i++) { const m = (lo + hi) / 2; if (strainOf(m) < e) lo = m; else hi = m; }
    return lo;
  };
  const NAL = Math.log((0.08 - 310 / 70000) / 0.002) / Math.log(310 / 260);
  const MAT = {
    steel: { name: 'mild steel', tab: 'Steel', E: 210000, ef: 0.25, neck: 0.17, zoom: 0.004, ductile: true,
      f: (e) => (e <= 275 / 210000 ? 210000 * e : e <= 0.015 ? 275 : e <= 0.17 ? 410 - 135 * Math.pow((0.17 - e) / 0.155, 2) : 410 - 100 * Math.pow((e - 0.17) / 0.08, 2)) },
    aluminium: { name: 'aluminium alloy', tab: 'Aluminium', E: 70000, ef: 0.10, neck: 0.08, zoom: 0.01, ductile: true,
      f: (e) => (e <= 0.08 ? invert((s) => s / 70000 + 0.002 * Math.pow(s / 260, NAL), 310, e) : 310 - 25 * Math.pow((e - 0.08) / 0.02, 2)) },
    castiron: { name: 'grey cast iron', tab: 'Cast iron', E: 110000, ef: 0.006, neck: 1, zoom: 0.006, ductile: false,
      f: (e) => invert((s) => s / 110000 + (0.006 - 250 / 110000) * Math.pow(s / 250, 4), 250, e) },
    polymer: { name: 'nylon', tab: 'Nylon', E: 2900, ef: 0.60, neck: 0.05, zoom: 0.08, ductile: true,
      f: (e) => (e <= 0.05 ? 60 * (1 - Math.pow(1 - e / 0.05, 2900 * 0.05 / 60)) : e <= 0.10 ? 60 - 6 * Math.pow(Math.sin((e - 0.05) / 0.05 * Math.PI / 2), 2)
        : e <= 0.35 ? 54 + 2 * (e - 0.10) / 0.25 : 56 + 34 * Math.pow((e - 0.35) / 0.25, 2)) },
    cfrp: { name: 'CFRP', tab: 'CFRP', E: 110000, ef: 600 / 110000, neck: 1, zoom: 600 / 110000, ductile: false, f: (e) => 110000 * e }
  };
  // energy per unit volume up to strain e, MJ per cubic metre (trapezium rule)
  const energy = (key, e) => {
    const m = MAT[key], n = 2000, h = e / n;
    let s = (m.f(0) + m.f(e)) / 2;
    for (let i = 1; i < n; i++) s += m.f(i * h);
    return s * h;
  };
  const state = (key, e) => {
    const m = MAT[key], plastic = e - m.f(e) / m.E;
    if (e >= m.ef * 0.9999) return 'broken';
    if (!m.ductile) return plastic > 0.0005 ? 'nearly elastic (brittle)' : 'elastic (brittle)';
    if (plastic <= 0.0005) return 'elastic';
    if (key === 'polymer') return e < 0.35 ? 'necking and drawing' : 'drawn chains stiffening';
    if (e > m.neck) return 'necking';
    return key === 'steel' && e <= 0.015 ? 'yielding (plastic)' : 'plastic, work hardening';
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { MAT, energy, state }; return; }

  W.register('eng-stressstrain', function (el, opts) {
    const { body } = W.frame(el, 'Tensile test', 'Pull the sample, then unload it');
    const has = (k) => Object.prototype.hasOwnProperty.call(MAT, k);
    const want = String(opts.material || '').toLowerCase();
    const s = { mat: has(want) ? want : 'steel', cmp: '', view: 'whole', t: 0.35, off: false };
    if (String(opts.compare || '') === '1') s.cmp = s.mat === 'aluminium' ? 'steel' : 'aluminium';

    const group = (label, items, get, set) => {
      const box = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': label });
      const btns = items.map(([k, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(get() === k), onclick: () => {
        set(k); btns.forEach((b, i) => b.setAttribute('aria-pressed', String(items[i][0] === k))); update();
      } }));
      box.append(...btns);
      return box;
    };
    const keys = Object.keys(MAT);
    const mats = group('Material', keys.map((k) => [k, MAT[k].tab]), () => s.mat, (k) => { s.mat = k; s.off = false; unload.setAttribute('aria-pressed', 'false'); if (s.cmp === k) { s.cmp = ''; sel.value = ''; } });
    const views = group('Zoom', [['whole', 'Whole curve'], ['elastic', 'Elastic part']], () => s.view, (k) => { s.view = k; });
    const sel = W.h('select', { onchange: () => { s.cmp = sel.value === s.mat ? '' : sel.value; sel.value = s.cmp; update(); } });
    sel.append(W.h('option', { value: '', text: 'nothing' }), ...keys.map((k) => W.h('option', { value: k, text: MAT[k].name })));
    sel.value = s.cmp;
    const cmpBox = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, W.h('span', { class: 'w-lab', text: 'Compare with' }), sel);
    const pull = W.slider({ label: 'Pull the sample', min: 0, max: 1000, step: 1, value: s.t * 1000, fmt: () => '', oninput: (v) => { s.t = v / 1000; s.off = false; unload.setAttribute('aria-pressed', 'false'); update(); } });
    const unload = W.h('button', { class: 'btn btn-sec btn-sm', type: 'button', text: 'Unload', 'aria-pressed': 'false', onclick: () => { s.off = !s.off; unload.setAttribute('aria-pressed', String(s.off)); update(); } });
    body.append(W.h('div', { class: 'w-row' }, mats), W.h('div', { class: 'w-row' }, views, cmpBox));

    const top = () => (s.view === 'elastic' ? MAT[s.mat].zoom : MAT[s.mat].ef);
    const strain = () => Math.min(MAT[s.mat].ef, s.t * top());

    const plot = W.canvas(body, { height: 270, label: 'Stress against strain', describe: () => '', draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      const m = MAT[s.mat], shown = s.cmp ? [s.mat, s.cmp] : [s.mat];
      const xmax = s.view === 'elastic' ? Math.max(...shown.map((k) => MAT[k].zoom)) : Math.max(...shown.map((k) => MAT[k].ef));
      let ymax = 0;
      shown.forEach((k) => { for (let i = 0; i <= 100; i++) ymax = Math.max(ymax, MAT[k].f(Math.min(MAT[k].ef, xmax) * i / 100)); });
      ymax *= 1.18;
      const ax = W.axes(ctx, w, h, { x0: 0, x1: xmax * 100 * 1.04, y0: 0, y1: ymax }, c, { xlabel: 'strain / %', ylabel: 'stress / MPa', nx: w < 420 ? 4 : 6, ny: 4 });
      const curve = (k, upto, colour, width, dash) => {
        ctx.strokeStyle = colour; ctx.lineWidth = width; ctx.setLineDash(dash || []); ctx.beginPath();
        const n = 240;
        for (let i = 0; i <= n; i++) { const e = upto * i / n; const x = ax.X(e * 100), y = ax.Y(MAT[k].f(e)); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
        ctx.stroke(); ctx.setLineDash([]);
      };
      if (s.cmp) {
        const k = s.cmp, end = Math.min(MAT[k].ef, xmax);
        curve(k, end, c.sc2, 2, [6, 4]);
        ctx.fillStyle = c.ink2; ctx.font = '12px ' + c.font; ctx.textAlign = 'right';
        ctx.fillText('dashed: ' + MAT[k].name, w - 8, 28);
      }
      curve(s.mat, Math.min(m.ef, xmax), c.rule2, 1.5);
      const e = strain(), sig = m.f(e);
      curve(s.mat, e, c.sc, 3);
      ctx.fillStyle = c.ink; ctx.font = '12px ' + c.font; ctx.textAlign = 'right'; ctx.fillText('solid: ' + m.name, w - 8, 14);
      let px = e, py = sig;
      if (s.off) {
        const back = Math.max(0, e - sig / m.E);
        ctx.strokeStyle = c.red; ctx.lineWidth = 2; ctx.setLineDash([4, 3]); ctx.beginPath(); ctx.moveTo(ax.X(e * 100), ax.Y(sig)); ctx.lineTo(ax.X(back * 100), ax.Y(0)); ctx.stroke(); ctx.setLineDash([]);
        px = back; py = 0;
      }
      ctx.fillStyle = c.red; ctx.beginPath(); ctx.arc(ax.X(px * 100), ax.Y(py), 5, 0, 2 * Math.PI); ctx.fill();
    } });

    // the test piece, stretch drawn larger than life
    const piece = W.canvas(body, { height: 74, decorative: true, draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      const m = MAT[s.mat], e = s.off ? Math.max(0, strain() - m.f(strain()) / m.E) : strain();
      const grow = 1 + 0.35 * e / m.ef, L = Math.min(w * 0.42, 230) * grow, x0 = (w - L) / 2, mid = h / 2 - 4, half = 13;
      const neckAt = m.neck < m.ef ? Math.max(0, Math.min(1, (e - m.neck) / (m.ef - m.neck))) : 0;
      const depth = s.mat === 'polymer' ? Math.min(1, Math.max(0, (e - 0.05) / 0.1)) * 6 : neckAt * 9;
      const broken = strain() >= m.ef * 0.9999;
      const gap = broken ? 7 : 0;
      ctx.fillStyle = c.rule; ctx.strokeStyle = c.ink; ctx.lineWidth = 1.5;
      const outline = () => {
        const half2 = half - depth, l = x0, r = x0 + L, cx = x0 + L / 2;
        ctx.beginPath();
        ctx.moveTo(l - 34, mid - 24); ctx.lineTo(l, mid - 24); ctx.lineTo(l + 10, mid - half);
        ctx.quadraticCurveTo(cx - L * 0.18, mid - half, cx, mid - half2); ctx.quadraticCurveTo(cx + L * 0.18, mid - half, r - 10, mid - half);
        ctx.lineTo(r, mid - 24); ctx.lineTo(r + 34, mid - 24); ctx.lineTo(r + 34, mid + 24); ctx.lineTo(r, mid + 24); ctx.lineTo(r - 10, mid + half);
        ctx.quadraticCurveTo(cx + L * 0.18, mid + half, cx, mid + half2); ctx.quadraticCurveTo(cx - L * 0.18, mid + half, l + 10, mid + half);
        ctx.lineTo(l, mid + 24); ctx.lineTo(l - 34, mid + 24); ctx.closePath(); ctx.fill(); ctx.stroke();
      };
      const side = (dir) => {
        const a = dir < 0 ? x0 : x0 + L, cx = x0 + L / 2 + dir * gap, waist = half - depth;
        ctx.beginPath();
        ctx.moveTo(a + dir * 34, mid - 24); ctx.lineTo(a, mid - 24); ctx.lineTo(a - dir * 10, mid - half);
        ctx.quadraticCurveTo(cx + dir * L * 0.18, mid - half, cx, mid - waist);
        ctx.lineTo(cx, mid + waist);
        ctx.quadraticCurveTo(cx + dir * L * 0.18, mid + half, a - dir * 10, mid + half);
        ctx.lineTo(a, mid + 24); ctx.lineTo(a + dir * 34, mid + 24); ctx.closePath(); ctx.fill(); ctx.stroke();
      };
      if (broken) { side(-1); side(1); } else outline();
      ctx.fillStyle = c.ink2; ctx.font = '12px ' + c.font; ctx.textAlign = 'center';
      ctx.fillText(broken ? 'broken' : 'test piece (stretch exaggerated)', w / 2, h - 4);
    } });

    body.append(W.h('div', { class: 'w-row' }, pull.el, unload));
    const out = W.readout([['st', 'State'], ['sig', 'Stress'], ['eps', 'Strain'], ['en', 'Energy taken in per m³'], ['perm', 'Permanent strain if unloaded']]);
    body.append(out.el, W.h('p', { class: 'w-note', text: 'Typical shapes, not one sample\'s data. Try: pull mild steel past the yield point, press Unload, then look at the elastic part and compare two materials.' }));

    function update() {
      const m = MAT[s.mat], e = strain(), sig = m.f(e), perm = Math.max(0, e - sig / m.E);
      const st = s.off ? 'unloaded' + (e >= m.ef * 0.9999 ? ' (broken)' : '') : state(s.mat, e);
      out.set('st', st);
      out.set('sig', s.off ? '0 MPa (was ' + W.fmt(sig, 3) + ' MPa)' : W.fmt(sig, 3) + ' MPa');
      out.set('eps', W.fmt((s.off ? perm : e) * 100, 3) + ' %');
      out.set('en', W.fmt(energy(s.mat, e), 3) + ' MJ');
      out.set('perm', W.fmt(perm < 0.00001 ? 0 : perm * 100, 3) + ' %');
      pull.input.setAttribute('aria-valuetext', 'strain ' + W.fmt(e * 100, 3) + ' percent, stress ' + W.fmt(sig, 3) + ' megapascals, ' + st);
      plot.describe = () => 'Stress against strain for ' + m.name + (s.cmp ? ', compared with ' + MAT[s.cmp].name : '') + '. Point marked at strain ' + W.fmt(e * 100, 3) + ' percent, stress ' + W.fmt(sig, 3) + ' megapascals: ' + st + '.';
      plot.redraw(); piece.redraw();
    }
    update();
  });
})();
