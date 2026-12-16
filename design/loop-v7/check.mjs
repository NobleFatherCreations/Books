// axe + behaviour checks on the built Loop. Usage: PWDIR=$(npm root -g) AXE=<path to axe.min.js> node design/loop-v7/check.mjs <base-url>
import { createRequire } from 'module';
import { readFileSync } from 'fs';
const require = createRequire(process.env.PWDIR + '/');
const { chromium } = require('playwright');
const base = process.argv[2], axeSrc = readFileSync(process.env.AXE, 'utf8');
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const pages = ['', 'where-are-you-right-now', 'variable-reward', 'if-its-happening-right-now', 'contents', 'how-a-feed-decides', 'sources'];
const out = { axe: [], behave: {} };
for (const [w, h] of [[1440, 900], [390, 844]]) for (const mode of ['instrument', 'paper', 'paper-large']) for (const p of pages) {
  const ctx = await b.newContext({ viewport: { width: w, height: h }, colorScheme: 'dark' });
  const pg = await ctx.newPage();
  await pg.goto(`${base}/loop/${p}`, { waitUntil: 'load' });
  if (mode !== 'instrument') await pg.evaluate(() => document.documentElement.setAttribute('data-surface', 'paper'));
  if (mode === 'paper-large') await pg.evaluate(() => document.documentElement.setAttribute('data-scale', 'large'));
  await pg.waitForTimeout(300);
  await pg.evaluate(axeSrc);
  const r = await pg.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, ex: v.nodes[0].target.join(' ') + ' | ' + (v.nodes[0].any[0]?.message || '').slice(0, 110) })));
  if (r.length) out.axe.push({ page: p || 'index', w, mode, r });
  await ctx.close();
}
// behaviour
{
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'dark' });
  const pg = await ctx.newPage(); let bytes = 0; const reqs = [];
  pg.on('response', async r => { try { const buf = await r.body(); if (r.url().startsWith(base)) bytes += buf.length; } catch {} });
  await pg.addInitScript(() => { window.__cls = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value }).observe({ type: 'layout-shift', buffered: true }) });
  await pg.goto(`${base}/loop/`, { waitUntil: 'networkidle' });
  out.behave.indexBytesSameOrigin = bytes;
  out.behave.cls = await pg.evaluate(() => window.__cls);
  const r0 = await pg.evaluate(() => getComputedStyle(document.querySelector('.loopdiag')).getPropertyValue('--rot'));
  await pg.mouse.wheel(0, 600); await pg.waitForTimeout(250);
  const r1 = await pg.evaluate(() => document.querySelector('.loopdiag').style.getPropertyValue('--rot'));
  await pg.waitForTimeout(2500);
  const r2a = await pg.evaluate(() => document.querySelector('.loopdiag').style.getPropertyValue('--rot')); await pg.waitForTimeout(500);
  const r2b = await pg.evaluate(() => document.querySelector('.loopdiag').style.getPropertyValue('--rot'));
  out.behave.rotation = { before: r0, afterScroll: r1, restingStable: r2a === r2b };
  // paper toggle
  await pg.evaluate(() => scrollTo(0, 0)); await pg.click('summary:has-text("Display")'); await pg.click('button.sw:has-text("Paper")');
  out.behave.surfaceAfterPaperClick = await pg.evaluate(() => document.documentElement.getAttribute('data-surface'));
  await pg.click('button.sw:has-text("Large text")');
  out.behave.bodyPxLarge = await pg.evaluate(() => getComputedStyle(document.body).fontSize);
  await pg.click('button.sw:has-text("Calm")');
  out.behave.calm = await pg.evaluate(() => document.documentElement.hasAttribute('data-calm'));
  out.behave.storage = await pg.evaluate(() => [localStorage.length, sessionStorage.length, document.cookie]);
  await ctx.close();
}
{ // cadence toggle + first chapter drop cap + reduced motion
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'dark', reducedMotion: 'reduce' });
  const pg = await ctx.newPage();
  await pg.goto(`${base}/loop/variable-reward`, { waitUntil: 'load' });
  await pg.click('.cad .lt-btn.b'); await pg.waitForTimeout(300);
  out.behave.cadence = await pg.evaluate(() => ({ m: document.querySelector('.cad').dataset.m, pressed: [...document.querySelectorAll('.cad .lt-btn')].map(x => x.getAttribute('aria-pressed')), rd: document.querySelector('.cad .rd').textContent }));
  await pg.locator('.cad').scrollIntoViewIfNeeded(); await pg.screenshot({ path: 'design/loop-v7/shots/d-cadence-variable-1440.png', clip: { x: 380, y: 0, width: 680, height: 900 } });
  await pg.goto(`${base}/loop/where-are-you-right-now`, { waitUntil: 'load' });
  out.behave.dropcap = await pg.evaluate(() => { const p = document.querySelector('main>article.first>p'); return p ? { text: p.textContent.slice(0, 40), float: getComputedStyle(p, '::first-letter').float } : null });
  out.behave.h1AnimReduced = await pg.evaluate(() => getComputedStyle(document.querySelector('h1')).animationName);
  await ctx.close();
}
await b.close(); console.log(JSON.stringify(out, null, 1));
