// Phone screenshots (390x844, deviceScaleFactor 2) of the core in Paper and Night -> design/scale-v7/shots/
//   node design/scale-v7/shoot-core.mjs [base]
import { createRequire } from 'module';
import path from 'path';
import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const HERE = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.argv[2] || 'http://localhost:8765/scale';
const b = await chromium.launch();
const shots = [
  ['cover', '', null],
  ['opener', '/the-gradient', null],
  ['opener-quiet', '/before-you-test-is-testing-safe', null],
  ['crisis', '/when-weighing-stops', null],
  ['tag', '/the-naming-test', async p => { await p.evaluate(() => document.querySelector('.blk-tool').scrollIntoView({ block: 'center' })); await p.click('.blk-tool .copycard'); await p.waitForTimeout(500); }],
  ['kit', '/field-card', async p => { await p.evaluate(() => document.querySelector('.kc').scrollIntoView({ block: 'start' })); }],
  ['tools-tray', '/the-gradient', async p => { await p.click('.rail [data-sheet=sh-tools]'); await p.waitForTimeout(500); }],
  ['contents-sheet', '/the-gradient', async p => { await p.click('.rail [data-sheet=sh-contents]'); await p.waitForTimeout(500); }],
  ['dial-1-rude', '', async p => { await p.evaluate(() => document.querySelector('.dial').scrollIntoView({ block: 'center' })); }],
  ['dial-4-unkind', '#unkind', async p => { await p.evaluate(() => document.querySelector('.dial').scrollIntoView({ block: 'center' })); }],
  ['dial-7-abusive', '#abusive', async p => { await p.evaluate(() => document.querySelector('.dial').scrollIntoView({ block: 'center' })); }],
  ['settings', '/the-gradient', async p => { await p.click('.o-set button'); await p.waitForTimeout(500); }],
  ['colophon', '/the-gradient', async p => { await p.evaluate(() => { const d = document.querySelector('.colo'); d.open = true; d.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300); }],
];
for (const scheme of ['light', 'dark']) {
  const name = scheme === 'light' ? 'paper' : 'night';
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: scheme, permissions: ['clipboard-read', 'clipboard-write'] });
  await ctx.route(/cloudflareinsights\.com/, r => r.abort());
  for (const [n, url, act] of shots) {
    const p = await ctx.newPage(); await p.goto(BASE + url, { waitUntil: 'load' }); await p.waitForTimeout(900);
    if (act) await act(p); await p.waitForTimeout(350);
    await p.screenshot({ path: path.join(HERE, 'shots', `${name}-${n}.png`) }); await p.close();
  }
  await ctx.close();
}
await b.close();
console.log('shots written to design/scale-v7/shots/');
