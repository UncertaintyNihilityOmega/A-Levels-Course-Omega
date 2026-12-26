// serve-all.js — serves the built site and every course preview at once, on the ports of .claude/launch.json
// (this computer only). The user starts it with start-previews.cmd; Claude sessions then open the pages and start nothing.
//   node engine/serve-all.js [--list]
'use strict';
const net = require('net');
const path = require('path');
const { serve } = require('./serve');

const ROOT = path.join(__dirname, '..');
const LIST = process.argv.includes('--list');

function dirOf(name) {
  if (name === 'site') return path.join(ROOT, 'site');
  const m = /^([a-z]+)-preview$/.exec(name);
  return m ? path.join(ROOT, 'courses', m[1], 'preview') : null;
}

function busy(port) {
  return new Promise((done) => {
    const s = net.connect({ port, host: '127.0.0.1' });
    s.once('connect', () => { s.destroy(); done(true); });
    s.once('error', () => done(false));
  });
}

(async () => {
  let started = 0;
  for (const c of require('../.claude/launch.json').configurations) {
    const dir = dirOf(c.name);
    if (!dir) continue;
    if (await busy(c.port)) { console.log(`${c.name}: port ${c.port} already answers, left alone`); continue; }
    if (LIST) { console.log(`${c.name}: not running (port ${c.port})`); continue; }
    serve(dir, c.port);
    started++;
  }
  if (!LIST) console.log(started ? 'Preview servers are on. Keep this window open; close it to stop them.' : 'Nothing to start: every port already answers.');
})();
