/* eng-vibration: one mass on a spring and damper: free decay, forced response or isolation. Owner: package P6
   (eng.vibrations). data-m (kg), data-k (N/m), data-c (N s/m), data-mode="free|forced|isolate".
   All numbers come from the exact formulas, not from the animation. Node test: data/eng-vibration.test.js. */
(function () {
  'use strict';
  const TAU = Math.PI * 2;
  const mag = (r, z) => 1 / Math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2);
  const trans = (r, z) => Math.sqrt(1 + (2 * z * r) ** 2) * mag(r, z);
  const lag = (r, z) => Math.atan2(2 * z * r, 1 - r * r); // radians, 0 to pi
  // free motion released from x = 1 at rest
  function free(t, z, wn) {
    if (Math.abs(z - 1) < 1e-6) return (1 + wn * t) * Math.exp(-wn * t);
    if (z < 1) {
      const q = Math.sqrt(1 - z * z), wd = wn * q;
      return Math.exp(-z * wn * t) * (Math.cos(wd * t) + z / q * Math.sin(wd * t));
    }
    const q = Math.sqrt(z * z - 1), l1 = wn * (-z + q), l2 = wn * (-z - q);
    return (l2 * Math.exp(l1 * t) - l1 * Math.exp(l2 * t)) / (l2 - l1);
  }
  const props = (m, k, c) => ({ wn: Math.sqrt(k / m), z: c / (2 * Math.sqrt(k * m)) });
  if (typeof module !== 'undefined' && module.exports) { module.exports = { mag, trans, lag, free, props }; return; }

  W.register('eng-vibration', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    const s = {
      mode: ['free', 'forced', 'isolate'].includes(opts.mode) ? opts.mode : 'free',
      m: num(opts.m, 8, 0.5, 500), k: num(opts.k, 21000, 100, 500000), z: 0, w: 0
    };
    s.c = num(opts.c, 40, 0, 100000); // the damper stays the same when m or k change, so zeta moves
    s.z = props(s.m, s.k, s.c).z;
    const startRatio = { free: 0.5, forced: 0.5, isolate: 2.5 };
    s.w = startRatio[s.mode] * props(s.m, s.k, 0).wn;

    const { body } = W.frame(el, 'Mass, spring and damper', 'Change the system and watch the response');
    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'What to show' });
    const tabBtn = {};
    [['free', 'Free'], ['forced', 'Forced'], ['isolate', 'Isolation']].forEach(([key, label]) => {
      tabBtn[key] = W.h('button', { class: 'w-tab', type: 'button', text: label, onclick: () => { s.mode = key; s.w = startRatio[key] * Math.sqrt(s.k / s.m); update(); } });
      tabs.append(tabBtn[key]);
    });
    body.append(tabs);

    const row = W.h('div', { class: 'w-row' });
    const sm = W.sliderNum({ label: 'Mass m (kg)', min: 0.5, max: 500, step: 0.5, value: s.m, oninput: (v) => { if (+v >= 0.5) { s.m = Math.min(500, +v); update(); } } });
    const sk = W.sliderNum({ label: 'Stiffness k (kN/m)', min: 0.1, max: 500, step: 0.1, value: s.k / 1000, oninput: (v) => { if (+v >= 0.1) { s.k = Math.round(Math.min(500, +v) * 10) * 100; update(); } } });
    const sz = W.slider({ label: 'Damping ratio ζ', min: 0, max: 2, step: 0.001, value: Math.min(2, s.z), fmt: (v) => W.fix(+v, 3), oninput: (v) => { s.c = 2 * +v * Math.sqrt(s.k * s.m); update(); } });
    const sw = W.slider({ label: 'Forcing frequency ω', min: 0, max: 100, step: 0.1, value: s.w, fmt: (v) => W.fix(+v, 1) + ' rad/s', oninput: (v) => { s.w = +v; update(); } });
    row.append(sm.el, sk.el, sz.el, sw.el);
    body.append(row);

    const flex = W.h('div', { style: { display: 'flex', flexWrap: 'wrap', gap: '8px', alignItems: 'stretch' } });
    const left = W.h('div', { style: { flex: '1 1 150px', maxWidth: '220px', minWidth: '0', margin: '0 auto' } });
    const right = W.h('div', { style: { flex: '4 1 280px', minWidth: '0' } });
    flex.append(left, right);
    body.append(flex);

    let t = 0, playing = false, anim = null;
    const wn = () => Math.sqrt(s.k / s.m);
    const ratio = () => s.w / wn();
    const value = (r) => (s.mode === 'isolate' ? trans(r, s.z) : mag(r, s.z));
    const windowT = () => 6 * TAU / wn();
    const kind = () => (s.z === 0 ? 'no damping' : Math.abs(s.z - 1) < 0.0025 ? 'critical' : s.z < 1 ? 'light' : 'heavy');

    // displacement of the mass on the drawing, between -1 and 1 for a steady size
    function shift() {
      if (s.mode === 'free') return free(t, s.z, wn());
      const r = ratio(), M = Math.min(mag(r, s.z), 12);
      return Math.min(1, M / 4) * Math.sin(s.w * t - lag(r, s.z));
    }

    const mech = W.canvas(left, {
      height: 280, label: 'Mass on a spring and damper',
      describe: () => 'A mass of ' + s.m + ' kilograms sits on a spring and a damper' + (s.mode === 'free' ? ' after being released.' : ', pushed up and down by a harmonic force' + (s.mode === 'isolate' ? ', passing force into the floor.' : '.')),
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 60 || h < 120) return;
        const cx = w / 2, floor = h - 48, rest = 90, y = rest - 30 * shift();
        const line = (x0, y0, x1, y1, c, lw, dash) => { ctx.strokeStyle = c; ctx.lineWidth = lw; ctx.setLineDash(dash || []); ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.setLineDash([]); };
        const arrow = (x, y0, y1, c) => {
          if (Math.abs(y1 - y0) < 4) return;
          const d = Math.sign(y1 - y0);
          line(x, y0, x, y1 - 5 * d, c, 2.5);
          ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(x, y1); ctx.lineTo(x - 5, y1 - 8 * d); ctx.lineTo(x + 5, y1 - 8 * d); ctx.fill();
        };
        line(cx - 60, floor, cx + 60, floor, col.ink, 2.5);
        for (let x = cx - 56; x <= cx + 56; x += 12) line(x, floor, x - 7, floor + 7, col.ink2, 1);
        const top = y + 36, xs = cx - 26, xd = cx + 26;
        // spring
        ctx.strokeStyle = col.ink; ctx.lineWidth = 1.8; ctx.beginPath(); ctx.moveTo(xs, top); ctx.lineTo(xs, top + 6);
        const len = floor - top - 12;
        for (let i = 0; i < 10; i++) ctx.lineTo(xs + (i % 2 ? -9 : 9), top + 6 + len * (i + 0.5) / 10);
        ctx.lineTo(xs, floor - 6); ctx.lineTo(xs, floor); ctx.stroke();
        // damper
        const mid = floor - 46;
        line(xd, floor, xd, mid + 24, col.ink, 1.8); line(xd - 11, mid + 24, xd + 11, mid + 24, col.ink, 1.8);
        line(xd - 11, mid + 24, xd - 11, mid - 4, col.ink, 1.8); line(xd + 11, mid + 24, xd + 11, mid - 4, col.ink, 1.8);
        const pist = Math.min(mid + 18, Math.max(mid + 2, top + (mid + 12 - (rest + 36))));
        line(xd, top, xd, pist, col.ink, 1.8); line(xd - 8, pist, xd + 8, pist, col.ink, 4);
        ctx.fillStyle = col.rule; ctx.fillRect(cx - 45, y, 90, 36); ctx.strokeStyle = col.sc; ctx.lineWidth = 2; ctx.strokeRect(cx - 45, y, 90, 36);
        ctx.fillStyle = col.ink; ctx.font = '13px ' + col.font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('m', cx, y + 18);
        line(cx + 48, rest + 18, cx + 62, rest + 18, col.ink2, 1, [3, 3]);
        if (s.mode !== 'free') {
          const F = Math.sin(s.w * t);
          arrow(cx, y - 2 - (F > 0 ? 30 * F : 0), y - 2 - (F > 0 ? 0 : -30 * F), col.sc2);
          ctx.fillStyle = col.ink2; ctx.textAlign = 'left'; ctx.fillText('F', cx + 10, y - 22);
        }
        ctx.fillStyle = col.ink2; ctx.textAlign = 'center';
        if (s.mode === 'isolate') {
          const r = ratio(), T = trans(r, s.z);
          // force in the floor = spring force plus damper force, in step with the true phase
          const phi = lag(r, s.z) - Math.atan(2 * s.z * r);
          const f = Math.min(1, T / 3) * Math.sin(s.w * t - phi);
          arrow(cx, floor + 12, floor + 12 + 22 * Math.abs(f), col.red);
          ctx.fillText('force on floor', cx, h - 7);
        } else ctx.fillText(s.mode === 'free' ? 'released from above' : 'driven', cx, h - 14);
      }
    });

    const describeGraph = () => {
      if (s.mode === 'free') return 'Displacement against time after release with damping ratio ' + W.fix(s.z, 3) + ' (' + kind() + ' damping) and natural frequency ' + W.fmt(wn() / TAU, 3) + ' hertz.';
      return (s.mode === 'isolate' ? 'Transmissibility' : 'Magnification') + ' against frequency ratio from 0 to 4 for damping ratio ' + W.fix(s.z, 3) + '. At the present ratio ' + W.fmt(ratio(), 3) + ' the value is ' + W.fmt(value(ratio()), 3) + '.';
    };

    const graph = W.canvas(right, {
      height: 280, label: 'Response graph', describe: describeGraph,
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 80 || h < 80) return;
        if (s.mode === 'free') {
          const T = windowT();
          const ax = W.axes(ctx, w, h, { x0: 0, x1: T, y0: -1.1, y1: 1.2 }, col, { xlabel: 't / s', ylabel: 'x ÷ start', ny: 4, nx: w < 360 ? 4 : 6 });
          const curve = (f, c, lw, dash) => {
            ctx.strokeStyle = c; ctx.lineWidth = lw; ctx.setLineDash(dash || []); ctx.beginPath();
            for (let i = 0; i <= 400; i++) { const u = T * i / 400, x = ax.X(u), y = ax.Y(f(u)); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
            ctx.stroke(); ctx.setLineDash([]);
          };
          if (s.z > 0 && s.z < 1) {
            const env = (u) => Math.min(1.19, Math.exp(-s.z * wn() * u) / Math.sqrt(1 - s.z * s.z));
            curve(env, col.ink3, 1, [4, 4]); curve((u) => Math.max(-1.1, -env(u)), col.ink3, 1, [4, 4]);
          }
          curve((u) => free(u, s.z, wn()), col.sc, 2);
          if (playing || t > 0) { const u = Math.min(t, T); ctx.fillStyle = col.red; ctx.beginPath(); ctx.arc(ax.X(u), ax.Y(free(u, s.z, wn())), 4.5, 0, TAU); ctx.fill(); }
          return;
        }
        const r = ratio(), iso = s.mode === 'isolate';
        let peak = 0;
        for (let i = 0; i <= 800; i++) peak = Math.max(peak, value(i / 200));
        const top = Math.min(12, Math.max(2.5, peak * 1.15));
        const ax = W.axes(ctx, w, h, { x0: 0, x1: 4, y0: 0, y1: top }, col, { xlabel: 'r = ω ÷ ωₙ', ylabel: iso ? 'TR' : 'M', ny: 4, nx: 4 });
        const vline = (x, label) => {
          ctx.strokeStyle = col.ink3; ctx.lineWidth = 1; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(ax.X(x), ax.Y(0)); ctx.lineTo(ax.X(x), ax.Y(top)); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = col.ink2; ctx.font = '12px ' + col.font; ctx.textAlign = 'left'; ctx.textBaseline = 'top'; ctx.fillText(label, ax.X(x) + 4, ax.Y(top) + 4);
        };
        vline(iso ? Math.SQRT2 : 1, iso ? 'r = √2' : 'r = 1');
        if (iso) { ctx.strokeStyle = col.ink3; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(ax.X(0), ax.Y(1)); ctx.lineTo(ax.X(4), ax.Y(1)); ctx.stroke(); ctx.setLineDash([]); }
        ctx.save(); ctx.beginPath(); ctx.rect(ax.X(0), ax.Y(top), ax.X(4) - ax.X(0), ax.Y(0) - ax.Y(top)); ctx.clip();
        ctx.strokeStyle = col.sc; ctx.lineWidth = 2; ctx.beginPath();
        for (let i = 0; i <= 800; i++) { const u = i / 200, x = ax.X(u), y = ax.Y(Math.min(value(u), top * 2)); if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
        ctx.stroke(); ctx.restore();
        if (r <= 4) { ctx.fillStyle = col.red; ctx.beginPath(); ctx.arc(ax.X(r), ax.Y(Math.min(value(r), top)), 5, 0, TAU); ctx.fill(); }
        if (peak > top) { ctx.fillStyle = col.ink2; ctx.font = '12px ' + col.font; ctx.textAlign = 'right'; ctx.textBaseline = 'top'; ctx.fillText('peak is off the scale', ax.X(4) - 4, ax.Y(top) + 4); }
      }
    });

    const rd = W.readout([['fn', 'Natural frequency'], ['z', 'Damping ratio ζ'], ['r', 'Frequency ratio r'], ['val', 'Response'], ['ph', 'Phase lag']]);
    const bar = W.h('div', { class: 'w-row' });
    const still = W.reducedMotion();
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: still ? 'Step' : 'Play', onclick: () => {
      if (still) { t += TAU / wn() / 8; if (t > windowT()) t = 0; frame(); return; }
      playing = !playing; play.textContent = playing ? 'Pause' : 'Play';
      if (playing) { if (s.mode === 'free' && t >= windowT()) t = 0; anim.start(); } else anim.stop();
    } });
    const again = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', text: 'Restart', onclick: () => { t = 0; frame(); } });
    bar.append(play, again);
    const valueLine = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    const note = W.h('p', { class: 'w-note' });
    body.append(bar, rd.el, valueLine, note);

    function frame() { mech.redraw(); graph.redraw(); }
    anim = W.animate((dt) => {
      // one natural period takes 1.5 s on screen
      t += Math.min(dt > 1 ? dt / 1000 : dt, 0.05) * TAU / 1.5 / wn();
      if (s.mode === 'free' && t > windowT()) t = 0;
      frame();
    }, { still: frame });

    function update() {
      t = 0;
      s.z = props(s.m, s.k, s.c).z;
      Object.keys(tabBtn).forEach((key) => tabBtn[key].setAttribute('aria-pressed', String(key === s.mode)));
      sm.set(s.m); sk.set(Math.round(s.k / 100) / 10); sz.set(Math.min(2, s.z));
      const forced = s.mode !== 'free';
      sw.el.style.display = forced ? '' : 'none';
      sw.input.max = W.fix(4 * wn(), 1);
      s.w = Math.min(s.w, 4 * wn());
      sw.set(s.w);
      const r = ratio();
      rd.set('fn', W.fmt(wn() / TAU, 3) + ' Hz (ωₙ = ' + W.fmt(wn(), 3) + ' rad/s)');
      rd.set('z', W.fix(s.z, 3) + ' (' + kind() + '), c = ' + W.fmt(s.c, 3) + ' N s/m');
      if (!forced) {
        rd.set('r', 'no forcing');
        rd.set('val', 'not used: free motion');
        rd.set('ph', 'not used: free motion');
        valueLine.textContent = s.z < 1 ? 'Damped frequency ' + W.fmt(wn() * Math.sqrt(1 - s.z * s.z) / TAU, 3) + ' Hz. The dashed lines are the shrinking envelope.' : 'No oscillation: the mass creeps back without crossing zero.';
      } else {
        rd.set('r', W.fmt(r, 3));
        const v = value(r);
        const txt = isFinite(v) && v < 1000 ? W.fmt(v, 3) : 'grows without limit';
        rd.set('val', (s.mode === 'isolate' ? 'transmissibility TR = ' : 'magnification M = ') + txt);
        rd.set('ph', Math.abs(1 - r) < 1e-9 && s.z === 0 ? 'jumps from 0° to 180°' : W.fix(lag(r, s.z) * 360 / TAU, 1) + '°');
        if (s.mode === 'isolate') valueLine.textContent = 'Transmissibility TR = ' + txt + (trans(r, s.z) < 1 ? ': the mounts give ' + W.fix(100 * (1 - trans(r, s.z)), 0) + '% isolation.' : ': the mounts pass on more force than they receive.');
        else valueLine.textContent = 'The amplitude is ' + txt + ' times the static deflection F₀ ÷ k.';
      }
      note.textContent = s.mode === 'free' ? 'Raise ζ until the mass stops overshooting.' : s.mode === 'forced' ? 'Raise ω slowly through ωₙ, then change ζ. Steady state only.' : 'Move ω past √2 ωₙ, then raise ζ and watch TR on each side. Steady state only.';
      frame();
    }
    update();
  });
})();
