/* eng-linkage: slider-crank and four-bar linkage, animated with output graphs. Owner: package P6 (eng.mechanics).
   data-type="slider|fourbar". slider: data-r, data-l (mm), data-rpm. fourbar: data-ground, data-crank,
   data-coupler, data-rocker (mm). Crank angle theta is anticlockwise from the line O2 to O4 (or the slider line).
   Node test: data/eng-linkage.test.js. */
(function () {
  'use strict';
  const PI = Math.PI, TAU = 2 * PI, DEG = 180 / PI;

  // position x (same unit as r, l), velocity and acceleration for crank speed w (rad/s)
  function slider(r, l, th, w) {
    const s = Math.sin(th), c = Math.cos(th), q = Math.sqrt(l * l - r * r * s * s);
    const x = r * c + q;
    const d1 = -r * s - r * r * s * c / q;
    const d2 = -r * c - r * r * (c * c - s * s) / q - Math.pow(r, 4) * s * s * c * c / (q * q * q);
    return { x, v: d1 * w, a: d2 * w * w, pin: [r * c, r * s] };
  }

  // which input angles can a four-bar reach? returns {full, lo, hi} in radians, or null if it cannot be assembled
  function inputRange(g, a, b, c) {
    const cosMin = (a * a + g * g - (b + c) * (b + c)) / (2 * a * g); // cos(theta) must be >= this
    const cosMax = (a * a + g * g - (b - c) * (b - c)) / (2 * a * g); // and <= this
    const eps = 1e-12;
    if (cosMin > 1 + eps || cosMax < -1 - eps) return null;
    const tMax = cosMin <= -1 + eps ? PI : Math.acos(Math.min(1, cosMin));
    const tMin = cosMax >= 1 - eps ? 0 : Math.acos(Math.max(-1, cosMax));
    if (tMin === 0 && tMax === PI) return { full: true, lo: 0, hi: TAU };
    if (tMin === 0) return { full: false, lo: -tMax, hi: tMax };
    if (tMax === PI) return { full: false, lo: tMin, hi: TAU - tMin };
    return { full: false, lo: tMin, hi: tMax };
  }

  function fourbar(g, a, b, c, th) {
    const A = [a * Math.cos(th), a * Math.sin(th)], O4 = [g, 0];
    const dx = O4[0] - A[0], dy = O4[1] - A[1], d = Math.hypot(dx, dy);
    if (d < 1e-12 || d > b + c + 1e-9 || d < Math.abs(b - c) - 1e-9) return null;
    const along = (b * b - c * c + d * d) / (2 * d), h = Math.sqrt(Math.max(0, b * b - along * along));
    const ux = dx / d, uy = dy / d;
    const B = [A[0] + along * ux - h * uy, A[1] + along * uy + h * ux];
    // coupler point: half-way along the coupler and a quarter of its length to one side
    const cx = (B[0] - A[0]) / b, cy = (B[1] - A[1]) / b;
    const P = [A[0] + b * (0.5 * cx - 0.25 * cy), A[1] + b * (0.5 * cy + 0.25 * cx)];
    return { A, B, O4, P, psi: Math.atan2(B[1], g - B[0]) };
  }

  function grashof(g, a, b, c) {
    const L = [g, a, b, c], s = Math.min.apply(null, L), m = Math.max.apply(null, L);
    const diff = (g + a + b + c) - 2 * (s + m); // other two minus (shortest + longest)
    if (diff < -1e-9) return { ok: false, type: 'triple rocker' };
    let type;
    if (Math.abs(diff) <= 1e-9) type = 'change-point linkage';
    else if (s === g) type = 'double crank';
    else if (s === a) type = 'crank-rocker (the input is the crank)';
    else if (s === c) type = 'crank-rocker (the output link is the crank)';
    else type = 'double rocker (the coupler turns fully)';
    return { ok: true, type };
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { slider, fourbar, inputRange, grashof }; return; }

  W.register('eng-linkage', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    const s = {
      type: opts.type === 'fourbar' ? 'fourbar' : 'slider',
      r: num(opts.r, 45, 10, 100), l: num(opts.l, 150, 30, 300), rpm: num(opts.rpm, 3000, 100, 6000),
      g: num(opts.ground, 100, 10, 200), a: num(opts.crank, 40, 10, 200), b: num(opts.coupler, 120, 10, 200), c: num(opts.rocker, 80, 10, 200),
      deg: 60
    };
    const { body } = W.frame(el, 'Cranks and linkages', 'Turn the crank and follow the output');
    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Type of linkage' });
    const tabBtn = {};
    [['slider', 'Slider-crank'], ['fourbar', 'Four-bar']].forEach(([k, label]) => {
      tabBtn[k] = W.h('button', { class: 'w-tab', type: 'button', text: label, onclick: () => { s.type = k; update(); } });
      tabs.append(tabBtn[k]);
    });
    body.append(tabs);
    const row = W.h('div', { class: 'w-row' });
    body.append(row);
    const mm = (v) => v + ' mm';
    const make = (key, label, lo, hi, step, fmt, types) => {
      const sl = W.slider({ label, min: lo, max: hi, step, value: s[key], fmt, oninput: (v) => { s[key] = +v; update(); } });
      row.append(sl.el);
      return { sl, key, types };
    };
    const ctl = [
      make('r', 'Crank radius r', 10, 100, 1, mm, 'slider'), make('l', 'Rod length l', 30, 300, 1, mm, 'slider'),
      make('rpm', 'Speed', 100, 6000, 100, (v) => v + ' rev/min', 'slider'),
      make('g', 'Ground', 10, 200, 1, mm, 'fourbar'), make('a', 'Crank (input)', 10, 200, 1, mm, 'fourbar'),
      make('b', 'Coupler', 10, 200, 1, mm, 'fourbar'), make('c', 'Rocker (output)', 10, 200, 1, mm, 'fourbar')
    ];
    const angle = W.slider({ label: 'Crank angle θ', min: -180, max: 360, step: 1, value: s.deg, fmt: (v) => ((Math.round(v) % 360) + 360) % 360 + '°', oninput: (v) => { s.deg = +v; stop(); frame(); } });
    body.append(angle.el);
    const msg = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    const err = W.h('p', { class: 'w-err', role: 'alert' });
    body.append(err);

    let ok = true, range = null, curve = [], trace = [], playing = false, anim = null, dir = 1;

    const blank = (ctx, w, h, col) => { ctx.font = '13px ' + col.font; ctx.fillStyle = col.ink2; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('Nothing to draw: change the lengths.', w / 2, h / 2); };
    const describeMech = () => {
      if (!ok) return err.textContent;
      if (s.type === 'slider') return 'Slider-crank with crank ' + s.r + ' millimetres and rod ' + s.l + ' millimetres, crank angle ' + Math.round(s.deg) + ' degrees. The piston is ' + W.fix(slider(s.r, s.l, s.deg / DEG, 0).x, 1) + ' millimetres from the crank centre.';
      const q = fourbar(s.g, s.a, s.b, s.c, s.deg / DEG);
      return 'Four-bar linkage with ground ' + s.g + ', crank ' + s.a + ', coupler ' + s.b + ' and rocker ' + s.c + ' millimetres. Crank angle ' + Math.round(s.deg) + ' degrees' + (q ? ', rocker angle ' + W.fix(q.psi * DEG, 1) + ' degrees.' : '.');
    };

    const mech = W.canvas(body, {
      height: 230, label: 'The linkage', describe: describeMech,
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 60 || h < 60) return;
        if (!ok) { blank(ctx, w, h, col); return; }
        const th = s.deg / DEG;
        const line = (p, q, c, lw, dash) => { ctx.strokeStyle = c; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.setLineDash(dash || []); ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); ctx.setLineDash([]); };
        const dot = (p, r) => { ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, TAU); ctx.fillStyle = col.sheet; ctx.fill(); ctx.strokeStyle = col.ink; ctx.lineWidth = 1.5; ctx.stroke(); };
        const text = (t, x, y, al) => { ctx.font = '12px ' + col.font; ctx.fillStyle = col.ink2; ctx.textAlign = al || 'center'; ctx.textBaseline = 'middle'; ctx.fillText(t, x, y); };
        if (s.type === 'slider') {
          const x0 = -s.r, x1 = s.l + s.r + s.r * 0.5;
          const k = Math.min((w - 24) / (x1 - x0), (h - 50) / (2 * Math.max(s.r, 14)));
          if (!(k > 0)) return;
          const ox = (w - k * (x1 - x0)) / 2 - k * x0, oy = h / 2;
          const T = (p) => [ox + k * p[0], oy - k * p[1]];
          const q = slider(s.r, s.l, th, 0), O = T([0, 0]), pin = T(q.pin), end = T([q.x, 0]);
          line(T([0, 0]), T([s.l + s.r, 0]), col.rule2, 1, [4, 4]);
          ctx.strokeStyle = col.rule2; ctx.lineWidth = 1; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.arc(O[0], O[1], s.r * k, 0, TAU); ctx.stroke(); ctx.setLineDash([]);
          const pw = Math.max(14, 0.4 * s.r * k), ph = Math.max(24, s.r * k);
          line([T([s.l - s.r, 0])[0] - pw / 2 - 2, oy - ph / 2 - 3], [T([s.l + s.r, 0])[0] + pw, oy - ph / 2 - 3], col.ink2, 2);
          line([T([s.l - s.r, 0])[0] - pw / 2 - 2, oy + ph / 2 + 3], [T([s.l + s.r, 0])[0] + pw, oy + ph / 2 + 3], col.ink2, 2);
          ctx.fillStyle = col.rule; ctx.fillRect(end[0] - pw / 2, oy - ph / 2, pw, ph); ctx.strokeStyle = col.ink; ctx.lineWidth = 1.2; ctx.strokeRect(end[0] - pw / 2, oy - ph / 2, pw, ph);
          line(O, pin, col.ink, 5); line(pin, end, col.sc, 4);
          [O, pin, end].forEach((p) => dot(p, 4));
          text('O', O[0], O[1] + 16); text('TDC', T([s.l + s.r, 0])[0], oy + ph / 2 + 16); text('BDC', T([s.l - s.r, 0])[0], oy + ph / 2 + 16);
          return;
        }
        let x0 = -s.a, x1 = Math.max(s.a, s.g), y0 = -s.a, y1 = s.a;
        curve.forEach((q) => [q.A, q.B, q.P].forEach((p) => { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); }));
        const k = Math.min((w - 40) / (x1 - x0), (h - 44) / (y1 - y0));
        if (!(k > 0)) return;
        const ox = (w - k * (x1 - x0)) / 2 - k * x0, oy = (h - k * (y1 - y0)) / 2 + k * y1 - 6;
        const T = (p) => [ox + k * p[0], oy - k * p[1]];
        const q = fourbar(s.g, s.a, s.b, s.c, th);
        if (!q) return;
        const O2 = T([0, 0]), O4 = T(q.O4), A = T(q.A), B = T(q.B), P = T(q.P);
        if (curve.length > 1) {
          ctx.strokeStyle = col.sc2; ctx.lineWidth = 1.5; ctx.beginPath();
          curve.forEach((u, i) => { const p = T(u.P); if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
          ctx.stroke();
        }
        line(O2, O4, col.ink2, 3, [7, 5]);
        ctx.globalAlpha = 0.25; ctx.fillStyle = col.sc; ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(P[0], P[1]); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
        line(A, P, col.sc, 1.5); line(B, P, col.sc, 1.5);
        line(O2, A, col.ink, 5); line(A, B, col.sc, 4); line(O4, B, col.ink, 4);
        [O2, O4, A, B].forEach((p) => dot(p, 4)); dot(P, 3);
        text('O₂', O2[0], O2[1] + 16); text('O₄', O4[0], O4[1] + 16);
      }
    });

    const describeGraph = () => {
      if (!ok || !trace.length) return err.textContent;
      const span = (key) => { const v = trace.map((p) => p[key]); return W.fmt(Math.min.apply(null, v), 3) + ' to ' + W.fmt(Math.max.apply(null, v), 3); };
      return s.type === 'slider'
        ? 'Against crank angle: position runs from ' + span('x') + ' millimetres, velocity from ' + span('v') + ' metres per second, acceleration from ' + span('a') + ' metres per second squared.'
        : 'Rocker angle against crank angle, from ' + span('psi') + ' degrees.';
    };
    const graph = W.canvas(body, {
      height: 300, label: 'Output against crank angle', describe: describeGraph,
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 80 || h < 80) return;
        if (!ok || !trace.length) { blank(ctx, w, h, col); return; }
        const panels = s.type === 'slider'
          ? [['x', 'position x / mm'], ['v', 'velocity / m s⁻¹'], ['a', 'acceleration / m s⁻²']]
          : [['psi', 'rocker angle / °']];
        const all = s.type === 'slider' || range.full, lo = all ? 0 : range.lo * DEG, hi = all ? 360 : range.hi * DEG;
        const L = 48, R = 10, ph = (h - 22) / panels.length;
        const X = (d) => L + (w - L - R) * (d - lo) / (hi - lo || 1);
        const now = (((s.deg - lo) % 360) + 360) % 360 + lo;
        panels.forEach(([key, label], i) => {
          const top = i * ph + 16, ht = ph - 24;
          const vals = trace.map((p) => p[key]);
          let mn = Math.min.apply(null, vals), mx = Math.max.apply(null, vals);
          if (mx - mn < 1e-9) { mx += 1; mn -= 1; }
          const pad = 0.08 * (mx - mn); mn -= pad; mx += pad;
          const Y = (v) => top + ht * (mx - v) / (mx - mn);
          ctx.strokeStyle = col.rule; ctx.lineWidth = 1; ctx.strokeRect(L, top, w - L - R, ht);
          if (mn < 0 && mx > 0) { ctx.strokeStyle = col.rule2; ctx.beginPath(); ctx.moveTo(L, Y(0)); ctx.lineTo(w - R, Y(0)); ctx.stroke(); }
          ctx.font = '11px ' + col.font; ctx.fillStyle = col.ink2; ctx.textBaseline = 'middle'; ctx.textAlign = 'right';
          ctx.fillText(W.fmt(Math.max.apply(null, vals), 3), L - 4, top + 6); ctx.fillText(W.fmt(Math.min.apply(null, vals), 3), L - 4, top + ht - 6);
          ctx.textAlign = 'left'; ctx.fillStyle = col.ink; ctx.fillText(label, L, top - 8);
          ctx.strokeStyle = i === 0 ? col.sc : col.sc2; ctx.lineWidth = 2; ctx.beginPath();
          trace.forEach((p, j) => { if (j) ctx.lineTo(X(p.d), Y(p[key])); else ctx.moveTo(X(p.d), Y(p[key])); });
          ctx.stroke();
          const cur = valueAt(now)[key];
          if (now <= hi + 1e-6 && isFinite(cur)) { ctx.fillStyle = col.red; ctx.beginPath(); ctx.arc(X(now), Y(cur), 4, 0, TAU); ctx.fill(); }
        });
        ctx.fillStyle = col.ink2; ctx.font = '11px ' + col.font; ctx.textBaseline = 'alphabetic';
        ctx.textAlign = 'left'; ctx.fillText(Math.round(lo) + '°', L, h - 5);
        ctx.textAlign = 'center'; ctx.fillText('crank angle θ', (L + w - R) / 2, h - 5);
        ctx.textAlign = 'right'; ctx.fillText(Math.round(hi) + '°', w - R, h - 5);
      }
    });
    function valueAt(d) {
      if (s.type === 'slider') { const q = slider(s.r, s.l, d / DEG, s.rpm * TAU / 60); return { x: q.x, v: q.v / 1000, a: q.a / 1000 }; }
      const q = fourbar(s.g, s.a, s.b, s.c, d / DEG);
      return { psi: q ? q.psi * DEG : NaN };
    }

    const rd1 = W.readout([['o1', 'Piston from crank centre x'], ['o2', 'Distance from TDC'], ['o3', 'Piston velocity'], ['o4', 'Piston acceleration']]);
    const rd2 = W.readout([['p1', 'Rocker angle from ground'], ['p2', 'Rocker swing'], ['p3', 'Input link'], ['p4', 'Type']]);
    const bar = W.h('div', { class: 'w-row' });
    const still = W.reducedMotion();
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: still ? 'Turn 15°' : 'Play', onclick: () => {
      if (!ok) return;
      if (still) { step(15); if (playing) stop(); return; }
      if (playing) { stop(); return; }
      playing = true; play.textContent = 'Pause'; msg.textContent = gmsg; anim.start();
    } });
    bar.append(play);
    body.append(bar, rd1.el, rd2.el, msg);
    let gmsg = '';

    function stop() { if (!playing) return; playing = false; play.textContent = still ? 'Turn 15°' : 'Play'; anim.stop(); }
    // move the crank by dd degrees; a linkage that cannot go round stops at its limit and then turns back
    function step(dd) {
      if (s.type === 'fourbar' && range && !range.full) {
        const lo = range.lo * DEG, hi = range.hi * DEG;
        let d = s.deg + dd * dir;
        if (d >= hi || d <= lo) {
          d = Math.min(hi, Math.max(lo, d)); dir = d >= hi ? -1 : 1;
          s.deg = d; angle.set(Math.round(d)); frame();
          msg.textContent = 'Limit position: the coupler and rocker are in line, so the crank cannot go further. ' + (still ? 'Press again to turn back.' : 'Press Play to turn back.');
          if (playing) stop();
          return;
        }
        s.deg = d;
      } else s.deg = (s.deg + dd) % 360;
      angle.set(Math.round(s.deg));
      frame();
    }
    anim = W.animate((dt) => { step(Math.min(dt > 1 ? dt / 1000 : dt, 0.05) * 60); }, { still: () => frame() });

    function frame() {
      if (ok) {
        if (s.type === 'slider') {
          const q = slider(s.r, s.l, s.deg / DEG, s.rpm * TAU / 60);
          rd1.set('o1', W.fix(q.x, 1) + ' mm'); rd1.set('o2', W.fix(s.l + s.r - q.x, 1) + ' mm');
          rd1.set('o3', W.fmt(q.v / 1000, 3) + ' m s⁻¹'); rd1.set('o4', W.fmt(q.a / 1000, 3) + ' m s⁻²');
        } else {
          const q = fourbar(s.g, s.a, s.b, s.c, s.deg / DEG);
          rd2.set('p1', q ? W.fix(q.psi * DEG, 1) + '°' : 'out of reach');
        }
      }
      mech.redraw(); graph.redraw();
    }

    function update() {
      stop(); dir = 1;
      Object.keys(tabBtn).forEach((k) => tabBtn[k].setAttribute('aria-pressed', String(k === s.type)));
      ctl.forEach((q) => { q.sl.el.style.display = q.types === s.type ? '' : 'none'; if (q.types === s.type) q.sl.set(s[q.key]); });
      rd1.el.style.display = s.type === 'slider' ? '' : 'none';
      rd2.el.style.display = s.type === 'fourbar' ? '' : 'none';
      ok = true; err.textContent = ''; curve = []; trace = []; range = null;
      if (s.type === 'slider') {
        if (!(s.l > s.r)) { ok = false; err.textContent = 'The rod must be longer than the crank radius, or the crank cannot go round.'; }
        else for (let d = 0; d <= 360; d += 3) trace.push(Object.assign({ d }, valueAt(d)));
        gmsg = 'The stroke is ' + 2 * s.r + ' mm. Velocity is positive when the piston moves away from O.';
        angle.input.min = 0; angle.input.max = 360;
        s.deg = ((s.deg % 360) + 360) % 360;
      } else {
        range = inputRange(s.g, s.a, s.b, s.c);
        if (!range) { ok = false; err.textContent = 'These four lengths cannot be joined into a linkage: one link is too long or too short to reach.'; gmsg = ''; }
        else {
          const lo = range.lo * DEG, hi = range.hi * DEG;
          for (let i = 0; i <= 180; i++) {
            const d = lo + (hi - lo) * i / 180, q = fourbar(s.g, s.a, s.b, s.c, d / DEG);
            if (q) { curve.push(q); trace.push({ d, psi: q.psi * DEG }); }
          }
          angle.input.min = Math.ceil(lo); angle.input.max = Math.floor(hi);
          if (!range.full) {
            while (s.deg > hi) s.deg -= 360;
            while (s.deg < lo) s.deg += 360;
            if (s.deg > hi) s.deg = (lo + hi) / 2;
          } else s.deg = ((s.deg % 360) + 360) % 360;
          const G = grashof(s.g, s.a, s.b, s.c);
          const psi = trace.map((p) => p.psi);
          rd2.set('p2', !trace.length ? 'none' : W.fix(Math.max.apply(null, psi) - Math.min.apply(null, psi), 1) + '°');
          rd2.set('p3', range.full ? 'turns fully' : 'swings only, from ' + W.fix(lo, 1) + '° to ' + W.fix(hi, 1) + '°');
          rd2.set('p4', G.type);
          gmsg = G.ok ? 'Grashof: shortest + longest is not more than the other two, so the shortest link can turn fully.' : 'Not Grashof: shortest + longest is more than the other two, so no link can turn fully.';
          if (psi.length && Math.max.apply(null, psi) - Math.min.apply(null, psi) > 350) rd2.set('p2', 'turns fully');
        }
      }
      angle.el.style.display = ok ? '' : 'none';
      if (ok) angle.set(Math.round(s.deg));
      msg.textContent = gmsg;
      if (!ok) { rd1.el.style.display = rd2.el.style.display = 'none'; }
      frame();
    }
    update();
  });
})();
