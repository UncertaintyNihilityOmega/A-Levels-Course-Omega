/* eng-phasor: series R-L-C circuit as phasors and waveforms. Owner: package P10 (eng.acpower).
   data-r (ohm), data-l (mH or "none"), data-c (uF or "none"), data-v (V rms), data-f (Hz).
   Node test: data/eng-phasor.test.js. */
(function () {
  'use strict';
  const RANGE = { r: [1, 500], l: [1, 1000], c: [0.1, 500], v: [1, 400], f: [10, 2000] };

  // l in mH and c in uF; null means the part is not there. phi > 0: the current lags the supply.
  function model(r, l, c, v, f) {
    const w = 2 * Math.PI * f;
    const xl = l === null ? 0 : w * l * 1e-3, xc = c === null ? 0 : 1 / (w * c * 1e-6);
    const x = xl - xc, z = Math.hypot(r, x), i = v / z, phi = Math.atan2(x, r);
    return {
      r, l, c, v, f, w, xl, xc, x, z, i, phi, vr: i * r, vl: i * xl, vc: i * xc,
      p: i * i * r, q: i * i * x, s: v * i, pf: r / z,
      f0: l === null || c === null ? null : 1 / (2 * Math.PI * Math.sqrt(l * 1e-3 * c * 1e-6))
    };
  }
  const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));
  if (typeof module !== 'undefined' && module.exports) { module.exports = { model, RANGE }; return; }

  W.register('eng-phasor', function (el, opts) {
    const { body } = W.frame(el, 'Series RLC circuit', 'Voltages as arrows, and in time');
    const bad = [];
    const num = (raw, def, key, name) => {
      if (raw === undefined) return def;
      const x = Number(raw), [lo, hi] = RANGE[key];
      if (String(raw).trim() === '' || !isFinite(x)) { bad.push(name + ' is not a number'); return def; }
      if (x < lo || x > hi) bad.push(name + ' is limited to ' + lo + ' to ' + hi);
      return clamp(x, lo, hi);
    };
    const none = (raw) => String(raw).trim().toLowerCase() === 'none';
    const s = {
      r: num(opts.r, 20, 'r', 'data-r'),
      l: none(opts.l) ? 100 : num(opts.l, 100, 'l', 'data-l'),
      c: none(opts.c) ? 10 : num(opts.c, 10, 'c', 'data-c'),
      v: num(opts.v, 10, 'v', 'data-v'),
      f: num(opts.f, 100, 'f', 'data-f'),
      hasL: !none(opts.l), hasC: !none(opts.c)
    };
    let theta = null; // phase of the supply while rotating; null = still picture with the current horizontal
    const now = () => model(s.r, s.hasL ? s.l : null, s.hasC ? s.c : null, s.v, s.f);
    let m = now();
    const sig = (x) => (Math.abs(x) < 1e-12 ? '0' : W.fmt(x, 3));

    const check = (label, key) => {
      const box = W.h('input', { type: 'checkbox', onchange: () => { s[key] = box.checked; update(); } });
      box.checked = s[key];
      return W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, box, W.h('span', { class: 'w-lab', text: label }));
    };
    const slider = (label, key, step) => W.sliderNum({ label, min: RANGE[key][0], max: RANGE[key][1], step, value: s[key], oninput: (v) => { const x = Number(v); if (isFinite(x)) { s[key] = clamp(x, RANGE[key][0], RANGE[key][1]); update(); } } });
    body.append(
      W.h('div', { class: 'w-row' }, slider('Resistance R / Ω', 'r', 1).el, slider('Inductance L / mH', 'l', 1).el),
      W.h('div', { class: 'w-row' }, slider('Capacitance C / µF', 'c', 0.1).el, slider('Frequency f / Hz', 'f', 1).el),
      W.h('div', { class: 'w-row' }, check('Include the inductor', 'hasL'), check('Include the capacitor', 'hasC'))
    );
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + bad.join('; ') + '.' }));

    const leads = () => (Math.abs(m.phi) < 0.5 * Math.PI / 180 ? 'in phase' : m.phi > 0 ? 'current lags' : 'current leads');
    const row = W.h('div', { class: 'w-row', style: { alignItems: 'flex-start' } });
    const left = W.h('div', { style: { flex: '1 1 260px', minWidth: '0' } }), right = W.h('div', { style: { flex: '1 1 260px', minWidth: '0' } });
    row.append(left, right); body.append(row);

    function arrow(ctx, x1, y1, x2, y2, color, width) {
      const len = Math.hypot(x2 - x1, y2 - y1);
      if (len < 1) return;
      const ux = (x2 - x1) / len, uy = (y2 - y1) / len, h = Math.min(9, len * 0.5);
      ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = width;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2 - ux * h * 0.8, y2 - uy * h * 0.8); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(x2, y2); ctx.lineTo(x2 - ux * h - uy * h * 0.5, y2 - uy * h + ux * h * 0.5); ctx.lineTo(x2 - ux * h + uy * h * 0.5, y2 - uy * h - ux * h * 0.5); ctx.closePath(); ctx.fill();
    }

    const phasor = W.canvas(left, {
      height: 270, label: 'Phasor diagram',
      describe: () => 'Phasor diagram. Resistor voltage ' + sig(m.vr) + ' volts along the current, inductor voltage ' + sig(m.vl) + ' volts ahead by 90 degrees, capacitor voltage ' + sig(m.vc) + ' volts behind by 90 degrees. Supply ' + sig(m.v) + ' volts, ' + leads() + ' by ' + sig(Math.abs(m.phi) * 180 / Math.PI) + ' degrees.',
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 120 || h < 120) return;
        // points in volts with the current along +x and "up" positive
        const P = [[0, 0], [m.vr, 0], [m.vr, m.vl], [m.vr, m.vl - m.vc]];
        const alpha = theta === null ? 0 : theta - m.phi;
        let scale, ox, oy;
        if (theta === null) {
          const xs = P.map((p) => p[0]), ys = P.map((p) => p[1]);
          const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
          scale = Math.min((w - 90) / Math.max(x1 - x0, 1e-9), (h - 60) / Math.max(y1 - y0, 1e-9));
          ox = 36 + (w - 90 - (x1 - x0) * scale) / 2 - x0 * scale;
          oy = 30 + (h - 60 - (y1 - y0) * scale) / 2 + y1 * scale;
        } else {
          const rad = Math.max(...P.map((p) => Math.hypot(p[0], p[1])), m.v);
          scale = (Math.min(w, h) / 2 - 22) / Math.max(rad, 1e-9); ox = w / 2; oy = h / 2;
        }
        const at = (p) => [ox + scale * (p[0] * Math.cos(alpha) - p[1] * Math.sin(alpha)), oy - scale * (p[0] * Math.sin(alpha) + p[1] * Math.cos(alpha))];
        const [a, b, c, d] = P.map(at);
        // the current direction, dashed
        const reach = theta === null ? Math.max(m.vr * scale + 30, 60) : Math.min(w, h) / 2 - 14;
        ctx.strokeStyle = col.ink3; ctx.lineWidth = 1; ctx.setLineDash([5, 4]);
        ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(a[0] + reach * Math.cos(alpha), a[1] - reach * Math.sin(alpha)); ctx.stroke(); ctx.setLineDash([]);
        // offset V_C sideways so that it does not lie on top of V_L
        const nx = 6 * Math.cos(alpha), ny = -6 * Math.sin(alpha);
        arrow(ctx, a[0], a[1], b[0], b[1], col.sc, 2.4);
        arrow(ctx, b[0], b[1], c[0], c[1], col.sc2, 2.4);
        arrow(ctx, c[0] + nx, c[1] + ny, d[0] + nx, d[1] + ny, col.ink2, 2.4);
        arrow(ctx, a[0], a[1], d[0], d[1], col.red, 3);
        if (Math.abs(m.phi) > 0.05) {
          ctx.strokeStyle = col.ink; ctx.lineWidth = 1;
          ctx.beginPath(); ctx.arc(a[0], a[1], 24, -alpha, -(alpha + m.phi), m.phi > 0); ctx.stroke();
        }
        ctx.font = 'bold 13px ' + col.font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        const put = (t, x, y, color) => { ctx.fillStyle = color; ctx.fillText(t, clamp(x, 14, w - 14), clamp(y, 9, h - 9)); };
        const along = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
        const normal = (p, q, side) => { const dx = q[0] - p[0], dy = q[1] - p[1], len = Math.hypot(dx, dy) || 1; return [side * dy / len, -side * dx / len]; };
        const spot = (p, q, side, off, at) => { if (Math.hypot(q[0] - p[0], q[1] - p[1]) < 16) return null; const mm = along(p, q, at), n = normal(p, q, side); return [mm[0] + n[0] * off, mm[1] + n[1] * off]; };
        const label = (t, p, q, side, color, off) => { const at = spot(p, q, side, off, 0.5); if (at) put(t, at[0], at[1], color); };
        // V_R: on the side away from the arc and V; behind the tail when the arrow is short
        if (Math.hypot(b[0] - a[0], b[1] - a[1]) >= 44) label('VR', a, b, m.phi >= 0 ? -1 : 1, col.sc, 12);
        else put('VR', a[0] - 18 * Math.cos(alpha), a[1] + 18 * Math.sin(alpha), col.sc);
        const vlAt = spot(b, c, -1, s.hasC ? 21 : 14, 0.5), vcAt = spot([c[0] + nx, c[1] + ny], [d[0] + nx, d[1] + ny], 1, 14, 0.8); // V_C: right-hand side, near its tip
        if (vlAt) put('VL', vlAt[0], vlAt[1], col.sc2);
        if (vcAt) {
          if (vlAt && Math.abs(vcAt[0] - vlAt[0]) < 26 && Math.abs(vcAt[1] - vlAt[1]) < 16) vcAt[1] = vlAt[1] + 17;
          put('VC', vcAt[0], vcAt[1], col.ink2);
        }
        label('V', a, d, m.phi >= 0 ? 1 : -1, col.red, 13);
      }
    });

    const wave = W.canvas(right, {
      height: 270, label: 'Voltage and current against time',
      describe: () => 'Two sine waves over two cycles of ' + sig(1000 / m.f) + ' milliseconds each. Voltage, solid, peak ' + sig(m.v * Math.SQRT2) + ' volts. Current, dashed, peak ' + sig(m.i * Math.SQRT2) + ' amps, ' + leads() + '.',
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 120 || h < 120) return;
        const T = 1000 / m.f, x0 = 30, x1 = w - 8, mid = h / 2 + 8, amp = h / 2 - 40;
        const X = (t) => x0 + (x1 - x0) * t / (2 * T);
        ctx.strokeStyle = col.rule; ctx.lineWidth = 1;
        for (let k = 0; k <= 4; k++) { ctx.beginPath(); ctx.moveTo(X(k * T / 2), mid - amp - 6); ctx.lineTo(X(k * T / 2), mid + amp + 6); ctx.stroke(); }
        ctx.strokeStyle = col.ink2; ctx.beginPath(); ctx.moveTo(x0, mid); ctx.lineTo(x1, mid); ctx.stroke();
        const curve = (lag, color, dash, scale) => {
          ctx.strokeStyle = color; ctx.lineWidth = 2.2; ctx.setLineDash(dash); ctx.beginPath();
          for (let k = 0; k <= 160; k++) {
            const th = 4 * Math.PI * k / 160, x = x0 + (x1 - x0) * k / 160, y = mid - scale * Math.sin(th - lag);
            if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y);
          }
          ctx.stroke(); ctx.setLineDash([]);
        };
        curve(0, col.red, [], amp);
        curve(m.phi, col.sc, [7, 4], amp * 0.7);
        const th = theta === null ? ((m.phi % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI) : theta % (2 * Math.PI);
        const x = x0 + (x1 - x0) * th / (4 * Math.PI);
        for (const [y, color] of [[mid - amp * Math.sin(th), col.red], [mid - amp * 0.7 * Math.sin(th - m.phi), col.sc]]) { ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, 4.5, 0, 7); ctx.fill(); }
        ctx.font = '12px ' + col.font; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
        ctx.fillStyle = col.red; ctx.fillText('v (solid)', x0, 12);
        ctx.fillStyle = col.sc; ctx.fillText('i (dashed, own scale)', x0 + 66, 12);
        ctx.fillStyle = col.ink2; ctx.textAlign = 'center';
        ctx.fillText('0', x0, h - 10); ctx.fillText(sig(T) + ' ms', X(T), h - 10); ctx.textAlign = 'right'; ctx.fillText(sig(2 * T) + ' ms', x1, h - 10);
      }
    });

    const out = W.readout([['xl', 'Inductive reactance X_L'], ['xc', 'Capacitive reactance X_C'], ['z', 'Impedance Z'], ['i', 'Current I (rms)'], ['phi', 'Phase angle φ'],
      ['v', 'V_R, V_L, V_C (rms)'], ['p', 'Real power P'], ['q', 'Reactive power Q'], ['s', 'Apparent power S'], ['pf', 'Power factor'], ['f0', 'Resonant frequency f₀']]);
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: 'Play', onclick: () => {
      if (anim.running()) { anim.stop(); play.textContent = 'Play'; return; }
      if (theta === null) theta = 0;
      play.textContent = 'Pause'; anim.start();
      if (W.reducedMotion()) play.textContent = 'Play';
    } });
    const reset = W.h('button', { class: 'btn btn-sec btn-sm', type: 'button', text: 'Stop and reset', onclick: () => { anim.stop(); theta = null; play.textContent = 'Play'; redraw(); } });
    const anim = W.animate((dt) => { theta = (theta + dt * Math.PI / 2) % (2 * Math.PI); redraw(); }, { still: () => { theta = null; redraw(); } });
    body.append(W.h('div', { class: 'w-row' }, play, reset), out.el,
      W.h('p', { class: 'w-note', text: 'Try: change the frequency until the phase angle is nearly zero. The supply is ' + sig(s.v) + ' V rms. Parts are ideal; Play turns the arrows far more slowly than the real circuit.' }));

    const running = () => !!(anim.running && anim.running());
    function redraw() { phasor.redraw(); wave.redraw(); }
    function update() {
      m = now();
      out.set('xl', s.hasL ? sig(m.xl) + ' Ω' : 'no inductor');
      out.set('xc', s.hasC ? sig(m.xc) + ' Ω' : 'no capacitor');
      out.set('z', sig(m.z) + ' Ω');
      out.set('i', sig(m.i) + ' A');
      out.set('phi', sig(Math.abs(m.phi) * 180 / Math.PI) + '°, ' + leads());
      out.set('v', sig(m.vr) + ' V, ' + sig(m.vl) + ' V, ' + sig(m.vc) + ' V');
      out.set('p', sig(m.p) + ' W');
      out.set('q', sig(Math.abs(m.q)) + ' var' + (Math.abs(m.q) < 1e-9 ? '' : m.q > 0 ? ', lagging' : ', leading'));
      out.set('s', sig(m.s) + ' V A');
      out.set('pf', sig(m.pf));
      out.set('f0', m.f0 === null ? 'needs both L and C' : sig(m.f0) + ' Hz');
      if (!running()) redraw();
    }
    update();
  });
})();
