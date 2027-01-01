// Renders physical-product/html/*.html to PDF and fails on clipped or overlapping text boxes.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const root = path.resolve(__dirname, '..'); const src = path.join(root, 'physical-product/html');
(async () => {
  const only = process.argv[2]; const list = process.argv[3] || 'jobs.json';
  const jobs = JSON.parse(fs.readFileSync(path.join(src, list))).filter(j => !only || only === '-' || j.html.includes(only));
  const b = await chromium.launch(); let bad = 0;
  for (const j of jobs) {
    const p = await b.newPage(); await p.goto('file://' + path.join(src, j.html)); await p.evaluate(async () => { await document.fonts.load('12px Alegreya', 'șa'); await document.fonts.load('600 12px "Cormorant Garamond"', 'șa'); await document.fonts.ready; });
    const issues = await p.evaluate(() => { const o = new Set();
      document.querySelectorAll('.tx').forEach(e => { if (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2) o.add(`${e.dataset.c}: text ${e.scrollHeight}>${e.clientHeight}px "${e.textContent.slice(0, 40)}"`); });
      for (const f of ['Alegreya', 'Cormorant Garamond']) if (!document.fonts.check(`${f[0] === 'C' ? 600 : 400} 12px "${f}"`, 'șțăîâ')) o.add('font missing ' + f); return [...o]; });
    for (const i of issues) { bad++; console.log('ISSUE', j.html, i); }
    const out = path.join(root, j.pdf); fs.mkdirSync(path.dirname(out), { recursive: true });
    await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true }); await p.close();
  }
  await b.close(); console.log(`${jobs.length} PDFs, ${bad} text issues`); process.exitCode = bad ? 1 : 0;
})();
