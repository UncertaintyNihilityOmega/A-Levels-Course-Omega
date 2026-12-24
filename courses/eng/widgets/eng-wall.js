/* eng-wall: layered wall builder. Owner: package P9 (eng.heat).
   data-layers="brick:102.5,cavity:50,wool:100,block:100" (mm, listed outside to inside), data-ti (inside air, °C), data-to (outside air, °C).
   Steady one-dimensional conduction with fixed surface resistances. Node test: data/eng-wall.test.js. */
(function () {
  'use strict';
  const RSI = 0.13, RSE = 0.04, RCAV = 0.18, DEW = 12, AREA = 100, MAXN = 8;
  // k in W/(m K); values as in the chapter
  const MAT = {
    brick: { name: 'brick', k: 0.6, mm: 102.5 },
    block: { name: 'insulating block', short: 'block', k: 0.15, mm: 100 },
    concrete: { name: 'concrete', k: 0.8, mm: 100 },
    cavity: { name: 'cavity', k: null, mm: 50 },
    wool: { name: 'mineral wool', short: 'wool', k: 0.04, mm: 100 },
    foam: { name: 'polystyrene foam', short: 'foam', k: 0.033, mm: 60 },
    wood: { name: 'wood', k: 0.12, mm: 20 },
    glass: { name: 'glass', k: 0.8, mm: 4 },
    steel: { name: 'steel', k: 50, mm: 2 }
  };
  const DEFAULT = 'brick:102.5,cavity:50,wool:100,block:100';

  const resist = (l) => (l.id === 'cavity' ? RCAV : (l.mm / 1000) / MAT[l.id].k);

  function parse(str) {
    const out = [], bad = [];
    String(str == null ? '' : str).split(',').forEach((part) => {
      if (!part.trim()) return;
      const [rawId, rawMm] = part.split(':');
      const id = (rawId || '').trim().toLowerCase(), mm = parseFloat(rawMm);
      if (!Object.prototype.hasOwnProperty.call(MAT, id) || out.length >= MAXN) { bad.push(part.trim()); return; }
      if (!isFinite(mm)) { bad.push(part.trim()); out.push({ id, mm: MAT[id].mm }); return; }
      const c = Math.min(300, Math.max(1, mm));
      if (c !== mm) bad.push(part.trim());
      out.push({ id, mm: c });
    });
    return { layers: out, bad };
  }

  // layers listed outside to inside; T[i] is the temperature at the i-th node from the outside air
  function compute(layers, ti, to) {
    const rs = [RSE].concat(layers.map(resist), [RSI]);
    const R = rs.reduce((a, b) => a + b, 0), U = 1 / R, q = (ti - to) / R;
    const T = [to];
    for (const r of rs) T.push(T[T.length - 1] + q * r);
    const inner = T[layers.length + 1];
    // where does the temperature, going outwards from the room, first fall below the dew point?
    let dew;
    if (ti <= DEW) dew = { kind: 'room' };
    else if (inner < DEW) dew = { kind: 'surface' };
    else {
      dew = { kind: 'none' };
      for (let i = layers.length - 1; i >= 0; i--) {
        const cold = T[i + 1], warm = T[i + 2];          // the two faces of layer i
        if (cold < DEW) {
          const frac = (warm - DEW) / (warm - cold);      // from the inside face
          dew = { kind: 'inside', layer: i, depth: frac * layers[i].mm };
          break;
        }
      }
    }
    return { R, U, q, T, rs, inner, lossW: U * AREA * (ti - to), dew };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { compute, parse, resist, MAT }; return; }

  W.register('eng-wall', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    let p = parse(opts.layers === undefined ? DEFAULT : opts.layers);
    let warn = p.bad.length ? 'Some layers could not be used as written: ' + p.bad.join(', ') + '.' : '';
    if (!p.layers.length) { p = parse(DEFAULT); warn = 'No usable layers were given, so the example wall is shown.'; }
    const s = { layers: p.layers, ti: num(opts.ti, 20, -30, 40), to: num(opts.to, 0, -30, 40), dew: true };
    const { body } = W.frame(el, 'Wall builder', 'Layers from outside (left) to inside (right)');

    const err = W.h('div', { class: 'w-err', text: warn });
    if (!warn) err.style.display = 'none';
    const fmtT = (v) => W.fix(+v, 0) + ' °C';
    const sIn = W.slider({ label: 'Inside air', min: -30, max: 40, step: 1, value: s.ti, fmt: fmtT, oninput: (v) => { s.ti = +v; update(); } });
    const sOut = W.slider({ label: 'Outside air', min: -30, max: 40, step: 1, value: s.to, fmt: fmtT, oninput: (v) => { s.to = +v; update(); } });
    const cb = W.h('input', { type: 'checkbox', onchange: (e) => { s.dew = e.target.checked; update(); } });
    cb.checked = true;
    const cbl = W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '8px' } }, cb, W.h('span', { class: 'w-lab', text: 'Show 12 °C dew point line' }));
    body.append(err, W.h('div', { class: 'w-row' }, sIn.el, sOut.el, cbl));

    const cv = W.canvas(body, { height: 270, label: 'Wall section with the temperature line', describe: () => describe(), draw: (ctx, w, h, c) => draw(ctx, w, h, c) });
    const out = W.readout([['r', 'Total resistance (m² K/W)'], ['u', 'U-value (W/m² K)'], ['q', 'Heat flow through 100 m²'], ['ts', 'Inside surface temperature']]);
    const dewMsg = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    const list = W.h('div', {});
    const sel = W.h('select', { 'aria-label': 'Material of the new layer' });
    Object.keys(MAT).forEach((id) => sel.append(W.h('option', { value: id, text: MAT[id].name })));
    sel.value = 'wool';
    const add = W.h('button', { class: 'btn btn-sm', type: 'button', text: 'Add layer on the inside', onclick: () => {
      if (s.layers.length >= MAXN) { W.say(el, 'The wall already has ' + MAXN + ' layers.'); dewMsg.textContent = 'The wall already has ' + MAXN + ' layers: remove one first.'; return; }
      s.layers.push({ id: sel.value, mm: MAT[sel.value].mm });
      rows(); update(); W.say(el, MAT[sel.value].name + ' added.');
    } });
    body.append(out.el, dewMsg, list, W.h('div', { class: 'w-row' }, sel, add),
      W.h('p', { class: 'w-note', text: 'Try: remove the wool, then move a layer and watch the temperature line. Surface resistances 0.04 (outside) and 0.13 (inside) are included; a cavity is a fixed 0.18 m² K/W at any width. The dew point line is a simplified condensation check.' }));

    function rows() {
      list.textContent = '';
      s.layers.forEach((l, i) => {
        const m = MAT[l.id];
        const head = (i + 1) + '. ' + m.name + (l.id === 'cavity' ? ' (fixed R = 0.18)' : ' (k = ' + m.k + ')');
        const sl = W.slider({ label: head, min: 1, max: 300, step: 0.5, value: l.mm, fmt: (v) => +v + ' mm', oninput: (v) => { l.mm = +v; update(); } });
        sl.el.style.flex = '1 1 240px';
        const btn = (txt, label, fn, key) => {
          const b = W.h('button', { class: 'btn btn-sec btn-sm', type: 'button', text: txt, 'aria-label': label, onclick: fn });
          b.dataset.key = key; return b;
        };
        const move = (d) => {
          const j = i + d;
          if (j < 0 || j >= s.layers.length) { W.say(el, 'This layer is already at the ' + (d < 0 ? 'outside' : 'inside') + ' face.'); return; }
          s.layers.splice(i, 1); s.layers.splice(j, 0, l);
          rows(); update(); focus(j, d < 0 ? 'out' : 'in'); W.say(el, m.name + ' is now layer ' + (j + 1) + ' from the outside.');
        };
        const remove = () => {
          if (s.layers.length <= 1) { W.say(el, 'A wall needs at least one layer.'); dewMsg.textContent = 'A wall needs at least one layer.'; return; }
          s.layers.splice(i, 1); rows(); update(); focus(Math.min(i, s.layers.length - 1), 'del'); W.say(el, m.name + ' removed.');
        };
        list.append(W.h('div', { class: 'w-row', style: { alignItems: 'flex-end' } }, sl.el,
          W.h('div', { style: { display: 'flex', gap: '6px' } },
            btn('◀ out', 'Move layer ' + (i + 1) + ', ' + m.name + ', towards the outside', () => move(-1), 'out' + i),
            btn('in ▶', 'Move layer ' + (i + 1) + ', ' + m.name + ', towards the inside', () => move(1), 'in' + i),
            btn('×', 'Remove layer ' + (i + 1) + ', ' + m.name, remove, 'del' + i))));
      });
    }
    function focus(i, kind) { const b = list.querySelector('button[data-key="' + kind + i + '"]'); if (b) b.focus(); }

    let res = compute(s.layers, s.ti, s.to);
    const t1 = (v) => W.fix(v, 1) + ' °C';

    function dewText() {
      const d = res.dew;
      if (d.kind === 'room') return 'The inside air is at or below 12 °C, so this check does not apply.';
      if (d.kind === 'surface') return 'Condensation risk: the inside surface of the wall is below 12 °C.';
      if (d.kind === 'none') return 'No condensation risk by this check: the whole wall is above 12 °C.';
      const l = s.layers[d.layer];
      return 'The line falls to 12 °C in layer ' + (d.layer + 1) + ' (' + MAT[l.id].name + '), ' + W.fix(d.depth, 0) + ' mm from its inside face. Colder parts are at risk if room air can reach them.';
    }
    function describe() {
      return 'Layers from outside to inside: ' + s.layers.map((l) => MAT[l.id].name + ' ' + l.mm + ' mm').join(', ') +
        '. Temperature goes from ' + t1(res.T[1]) + ' at the outer face to ' + t1(res.inner) + ' at the inner face. U-value ' + W.fmt(res.U, 3) + ' watts per square metre kelvin.';
    }

    function hatch(ctx, id, x, y, wd, ht, c) {
      ctx.save(); ctx.beginPath(); ctx.rect(x, y, wd, ht); ctx.clip();
      ctx.strokeStyle = c.ink3; ctx.fillStyle = c.ink3; ctx.lineWidth = 1; ctx.globalAlpha = 0.45;
      ctx.beginPath();
      if (id === 'brick' || id === 'wood') for (let d = x - ht; d < x + wd; d += id === 'brick' ? 9 : 5) { ctx.moveTo(d, y + ht); ctx.lineTo(d + ht, y); }
      else if (id === 'wool') for (let v = y + 6; v < y + ht; v += 12) { ctx.moveTo(x, v); for (let u = x, k = 0; u < x + wd + 6; u += 6, k++) ctx.lineTo(u, v + (k % 2 ? 5 : -5)); }
      else if (id === 'steel' || id === 'glass') for (let v = y + 4; v < y + ht; v += id === 'steel' ? 3 : 8) { ctx.moveTo(x, v); ctx.lineTo(x + wd, v); }
      ctx.stroke();
      if (id === 'block' || id === 'concrete' || id === 'foam') {
        const step = id === 'foam' ? 9 : 12, rad = id === 'foam' ? 2.2 : 1.4;
        for (let v = y + 5, row = 0; v < y + ht; v += step, row++) for (let u = x + 4 + (row % 2) * step / 2; u < x + wd; u += step) {
          ctx.beginPath(); ctx.arc(u, v, rad, 0, 2 * Math.PI);
          if (id === 'foam') ctx.stroke(); else ctx.fill();
        }
      }
      ctx.restore();
    }

    function draw(ctx, w, h, c) {
      ctx.clearRect(0, 0, w, h);
      if (!(w > 80) || !(h > 80)) return;
      const left = 36, right = 6, top = 34, bot = h - 22;
      const film = Math.min(28, w * 0.07);
      const inner = w - left - right - 2 * film;
      const total = s.layers.reduce((a, l) => a + l.mm, 0);
      const minW = Math.min(5, inner / s.layers.length);
      const widths = s.layers.map((l) => Math.max(minW, inner * l.mm / total));
      const scale = inner / widths.reduce((a, b) => a + b, 0);
      const xs = [left, left + film];
      widths.forEach((wd) => xs.push(xs[xs.length - 1] + wd * scale));
      xs.push(xs[xs.length - 1] + film);
      let lo = Math.min(s.ti, s.to), hi = Math.max(s.ti, s.to);
      if (s.dew) { lo = Math.min(lo, DEW); hi = Math.max(hi, DEW); }
      if (hi - lo < 4) { lo -= 2; hi += 2; }
      const pad = (hi - lo) * 0.08; lo -= pad; hi += pad;
      const Y = (T) => bot - (bot - top) * (T - lo) / (hi - lo);
      ctx.font = '12px ' + c.font; ctx.textBaseline = 'middle';
      // temperature axis
      ctx.strokeStyle = c.ink3; ctx.fillStyle = c.ink2; ctx.lineWidth = 1; ctx.textAlign = 'right';
      ctx.beginPath(); ctx.moveTo(left, top); ctx.lineTo(left, bot); ctx.stroke();
      W.ticks(lo, hi, 5).forEach((t) => { if (t < lo || t > hi) return; ctx.fillText(String(Math.round(t * 10) / 10), left - 5, Y(t)); ctx.beginPath(); ctx.moveTo(left - 3, Y(t)); ctx.lineTo(left, Y(t)); ctx.stroke(); });
      ctx.textAlign = 'left'; ctx.fillText('°C', 4, 12);
      // layers
      s.layers.forEach((l, i) => {
        const x = xs[i + 1], wd = xs[i + 2] - x;
        ctx.fillStyle = c.card; ctx.fillRect(x, top, wd, bot - top);
        hatch(ctx, l.id, x, top, wd, bot - top, c);
        ctx.strokeStyle = c.ink2; ctx.lineWidth = 1; ctx.strokeRect(x, top, wd, bot - top);
        ctx.fillStyle = c.ink; ctx.textAlign = 'center';
        const short = MAT[l.id].short || MAT[l.id].name;
        const full = (i + 1) + ' ' + short;
        const label = ctx.measureText(full).width <= wd - 2 ? full : ctx.measureText(String(i + 1)).width <= wd ? String(i + 1) : '';
        if (label) ctx.fillText(label, x + wd / 2, top - 9);
      });
      ctx.fillStyle = c.ink2; ctx.textAlign = 'left'; ctx.fillText('outside', left + 1, h - 9);
      ctx.textAlign = 'right'; ctx.fillText('inside', w - right, h - 9);
      // dew point line
      if (s.dew) {
        ctx.strokeStyle = c.ink; ctx.lineWidth = 1.2; ctx.setLineDash([5, 4]);
        ctx.beginPath(); ctx.moveTo(left, Y(DEW)); ctx.lineTo(w - right, Y(DEW)); ctx.stroke(); ctx.setLineDash([]);
        // at the outside end, where the temperature line is usually far below
        ctx.textAlign = 'left';
        const txt = '12 °C', tw = ctx.measureText(txt).width;
        ctx.fillStyle = c.card; ctx.fillRect(left + 2, Y(DEW) - 15, tw + 4, 13);
        ctx.fillStyle = c.ink; ctx.fillText(txt, left + 4, Y(DEW) - 8);
      }
      // temperature line: air, then each node, then air
      ctx.strokeStyle = c.sc; ctx.lineWidth = 3; ctx.lineJoin = 'round';
      ctx.beginPath(); ctx.moveTo(xs[0], Y(res.T[0]));
      for (let i = 1; i < res.T.length; i++) ctx.lineTo(xs[i], Y(res.T[i]));
      ctx.stroke();
      ctx.fillStyle = c.ink;
      for (let i = 1; i < res.T.length - 1; i++) { ctx.beginPath(); ctx.arc(xs[i], Y(res.T[i]), 3, 0, 2 * Math.PI); ctx.fill(); }
    }

    function update() {
      res = compute(s.layers, s.ti, s.to);
      out.set('r', W.fix(res.R, 3));
      out.set('u', W.fmt(res.U, 3));
      const kw = Math.abs(res.lossW) / 1000;
      out.set('q', (kw === 0 ? '0' : W.fmt(kw, 3)) + ' kW' + (res.lossW > 0 ? ' lost' : res.lossW < 0 ? ' gained' : ''));
      out.set('ts', t1(res.inner));
      dewMsg.textContent = dewText();
      cv.redraw();
    }
    rows(); update();
  });
})();
