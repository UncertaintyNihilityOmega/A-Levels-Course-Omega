/* eng-flowchart: run a flowchart one box at a time, for eng.micro. Owner: P13.
   data-program="button-led|traffic|counter|robot" data-swap="1" (swap Yes and No) data-steps="n" (run n boxes at the start)
   data-n (threshold of the traffic, counter and robot programs)
   Programs are data: a list of boxes; a decision has yes/no, other boxes go to next (default: the box below). */
(function () {
  'use strict';
  const onoff = (v) => v ? 'on' : 'off';
  const PROGRAMS = {
    'button-led': {
      name: 'Button and LED', inputs: ['button'], outputs: [['led', 'LED']],
      boxes: [
        { type: 'term', text: () => 'Start' },
        { type: 'io', text: () => 'Read button', run: (s) => { s.read = s.pressed; return s.read ? 'button pressed' : 'button released'; } },
        { type: 'dec', text: () => 'Pressed?', test: (s) => s.read, yes: 3, no: 4 },
        { type: 'io', text: () => 'LED on', run: (s) => { s.led = true; return 'LED on'; }, next: 1 },
        { type: 'io', text: () => 'LED off', run: (s) => { s.led = false; return 'LED off'; }, next: 1 }
      ]
    },
    traffic: {
      name: 'Traffic light with a crossing', inputs: ['button'], threshold: { label: 'Shortest green (passes)', min: 1, max: 6, value: 3 },
      outputs: [['green', 'Green'], ['amber', 'Amber'], ['red', 'Red'], ['walk', 'Walk'], ['count', 'Crossings', 'num']],
      boxes: [
        { type: 'term', text: () => 'Start' },
        { type: 'proc', text: () => 'Green on, t = 0', run: (s) => { s.green = true; s.amber = s.red = s.walk = false; s.t = 0; return 'green on, t = 0'; } },
        { type: 'proc', text: () => 't = t + 1', run: (s) => { s.t += 1; return 't = ' + s.t; } },
        { type: 'io', text: () => 'Read button', run: (s) => { s.read = s.pressed; return s.read ? 'button pressed' : 'button released'; } },
        { type: 'dec', text: (n) => 'Pressed, t ≥ ' + n + '?', test: (s, n) => s.read && s.t >= n, yes: 5, no: 2 },
        { type: 'io', text: () => 'Amber on', run: (s) => { s.green = false; s.amber = true; return 'amber on'; } },
        { type: 'io', text: () => 'Red and Walk', run: (s) => { s.amber = false; s.red = s.walk = true; return 'red and walk on'; } },
        { type: 'proc', text: () => 'crossings + 1', run: (s) => { s.count += 1; return 'crossings = ' + s.count; }, next: 1 }
      ]
    },
    counter: {
      name: 'Count button presses', inputs: ['button'], threshold: { label: 'Count needed (N)', min: 1, max: 9, value: 3 },
      outputs: [['lamp', 'Lamp'], ['count', 'Count', 'num']],
      boxes: [
        { type: 'term', text: () => 'Start' },
        { type: 'proc', text: () => 'count = 0', run: (s) => { s.count = 0; s.last = false; s.lamp = false; return 'count = 0'; } },
        { type: 'io', text: () => 'Read button', run: (s) => { s.fresh = s.pressed && !s.last; s.last = s.pressed; return s.pressed ? (s.fresh ? 'newly pressed' : 'still pressed') : 'released'; } },
        { type: 'dec', text: () => 'New press?', test: (s) => s.fresh, yes: 4, no: 2 },
        { type: 'proc', text: () => 'count + 1', run: (s) => { s.count += 1; s.lamp = false; return 'count = ' + s.count; } },
        { type: 'dec', text: (n) => 'count ≥ ' + n + '?', test: (s, n) => s.count >= n, yes: 6, no: 2 },
        { type: 'proc', text: () => 'Lamp on, count = 0', run: (s) => { s.lamp = true; s.count = 0; return 'lamp on, count = 0'; }, next: 2 }
      ]
    },
    robot: {
      name: 'Obstacle-avoiding robot', inputs: ['distance'], threshold: { label: 'Turn if closer than (cm)', min: 5, max: 60, value: 20 },
      outputs: [['left', 'Left motor'], ['right', 'Right motor']],
      boxes: [
        { type: 'term', text: () => 'Start' },
        { type: 'io', text: () => 'Read distance', run: (s) => { s.read = s.distance; return 'distance ' + s.read + ' cm'; } },
        { type: 'dec', text: (n) => 'd < ' + n + ' cm?', test: (s, n) => s.read < n, yes: 3, no: 4 },
        { type: 'io', text: () => 'Turn right', run: (s) => { s.left = true; s.right = false; return 'left on, right off'; }, next: 1 },
        { type: 'io', text: () => 'Drive forward', run: (s) => { s.left = s.right = true; return 'both motors on'; }, next: 1 }
      ]
    }
  };

  const fresh = () => ({ pc: 0, pressed: false, distance: 40, read: false, fresh: false, last: false, t: 0, count: 0, led: false, green: false, amber: false, red: false, walk: false, lamp: false, left: false, right: false });
  // run the box at s.pc; return {box, note, went} and move s.pc on
  function step(prog, s, n, swap) {
    const i = s.pc, b = prog.boxes[i];
    let note = '', went = null, next = b.next === undefined ? i + 1 : b.next;
    if (b.type === 'dec') {
      const r = !!b.test(s, n);   // the true answer; swapped means the two arrows are wired to the wrong answers
      went = r ? 'Yes' : 'No'; next = r !== !!swap ? b.yes : b.no; note = 'answer ' + went;
    } else if (b.run) note = b.run(s, n);
    else note = 'begin';
    s.pc = next;
    return { i, text: b.text(n), note, went };
  }
  const outputText = (prog, s) => prog.outputs.map(([k, label, kind]) => label + ' ' + (kind === 'num' ? s[k] : onoff(s[k]))).join(', ');

  if (typeof module !== 'undefined' && module.exports) { module.exports = { PROGRAMS, fresh, step, outputText, draw }; return; }

  // the chart as SVG: boxes in one column, jumps forward on the right, jumps back on the left
  function draw(prog, n, current, swap) {
    const cx = 150, Y = (i) => 24 + 62 * i, halfW = (b) => b.type === 'dec' ? 85 : 70, halfH = (b) => b.type === 'dec' ? 22 : 15;
    const o = [], lanes = { left: [], right: [] };
    const P = (d, arrow) => o.push('<path class="ln" d="' + d + '"' + (arrow ? ' marker-end="url(#ahs)"' : '') + '/>');
    const T = (x, y, t, a) => o.push('<text class="tl" x="' + x + '" y="' + y + '" text-anchor="' + (a || 'middle') + '">' + t + '</text>');
    const edges = [];
    prog.boxes.forEach((b, i) => {
      if (b.type === 'dec') { const y = swap ? 'No' : 'Yes', no = swap ? 'Yes' : 'No'; edges.push([i, b.yes, y], [i, b.no, no]); }
      else if (i < prog.boxes.length - 1 || b.next !== undefined) edges.push([i, b.next === undefined ? i + 1 : b.next, '']);
    });
    const jumps = edges.filter(([a, c]) => c !== a + 1);
    jumps.slice().sort((p, q) => Math.abs(p[1] - p[0]) - Math.abs(q[1] - q[0])).forEach(([a, c]) => {
      const side = c > a ? lanes.right : lanes.left;
      if (side.indexOf(c) < 0) side.push(c);
    });
    edges.forEach(([a, c, label]) => {
      const A = prog.boxes[a], C = prog.boxes[c];
      if (c === a + 1) {
        P('M' + cx + ' ' + (Y(a) + halfH(A)) + 'L' + cx + ' ' + (Y(c) - halfH(C)), true);
        if (label) T(cx + 8, Y(a) + halfH(A) + 13, label, 'start');
        return;
      }
      const right = c > a, k = (right ? lanes.right : lanes.left).indexOf(c), x = right ? 250 + 14 * k : 50 - 14 * k;
      const from = cx + (right ? 1 : -1) * halfW(A), to = cx + (right ? 1 : -1) * (halfW(C) + 3);
      P('M' + from + ' ' + Y(a) + 'L' + x + ' ' + Y(a) + 'L' + x + ' ' + Y(c) + 'L' + to + ' ' + Y(c), true);
      if (label) T(right ? from - 4 : x + 4, Y(a) - (right ? 17 : 6), label, 'start');
    });
    prog.boxes.forEach((b, i) => {
      const y = Y(i), cur = i === current, cls = (cur ? 'f2 s-acc sw3' : 'f1 s-ink sw1');
      if (b.type === 'term') o.push('<rect class="' + cls + '" x="' + (cx - 45) + '" y="' + (y - 15) + '" width="90" height="30" rx="15"/>');
      else if (b.type === 'proc') o.push('<rect class="' + cls + '" x="' + (cx - 70) + '" y="' + (y - 15) + '" width="140" height="30"/>');
      else if (b.type === 'io') o.push('<path class="' + cls + '" d="M' + (cx - 60) + ' ' + (y - 15) + 'L' + (cx + 72) + ' ' + (y - 15) + 'L' + (cx + 60) + ' ' + (y + 15) + 'L' + (cx - 72) + ' ' + (y + 15) + 'Z"/>');
      else o.push('<path class="' + cls + '" d="M' + (cx - 85) + ' ' + y + 'L' + cx + ' ' + (y - 22) + 'L' + (cx + 85) + ' ' + y + 'L' + cx + ' ' + (y + 22) + 'Z"/>');
      T(cx, y + 4, (cur ? '▶ ' : '') + b.text(n).replace('<', '&lt;'));
    });
    const h = Y(prog.boxes.length - 1) + 28;
    return '<svg viewBox="0 0 300 ' + h + '" style="max-width:360px;width:100%;display:block;margin:0 auto" role="img" aria-label="Flowchart of the program ' + prog.name + '. ' +
      prog.boxes.map((b, i) => (i + 1) + ': ' + b.text(n).replace('<', 'below ')).join('; ') + '. Current box: ' + prog.boxes[current].text(n).replace('<', 'below ') + '.">' + o.join('') + '</svg>';
  }

  W.register('eng-flowchart', function (el, opts) {
    const { body } = W.frame(el, 'Run a flowchart', 'Set the inputs, then step through the boxes');
    let key = PROGRAMS[opts.program] ? opts.program : 'button-led';
    let swap = opts.swap === '1', s, n, rows, shown, count, timer = null;
    const thr = () => { const t = PROGRAMS[key].threshold; if (!t) return 0; const v = parseInt(opts.n, 10); return isFinite(v) && key === opts.program ? Math.min(t.max, Math.max(t.min, v)) : t.value; };

    const tabs = W.h('div', { class: 'w-tabs', role: 'group', 'aria-label': 'Program' });
    const names = { 'button-led': 'Button', traffic: 'Traffic', counter: 'Counter', robot: 'Robot' };
    Object.keys(PROGRAMS).forEach((k) => tabs.append(W.h('button', { type: 'button', class: 'w-tab', text: names[k], 'aria-pressed': String(k === key), onclick: () => {
      key = k; n = thr(); inputsUI(); reset(); W.say(el, PROGRAMS[k].name); } })));
    body.append(tabs);
    const inputs = W.h('div', { class: 'w-row' }); body.append(inputs);

    const stepBtn = W.h('button', { type: 'button', class: 'btn btn-sm', text: 'Step', onclick: () => { stop(); doStep(true); } });
    const runBtn = W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Run', onclick: () => {
      if (timer) { stop(); return; }
      runBtn.textContent = 'Pause';
      timer = setInterval(() => { if (!el.isConnected) { stop(); return; } doStep(false); }, 800);
    } });
    const resetBtn = W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', text: 'Reset', onclick: () => { reset(); W.say(el, 'Reset'); } });
    const swapBtn = W.h('button', { type: 'button', class: 'btn btn-sec btn-sm', 'aria-pressed': String(swap), onclick: () => { swap = !swap; reset(); W.say(el, swap ? 'Yes and No swapped' : 'Yes and No correct'); } });
    body.append(W.h('div', { class: 'w-row' }, stepBtn, runBtn, resetBtn, swapBtn));

    const now = W.h('div', { class: 'w-note', 'aria-live': 'polite' }); body.append(now);
    const chart = W.h('div', { class: 'fig small', style: { margin: '0' } }); body.append(chart);   // figure classes style the SVG
    const out = W.h('div', { class: 'w-out' }); body.append(out);
    const table = W.h('table', {}); body.append(table);
    body.append(W.h('div', { class: 'w-note', text: 'The box marked ▶ is the one that runs next. The table keeps the last 8 boxes. Swap Yes and No to see how one wrong branch changes the behaviour.' }));

    function inputsUI() {
      const prog = PROGRAMS[key];
      inputs.textContent = '';
      if (prog.inputs.indexOf('button') >= 0) {
        const btn = W.h('button', { type: 'button', class: 'btn btn-sec', 'aria-pressed': 'false', text: 'Button: released', onclick: () => {
          s.pressed = !s.pressed; setBtn(); } });
        const setBtn = () => { btn.textContent = s.pressed ? 'Button: pressed' : 'Button: released'; btn.setAttribute('aria-pressed', String(s.pressed)); };
        inputs.append(btn);
        inputs.sync = setBtn;
      } else {
        const sl = W.slider({ label: 'Distance to obstacle (cm)', min: 0, max: 100, step: 1, value: s ? s.distance : 40, oninput: (v) => { s.distance = +v; } });
        inputs.append(sl.el);
        inputs.sync = () => sl.set(s.distance);
      }
      if (prog.threshold) {
        const t = prog.threshold;
        inputs.append(W.slider({ label: t.label, min: t.min, max: t.max, step: 1, value: n, oninput: (v) => { n = +v; paint(); } }).el);
      }
    }
    function stop() { if (timer) clearInterval(timer); timer = null; runBtn.textContent = 'Run'; }
    function reset() {
      stop();
      const keep = s ? { pressed: s.pressed, distance: s.distance } : {};
      s = Object.assign(fresh(), keep); rows = []; count = 0;
      if (inputs.sync) inputs.sync();
      [...tabs.children].forEach((b, i) => b.setAttribute('aria-pressed', String(Object.keys(PROGRAMS)[i] === key)));
      paint();
    }
    function doStep(say) {
      const prog = PROGRAMS[key], r = step(prog, s, n, swap);
      count += 1; rows.push([count, r.text, r.note]); if (rows.length > 8) rows.shift();
      paint();
      const msg = 'Ran ' + r.text + ': ' + r.note + '. Next: ' + prog.boxes[s.pc].text(n) + '.';
      if (say) now.textContent = msg; else now.textContent = 'Running. Next: ' + prog.boxes[s.pc].text(n) + '.';
    }
    function paint() {
      const prog = PROGRAMS[key];
      swapBtn.textContent = swap ? 'Yes and No: swapped' : 'Swap Yes and No';
      swapBtn.setAttribute('aria-pressed', String(swap));
      chart.innerHTML = draw(prog, n, s.pc, swap);
      out.textContent = '';
      prog.outputs.forEach(([k, label, kind]) => {
        const t = W.stat(label, kind === 'num' ? false : s[k]);
        t.set(kind === 'num' ? String(s[k]) : (s[k] ? '● on' : '○ off'));
        out.append(t.el);
      });
      table.innerHTML = '<caption class="sr-only">Trace table, last 8 boxes run</caption><thead><tr><th scope="col">Step</th><th scope="col">Box</th><th scope="col">Result</th></tr></thead><tbody>' +
        (rows.length ? rows.map((r) => '<tr><td>' + r[0] + '</td><td>' + W.esc(r[1]) + '</td><td>' + W.esc(r[2]) + '</td></tr>').join('') : '<tr><td colspan="3">Press Step to run the first box.</td></tr>') + '</tbody>';
      if (!rows.length) now.textContent = 'Next: ' + prog.boxes[s.pc].text(n) + '.';
    }
    n = thr();
    inputsUI(); reset();
    const pre = parseInt(opts.steps, 10);
    if (isFinite(pre)) for (let i = 0; i < Math.min(40, pre); i++) doStep(false);
    if (isFinite(pre) && pre > 0) now.textContent = 'Next: ' + PROGRAMS[key].boxes[s.pc].text(n) + '.';
  });
})();
