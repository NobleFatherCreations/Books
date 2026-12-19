// Visit every site in docs/design-catalogue/TOP-100-BENCHMARKS.md and measure what is really there.
//   node scripts/redesign/measure-benchmarks.mjs [--only 1,2,19] [--out references/benchmarks]
// Output: <out>/<nn>-<slug>/{desktop,phone}.jpg and <out>/measured.json (one record per site).
// Public pages only; screenshots are for private study, never republished.
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const args = process.argv.slice(2); const opt = (k, d) => { const i = args.indexOf('--' + k); return i > -1 ? args[i + 1] : d; };
const ROOT = new URL('../../', import.meta.url).pathname;
const out = path.resolve(ROOT, opt('out', 'references/benchmarks')); fs.mkdirSync(out, { recursive: true });
const md = fs.readFileSync(ROOT + 'docs/design-catalogue/TOP-100-BENCHMARKS.md', 'utf8');
const only = (opt('only', '') || '').split(',').filter(Boolean).map(Number);
const sites = [...md.matchAll(/^(\d+)\. \*\*(.+?)\*\* \(([^)]+)\)/gm)].map(([, n, name, dom]) => ({ n: +n, name, url: 'https://' + dom.trim(), slug: name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 30) }))
  .filter((s) => !only.length || only.includes(s.n));
// --extra "2:https://ciechanow.ski/mechanical-watch/,1:https://..." measures an inner page for a claim a homepage cannot show (stored as "<n>-page")
for (const e of (opt('extra', '') || '').split(',').filter(Boolean)) { const i = e.indexOf(':'); const n = +e.slice(0, i); const base = sites.find((x) => x.n === n) || {}; sites.push({ n: n + '-page', name: (base.name || n) + ' (inner page)', url: e.slice(i + 1), slug: (base.slug || 'x') + '-page' }); }
if (opt('extra', '')) for (let i = sites.length - 1; i >= 0; i--) if (typeof sites[i].n === 'number' && only.length === 0) sites.splice(i, 1);
const prev = fs.existsSync(out + '/measured.json') ? JSON.parse(fs.readFileSync(out + '/measured.json', 'utf8')) : {};

const MEASURE = () => {
  const lum = (c) => { if (!/^rgba?\(/.test(c || '')) return null; const m = (c || '').match(/[\d.]+/g); if (!m) return null; const [r, g, b] = m.slice(0, 3).map((v) => { v = +v / 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return +(0.2126 * r + 0.7152 * g + 0.0722 * b).toFixed(4); };
  const hex = (c) => { if (!/^rgba?\(/.test(c || '')) return c; const m = (c || '').match(/[\d.]+/g); if (!m) return c; if (m.length > 3 && +m[3] < 1) return c.replace(/\s/g, ''); return '#' + m.slice(0, 3).map((v) => (+v).toString(16).padStart(2, '0')).join('').toUpperCase(); };
  const bgAt = (el) => { for (let n = el; n; n = n.parentElement) { const c = getComputedStyle(n).backgroundColor; if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return c; } return 'rgb(255, 255, 255)'; };
  const vw = innerWidth, vh = innerHeight;
  // reading paragraph: the longest visible <p> on the first two screens
  const ps = [...document.querySelectorAll('p')].filter((p) => { const r = p.getBoundingClientRect(); return r.top < vh * 2 && r.width > 150 && p.textContent.trim().length > 80; })
    .sort((a, b) => b.textContent.length - a.textContent.length);
  let read = null;
  if (ps[0]) { const p = ps[0], cs = getComputedStyle(p); const rg = document.createRange(); rg.selectNodeContents(p);
    const tops = new Set([...rg.getClientRects()].filter((q) => q.width > 2).map((q) => Math.round(q.top))); const lines = Math.max(1, tops.size);
    const fs = parseFloat(cs.fontSize), lh = cs.lineHeight === 'normal' ? null : +(parseFloat(cs.lineHeight) / fs).toFixed(2);
    read = { font: cs.fontFamily.split(',')[0].replace(/["']/g, ''), size: fs, lineHeight: lh, charsPerLine: Math.round(p.textContent.trim().length / lines), widthPx: Math.round(p.getBoundingClientRect().width), color: hex(cs.color), bg: hex(bgAt(p)), contrast: null };
    const L1 = lum(cs.color), L2 = lum(bgAt(p)); if (L1 != null && L2 != null) read.contrast = +((Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05)).toFixed(2); }
  // surfaces: background colours of large boxes on the first screen, with luminance
  const surf = {}; for (const el of document.querySelectorAll('body, body *')) { const r = el.getBoundingClientRect(); if (r.top > vh || r.bottom < 0) continue; const a = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0)); if (a < vw * vh * 0.04) continue;
    const c = getComputedStyle(el).backgroundColor; if (!c || c === 'rgba(0, 0, 0, 0)') continue; const k = hex(c); surf[k] = Math.max(surf[k] || 0, +(a / (vw * vh)).toFixed(2)); }
  const pageBg = hex(bgAt(document.elementFromPoint(vw / 2, vh / 2) || document.body));
  const borders = {}; for (const el of [...document.querySelectorAll('body *')].slice(0, 3000)) { const c = getComputedStyle(el); if (parseFloat(c.borderTopWidth) > 0 && c.borderTopStyle !== 'none') { const k = hex(c.borderTopColor) + ' ' + c.borderTopWidth; borders[k] = (borders[k] || 0) + 1; } }
  const h = [...document.querySelectorAll('h1,h2')].find((e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < vh * 1.5; });
  const rules = []; for (const s of document.styleSheets) { try { for (const r of s.cssRules) rules.push(r.cssText); } catch (e) {} }
  const css = rules.join('\n');
  return {
    title: document.title.slice(0, 80), pageBg, pageBgLum: lum(bgAt(document.elementFromPoint(vw / 2, vh / 2) || document.body)), surfaces: surf,
    read, heading: h ? { font: getComputedStyle(h).fontFamily.split(',')[0].replace(/["']/g, ''), size: parseFloat(getComputedStyle(h).fontSize), weight: getComputedStyle(h).fontWeight, tracking: getComputedStyle(h).letterSpacing } : null,
    fonts: [...new Set([...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family.replace(/["']/g, '')))].slice(0, 8),
    borders: Object.entries(borders).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, v]) => k + ' x' + v),
    libs: { gsap: window.gsap?.version || null, scrollTrigger: !!window.ScrollTrigger, lenis: document.documentElement.classList.contains('lenis') || !!window.lenis || !!window.Lenis, three: window.THREE?.REVISION || (window.__THREE__ || null), locomotive: document.documentElement.classList.contains('has-scroll-smooth') || !!document.querySelector('[data-scroll-container]') },
    canvases: [...document.querySelectorAll('canvas')].filter((c) => c.width * c.height > 40000).length,
    css: { clampFontSizes: (css.match(/font(-size)?:\s*clamp\(/g) || []).length, oklch: (css.match(/oklch\(/g) || []).length, customProps: (css.match(/--[\w-]+:/g) || []).length },
  };
};

const b = await chromium.launch();
const res = { ...prev };
async function one(s) {
  const rec = { n: s.n, name: s.name, url: s.url, at: new Date().toISOString() };
  const dir = path.join(out, String(s.n).padStart(3, '0') + '-' + s.slug); fs.mkdirSync(dir, { recursive: true });
  for (const [pn, vp, mob] of [['desktop', { width: 1440, height: 900 }, false], ['phone', { width: 390, height: 844 }, true]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: mob, hasTouch: mob, locale: 'en-GB' });
    const p = await ctx.newPage();
    try {
      const resp = await p.goto(s.url, { timeout: 35000, waitUntil: 'domcontentloaded' });
      await p.waitForTimeout(+opt('wait', 4500));
      for (const re of [/^(reject all|reject|decline|decline all|only necessary|necessary only|deny)$/i, /^(accept all|accept|got it|i agree|ok|okay|allow all)$/i]) {
        const btn = p.getByRole('button', { name: re }).first(); if (await btn.count().catch(() => 0)) { await btn.click({ timeout: 1500 }).catch(() => {}); await p.waitForTimeout(500); break; } }
      if (pn === 'desktop') { rec.status = resp?.status() ?? null; rec.finalUrl = p.url(); Object.assign(rec, await p.evaluate(MEASURE)); }
      else rec.phone = await p.evaluate(() => { const ps = [...document.querySelectorAll('p')].filter((x) => x.textContent.trim().length > 80 && x.getBoundingClientRect().width > 150); const q = ps[0]; return q ? { bodySize: parseFloat(getComputedStyle(q).fontSize) } : {}; });
      await p.screenshot({ path: path.join(dir, pn + '.jpg'), type: 'jpeg', quality: 60 });
    } catch (e) { rec[pn + 'Error'] = String(e.message).split('\n')[0].slice(0, 160); }
    await ctx.close();
  }
  rec.reachable = !!rec.status && rec.status < 400;
  res[s.n] = rec; console.log(`${s.n} ${s.name}: ${rec.reachable ? 'ok ' + rec.status : 'NOT REACHABLE ' + (rec.status || rec.desktopError || '')}`);
}
const queue = [...sites]; await Promise.all(Array.from({ length: +opt("par", 5) }, async () => { while (queue.length) await one(queue.shift()); }));
await b.close();
fs.writeFileSync(out + '/measured.json', JSON.stringify(res, null, 1));
console.log(`measured ${sites.length}; reachable ${sites.filter((s) => res[s.n].reachable).length}`);
