// HTML → PDF 16:9 (1920×1080 px). Uso: node render.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const names = JSON.parse(fs.readFileSync(path.join(__dirname, 'muestras.json'))); const b = await chromium.launch();
  for (const n of names) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, 'muestras', n + '.html'), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, 'muestras', n + '.pdf'), width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  await b.close();
})();
