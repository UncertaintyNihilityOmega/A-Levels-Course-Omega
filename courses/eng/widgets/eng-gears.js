/* eng-gears: simple, compound and epicyclic gear trains, animated. Owner: package P6 (eng.mechanics).
   data-type="simple|compound|epicyclic", tooth numbers data-n1..n4, data-rpm, data-torque (N m), data-eff (0.5 to 1).
   simple: n1 driver, n2 driven, n3 idler (optional). compound: n1 drives n2; n3 on the same shaft drives n4.
   epicyclic: n1 sun, n2 planet (ring = n1 + 2 n2). Speeds are positive clockwise. Node test: data/eng-gears.test.js. */
(function () {
  'use strict';
  const TAU = Math.PI * 2;
  const mod1 = (x) => ((x % 1) + 1) % 1;
  // tooth angle of gear b so that it meshes with external gear a; psi is the direction from a to b
  const meshPhase = (Na, tha, Nb, psi) => psi + Math.PI - TAU * mod1(0.5 - mod1(Na * (psi - tha) / TAU)) / Nb;

  function planetCount(Ns, Np) {
    const Nr = Ns + 2 * Np, d = (Ns + Np) / 2;
    for (const k of [3, 4]) if ((Ns + Nr) % k === 0 && 2 * d * Math.sin(Math.PI / k) > Np + 2.5) return k;
    return 2;
  }

  // c = {type, n: [teeth], idler, fixed, input, rpm, torque, eff}
  function solve(c) {
    const n = c.n, r = { gears: [] };
    let ratio, outName = 'output gear';
    if (c.type === 'compound') {
      const [a, b, d, e] = n, w1 = c.rpm, w2 = -w1 * a / b, w4 = -w2 * d / e;
      const x2 = (a + b) / 2, x4 = x2 + (d + e) / 2;
      const t2 = meshPhase(a, 0, b, 0), t4 = meshPhase(d, 0, e, 0);
      r.gears = [{ N: a, x: 0, y: 0, ph: 0, w: w1 }, { N: b, x: x2, y: 0, ph: t2, w: w2 },
        { N: d, x: x2, y: 0, ph: 0, w: w2, front: true }, { N: e, x: x4, y: 0, ph: t4, w: w4, front: true }];
      ratio = w1 / w4;
    } else if (c.type === 'epicyclic') {
      const Ns = n[0], Np = n[1], Nr = Ns + 2 * Np;
      const fixed = c.fixed, input = c.input, out = ['sun', 'ring', 'carrier'].find((m) => m !== fixed && m !== input);
      const coef = { sun: Ns, ring: Nr, carrier: -(Ns + Nr) };
      const w = { sun: 0, ring: 0, carrier: 0 };
      w[input] = c.rpm;
      w[out] = -coef[input] * c.rpm / coef[out];
      const wp = w.carrier - (w.sun - w.carrier) * Ns / Np;
      const k = planetCount(Ns, Np), d = (Ns + Np) / 2, planets = [];
      for (let i = 0; i < k; i++) {
        const psi = -Math.PI / 2 + i * TAU / k;
        planets.push({ psi, ph: meshPhase(Ns, 0, Np, psi) });
      }
      const psi0 = planets[0].psi, ur = mod1(mod1(Np * (psi0 - planets[0].ph) / TAU) - 0.5);
      r.epi = { Ns, Np, Nr, d, planets, ringPh: psi0 - TAU * ur / Nr, w, wp };
      ratio = c.rpm !== 0 ? w[input] / w[out] : -coef[out] / coef[input];
      outName = out;
    } else {
      const chain = c.idler ? [n[0], n[2], n[1]] : [n[0], n[1]];
      let x = 0, ph = 0, w = c.rpm;
      r.gears.push({ N: chain[0], x, y: 0, ph, w });
      for (let i = 1; i < chain.length; i++) {
        x += (chain[i - 1] + chain[i]) / 2;
        ph = meshPhase(chain[i - 1], ph, chain[i], 0);
        w = -w * chain[i - 1] / chain[i];
        r.gears.push({ N: chain[i], x, y: 0, ph, w, idler: i < chain.length - 1 });
      }
      ratio = (c.idler ? 1 : -1) * n[1] / n[0];
    }
    r.ratio = ratio;
    r.outName = outName;
    r.out = c.rpm / ratio;
    r.torque = Math.abs(ratio) * c.torque * c.eff;
    r.speeds = r.epi ? [r.epi.w.sun, r.epi.w.ring, r.epi.w.carrier, r.epi.wp] : r.gears.map((g) => g.w);
    return r;
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { solve, meshPhase, planetCount, mod1 }; return; }

  W.register('eng-gears', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    const int = (v, def, lo, hi) => Math.round(num(v, def, lo, hi));
    const type0 = ['simple', 'compound', 'epicyclic'].includes(opts.type) ? opts.type : 'compound';
    const isEpi = type0 === 'epicyclic';
    const s = {
      type: type0,
      a: int(isEpi ? undefined : opts.n1, 15, 10, 60), b: int(isEpi ? undefined : opts.n2, 45, 10, 60),
      i: int(type0 === 'simple' ? opts.n3 : undefined, 20, 10, 60), idler: type0 === 'simple' && opts.n3 !== undefined,
      c: int(type0 === 'compound' ? opts.n3 : undefined, 15, 10, 60), d: int(type0 === 'compound' ? opts.n4 : undefined, 60, 10, 60),
      sun: int(isEpi ? opts.n1 : undefined, 30, 12, 60), planet: int(isEpi ? opts.n2 : undefined, 24, 12, 48),
      fixed: 'ring', input: 'sun',
      rpm: num(opts.rpm, 1440, 10, 6000), torque: num(opts.torque, 10, 0.5, 200), eff: num(opts.eff, 0.95, 0.5, 1)
    };
    const { body } = W.frame(el, 'Gear trains', 'Change the teeth and watch the speeds');

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Type of gear train' });
    const tabBtn = {};
    [['simple', 'Simple'], ['compound', 'Compound'], ['epicyclic', 'Epicyclic']].forEach(([k, label]) => {
      tabBtn[k] = W.h('button', { class: 'w-tab', type: 'button', text: label, onclick: () => { s.type = k; update(); } });
      tabs.append(tabBtn[k]);
    });
    body.append(tabs);

    const row = W.h('div', { class: 'w-row' });
    body.append(row);
    const teeth = (key, label, types, lo, hi) => {
      const sl = W.slider({ label, min: lo, max: hi, step: 1, value: s[key], fmt: (v) => v + ' teeth', oninput: (v) => { s[key] = +v; update(); } });
      row.append(sl.el);
      return { sl, types, key };
    };
    const sliders = [
      teeth('a', 'Driver (gear 1)', ['simple'], 10, 60), teeth('i', 'Idler', ['simple-idler'], 10, 60), teeth('b', 'Driven', ['simple'], 10, 60),
      teeth('a', 'Gear 1 (driver)', ['compound'], 10, 60), teeth('b', 'Gear 2', ['compound'], 10, 60),
      teeth('c', 'Gear 3 (on shaft 2)', ['compound'], 10, 60), teeth('d', 'Gear 4 (output)', ['compound'], 10, 60),
      teeth('sun', 'Sun', ['epicyclic'], 12, 60), teeth('planet', 'Each planet', ['epicyclic'], 12, 48)
    ];
    const cb = W.h('input', { type: 'checkbox', onchange: () => { s.idler = cb.checked; update(); } });
    cb.checked = s.idler;
    const cbLabel = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, cb, W.h('span', { class: 'w-lab', text: 'Add an idler gear' }));
    row.append(cbLabel);

    const select = (label, options, onchange) => {
      const sel = W.h('select', { onchange: () => onchange(sel.value) });
      options.forEach(([v, t]) => sel.append(W.h('option', { value: v, text: t })));
      const wrap = W.h('label', { class: 'w-ctl' }, W.h('span', { class: 'w-lab', text: label }), sel);
      row.append(wrap);
      return { el: wrap, sel };
    };
    const MEMBERS = [['sun', 'Sun'], ['ring', 'Ring'], ['carrier', 'Carrier']];
    const selFixed = select('Held still', MEMBERS, (v) => {
      s.fixed = v;
      s.input = v === 'sun' ? 'ring' : 'sun';
      update();
    });
    const selInput = select('Input', MEMBERS, (v) => { s.input = v; update(); });

    const row2 = W.h('div', { class: 'w-row' });
    const sRpm = W.slider({ label: 'Input speed', min: 10, max: 6000, step: 10, value: s.rpm, fmt: (v) => v + ' rev/min', oninput: (v) => { s.rpm = +v; update(); } });
    const sT = W.slider({ label: 'Input torque', min: 0.5, max: 200, step: 0.5, value: s.torque, fmt: (v) => v + ' N m', oninput: (v) => { s.torque = +v; update(); } });
    const sE = W.slider({ label: 'Efficiency', min: 0.5, max: 1, step: 0.01, value: s.eff, fmt: (v) => Math.round(v * 100) + '%', oninput: (v) => { s.eff = +v; update(); } });
    row2.append(sRpm.el, sT.el, sE.el);
    body.append(row2);

    let sol = null, tau = 0, factor = 1, playing = false, anim = null;

    function gearPath(ctx, x, y, N, m, th, ring) {
      const rp = N * m / 2, p = TAU / N;
      const tip = ring ? rp - m : rp + m, root = ring ? rp + 1.2 * m : rp - 1.2 * m;
      for (let k = 0; k < N; k++) {
        const a = th + k * p;
        [[-0.31, root], [-0.16, tip], [0.16, tip], [0.31, root]].forEach(([off, r], j) => {
          const px = x + r * Math.cos(a + off * p), py = y + r * Math.sin(a + off * p);
          if (k === 0 && j === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        });
      }
      ctx.closePath();
    }
    function turnArrow(ctx, x, y, r, dir, col) {
      if (!(r > 8) || !dir) return;
      const a0 = -Math.PI / 2 - 0.9 * dir, a1 = -Math.PI / 2 + 0.9 * dir;
      ctx.strokeStyle = col; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(x, y, r, a0, a1, dir < 0); ctx.stroke();
      const ex = x + r * Math.cos(a1), ey = y + r * Math.sin(a1), h = a1 + dir * Math.PI / 2;
      ctx.fillStyle = col; ctx.beginPath();
      ctx.moveTo(ex + 7 * Math.cos(h), ey + 7 * Math.sin(h));
      ctx.lineTo(ex + 4 * Math.cos(a1), ey + 4 * Math.sin(a1));
      ctx.lineTo(ex - 4 * Math.cos(a1), ey - 4 * Math.sin(a1));
      ctx.closePath(); ctx.fill();
    }
    function tag(ctx, c, text, x, y) {
      ctx.font = '600 12px ' + c.font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const w = ctx.measureText(text).width + 6;
      ctx.fillStyle = c.sheet; ctx.fillRect(x - w / 2, y - 8, w, 16);
      ctx.fillStyle = c.ink; ctx.fillText(text, x, y);
    }
    const ang = (rpm) => rpm * TAU / 60 * tau;

    const cv = W.canvas(body, {
      height: 300, label: 'Animated gear train', describe: () => describe(),
      draw(ctx, w, h, c) {
        ctx.clearRect(0, 0, w, h);
        if (!sol || w < 60 || h < 60) return;
        ctx.lineJoin = 'round';
        if (sol.epi) {
          const E = sol.epi, R = E.Nr / 2 + 3, m = Math.min((w - 12) / (2 * R), (h - 12) / (2 * R));
          if (!(m > 0)) return;
          const cx = w / 2, cy = h / 2;
          const style = (name) => { ctx.strokeStyle = s.fixed === name ? c.ink3 : c.ink; ctx.lineWidth = 1.2; };
          ctx.beginPath(); ctx.arc(cx, cy, R * m, 0, TAU);
          gearPath(ctx, cx, cy, E.Nr, m, E.ringPh + ang(E.w.ring), true);
          ctx.fillStyle = c.rule; ctx.fill('evenodd'); style('ring'); ctx.stroke();
          ctx.beginPath(); gearPath(ctx, cx, cy, E.Ns, m, ang(E.w.sun)); ctx.fillStyle = c.card; ctx.fill(); style('sun'); ctx.stroke();
          const cents = E.planets.map((p) => {
            const psi = p.psi + ang(E.w.carrier), x = cx + E.d * m * Math.cos(psi), y = cy + E.d * m * Math.sin(psi);
            const th = p.ph + ang(E.w.carrier) + ang(E.wp - E.w.carrier);
            ctx.beginPath(); gearPath(ctx, x, y, E.Np, m, th); ctx.fillStyle = c.card; ctx.fill(); ctx.strokeStyle = c.ink2; ctx.lineWidth = 1.2; ctx.stroke();
            ctx.beginPath(); ctx.arc(x + 0.3 * E.Np * m * Math.cos(th), y + 0.3 * E.Np * m * Math.sin(th), 2.5, 0, TAU); ctx.fillStyle = c.ink2; ctx.fill();
            return [x, y];
          });
          ctx.strokeStyle = s.fixed === 'carrier' ? c.ink3 : c.sc; ctx.lineWidth = 4;
          cents.forEach(([x, y]) => { ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, y); ctx.stroke(); });
          cents.concat([[cx, cy]]).forEach(([x, y]) => { ctx.beginPath(); ctx.arc(x, y, 4, 0, TAU); ctx.fillStyle = c.sheet; ctx.fill(); ctx.strokeStyle = c.ink; ctx.lineWidth = 1.2; ctx.stroke(); });
          turnArrow(ctx, cx, cy, E.Ns * m / 2 * 0.6, Math.sign(E.w.sun), c.sc2);
          tag(ctx, c, s.fixed === 'sun' ? 'sun (held)' : 'sun', cx, cy + Math.max(14, E.Ns * m / 4));
          if (s.fixed === 'ring') tag(ctx, c, 'ring held', cx, cy + (R - 1.4) * m - 4);
          if (s.fixed === 'carrier') tag(ctx, c, 'carrier held', cx, cy - 14);
          return;
        }
        let x0 = Infinity, x1 = -Infinity, rmax = 0;
        sol.gears.forEach((g) => { const r = g.N / 2 + 1; x0 = Math.min(x0, g.x - r); x1 = Math.max(x1, g.x + r); rmax = Math.max(rmax, r); });
        const m = Math.min((w - 16) / (x1 - x0), (h - 60) / (2 * rmax));
        if (!(m > 0)) return;
        const ox = (w - m * (x1 - x0)) / 2 - m * x0, cy = (h - 26) / 2;
        const draw = (g, i) => {
          const x = ox + m * g.x, th = g.ph + ang(g.w);
          ctx.beginPath(); gearPath(ctx, x, cy, g.N, m, th);
          ctx.globalAlpha = g.front ? 0.88 : 1;
          ctx.fillStyle = g.front ? c.card : c.rule; ctx.fill(); ctx.globalAlpha = 1;
          ctx.strokeStyle = g.front ? c.sc : c.ink; ctx.lineWidth = 1.3; ctx.stroke();
          ctx.beginPath(); ctx.arc(x + 0.3 * g.N * m * Math.cos(th), cy + 0.3 * g.N * m * Math.sin(th), 2.5, 0, TAU); ctx.fillStyle = c.ink2; ctx.fill();
          ctx.beginPath(); ctx.arc(x, cy, 3.5, 0, TAU); ctx.fillStyle = c.ink; ctx.fill();
          turnArrow(ctx, x, cy, g.N * m / 2 * 0.62, Math.sign(g.w), c.sc2);
        };
        sol.gears.forEach(draw);
        sol.gears.forEach((g, i) => {
          const x = ox + m * g.x;
          const name = s.type === 'compound' ? (i + 1) + ': ' + g.N : (g.idler ? 'idler ' : i === 0 ? 'driver ' : 'driven ') + g.N;
          let y = cy + (g.N / 2 + 1) * m + 11;
          if (s.type === 'compound' && i > 1) y = cy + 18;
          tag(ctx, c, name, s.type === 'compound' && i === 1 ? x - g.N * m / 4 : x, Math.min(h - 10, y));
        });
      }
    });

    const rd = W.readout([['ratio', 'Ratio (input speed ÷ output speed)'], ['n', 'Output speed'], ['dir', 'Output direction'], ['t', 'Output torque']]);
    body.append(rd.el);
    const note = W.h('p', { class: 'w-note' });
    const slow = W.h('p', { class: 'w-note' });
    const bar = W.h('div', { class: 'w-row' });
    const still = W.reducedMotion();
    const play = W.h('button', { class: 'btn btn-sm', type: 'button', text: still ? 'Step' : 'Play', onclick: () => {
      if (still) { tau += 5 / Math.max(1, Math.abs(s.rpm)); cv.redraw(); return; }
      playing = !playing; play.textContent = playing ? 'Pause' : 'Play';
      if (playing) anim.start(); else anim.stop();
    } });
    bar.append(play);
    body.append(bar, note, slow);

    anim = W.animate((dt) => {
      tau += Math.min(dt > 1 ? dt / 1000 : dt, 0.05) * factor;
      cv.redraw();
    }, { still: () => cv.redraw() });

    const fm = (v) => String(W.fmt(v, 3));
    function describe() {
      if (!sol) return '';
      const dir = sol.ratio > 0 ? 'the same direction as the input' : 'the opposite direction to the input';
      return note.textContent + ' The ratio is ' + fm(Math.abs(sol.ratio)) + ', the output turns at ' + fm(Math.abs(sol.out)) + ' revolutions per minute in ' + dir + '.';
    }

    function update() {
      cb.checked = s.idler;
      Object.keys(tabBtn).forEach((k) => tabBtn[k].setAttribute('aria-pressed', String(k === s.type)));
      sliders.forEach((q) => {
        const on = q.types.includes(s.type) || (q.types[0] === 'simple-idler' && s.type === 'simple' && s.idler);
        q.sl.el.style.display = on ? '' : 'none';
        if (on) q.sl.set(s[q.key]);
      });
      cbLabel.style.display = s.type === 'simple' ? 'flex' : 'none';
      selFixed.el.style.display = selInput.el.style.display = s.type === 'epicyclic' ? '' : 'none';
      if (s.input === s.fixed) s.input = s.fixed === 'sun' ? 'ring' : 'sun';
      selFixed.sel.value = s.fixed;
      selInput.sel.value = s.input;
      Array.from(selInput.sel.options).forEach((o) => { o.disabled = o.value === s.fixed; });
      const n = s.type === 'compound' ? [s.a, s.b, s.c, s.d] : s.type === 'epicyclic' ? [s.sun, s.planet] : [s.a, s.b, s.i];
      sol = solve({ type: s.type, n, idler: s.idler, fixed: s.fixed, input: s.input, rpm: s.rpm, torque: s.torque, eff: s.eff });
      const top = Math.max.apply(null, sol.speeds.map(Math.abs));
      factor = top > 15 ? 15 / top : 1;
      tau = 0;
      const R = Math.abs(sol.ratio);
      rd.set('ratio', fm(R) + (R >= 1 ? ' (speed reduced)' : ' (speed raised)'));
      rd.set('n', fm(Math.abs(sol.out)) + ' rev/min' + (s.type === 'epicyclic' ? ' (' + sol.outName + ')' : ''));
      rd.set('dir', sol.ratio > 0 ? 'same as input' : 'opposite to input');
      rd.set('t', fm(sol.torque) + ' N m');
      if (s.type === 'epicyclic') {
        const E = sol.epi;
        note.textContent = 'Sun ' + E.Ns + ' teeth, ' + E.planets.length + ' planets of ' + E.Np + ', ring ' + E.Nr + ' teeth. The ' + s.fixed + ' is held, the ' + s.input + ' is driven and the ' + sol.outName + ' is the output. Planets spin at ' + fm(Math.abs(E.wp)) + ' rev/min.';
      } else if (s.type === 'compound') {
        note.textContent = 'Gear 1 (' + s.a + ') drives gear 2 (' + s.b + '). Gear 3 (' + s.c + ') shares the shaft of gear 2 and drives gear 4 (' + s.d + '). Gears 3 and 4 are in front.';
      } else {
        note.textContent = 'Driver ' + s.a + ' teeth, ' + (s.idler ? 'idler ' + s.i + ' teeth, ' : '') + 'driven ' + s.b + ' teeth. Try adding or removing the idler.';
      }
      slow.textContent = factor < 1 ? 'The drawing is slowed ' + fm(1 / factor) + ' times. Simplified model: one efficiency for the whole train.' : 'Simplified model: one efficiency for the whole train.';
      cv.redraw();
    }
    update();
  });
})();
