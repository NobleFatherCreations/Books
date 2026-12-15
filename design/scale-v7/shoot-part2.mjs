// Phone screenshots (390x844, deviceScaleFactor 2) for part 2, Paper and Night -> design/scale-v7/shots/p2-*.png
//   node design/scale-v7/shoot-part2.mjs [base]
import { createRequire } from 'module';
import path from 'path';
import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const HERE = path.dirname(fileURLToPath(import.meta.url));
const BASE = process.argv[2] || 'http://localhost:8765/scale';
const b = await chromium.launch();
const center = sel => p => p.evaluate(s => { const e = document.querySelector(s); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - (innerHeight - r.height) / 2 - 20); }, sel);
const lens = v => async p => { await center('.slip')(p); await p.evaluate(v => { const r = document.querySelector('.slip input'); r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })); }, v); };
const shots = [
  ['lens-0', '/power-changes-the-meaning', lens(0)],
  ['lens-5', '/power-changes-the-meaning', lens(5)],
  ['lens-10', '/power-changes-the-meaning', lens(10)],
  ['lens-vocab-0', '/the-vocabulary-as-a-weapon', lens(0)],
  ['epi-before', '/what-is-evidence', async p => { await p.evaluate(() => { const e = document.querySelector('.epi'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - innerHeight + 250); }); }],
  ['epi-after', '/what-is-evidence', async p => { await p.evaluate(() => { const e = document.querySelector('.epi'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - 140); }); }],
  ['interlude', '/contents', async p => { await p.evaluate(() => { document.querySelector('#part-iii').scrollIntoView(); scrollBy(0, -12); }); }],
  ['stub-before', '/what-is-evidence', async p => { await p.evaluate(() => { document.querySelector('.next').scrollIntoView({ block: 'center' }); }); }],
  ['receipt-mid', '/the-two-errors-and-what-they-actually-cost', async p => { await p.evaluate(() => { const e = document.querySelector('.rcpt'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - 80); }); await p.waitForTimeout(150); }, true],
  ['receipt-done', '/the-two-errors-and-what-they-actually-cost', async p => { await p.evaluate(() => { const e = document.querySelector('.rcpt'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - 80); }); await p.waitForTimeout(1100); }],
  ['scene-1', '/the-gradient', async p => { await p.evaluate(() => { const e = document.querySelector('.scene-pin'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top - 20); }); }],
  ['scene-2', '/the-gradient', async p => { await p.evaluate(() => { const e = document.querySelector('.scene-pin'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.top + r.height * 0.45 - 60); }); }],
  ['scene-3', '/the-gradient', async p => { await p.evaluate(() => { const e = document.querySelector('.scene-pin'); const r = e.getBoundingClientRect(); scrollTo(0, scrollY + r.bottom - innerHeight + 90); }); }],
];
for (const scheme of ['light', 'dark']) {
  const name = scheme === 'light' ? 'paper' : 'night';
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: scheme });
  await ctx.route(/cloudflareinsights\.com/, r => r.abort());
  for (const [n, url, act, quick] of shots) {
    const p = await ctx.newPage(); await p.goto(BASE + url, { waitUntil: 'load' }); await p.waitForTimeout(700);
    await act(p); if (!quick) await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(HERE, 'shots', `p2-${name}-${n}.png`) }); await p.close();
  }
  // the stub tile in flight: tap, then look again 140 ms later (the cross-document transition is running), then the opener it lands on
  { const p = await ctx.newPage(); await p.goto(BASE + '/what-is-evidence', { waitUntil: 'load' }); await p.waitForTimeout(700);
    await p.evaluate(() => { document.querySelector('.next').scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(300);
    await p.click('a.stub'); await p.waitForTimeout(140); await p.screenshot({ path: path.join(HERE, 'shots', `p2-${name}-stub-after-tap.png`) });
    await p.waitForTimeout(900); await p.screenshot({ path: path.join(HERE, 'shots', `p2-${name}-stub-landed.png`) }); await p.close(); }
  // the cover on the smallest phone
  { const c2 = await b.newContext({ viewport: { width: 360, height: 740 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: scheme });
    await c2.route(/cloudflareinsights\.com/, r => r.abort());
    const p = await c2.newPage(); await p.goto(BASE, { waitUntil: 'load' }); await p.waitForTimeout(900); await p.screenshot({ path: path.join(HERE, 'shots', `p2-${name}-cover-360.png`) }); await c2.close(); }
  await ctx.close();
}
await b.close();
console.log('shots written to design/scale-v7/shots/p2-*');
