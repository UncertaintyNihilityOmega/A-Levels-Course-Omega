// eng-counter: counters, shift registers and sequence generators.
// data-type="ripple|sync|shift|ring|custom" data-n (2-4) data-mod (2 to 2^n) data-table="8 next states, 0-7" (custom)
(function () {
  'use strict';
  const TYPES = ['ripple', 'sync', 'shift', 'ring', 'custom'];
  const TABLE = [1, 3, 1, 6, 1, 1, 4, 1];
  const bin = (v, n) => v.toString(2).padStart(n, '0');

  // one clock pulse from state c. path: the values the outputs pass through (the last is the settled one)
  function tick(type, n, mod, c, inBit, table) {
    const size = Math.pow(2, n);
    if (type === 'ripple') {
      const path = [];
      let v = c;
      for (let i = 0; i < n; i++) {
        v ^= 1 << i; path.push(v);
        if (v & (1 << i)) break;        // a stage that goes 0 to 1 does not clock the next one
      }
      let cleared = false;
      if (mod < size && v === mod) { path.push(0); v = 0; cleared = true; }
      return { next: v, path, cleared };
    }
    if (type === 'sync') { const v = c + 1 >= mod ? 0 : c + 1; return { next: v, path: [v], cleared: false }; }
    if (type === 'shift') { const v = ((c << 1) | (inBit ? 1 : 0)) & (size - 1); return { next: v, path: [v], cleared: false }; }
    if (type === 'ring') { const v = c === 0 ? 0 : ((c << 1) | (c >> (n - 1))) & (size - 1); return { next: v, path: [v], cleared: false }; }
    const v = table[c]; return { next: v, path: [v], cleared: false };
  }

  // the closed loops of a next-state table, each starting at its smallest state
  function loops(table) {
    const found = [];
    for (let s = 0; s < table.length; s++) {
      const seen = [];
      let v = s;
      while (!seen.includes(v)) { seen.push(v); v = table[v]; }
      let loop = seen.slice(seen.indexOf(v));
      const k = loop.indexOf(Math.min.apply(null, loop));
      loop = loop.slice(k).concat(loop.slice(0, k));
      if (!found.some((l) => l[0] === loop[0])) found.push(loop);
    }
    return found;
  }
  function parseTable(raw) {
    const t = String(raw).split(',').map((x) => (x.trim() === '' ? NaN : Number(x)));
    return t.length === 8 && t.every((x) => Number.isInteger(x) && x >= 0 && x <= 7) ? t : null;
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { tick, loops, parseTable, TABLE }; return; }

  W.register('eng-counter', function (el, opts) {
    const { body } = W.frame(el, 'Counters and sequences', 'Flip-flops, one clock pulse at a time');
    const bad = [];
    let type = opts.type === undefined ? 'ripple' : String(opts.type).trim().toLowerCase();
    if (!TYPES.includes(type)) { bad.push('data-type must be ripple, sync, shift, ring or custom'); type = 'ripple'; }
    const int = (raw, def, lo, hi, name) => {
      if (raw === undefined) return def;
      const x = Number(raw);
      if (String(raw).trim() === '' || !Number.isInteger(x)) { bad.push(name + ' is not a whole number'); return def; }
      if (x < lo || x > hi) bad.push(name + ' is limited to ' + lo + ' to ' + hi);
      return Math.min(hi, Math.max(lo, x));
    };
    const n0 = int(opts.n, 4, 2, 4, 'data-n');
    const s = { type, n: n0, mod: int(opts.mod, Math.pow(2, n0), 2, Math.pow(2, n0), 'data-mod'), table: TABLE.slice(), inBit: 1 };
    if (opts.table !== undefined) { const t = parseTable(opts.table); if (t) s.table = t; else bad.push('data-table needs 8 numbers from 0 to 7'); }
    const bits = () => (s.type === 'custom' ? 3 : s.n);
    const first = () => (s.type === 'ring' ? 1 : 0);
    let state = first(), pulses = 0, last = null, hist = [state];

    const names = [['ripple', 'Ripple'], ['sync', 'Sync'], ['shift', 'Shift'], ['ring', 'Ring'], ['custom', 'Custom']];
    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Kind of circuit' });
    const btns = names.map(([k, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(s.type === k), onclick: () => { s.type = k; btns.forEach((b, i) => b.setAttribute('aria-pressed', String(names[i][0] === k))); reset(); } }));
    tabs.append(...btns);

    const field = (label, select) => W.h('label', { class: 'w-ctl' }, W.h('span', { class: 'w-lab', text: label }), select);
    const option = (v, text) => W.h('option', { value: String(v), text });
    const nSel = W.h('select', { onchange: () => { s.n = Number(nSel.value); s.mod = Math.pow(2, s.n); fillMod(); reset(); } }, option(2, '2'), option(3, '3'), option(4, '4'));
    const modSel = W.h('select', { onchange: () => { s.mod = Number(modSel.value); reset(); } });
    function fillMod() {
      modSel.textContent = '';
      for (let v = 2; v <= Math.pow(2, s.n); v++) modSel.append(option(v, String(v)));
      modSel.value = String(s.mod);
    }
    nSel.value = String(s.n); fillMod();
    const nBox = field('Flip-flops', nSel), modBox = field('Modulus (number of states)', modSel);
    const inBtn = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', onclick: () => { s.inBit = 1 - s.inBit; update(); } });

    body.append(W.h('div', { class: 'w-row' }, tabs), W.h('div', { class: 'w-row' }, nBox, modBox, inBtn));
    if (bad.length) body.append(W.h('p', { class: 'w-err', text: 'Adjusted: ' + bad.join('; ') + '.' }));

    const lamps = W.h('div', { class: 'w-row', style: { justifyContent: 'center', gap: '10px' }, 'aria-hidden': 'true' });
    body.append(lamps);

    const still = W.reducedMotion();
    let running = false, wait = 0;
    const clockBtn = W.h('button', { class: 'btn btn-sm', type: 'button', text: 'Clock', onclick: () => { stop(); clock(); } });
    const runBtn = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', text: 'Run', onclick: () => {
      if (still) { clock(); return; }
      if (running) stop(); else { running = true; wait = 0; runBtn.textContent = 'Pause'; anim.start(); }
    } });
    const resetBtn = W.h('button', { class: 'btn btn-sm btn-sec', type: 'button', text: 'Reset', onclick: () => { reset(); W.say(el, 'Reset to ' + bin(state, bits())); } });
    body.append(W.h('div', { class: 'w-row' }, clockBtn, runBtn, resetBtn));
    const anim = W.animate((dt) => {
      if (!running) return false;
      wait += Math.min(dt > 1 ? dt / 1000 : dt, 0.1);
      if (wait >= 0.7) { wait = 0; clock(); }
      return true;
    }, { still: () => {} });
    function stop() { if (!running) return; running = false; runBtn.textContent = 'Run'; anim.stop(); }

    const out = W.readout([['bin', 'Outputs in binary'], ['dec', 'Decimal'], ['hex', 'Hexadecimal'], ['n', 'Clock pulses']]);
    body.append(out.el);

    const names_ = () => Array.from({ length: bits() }, (_, i) => 'Q' + i);
    const timing = W.canvas(body, {
      height: 190, label: 'Timing diagram',
      describe: () => 'The last states, one per clock pulse: ' + hist.slice(-13).map((v) => bin(v, bits())).join(', ') + '.',
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 140 || h < 100) return;
        const n = bits(), rows = n + 1, rh = h / rows, x0 = 40, shown = hist.slice(-13), step = (w - x0 - 6) / Math.max(12, shown.length - 1 + 1e-9);
        ctx.font = '12px ' + col.font; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
        const wave = (row, levels, colour) => {
          const top = row * rh + 7, low = (row + 1) * rh - 5;
          ctx.strokeStyle = colour; ctx.lineWidth = 1.8; ctx.beginPath();
          levels.forEach(([x, v], i) => { const y = v ? top : low; if (i) { ctx.lineTo(x, levels[i - 1][1] ? top : low); ctx.lineTo(x, y); } else ctx.moveTo(x, y); });
          ctx.stroke();
        };
        const names2 = names_();
        ctx.fillStyle = col.ink; ctx.fillText('clock', 2, rh / 2);
        const clk = [[x0, 0]];
        for (let i = 1; i < shown.length; i++) { const x = x0 + (i - 0.5) * step; clk.push([x, 1], [x + step / 2, 0]); }
        clk.push([x0 + (shown.length - 0.5) * step, 0]);
        wave(0, clk.map(([x, v]) => [Math.min(x, w - 2), v]), col.ink2);
        for (let q = 0; q < n; q++) {
          ctx.fillStyle = col.ink; ctx.fillText(names2[q], 2, (q + 1) * rh + rh / 2);
          const lv = [[x0, (shown[0] >> q) & 1]];
          for (let i = 1; i < shown.length; i++) lv.push([x0 + (i - 0.5) * step, (shown[i] >> q) & 1]);
          lv.push([x0 + (shown.length - 0.5) * step, (shown[shown.length - 1] >> q) & 1]);
          wave(q + 1, lv.map(([x, v]) => [Math.min(x, w - 2), v]), col.sc);
        }
      }
    });
    body.append(W.h('p', { class: 'w-note', text: 'Rising clock edges change the outputs. Each row is one output, high or low, against time.' }));

    // ripple: the last pulse, stretched out
    const zoomBox = W.h('div');
    const zoomNote = W.h('p', { class: 'w-note' });
    const zoom = W.canvas(zoomBox, {
      height: 170, label: 'Enlarged view of the last clock pulse in a ripple counter',
      describe: () => (last ? 'The outputs passed through ' + [last.from].concat(last.path).join(', ') + '.' : 'No clock pulse yet.'),
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 140 || h < 100) return;
        if (!last) { ctx.font = '13px ' + col.font; ctx.fillStyle = col.ink2; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('Press Clock to see the outputs ripple', w / 2, h / 2); return; }
        const n = bits(), vals = [last.from].concat(last.path), x0 = 40, rh = (h - 22) / n, cw = (w - x0 - 6) / vals.length;
        ctx.font = '12px ' + col.font; ctx.textBaseline = 'middle';
        for (let q = 0; q < n; q++) {
          ctx.textAlign = 'left'; ctx.fillStyle = col.ink; ctx.fillText('Q' + q, 2, q * rh + rh / 2);
          const top = q * rh + 6, low = (q + 1) * rh - 4;
          ctx.strokeStyle = col.sc; ctx.lineWidth = 1.8; ctx.beginPath();
          vals.forEach((v, i) => { const y = (v >> q) & 1 ? top : low; if (i) ctx.lineTo(x0 + i * cw, y); else ctx.moveTo(x0, y); ctx.lineTo(x0 + (i + 1) * cw, y); });
          ctx.stroke();
        }
        ctx.textAlign = 'center';
        vals.forEach((v, i) => {
          ctx.strokeStyle = col.rule; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x0 + i * cw, 0); ctx.lineTo(x0 + i * cw, h - 4); ctx.stroke();
          ctx.fillStyle = i > 0 && i < vals.length - 1 ? col.red : col.ink;
          ctx.fillText(String(v), x0 + (i + 0.5) * cw, h - 10);
        });
      }
    });
    zoomBox.append(zoomNote);
    const extra = W.h('div');
    body.append(extra);

    // custom: the next-state table and the state diagram
    const custom = W.h('div');
    const grid = W.h('div', { role: 'group', 'aria-label': 'Next-state table', style: { display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(130px, 1fr))', gap: '8px' } });
    const sels = s.table.map((v, i) => {
      const sel = W.h('select', { 'aria-label': 'Next state after ' + bin(i, 3), onchange: () => { s.table[i] = Number(sel.value); hist = [state]; pulses = 0; last = null; update(); } });
      for (let k = 0; k < 8; k++) sel.append(option(k, bin(k, 3)));
      sel.value = String(v);
      grid.append(W.h('label', { class: 'w-ctl', style: { display: 'flex', alignItems: 'center', gap: '6px' } }, W.h('span', { class: 'w-lab', style: { whiteSpace: 'nowrap' }, text: bin(i, 3) + ' →' }), sel));
      return sel;
    });
    const startSel = W.h('select', { onchange: () => { state = Number(startSel.value); hist = [state]; pulses = 0; last = null; update(); } });
    for (let k = 0; k < 8; k++) startSel.append(option(k, bin(k, 3)));
    const loopNote = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    custom.append(W.h('p', { class: 'w-note', text: 'Next-state table: present state, then the state after one clock.' }), grid, W.h('div', { class: 'w-row' }, field('Set the present state', startSel)));
    const diagram = W.canvas(custom, {
      height: 300, label: 'State diagram',
      describe: () => 'State diagram. Present state ' + bin(state, 3) + '. ' + loopText(),
      draw(ctx, w, h, col) {
        ctx.clearRect(0, 0, w, h);
        if (w < 160 || h < 160) return;
        const cx = w / 2, cy = h / 2, R = Math.min(w, h) / 2 - 30, r = 19;
        const pos = Array.from({ length: 8 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 4; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; });
        const inLoop = new Set();
        loops(s.table)[0].forEach((v) => inLoop.add(v));
        const head = (x, y, ux, uy) => { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - 9 * ux + 4.5 * uy, y - 9 * uy - 4.5 * ux); ctx.lineTo(x - 9 * ux - 4.5 * uy, y - 9 * uy + 4.5 * ux); ctx.closePath(); ctx.fill(); };
        s.table.forEach((to, from) => {
          const [x0, y0] = pos[from], [x1, y1] = pos[to], now = from === state;
          ctx.strokeStyle = ctx.fillStyle = now ? col.red : col.ink2; ctx.lineWidth = now ? 2.4 : 1.3;
          if (from === to) {
            const ox = (x0 - cx) / R, oy = (y0 - cy) / R;
            ctx.beginPath(); ctx.arc(x0 + ox * (r + 6), y0 + oy * (r + 6), 10, 0, 2 * Math.PI); ctx.stroke();
            return;
          }
          const L = Math.hypot(x1 - x0, y1 - y0), ux = (x1 - x0) / L, uy = (y1 - y0) / L;
          // two-way pairs are shifted apart so both arrows can be seen
          const off = s.table[to] === from ? 6 : 0, sx = -uy * off, sy = ux * off;
          ctx.beginPath(); ctx.moveTo(x0 + ux * r + sx, y0 + uy * r + sy); ctx.lineTo(x1 - ux * r + sx, y1 - uy * r + sy); ctx.stroke();
          head(x1 - ux * r + sx, y1 - uy * r + sy, ux, uy);
        });
        ctx.font = '12px ' + col.font; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        pos.forEach(([x, y], i) => {
          ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * Math.PI); ctx.fillStyle = col.card; ctx.fill();
          ctx.strokeStyle = i === state ? col.red : col.ink; ctx.lineWidth = i === state ? 3.5 : 1.3; ctx.stroke();
          ctx.fillStyle = col.ink; ctx.fillText(bin(i, 3), x, y);
        });
      }
    });
    custom.append(W.h('p', { class: 'w-note', text: 'The thick ring is the present state; the thick arrow shows where the next clock pulse takes it.' }), loopNote);

    function loopText() {
      const l = loops(s.table).map((x) => x.map((v) => bin(v, 3)).join(' → ') + (x.length === 1 ? ' (stuck)' : ''));
      return l.length === 1 ? 'Every state leads into one loop: ' + l[0] + '.'
        : 'Warning: there are ' + l.length + ' separate loops, so the circuit can be trapped outside the one you want: ' + l.join('; ') + '.';
    }

    function clock() {
      const from = state, r = tick(s.type, bits(), s.mod, state, s.inBit, s.table);
      state = r.next; pulses += 1; last = { from, path: r.path, cleared: r.cleared };
      hist.push(state); if (hist.length > 40) hist.shift();
      update();
    }
    function reset() {
      stop();
      state = first(); pulses = 0; last = null; hist = [state];
      update();
    }
    function update() {
      const n = bits(), t = s.type;
      nBox.style.display = t === 'custom' ? 'none' : '';
      modBox.style.display = t === 'ripple' || t === 'sync' ? '' : 'none';
      inBtn.style.display = t === 'shift' ? '' : 'none';
      inBtn.textContent = 'Serial input bit: ' + s.inBit + ' (change)';
      const want = t === 'ripple' ? zoomBox : t === 'custom' ? custom : null;
      if (extra.firstChild !== want) { extra.textContent = ''; if (want) extra.append(want); }
      startSel.value = String(state);
      lamps.textContent = '';
      for (let i = n - 1; i >= 0; i--) {
        const on = (state >> i) & 1;
        lamps.append(W.h('div', { style: { textAlign: 'center', border: '1px solid var(--rule)', borderRadius: '8px', padding: '6px 10px', minWidth: '52px' } },
          W.h('div', { style: { width: '22px', height: '22px', margin: '0 auto 4px', borderRadius: '50%', border: '2px solid var(--ink)', background: on ? 'var(--sc)' : 'transparent' } }),
          W.h('div', { class: 'w-lab', text: 'Q' + i + ' = ' + on })));
      }
      out.set('bin', bin(state, n));
      out.set('dec', String(state));
      out.set('hex', state.toString(16).toUpperCase());
      out.set('n', String(pulses));
      if (t === 'ripple') {
        if (!last) zoomNote.textContent = 'Press Clock: this view will show the outputs changing one after another.';
        else {
          const seq = [last.from].concat(last.path).join(' → ');
          zoomNote.textContent = 'Last pulse, enlarged: ' + seq + '. ' + (last.path.length > 1 ? 'The numbers in between are false states, each lasting one gate delay.' : 'Only one stage changed, so there was no false state.') + (last.cleared ? ' The counter reached ' + s.mod + ' for a moment and was cleared.' : '');
        }
      }
      loopNote.textContent = t === 'custom' ? loopText() : '';
      timing.redraw(); if (t === 'ripple') zoom.redraw(); if (t === 'custom') diagram.redraw();
    }
    update();
  });
})();
