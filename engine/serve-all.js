// serve-all.js — serves the built site and every course preview at once, on the ports of .claude/launch.json
// (this computer only). The user starts it with start-previews.cmd; Claude sessions then open the pages and start nothing.
// A port that is taken is tried again every 20 seconds, so it is served as soon as the other server stops.
// Optional extra folders: .run/more-previews.json (git-ignored), a list of {"name", "dir", "port"}.
//   node engine/serve-all.js [--list]
'use strict';
const fs = require('fs');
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

function targets() {
  const all = require('../.claude/launch.json').configurations.map(c => ({ name: c.name, port: c.port, dir: dirOf(c.name) })).filter(t => t.dir);
  try {
    for (const m of JSON.parse(fs.readFileSync(path.join(ROOT, '.run', 'more-previews.json'), 'utf8'))) all.push({ name: m.name, port: m.port, dir: path.resolve(ROOT, m.dir) });
  } catch (e) { /* no extra folders */ }
  return all;
}

(async () => {
  let waiting = [];
  for (const t of targets()) {
    const taken = await busy(t.port);
    if (LIST) console.log(`${t.name}: ${taken ? `answers (port ${t.port})` : `not running (port ${t.port})`}`);
    else if (taken) { console.log(`${t.name}: port ${t.port} is in use; trying again every 20 seconds`); waiting.push(t); } else serve(t.dir, t.port);
  }
  if (LIST) return;
  console.log('Preview servers are on. Keep this window open; close it to stop them.');
  setInterval(async () => {
    const still = [];
    for (const t of waiting) { if (await busy(t.port)) still.push(t); else serve(t.dir, t.port); }
    waiting = still;
  }, 20000);
})();
