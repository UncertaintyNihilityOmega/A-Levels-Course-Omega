// data/test_lit_annotate.js: checks every lit-annotate set (words against the source texts) and presses every button in headless Edge.
// Run from the course folder:  node data/test_lit_annotate.js
const fs = require('fs'), path = require('path'), cp = require('child_process'), os = require('os');
const root = path.join(__dirname, '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
global.window = {};
global.W = { register() {} };
const dir = path.join(root, 'widgets');
for (const f of fs.readdirSync(dir).filter(f => /^lit-annotate.*\.js$/.test(f)).sort()) eval(read('widgets/' + f));
const sets = window.LitAnnotate;
const norm = s => s.replace(/[’‘]/g, "'").replace(/--|—|–/g, ' ').replace(/_/g, '').toLowerCase().replace(/[^a-z0-9' ]+/g, ' ').replace(/(^| )'+|'+(?= |$)/g, '$1').replace(/\s+/g, ' ').trim();
const texts = norm(fs.readdirSync(path.join(root, 'data/texts')).map(f => read('data/texts/' + f)).join('\n'));
let bad = 0;
const fail = m => { bad++; console.log('FAIL ' + m); };
for (const [name, d] of Object.entries(sets)) {
  const plain = d.passage.replace(/\[\[[^|\]]+\|([^\]]+)\]\]/g, '$1');
  // every stanza (or the whole prose passage) is word for word in a source file
  for (const chunk of plain.split('\n\n')) if (!texts.includes(norm(chunk))) fail(name + ': passage not found in sources: ' + chunk.slice(0, 60));
  const keys = [...d.passage.matchAll(/\[\[([^|\]]+)\|/g)].map(m => m[1]);
  if (keys.length !== 5) fail(name + ': ' + keys.length + ' phrases, wanted 5');
  for (const k of Object.keys(d.items)) if (!keys.includes(k)) fail(name + ': item ' + k + ' is never marked');
}
// press everything in the real page
const exe = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(p => fs.existsSync(p));
const driver = `<script>window.addEventListener('load',function(){setTimeout(function(){
var R=[],w=document.querySelector('.widget'),name=w.getAttribute('data-set');
function B(sel){return Array.prototype.slice.call(w.querySelectorAll(sel));}
function marks(){return B('button[data-k]');}
function groups(){return B('[role=group][aria-label^=Step]');}
function opts(g){return Array.prototype.slice.call(g.querySelectorAll('button'));}
function lab(){return w.querySelector('.w-lab:not(label)')?B('span.w-lab').pop().textContent:'';}
function btn(t){return B('button').filter(function(b){return b.textContent===t;})[0];}
try{
 var m=marks(), places=[];
 if(m.length!==5)R.push('phrases '+m.length);
 m.forEach(function(p,i){
  p.click();
  if(groups().length!==1)R.push('p'+i+': step 2 shown before step 1 solved');
  if(document.activeElement.textContent.indexOf('Phrase '+(i+1)+' of 5')!==0)R.push('p'+i+': focus not on heading');
  for(var s=0;s<2;s++){
   var g=groups()[s]; if(!g){R.push('p'+i+': no step '+(s+1));return;}
   var o=opts(g); if(o.length!==3)R.push('p'+i+': '+o.length+' options');
   var right=-1;
   // wrong ones first, so that each reason is shown
   var order=[0,1,2].map(function(j){o[j].click();var fb=g.lastChild.textContent;var ok=fb.indexOf('Yes.')===0;if(!ok&&fb.indexOf('Not ')!==0)R.push('p'+i+' s'+s+' o'+j+': no reason');if(fb.length<20)R.push('short reason');if(ok){if(right>=0)R.push('two right');right=j;}return ok;});
   if(right<0){R.push('no right answer');continue;}
   places.push(right); o[right].click();
   if(o[right].getAttribute('aria-pressed')!=='true'||o[right].textContent.charAt(0)!=='\\u2713')R.push('mark missing');
  }
  if(lab()!==(i+1)+' of 5 read')R.push('progress '+lab()+' after '+(i+1));
  if(i<4){var nx=btn('Next phrase');if(!nx)R.push('no Next');else{nx.click();if(document.activeElement.textContent.indexOf('Phrase '+(i+2))!==0)R.push('Next went wrong after '+i);}}
 });
 if(w.textContent.indexOf('All 5 phrases read')<0)R.push('no end line');
 marks()[0].click(); if(groups().length!==2||w.textContent.indexOf('Yes.')<0)R.push('reopened phrase lost its answers');
 btn('Restart').click(); if(lab()!=='0 of 5 read'||groups().length)R.push('restart failed');
 marks()[2].click(); if(groups().length!==1)R.push('after restart');
 R.unshift('places '+places.join(''));
}catch(e){R.push('error '+e.message);}
var pre=document.createElement('pre');pre.id='t';pre.textContent='RESULT '+name+': '+R.join(' | ')+' END';document.body.appendChild(pre);
},300);});</` + `script>`;
for (const name of Object.keys(sets)) {
  cp.execFileSync('node', ['kit/zta.js', 'widget', 'lit-annotate', 'data-set="' + name + '"'], { cwd: root, stdio: 'ignore' });
  const html = read('preview/widget.html').replace(/<\/body>\s*<\/html>\s*$/, () => driver + '</body></html>');
  const tmp = path.join(os.tmpdir(), 'lit-annotate-test-' + process.pid + '.html');
  fs.writeFileSync(tmp, html);
  const dom = cp.execFileSync(exe, ['--headless=new', '--disable-gpu', '--virtual-time-budget=8000', '--window-size=390,900', '--dump-dom', 'file:///' + tmp.replace(/\\/g, '/')], { encoding: 'utf8', maxBuffer: 1 << 26, timeout: 60000, stdio: ['ignore', 'pipe', 'ignore'] });
  fs.unlinkSync(tmp);
  const m = /<pre id="t">RESULT ([\s\S]*?) END<\/pre>/.exec(dom);
  if (!m) fail(name + ': the page gave no result');
  else { console.log(m[1]); if (/\|/.test(m[1])) bad++; }
}
console.log(bad ? bad + ' problem(s)' : 'all sets ok');
process.exit(bad ? 1 : 0);
