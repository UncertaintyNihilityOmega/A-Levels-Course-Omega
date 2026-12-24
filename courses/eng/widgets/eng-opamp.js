/* eng-opamp: op-amp lab for eng.opamps. Owner: P11.
   data-circuit="inverting|noninverting|follower|summing|difference|comparator|schmitt" data-r1 data-rf (kΩ)
   data-vin (peak V) data-f (Hz) data-vs (supply, V) data-gbp (Hz) data-sr (V/µs)
   Left: the circuit with node voltages at one moment (exact Kirchhoff, no input current). Right: two periods.
   Model: ideal gain, then first-order roll-off at GBP / noise gain, then slew limit, then saturation at ±V_S. */
(function () {
  'use strict';
  const CIRCUITS = { inverting: 'Inverting amplifier', noninverting: 'Non-inverting amplifier', follower: 'Voltage follower',
    summing: 'Summing amplifier', difference: 'Difference amplifier', comparator: 'Comparator', schmitt: 'Schmitt trigger (inverting)' };
  const E24 = [10, 11, 12, 13, 15, 16, 18, 20, 22, 24, 27, 30, 33, 36, 39, 43, 47, 51, 56, 62, 68, 75, 82, 91];
  const LIST = [];
  for (let k = -2; k <= 1; k++) E24.forEach((b) => LIST.push(+(b * Math.pow(10, k)).toPrecision(3)));
  LIST.push(1000);
  const step = (r, dir) => dir > 0 ? (LIST.find((v) => v > r * 1.001) || LIST[LIST.length - 1])
    : ([...LIST].reverse().find((v) => v < r * 0.999) || LIST[0]);
  const isSwitch = (c) => c === 'comparator' || c === 'schmitt';
  const gain = (s) => ({ inverting: -s.rf / s.r1, noninverting: 1 + s.rf / s.r1, follower: 1, summing: -s.rf / s.r1, difference: s.rf / s.r1 })[s.c];
  const noiseGain = (s) => s.c === 'follower' ? 1 : s.c === 'summing' ? 1 + 2 * s.rf / s.r1 : 1 + s.rf / s.r1;
  // comparator reference from the divider RF (top) over R1 (bottom); Schmitt fraction fed back
  const thresholds = (s) => ({ ref: s.vs * s.r1 / (s.r1 + s.rf), beta: s.r1 / (s.r1 + s.rf), ut: s.vs * s.r1 / (s.r1 + s.rf), lt: -s.vs * s.r1 / (s.r1 + s.rf) });
  const noise = (th) => 0.35 * Math.sin(29 * th) + 0.15 * Math.sin(61 * th + 1);
  function inputs(s, th) {
    const a = s.vin * Math.sin(th);
    if (s.c === 'summing') return { v1: a, v2: s.vin / 2 * Math.sin(3 * th) };
    if (s.c === 'difference') { const hum = Math.sin(2 * th); return { v1: hum, v2: hum + a }; }
    if (isSwitch(s.c)) return { v1: a + (s.noise ? noise(th) : 0) };
    return { v1: a };
  }
  const ideal = (s, i) => s.c === 'summing' ? -s.rf / s.r1 * (i.v1 + i.v2) : s.c === 'difference' ? s.rf / s.r1 * (i.v2 - i.v1) : gain(s) * i.v1;

  function simulate(s) {
    const N = 2000, dt = 1 / (s.f * N), sw = isSwitch(s.c);
    const fc = s.gbp / noiseGain(s), useBw = !sw && s.bw;
    const settle = useBw ? Math.min(200, Math.ceil(10 / (2 * Math.PI * fc) * s.f) + 2) : 2;
    const k = useBw ? 1 - Math.exp(-2 * Math.PI * fc * dt) : 1;
    const lim = s.sr * 1e6 * dt, th0 = thresholds(s);
    let y = 0, high = true, clipped = false, slewed = false, peak = 0, switches = 0, last = null;
    const out = [], inp = [];
    for (let n = 0; n < (settle + 2) * N; n++) {
      const th = 2 * Math.PI * n / N, i = inputs(s, th), rec = n >= settle * N;
      let u;
      if (s.c === 'comparator') u = i.v1 > th0.ref ? s.vs : -s.vs;
      else if (s.c === 'schmitt') { if (i.v1 > th0.ut) high = false; else if (i.v1 < th0.lt) high = true; u = high ? s.vs : -s.vs; }
      else u = ideal(s, i);
      if (sw) { const st = u > 0; if (rec && last !== null && st !== last) switches++; last = st; }
      let z = useBw ? y + (u - y) * k : u;
      if (s.slew && Math.abs(z - y) > lim * 1.000001) z = y + Math.sign(z - y) * lim;
      if ((s.sat || sw) && Math.abs(z) > s.vs) { z = Math.sign(z) * s.vs; if (rec && !sw) clipped = true; }
      // held at the supply, the output is not slewing, however fast the ideal output is still moving
      if (rec && s.slew && Math.abs(z - y) > lim * 0.999) slewed = true;
      y = z;
      if (rec) { out.push(z); inp.push(i); peak = Math.max(peak, Math.abs(z)); }
    }
    const x = s.f / fc;
    return { out, inp, N, peak, clipped, slewed, switches: Math.round(switches / 2), fc,
      mag: useBw ? 1 / Math.sqrt(1 + x * x) : 1, phase: useBw ? -Math.atan(x) * 180 / Math.PI : 0 };
  }

  // node voltages V+ and V− from Kirchhoff with no input current
  function nodes(s, i, vo) {
    const r = s.r1, f = s.rf, th = thresholds(s);
    if (s.c === 'inverting') return { p: 0, m: (i.v1 * f + vo * r) / (r + f) };
    if (s.c === 'noninverting') return { p: i.v1, m: vo * r / (r + f) };
    if (s.c === 'follower') return { p: i.v1, m: vo };
    if (s.c === 'summing') return { p: 0, m: (i.v1 / r + i.v2 / r + vo / f) / (2 / r + 1 / f) };
    if (s.c === 'difference') return { p: i.v2 * f / (r + f), m: (i.v1 * f + vo * r) / (r + f) };
    if (s.c === 'comparator') return { p: i.v1, m: th.ref };
    return { p: th.beta * vo, m: i.v1 };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { simulate, gain, noiseGain, thresholds, nodes, step, ideal, inputs }; return; }

  const v2 = (x) => (Math.abs(x) < 0.005 ? '0.00' : x.toFixed(2)).replace('-', '−') + ' V';
  const kohm = (r) => (r >= 1000 ? (r / 1000) + ' MΩ' : r + ' kΩ');
  const hz = (f) => f >= 1e6 ? +(f / 1e6).toPrecision(3) + ' MHz' : f >= 1000 ? +(f / 1000).toPrecision(3) + ' kHz' : +f.toPrecision(3) + ' Hz';

  function circuit(s, i, vo) {
    const n = nodes(s, i, vo), o = [];
    const P = (d, c) => o.push('<path class="' + (c || 'ln') + '" d="' + d + '"/>');
    const T = (x, y, t, a, c) => o.push('<text class="' + (c || 'tl') + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || 'middle') + '">' + t + '</text>');
    const R = (x, y, vert) => o.push('<rect class="f2 s-ink sw1" x="' + (x - (vert ? 6 : 16)) + '" y="' + (y - (vert ? 16 : 6)) + '" width="' + (vert ? 12 : 32) + '" height="' + (vert ? 32 : 12) + '"/>');
    const D = (x, y) => o.push('<circle class="fi" cx="' + x + '" cy="' + y + '" r="2.8"/>');
    const O = (x, y) => o.push('<circle class="fp s-ink sw1" cx="' + x + '" cy="' + y + '" r="3"/>');
    const G = (x, y) => P('M' + x + ' ' + y + 'v7M' + (x - 9) + ' ' + (y + 7) + 'h18M' + (x - 5.5) + ' ' + (y + 11) + 'h11M' + (x - 2) + ' ' + (y + 15) + 'h4');
    const plusTop = s.c === 'noninverting' || s.c === 'follower';
    o.push('<path class="f1 s-ink sw1" d="M154 76L230 100 154 124Z"/>');
    T(164, 93, plusTop ? '+' : '−'); T(164, 116, plusTop ? '−' : '+');
    P('M230 100L289 100'); O(292, 100);
    T(288, 78, 'out'); T(288, 94, v2(vo));
    let h = 190;
    const feedbackTop = (from) => { P('M124 ' + from + 'L124 34 164 34'); R(180, 34); P('M196 34L250 34 250 100'); D(250, 100); T(180, 22, 'R(F) ' + kohm(s.rf)); };
    if (s.c === 'inverting') {
      O(24, 88); P('M27 88L60 88M92 88L154 88'); R(76, 88); T(76, 76, kohm(s.r1)); T(8, 62, 'in ' + v2(i.v1), 'start');
      D(124, 88); feedbackTop(88); P('M154 112L136 112 136 138'); G(136, 138); T(30, 118, '− node ' + v2(n.m), 'start'); T(150, 152, '+ node 0 V', 'start');
    } else if (s.c === 'noninverting' || s.c === 'schmitt') {
      h = 232;
      O(24, 88); P('M27 88L154 88'); T(8, 62, 'in ' + v2(i.v1), 'start');
      D(250, 100); P('M250 100L250 160 196 160'); R(180, 160); P('M164 160L124 160 124 112 154 112'); D(124, 160); P('M124 160L124 172'); R(124, 188, true); P('M124 204L124 208'); G(124, 208);
      T(180, 148, 'R(F) ' + kohm(s.rf)); T(110, 192, kohm(s.r1), 'end');
      T(30, 134, (s.c === 'schmitt' ? '+ node ' + v2(n.p) : '− node ' + v2(n.m)), 'start');
    } else if (s.c === 'follower') {
      h = 180;
      O(24, 88); P('M27 88L154 88'); T(8, 62, 'in ' + v2(i.v1), 'start');
      D(250, 100); P('M250 100L250 150 124 150 124 112 154 112'); T(30, 134, '− node ' + v2(n.m), 'start');
    } else if (s.c === 'summing') {
      O(24, 64); P('M27 64L60 64M92 64L124 64'); R(76, 64); T(76, 52, kohm(s.r1)); T(8, 40, 'in 1 ' + v2(i.v1), 'start');
      O(24, 108); P('M27 108L60 108M92 108L124 108'); R(76, 108); T(76, 130, kohm(s.r1)); T(8, 154, 'in 2 ' + v2(i.v2), 'start');
      P('M124 64L124 108M124 88L154 88'); D(124, 88); D(124, 64); feedbackTop(64); P('M154 112L142 112 142 160'); G(142, 160); T(154, 180, '− node ' + v2(n.m), 'start');
      h = 196;
    } else if (s.c === 'difference') {
      O(24, 88); P('M27 88L60 88M92 88L154 88'); R(76, 88); T(76, 76, kohm(s.r1)); T(8, 62, 'in 1 ' + v2(i.v1), 'start');
      O(24, 112); P('M27 112L60 112M92 112L154 112'); R(76, 112); T(76, 136, kohm(s.r1)); T(8, 158, 'in 2 ' + v2(i.v2), 'start');
      D(124, 88); feedbackTop(88); D(124, 112); P('M124 112L124 132'); R(124, 148, true); P('M124 164L124 168'); G(124, 168); T(140, 152, kohm(s.rf), 'start');
      T(154, 180, '− node ' + v2(n.m), 'start'); T(154, 198, '+ node ' + v2(n.p), 'start');
      h = 212;
    } else {   // comparator: reference divider R(F) over R(1) on the − input, signal on +
      h = 214;
      P('M84 30L116 30', 'ln thick'); T(124, 34, '+' + (+s.vs.toFixed(1)) + ' V', 'start');
      P('M100 30L100 40M100 72L100 104M100 136L100 140'); R(100, 56, true); R(100, 120, true); G(100, 140);
      T(86, 60, 'R(F) ' + kohm(s.rf), 'end'); T(86, 124, kohm(s.r1), 'end');
      D(100, 88); P('M100 88L154 88'); O(24, 190); P('M27 190L140 190 140 112 154 112'); T(8, 178, 'in ' + v2(i.v1), 'start');
      T(152, 144, '+ node ' + v2(n.p), 'start'); T(152, 70, '− node ' + v2(n.m), 'start');
    }
    return { svg: '<svg viewBox="0 0 320 ' + h + '" role="img" aria-label="' + CIRCUITS[s.c] + ' circuit. ' + describeNodes(s, i, vo) + '">' + o.join('') + '</svg>' };
  }
  function describeNodes(s, i, vo) {
    const n = nodes(s, i, vo);
    return 'Input ' + v2(i.v1) + (i.v2 === undefined ? '' : ', second input ' + v2(i.v2)) + ', plus node ' + v2(n.p) + ', minus node ' + v2(n.m) + ', output ' + v2(vo) + '.';
  }

  // axes with every number and name outside the plotting area, so no label sits on a curve
  function frame(ctx, w, h, col, view, xlabel) {
    const L = 34, R = 10, T = 20, B = 36;
    const X = (x) => L + (x - view.x0) / (view.x1 - view.x0) * (w - L - R), Y = (y) => h - B - (y - view.y0) / (view.y1 - view.y0) * (h - T - B);
    const tidy = (v) => String(+v.toPrecision(3)).replace('-', '−');
    ctx.font = '12px ' + col.font; ctx.lineWidth = 1; ctx.strokeStyle = col.rule; ctx.fillStyle = col.ink2;
    ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
    W.ticks(view.y0, view.y1, 4).forEach((v) => { if (v < view.y0 || v > view.y1) return; ctx.beginPath(); ctx.moveTo(L, Y(v)); ctx.lineTo(w - R, Y(v)); ctx.stroke(); ctx.fillText(tidy(v), L - 5, Y(v)); });
    ctx.textAlign = 'center'; ctx.textBaseline = 'top';
    W.ticks(view.x0, view.x1, 4).forEach((v) => { if (v > view.x1 * 1.0001) return; ctx.beginPath(); ctx.moveTo(X(v), h - B); ctx.lineTo(X(v), h - B + 4); ctx.stroke(); ctx.fillText(tidy(v), Math.min(X(v), w - 14), h - B + 6); });
    ctx.strokeStyle = col.ink2; ctx.beginPath(); ctx.moveTo(L, T); ctx.lineTo(L, h - B); ctx.moveTo(L, Y(0)); ctx.lineTo(w - R, Y(0)); ctx.stroke();
    ctx.textAlign = 'right'; ctx.textBaseline = 'bottom'; ctx.fillText(xlabel, w - R, h - 1);
    ctx.textAlign = 'left'; ctx.textBaseline = 'top'; ctx.fillText('V / V', 4, 2);
    return { X, Y };
  }

  W.register('eng-opamp', function (el, opts) {
    const { body } = W.frame(el, 'Op-amp lab', 'Change the circuit, the signal and the real-world limits');
    const num = (v, d, lo, hi) => { const n = parseFloat(v); return isFinite(n) ? Math.min(hi, Math.max(lo, n)) : d; };
    const s = { c: CIRCUITS[opts.circuit] ? opts.circuit : 'inverting', r1: num(opts.r1, 10, 0.1, 1000), rf: num(opts.rf, 100, 0.1, 1000),
      vin: num(opts.vin, 0.5, 0.05, 5), f: num(opts.f, 1000, 10, 1e6), vs: num(opts.vs, 9, 3, 18), gbp: num(opts.gbp, 1e6, 1e4, 1e7), sr: num(opts.sr, 0.5, 0.1, 20),
      sat: true, bw: true, slew: true, noise: true, moment: 90 };

    const sel = W.h('select', { id: W.uid('oa'), onchange: (e) => { s.c = e.target.value; update(); } });
    Object.keys(CIRCUITS).forEach((k) => sel.append(W.h('option', { value: k, text: CIRCUITS[k] })));
    sel.value = s.c;
    const selCtl = W.h('div', { class: 'w-ctl' }, W.h('label', { for: sel.id, text: 'Circuit' }), sel);
    const resCtl = (key, name) => {
      const val = W.h('span', { class: 'w-val', style: { minWidth: '4.5rem', textAlign: 'center' }, text: kohm(s[key]) });
      const mk = (dir, sym, word) => W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: sym, 'aria-label': word + ' ' + name, onclick: () => {
        s[key] = step(s[key], dir); val.textContent = kohm(s[key]); W.say(el, name + ' ' + kohm(s[key])); update(); } });
      return W.h('div', { class: 'w-ctl', style: { flex: '0 0 auto' }, role: 'group', 'aria-label': name }, W.h('span', { class: 'w-lab', text: name }),
        W.h('div', { style: { display: 'flex', gap: '6px', alignItems: 'center' } }, mk(-1, '−', 'Smaller'), val, mk(1, '+', 'Larger')));
    };
    const r1Ctl = resCtl('r1', 'R(1) or R(in)'), rfCtl = resCtl('rf', 'R(F)');
    const top = W.h('div', { class: 'w-row' }, selCtl, r1Ctl, rfCtl); body.append(top);

    const sl = (label, min, max, st, value, fmt, fn) => W.slider({ label, min, max, step: st, value, fmt, oninput: (v) => { fn(+v); update(); } });
    const vinCtl = sl('Input peak', 0.05, 5, 0.05, s.vin, (v) => (+v).toFixed(2) + ' V', (v) => { s.vin = v; });
    const fCtl = sl('Frequency', 1, 6, 0.01, Math.log10(s.f), (v) => hz(Math.abs(+v - Math.log10(s.f)) < 0.006 ? s.f : Math.pow(10, +v)), (v) => { s.f = +Math.pow(10, v).toPrecision(3); });
    const vsCtl = sl('Supply ±V(S)', 3, 18, 0.5, s.vs, (v) => '±' + (+v) + ' V', (v) => { s.vs = v; });
    const gbpCtl = sl('Gain–bandwidth product', 4, 7, 0.1, Math.log10(s.gbp), (v) => hz(Math.abs(+v - Math.log10(s.gbp)) < 0.06 ? s.gbp : Math.pow(10, +v)), (v) => { s.gbp = +Math.pow(10, v).toPrecision(2); });
    const srCtl = sl('Slew rate', -1, 1.3, 0.01, Math.log10(s.sr), (v) => (Math.abs(+v - Math.log10(s.sr)) < 0.006 ? s.sr : +Math.pow(10, +v).toPrecision(2)) + ' V/µs', (v) => { s.sr = +Math.pow(10, v).toPrecision(2); });
    const tCtl = sl('Moment shown (angle of input cycle)', 0, 360, 5, s.moment, (v) => v + '°', (v) => { s.moment = v; });
    body.append(W.h('div', { class: 'w-row' }, vinCtl.el, fCtl.el, vsCtl.el, gbpCtl.el, srCtl.el, tCtl.el));

    const check = (key, text) => {
      const box = W.h('input', { type: 'checkbox', onchange: (e) => { s[key] = e.target.checked; update(); } });
      box.checked = s[key];
      return W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px', flex: '0 0 auto' } }, box, W.h('span', { class: 'w-lab', text }));
    };
    const satC = check('sat', 'Supply limit'), bwC = check('bw', 'Bandwidth'), slewC = check('slew', 'Slew rate'), noiseC = check('noise', 'Add noise to input');
    body.append(W.h('div', { class: 'w-row', role: 'group', 'aria-label': 'Real op-amp effects' }, W.h('span', { class: 'w-lab', text: 'Real op-amp effects:' }), satC, bwC, slewC, noiseC));

    const fig = W.h('div', { class: 'fig small', style: { margin: '0', flex: '1 1 260px', minWidth: '0' } });
    const side = W.h('div', { style: { flex: '1 1 260px', minWidth: '0' } });
    body.append(W.h('div', { class: 'w-row', style: { alignItems: 'center' } }, fig, side));
    let sim = simulate(s);
    const idx = () => Math.min(sim.out.length - 1, Math.round(s.moment / 360 * sim.N));
    const cv = W.canvas(side, { height: 240, label: 'Input and output voltage against time', describe: () => '', draw: (ctx, w, h, c) => {
      if (w < 40 || h < 40) return;
      const sw = isSwitch(s.c);
      let m = sim.peak;
      sim.inp.forEach((i) => { m = Math.max(m, Math.abs(i.v1), Math.abs(i.v2 || 0)); });
      if (sw || s.sat && sim.clipped) m = Math.max(m, s.vs);
      m = Math.max(m, 0.1) * 1.18;
      const view = { x0: 0, x1: 2 / s.f * 1000, y0: -m, y1: m };
      let unit = 'ms';
      if (view.x1 < 0.1) { view.x1 *= 1000; unit = 'µs'; }
      const A = frame(ctx, w, h, c, view, 't / ' + unit);
      const X = (k) => A.X(k / sim.out.length * view.x1);
      const line = (get, colour, width, dash) => {
        ctx.beginPath(); ctx.strokeStyle = colour; ctx.lineWidth = width; ctx.setLineDash(dash || []);
        for (let k = 0; k < sim.out.length; k += 4) { const x = X(k), y = A.Y(get(k)); if (k) ctx.lineTo(x, y); else ctx.moveTo(x, y); }
        ctx.stroke(); ctx.setLineDash([]);
      };
      const level = (v) => { if (Math.abs(v) <= m) { ctx.beginPath(); ctx.strokeStyle = c.ink3; ctx.lineWidth = 1; ctx.setLineDash([5, 4]); ctx.moveTo(A.X(0), A.Y(v)); ctx.lineTo(A.X(view.x1), A.Y(v)); ctx.stroke(); ctx.setLineDash([]); } };
      const th = thresholds(s);
      if (s.c === 'comparator') level(th.ref);
      else if (s.c === 'schmitt') { level(th.ut); level(th.lt); }
      else if (s.sat) { level(s.vs); level(-s.vs); }
      if (s.c === 'summing') line((k) => sim.inp[k].v1 + sim.inp[k].v2, c.sc2, 1.5);
      else if (s.c === 'difference') { line((k) => sim.inp[k].v1, c.ink3, 1, [2, 3]); line((k) => sim.inp[k].v2 - sim.inp[k].v1, c.sc2, 1.5); }
      else line((k) => sim.inp[k].v1, c.sc2, 1.5);
      line((k) => sim.out[k], c.sc, 2.6);
      ctx.beginPath(); ctx.strokeStyle = c.red; ctx.lineWidth = 1.5; ctx.moveTo(X(idx()), A.Y(m)); ctx.lineTo(X(idx()), A.Y(-m)); ctx.stroke();
    } });
    const key = W.h('p', { class: 'w-note' }); side.append(key);
    const out = W.readout([['ideal', 'Gain or switching levels'], ['peak', 'Output peak'], ['state', 'Output'], ['extra', 'At this frequency']]);
    body.append(out.el);
    const tip = W.h('p', { class: 'w-note' }); body.append(tip);

    function update() {
      sim = simulate(s);
      const sw = isSwitch(s.c), k = idx(), th = thresholds(s);
      const needR1 = s.c !== 'follower';
      r1Ctl.style.display = needR1 ? '' : 'none'; rfCtl.style.display = needR1 ? '' : 'none';
      satC.style.display = sw ? 'none' : 'flex'; bwC.style.display = sw ? 'none' : 'flex';
      noiseC.style.display = sw ? 'flex' : 'none';
      gbpCtl.el.style.display = sw ? 'none' : '';
      fig.innerHTML = circuit(s, sim.inp[k], sim.out[k]).svg;
      tip.textContent = sw ? 'Try: count the switches per cycle with noise on, then change between Comparator and Schmitt trigger. Real outputs often stop short of the supplies.'
        : 'Try: raise the input until the output clips; then raise the frequency and switch the effects off one at a time. Model: ideal gain, first-order roll-off at GBP ÷ noise gain, slew limit, then ±V(S). Real outputs often stop short of the supplies.';
      key.textContent = 'Thick line: output. Thin line: ' + (s.c === 'summing' ? 'sum of the two inputs (the second is half as big, at three times the frequency).'
        : s.c === 'difference' ? 'difference in 2 − in 1; dotted: the 1 V hum on both inputs.' : 'input.') +
        (s.c === 'comparator' ? ' Dashed: reference.' : s.c === 'schmitt' ? ' Dashed: thresholds.' : s.sat ? ' Dashed: supplies.' : '') + ' Upright line: the moment in the circuit.';
      const state = sw ? 'switches ' + sim.switches + (sim.switches === 1 ? ' time' : ' times') + ' per cycle'
        : sim.clipped && sim.slewed ? 'clipped and slew limited' : sim.clipped ? 'clipped' : sim.slewed ? 'slew limited' : sim.mag < 0.944 ? 'clean, but smaller (bandwidth)' : 'clean';
      out.set('ideal', s.c === 'comparator' ? 'reference ' + v2(th.ref) : s.c === 'schmitt' ? 'thresholds ±' + th.ut.toFixed(2) + ' V' : (+gain(s).toPrecision(3)).toString().replace('-', '−'));
      out.set('peak', v2(sim.peak));
      out.set('state', state);
      out.set('extra', sw ? 'slew rate ' + (s.slew ? 'limits the edges' : 'not limiting') : !s.bw ? 'bandwidth switched off'
        : 'bandwidth ' + hz(sim.fc) + ', gain ×' + sim.mag.toFixed(2) + ', phase ' + sim.phase.toFixed(0).replace('-', '−') + '°');
      cv.describe = () => CIRCUITS[s.c] + '. Input peak ' + s.vin.toFixed(2) + ' V at ' + hz(s.f) + '. Output peak ' + v2(sim.peak) + ', ' + state + '.';
      cv.redraw();
    }
    update();
  });
})();
