// Control de calidad del PDF: ningún contenido debe pasar del margen inferior (34 mm) ni invadir el pie.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const names = JSON.parse(fs.readFileSync(path.join(__dirname, 'muestras.json')));
  const b = await chromium.launch(); let bad = 0;
  for (const n of names) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, 'muestras', n + '.html'));
    await p.evaluate(() => document.fonts.ready);
    const res = await p.evaluate(() => {
      const mm = 96 / 25.4, out = [];
      document.querySelectorAll('.pg:not(.cover)').forEach((pg, i) => {
        const top = pg.getBoundingClientRect().top; let max = 0, who = '';
        pg.querySelectorAll('*').forEach(el => {
          if (el.closest('.run-h,.run-f')) return;
          const r = el.getBoundingClientRect(); if (!r.height) return;
          const bottom = (r.bottom - top) / mm; if (bottom > max) { max = bottom; who = el.className || el.tagName; }
        });
        out.push({ page: i + 2, bottomMm: +max.toFixed(1), limit: 263, el: String(who).slice(0, 30), fits: max <= 263 });
      });
      return out;
    });
    res.forEach(r => { if (!r.fits) bad++; console.log(n, JSON.stringify(r)); });
    await p.close();
  }
  await b.close(); console.log(bad ? 'FALLA: ' + bad + ' página(s) pasan del margen' : 'OK: todo cabe en el margen');
})();
