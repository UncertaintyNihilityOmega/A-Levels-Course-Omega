// data/test_lit_timeline.js: presses every button of the lit-timeline widget in headless Edge, wide and narrow.
// Run from the course folder:  node data/test_lit_timeline.js
const fs = require('fs'), path = require('path'), cp = require('child_process'), os = require('os');
const root = path.join(__dirname, '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
const exe = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Google/Chrome/Application/chrome.exe'].find(p => fs.existsSync(p));
const driver = `<script>window.addEventListener('load',function(){setTimeout(function(){
var R=[],w=document.querySelector('.widget');
function B(sel){return Array.prototype.slice.call(w.querySelectorAll(sel));}
function btn(t){return B('button').filter(function(b){return b.textContent===t;})[0];}
function shown(){return B('[aria-label="Set texts in date order"] button').filter(function(b){return b.style.display!=='none';});}
function panel(){return w.querySelector('[aria-live=polite]').textContent;}
function key(el,k){el.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true,cancelable:true}));}
try{
 var total=shown().length; R.push('texts '+total);
 var counts=[];
 ['All','Poetry','Prose','Drama','Paper 1','Paper 2','Paper 3','Paper 4'].forEach(function(f){
  var b=btn(f); b.click(); if(b.getAttribute('aria-pressed')!=='true')R.push(f+' not pressed');
  var s=shown(); counts.push(f+'='+s.length);
  s.forEach(function(t){t.click(); if(t.getAttribute('aria-pressed')!=='true'||panel().length<60)R.push(f+': no details for '+t.textContent); if(t.getAttribute('tabindex')!=='0')R.push('tabindex');});
  if(shown().filter(function(t){return t.getAttribute('tabindex')==='0';}).length!==1)R.push(f+': tab stops wrong');
  var first=s[0]; first.focus(); first.click();
  key(first,'ArrowRight'); if(s.length>1&&document.activeElement!==s[1])R.push(f+': right arrow');
  key(document.activeElement,'ArrowLeft'); if(document.activeElement!==first)R.push(f+': left arrow');
  key(document.activeElement,'ArrowUp'); if(document.activeElement!==s[s.length-1])R.push(f+': wrap');
  key(document.activeElement,'Home'); if(document.activeElement!==first)R.push(f+': home');
  key(document.activeElement,'End'); if(document.activeElement!==s[s.length-1])R.push(f+': end');
 });
 R.push(counts.join(' '));
 R.push('band '+(w.querySelector('canvas').offsetParent?'shown':'hidden'));
 btn('Which came first?').click();
 var n=0,right=0;
 for(var i=0;i<15;i++){
  var g=w.querySelector('[aria-label="Which came first?"][role=group]'); var c=g.querySelectorAll('button'); if(c.length!==2){R.push('pair '+i+' choices');break;}
  var pick=i%2; c[pick].click(); var txt=w.textContent;
  if(c[0].textContent.indexOf('✓')!==0&&c[1].textContent.indexOf('✓')!==0)R.push('pair '+i+' no mark');
  if(c[pick].textContent.indexOf('✓')===0)right++;
  var before=w.textContent; c[1-pick].click(); if(w.textContent!==before)R.push('pair '+i+' answered twice');
  var nx=btn(i===14?'See the score':'Next pair'); if(!nx||document.activeElement!==nx){R.push('pair '+i+' next/focus');break;} nx.click(); n++;
 }
 if(w.textContent.indexOf('Done: '+right+' of 15 right.')<0)R.push('score wrong');
 R.push('pairs '+n);
 btn('Start again').click(); if(w.textContent.indexOf('Pair 1 of 15')<0)R.push('restart');
 btn('Explore').click(); if(!shown().length)R.push('explore gone');
}catch(e){R.push('error '+e.message);}
var pre=document.createElement('pre');pre.id='t';pre.textContent='RESULT '+R.join(' | ')+' END';document.body.appendChild(pre);
},400);});</` + `script>`;
let bad = 0;
cp.execFileSync('node', ['kit/zta.js', 'widget', 'lit-timeline'], { cwd: root, stdio: 'ignore' });
const html = read('preview/widget.html').replace(/<\/body>\s*<\/html>\s*$/, () => driver + '</body></html>');
const tmp = path.join(os.tmpdir(), 'lit-timeline-test-' + process.pid + '.html');
fs.writeFileSync(tmp, html);
for (const size of ['1100,900', '390,900']) {
  const dom = cp.execFileSync(exe, ['--headless=new', '--disable-gpu', '--virtual-time-budget=8000', '--window-size=' + size, '--dump-dom', 'file:///' + tmp.replace(/\\/g, '/')], { encoding: 'utf8', maxBuffer: 1 << 26, timeout: 60000, stdio: ['ignore', 'pipe', 'ignore'] });
  const m = /<pre id="t">RESULT ([\s\S]*?) END<\/pre>/.exec(dom);
  if (!m) { bad++; console.log(size + ': no result'); continue; }
  console.log(size + ': ' + m[1]);
  if (!/^texts 36 \| [^|]* \| band (shown|hidden) \| pairs 15$/.test(m[1])) bad++;
}
fs.unlinkSync(tmp);
console.log(bad ? bad + ' problem(s)' : 'all buttons ok');
process.exit(bad ? 1 : 0);
