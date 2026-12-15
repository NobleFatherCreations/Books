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
