/* eng-ashby: a materials selection chart with a movable selection line. Owner: package P4, chapter eng.selection.
   data-x="density", data-y="E|strength", data-index="tie|beam|panel".
   Bubbles: ranges from FACTS.md (Cambridge Materials Data Book 2003; grey cast iron from the same file's data sheet note).
   Strength: yield for metals, polymers and wood; tensile strength for composites, ceramics, glass and concrete. */
(function () {
  'use strict';
  // name, class, density kg/m3, E GPa, strength MPa
  const M = [
    ['low-carbon steel', 'metals', [7800, 7900], [200, 215], [250, 395]],
    ['low-alloy steel', 'metals', [7800, 7900], [201, 217], [400, 1100]],
    ['stainless steel', 'metals', [7600, 8100], [189, 210], [170, 1000]],
    ['grey cast iron', 'metals', [7150, 7250], [103, 118], [250, 350]],
    ['aluminium alloys', 'metals', [2500, 2900], [68, 82], [30, 500]],
    ['copper alloys', 'metals', [8930, 8940], [112, 148], [30, 500]],
    ['titanium alloys', 'metals', [4400, 4800], [90, 120], [250, 1245]],
    ['CFRP', 'composites', [1500, 1600], [69, 150], [550, 1050]],
    ['GFRP', 'composites', [1750, 1970], [15, 28], [138, 241]],
    ['wood (along grain)', 'natural', [600, 800], [6, 20], [30, 70]],
    ['concrete', 'ceramics', [2200, 2600], [25, 38], [2, 6]],
    ['soda-lime glass', 'ceramics', [2440, 2490], [68, 72], [31, 35]],
    ['alumina', 'ceramics', [3500, 3980], [215, 413], [350, 665]],
    ['ABS', 'polymers', [1010, 1210], [1.1, 2.9], [18.5, 51]],
    ['nylon', 'polymers', [1120, 1140], [2.62, 3.2], [50, 94.8]],
    ['polycarbonate', 'polymers', [1140, 1210], [2, 2.44], [59, 70]],
    ['polyethylene', 'polymers', [939, 960], [0.621, 0.896], [17.9, 29]],
    ['polypropylene', 'polymers', [890, 910], [0.896, 1.55], [20.7, 37.2]]
  ];
  const CLASSES = [['all', 'All'], ['metals', 'Metals'], ['polymers', 'Polymers'], ['ceramics', 'Ceramics'], ['composites', 'Composites'], ['natural', 'Wood']];
  const EXP = { tie: 1, beam: 2, panel: 3 };
  const gm = (r) => Math.sqrt(r[0] * r[1]);
  // index at the middle of a bubble. y is E (GPa) or strength (MPa); density in Mg/m3
  const power = (prop, idx) => (prop === 'E' ? 1 / EXP[idx] : { tie: 1, beam: 2 / 3, panel: 1 / 2 }[idx]);
  const index = (mat, prop, idx) => Math.pow(gm(mat[prop === 'E' ? 3 : 4]), power(prop, idx)) / (gm(mat[2]) / 1000);
  const above = (prop, idx, C) => M.filter((m) => index(m, prop, idx) >= C).sort((a, b) => index(b, prop, idx) - index(a, prop, idx));
  if (typeof module !== 'undefined' && module.exports) { module.exports = { M, index, above }; return; }

  W.register('eng-ashby', function (el, opts) {
    const { body } = W.frame(el, 'Selection chart', 'Move the line; see which materials stay above it');
    const prop = String(opts.y || '').toLowerCase() === 'strength' ? 'strength' : 'E';
    const idxWant = String(opts.index || '').toLowerCase();
    const s = { prop, idx: Object.prototype.hasOwnProperty.call(EXP, idxWant) ? idxWant : 'tie', cls: 'all', pos: 45 };

    const group = (label, items, get, set) => {
      const box = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': label });
      const btns = items.map(([k, text]) => W.h('button', { class: 'w-tab', type: 'button', text, 'aria-pressed': String(get() === k), onclick: () => {
        set(k); btns.forEach((b, i) => b.setAttribute('aria-pressed', String(items[i][0] === k))); update();
      } }));
      box.append(...btns);
      return box;
    };
    body.append(
      W.h('div', { class: 'w-row' }, group('Vertical axis', [['E', 'Stiffness E'], ['strength', 'Strength']], () => s.prop, (k) => { s.prop = k; }),
        group('Index', [['tie', 'Tie'], ['beam', 'Beam'], ['panel', 'Panel']], () => s.idx, (k) => { s.idx = k; })),
      W.h('div', { class: 'w-row' }, group('Label class', CLASSES, () => s.cls, (k) => { s.cls = k; })));

    const range = () => {
      const v = M.map((m) => index(m, s.prop, s.idx));
      return [Math.min(...v) * 0.9, Math.max(...v) * 1.1];
    };
    const C = () => { const [lo, hi] = range(); return Math.exp(Math.log(lo) + (Math.log(hi) - Math.log(lo)) * s.pos / 100); };
    const formula = () => {
      const q = s.prop === 'E' ? 'E' : 'σ';
      const head = s.prop === 'E' ? { tie: q, beam: q + '^½', panel: q + '^⅓' } : { tie: q, beam: q + '^⅔', panel: q + '^½' };
      return head[s.idx] + '/ρ';
    };
    const slope = () => ({ E: { tie: '1', beam: '2', panel: '3' }, strength: { tie: '1', beam: '1.5', panel: '2' } })[s.prop][s.idx];

    const plot = W.canvas(body, { height: 340, label: 'Materials selection chart, log axes', describe: () => '', draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      const pal = W.palette(el).series;
      const colour = { metals: pal[0], polymers: pal[1], ceramics: pal[2], composites: pal[3], natural: pal[4] };
      const narrow = w < 480;
      const L = 46, R = 10, T = 24, B = 38;
      const xr = [Math.log10(300), Math.log10(20000)], yr = s.prop === 'E' ? [Math.log10(0.3), 3] : [0, Math.log10(3000)];
      const X = (rho) => L + (w - L - R) * (Math.log10(rho) - xr[0]) / (xr[1] - xr[0]);
      const Y = (v) => h - B - (h - B - T) * (Math.log10(v) - yr[0]) / (yr[1] - yr[0]);
      ctx.font = '11px ' + c.font; ctx.lineWidth = 1;
      const fmt = (v) => (v >= 1000 ? (v / 1000) + 'k' : String(v));
      ctx.strokeStyle = c.rule; ctx.fillStyle = c.ink2; ctx.textAlign = 'center';
      [300, 1000, 3000, 10000].forEach((v) => { ctx.beginPath(); ctx.moveTo(X(v), T); ctx.lineTo(X(v), h - B); ctx.stroke(); ctx.fillText(fmt(v), X(v), h - B + 14); });
      ctx.textAlign = 'right';
      [1, 10, 100, 1000].forEach((v) => { ctx.beginPath(); ctx.moveTo(L, Y(v)); ctx.lineTo(w - R, Y(v)); ctx.stroke(); ctx.fillText(fmt(v), L - 5, Y(v) + 4); });
      ctx.strokeStyle = c.ink2; ctx.strokeRect(L, T, w - L - R, h - B - T);
      ctx.textAlign = 'left'; ctx.fillStyle = c.ink; ctx.fillText(s.prop === 'E' ? 'Young modulus E / GPa (log)' : 'strength / MPa (log)', 6, 14);
      ctx.textAlign = 'center'; ctx.fillText('density / kg m⁻³ (log)', L + (w - L - R) / 2, h - 6);

      const cv = C(), key = s.prop === 'E' ? 3 : 4;
      const boxes = M.map((m) => {
        const cx = (X(m[2][0]) + X(m[2][1])) / 2, cy = (Y(m[key][0]) + Y(m[key][1])) / 2;
        const rx = Math.max(4, (X(m[2][1]) - X(m[2][0])) / 2), ry = Math.max(4, (Y(m[key][0]) - Y(m[key][1])) / 2);
        return { m, cx, cy, rx, ry, on: index(m, s.prop, s.idx) >= cv };
      });
      ctx.save(); ctx.beginPath(); ctx.rect(L, T, w - L - R, h - B - T); ctx.clip();
      boxes.forEach((b) => {
        const dim = s.cls !== 'all' && b.m[1] !== s.cls;
        ctx.globalAlpha = dim ? 0.12 : b.on ? 0.55 : 0.2;
        ctx.fillStyle = colour[b.m[1]]; ctx.beginPath(); ctx.ellipse(b.cx, b.cy, b.rx, b.ry, 0, 0, 2 * Math.PI); ctx.fill();
        ctx.globalAlpha = dim ? 0.3 : 1; ctx.strokeStyle = colour[b.m[1]]; ctx.lineWidth = b.on ? 1.8 : 1; ctx.stroke(); ctx.globalAlpha = 1;
      });
      // selection line: y = (C * density in Mg/m3) ^ (1 / power)
      ctx.strokeStyle = c.red; ctx.lineWidth = 2; ctx.setLineDash([7, 4]); ctx.beginPath();
      const n = 1 / power(s.prop, s.idx);
      [300, 20000].forEach((rho, i) => { const y = Y(Math.pow(cv * rho / 1000, n)); if (i) ctx.lineTo(X(rho), y); else ctx.moveTo(X(rho), y); });
      ctx.stroke(); ctx.setLineDash([]); ctx.restore();

      // labels: the chosen class first, then materials above the line; skip any that would collide
      const taken = boxes.map((b) => [b.cx - b.rx, b.cy - b.ry, b.cx + b.rx, b.cy + b.ry]); // no label sits on a bubble
      const free = (bx) => bx[0] >= L + 1 && bx[2] <= w - 2 && bx[1] >= T && bx[3] <= h - B && !taken.some((t) => bx[0] < t[2] && t[0] < bx[2] && bx[1] < t[3] && t[1] < bx[3]);
      ctx.font = '11px ' + c.font; ctx.textAlign = 'left';
      boxes.filter((b) => (s.cls === 'all' ? (!narrow || b.on) : b.m[1] === s.cls)).sort((a, b) => (b.on ? 1 : 0) - (a.on ? 1 : 0)).forEach((b) => {
        const name = narrow ? b.m[0].replace(' (along grain)', '').replace(' alloys', '') : b.m[0];
        const tw = ctx.measureText(name).width;
        const spots = [[b.cx + b.rx + 3, b.cy + 4], [b.cx - b.rx - 3 - tw, b.cy + 4], [b.cx - tw / 2, b.cy - b.ry - 4], [b.cx - tw / 2, b.cy + b.ry + 12]];
        for (const [x, y] of spots) {
          const bx = [x - 1, y - 10, x + tw + 1, y + 3];
          if (free(bx)) { taken.push(bx); ctx.fillStyle = c.sheet; ctx.globalAlpha = 0.8; ctx.fillRect(bx[0], bx[1], tw + 2, 13); ctx.globalAlpha = 1; ctx.fillStyle = c.ink; ctx.fillText(name, x, y); break; }
        }
      });
    } });

    const line = W.slider({ label: 'Move the selection line', min: 0, max: 100, step: 1, value: s.pos, fmt: () => '', oninput: (v) => { s.pos = v; update(); } });
    const info = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    const list = W.h('p', { 'aria-live': 'polite', style: { margin: '4px 0' } });
    body.append(W.h('div', { class: 'w-row' }, line.el), info, list,
      W.h('p', { class: 'w-note', text: 'Ellipses show typical ranges; the ranking uses the middle of each. Try: Tie, then Beam, and push the line up until only a few materials are left.' }));

    function update() {
      const cv = C(), win = above(s.prop, s.idx, cv).filter((m) => s.cls === 'all' || m[1] === s.cls);
      info.textContent = 'Line: ' + formula() + ' = ' + W.fmt(cv, 3) + ' (slope ' + slope() + ' on this chart; E in GPa, σ in MPa, ρ in Mg per cubic metre)';
      list.textContent = win.length + (s.cls === 'all' ? '' : ' of the chosen class') + ' above the line, best first: ' + (win.length ? win.map((m) => m[0]).join(', ') : 'none') + '.';
      line.input.setAttribute('aria-valuetext', formula() + ' equals ' + W.fmt(cv, 3));
      plot.describe = () => 'Log chart of ' + (s.prop === 'E' ? 'Young modulus' : 'strength') + ' against density with a selection line for ' + formula() + ' = ' + W.fmt(cv, 3) + '. ' + list.textContent;
      plot.redraw();
    }
    update();
  });
})();
