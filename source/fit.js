// Підбирає масштаб вмісту кожного слайда, щоб текст був якомога більшим і вміщався в обох мовах.
// Пише common/fit.json. Запуск: node source/fit.js [уроки…], потім python3 source/check.py --write
const {chromium} = require('playwright');
const fs = require('fs');
const path = require('path');
const FILE = path.join(__dirname, 'common/fit.json');
const LOW = 964, MAX = 1.36, MIN = 0.86;

function measure([low, max, min]) {
  const out = {};
  const slides = [...document.querySelectorAll('#stage .slide')];
  slides.forEach((s, i) => {
    const h2 = s.querySelector('h2');
    if (!s.classList.contains('nv') || !h2 || h2.parentNode !== s) return;
    let f = s.querySelector(':scope > .fit');
    if (!f) {
      f = document.createElement('div');
      f.className = 'fit';
      for (let e; (e = h2.nextElementSibling) && !e.matches('.foot,.logo');) f.appendChild(e);
      h2.after(f);
    }
    slides.forEach(x => x.classList.toggle('active', x === s));
    const k0 = s.getBoundingClientRect().width / 1920;
    let bad = '';
    const why = e => { bad = e.tagName + '.' + (e.getAttribute('class') || ''); return false; };
    const right = (h2.getBoundingClientRect().right - s.getBoundingClientRect().left) / k0 + 6;
    const ok = z => {
      f.style.zoom = z;
      const top = s.getBoundingClientRect();
      for (const e of f.querySelectorAll('*')) {
        if (e.ownerSVGElement) continue;
        const r = e.getBoundingClientRect();
        if (!r.width || !r.height) continue;
        if ((r.bottom - top.top) / k0 > low || (r.right - top.left) / k0 > right) return why(e);
        if (!/^(I|DIV)$/.test(e.tagName) && e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline') return why(e);
      }
      return true;
    };
    let z = max;
    while (z > min && !ok(z)) z = +(z - 0.02).toFixed(2);
    // не вміщається навіть зменшеним: лишаємо як є і показуємо, хто заважає
    if (z <= min) { console.log('слайд', i + 1, bad); z = 1; }
    out[i + 1] = z;
  });
  return out;
}

(async () => {
  const b = await chromium.launch();
  const all = fs.existsSync(FILE) ? JSON.parse(fs.readFileSync(FILE, 'utf8')) : {};
  const want = process.argv.slice(2).length ? process.argv.slice(2) : [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15].map(String);
  const jobs = [...want];
  await Promise.all([1, 2, 3, 4].map(async () => {
    let n;
    while ((n = jobs.shift()) !== undefined) {
      const got = [];
      for (const lang of ['uk', 'en']) {
        const p = await b.newPage({viewport: {width: 1920, height: 1080}});
        p.on('console', m => m.text().startsWith('слайд') && console.log('урок', n, lang, m.text()));
        await p.goto('file://' + path.join(__dirname, '../lessons/lesson' + n, 'deck.html') + '?static&lang=' + lang);
        await p.evaluate(() => document.fonts.ready);
        got.push(await p.evaluate(measure, [LOW, MAX, MIN]));
        await p.close();
      }
      all[n] = {};
      for (const k in got[0]) all[n][k] = Math.min(got[0][k], got[1][k]);
    }
  }));
  await b.close();
  const keys = Object.keys(all).sort((x, y) => x - y);
  fs.writeFileSync(FILE, '{\n' + keys.map(k => ' ' + JSON.stringify(k) + ': ' + JSON.stringify(all[k])).join(',\n') + '\n}\n');
})();
