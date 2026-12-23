/* eng-truss: a small pin-jointed truss solver. Owner: package P2, chapter eng.trusses.
   data-truss="warren|pratt|roof|crane" data-load (kN, 0-50, default 20) data-node (loaded bottom joint, e.g. "C").
   Member forces: tension positive. Unknowns: one force per member and each reaction component; two equations per joint. */
(function () {
  'use strict';
  const row = (names, xs, y) => names.split('').reduce((o, c, i) => { o[c] = [xs[i], y]; return o; }, {});
  const pairs = (s) => s.split(' ');
  const PRESETS = {
    warren: { tab: 'Warren', title: 'Warren footbridge truss', h: 2.6,
      nodes: (h) => Object.assign(row('ABCDE', [0, 3, 6, 9, 12], 0), row('FGHI', [1.5, 4.5, 7.5, 10.5], h)),
      members: pairs('AB BC CD DE FG GH HI AF FB BG GC CH HD DI IE'), supports: { A: 'pin', E: 'roller' }, loadable: ['B', 'C', 'D'], node: 'C', member: 'BC' },
    pratt: { tab: 'Pratt', title: 'Pratt truss', h: 2.6,
      nodes: (h) => Object.assign(row('ABCDEFG', [0, 2, 4, 6, 8, 10, 12], 0), row('HIJKL', [2, 4, 6, 8, 10], h)),
      members: pairs('AB BC CD DE EF FG HI IJ JK KL AH LG HB IC JD KE LF HC ID KD LE'), supports: { A: 'pin', G: 'roller' }, loadable: ['B', 'C', 'D', 'E', 'F'], node: 'D', member: 'HC' },
    roof: { tab: 'Roof', title: 'Roof truss', h: 3,
      nodes: (h) => Object.assign(row('AGHIB', [0, 2, 4, 6, 8], 0), { E: [2, h / 2], D: [4, h], F: [6, h / 2] }),
      members: pairs('AG GH HI IB AE ED DF FB GE HD IF EH FH'), supports: { A: 'pin', B: 'roller' }, loadable: ['G', 'H', 'I'], node: 'H', member: 'HD' },
    crane: { tab: 'Crane', title: 'Crane jib truss fixed to a wall', h: 1.5,
      nodes: (h) => Object.assign(row('EDC', [0, 2, 4], 0), row('AB', [0, 2], h)),
      members: pairs('ED DC AB BC BD EB'), supports: { A: 'pin', E: 'pin' }, loadable: ['D', 'C'], node: 'C', member: 'AB' }
  };

  // nodes {name: [x, y]}, members ['AB', ...], supports {name: 'pin'|'roller'}, loads {name: downward kN}
  // Returns { F: {member: kN, tension +}, R: {name: [Rx, Ry]} } or null when the frame is a mechanism.
  const solve = (nodes, members, supports, loads) => {
    const names = Object.keys(nodes), unk = members.map((m) => ({ m }));
    Object.keys(supports).forEach((s) => { if (supports[s] === 'pin') unk.push({ s, d: 0 }); unk.push({ s, d: 1 }); });
    const N = 2 * names.length;
    if (unk.length !== N) return null;
    const A = []; for (let i = 0; i < N; i++) A.push(new Array(N + 1).fill(0));
    unk.forEach((u, k) => {
      if (u.m) {
        const a = u.m[0], b = u.m[1], dx = nodes[b][0] - nodes[a][0], dy = nodes[b][1] - nodes[a][1], L = Math.hypot(dx, dy);
        [[a, 1], [b, -1]].forEach(([j, s]) => { const i = 2 * names.indexOf(j); A[i][k] += s * dx / L; A[i + 1][k] += s * dy / L; });
      } else A[2 * names.indexOf(u.s) + u.d][k] = 1;
    });
    Object.keys(loads).forEach((j) => { A[2 * names.indexOf(j) + 1][N] += loads[j]; });
    for (let c = 0; c < N; c++) {
      let p = c; for (let r = c + 1; r < N; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      if (Math.abs(A[p][c]) < 1e-9) return null;
      const t = A[c]; A[c] = A[p]; A[p] = t;
      for (let r = 0; r < N; r++) {
        if (r === c || !A[r][c]) continue;
        const f = A[r][c] / A[c][c];
        for (let q = c; q <= N; q++) A[r][q] -= f * A[c][q];
      }
    }
    const F = {}, R = {};
    Object.keys(supports).forEach((s) => { R[s] = [0, 0]; });
    unk.forEach((u, k) => { const v = A[k][N] / A[k][k]; if (u.m) F[u.m] = v; else R[u.s][u.d] = v; });
    return { F, R };
  };
  if (typeof module !== 'undefined' && module.exports) { module.exports = { solve, PRESETS }; return; }

  W.register('eng-truss', function (el, opts) {
    const { body } = W.frame(el, 'Truss forces', 'Move the load and change the depth; watch every member');
    const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
    const want = String(opts.truss || '').toLowerCase();
    const s = { kind: has(PRESETS, want) ? want : 'warren', hf: 1 };
    const load = parseFloat(opts.load);
    s.P = isFinite(load) ? Math.min(50, Math.max(0, Math.round(load))) : 20;
    const asked = String(opts.node || '').toUpperCase();
    s.node = PRESETS[s.kind].loadable.indexOf(asked) >= 0 ? asked : PRESETS[s.kind].node;
    s.mem = PRESETS[s.kind].member;

    const f1 = (v) => W.fix(Math.abs(v) < 0.05 ? 0 : Math.abs(v), 1);
    const kind = (v) => (Math.abs(v) < 0.05 ? 'no force' : v > 0 ? 'tension' : 'compression');
    const short = (v) => (Math.abs(v) < 0.05 ? '0' : f1(v) + (v > 0 ? ' T' : ' C'));
    let r = null, nodes = null, geo = null;

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Type of truss' });
    const btn = {};
    Object.keys(PRESETS).forEach((k) => {
      btn[k] = W.h('button', { class: 'w-tab', type: 'button', text: PRESETS[k].tab, 'aria-pressed': String(k === s.kind), onclick: () => {
        s.kind = k; s.node = PRESETS[k].node; s.mem = PRESETS[k].member; s.hf = 1; hCtl.set(1);
        Object.keys(btn).forEach((j) => btn[j].setAttribute('aria-pressed', String(j === k)));
        update();
      } });
      tabs.append(btn[k]);
    });
    body.append(tabs);
    const top = W.h('div', { class: 'w-row' });
    const pCtl = W.slider({ label: 'Load', min: 0, max: 50, step: 1, value: s.P, fmt: (v) => v + ' kN', oninput: (v) => { s.P = +v; update(); } });
    const hCtl = W.slider({ label: 'Depth', min: 0.5, max: 1.5, step: 0.05, value: 1, fmt: (v) => W.fix(v * PRESETS[s.kind].h, 2) + ' m', oninput: (v) => { s.hf = +v; update(); } });
    top.append(pCtl.el, hCtl.el); body.append(top);

    const cycle = (list, cur, d) => list[(list.indexOf(cur) + d + list.length) % list.length];
    const stepper = (label, what, fn) => {
      const out = W.h('span', { style: { minWidth: '2.4em', textAlign: 'center', fontWeight: '600' } });
      const b = (sym, d, word) => W.h('button', { class: 'btn btn-sec btn-sm', type: 'button', text: sym, 'aria-label': word + ' ' + what, onclick: () => { fn(d); update(); W.say(el, what + ' ' + out.textContent + (what === 'member' ? ', ' + f1(r.F[s.mem]) + ' kilonewtons, ' + kind(r.F[s.mem]) : '')); } });
      const box = W.h('div', { class: 'w-ctl' }, W.h('span', { class: 'w-lab', text: label }),
        W.h('div', { style: { display: 'flex', alignItems: 'center', gap: '8px' } }, b('◀', -1, 'Previous'), out, b('▶', 1, 'Next')));
      return { el: box, set: (t) => { out.textContent = t; } };
    };
    const nodeCtl = stepper('Loaded joint', 'load joint', (d) => { s.node = cycle(PRESETS[s.kind].loadable, s.node, d); });
    const memCtl = stepper('Member', 'member', (d) => { s.mem = cycle(PRESETS[s.kind].members, s.mem, d); });
    body.append(W.h('div', { class: 'w-row' }, nodeCtl.el, memCtl.el));
    const err = W.h('p', { class: 'w-err' }); err.style.display = 'none'; body.append(err);

    const reactText = (name) => {
      const v = r.R[name], out = [];
      if (Math.abs(v[0]) >= 0.05) out.push(f1(v[0]) + ' kN ' + (v[0] > 0 ? 'right' : 'left'));
      if (Math.abs(v[1]) >= 0.05) out.push(f1(v[1]) + ' kN ' + (v[1] > 0 ? 'up' : 'down'));
      return out.join(', ') || '0 kN';
    };
    const extreme = (sign) => {
      let best = null;
      PRESETS[s.kind].members.forEach((m) => { const v = r.F[m] * sign; if (v >= 0.05 && (best === null || v > r.F[best] * sign + 1e-6)) best = m; });
      return best ? f1(r.F[best]) + ' kN in ' + best : 'none';
    };
    const describe = () => {
      const P = PRESETS[s.kind];
      if (!r) return P.title + ': this frame is a mechanism.';
      return P.title + ', depth ' + W.fix(P.h * s.hf, 2) + ' m, with ' + s.P + ' kN hanging at joint ' + s.node + '. Reactions: ' +
        Object.keys(P.supports).map((n) => n + ' ' + reactText(n)).join('; ') + '. Largest tension ' + extreme(1) + '; largest compression ' + extreme(-1) +
        '. Selected member ' + s.mem + ': ' + f1(r.F[s.mem]) + ' kN, ' + kind(r.F[s.mem]) + '.';
    };

    const narrow = el.clientWidth > 0 && el.clientWidth < 500;
    const c = W.canvas(body, { height: narrow ? 290 : 340, label: 'Truss with its supports, load, reactions and member forces', describe, draw(ctx, w, h, k) {
      ctx.clearRect(0, 0, w, h); geo = null;
      if (w < 80 || h < 80 || !nodes) return;
      const P = PRESETS[s.kind], names = Object.keys(nodes);
      const xs = names.map((n) => nodes[n][0]), x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs);
      const padX = s.kind === 'crane' ? 62 : 34, padTop = 44, padBot = 82;
      const sc = Math.min((w - 2 * padX) / (x1 - x0), (h - padTop - padBot) / (1.5 * P.h));
      if (!(sc > 0)) return;
      const ox = (w - sc * (x1 - x0)) / 2, base = h - padBot - Math.max(0, (h - padTop - padBot - sc * 1.5 * P.h) / 2);
      const pt = (n) => [ox + sc * (nodes[n][0] - x0), base - sc * nodes[n][1]];
      geo = { pt, loadable: P.loadable, members: P.members };
      const boxes = [];
      const font = (b) => { ctx.font = (b ? '600 ' : '') + '13px ' + k.font; };
      const line = (a, b, col, lw, dash) => { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash(dash || []); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); ctx.setLineDash([]); };
      const arrow = (a, b, col, lw) => {
        const an = Math.atan2(b[1] - a[1], b[0] - a[0]); line(a, [b[0] - 6 * Math.cos(an), b[1] - 6 * Math.sin(an)], col, lw);
        ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(b[0], b[1]);
        ctx.lineTo(b[0] - 10 * Math.cos(an - 0.42), b[1] - 10 * Math.sin(an - 0.42)); ctx.lineTo(b[0] - 10 * Math.cos(an + 0.42), b[1] - 10 * Math.sin(an + 0.42)); ctx.closePath(); ctx.fill();
      };
      // a label centred at (x, y), kept inside the canvas; try = true refuses a place that overlaps an earlier one
      const say = (t, x, y, col, bold, tryOnly) => {
        font(bold); const m = ctx.measureText(t).width; x = Math.min(w - 3 - m / 2, Math.max(3 + m / 2, x));
        const b = [x - m / 2 - 2, y - 11, x + m / 2 + 2, y + 4];
        if (tryOnly && boxes.some((q) => b[0] < q[2] && q[0] < b[2] && b[1] < q[3] && q[1] < b[3])) return false;
        boxes.push(b); ctx.fillStyle = k.sheet; ctx.globalAlpha = 0.86; ctx.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); ctx.globalAlpha = 1;
        ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.fillText(t, x, y); return true;
      };
      if (s.kind === 'crane') {
        const wx = pt('A')[0] - 50, y0 = pt('A')[1] - 16, y1 = pt('E')[1] + 16;
        line([wx, y0], [wx, y1], k.ink, 3);
        for (let y = y0; y < y1 - 6; y += 10) line([wx, y], [wx - 8, y + 8], k.ink2, 1);
      }
      const big = r ? Math.max.apply(null, P.members.map((m) => Math.abs(r.F[m]))) : 0;
      P.members.forEach((m) => {
        const a = pt(m[0]), b = pt(m[1]), v = r ? r.F[m] : 0;
        if (m === s.mem) { ctx.globalAlpha = 0.25; line(a, b, k.ink, 18); ctx.globalAlpha = 1; }
        if (Math.abs(v) < 0.05) line(a, b, k.ink3, 1.5);
        else line(a, b, v > 0 ? k.sc : k.sc2, 2 + 6 * Math.abs(v) / big, v > 0 ? [] : [9, 5]);
      });
      // supports
      Object.keys(P.supports).forEach((n) => {
        const p = pt(n);
        if (s.kind === 'crane') { line([p[0] - 50, p[1]], p, k.ink, 1.5); return; }
        ctx.strokeStyle = k.ink; ctx.lineWidth = 1.5; ctx.beginPath();
        if (P.supports[n] === 'pin') { ctx.moveTo(p[0], p[1] + 4); ctx.lineTo(p[0] - 8, p[1] + 17); ctx.lineTo(p[0] + 8, p[1] + 17); ctx.closePath(); }
        else ctx.arc(p[0], p[1] + 11, 6, 0, 7);
        ctx.stroke(); line([p[0] - 12, p[1] + 17.5], [p[0] + 12, p[1] + 17.5], k.ink2, 1.2);
      });
      // joints
      names.forEach((n) => {
        const p = pt(n); ctx.fillStyle = k.sheet; ctx.strokeStyle = k.ink; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(p[0], p[1], 4, 0, 7); ctx.fill(); ctx.stroke();
        if (n === s.node) { ctx.strokeStyle = k.red; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(p[0], p[1], 8, 0, 7); ctx.stroke(); }
        boxes.push([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5]);
      });
      // load
      const lp = pt(s.node);
      if (s.P > 0) { arrow([lp[0], lp[1] + 9], [lp[0], lp[1] + 46], k.red, 2.5); boxes.push([lp[0] - 4, lp[1] + 9, lp[0] + 4, lp[1] + 46]); say(s.P + ' kN', lp[0], lp[1] + 61, k.ink, true); }
      // reactions
      if (r) Object.keys(P.supports).forEach((n) => {
        const p = pt(n), v = r.R[n];
        if (s.kind === 'crane') {
          if (Math.abs(v[0]) >= 0.05) { const a = [p[0] - 44, p[1]], b = [p[0] - 8, p[1]]; arrow(v[0] > 0 ? a : b, v[0] > 0 ? b : a, k.ok, 2.5); say(f1(v[0]) + ' kN', p[0] - 28, p[1] - 8, k.ink); }
          if (Math.abs(v[1]) >= 0.05) { arrow([p[0], p[1] + 46], [p[0], p[1] + 9], k.ok, 2.5); say(f1(v[1]) + ' kN', p[0], p[1] + 61, k.ink); }
        } else if (Math.abs(v[1]) >= 0.05) { arrow([p[0], p[1] + 50], [p[0], p[1] + 21], k.ok, 2.5); say(f1(v[1]) + ' kN', p[0], p[1] + 65, k.ink); }
      });
      // joint letters
      names.forEach((n) => {
        const p = pt(n), low = nodes[n][1] === 0;
        if (has(P.supports, n) && s.kind === 'crane') say(n, p[0] + 11, low ? p[1] + 18 : p[1] - 9, k.ink2);
        else if (has(P.supports, n)) say(n, p[0] + (p[0] < w / 2 ? -17 : 17), p[1] + 4, k.ink2);
        else say(n, p[0] - 11, low ? p[1] + 18 : p[1] - 9, k.ink2);
      });
      // member forces: the selected one always; on wide screens every member that has room
      if (!r) return;
      const label = (m, force) => {
        const a = pt(m[0]), b = pt(m[1]), L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
        let nx = -(b[1] - a[1]) / L, ny = (b[0] - a[0]) / L; if (ny > 0) { nx = -nx; ny = -ny; }
        const t = short(r.F[m]);
        const places = [[0.5, 1], [0.5, -1], [0.34, 1], [0.66, 1], [0.34, -1], [0.66, -1]];
        for (let i = 0; i < places.length; i++) {
          const q = places[i][0], side = places[i][1], off = 13 + 14 * Math.abs(nx);
          if (say(t, a[0] + (b[0] - a[0]) * q + nx * side * off, a[1] + (b[1] - a[1]) * q + ny * side * off + 4, k.ink, force, true)) return;
        }
        if (force) say(t, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 4, k.ink, true);
      };
      label(s.mem, true);
      if (w >= 520) P.members.forEach((m) => { if (m !== s.mem) label(m, false); });
      // key
      font(); ctx.textAlign = 'left';
      line([8, 14], [34, 14], k.sc, 3); ctx.fillStyle = k.ink; ctx.fillText('tension (T)', 40, 18);
      line([128, 14], [154, 14], k.sc2, 3, [9, 5]); ctx.fillStyle = k.ink; ctx.fillText('compression (C)', 160, 18);
    } });

    const sel = W.h('p', { 'aria-live': 'polite', style: { fontWeight: '600', margin: '8px 0' } });
    const out = W.h('div', { class: 'w-out' });
    const s1 = W.stat('Reaction'), s2 = W.stat('Reaction'), st = W.stat('Largest tension', true), sm = W.stat('Largest compression', true);
    out.append(s1.el, s2.el, st.el, sm.el); body.append(sel, out);
    body.append(W.h('p', { class: 'w-note', text: 'Try: halve the depth and watch the top and bottom members. Tap a joint to hang the load there, or a member to read it. Pin-jointed model: loads at the joints, weight of the members ignored.' }));

    c.wrap.addEventListener('click', (e) => {
      if (!geo) return;
      const box = c.cv.getBoundingClientRect(), x = e.clientX - box.left, y = e.clientY - box.top;
      let best = null, d = 20;
      geo.loadable.forEach((n) => { const p = geo.pt(n), q = Math.hypot(p[0] - x, p[1] - y); if (q < d) { d = q; best = n; } });
      if (best) { s.node = best; update(); return; }
      d = 12;
      geo.members.forEach((m) => {
        const a = geo.pt(m[0]), b = geo.pt(m[1]), dx = b[0] - a[0], dy = b[1] - a[1];
        const t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1)));
        const q = Math.hypot(a[0] + t * dx - x, a[1] + t * dy - y); if (q < d) { d = q; best = m; }
      });
      if (best) { s.mem = best; update(); }
    });

    function update() {
      const P = PRESETS[s.kind];
      nodes = P.nodes(P.h * s.hf);
      r = solve(nodes, P.members, P.supports, { [s.node]: s.P });
      hCtl.set(s.hf); nodeCtl.set(s.node); memCtl.set(s.mem);
      err.style.display = r ? 'none' : ''; err.textContent = r ? '' : 'This frame is a mechanism.';
      const sups = Object.keys(P.supports);
      [s1, s2].forEach((tile, i) => {
        const name = sups[i];
        const lab = tile.el.querySelector('.w-lab') || tile.el.firstElementChild;
        if (lab) lab.textContent = 'Reaction at ' + name;
        tile.set(r ? reactText(name) : '–');
      });
      st.set(r ? extreme(1) : '–'); sm.set(r ? extreme(-1) : '–');
      sel.textContent = r ? 'Member ' + s.mem + ': ' + f1(r.F[s.mem]) + ' kN, ' + kind(r.F[s.mem]) : '';
      c.redraw();
    }
    update();
  });
})();
