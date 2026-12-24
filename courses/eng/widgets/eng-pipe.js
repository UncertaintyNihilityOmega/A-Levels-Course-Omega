/* eng-pipe: head loss and pump power for water in a pipe. Owner: package P7 (eng.flow).
   data-l (m), data-d (mm), data-eps (mm), data-flow (L/s), data-dz (m, rise), data-k (sum of loss coefficients), data-eta.
   f = 64/Re below Re 2000, otherwise Haaland. Node test: data/eng-pipe.test.js. */
(function () {
  'use strict';
  const RHO = 1000, MU = 1e-3, G = 9.81;

  function haaland(eD, Re) { return Math.pow(-1.8 * Math.log10(Math.pow(eD / 3.7, 1.11) + 6.9 / Re), -2); }
  const friction = (eD, Re) => (Re < 2000 ? 64 / Re : haaland(eD, Re));

  // c = {L (m), D (mm), eps (mm), Q (L/s), dz (m), K, eta}
  function solve(c) {
    const D = c.D / 1000, Q = c.Q / 1000;
    const v = Q / (Math.PI * D * D / 4), Re = RHO * v * D / MU, eD = c.eps / c.D;
    const regime = Re < 2000 ? 'laminar' : Re < 4000 ? 'transitional' : 'turbulent';
    const f = friction(eD, Re), hv = v * v / (2 * G);
    const hf = f * c.L / D * hv, hm = c.K * hv, H = c.dz + hf + hm;
    const Pw = H > 0 ? RHO * G * Q * H : 0;
    return { v, Re, eD, regime, f, hv, hf, hm, H, Pw, Pin: Pw / c.eta };
  }

  if (typeof module !== 'undefined' && module.exports) { module.exports = { solve, haaland, friction }; return; }

  W.register('eng-pipe', function (el, opts) {
    const num = (v, def, lo, hi) => { const x = parseFloat(v); return isFinite(x) ? Math.min(hi, Math.max(lo, x)) : def; };
    const s = {
      L: num(opts.l, 30, 1, 5000), D: num(opts.d, 20, 10, 300), eps: num(opts.eps, 0.0015, 0, 3), Q: num(opts.flow, 0.3, 0.01, 200),
      dz: num(opts.dz, 5, -100, 200), K: num(opts.k, 10.15, 0, 200), eta: num(opts.eta, 0.6, 0.2, 0.95)
    };
    const { body } = W.frame(el, 'Pipe friction and pump power', 'Water, ρ = 1000 kg/m³, μ = 0.001 Pa s');
    let sol = null;

    const ctl = (label, key, min, max, step) => {
      const q = W.sliderNum({ label, min, max, step, value: s[key], oninput: (v) => {
        const x = parseFloat(v);
        if (!isFinite(x)) return;
        s[key] = Math.min(max, Math.max(min, x)); update();
      } });
      if (['eps', 'dz', 'K', 'eta'].includes(key)) q.el.style.flex = '1 1 240px'; // two per line, so the number boxes fit
      return q.el;
    };
    const row1 = W.h('div', { class: 'w-row' }, ctl('Diameter D / mm', 'D', 10, 300, 1), ctl('Flow / L/s', 'Q', 0.01, Math.max(20, 2 * s.Q), 0.01), ctl('Length L / m', 'L', 1, Math.max(500, 2 * s.L), 1));
    const row2 = W.h('div', { class: 'w-row' }, ctl('Roughness ε / mm', 'eps', 0, 3, 0.0005), ctl('Rise Δz / m', 'dz', Math.min(-50, s.dz), Math.max(50, s.dz), 0.5), ctl('Fittings ΣK', 'K', 0, Math.max(50, s.K), 0.05), ctl('Pump efficiency', 'eta', 0.2, 0.95, 0.01));
    body.append(row1, row2);

    const fm = (v, n) => String(W.fmt(v, n || 3));
    const parts = () => [['rise Δz', s.dz], ['pipe friction', sol.hf], ['fittings', sol.hm]];
    const bars = W.canvas(body, {
      height: 110, label: 'Bars comparing the parts of the head',
      describe: () => sol ? parts().map((q) => q[0] + ' ' + fm(q[1]) + ' metres').join(', ') + '.' : '',
      draw(ctx, w, h, c) {
        ctx.clearRect(0, 0, w, h);
        if (!sol || w < 150 || h < 60) return;
        const p = parts(), max = Math.max.apply(null, p.map((q) => Math.abs(q[1]))) || 1;
        const x0 = 96, len = w - x0 - 76;
        ctx.textBaseline = 'middle';
        p.forEach(([name, val], i) => {
          const y = 18 + i * 34, L = Math.max(1, len * Math.abs(val) / max);
          ctx.font = '12px ' + c.font; ctx.textAlign = 'right'; ctx.fillStyle = c.ink; ctx.fillText(name, x0 - 8, y);
          ctx.fillStyle = [c.ink3, c.sc, c.sc2][i];
          if (val < 0) { ctx.strokeStyle = c.ink2; ctx.lineWidth = 1.5; ctx.strokeRect(x0, y - 9, L, 18); }
          else ctx.fillRect(x0, y - 9, L, 18);
          ctx.textAlign = 'left'; ctx.fillStyle = c.ink; ctx.fillText(fm(val) + ' m', x0 + L + 6, y);
        });
      }
    });

    const rd = W.readout([['v', 'Mean speed'], ['re', 'Reynolds number'], ['f', 'Friction factor f (Darcy)'], ['h', 'Head needed, H'], ['p', 'Pump water power'], ['pin', 'Pump input power']]);
    body.append(rd.el);
    const warn = W.h('p', { class: 'w-note', 'aria-live': 'polite' });
    body.append(warn);

    const RE0 = 1e3, RE1 = 1e6, F0 = 0.008, F1 = 0.1;
    const CURVES = [[0, 'smooth'], [0.001, 'ε/D 0.001'], [0.01, 'ε/D 0.01'], [0.05, 'ε/D 0.05']];
    const moody = W.canvas(body, {
      height: 280, label: 'Small Moody chart: friction factor against Reynolds number',
      describe: () => sol ? 'Logarithmic chart of friction factor against Reynolds number. The present point is at Reynolds number ' + fm(sol.Re) + ' and friction factor ' + fm(sol.f) + ', ' + sol.regime + '.' : '',
      draw(ctx, w, h, c) {
        ctx.clearRect(0, 0, w, h);
        if (!sol || w < 150 || h < 120) return;
        const L = 46, R = 10, T = 52, B = 36;
        const X = (re) => L + (w - L - R) * Math.log10(re / RE0) / Math.log10(RE1 / RE0);
        const Y = (f) => h - B - (h - B - T) * Math.log10(f / F0) / Math.log10(F1 / F0);
        ctx.fillStyle = c.rule; ctx.globalAlpha = 0.35; ctx.fillRect(X(2000), T, X(4000) - X(2000), h - B - T); ctx.globalAlpha = 1;
        ctx.strokeStyle = c.rule; ctx.lineWidth = 1; ctx.font = '11px ' + c.font; ctx.fillStyle = c.ink2;
        ctx.textAlign = 'center'; ctx.textBaseline = 'top';
        [[1e3, '10³'], [1e4, '10⁴'], [1e5, '10⁵'], [1e6, '10⁶']].forEach(([re, t]) => {
          ctx.beginPath(); ctx.moveTo(X(re), T); ctx.lineTo(X(re), h - B); ctx.stroke();
          ctx.fillText(t, Math.min(w - 12, X(re)), h - B + 4);
        });
        ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
        [0.01, 0.02, 0.04, 0.08].forEach((f) => {
          ctx.beginPath(); ctx.moveTo(L, Y(f)); ctx.lineTo(w - R, Y(f)); ctx.stroke();
          ctx.fillText(String(f), L - 5, Y(f));
        });
        ctx.textAlign = 'center'; ctx.textBaseline = 'bottom'; ctx.fillText('Reynolds number (log scale)', (L + w - R) / 2, h - 2);
        ctx.textAlign = 'left'; ctx.fillText('f', 6, T - 2);
        ctx.save(); ctx.beginPath(); ctx.rect(L, T, w - L - R, h - B - T); ctx.clip();
        const styles = [[c.ink, []], [c.sc, [7, 4]], [c.sc2, [2, 3]], [c.ok, [10, 3, 2, 3]]];
        const line = (f, a, b, col, dash) => {
          ctx.strokeStyle = col; ctx.lineWidth = 1.8; ctx.setLineDash(dash); ctx.beginPath();
          for (let i = 0; i <= 80; i++) { const re = a * Math.pow(b / a, i / 80); if (i) ctx.lineTo(X(re), Y(f(re))); else ctx.moveTo(X(re), Y(f(re))); }
          ctx.stroke(); ctx.setLineDash([]);
        };
        line((re) => 64 / re, RE0, 2000, c.ink, []);
        CURVES.forEach(([eD], i) => line((re) => haaland(eD, re), 4000, RE1, styles[i][0], styles[i][1]));
        const inside = sol.Re >= RE0 && sol.Re <= RE1 && sol.f >= F0 && sol.f <= F1;
        const px = X(Math.min(RE1, Math.max(RE0, sol.Re))), py = Y(Math.min(F1, Math.max(F0, sol.f)));
        ctx.restore();
        ctx.beginPath(); ctx.arc(px, py, 6, 0, 2 * Math.PI); ctx.fillStyle = c.red; ctx.fill();
        ctx.lineWidth = 2; ctx.strokeStyle = c.sheet; ctx.stroke();
        ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = c.ink; ctx.font = '11px ' + c.font;
        let lx = L, ly = 12;
        CURVES.forEach(([, name], i) => {
          const tw = 24 + ctx.measureText(name).width + 10;
          if (lx + tw > w && lx > L) { lx = L; ly += 14; }
          ctx.strokeStyle = styles[i][0]; ctx.lineWidth = 2; ctx.setLineDash(styles[i][1]);
          ctx.beginPath(); ctx.moveTo(lx, ly); ctx.lineTo(lx + 18, ly); ctx.stroke(); ctx.setLineDash([]);
          ctx.fillStyle = c.ink; ctx.fillText(name, lx + 22, ly);
          lx += tw;
        });
        ctx.fillStyle = c.ink2; ctx.fillText('dot: your pipe' + (inside ? '' : ' (off the chart)'), L, ly + 16);
      }
    });
    body.append(W.h('p', { class: 'w-note', text: 'Try halving the diameter and watch the pipe friction. Laminar line f = 64/Re below 2000; grey band: transitional.' }));

    function update() {
      sol = solve(s);
      rd.set('v', fm(sol.v) + ' m/s');
      rd.set('re', Math.round(sol.Re).toLocaleString('en-GB') + ' (' + sol.regime + ')');
      rd.set('f', fm(sol.f));
      rd.set('h', fm(sol.H) + ' m');
      rd.set('p', sol.H > 0 ? (sol.Pw < 1000 ? fm(sol.Pw) + ' W' : fm(sol.Pw / 1000) + ' kW') : 'no pump needed');
      rd.set('pin', sol.H > 0 ? (sol.Pin < 1000 ? fm(sol.Pin) + ' W' : fm(sol.Pin / 1000) + ' kW') : 'no pump needed');
      let msg = '';
      if (sol.regime === 'transitional') msg = 'Transitional flow: f is uncertain here. The Haaland value is shown.';
      if (sol.H <= 0) msg += (msg ? ' ' : '') + 'The fall gives more head than the losses use, so gravity alone would push an even larger flow.';
      else if (sol.v > 5) msg = 'Speeds above a few metres per second make noise and wear; designers usually use a bigger pipe.';
      if (sol.eD > 0.05) msg += (msg ? ' ' : '') + 'Roughness above ε/D = 0.05 is outside the usual range of the formula.';
      warn.textContent = msg;
      warn.style.display = msg ? '' : 'none';
      bars.redraw(); moody.redraw();
    }
    update();
  });
})();
