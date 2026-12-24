// data/eng-flowchart.test.js: node test of widgets/eng-flowchart.js: the programs, swap, outputs and chart drawing
const assert = require('assert');
const { PROGRAMS, fresh, step, outputText, draw } = require('../widgets/eng-flowchart.js');

function run(key, s, steps, n, swap) {
  const out = [];
  for (let i = 0; i < steps; i++) out.push(step(PROGRAMS[key], s, n, swap));
  return out;
}
// button-led: LED follows the button; swapped answers invert it
let s = fresh(); s.pressed = true; run('button-led', s, 4); assert.strictEqual(s.led, true); assert.strictEqual(s.pc, 1, 'loops back to read');
s.pressed = false; run('button-led', s, 3); assert.strictEqual(s.led, false);
s = fresh(); run('button-led', s, 4, 0, true); assert.strictEqual(s.led, true, 'swapped');
s = fresh(); assert.strictEqual(run('button-led', s, 3, 0, true)[2].note, 'answer No', 'the trace keeps the true answer'); assert.strictEqual(s.pc, 3);
// counter: three presses light the lamp; holding the button counts once
s = fresh(); run('counter', s, 2, 3);
const press = () => { s.pressed = true; run('counter', s, 6, 3); s.pressed = false; run('counter', s, 2, 3); };
s.pressed = true; run('counter', s, 20, 3); assert.strictEqual(s.count, 1, 'held counts once');
s = fresh(); run('counter', s, 2, 3); press(); assert.strictEqual(s.count, 1);
press(); press(); assert.strictEqual(s.lamp, true, 'lamp'); assert.strictEqual(s.count, 0);
// traffic: no crossing before N passes, then amber, then red and walk
s = fresh(); s.pressed = true;
const tr = run('traffic', s, 2 + 3 * 3 + 1, 3); assert.strictEqual(s.amber, true, 'amber after t = 3'); assert.strictEqual(s.t, 3);
run('traffic', s, 1, 3); assert(s.red && s.walk && !s.amber && !s.green);
run('traffic', s, 2, 3); assert.strictEqual(s.count, 1); assert(s.green && !s.red);
// robot: turns when near
s = fresh(); s.distance = 10; run('robot', s, 4, 20); assert(s.left && !s.right);
s.distance = 50; run('robot', s, 3, 20); assert(s.left && s.right);
assert.strictEqual(outputText(PROGRAMS.robot, s), 'Left motor on, Right motor on');
// every box of every program can be reached and every chart draws with no NaN
for (const [key, p] of Object.entries(PROGRAMS)) {
  p.boxes.forEach((b, i) => {
    const svg = draw(p, p.threshold ? p.threshold.value : 0, i, i % 2 === 1);
    assert(!/NaN|undefined/.test(svg), key + ' ' + i);
    for (const t of [b.next, b.yes, b.no]) if (t !== undefined) assert(t >= 0 && t < p.boxes.length, key + ' target');
  });
}
console.log('ok');
