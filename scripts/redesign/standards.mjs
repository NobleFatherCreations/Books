// The four permanent design standards (owner, 18 Dec 2026), checked by machine on a built page.
// Necessary, not sufficient: only the owner judges the design.
//
//   node scripts/redesign/standards.mjs <url> <outdir>
//
// Markers a redesign must put in its markup (the spec names them; SKILL.md phase "spec"):
//   [data-exit]       the always-visible exit / navigation control
//   [data-signature]  the signature tactile interaction (one element; a drag across it must change what is shown)
//   [data-thread]     the quiet cross-book thread (links to the library and to the Pattern Decoder)
//
// 1 typography: self-hosted fonts loaded, a serif and a monospace role present, font sizes written with clamp(),
//               body text >= 18 px on a phone, font-display never "block".
// 2 instant reading: with JavaScript OFF the first paragraph is visible; at DOMContentLoaded it is visible; no
//               full-screen cover at 300 ms; native scroll (a wheel moves the page at once); [data-exit] visible
//               and >= 44 px at the top, middle and bottom of the page, in normal and reduced motion.
// 3 universe + artifact: [data-thread] holds a link to the library and one to the Pattern Decoder.
// 4 signature: [data-signature] exists, can be reached by keyboard, and a drag across it changes the picture,
//               in normal and in reduced motion.
// Output: <outdir>/standards.json and screenshots of the signature before/after. Exit 1 on any FAIL.
import { createRequire } from 'module'; import fs from 'fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [url, out] = process.argv.slice(2);
if (!url || !out) { console.log('usage: standards.mjs <url> <outdir>'); process.exit(2); }
fs.mkdirSync(out, { recursive: true });
const res = []; const add = (std, ok, what, detail = '') => res.push({ std, result: ok === true ? 'PASS' : ok === 'warn' ? 'WARN' : 'FAIL', what, detail: String(detail).slice(0, 300) });
const phone = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true };
const b = await chromium.launch();
const external = new Set();
async function open(opts = {}, js = true) {
  const ctx = await b.newContext({ ...phone, javaScriptEnabled: js, ...opts });
  const p = await ctx.newPage();
  await p.route('**/*', (r) => { const u = r.request().url(); if (/^https?:/.test(u) && !u.startsWith(new URL(url).origin) && !/cloudflareinsights/.test(u)) { external.add(u.slice(0, 100)); return r.abort(); } return r.continue(); });
  return p;
}
const firstPara = () => { const el = [...document.querySelectorAll('main p, article p, p')].find((e) => e.textContent.trim().length > 40); if (!el) return { found: false };
  const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); let o = 1; for (let n = el; n; n = n.parentElement) { const c = getComputedStyle(n); o *= +c.opacity; if (c.visibility === 'hidden' || c.display === 'none') o = 0; }
  return { found: true, visible: o > 0.6 && r.width > 0 && r.height > 0, opacity: o, fs: parseFloat(cs.fontSize), text: el.textContent.trim().slice(0, 40) }; };

// ---- 2a: JavaScript off
{ const p = await open({}, false); await p.goto(url, { waitUntil: 'load' }).catch(() => {}); const f = await p.evaluate(firstPara);
  add(2, f.found && f.visible, 'reading text visible with JavaScript off', JSON.stringify(f)); await p.context().close(); }

// ---- 2b: at DOMContentLoaded, cover at 300 ms; 1: typography
{ const p = await open(); await p.goto(url, { waitUntil: 'domcontentloaded' }); const f = await p.evaluate(firstPara);
  add(2, f.found && f.visible, 'reading text visible at DOMContentLoaded (no wait for script, font or WebGL)', JSON.stringify(f));
  await p.waitForTimeout(300);
  const cover = await p.evaluate(() => { const vw = innerWidth, vh = innerHeight; return [...document.querySelectorAll('body *')].filter((e) => { const c = getComputedStyle(e); if (!/fixed|absolute/.test(c.position) || +c.opacity < 0.5 || c.visibility === 'hidden' || c.pointerEvents === 'none') return false; const r = e.getBoundingClientRect(); return r.width >= vw * 0.95 && r.height >= vh * 0.95 && +c.zIndex > 0 && c.backgroundColor !== 'rgba(0, 0, 0, 0)' && !e.querySelector('main,article'); }).map((e) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : '')); });
  add(2, cover.length === 0, 'no full-screen preloader or cover at 300 ms', cover.join(', '));
  await p.waitForLoadState('load'); await p.waitForTimeout(500);
  const t = await p.evaluate(async () => { await document.fonts.ready;
    const loaded = [...document.fonts].filter((f) => f.status === 'loaded').map((f) => f.family.replace(/["']/g, ''));
    const rules = []; for (const s of document.styleSheets) { try { for (const r of s.cssRules) rules.push(r); } catch (e) {} }
    const faces = rules.filter((r) => r.type === 5); const blockFaces = faces.filter((r) => /block/.test(r.style.getPropertyValue('font-display'))).map((r) => r.style.getPropertyValue('font-family'));
    const remote = faces.filter((r) => /url\(["']?https?:/.test(r.style.getPropertyValue('src'))).length;
    const css = rules.map((r) => r.cssText).join('\n'); const clampSizes = (css.match(/font(-size)?:\s*clamp\(/g) || []).length;
    const stacks = new Set([...document.querySelectorAll('body *')].slice(0, 4000).map((e) => getComputedStyle(e).fontFamily));
    const all = [...stacks].join(' | ');
    return { loaded: [...new Set(loaded)], faces: faces.length, blockFaces, remote, clampSizes, mono: /monospace|mono\b|code/i.test(all), serif: /(^|,)\s*serif|serif["']?\s*($|,)/i.test(all.replace(/sans-serif/gi, '')), stacks: all.slice(0, 200) }; });
  add(1, t.loaded.length >= 2 && t.remote === 0, 'at least two self-hosted font families loaded, none from another server', t.loaded.join(', ') + (t.remote ? `; ${t.remote} remote @font-face` : ''));
  add(1, t.serif, 'a serif role is present (literary display or reading face)', t.stacks);
  add(1, t.mono ? true : 'warn', 'a monospace role is present for annotations', t.stacks);
  add(1, t.clampSizes >= 3, 'font sizes written as clamp() (a derived scale, not guessed px)', `${t.clampSizes} clamp() font-sizes`);
  add(1, t.blockFaces.length === 0, 'no @font-face uses font-display: block (text must not wait for a font)', t.blockFaces.join(', '));
  const f2 = await p.evaluate(firstPara); add(1, f2.fs >= 18, 'body text is 18 px or more on a phone', f2.fs + 'px');

  // ---- 2c: native scroll on reading text
  const y0 = await p.evaluate(() => scrollY); await p.mouse.move(195, 500); await p.mouse.wheel(0, 600); await p.waitForTimeout(80);
  const y1 = await p.evaluate(() => scrollY); const lenis = await p.evaluate(() => document.documentElement.classList.contains('lenis') && !!document.querySelector('main p, article p'));
  add(2, y1 - y0 >= 450 && !lenis, 'reading text scrolls natively (no scroll-jacking or smooth-scroll on reading pages)', `wheel 600 moved ${y1 - y0}px in 80 ms${lenis ? '; Lenis is active on a page with reading text' : ''}`);

  // ---- 3: the thread
  const th = await p.evaluate(() => { const t = document.querySelector('[data-thread]'); if (!t) return null; const h = [...t.querySelectorAll('a[href]')].map((a) => a.getAttribute('href')); return { lib: h.some((x) => /library|noblefathercreations\.com\/?$|^\/$/.test(x)), dec: h.some((x) => /playbook|decoder/i.test(x)), hrefs: h.slice(0, 6) }; });
  add(3, !!th && th.lib && th.dec, 'a [data-thread] element links to the library and to the Pattern Decoder', th ? JSON.stringify(th.hrefs) : 'no [data-thread] element');
  await p.context().close(); }

// ---- 2d + 4, in normal and reduced motion
for (const rm of ['no-preference', 'reduce']) {
  const p = await open({ reducedMotion: rm }); await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(600);
  const h = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight); const miss = [];
  for (const frac of [0, 0.5, 1]) { await p.evaluate((y) => scrollTo(0, y), Math.round(h * frac)); await p.waitForTimeout(250);
    const e = await p.evaluate(() => { const els = [...document.querySelectorAll('[data-exit]')]; if (!els.length) return 'none';
      return els.some((el) => { const r = el.getBoundingClientRect(); const c = getComputedStyle(el); if (r.width < 44 || r.height < 44 || +c.opacity < 0.6 || c.visibility === 'hidden') return false; if (r.bottom <= 0 || r.top >= innerHeight || r.right <= 0 || r.left >= innerWidth) return false;
        const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return !!hit && (el === hit || el.contains(hit)); }) ? 'ok' : 'not visible/tappable'; });
    if (e !== 'ok') miss.push(`${Math.round(frac * 100)}%: ${e}`); }
  add(2, miss.length === 0, `[data-exit] visible, >= 44 px and tappable at top, middle and bottom (${rm} motion)`, miss.join('; '));

  const sig = await p.$('[data-signature]');
  if (!sig) { add(4, false, `signature interaction present (${rm} motion)`, 'no [data-signature] element'); await p.context().close(); continue; }
  await sig.scrollIntoViewIfNeeded(); await p.waitForTimeout(300);
  const kb = await sig.evaluate((el) => { const f = (n) => n.tabIndex >= 0 && !n.disabled; return f(el) || [...el.querySelectorAll('*')].some(f); });
  if (rm === 'no-preference') add(4, kb, 'signature interaction can be reached by keyboard', kb ? '' : 'nothing focusable inside [data-signature]');
  const box = await sig.boundingBox(); const before = await p.screenshot({ clip: box, path: `${out}/signature-${rm}-before.png` });
  const cx = box.x + box.width / 2, cy = box.y + box.height / 2, dx = Math.min(box.width * 0.35, 140);
  await p.mouse.move(cx - dx, cy); await p.mouse.down(); for (let i = 1; i <= 12; i++) { await p.mouse.move(cx - dx + (2 * dx * i) / 12, cy); await p.waitForTimeout(16); } await p.mouse.up(); await p.waitForTimeout(500);
  const after = await p.screenshot({ clip: box, path: `${out}/signature-${rm}-after.png` });
  add(4, !before.equals(after), `a drag across the signature interaction changes the picture (${rm} motion)`, before.equals(after) ? 'pixels identical after a drag' : `${box.width | 0}x${box.height | 0} changed`);
  await p.context().close();
}
await b.close();
add(2, external.size === 0, 'no outside requests (except the Cloudflare beacon)', [...external].join(', '));
const fails = res.filter((r) => r.result === 'FAIL');
fs.writeFileSync(`${out}/standards.json`, JSON.stringify({ url, at: new Date().toISOString(), results: res }, null, 1));
for (const r of res) console.log(`${r.result.padEnd(4)} [${r.std}] ${r.what}${r.detail && r.result !== 'PASS' ? '  -- ' + r.detail : ''}`);
console.log(fails.length ? `STANDARDS FAIL (${fails.length})` : 'STANDARDS PASS'); process.exit(fails.length ? 1 : 0);
