/* breakeven: break-even chart and calculator.
   <div class="widget" data-w="breakeven" data-fc="4800" data-price="20" data-vc="8" data-output="600" data-capacity="800" data-item="candles"></div>
   data-fc fixed costs · data-price price per unit · data-vc variable cost per unit · data-output planned output
   data-capacity most units that can be made (optional; 0 = no limit) · data-item what is sold (default "units") · data-currency (default $)
   Test: node data/breakeven.test.js */
(function () {
  'use strict';
  function calc(fc, p, v, q) {
    const c = p - v, r = { c: c, profit: c * q - fc, revenue: p * q, tc: fc + v * q };
    if (c > 1e-9) {
      r.exact = fc / c;
      r.be = Math.ceil(r.exact - 1e-9);
      r.beRev = r.be * p;
      r.mos = q - r.be;
      r.mosPct = q > 0 ? r.mos / q * 100 : null;
    }
    return r;
  }
  if (typeof module !== 'undefined' && module.exports) { module.exports = { calc: calc }; return; }

  W.register('breakeven', function (el, opts) {
    const { body } = W.frame(el, 'Break-even chart', 'Change one thing at a time and watch the break-even point move');
    const num = (s, d) => { if (s === undefined || s === '') return d; const x = Number(s); return isFinite(x) && x >= 0 ? x : NaN; };
    const st = { fc: num(opts.fc, 4800), p: num(opts.price, 20), v: num(opts.vc, 8), q: num(opts.output, 600) };
    const cap = num(opts.capacity, 0), item = opts.item || 'units', cur = opts.currency || '$';
    if ([st.fc, st.p, st.v, st.q, cap].some(x => isNaN(x)) || st.p <= 0) {
      body.append(W.h('p', { class: 'w-err', text: 'This chart needs numbers of 0 or more for fixed costs, price, variable cost and output (and a price above 0).' }));
      return;
    }
    const start = Object.assign({}, st);
    const neat = x => { const e = Math.pow(10, Math.floor(Math.log10(x))); const m = x / e; return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * e; };
    const whole = x => Math.round(x).toLocaleString('en-GB');
    const cash = x => { const a = Math.abs(x), t = a.toLocaleString('en-GB', a % 1 > 0.004 && a % 1 < 0.996 ? { minimumFractionDigits: 2, maximumFractionDigits: 2 } : { maximumFractionDigits: 0 }); return (x < -0.004 ? '−' : '') + cur + t; };
    const mk = (label, key, max, step) => W.sliderNum({ label: label, min: 0, max: max, step: step, value: st[key], oninput: x => { st[key] = x; update(); } });
    const unitMax = neat(st.p * 2);
    const unitStep = unitMax > 200 ? 1 : unitMax > 20 ? 0.5 : 0.05;
    const okStep = (x, s) => Math.abs(x / s - Math.round(x / s)) < 1e-6;
    const us = okStep(st.p, unitStep) && okStep(st.v, unitStep) ? unitStep : 0.01;
    const fcMax = neat(Math.max(st.fc, 10) * 2), qMax = cap > 0 ? Math.max(cap, st.q) : neat(Math.max(st.q, 10) * 2);
    const fcStep = okStep(st.fc, fcMax / 100) ? fcMax / 100 : okStep(st.fc, 10) ? 10 : 1;
    const qStep = okStep(st.q, 10) && qMax >= 200 && okStep(qMax, 10) ? 10 : 1;
    const ctl = {
      fc: mk('Fixed costs (' + cur + ')', 'fc', fcMax, fcStep),
      p: mk('Price per unit (' + cur + ')', 'p', unitMax, us),
      v: mk('Variable cost per unit (' + cur + ')', 'v', unitMax, us),
      q: mk('Planned output (' + item + ')', 'q', qMax, qStep)
    };
    Object.keys(ctl).forEach(k => { ctl[k].el.style.flex = '1 1 250px'; });
    body.append(W.h('div', { class: 'w-row' }, ctl.fc.el, ctl.p.el, ctl.v.el, ctl.q.el));
    const stats = { c: W.stat('Contribution per unit'), be: W.stat('Break-even output', true), mos: W.stat('Margin of safety'), pr: W.stat('Profit at planned output') };
    body.append(W.h('div', { class: 'w-out' }, stats.c.el, stats.be.el, stats.mos.el, stats.pr.el));

    let r = calc(st.fc, st.p, st.v, st.q);
    const r0 = calc(start.fc, start.p, start.v, start.q);
    const changed = () => ['fc', 'p', 'v', 'q'].some(k => Math.abs(st[k] - start[k]) > 1e-9);
    function describe() {
      let s = 'Break-even chart. Output from 0 to ' + whole(view().x1) + ' ' + item + '. Fixed costs are a flat line at ' + cash(st.fc) + '. Total costs start at ' + cash(st.fc) + ' and rise by ' + cash(st.v) + ' a unit. Revenue starts at zero and rises by ' + cash(st.p) + ' a unit. ';
      s += r.be === undefined ? 'The lines never cross: there is no break-even point.' : 'They cross at ' + whole(r.be) + ' ' + item + '. ';
      return s + ' Planned output is ' + whole(st.q) + ' and the profit there is ' + cash(r.profit) + '.';
    }
    function view() {
      const base = Math.max(cap, st.q, start.q, 10);
      let x1 = cap > 0 ? base * 1.06 : base * 1.25;
      if (r.be !== undefined && r.be > x1 && r.be < base * 3) x1 = r.be * 1.12;
      const y1 = Math.max(st.p * x1, st.fc + st.v * x1, 1) * 1.1;
      return { x0: 0, x1: x1, y0: 0, y1: y1 };
    }
    const c = W.canvas(body, {
      height: 330, label: 'Break-even chart', describe: describe,
      draw: function (ctx, w, h, k) {
        if (!(w > 80 && h > 80)) return;
        const V = view();
        const short = y => y >= 1e6 ? cur + (+(y / 1e6).toFixed(2)) + 'm' : y >= 1e4 ? cur + (+(y / 1e3).toFixed(1)) + 'k' : cur + (+y.toFixed(2)).toLocaleString('en-GB');
        const A = W.axes(ctx, w, h, V, k, { xlabel: 'Output (' + item + ')', ylabel: 'Costs, revenue (' + cur + ')', fy: short, fx: x => (+x.toFixed(2)).toLocaleString('en-GB'), nx: w < 420 ? 4 : 6, ny: 5, pad: { l: 58, r: 14, t: 26, b: 40 } });
        const X = A.X, Y = A.Y;
        const line = (x0, y0, x1, y1, col, wd, dash) => { ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = wd; ctx.setLineDash(dash || []); ctx.beginPath(); ctx.moveTo(X(x0), Y(y0)); ctx.lineTo(X(x1), Y(y1)); ctx.stroke(); ctx.restore(); };
        const xe = V.x1;
        // loss and profit areas between the lines
        const area = (a, b, col) => { if (b <= a) return; ctx.save(); ctx.globalAlpha = 0.13; ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(X(a), Y(st.p * a)); ctx.lineTo(X(b), Y(st.p * b)); ctx.lineTo(X(b), Y(st.fc + st.v * b)); ctx.lineTo(X(a), Y(st.fc + st.v * a)); ctx.closePath(); ctx.fill(); ctx.restore(); };
        const cross = r.exact === undefined ? Infinity : r.exact;
        area(0, Math.min(cross, xe), k.red); area(Math.min(cross, xe), xe, k.ok);
        if (changed() && r0.be !== undefined && r0.exact < xe) { line(r0.exact, 0, r0.exact, start.p * r0.exact, k.ink3, 1, [2, 4]); }
        line(0, st.fc, xe, st.fc, k.ink3, 2, [7, 5]);
        line(0, st.fc, xe, st.fc + st.v * xe, k.sc2, 2.5);
        line(0, 0, xe, st.p * xe, k.sc, 2.5);
        ctx.font = '13px ' + k.font; ctx.textBaseline = 'alphabetic';
        const text = (s, x, y, al, col) => { ctx.save(); ctx.textAlign = al; ctx.lineWidth = 4; ctx.strokeStyle = k.card; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); ctx.fillStyle = col || k.ink; ctx.fillText(s, x, y); ctx.restore(); };
        if (cap > 0) { line(cap, 0, cap, V.y1 * 0.97, k.ink3, 1, [1, 3]); }
        line(st.q, 0, st.q, Math.max(st.p * st.q, st.fc + st.v * st.q), k.ink2, 1.5, [4, 4]);
        if (cross <= xe) {
          line(cross, 0, cross, st.p * cross, k.ink, 1.5, [4, 4]);
          ctx.beginPath(); ctx.arc(X(cross), Y(st.p * cross), 5, 0, 7); ctx.fillStyle = k.ink; ctx.fill();
          const lx = X(cross), right = lx < w * 0.45;
          text('Break-even ' + whole(r.be), lx + (right ? -4 : -10), Y(st.p * cross) - 14, right && lx < 150 ? 'left' : 'right');
          if (r.mos > 0 && X(st.q) - lx > 14) {
            const yy = Y(0) - 30; // clear of the axis title
            ctx.strokeStyle = k.ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(lx + 2, yy); ctx.lineTo(X(st.q) - 2, yy); ctx.moveTo(lx + 2, yy - 5); ctx.lineTo(lx + 2, yy + 5); ctx.moveTo(X(st.q) - 2, yy - 5); ctx.lineTo(X(st.q) - 2, yy + 5); ctx.stroke();
            if (X(st.q) - lx > 112) text('margin of safety', (lx + X(st.q)) / 2, yy - 9, 'center');
          }
        }
      }
    });
    const sw = (col, dash, name) => W.h('span', { style: { display: 'inline-flex', alignItems: 'center', gap: '7px' } }, W.h('span', { 'aria-hidden': 'true', style: { display: 'inline-block', width: '26px', borderTop: '3px ' + dash + ' ' + col } }), name);
    body.append(W.h('div', { class: 'w-note', style: { display: 'flex', flexWrap: 'wrap', gap: '4px 18px' } }, sw('var(--sc)', 'solid', 'Revenue'), sw('var(--sc2)', 'solid', 'Total costs'), sw('var(--ink-3)', 'dashed', 'Fixed costs'), cap > 0 ? 'Dotted line at the right: maximum output ' + whole(cap) : ''));
    const say = W.h('p', { 'aria-live': 'polite', style: { margin: '8px 0' } });
    const reset = W.h('button', { class: 'btn btn-sec btn-sm', type: 'button', style: { justifySelf: 'start', alignSelf: 'flex-start', width: 'fit-content' }, text: 'Back to the start values', onclick: function () { Object.assign(st, start); ['fc', 'p', 'v', 'q'].forEach(k => ctl[k].set(start[k])); update(); } });
    body.append(say, reset, W.h('p', { class: 'w-note', text: 'Try: raise the price, then put it back and cut the variable cost by the same amount. Which moves the break-even point more, and which would customers notice? The model assumes that everything made is sold at one price.' }));
    function update() {
      r = calc(st.fc, st.p, st.v, st.q);
      stats.c.set(cash(r.c));
      stats.pr.set((r.profit < -0.004 ? 'Loss ' + cash(-r.profit) : cash(r.profit)));
      let s;
      if (r.be === undefined) {
        stats.be.set('None'); stats.mos.set('None');
        s = 'Each unit sells for no more than its variable cost, so contribution never pays the fixed costs. There is no break-even point.';
      } else {
        stats.be.set(whole(r.be) + ' ' + item);
        stats.mos.set(r.mos >= 0 ? whole(r.mos) + (r.mosPct !== null ? ' (' + r.mosPct.toFixed(1) + '%)' : '') : 'None: ' + whole(-r.mos) + ' short');
        s = 'Break-even: ' + cash(st.fc) + ' ÷ ' + cash(r.c) + ' = ' + whole(r.be) + ' ' + item + (Math.abs(r.exact - r.be) > 1e-6 ? ' (rounded up from ' + r.exact.toFixed(2) + ')' : '') + ', which is ' + cash(r.beRev) + ' of revenue.';
        if (cap > 0 && r.be > cap) s += ' That is more than the maximum output of ' + whole(cap) + ', so this plan cannot break even.';
        if (changed() && r0.be !== undefined) s += r.be === r0.be ? ' The break-even output is the same as at the start.' : ' At the start it was ' + whole(r0.be) + ': ' + whole(Math.abs(r.be - r0.be)) + (r.be < r0.be ? ' fewer' : ' more') + ' now.';
      }
      say.textContent = s;
      c.redraw();
    }
    update();
  });
})();
