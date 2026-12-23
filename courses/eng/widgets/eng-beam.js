/* eng-beam: shear force and bending moment diagrams for one beam. Owner: gold chapter eng.beams.
   data-mode="simple|overhang|cantilever" data-l (length, m) data-p (point load, kN) data-a (its position, m)
   data-u (distributed load over the whole beam, kN/m) data-b (position of support B, m, overhang only) data-x (section, m)
   Signs: V = up minus down on the left part; M sagging positive, drawn above the axis. */
(function () {
  'use strict';
  const solve = (s) => {
    const { mode, L, P, a, w, b } = s;
    let RA, RB = 0, MA = 0;
    if (mode === 'cantilever') { RA = P + w * L; MA = -(P * a + w * L * L / 2); }
    else { RB = (P * a + w * L * L / 2) / b; RA = P + w * L - RB; }
    // side = -1 just left of x, +1 just right
    const V = (x, side) => RA - w * x - ((x > a || (x === a && side > 0)) ? P : 0) +
      (mode !== 'cantilever' && (x > b || (x === b && side > 0)) ? RB : 0);
    const M = (x) => MA + RA * x - w * x * x / 2 - (x > a ? P * (x - a) : 0) +
      (mode !== 'cantilever' && x > b ? RB * (x - b) : 0);
    // turning points: V = 0 inside each length, and the ends of each length
    const cuts = [0, a, L].concat(mode === 'cantilever' ? [] : [b]).filter((v, i, r) => v >= 0 && v <= L && r.indexOf(v) === i).sort((p, q) => p - q);
    const pts = cuts.slice();
    for (let i = 0; i < cuts.length - 1; i++) {
      const v0 = V(cuts[i], 1);
      if (w > 0) { const z = cuts[i] + v0 / w; if (z > cuts[i] && z < cuts[i + 1]) pts.push(z); }
    }
    let hi = 0, lo = 0;
    pts.forEach((x) => { if (M(x) > M(hi)) hi = x; if (M(x) < M(lo)) lo = x; });
    return { RA, RB, MA, V, M, cuts, pts, hi, lo };
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { solve }; return; }

  W.register('eng-beam', function (el, opts) {
    const { body } = W.frame(el, 'Beam diagrams', 'Move the loads and the section, and watch V and M follow');
    const num = (v, d, lo, hi) => { const n = parseFloat(v); return isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d; };
    const s = { mode: ['simple', 'overhang', 'cantilever'].includes(opts.mode) ? opts.mode : 'simple' };
    s.L = num(opts.l, 6, 1, 12); s.P = num(opts.p, 12, 0, 40); s.a = num(opts.a, s.L / 3, 0, s.L); s.w = num(opts.u, 0, 0, 10);
    let over = num(opts.b, 0.75 * s.L, 0.5 * s.L, s.L); let x = num(opts.x, s.L / 2, 0, s.L);
    s.b = s.mode === 'overhang' ? over : s.L;
    const f1 = (v) => { const t = W.fix(Math.abs(v) < 0.05 ? 0 : v, 1); return String(t).replace('-', '−'); };

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Type of beam' });
    const names = { simple: 'Simply supported', overhang: 'Overhanging', cantilever: 'Cantilever' };
    const btn = {};
    Object.keys(names).forEach((k) => {
      btn[k] = W.h('button', { class: 'w-tab', type: 'button', text: names[k], 'aria-pressed': String(k === s.mode), onclick: () => {
        s.mode = k; s.b = k === 'overhang' ? over : s.L;
        Object.keys(btn).forEach((j) => btn[j].setAttribute('aria-pressed', String(j === k)));
        bCtl.el.style.display = k === 'overhang' ? '' : 'none'; update();
      } });
      tabs.append(btn[k]);
    });
    body.append(tabs);
    const row = W.h('div', { class: 'w-row' });
    const sl = (label, min, max, step, value, unit, fn) => W.slider({ label, min, max, step, value, fmt: (v) => W.fix(v, 1) + ' ' + unit, oninput: (v) => { fn(+v); update(); } });
    const pCtl = sl('Point load P', 0, 40, 1, s.P, 'kN', (v) => { s.P = v; });
    const aCtl = sl('Position of P', 0, s.L, 0.1, s.a, 'm', (v) => { s.a = v; });
    const wCtl = sl('Distributed load w', 0, 10, 0.5, s.w, 'kN/m', (v) => { s.w = v; });
    const bCtl = sl('Position of support B', 0.5 * s.L, s.L, 0.1, over, 'm', (v) => { over = v; s.b = v; });
    const xCtl = sl('Section x', 0, s.L, 0.05, x, 'm', (v) => { x = v; });
    bCtl.el.style.display = s.mode === 'overhang' ? '' : 'none';
    row.append(pCtl.el, aCtl.el, wCtl.el, bCtl.el, xCtl.el); body.append(row);

    let r = solve(s), geo = null;
    const nice = (m) => { if (!(m > 0)) return 1; const e = Math.pow(10, Math.floor(Math.log10(m))); return [1, 1.5, 2, 3, 4, 5, 6, 8, 10].map((k) => k * e).find((v) => v >= m * 0.999); };
    const describe = () => {
      const sup = s.mode === 'cantilever' ? 'Cantilever built in at the left end. Wall force ' + f1(r.RA) + ' kN up, wall moment ' + f1(Math.abs(r.MA)) + ' kN m hogging.'
        : names[s.mode] + ' beam. Reactions ' + f1(r.RA) + ' kN at A and ' + f1(r.RB) + ' kN at B.';
      return sup + ' Largest sagging moment ' + f1(r.M(r.hi)) + ' kN m at ' + f1(r.hi) + ' m; largest hogging moment ' + f1(Math.abs(r.M(r.lo))) + ' kN m' + (r.M(r.lo) < -0.05 ? ' at ' + f1(r.lo) + ' m' : '') + '. At the section ' + W.fix(x, 2) + ' m: V ' + f1(r.V(x, 1)) + ' kN, M ' + f1(r.M(x)) + ' kN m.';
    };
    const c = W.canvas(body, { height: 430, label: 'Loading diagram, shear force diagram and bending moment diagram, one above the other', describe, draw(ctx, w, h, k) {
      ctx.clearRect(0, 0, w, h); if (w < 80 || h < 80) return;
      const x0 = 34, x1 = w - 34, X = (v) => x0 + (x1 - x0) * v / s.L; geo = { x0, x1 };
      const font = (n, b) => { ctx.font = (b ? '600 ' : '') + n + 'px ' + k.font; };
      const line = (pts, col, lw, dash) => { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash(dash || []); ctx.beginPath(); pts.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.stroke(); ctx.setLineDash([]); };
      const head = (px, py, dir, col) => { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px - 5, py - 9 * dir); ctx.lineTo(px + 5, py - 9 * dir); ctx.closePath(); ctx.fill(); };
      const say = (t, px, py, col, al) => { ctx.textAlign = al || 'center'; const m = ctx.measureText(t).width; let lx = px; if (al !== 'left' && al !== 'right') lx = Math.min(w - 4 - m / 2, Math.max(4 + m / 2, px)); ctx.fillStyle = k.sheet; ctx.globalAlpha = 0.8; const bx = ctx.textAlign === 'left' ? lx : ctx.textAlign === 'right' ? lx - m : lx - m / 2; ctx.fillRect(bx - 2, py - 11, m + 4, 14); ctx.globalAlpha = 1; ctx.fillStyle = col; ctx.fillText(t, lx, py); };
      // section line first, so that every label sits on top of it
      const y = 74; font(13); line([[X(x), y - 6], [X(x), 402]], k.red, 1.5, [5, 4]);
      // loading
      if (s.w > 0) { line([[X(0), y - 20], [X(s.L), y - 20]], k.sc2, 1.5); const m = Math.max(4, Math.round((x1 - x0) / 34)); for (let i = 0; i <= m; i++) { const px = x0 + (x1 - x0) * i / m; line([[px, y - 20], [px, y - 8]], k.sc2, 1.5); head(px, y - 3, 1, k.sc2); } }
      line([[X(0), y], [X(s.L), y]], k.ink, 4);
      if (s.P > 0) { line([[X(s.a), y - 44], [X(s.a), y - 10]], k.sc, 2.5); head(X(s.a), y - 3, 1, k.sc); }
      if (s.mode === 'cantilever') { line([[x0, y - 20], [x0, y + 20]], k.ink, 3); for (let i = 0; i < 5; i++) line([[x0, y - 18 + i * 8], [x0 - 8, y - 11 + i * 8]], k.ink2, 1); }
      else { ctx.strokeStyle = k.ink; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(X(0), y + 2); ctx.lineTo(X(0) - 8, y + 15); ctx.lineTo(X(0) + 8, y + 15); ctx.closePath(); ctx.stroke(); ctx.beginPath(); ctx.arc(X(s.b), y + 8.5, 6, 0, 7); ctx.stroke(); }
      if (s.P > 0) say('P = ' + f1(s.P) + ' kN', X(s.a), y - 50, k.ink);
      if (s.w > 0) { const right = X(s.a) < (x0 + x1) / 2; say('w = ' + f1(s.w) + ' kN/m', right ? x1 : x0, s.P > 0 && w < 420 ? 10 : y - 26, k.ink, right ? 'right' : 'left'); }
      say((s.mode === 'cantilever' ? 'wall: ' : 'A: ') + f1(r.RA) + ' kN' + (s.mode === 'cantilever' ? ', ' + f1(Math.abs(r.MA)) + ' kN m' : ''), Math.max(4, X(0) - 26), y + 33, k.ink, 'left');
      if (s.mode !== 'cantilever') say('B: ' + f1(r.RB) + ' kN', X(s.b) + 26 > w - 4 ? w - 4 : X(s.b) + 26, y + 33, k.ink, 'right');
      // diagrams
      const plot = (top, height, f, pts, name, col, both) => {
        let hi = 0, lo = 0; pts.forEach((p) => { hi = Math.max(hi, p[1]); lo = Math.min(lo, p[1]); });
        const span = nice(hi - lo) || 1, sc = height / Math.max(span, hi - lo, 1e-9), z = top + hi * sc;
        ctx.fillStyle = col; ctx.globalAlpha = 0.16; ctx.beginPath(); ctx.moveTo(X(0), z); pts.forEach((p) => ctx.lineTo(X(p[0]), z - p[1] * sc)); ctx.lineTo(X(s.L), z); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
        line([[X(0), z]].concat(pts.map((p) => [X(p[0]), z - p[1] * sc]), [[X(s.L), z]]), col, 2.2); line([[x0 - 8, z], [x1 + 8, z]], k.ink2, 1.2);
        font(13, true); say(name, 4, top - 20, k.ink, 'left'); font(13);
        return { z, sc, hi, lo };
      };
      const vp = [], mp = []; const N = 60;
      for (let i = 0; i < r.cuts.length - 1; i++) { vp.push([r.cuts[i], r.V(r.cuts[i], 1)]); vp.push([r.cuts[i + 1], r.V(r.cuts[i + 1], -1)]); }
      for (let i = 0; i <= N; i++) mp.push([s.L * i / N, r.M(s.L * i / N)]); r.pts.forEach((q) => mp.push([q, r.M(q)])); mp.sort((p, q) => p[0] - q[0]);
      const v = plot(160, 84, r.V, vp, 'Shear force V / kN', k.sc);
      const vmax = vp.reduce((p, q) => (q[1] > p[1] ? q : p)), vmin = vp.reduce((p, q) => (q[1] < p[1] ? q : p));
      if (vmax[1] > 0.05) say(f1(vmax[1]), X(vmax[0]) + (vmax[0] < s.L / 2 ? 16 : -16), v.z - vmax[1] * v.sc - 5, k.ink); if (vmin[1] < -0.05) say(f1(vmin[1]), X(vmin[0]) + (vmin[0] < s.L / 2 ? 16 : -16), v.z - vmin[1] * v.sc + 14, k.ink);
      const m = plot(306, 90, r.M, mp, 'Bending moment M / kN m', k.sc2);
      const Mh = r.M(r.hi), Ml = r.M(r.lo);
      if (Mh > 0.05) say(f1(Mh), X(r.hi), m.z - Mh * m.sc - 5, k.ink); if (Ml < -0.05) say(f1(Ml), X(r.lo) + (r.lo < 0.1 * s.L ? 22 : 0), m.z - Ml * m.sc + 14, k.ink);
      // section
      ctx.fillStyle = k.red; [[v.z - r.V(x, 1) * v.sc], [m.z - r.M(x) * m.sc]].forEach((q) => { ctx.beginPath(); ctx.arc(X(x), q[0], 4, 0, 7); ctx.fill(); });
      say('x = ' + W.fix(x, 2) + ' m', X(x), h - 6, k.ink);
    } });
    const out = W.h('div', { class: 'w-out' });
    const sv = W.stat('V at the section'), sm = W.stat('M at the section', true), sh = W.stat('Largest |M|');
    out.append(sv.el, sm.el, sh.el); body.append(out);
    body.append(W.h('p', { class: 'w-note', text: 'Try: slide the section to where V crosses zero and read M. Simple beam theory: the beam is straight, the loads are vertical and w covers the whole beam.' }));
    W.drag(c.wrap, { hit: (px) => (geo && px > geo.x0 - 12 && px < geo.x1 + 12 ? 'x' : null), move: (t, px) => { if (!geo) return; x = Math.round(Math.min(s.L, Math.max(0, (px - geo.x0) / (geo.x1 - geo.x0) * s.L)) * 20) / 20; xCtl.set(x); update(); } });
    function update() {
      r = solve(s); const big = Math.abs(r.M(r.lo)) > r.M(r.hi) ? r.lo : r.hi;
      sv.set(f1(r.V(x, 1)) + ' kN'); sm.set(f1(r.M(x)) + ' kN m'); sh.set(f1(Math.abs(r.M(big))) + ' kN m at x = ' + W.fix(big, 2) + ' m'); c.redraw();
    }
    update();
  });
})();
