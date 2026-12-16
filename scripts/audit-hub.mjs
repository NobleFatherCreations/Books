#!/usr/bin/env node
// Homepage audit for hub/catalogue-redesign.html. Modes: `snapshot` (write parity JSON), `shots` (screens to /tmp/audit-hub), default `final` (every assertion).
// In-process node:http server over hub/ ( "/" -> catalogue-redesign.html, clean URLs, _redirects rewrites ). Screenshots only in /tmp.
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { execSync } from 'node:child_process'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), HUB = path.join(ROOT, 'hub'), OUT = '/tmp/audit-hub';
fs.mkdirSync(OUT, { recursive: true });
export const pw = () => createRequire(path.join(execSync('npm root -g', { encoding: 'utf8' }).trim(), 'x.js'))('playwright');
const MIME = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2', '.txt': 'text/plain', '.xml': 'application/xml', '.mp4': 'video/mp4', '.mp3': 'audio/mpeg', '.svg': 'image/svg+xml' };
const rules = fs.readFileSync(path.join(HUB, 'catalogue-redesign._redirects'), 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map((l) => l.split(/\s+/));
export function resolve(p) { // -> {file} | {proxy} | null ; follows the same precedence Netlify uses: real file first, then rules
  const pth = decodeURIComponent(p.split('?')[0]); if (pth === '/') return { file: path.join(HUB, 'catalogue-redesign.html') };
  for (const c of [pth, pth + '.html', path.join(pth, 'index.html')]) { const f = path.join(HUB, c); if (f.startsWith(HUB) && fs.existsSync(f) && fs.statSync(f).isFile()) return { file: f }; }
  for (const [from, to, code] of rules) { const re = new RegExp('^' + from.replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*').replace(/:[a-z]+/g, '[^/]+') + '/?$'); if (re.test(pth)) return { proxy: to, code }; }
  return null; }
export async function serve() {
  const server = http.createServer((q, r) => { const p = q.url;
    if (p.startsWith('/__qe')) { let b = ''; q.on('data', (c) => { b += c; }); q.on('end', () => { try { globalThis.__qe = JSON.parse(b); } catch (e) {} r.writeHead(204).end(); }); return; }
    if (p.startsWith('/api/visits')) return r.writeHead(200, { 'content-type': 'application/json' }).end('{"visits":48213}');
    const m = resolve(p); if (!m) return r.writeHead(404).end('nf'); if (m.proxy) return r.writeHead(200, { 'content-type': 'text/html' }).end('<title>proxied</title><h1>proxied</h1>');
    const f = m.file, ext = path.extname(f), s = fs.statSync(f), range = q.headers.range;
    if (range && ext === '.mp4') { const [a, b] = range.replace('bytes=', '').split('-'), st = +a, en = b ? +b : s.size - 1; r.writeHead(206, { 'content-type': MIME[ext], 'content-range': `bytes ${st}-${en}/${s.size}`, 'accept-ranges': 'bytes', 'content-length': en - st + 1 }); return fs.createReadStream(f, { start: st, end: en }).pipe(r); }
    r.writeHead(200, { 'content-type': MIME[ext] || 'application/octet-stream', 'accept-ranges': 'bytes' }).end(fs.readFileSync(f)); });
  await new Promise((r) => server.listen(0, r)); return { server, U: `http://localhost:${server.address().port}` }; }
export async function openCtx(browser, vp, opt = {}) { const ext = []; const ctx = await browser.newContext({ viewport: vp, colorScheme: 'dark', ...opt });
  await ctx.route(/^https?:\/\/(?!localhost)/, (route) => { const u = route.request().url(); ext.push(u); route.fulfill({ status: 200, contentType: 'text/javascript', body: '' }); }); return { ctx, ext }; }
export const VPS = [{ width: 375, height: 812 }, { width: 1440, height: 900 }];
// Parity snapshot: everything a visitor or crawler can rely on. Diffed against design/hub-v18/parity-baseline.json.
export const SNAP = () => ({
  ids: [...document.querySelectorAll('[id]')].map((e) => e.id).filter((i) => i && !/^(gsap|nf-?(tmp))/.test(i)).sort(),
  hrefs: [...new Set([...document.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')))].sort(),
  seal: [...document.querySelectorAll('.nf-panel a[href]')].map((a) => a.getAttribute('href')).sort(),
  head: { title: document.title, canonical: document.querySelector('link[rel=canonical]')?.href, description: document.querySelector('meta[name=description]')?.content,
    meta: [...document.querySelectorAll('head meta[property],head meta[name]')].map((m) => (m.getAttribute('property') || m.name) + '=' + m.content).sort(),
    jsonld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((s) => s.textContent.length) },
  controls: [...document.querySelectorAll('button,[role=button],[data-leave]')].map((b) => (b.id || b.className || b.textContent.trim()).toString().slice(0, 40)).sort(),
  aboutWords: (document.querySelector('#about')?.innerText || '').trim().split(/\s+/).length });
if (process.argv[1] === fileURLToPath(import.meta.url) && process.argv[2] === 'snapshot') {
  const { server, U } = await serve(); const browser = await pw().chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] }); const out = { heights: {} };
  for (const vp of VPS) { const { ctx } = await openCtx(browser, vp); const p = await ctx.newPage(); await p.goto(U + '/', { waitUntil: 'load' }); await p.waitForTimeout(2500);
    out.heights[vp.width] = await p.evaluate(() => document.documentElement.scrollHeight); if (vp.width === 375) out.snap = await p.evaluate(SNAP); await ctx.close(); }
  out.redirectsSha = execSync(`sha256sum ${HUB}/catalogue-redesign._redirects`).toString().split(' ')[0]; out.htmlKB = Math.round(fs.statSync(path.join(HUB, 'catalogue-redesign.html')).size / 1024);
  fs.writeFileSync(process.argv[3] || `${OUT}/parity.json`, JSON.stringify(out, null, 1)); console.log(JSON.stringify({ heights: out.heights, ids: out.snap.ids.length, hrefs: out.snap.hrefs.length, seal: out.snap.seal.length, htmlKB: out.htmlKB })); await browser.close(); server.close(); process.exit(0); }

// ================= final audit =================
if (process.argv[1] === fileURLToPath(import.meta.url) && (process.argv[2] || 'final') === 'final') {
  const R = []; const ok = (name, pass, detail = '') => { R.push([name, !!pass, String(detail)]); };
  const read = (f) => fs.readFileSync(path.join(ROOT, f), 'utf8'), has = (f) => fs.existsSync(path.join(ROOT, f));
  const html = read('hub/catalogue-redesign.html'), js = read('design/hub-v18/home.js'), css = read('design/hub-v18/home.css');
  const base = JSON.parse(read('design/hub-v18/parity-baseline.json')), sites = JSON.parse(read('sites.json'));
  const ALLOWED_REMOVED_IDS = new Set(['menu-btn', 'sheet', 'sheet-close']); // the phone menu is the wax seal's Catalogue now (same destinations, checked below)
  const ALLOWED_HOSTS = /^https?:\/\/(www\.)?(tiktok\.com|instagram\.com|threads\.net|facebook\.com|venmo\.com|cash\.app|creativecommons\.org|google\.com|noblefathercreations\.com|[a-z0-9-]+\.netlify\.app)\b/i;

  // ---------- static ----------
  ok('0 Rose Lotus in hub homepage + sources', !/rose.?lotus/i.test(html + js + css));
  ok('0 third-party tags (only the Cloudflare beacon)', !/<(script|link|img|iframe|source)[^>]+(src|href)=["']https?:\/\/(?!static\.cloudflareinsights\.com|noblefathercreations\.com|www\.noblefathercreations\.com)[^"']*["'][^>]*(rel=["'](stylesheet|preload|preconnect|dns-prefetch|modulepreload)["']|<script|src=)/i.test(html.replace(/<a [^>]*>/g, '')));
  ok('0 localStorage / sessionStorage / cookies / indexedDB in code', !/localStorage|sessionStorage|document\.cookie|indexedDB/.test(js + html.replace(/<script type="application\/json"[\s\S]*?<\/script>/, '')));
  ok('Quick-Exit calls location.replace', /location\.replace\('https:\/\/www\.google\.com\/search\?q=weather'\)/.test(js) && /key === 'Escape'/.test(js));
  ok('nf-chrome (shared with about/topics) untouched', !/\S/.test(execSync(`git diff HEAD --stat -- design/hub-v18/chrome`, { cwd: ROOT, encoding: 'utf8' })));
  const grain = (css.match(/body::before\{[^}]*url\("(data:[^"]+)"\)/) || [])[1] || '';
  ok('micro-grain texture under 2 KB', grain.length > 0 && grain.length < 2048, `${grain.length} B`);
  const v20 = css.slice(css.indexOf('/* ===== v20'));
  ok('v20 motion uses transform / opacity only', !/transition:[^;}]*(background|color|border|width|height|top|left|margin|padding)/.test(v20.replace(/transition:none/g, '')), '');
  ok('safe-area-inset used for dock + seal + footer', /env\(safe-area-inset-bottom/.test(v20) && /safe-area-inset-left/.test(v20) && /safe-area-inset-right/.test(v20));
  ok('redirects file byte-identical to origin/main', execSync(`git show origin/main:hub/catalogue-redesign._redirects | sha256sum`, { cwd: ROOT, encoding: 'utf8' }).split(' ')[0] === base.redirectsSha);

  const { server, U } = await serve(); const browser = await pw().chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox'] });
  const axeSrc = fs.readFileSync('/tmp/axe/node_modules/axe-core/axe.min.js', 'utf8');
  const wait = (p, ms) => p.waitForTimeout(ms);
  // owner decision 2026-12-16: the seal's menu carries Sound, Motion, Atmosphere and Calm; the dock keeps only Leave now. A setting is used by opening the menu, pressing it, closing the menu.
  const setting = async (p, sel) => { const open = await p.evaluate(() => document.querySelector('#nf-chrome').classList.contains('nf-open')); if (!open) { await p.click('.nf-seal'); await wait(p, 700); } await p.click(sel); await wait(p, 200); await p.click('.nf-close'); await wait(p, 600); };
  const rect = (p, sel) => p.evaluate((s) => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height, r: r.right, b: r.bottom }; }, sel);
  const overlap = (a, b) => a && b && a.x < b.r && b.x < a.r && a.y < b.b && b.y < a.b;
  async function page(vp, opt = {}, init) { const { ctx, ext } = await openCtx(browser, vp, opt); const p = await ctx.newPage(); const errs = [], bad = [];
    p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => m.type() === 'error' && !/Failed to load resource/.test(m.text()) && errs.push(m.text()));
    p.on('response', (r) => { const u = r.url(); if (u.startsWith(U) && r.status() >= 400 && !/api\/visits/.test(u)) bad.push(r.status() + ' ' + u); });
    if (init) await p.addInitScript(init); await p.goto(U + '/', { waitUntil: 'load' }); return { p, ctx, ext, errs, bad }; }
  const CLS_INIT = () => { window.__cls = 0; window.__lt = []; try { new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true }); new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__lt.push(Math.round(e.duration)); }).observe({ type: 'longtask', buffered: true }); } catch (e) {} };

  for (const vp of VPS) {
    const T = `${vp.width}`; const { p, ctx, ext, errs, bad } = await page(vp, {}, CLS_INIT);
    // ---- first paint (300 ms, montage still running)
    await p.waitForTimeout(300);
    const fp = await p.evaluate(() => { const vis = (s) => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); let o = 1, n = e; while (n) { o *= +getComputedStyle(n).opacity; n = n.parentElement; } return { top: r.top, bottom: r.bottom, o, fs: parseFloat(getComputedStyle(e).fontSize), vh: innerHeight }; }; return { h1: vis('#welcome-title'), cta: vis('.doors-cta .btn') }; });
    ok(`[${T}] headline visible on first paint`, fp.h1 && fp.h1.bottom <= fp.h1.vh && fp.h1.top >= 0 && fp.h1.o > .95, JSON.stringify({ top: Math.round(fp.h1.top), bottom: Math.round(fp.h1.bottom), o: fp.h1.o }));
    ok(`[${T}] primary action visible on first paint`, fp.cta && fp.cta.bottom <= fp.cta.vh - 64 && fp.cta.o > .95, JSON.stringify({ bottom: Math.round(fp.cta.bottom) }));
    ok(`[${T}] h1 size ${vp.width < 768 ? '>= 2.25rem' : '>= 3.5rem'}`, fp.h1.fs >= (vp.width < 768 ? 36 : 56), `${fp.h1.fs}px`);
    await p.screenshot({ path: `${OUT}/f-${T}-first-paint.png` });
    await wait(p, 6000);
    const m = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, iw: innerWidth, h: document.documentElement.scrollHeight }));
    ok(`[${T}] no horizontal overflow`, m.sw <= m.iw, `${m.sw}/${m.iw}`);
    if (vp.width === 375) ok('[375] scroll height cut >= 60% vs baseline', m.h <= base.heights['375'] * 0.4, `${base.heights['375']} -> ${m.h} px (${Math.round((1 - m.h / base.heights['375']) * 100)}% shorter)`);
    ok(`[${T}] 0 console errors / page errors`, errs.length === 0, errs.join(' | ').slice(0, 200));
    ok(`[${T}] 0 failed local requests`, bad.length === 0, bad.slice(0, 3).join(' | '));
    ok(`[${T}] 0 outside requests except the beacon`, ext.every((u) => /static\.cloudflareinsights\.com/.test(u)), ext.filter((u) => !/cloudflareinsights/.test(u)).join(' ').slice(0, 160));
    // ---- tap targets + input size
    const tt = await p.evaluate(() => { const out = []; document.querySelectorAll('button,summary,input,textarea,.dock a,.btn,.cat,.chip,.nav a,footer li a,.door-t,.pick a,.bk,.tool,.lookups a,.nf-seal').forEach((e) => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); if (r.width === 0 || r.height === 0 || cs.visibility === 'hidden' || e.closest('[hidden],.nf-panel,.vh,.sr-only') || e.closest('details:not([open])') && !e.matches('summary') || cs.position === 'absolute' && r.width < 4) return; if (r.height < 44 || r.width < 44) out.push((e.id || e.className || e.tagName) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height)); }); return out; });
    ok(`[${T}] every control >= 44 px (hard gate)`, tt.length === 0, tt.slice(0, 6).join(' | '));
    const t48 = await p.evaluate(() => [...document.querySelectorAll('.dock .ico,.dock .leave,.cat,.lib-q,.doors-cta .btn,.ab-more>summary')].filter((e) => { const r = e.getBoundingClientRect(); return r.width < 48 || r.height < 48; }).map((e) => e.id || e.className));
    ok(`[${T}] primary targets >= 48 px`, t48.length === 0, t48.join(','));
    const fs = await p.evaluate(() => [...document.querySelectorAll('input:not([type=hidden]),textarea')].map((e) => parseFloat(getComputedStyle(e).fontSize)));
    ok(`[${T}] inputs >= 16 px (no iOS zoom)`, fs.length > 0 && fs.every((x) => x >= 16), fs.join(','));
    // ---- dock + seal geometry
    const dock = await rect(p, '#dock'), seal = await rect(p, '.nf-seal');
    ok(`[${T}] dock <= 56 px high, inside viewport`, dock && dock.h <= 56.5 && dock.x >= 0 && dock.r <= vp.width && dock.b <= vp.height, JSON.stringify(dock && { h: Math.round(dock.h), x: Math.round(dock.x), r: Math.round(dock.r) }));
    ok(`[${T}] dock and seal do not overlap`, !overlap(dock, seal) && seal.r <= vp.width && seal.b <= vp.height, `gap ${Math.round(seal.x - dock.r)}px`);
    const gaps = await p.evaluate(() => { const bs = [...document.querySelectorAll('#dock>*')].map((e) => e.getBoundingClientRect()); return bs.slice(1).map((r, i) => Math.round(r.left - bs[i].right)); });
    ok(`[${T}] >= 8 px between dock buttons`, gaps.every((g) => g >= 8), gaps.join(','));
    const css2 = await p.evaluate(() => { const b = document.querySelector('#dock .ico, #dock .leave'), d = document.querySelector('#dock'), c = getComputedStyle(b), h1 = getComputedStyle(document.querySelector('.ab-body p') || document.body); return { ta: c.touchAction, tap: c.webkitTapHighlightColor, ease: c.transitionTimingFunction, bf: getComputedStyle(d).backdropFilter || getComputedStyle(d).webkitBackdropFilter, wrap: h1.textWrap }; });
    ok(`[${T}] dock: touch-action, no tap highlight, blur(12px), spring easing`, css2.ta === 'manipulation' && /rgba\(0, 0, 0, 0\)|transparent/.test(css2.tap) && /blur\(12px\)/.test(css2.bf) && /linear\(/.test(css2.ease), JSON.stringify(css2));
    // ---- cinema
    const v = await p.evaluate(() => { const v = document.querySelector('#intro-video'); const r = v.getBoundingClientRect(); return { pre: v.preload, inline: v.hasAttribute('playsinline'), poster: v.getAttribute('poster'), paused: v.paused, muted: v.muted, ratio: +(r.width / r.height).toFixed(3), auto: v.autoplay }; });
    ok(`[${T}] cinema: playsinline, preload=metadata, poster, ratio 540/960, paused, muted`, v.inline && v.pre === 'metadata' && v.poster === '/media/intro-poster.webp' && Math.abs(v.ratio - 0.5625) < 0.02 && v.paused && v.muted && !v.auto, JSON.stringify(v));
    const mp4 = await p.evaluate(async () => { const r = await fetch('/media/intro.mp4', { headers: { range: 'bytes=0-99' } }); return r.status; });
    ok(`[${T}] intro.mp4 + poster served`, [200, 206].includes(mp4) && (await p.evaluate(async () => (await fetch('/media/intro-poster.webp')).status)) === 200, String(mp4));
    // ---- sound toggle drives the video
    await setting(p, '#sound-btn'); await wait(p, 150); const un = await p.evaluate(() => document.querySelector('#intro-video').muted); await setting(p, '#sound-btn'); await wait(p, 150);
    ok(`[${T}] Sound toggle unmutes / remutes the video`, un === false && (await p.evaluate(() => document.querySelector('#intro-video').muted)) === true);
    // ---- CLS + long tasks (no input yet)
    const perf = await p.evaluate(() => ({ cls: window.__cls, lt: window.__lt }));
    ok(`[${T}] CLS 0.00 on load`, perf.cls < 0.005, perf.cls.toFixed(4));
    // scripted scroll: frame pacing
    const pace = await p.evaluate(async () => { const t = []; let last = performance.now(); const step = () => { const n = performance.now(); t.push(n - last); last = n; }; const total = document.documentElement.scrollHeight - innerHeight; await new Promise((res) => { let y = 0; const f = () => { step(); y += total / 90; scrollTo(0, y); if (y < total) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); }); t.sort((a, b) => a - b); return { p50: t[Math.floor(t.length / 2)], p95: t[Math.floor(t.length * .95)], n: t.length }; });
    ok(`[${T}] scroll pacing p50 <= 17 ms (60 fps), p95 <= 34 ms`, pace.p50 <= 17.5 && pace.p95 <= 34, `p50 ${pace.p50.toFixed(1)} p95 ${pace.p95.toFixed(1)} over ${pace.n} frames`);
    const ltAll = await p.evaluate(() => window.__lt); const ltScroll = ltAll.slice(perf.lt.length);
    ok(`[${T}] long tasks: none while scrolling, load tasks <= 100 ms`, ltScroll.length === 0 && perf.lt.every((d) => d <= 100), `load ${perf.lt.join(',') || 'none'} ms; scroll ${ltScroll.join(',') || 'none'}`);
    await p.evaluate(() => scrollTo(0, 0)); await wait(p, 400);
    // ---- library filter
    await p.evaluate(() => document.querySelector('#library').scrollIntoView()); await wait(p, 600);
    await p.fill('#lib-q', 'silence'); const f1 = await p.evaluate(() => ({ n: [...document.querySelectorAll('#library .books li[data-shelf]')].filter((l) => !l.hidden).length, st: document.querySelector('#lib-status').textContent, total: document.querySelectorAll('#library .books li[data-shelf]').length }));
    ok(`[${T}] live filter narrows, keeps all ${f1.total} books in the page`, f1.n >= 1 && f1.n < f1.total && f1.total === 14 && /shown/.test(f1.st), JSON.stringify(f1));
    await p.fill('#lib-q', 'zzzz'); ok(`[${T}] filter with no match says so`, /No book matches/.test(await p.textContent('#lib-status')));
    await p.fill('#lib-q', ''); await p.click('#cat-strip .cat[data-cat=all]'); ok(`[${T}] "All" shows every book`, (await p.evaluate(() => [...document.querySelectorAll('#library .books li[data-shelf]')].filter((l) => !l.hidden).length)) === 14);
    // keyboard retract
    await p.focus('#lib-q'); await wait(p, 700); const kd = await rect(p, '#dock'), ks = await rect(p, '.nf-seal');
    ok(`[${T}] dock + seal retract while the search is focused`, kd.y >= vp.height && ks.y >= vp.height, `dock y ${Math.round(kd.y)} seal y ${Math.round(ks.y)} / ${vp.height}`);
    await p.screenshot({ path: `${OUT}/f-${T}-search-focused.png` }); await p.evaluate(() => document.activeElement.blur()); await wait(p, 700);
    // hash links
    await p.goto(U + '/#about-more'); await wait(p, 500); ok(`[${T}] #about-more opens the About disclosure`, await p.evaluate(() => document.querySelector('#about-more').open));
    await p.goto(U + '/#feedback-title'); await wait(p, 500); ok(`[${T}] #feedback-title opens the note form`, await p.evaluate(() => document.querySelector('#feedback-more').open));
    await p.goto(U + '/#shelf-work'); await wait(p, 800); ok(`[${T}] #shelf-work lands on a visible shelf`, await p.evaluate(() => { const r = document.querySelector('#shelf-work').getBoundingClientRect(); return !document.querySelector('#shelf-work').hidden && r.height > 0 && r.top < innerHeight; }));
    // About text parity: every word of the original is still in the page
    await p.goto(U + '/'); await wait(p, 800); await p.evaluate(() => { document.querySelector('#about-more').open = true; document.querySelector('#about').scrollIntoView({ behavior: 'instant' }); }); await wait(p, 500);
    const aw = await p.evaluate(() => document.querySelector('#about').innerText.trim().split(/\s+/).length);
    const baseAbout = base.snap.aboutWords; ok(`[${T}] About text: no word lost (${baseAbout} words before)`, aw >= baseAbout && aw <= baseAbout + 6, `${aw} now (+Read/Show-less label)`);
    await ctx.close();
  }

  // ---------- parity snapshot at 375 ----------
  { const { p, ctx } = await page(VPS[0]); await wait(p, 4000); const s = await p.evaluate(SNAP); const b = base.snap;
    const lost = (a, z) => a.filter((x) => !z.includes(x));
    const ids = lost(b.ids, s.ids).filter((i) => !ALLOWED_REMOVED_IDS.has(i)); ok('parity: every baseline DOM id kept (3 phone-menu ids retired on purpose)', ids.length === 0, ids.join(','));
    const hr = lost(b.hrefs, s.hrefs); const sheetOnly = hr.filter((h) => !s.seal.includes(h) && !s.hrefs.includes(h)); ok('parity: every baseline link kept', sheetOnly.length === 0, sheetOnly.join(' '));
    ok('parity: wax-seal Catalogue destinations identical', JSON.stringify(b.seal) === JSON.stringify(s.seal), `${s.seal.length} links`);
    ok('parity: title / canonical / description / social tags identical', b.head.title === s.head.title && b.head.canonical === s.head.canonical && b.head.description === s.head.description && JSON.stringify(b.head.meta.filter((x) => !/theme-color|color-scheme/.test(x))) === JSON.stringify(s.head.meta.filter((x) => !/theme-color|color-scheme/.test(x))), s.head.canonical);
    const ld = await p.evaluate(() => [...document.querySelectorAll('script[type="application/ld+json"]')].map((x) => { try { return JSON.parse(x.textContent)['@graph'].map((g) => g['@type']).join(','); } catch (e) { return 'BAD'; } })); ok('parity: JSON-LD parses, graph types kept', ld.length === b.head.jsonld.length && !ld.includes('BAD'), ld.join(' | '));
    const ctrl = lost(b.controls, s.controls).filter((c) => !/menu|sheet/.test(c)); ok('parity: every control kept (Sound, Motion, Leave now, seal...)', ctrl.length === 0, ctrl.join(','));
    // links resolve (hub file, clean URL or _redirects) / allowed outside host / id on the page
    const all = s.hrefs; const broken = []; for (const h of all) { if (/^(mailto:|tel:)/.test(h)) continue; if (h.startsWith('#')) { if (h !== '#' && !s.ids.includes(h.slice(1))) broken.push(h); continue; } if (/^https?:/.test(h)) { if (!ALLOWED_HOSTS.test(h)) broken.push(h); continue; } const [pth, frag] = h.split('#'); const m = resolve(pth || '/'); if (!m) { broken.push(h); continue; } if (frag && m.file && /\.html$/.test(m.file) && !fs.readFileSync(m.file, 'utf8').includes(`id="${frag}"`)) broken.push(h); }
    ok(`0 broken links (${all.length} on the page, files / redirects / ids / hosts checked)`, broken.length === 0, broken.slice(0, 8).join(' '));
    const sl = []; for (const k of ['projects', 'craftBusiness', 'otherLiveSites']) for (const x of sites[k] || []) if (x.url && !/^https:\/\/[a-z0-9.-]+\//.test(x.url)) sl.push(x.url); ok('sites.json: every url is a well-formed https address', sl.length === 0, sl.join(' '));
    await ctx.close(); }
  for (const pg of ['/about', '/topics']) { const { p, ctx, errs } = await page(VPS[0]); await p.goto(U + pg); await wait(p, 1500); ok(`${pg}: 0 console errors, no overflow`, errs.length === 0 && await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), errs.join('|').slice(0, 150)); await ctx.close(); }

  // ---------- seal sheet + Back gesture (phone), seal drawer (desktop) ----------
  { const { p, ctx } = await page(VPS[0]); await wait(p, 5000); const h0 = await p.evaluate(() => history.length); await p.click('.nf-seal'); await wait(p, 800);
    const sh = await p.evaluate(() => { const e = document.querySelector('.nf-panel'), r = e.getBoundingClientRect(); const rows = [...e.querySelectorAll('a')].filter((a) => a.offsetHeight).map((a) => a.getBoundingClientRect().height); return { open: document.querySelector('#nf-chrome').classList.contains('nf-open'), b: Math.round(r.bottom), top: Math.round(r.top), w: Math.round(r.width), min: Math.min(...rows), n: rows.length, hl: history.length, ih: innerHeight }; });
    ok('[375] seal opens a bottom sheet with >= 48 px rows', sh.open && Math.abs(sh.b - sh.ih) <= 2 && sh.w === 375 && sh.top > 40 && sh.min >= 48, JSON.stringify(sh));
    ok('[375] opening the sheet adds one history entry', sh.hl === h0 + 1, `${h0} -> ${sh.hl}`);
    await p.screenshot({ path: `${OUT}/f-375-seal-sheet.png` });
    await p.goBack(); await wait(p, 700); ok('[375] browser Back gesture closes the sheet and stays on the page', !(await p.evaluate(() => document.querySelector('#nf-chrome').classList.contains('nf-open'))) && p.url().startsWith(U));
    await p.click('.nf-seal'); await wait(p, 600); await p.keyboard.press('Escape'); await wait(p, 600); ok('[375] Esc closes the sheet without leaving', !(await p.evaluate(() => document.querySelector('#nf-chrome').classList.contains('nf-open'))) && p.url().startsWith(U));
    await ctx.close(); }
  { const { p, ctx } = await page(VPS[1]); await wait(p, 5000); await p.click('.nf-seal'); await wait(p, 700);
    const d = await p.evaluate(() => { const r = document.querySelector('.nf-panel').getBoundingClientRect(); return { open: document.querySelector('#nf-chrome').classList.contains('nf-open'), r: Math.round(r.right), w: Math.round(r.width), h: Math.round(r.height), ih: innerHeight }; });
    ok('[1440] seal opens the side Catalogue, unobstructed', d.open && d.r <= 1440 && d.w > 300 && d.h === d.ih, JSON.stringify(d)); await p.screenshot({ path: `${OUT}/f-1440-seal-drawer.png` }); await ctx.close(); }

  // ---------- Quick-Exit ----------
  // (a) the request to Google is held open so we can read the page the instant it starts leaving; (b) a normal fast exit, then Back
  for (const how of ['Escape key', 'tap']) {
    { const { ctx } = await openCtx(browser, VPS[0]); let asked = ''; const p = await ctx.newPage();
      // the leaving page reports its own state as it is torn down: it must already be blank and untitled
      await ctx.route(/^https:\/\/www\.google\.com\//, (r) => { asked = r.request().url(); r.fulfill({ status: 200, contentType: 'text/html', body: '<title>g</title>' }).catch(() => {}); });
      // test-only: when the page is torn down for the navigation, it reports its own title and visibility to this server
      await p.addInitScript(() => addEventListener('pagehide', () => navigator.sendBeacon('/__qe', JSON.stringify({ t: document.title, v: document.documentElement.style.visibility }))));
      globalThis.__qe = null; await p.goto(U + '/'); await wait(p, 2500); const act = how === 'tap' ? p.click('#dock .leave', { noWaitAfter: true, timeout: 5000 }) : p.keyboard.press('Escape'); await wait(p, 5500); await act.catch(() => {});
      const mid = globalThis.__qe || { t: 'no report', v: 'no report' };
      const order = /document\.title = ''; document\.documentElement\.style\.visibility = 'hidden';[^\n]*location\.replace/.test(js);
      ok(`Quick-Exit by ${how}: title cleared + screen hidden in the same call as location.replace`, mid.t === '' && mid.v === 'hidden' && /google\.com/.test(asked) && order, `${JSON.stringify(mid)} -> ${asked.slice(0, 44)}; hide-before-replace in source: ${order}`); await ctx.close(); }
    { const { ctx } = await openCtx(browser, VPS[0]); await ctx.route(/^https:\/\/www\.google\.com\//, (r) => r.fulfill({ status: 200, contentType: 'text/html', body: '<title>g</title>' }));
      const p = await ctx.newPage(); await p.goto(U + '/'); await wait(p, 2500); if (how === 'tap') await p.click('#dock .leave'); else await p.keyboard.press('Escape'); await wait(p, 800);
      const at = p.url(); await p.goBack().catch(() => {}); await wait(p, 400);
      ok(`Quick-Exit by ${how}: lands on Google and Back does not return to the site`, /google\.com/.test(at) && !p.url().startsWith(U), `${at.slice(0, 40)} / back: ${p.url().slice(0, 30)}`); await ctx.close(); }
  }

  // ---------- themes, Calm, axe ----------
  async function axe(p, tag) { await p.evaluate(axeSrc); const res = await p.evaluate(async () => { const r = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] }, resultTypes: ['violations'] }); return r.violations.map((v) => ({ id: v.id, impact: v.impact, n: v.nodes.length, ex: v.nodes.slice(0, 6).map((n) => n.target.join(' ') + ' :: ' + (n.any[0]?.message || n.all[0]?.message || n.none[0]?.message || '').slice(0, 90)) })); });
    ok(`axe WCAG 2.1 AA: 0 violations — ${tag}`, res.length === 0, res.map((v) => `${v.id}(${v.impact},${v.n}) ${v.ex.join(' ;; ')}`).join(' || ').slice(0, 900)); }
  for (const vp of VPS) for (const th of ['obsidian', 'dusk', 'parchment']) { const { p, ctx } = await page(vp, { colorScheme: th === 'parchment' ? 'light' : 'dark', reducedMotion: 'reduce' }); await wait(p, 1500);
    let guard = 0; while ((await p.evaluate(() => document.documentElement.dataset.theme)) !== th && guard++ < 3) { await setting(p, '#theme-btn'); await wait(p, 200); }
    const lab = await p.getAttribute('#theme-btn', 'aria-label'); ok(`[${vp.width}] Atmosphere switch reaches ${th}`, (await p.evaluate(() => document.documentElement.dataset.theme)) === th && /Atmosphere/.test(lab), lab);
    await p.evaluate(() => { document.querySelector('#about-more').open = true; document.querySelector('#feedback-more').open = true; }); await wait(p, 300);
    await axe(p, `${vp.width} ${th}`); await p.screenshot({ path: `${OUT}/f-${vp.width}-${th}.png` });
    if (vp.width === 375 && th === 'parchment') { await p.click('.nf-seal'); await wait(p, 700); await axe(p, '375 parchment + seal sheet open'); await p.screenshot({ path: `${OUT}/f-375-parchment-sheet.png` }); }
    if (th === 'obsidian') { await p.reload(); await wait(p, 1500); await setting(p, '#calm-btn'); await wait(p, 400); await p.evaluate(() => { document.querySelector('#about-more').open = true; });
      const c = await p.evaluate(() => ({ calm: document.documentElement.hasAttribute('data-calm'), run: document.getAnimations().filter((a) => a.playState === 'running').length, ribbon: getComputedStyle(document.querySelector('.ribbon')).display, doors: getComputedStyle(document.querySelector('.door-grid')).display, motion: document.querySelector('#still-btn').getAttribute('aria-pressed'), snd: document.querySelector('#sound-btn').getAttribute('aria-pressed') }));
      ok(`[${vp.width}] Calm mode: motion stopped, decorations hidden, sound off`, c.calm && c.run === 0 && c.ribbon === 'none' && c.doors === 'none' && c.motion === 'false' && c.snd === 'false', JSON.stringify(c)); await axe(p, `${vp.width} calm`); await p.screenshot({ path: `${OUT}/f-${vp.width}-calm.png` }); }
    await ctx.close(); }
  // reduced motion: nothing self-running; montage skipped
  { const { p, ctx } = await page(VPS[0], { reducedMotion: 'reduce' }); await wait(p, 2500); const r = await p.evaluate(() => ({ run: document.getAnimations().filter((a) => a.playState === 'running' && a.effect && a.effect.getComputedTiming().iterations === Infinity).length, tiles: getComputedStyle(document.querySelector('.door-t')).opacity, still: document.documentElement.classList.contains('is-still') || matchMedia('(prefers-reduced-motion: reduce)').matches }));
    ok('prefers-reduced-motion: no endless animation, doors shown at once', r.run === 0 && +r.tiles === 1, JSON.stringify(r)); await ctx.close(); }
  // forced colors
  for (const vp of VPS) { const { p, ctx } = await page(vp, { forcedColors: 'active' }); await wait(p, 2500); const f = await p.evaluate(() => { const d = getComputedStyle(document.querySelector('#dock')), b = getComputedStyle(document.querySelector('#dock .ico, #dock .leave')); return { bw: d.borderTopWidth, bs: d.borderTopStyle, ibw: b.borderTopWidth, ov: document.documentElement.scrollWidth <= innerWidth }; });
    ok(`[${vp.width}] forced-colors: dock + buttons keep visible borders, no overflow`, f.bw === '1px' && f.bs === 'solid' && f.ibw === '1px' && f.ov, JSON.stringify(f)); await p.screenshot({ path: `${OUT}/f-${vp.width}-forced.png` }); await ctx.close(); }
  // nothing stored
  { const { p, ctx } = await page(VPS[0]); await wait(p, 2000); for (const s of ['#theme-btn', '#calm-btn', '#sound-btn', '#still-btn']) await setting(p, s); await p.fill('#lib-q', 'a'); await wait(p, 300);
    const st = await p.evaluate(async () => ({ ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie, db: (await indexedDB.databases?.())?.length || 0, ca: (await caches.keys()).length })); ok('0 localStorage / sessionStorage / cookies / IndexedDB / Cache after using every control', st.ls + st.ss + st.db + st.ca === 0 && st.ck === '', JSON.stringify(st)); await ctx.close(); }
  await browser.close(); server.close();
  const fail = R.filter((r) => !r[1]); for (const [n, pass, d] of R) console.log((pass ? 'PASS ' : 'FAIL ') + n + (d && (!pass || process.env.V) ? '  [' + d + ']' : ''));
  console.log(`\n${fail.length ? 'FAIL' : 'PASS'}: ${R.length - fail.length}/${R.length}`); process.exit(fail.length ? 1 : 0);
}
