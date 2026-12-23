/* eng-section: compare cross-sections in bending or torsion. Owner: package P3 (eng.bending, eng.torsion).
   data-shape="rect|box|circle|tube|i" data-m (bending moment or torque, kN m, default 10) data-mode="bend|torsion"
   (torsion allows circle and tube only). Dimensions in mm; I-section without root radius.
   Bending: stress = M/Z, Z = I/(depth/2). Torsion: stress = T r/J. Mass per metre in steel, 7850 kg/m^3. */
(function () {
  'use strict';
  const PI = Math.PI;
  // returns { A, I (second moment, or J in torsion), Z, H (depth), W (width), ri, ro, mass, sq } or { err }
  const props = (shape, q, mode) => {
    let A, I, H, Wd, ri = 0;
    if (shape === 'rect') { A = q.b * q.d; I = q.b * q.d ** 3 / 12; H = q.d; Wd = q.b; }
    else if (shape === 'box') {
      if (!(2 * q.t < q.b && 2 * q.t < q.d)) return { err: 'The wall is too thick: twice t must be less than both b and d.' };
      const bi = q.b - 2 * q.t, di = q.d - 2 * q.t;
      A = q.b * q.d - bi * di; I = (q.b * q.d ** 3 - bi * di ** 3) / 12; H = q.d; Wd = q.b;
    } else if (shape === 'circle') { A = PI * q.d ** 2 / 4; I = PI * q.d ** 4 / 64; H = Wd = q.d; }
    else if (shape === 'tube') {
      if (!(2 * q.t < q.d)) return { err: 'The wall is too thick: twice t must be less than the diameter d.' };
      const di = q.d - 2 * q.t; ri = di / 2;
      A = PI * (q.d ** 2 - di ** 2) / 4; I = PI * (q.d ** 4 - di ** 4) / 64; H = Wd = q.d;
    } else {
      if (!(2 * q.T < q.D)) return { err: 'The flanges are too thick: twice T must be less than the depth D.' };
      if (!(q.t <= q.B)) return { err: 'The web is wider than the flange: t must not be more than B.' };
      const hw = q.D - 2 * q.T;
      A = 2 * q.B * q.T + hw * q.t; I = (q.B * q.D ** 3 - (q.B - q.t) * hw ** 3) / 12; H = q.D; Wd = q.B;
    }
    if (mode === 'torsion') I *= 2; // J = 2I for a circle or ring
    const Z = I / (H / 2);
    const side = Math.sqrt(A), dc = Math.sqrt(4 * A / PI);
    const sq = mode === 'torsion' ? { H: dc, I: PI * dc ** 4 / 32, Z: PI * dc ** 3 / 16 } : { H: side, I: side ** 4 / 12, Z: side ** 3 / 6 };
    return { A, I, Z, H, W: Wd, ri, ro: H / 2, mass: A * 1e-6 * 7850, sq };
  };
  const stress = (M, Z) => M * 1e6 / Z; // M in kN m, Z in mm^3 -> MPa
  if (typeof module !== 'undefined' && module.exports) { module.exports = { props, stress }; return; }

  const DIMS = {
    rect: [['b', 'Width b', 10, 200, 1, 50], ['d', 'Depth d', 10, 300, 1, 100]],
    box: [['b', 'Width b', 20, 200, 1, 80], ['d', 'Depth d', 20, 300, 1, 120], ['t', 'Wall t', 1, 30, 0.5, 6]],
    circle: [['d', 'Diameter d', 10, 200, 1, 60]],
    tube: [['d', 'Outer diameter d', 20, 250, 1, 60], ['t', 'Wall t', 1, 40, 0.5, 5]],
    i: [['D', 'Depth D', 50, 450, 1, 203], ['B', 'Flange width B', 30, 250, 1, 133], ['T', 'Flange thickness T', 3, 30, 0.1, 7.8], ['t', 'Web thickness t', 2, 20, 0.1, 5.7]]
  };
  const NAMES = { rect: 'Rectangle', box: 'Box', circle: 'Solid circle', tube: 'Tube', i: 'I-section' };

  W.register('eng-section', function (el, opts) {
    const mode = opts.mode === 'torsion' ? 'torsion' : 'bend';
    const tor = mode === 'torsion';
    const shapes = tor ? ['circle', 'tube'] : ['rect', 'box', 'circle', 'tube', 'i'];
    let shape = shapes.includes(opts.shape) ? opts.shape : (tor ? 'circle' : 'rect');
    const top = tor ? 20 : 100;
    let M = parseFloat(opts.m); M = isFinite(M) ? Math.min(top, Math.max(0, M)) : 10;
    let compare = false;
    const q = {};
    Object.keys(DIMS).forEach((s) => { q[s] = {}; DIMS[s].forEach((d) => { q[s][d[0]] = d[5]; }); });

    const { body } = W.frame(el, tor ? 'Shafts in torsion' : 'Beam cross-sections', tor ? 'Change the shaft and watch the shear stress' : 'Change the shape and watch I, Z and the bending stress');
    const fm = (v) => String(W.fmt(v, 3));
    const sqName = tor ? 'solid round bar' : 'solid square';
    const sym = tor ? 'τ' : 'σ';

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Shape of the cross-section' });
    const btn = {};
    shapes.forEach((k) => {
      btn[k] = W.h('button', { class: 'w-tab', type: 'button', text: NAMES[k], 'aria-pressed': String(k === shape), onclick: () => {
        shape = k;
        shapes.forEach((j) => btn[j].setAttribute('aria-pressed', String(j === k)));
        controls(); update();
      } });
      tabs.append(btn[k]);
    });
    body.append(tabs);
    const row = W.h('div', { class: 'w-row' });
    body.append(row);
    const controls = () => {
      row.textContent = '';
      DIMS[shape].forEach(([key, label, lo, hi, step]) => {
        row.append(W.slider({ label, min: lo, max: hi, step, value: q[shape][key], fmt: (v) => fm(+v) + ' mm', oninput: (v) => { q[shape][key] = +v; update(); } }).el);
      });
    };
    const row2 = W.h('div', { class: 'w-row' });
    row2.append(W.slider({ label: tor ? 'Torque T' : 'Bending moment M', min: 0, max: top, step: tor ? 0.1 : 0.5, value: M, fmt: (v) => fm(+v) + ' kN m', oninput: (v) => { M = +v; update(); } }).el);
    const cb = W.h('input', { type: 'checkbox', onchange: () => { compare = cb.checked; update(); } });
    row2.append(W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, cb, W.h('span', { class: 'w-lab', text: 'Draw a ' + sqName + ' of the same area' })));
    body.append(row2);
    const err = W.h('p', { class: 'w-err', 'aria-live': 'polite' });
    body.append(err);

    let p = props(shape, q[shape], mode);
    const figs = W.h('div', { style: { display: 'flex', flexWrap: 'wrap', gap: '8px' } });
    const left = W.h('div', { style: { flex: '1 1 250px', minWidth: '0' } }), right = W.h('div', { style: { flex: '1 1 250px', minWidth: '0' } });
    figs.append(left, right); body.append(figs);

    const scaleOf = (w, h) => {
      const hm = Math.max(p.H, compare ? p.sq.H : 0), wm = Math.max(p.W, compare ? p.sq.H : 0);
      return Math.min((w - 70) / wm, (h - 74) / hm);
    };
    const say = (ctx, k, t, x, y, al, col) => { ctx.textAlign = al || 'center'; ctx.fillStyle = col || k.ink; ctx.fillText(t, x, y); };
    const line = (ctx, x1, y1, x2, y2, col, lw, dash) => { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash(dash || []); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.setLineDash([]); };

    const c1 = W.canvas(left, { height: 290, label: 'Cross-section drawn to scale',
      describe: () => (p.err ? p.err : NAMES[shape] + ', ' + fm(p.W) + ' mm wide and ' + fm(p.H) + ' mm deep, area ' + fm(p.A) + ' square millimetres' + (compare ? ', with a ' + sqName + ' of the same area, ' + fm(p.sq.H) + ' mm across, drawn dashed' : '') + '.'),
      draw(ctx, w, h, k) {
        ctx.clearRect(0, 0, w, h); if (w < 100 || h < 100 || p.err) return;
        const s = scaleOf(w, h), cx = w / 2, cy = h / 2 + 4, d = q[shape];
        ctx.font = '13px ' + k.font;
        ctx.beginPath();
        const box = (bw, bh, hole) => { const x = cx - bw * s / 2, y = cy - bh * s / 2; if (hole) { ctx.moveTo(x, y); ctx.lineTo(x, y + bh * s); ctx.lineTo(x + bw * s, y + bh * s); ctx.lineTo(x + bw * s, y); ctx.closePath(); } else ctx.rect(x, y, bw * s, bh * s); };
        if (shape === 'rect') box(d.b, d.d);
        else if (shape === 'box') { box(d.b, d.d); box(d.b - 2 * d.t, d.d - 2 * d.t, true); }
        else if (shape === 'circle' || shape === 'tube') { ctx.arc(cx, cy, p.ro * s, 0, 2 * PI); if (p.ri > 0) { ctx.moveTo(cx + p.ri * s, cy); ctx.arc(cx, cy, p.ri * s, 0, 2 * PI, true); } }
        else {
          const hb = d.B / 2, ht = d.t / 2, o = d.D / 2, n = o - d.T;
          [[-hb, -o], [hb, -o], [hb, -n], [ht, -n], [ht, n], [hb, n], [hb, o], [-hb, o], [-hb, n], [-ht, n], [-ht, -n], [-hb, -n]].forEach((pt, i) => (i ? ctx.lineTo(cx + pt[0] * s, cy + pt[1] * s) : ctx.moveTo(cx + pt[0] * s, cy + pt[1] * s)));
          ctx.closePath();
        }
        ctx.globalAlpha = 0.22; ctx.fillStyle = k.sc; ctx.fill(); ctx.globalAlpha = 1; ctx.strokeStyle = k.ink; ctx.lineWidth = 1.5; ctx.stroke();
        if (compare) {
          ctx.strokeStyle = k.sc2; ctx.lineWidth = 2; ctx.setLineDash([5, 4]); ctx.beginPath();
          if (tor) ctx.arc(cx, cy, p.sq.H * s / 2, 0, 2 * PI); else ctx.rect(cx - p.sq.H * s / 2, cy - p.sq.H * s / 2, p.sq.H * s, p.sq.H * s);
          ctx.stroke(); ctx.setLineDash([]);
        }
        if (tor) { ctx.fillStyle = k.ink; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, 2 * PI); ctx.fill(); }
        else line(ctx, 10, cy, w - 10, cy, k.ink2, 1, [6, 4]);
        say(ctx, k, tor ? 'section: axis of twist at the dot' : 'section: neutral axis dashed', cx, 16);
        say(ctx, k, shape === 'circle' || shape === 'tube' ? 'outer diameter ' + fm(p.H) + ' mm' : 'width ' + fm(p.W) + ' mm, depth ' + fm(p.H) + ' mm', cx, h - 8);
      } });

    const c2 = W.canvas(right, { height: 290, label: tor ? 'Shear stress against radius' : 'Bending stress over the depth of the section',
      describe: () => {
        if (p.err) return p.err;
        const t = tor ? 'Shear stress rises in a straight line with radius, from ' + fm(stress(M, p.Z) * p.ri / p.ro) + ' MPa at the inner radius to ' + fm(stress(M, p.Z)) + ' MPa at the surface.'
          : 'Stress is zero at the neutral axis and rises in straight lines to ' + fm(stress(M, p.Z)) + ' MPa compression at the top and tension at the bottom.';
        return t + (compare ? ' The ' + sqName + ' of the same area reaches ' + fm(stress(M, p.sq.Z)) + ' MPa.' : '');
      },
      draw(ctx, w, h, k) {
        ctx.clearRect(0, 0, w, h); if (w < 100 || h < 100 || p.err) return;
        const s = scaleOf(w, h), cy = h / 2 + 4;
        ctx.font = '13px ' + k.font;
        const sm = stress(M, p.Z), ss = stress(M, p.sq.Z), hi = Math.max(sm, compare ? ss : 0) || 1;
        if (tor) {
          const x0 = 36, x1 = w - 16, yb = h - 40, yt = 40, rm = Math.max(p.ro, compare ? p.sq.H / 2 : 0);
          const X = (r) => x0 + (x1 - x0) * r / rm, Y = (v) => yb - (yb - yt) * v / hi;
          line(ctx, x0, yb, x1, yb, k.ink2, 1.2); line(ctx, x0, yb, x0, yt - 8, k.ink2, 1.2);
          ctx.fillStyle = k.sc; ctx.globalAlpha = 0.18; ctx.beginPath(); ctx.moveTo(X(p.ri), yb); ctx.lineTo(X(p.ri), Y(sm * p.ri / p.ro)); ctx.lineTo(X(p.ro), Y(sm)); ctx.lineTo(X(p.ro), yb); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
          if (p.ri > 0) line(ctx, X(0), yb, X(p.ri), Y(sm * p.ri / p.ro), k.sc, 1.2, [3, 4]);
          line(ctx, X(p.ri), Y(sm * p.ri / p.ro), X(p.ro), Y(sm), k.sc, 2.5);
          if (compare) line(ctx, X(0), yb, X(p.sq.H / 2), Y(ss), k.sc2, 2, [5, 4]);
          say(ctx, k, 'τ max = ' + fm(sm) + ' MPa', x0 + 6, 16, 'left');
          if (compare) say(ctx, k, 'dashed bar: ' + fm(ss) + ' MPa', x0 + 6, 32, 'left');
          say(ctx, k, '0', x0, yb + 16); say(ctx, k, 'radius ' + fm(rm) + ' mm', x1, yb + 16, 'right');
        } else {
          const cx = w / 2, half = w / 2 - 14, X = (v) => half * v / hi;
          const tri = (y, v, col, fill, dash) => {
            ctx.beginPath(); ctx.moveTo(cx, cy - y); ctx.lineTo(cx - X(v), cy - y); ctx.lineTo(cx + X(v), cy + y); ctx.lineTo(cx, cy + y); ctx.closePath();
            if (fill) { ctx.fillStyle = col; ctx.globalAlpha = 0.18; ctx.fill(); ctx.globalAlpha = 1; }
            line(ctx, cx - X(v), cy - y, cx + X(v), cy + y, col, 2.2, dash);
          };
          tri(p.H * s / 2, sm, k.sc, true);
          if (compare) tri(p.sq.H * s / 2, ss, k.sc2, false, [5, 4]);
          line(ctx, cx, 24, cx, h - 24, k.ink2, 1.2); line(ctx, 8, cy, w - 8, cy, k.ink2, 1, [6, 4]);
          say(ctx, k, 'compression ' + fm(sm) + ' MPa', 4, 16, 'left');
          say(ctx, k, 'tension ' + fm(sm) + ' MPa', w - 4, h - 8, 'right');
          if (compare) say(ctx, k, 'dashed square: ' + fm(ss) + ' MPa', w - 4, 34, 'right', k.ink);
        }
      } });

    const out = W.h('div', { class: 'w-out' });
    const limit = tor ? 165 : 275;
    const stA = W.stat('Area'), stI = W.stat(tor ? 'Polar second moment J' : 'Second moment of area I'), stZ = W.stat(tor ? 'J ÷ outer radius' : 'Section modulus Z'), stS = W.stat(tor ? 'Greatest shear stress' : 'Greatest bending stress', true), stM = W.stat('Mass per metre (steel)'), stR = W.stat((tor ? 'J ÷ r' : 'Z') + ' compared with a ' + sqName + ', same area');
    out.append(stA.el, stI.el, stZ.el, stS.el, stM.el, stR.el); body.append(out);
    body.append(W.h('p', { class: 'w-note', text: tor ? 'Try: start with a thick wall and thin it: at first the stress barely rises although much metal has gone. Elastic theory, round sections only. Shear yield of S275 steel is taken as about 165 MPa (0.6 × 275).' : 'Try: keep the area and move material away from the neutral axis. Elastic theory; the I-section has no corner radius, so it reads slightly below steel tables. 275 MPa is the yield stress of S275 steel.' }));

    function update() {
      p = props(shape, q[shape], mode);
      err.textContent = p.err || '';
      if (p.err) { [stA, stI, stZ, stS, stM, stR].forEach((t) => t.set('–')); }
      else {
        const sm = stress(M, p.Z);
        stA.set(fm(p.A) + ' mm²'); stI.set(fm(p.I / 1e4) + ' cm⁴'); stZ.set(fm(p.Z / 1e3) + ' cm³');
        stS.set(fm(sm) + ' MPa, ' + (sm > limit ? 'above ' : sm < limit ? 'below ' : 'equal to ') + limit + ' MPa');
        stM.set(fm(p.mass) + ' kg'); stR.set(fm(p.Z / p.sq.Z) + ' times');
      }
      c1.redraw(); c2.redraw();
    }
    controls(); update();
  });
})();
