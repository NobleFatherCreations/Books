#!/usr/bin/env node
// Photographs and measures a build for the redesign ledger (scripts/redesign/rd.py verify). Never call it by hand
// for a claim: rd.py ties its output to the hash of the build.
// No web server: files are handed to the browser by route interception, so there is no server to die between turns.
//   modes  build       every page x (phone light, phone dark, desktop light) + reduced motion + 320 px + scripts off;
//                      floors -> measures.json {fails, summary, sheets}; exit 1 on any fail
//          before      same pictures of what exists now, no floors
//          directions  a/ b/ c/ comps: pictures, sheet.jpg for the owner, distinct.json (are they really different?)
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const launch = () => chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
if (process.argv[2] === '--probe') { const b = await launch(); await b.close(); console.log('browser ok'); process.exit(0); }
const C = JSON.parse(process.argv[2]); const ROOT = C.root; const OUT = C.out; const HOST = 'http://rd.local';
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css', js: 'text/javascript', json: 'application/json', svg: 'image/svg+xml', webp: 'image/webp', avif: 'image/avif', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', woff2: 'font/woff2', ttf: 'font/ttf', mp3: 'audio/mpeg', xml: 'application/xml', txt: 'text/plain', ico: 'image/x-icon' };
const siteDir = C.mode === 'directions' ? OUT : path.join(ROOT, C.site); const base = C.mode === 'directions' ? '' : C.base;

function resolve(urlPath) {            // url path -> file, the way the live host would
  let p = decodeURIComponent(urlPath.split('?')[0].split('#')[0]);
  const tryf = (f) => { for (const c of [f, f + '.html', path.join(f, 'index.html')]) if (fs.existsSync(c) && fs.statSync(c).isFile()) return c; return null; };
  if (base && (p === base || p.startsWith(base + '/'))) return tryf(path.join(siteDir, p.slice(base.length) || 'index.html'));
  if (!base) return tryf(path.join(siteDir, p));
  return tryf(path.join(ROOT, 'hub', p)) || (p === '/' ? path.join(ROOT, 'hub/catalogue-redesign.html') : null);
}
async function wire(ctx, log) {
  await ctx.route('**/*', (route) => {
    const u = new URL(route.request().url());
    if (u.protocol === 'data:' || u.protocol === 'blob:') return route.continue();
    if (u.origin !== HOST) { if (!/cloudflareinsights\.com/.test(u.host)) log.external.add(u.origin); return route.abort(); }
    const f = resolve(u.pathname);
    if (!f) { if (base && u.pathname.startsWith(base)) log.missing.add(u.pathname); return route.fulfill({ status: 404, body: '' }); }
    const body = fs.readFileSync(f); log.bytes += body.length;
    route.fulfill({ status: 200, body, contentType: TYPES[path.extname(f).slice(1)] || 'application/octet-stream' });
  });
}
const url = (page) => HOST + base + '/' + (page === 'index.html' && base ? '' : page.replace(/\.html$/, base ? '' : '.html'));
const PROFILES = {
  'phone-light': { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: 'light' },
  'phone-dark': { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: 'dark' },
  'desk-light': { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1, colorScheme: 'light' },
  'phone-reduced': { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, colorScheme: 'light', reducedMotion: 'reduce' },
};
async function sheet(b, shots, file, scale, labels) {   // several pictures side by side in one image
  const p = await b.newPage({ viewport: { width: 800, height: 600 } });
  const html = `<body style="margin:0;background:#777;display:inline-flex;gap:10px;padding:10px;align-items:flex-start">` + shots.map((s, i) =>
    `<figure style="margin:0">${labels ? `<figcaption style="font:700 26px system-ui;color:#fff;padding:0 0 6px">${labels[i]}</figcaption>` : ''}<img src="data:image/jpeg;base64,${s.toString('base64')}" style="display:block;zoom:${scale}"></figure>`).join('') + '</body>';
  await p.setContent(html); await p.waitForTimeout(150);
  const box = await p.evaluate(() => { const r = document.body.getBoundingClientRect(); return [Math.ceil(r.width), Math.ceil(r.height)]; });
  await p.setViewportSize({ width: box[0], height: box[1] });
  await p.screenshot({ path: file, type: 'jpeg', quality: 80 }); await p.close();
}
async function stops(p, n) {
  const H = await p.evaluate(() => Math.max(0, document.documentElement.scrollHeight - innerHeight));
  const out = [];
  for (let i = 0; i < n; i++) {
    const y = n === 1 ? 0 : Math.round(H * i / (n - 1));
    await p.evaluate((v) => scrollTo({ top: v, behavior: 'instant' }), y); await p.waitForTimeout(450);
    out.push(await p.screenshot({ type: 'jpeg', quality: 82 }));
    if (H === 0) break;
  }
  await p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' }));
  return out;
}
const MEASURE = (minText) => {          // runs in the page
  const vis = (e) => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const hiddenUp = (e) => { for (let n = e; n && n !== document.documentElement; n = n.parentElement) { const s = getComputedStyle(n); if (s.display === 'none' || s.visibility === 'hidden' || n.hidden || (n.tagName === 'DETAILS' && !n.open && e !== n && !(e.closest('summary') && e.closest('summary').parentElement === n)) || n.getAttribute('aria-hidden') === 'true') return true; } return false; };
  const name = (e) => (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/)[0] : '') + ' "' + (e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 28) + '"');
  const lum = (c) => { const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
  const rgba = (s) => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[, /]+/).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const over = (f, bk) => f.slice(0, 3).map((v, i) => v * f[3] + bk[i] * (1 - f[3]));
  const bgOf = (e) => {                 // the solid colour behind an element; null when an image or gradient is behind it
    const layers = [];
    for (let n = e; n; n = n.parentElement) { const s = getComputedStyle(n); if (s.backgroundImage !== 'none') return null; const c = rgba(s.backgroundColor); if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; } }
    let bk = [255, 255, 255]; const root = rgba(getComputedStyle(document.documentElement).backgroundColor); if (root && root[3] > 0) bk = root.slice(0, 3);
    for (const c of layers.reverse()) bk = over(c, bk); return bk;
  };
  const taps = [], small = [], contrast = [], stuck = [];
  for (const e of document.querySelectorAll('a,button,input,select,textarea,summary,[role=button],[tabindex]:not([tabindex="-1"])')) {
    if (!vis(e) || hiddenUp(e) || e.disabled) continue;
    const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    const inline = e.tagName === 'A' && s.display.startsWith('inline') && e.parentElement && /^(P|LI|SPAN|EM|STRONG|TD|DD|FIGCAPTION|CITE|SMALL|BLOCKQUOTE)$/.test(e.parentElement.tagName) && e.parentElement.innerText.trim().length > e.innerText.trim().length + 12;
    if (inline) continue;               // links inside a sentence are exempt (WCAG 2.5.8)
    let w = r.width, h = r.height; const a = getComputedStyle(e, '::after'), bf = getComputedStyle(e, '::before');
    for (const ps of [a, bf]) if (ps.content !== 'none' && ps.position === 'absolute') { w = Math.max(w, parseFloat(ps.width) || 0); h = Math.max(h, parseFloat(ps.height) || 0); }
    if (w < 43.5 || h < 43.5) taps.push(name(e) + ` ${Math.round(w)}x${Math.round(h)}`);
  }
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); const seen = new Set();
  for (let t; (t = tw.nextNode());) {
    const e = t.parentElement; if (!t.nodeValue.trim() || seen.has(e) || !vis(e) || hiddenUp(e) || /^(SCRIPT|STYLE|NOSCRIPT)$/.test(e.tagName)) continue; seen.add(e);
    const s = getComputedStyle(e); const fs = parseFloat(s.fontSize);
    if (fs < minText) small.push(name(e) + ` ${fs}px`);
    let op = 1; for (let n = e; n; n = n.parentElement) op *= parseFloat(getComputedStyle(n).opacity);
    if (op < 0.1) { stuck.push(name(e)); continue; }
    const fg = rgba(s.color), bk = bgOf(e); if (!fg || !bk) continue;
    const f = over([fg[0], fg[1], fg[2], fg[3] * op], bk); const L1 = lum(f), L2 = lum(bk); const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const big = fs >= 24 || (fs >= 18.66 && parseInt(s.fontWeight) >= 700);
    if (ratio < (big ? 3 : 4.5) - 0.01) contrast.push(name(e) + ` ${ratio.toFixed(2)}:1`);
  }
  const running = document.getAnimations().filter((a) => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity).length;
  return { taps, small, contrast, stuck, running, overflow: document.documentElement.scrollWidth > innerWidth + 1,
    storage: localStorage.length + sessionStorage.length + (document.cookie ? 1 : 0), text: document.body.innerText.replace(/\s+/g, ' ').length,
    links: [...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')).filter((h) => h.startsWith('/')) };
};
const b = await launch();
const fails = [], sheets = [], summary = {};
const short = (a, n = 5) => a.slice(0, n).join('; ') + (a.length > n ? ` (+${a.length - n} more)` : '');

if (C.mode === 'directions') {
  const info = {}; const rows = { index: [], chapter: [] };
  for (const k of ['a', 'b', 'c']) {
    fs.mkdirSync(path.join(OUT, 'shots'), { recursive: true });
    for (const pg of ['index', 'chapter']) {
      for (const [pre, prof, n] of [['phone', 'phone-light', 2], ['desk', 'desk-light', 1]]) {
        const log = { external: new Set(), missing: new Set(), bytes: 0 }; const ctx = await b.newContext(PROFILES[prof]); await wire(ctx, log);
        const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
        const r = await p.goto(`${HOST}/${k}/${pg}.html`, { waitUntil: 'load' }).catch(() => null);
        if (!r || r.status() !== 200) { fails.push(`${k}/${pg}.html does not load`); await ctx.close(); continue; }
        await p.waitForTimeout(900);
        const s = await stops(p, n); s.forEach((buf, i) => fs.writeFileSync(path.join(OUT, 'shots', `${k}-${pre}-${pg}${i ? '-' + i : ''}.jpg`), buf));
        if (pre === 'phone') {
          rows[pg].push(s[0]);
          if (pg === 'index') info[k] = await p.evaluate(() => { const h = document.querySelector('h1') || document.body; const para = document.querySelector('p') || document.body; return { ground: getComputedStyle(document.body).backgroundColor === 'rgba(0, 0, 0, 0)' ? getComputedStyle(document.documentElement).backgroundColor : getComputedStyle(document.body).backgroundColor, display: getComputedStyle(h).fontFamily.split(',')[0].replace(/["']/g, '').trim(), reading: getComputedStyle(para).fontFamily.split(',')[0].replace(/["']/g, '').trim(), shape: [...document.body.children].filter((e) => !/SCRIPT|STYLE/.test(e.tagName)).map((e) => e.tagName.toLowerCase() + '.' + (e.className || '').toString().split(' ')[0]).join(' > ') }; });
          if (errs.length) fails.push(`${k}/${pg}: script error: ${errs[0]}`);
          if (log.external.size) fails.push(`${k}/${pg}: asks another server for ${[...log.external].join(', ')}`);
        }
        await ctx.close();
      }
    }
  }
  const lab = (s) => { const m = s.match(/[\d.]+/g).map(Number); let [r, g, bl] = m.map((v) => { v /= 255; return v > 0.04045 ? ((v + 0.055) / 1.055) ** 2.4 : v / 12.92; }); let x = (r * 0.4124 + g * 0.3576 + bl * 0.1805) / 0.95047, y = r * 0.2126 + g * 0.7152 + bl * 0.0722, z = (r * 0.0193 + g * 0.1192 + bl * 0.9505) / 1.08883; const f = (t) => t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116; return [116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))]; };
  const dE = (p, q) => Math.hypot(...lab(p).map((v, i) => v - lab(q)[i]));
  const ks = Object.keys(info); const pairs = {};
  for (let i = 0; i < ks.length; i++) for (let j = i + 1; j < ks.length; j++) {
    const [x, y] = [info[ks[i]], info[ks[j]]]; const d = dE(x.ground, y.ground); pairs[ks[i] + ks[j]] = +d.toFixed(1);
    if (x.display === y.display) fails.push(`${ks[i]} and ${ks[j]} use the same display face (${x.display})`);
    if (d < 8) fails.push(`${ks[i]} and ${ks[j]} sit on nearly the same ground colour (difference ${d.toFixed(1)}, need 8+)`);
    if (x.shape === y.shape) fails.push(`${ks[i]} and ${ks[j]} have the same page skeleton (${x.shape.slice(0, 60)}): that is one layout recoloured`);
  }
  const sib = {};
  for (const s of C.siblings) {       // the neighbouring sites this one must not be mistaken for
    const f = path.join(ROOT, s, 'index.html'); if (!fs.existsSync(f)) continue;
    const ctx = await b.newContext(PROFILES['phone-light']); const p = await ctx.newPage(); await p.route('**/*', (r) => r.request().url().startsWith('file:') ? r.continue() : r.abort());
    await p.goto('file://' + f).catch(() => {}); sib[s] = await p.evaluate(() => { const c = getComputedStyle(document.body).backgroundColor; return c === 'rgba(0, 0, 0, 0)' ? getComputedStyle(document.documentElement).backgroundColor : c; }).catch(() => null); await ctx.close();
    for (const k of ks) if (sib[s] && /\d/.test(sib[s]) && dE(info[k].ground, sib[s]) < 6) fails.push(`${k} sits on the same ground as ${s} (difference ${dE(info[k].ground, sib[s]).toFixed(1)}, need 6+)`);
  }
  if (rows.index.length === 3) await sheet(b, [...rows.index, ...rows.chapter], path.join(OUT, 'sheet.jpg'), 0.5, ['A  first screen', 'B  first screen', 'C  first screen', 'A  a chapter', 'B  a chapter', 'C  a chapter']);
  fs.writeFileSync(path.join(OUT, 'distinct.json'), JSON.stringify({ info, groundDifference: pairs, siblings: sib, fails }, null, 1));
  console.log(JSON.stringify({ info, groundDifference: pairs, fails }, null, 1)); await b.close(); process.exit(fails.length ? 1 : 0);
}

const per = {};
for (const page of C.pages) {
  const tag = page.replace(/\.html$/, '').replace(/[^\w-]/g, '_'); per[tag] = {};
  for (const prof of ['phone-light', 'phone-dark', 'desk-light', ...(page === C.pages[0] || C.pages.indexOf(page) === 1 ? ['phone-reduced'] : [])]) {
    const log = { external: new Set(), missing: new Set(), bytes: 0 }; const ctx = await b.newContext(PROFILES[prof]); await wire(ctx, log);
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error' && !/ERR_FAILED|404|net::/.test(m.text())) errs.push(m.text()); });
    await p.addInitScript(() => { window.__cls = 0; try { new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true }); } catch (e) {} });
    const r = await p.goto(url(page), { waitUntil: 'load' }).catch(() => null);
    if (!r || r.status() !== 200) { fails.push(`${page} does not load (${prof})`); await ctx.close(); continue; }
    await p.waitForTimeout(1000); const firstBytes = log.bytes;
    const shots = await stops(p, prof === 'desk-light' ? 2 : prof === 'phone-reduced' ? 2 : 4);
    const file = `${tag}--${prof}.jpg`; await sheet(b, shots, path.join(OUT, file), prof === 'desk-light' ? 0.6 : 0.75); sheets.push(file);
    const m = await p.evaluate(MEASURE, C.min_text); const cls = await p.evaluate(() => window.__cls);
    const where = `${page} (${prof})`;
    if (errs.length) fails.push(`${where}: ${errs.length} script/console error(s): ${errs[0].slice(0, 140)}`);
    if (log.external.size) fails.push(`${where}: asks another server for ${[...log.external].join(', ')}`);
    if (log.missing.size) fails.push(`${where}: ${log.missing.size} missing file(s): ${short([...log.missing], 3)}`);
    if (m.overflow) fails.push(`${where}: the page scrolls sideways`);
    if (m.storage) fails.push(`${where}: something was stored in the browser`);
    if (m.contrast.length) fails.push(`${where}: ${m.contrast.length} text(s) under AA contrast: ${short(m.contrast, 4)}`);
    if (m.stuck.length) fails.push(`${where}: ${m.stuck.length} text(s) invisible (opacity 0): ${short(m.stuck, 3)}`);
    if (prof === 'phone-light') {
      if (m.taps.length) fails.push(`${where}: ${m.taps.length} tap target(s) under 44 px: ${short(m.taps, 4)}`);
      if (m.small.length) fails.push(`${where}: ${m.small.length} text(s) under ${C.min_text} px: ${short(m.small, 4)}`);
      if (cls > 0.05) fails.push(`${where}: layout shift ${cls.toFixed(3)} (limit 0.05)`);
      if (firstBytes / 1024 > C.budget_kb) fails.push(`${where}: first load ${Math.round(firstBytes / 1024)} KB (budget ${C.budget_kb} KB)`);
      const dead = [...new Set(m.links)].filter((h) => base && (h === base || h.startsWith(base + '/')) && !resolve(h));
      if (dead.length) fails.push(`${where}: ${dead.length} dead link(s) inside the site: ${short(dead, 3)}`);
      per[tag] = { kb: Math.round(firstBytes / 1024), cls: +cls.toFixed(3), text: m.text };
    }
    if (prof === 'phone-reduced' && m.running) fails.push(`${where}: ${m.running} animation(s) still run on their own under reduced motion`);
    await ctx.close();
  }
  { // 320 px: nothing scrolls sideways
    const ctx = await b.newContext({ viewport: { width: 320, height: 568 }, isMobile: true, hasTouch: true }); await wire(ctx, { external: new Set(), missing: new Set(), bytes: 0 });
    const p = await ctx.newPage(); await p.goto(url(page), { waitUntil: 'load' }).catch(() => {}); await p.waitForTimeout(400);
    if (await p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1).catch(() => false)) fails.push(`${page}: scrolls sideways at 320 px`); await ctx.close();
  }
  { // scripts off: every word is still there
    const ctx = await b.newContext({ ...PROFILES['phone-light'], javaScriptEnabled: false }); await wire(ctx, { external: new Set(), missing: new Set(), bytes: 0 });
    const p = await ctx.newPage(); await p.goto(url(page), { waitUntil: 'load' }).catch(() => {});
    const t = await p.evaluate(() => document.body.innerText.replace(/\s+/g, ' ').length).catch(() => 0);
    if (per[tag].text && t < per[tag].text * 0.85) fails.push(`${page}: with scripts off only ${Math.round(100 * t / per[tag].text)}% of the words show`); await ctx.close();
  }
}
await b.close();
summary['pages checked'] = C.pages.join(', ');
summary['views'] = 'phone 390 light and dark, desktop 1440, reduced motion, 320 px, scripts off';
summary['first load (KB)'] = Object.entries(per).map(([k, v]) => `${k} ${v.kb}`).join(', ');
summary['layout shift'] = Object.entries(per).map(([k, v]) => `${k} ${v.cls}`).join(', ');
summary['floors'] = fails.length ? `${fails.length} FAILED` : 'all passed: no errors, no outside requests, no missing files, no sideways scroll, nothing stored, AA contrast, 44 px targets, text size, layout shift, dead links, words present with scripts off';
if (C.mode === 'build') fs.writeFileSync(path.join(OUT, 'measures.json'), JSON.stringify({ sha: C.sha, at: new Date().toISOString(), fails, summary, sheets, per }, null, 1));
console.log(fails.length ? 'FLOORS FAILED:\n - ' + fails.join('\n - ') : 'floors passed'); console.log(`${sheets.length} sheets in ${path.relative(ROOT, OUT)}/ : open every one with the Read tool before any claim`);
process.exit(C.mode === 'build' && fails.length ? 1 : 0);
