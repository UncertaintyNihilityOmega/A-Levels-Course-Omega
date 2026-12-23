/* eng-fatigue: an S-N curve with three load blocks and Miner's rule. Owner: package P4, chapter eng.failure.
   data-a (stress amplitude in MPa at 1000 cycles), data-b (slope), data-limit (fatigue limit in MPa; 0 = none).
   N = 1000 (stress / a) ^ (-1/b), infinite at or below the limit. Test: node data/eng-fatigue.test.js */
(function () {
  'use strict';
  const life = (stress, a, b, limit) => (limit > 0 && stress <= limit ? Infinity : 1000 * Math.pow(stress / a, -1 / b));
  const miner = (blocks, a, b, limit) => blocks.reduce((t, k) => t + k.n / life(k.s, a, b, limit), 0);
  const num = (v, d, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : d; };
  const params = (o) => {
    const a = num(o.a, 360, 10, 2000), b = num(o.b, 0.085, 0.03, 0.4);
    const limit = o.limit === undefined ? Math.round(a * 5 / 9) : num(o.limit, 0, 0, a * 0.95);
    return { a, b, limit };
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { life, miner, params }; return; }

  W.register('eng-fatigue', function (el, opts) {
    const { body } = W.frame(el, 'Fatigue life and Miner\'s rule', 'Three blocks of load on one part');
    const p = params(opts);
    const round5 = (v) => Math.max(5, Math.round(v / 5) * 5);
    const blocks = [[300, 2000], [260, 10000], [230, 40000]].map(([s, n]) => ({ s: round5(s * p.a / 360), n }));
    const lo = round5((p.limit > 0 ? p.limit : p.a / 3) * 0.7), hi = round5(p.a);
    const big = (v) => (v === Infinity ? 'unlimited' : v >= 1e7 ? W.fmt(v, 2) : Math.round(Number(v.toPrecision(3))).toLocaleString('en-GB'));
    const sup = (k) => '10' + String(k).split('').map((d) => '⁰¹²³⁴⁵⁶⁷⁸⁹'[Number(d)]).join('');

    const plot = W.canvas(body, { height: 240, label: 'S–N curve', describe: () => '', draw: (ctx, w, h, c) => {
      if (w <= 0 || h <= 0) return;
      const ax = W.axes(ctx, w, h, { x0: 3, x1: 8, y0: 0, y1: p.a * 1.12 }, c, { xlabel: 'cycles to failure N (log)', ylabel: 'stress amplitude / MPa', fx: (v) => (Math.abs(v - Math.round(v)) < 1e-6 ? sup(Math.round(v)) : ''), nx: 5, ny: 4 });
      ctx.strokeStyle = c.sc; ctx.lineWidth = 2.5; ctx.beginPath();
      for (let i = 0; i <= 200; i++) {
        const x = 3 + 5 * i / 200;
        const y = Math.max(p.limit, p.a * Math.pow(Math.pow(10, x) / 1000, -p.b));
        if (i) ctx.lineTo(ax.X(x), ax.Y(y)); else ctx.moveTo(ax.X(x), ax.Y(y));
      }
      ctx.stroke();
      if (p.limit > 0) {
        ctx.strokeStyle = c.ink2; ctx.lineWidth = 1; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(ax.X(3), ax.Y(p.limit)); ctx.lineTo(ax.X(8), ax.Y(p.limit)); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = c.ink2; ctx.font = '12px ' + c.font; ctx.textAlign = 'left'; ctx.fillText('fatigue limit', ax.X(3.1), ax.Y(p.limit) + 14);
      }
      blocks.forEach((k, i) => {
        const N = life(k.s, p.a, p.b, p.limit), x = ax.X(Math.min(8, Math.max(3, Math.log10(N)))), y = ax.Y(k.s);
        ctx.strokeStyle = c.red; ctx.lineWidth = 1; ctx.setLineDash([2, 3]); ctx.beginPath(); ctx.moveTo(ax.X(3), y); ctx.lineTo(x, y); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = c.red; ctx.beginPath(); ctx.arc(x, y, 4, 0, 2 * Math.PI); ctx.fill();
        ctx.fillStyle = c.ink; ctx.font = 'bold 12px ' + c.font; ctx.textAlign = 'center';
        ctx.fillText(String(i + 1) + (N === Infinity ? ' →' : ''), Math.min(w - 12, x + 10 + i * 2), y - 6);
      });
    } });

    const rows = [];
    blocks.forEach((k, i) => {
      const sa = W.sliderNum({ label: 'Block ' + (i + 1) + ': stress amplitude / MPa', min: lo, max: hi, step: 5, value: k.s, oninput: (v) => { if (isFinite(v)) { k.s = Math.min(hi, Math.max(lo, v)); update(); } } });
      const cy = W.sliderNum({ label: 'Block ' + (i + 1) + ': cycles used', min: 0, max: 200000, step: 500, value: k.n, oninput: (v) => { if (isFinite(v)) { k.n = Math.max(0, v); update(); } } });
      body.append(W.h('div', { class: 'w-row' }, sa.el, cy.el));
    });
    const out = W.readout([['b1', 'Block 1'], ['b2', 'Block 2'], ['b3', 'Block 3'], ['sum', 'Miner sum']]);
    const fill = W.h('div', { style: { height: '100%', width: '0%', background: 'var(--sc)' } });
    const bar = W.h('div', { 'aria-hidden': 'true', style: { height: '14px', border: '1px solid var(--rule)', borderRadius: '7px', overflow: 'hidden', margin: '8px 0 2px' } }, fill);
    const words = W.h('p', { 'aria-live': 'polite', style: { margin: '2px 0', fontWeight: '600' } });
    body.append(out.el, bar, words, W.h('p', { class: 'w-note', text: 'Real S–N data scatter by a factor of several. Try: raise the block 1 amplitude a little and watch its life; then drop a block below the fatigue limit.' }));

    function update() {
      blocks.forEach((k, i) => {
        const N = life(k.s, p.a, p.b, p.limit);
        rows[i] = N === Infinity ? 0 : k.n / N;
        out.set('b' + (i + 1), 'N = ' + big(N) + ', used ' + W.fmt(rows[i], 3));
      });
      const sum = miner(blocks, p.a, p.b, p.limit);
      out.set('sum', W.fmt(sum, 3));
      fill.style.width = Math.min(100, sum * 100) + '%';
      fill.style.background = sum >= 1 ? 'var(--red)' : 'var(--sc)';
      words.textContent = sum >= 1 ? 'Life used up: failure expected (sum is 1 or more).' : 'Life used ' + Math.round(sum * 100) + '%.';
      plot.describe = () => 'S–N curve with three load blocks. ' + blocks.map((k, i) => 'Block ' + (i + 1) + ' at ' + k.s + ' megapascals, life ' + big(life(k.s, p.a, p.b, p.limit)) + ' cycles').join('. ') + '. Miner sum ' + W.fmt(sum, 3) + '.';
      plot.redraw();
    }
    update();
  });
})();
