# data/lang-ipa-test.py: presses the lang-ipa controls in a headless browser and prints what the page says.
# Run after:  node kit/zta.js widget lang-ipa 'data-mode="chart"' --probe     then:  py data/lang-ipa-test.py
import pathlib, subprocess, re, html, sys, tempfile

sys.stdout.reconfigure(encoding="utf-8")

root = pathlib.Path(__file__).resolve().parents[1]
page = (root / "preview" / "widget.html").read_text(encoding="utf-8")
assert "Widget test: lang-ipa" in page[:400], "preview/widget.html belongs to another widget; run the probe again"

JS = r"""<script>window.onerror = function (m, f, l) { const p = document.createElement("pre"); p.id = "E"; p.textContent = m + " @" + l; document.body.appendChild(p); };</script><script>
setTimeout(function () {
  const out = [], el = document.querySelector('.widget[data-w="lang-ipa"]');
  const say = (k, v) => out.push(k + ': ' + v);
  const byText = t => [...el.querySelectorAll('button')].filter(b => b.textContent === t && b.offsetParent !== null);
  const click = t => { const b = byText(t)[0]; if (!b) { say('MISSING', t); return; } b.click(); };
  const txt = () => el.innerText.replace(/\n+/g, ' | ');
  const fb = () => el.querySelector('p[aria-live="polite"]').textContent;
  const word = () => (el.innerText.match(/Word \d+ of \d+: \w+/) || [''])[0];
  const ans = () => (el.innerText.match(/Your answer: \/[^\/]*\//) || [''])[0];
  const key = (k, t) => (t || document.activeElement).dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true }));
  const add = s => s.split(' ').forEach(click);
  const clear = () => { while (!/Your answer: \/\//.test(ans())) click('Backspace'); };
  const card = () => txt().split('Consonants')[0];
  say('chart start', card().slice(0, 260));
  ['θ', 'ɜː', 'əʊ', 'ʔ'].forEach(s => { click(s); say('card ' + s, card().replace('IPA trainer', '').slice(0, 330)); });
  const grid = byText('p')[0]; grid.focus(); byText('p')[0].click();
  grid.focus(); key('ArrowRight'); say('right from p', document.activeElement.textContent);
  key('ArrowDown'); say('down', document.activeElement.textContent);
  key('ArrowUp'); say('up', document.activeElement.textContent);
  key('End'); say('end', document.activeElement.textContent); key('ArrowRight'); say('right at end', document.activeElement.textContent);
  key('Home'); key('ArrowLeft'); say('left at start', document.activeElement.textContent);
  say('tabbable chart buttons', [...el.querySelectorAll('button[tabindex="0"]')].length);
  click('Build a word'); say('build word', word()); say('empty check', (click('Check'), fb()));
  click('Previous word'); say('previous from first', word()); click('Next word'); say('next from last', word());
  while (!/: bird$/.test(word())) click('Next word');
  add('b ɜː d'); click('Check'); say('bird right', ans() + ' ' + fb());
  click('Backspace'); say('backspace', ans() + ' fb=[' + fb() + ']'); click('Check'); say('bird short', fb());
  add('t'); click('Check'); say('bird wrong consonant', fb());
  clear(); add('b ɒ d'); click('Check'); say('bird wrong vowel', fb());
  clear(); add('b ɜː d d'); click('Check'); say('bird too long', fb());
  key('Backspace', byText('b')[0]); say('Backspace key', ans());
  click('Show answer'); say('show', fb());
  clear(); click('Backspace'); say('backspace on empty', ans());
  while (!/: young$/.test(word())) click('Next word');
  add('j ʌ ŋ g'); click('Check'); say('young + g', fb());
  while (!/: judge$/.test(word())) click('Next word');
  add('j ʌ dʒ'); click('Check'); say('judge with j', fb());
  while (!/: photography$/.test(word())) click('Next word');
  say('last', word()); add('f ə t ɒ g r ə f iː'); click('Check'); say('variant', fb());
  click('Next word'); say('next at last', word() + ' ' + ans() + ' fb=[' + fb() + ']');
  // every word accepts every listed form
  const forms = {cat:'k æ t',shoe:'ʃ uː',thin:'θ ɪ n',day:'d eɪ',time:'t aɪ m',boat:'b əʊ t',car:'k ɑː',bird:'b ɜː d',book:'b ʊ k',cheese:'tʃ iː z',young:'j ʌ ŋ',boy:'b ɔɪ',house:'h aʊ s',here:'h ɪə',chair:'tʃ eə',yacht:'j ɒ t',judge:'dʒ ʌ dʒ',horse:'h ɔː s',about:'ə b aʊ t',cure:'k j ɔː',pleasure:'p l e ʒ ə',language:'l æ ŋ g w ɪ dʒ',question:'k w e s tʃ ə n',photography:'f ə t ɒ g r ə f ɪ'};
  let good = 0;
  for (let i = 0; i < 24; i++) { const w = word().split(': ')[1]; clear(); add(forms[w]); click('Check'); if (fb().startsWith('✓')) good++; else say('REJECTED', w + ' ' + fb()); click('Next word'); }
  say('words accepted', good + '/24');
  click('Chart'); say('back to chart', card().slice(0, 80));
  say('pressed tabs', [...el.querySelectorAll('.w-tab')].map(b => b.textContent + '=' + b.getAttribute('aria-pressed')).join(', '));
  say('widest overflow', el.scrollWidth - el.clientWidth);
  const pre = document.createElement('pre'); pre.id = 'T'; pre.textContent = out.join('\n'); document.body.appendChild(pre);
}, 300);
</script></body>"""

t = root / "preview" / "lang-ipa-test.html"
# drop the kit's own click-everything probe so it does not press buttons first
t.write_text(page.split("<script>function zA11y")[0] + JS, encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
with tempfile.TemporaryDirectory(dir=root / "preview") as prof:
    dom = subprocess.run([edge, "--headless", "--disable-gpu", "--user-data-dir=" + prof, "--window-size=420,900",
                          "--virtual-time-budget=4000", "--dump-dom", t.as_uri()],
                         capture_output=True, timeout=90).stdout.decode("utf-8", "replace")
m = re.search(r'<pre id="T">(.*?)</pre>', dom, re.S)
print(html.unescape(m.group(1)) if m else "no result; page length %d" % len(dom))
if not m: print(re.findall(r'<pre id="E">[^<]*', dom))
t.unlink()
