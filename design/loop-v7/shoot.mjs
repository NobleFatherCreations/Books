// Screenshots + basic measurements of the built Loop at 1440, 390, 320. Usage: node design/loop-v7/shoot.mjs <base-url> <outdir>
import { createRequire } from 'module';
const require = createRequire(process.env.PWDIR + '/');
const { chromium } = require('playwright');
const base = process.argv[2], out = process.argv[3];
const pages = ['', 'where-are-you-right-now', 'variable-reward', 'if-its-happening-right-now', 'contents'];
const sizes = [[1440, 900], [390, 844], [320, 568]];
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
const res = [];
for (const scheme of ['dark', 'light']) for (const [w, h] of sizes) for (const p of pages) {
  if (scheme === 'light' && w === 320) continue;
  const ctx = await b.newContext({ viewport: { width: w, height: h }, colorScheme: scheme, deviceScaleFactor: 1 });
  const pg = await ctx.newPage(); const msgs = [];
  pg.on('console', m => { if (['error', 'warning'].includes(m.type())) msgs.push(m.type() + ': ' + m.text()); });
  pg.on('pageerror', e => msgs.push('pageerror: ' + e.message));
  const reqs = []; pg.on('request', r => { const u = r.url(); if (!u.startsWith(base) && !u.startsWith('data:')) reqs.push(u); });
  await pg.goto(`${base}/loop/${p}`, { waitUntil: 'load' }); await pg.waitForTimeout(1500);
  if (p === 'variable-reward') { await pg.evaluate(() => document.querySelector('.cad')?.scrollIntoView({ block: 'center' })); await pg.waitForTimeout(900); }
  const m = await pg.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth, ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie,
    small: [...document.querySelectorAll('a,button,summary,input')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width && r.height && cs.visibility !== 'hidden' && (r.height < 44 || r.width < 44) && !e.closest('p,li,td,h1,h2,h3,figcaption,.sr') && !e.classList.contains('skip') }).length,
    body: parseFloat(getComputedStyle(document.body).fontSize), cad: !!document.querySelector('.cad') }));
  const name = `${scheme[0]}-${p || 'index'}-${w}.png`;
  await pg.screenshot({ path: `${out}/${name}`, fullPage: false });
  res.push({ name, over: m.sw > m.iw + 1, ls: m.ls, ss: m.ss, ck: m.ck, smallTargets: m.small, body: m.body, cad: m.cad, console: msgs, external: reqs });
  await ctx.close();
}
await b.close(); console.log(JSON.stringify(res, null, 1));
