// Usage: node render.js [scale]  -> skills-graphic.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1300, height: 1300 }, deviceScaleFactor: Number(process.argv[2] || 1) });
  await p.goto('file://' + path.join(__dirname, 'graphic.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await (await p.$('.slide')).screenshot({ path: path.join(__dirname, 'skills-graphic.png') });
  await b.close();
})();
