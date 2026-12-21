// Control de calidad de presentaciones: área segura 89 px, texto ≥ 21 px efectivos, ≤ 45 palabras y ≤ 5 ítems de lista por diapositiva.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const names = JSON.parse(fs.readFileSync(path.join(__dirname, 'muestras.json'))); const b = await chromium.launch(); let bad = 0;
  for (const n of names) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + path.join(__dirname, 'muestras', n + '.html')); await p.evaluate(() => document.fonts.ready);
    const res = await p.evaluate(() => {
      const out = [];
      document.querySelectorAll('.sl').forEach((sl, i) => {
        const o = sl.getBoundingClientRect(), issues = []; let words = 0, minFs = 999, minEl = '';
        sl.querySelectorAll('*').forEach(el => {
          if (el.closest('.deco') || el.classList.contains('deco')) return;
          const r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
          const hasText = [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
          if (!sl.classList.contains('cover')) {
            if (r.left - o.left < 88 || o.right - r.right < 88 || r.top - o.top < 88 || o.bottom - r.bottom < 88) {
              if (!el.closest('.s-foot')) issues.push('fuera de área segura: ' + ((el.className.baseVal ?? el.className) || el.tagName));
            }
          }
          if (hasText && !el.closest('.s-foot')) {
            words += el.textContent.trim().split(/\s+/).length;
            let fs = parseFloat(getComputedStyle(el).fontSize);
            if (el instanceof SVGElement) { const svg = el.ownerSVGElement; const vb = svg.viewBox.baseVal.width; fs = fs * svg.getBoundingClientRect().width / vb; }
            else if (el.offsetWidth) fs = fs * r.width / el.offsetWidth;
            if (fs < minFs) { minFs = fs; minEl = el.className || el.tagName; }
          }
        });
        const li = sl.querySelectorAll('.s-list li').length; if (li > 5) issues.push('más de 5 ítems');
        if (words > 45 && !sl.classList.contains('cover')) issues.push('palabras ' + words);
        if (minFs < 20.9) issues.push('texto de ' + minFs.toFixed(1) + ' px en ' + minEl);
        out.push({ slide: i + 1, words, minFs: +minFs.toFixed(1), issues: [...new Set(issues)] });
      }); return out;
    });
    res.forEach(r => { if (r.issues.length) bad++; console.log(n, JSON.stringify(r)); });
    await p.close();
  }
  await b.close(); console.log(bad ? 'FALLA: ' + bad + ' diapositiva(s) con problemas' : 'OK: todas cumplen');
})();
