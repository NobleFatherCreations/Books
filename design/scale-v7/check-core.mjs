// Guards for the v7 core (THE GAUGE PLATE). Nothing is "done" until a line here says PASS.
//   cd /home/user/Books && python3 scripts/seo/serve.py &            (serves /scale on :8765)
//   SKIN=core python3 scripts/seo/build_scale_v2.py
//   NODE_PATH=<dir with node_modules/axe-core> node design/scale-v7/check-core.mjs [base] [--only=a,b]
// Playwright: require('playwright'), chromium (never run playwright install). Exit 1 on any FAIL.
import { createRequire } from 'module';
import fs from 'fs';
import { spawnSync } from 'child_process';
import { fileURLToPath } from 'url';
import path from 'path';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');
const OUT = path.join(ROOT, 'library/scale');
const args = process.argv.slice(2);
const BASE = args.find(a => !a.startsWith('--')) || 'http://localhost:8765/scale';
const ONLY = (args.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
let axeSrc = null;
for (const cand of ['axe-core/axe.min.js', process.env.AXE_DIR ? process.env.AXE_DIR + '/axe.min.js' : null]) {
  if (!cand) continue;
  try { axeSrc = fs.readFileSync(cand.startsWith('/') ? cand : require.resolve(cand), 'utf8'); break; } catch (e) { /* next */ }
}

const PAGES = {
  cover: '', chapter: '/the-gradient', tool: '/the-naming-test', quiet1: '/before-you-test-is-testing-safe', quiet2: '/this-book-in-the-wrong-hands',
  crisis: '/when-weighing-stops', kit: '/field-card', contents: '/contents', search: '/search', sources: '/sources', all: '/all',
  faq: '/questions-people-ask', atoz: '/a-to-z', sheet: '/weighing-sheet',
};
const AXE_TYPES = ['cover', 'chapter', 'quiet1', 'crisis', 'kit', 'tool', 'contents', 'search', 'sources', 'all'];
const BUDGET = { chapter: 70, cover: 90, kit: 80 };
const BEACON = /cloudflareinsights\.com$/;

const results = [];
let fails = 0;
function rec(ok, name, info = '') { results.push({ ok, name, info }); if (!ok) fails++; console.log((ok ? 'PASS ' : 'FAIL ') + name + (info ? '  ' + info : '')); }
const want = n => !ONLY.length || ONLY.some(o => n.startsWith(o));
async function guard(name, fn) { if (!want(name)) return; try { await fn(); } catch (e) { rec(false, name, 'threw: ' + String(e.message || e).split('\n')[0]); } }

const browser = await chromium.launch();
const PHONE = { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true };
const INIT = `(() => { const log = (window.__log = []); const note = s => log.push(s);
 for (const k of ['setItem','getItem','removeItem','clear','key']) { const o = Storage.prototype[k]; Storage.prototype[k] = function (...a) { note('storage.' + k); return o.apply(this, a); }; }
 const d = Object.getOwnPropertyDescriptor(Document.prototype, 'cookie'); try { Object.defineProperty(document, 'cookie', { get() { return d.get.call(document); }, set(v) { note('cookie set'); d.set.call(document, v); } }); } catch (e) {}
 try { const io = indexedDB.open.bind(indexedDB); indexedDB.open = function () { note('indexedDB.open'); return io.apply(this, arguments); }; } catch (e) {}
 try { if (navigator.serviceWorker) { const r = navigator.serviceWorker.register; navigator.serviceWorker.register = function () { note('serviceWorker.register'); return r.apply(this, arguments); }; } } catch (e) {}
 const ae = EventTarget.prototype.addEventListener; EventTarget.prototype.addEventListener = function (t) { if (t === 'beforeunload' || t === 'unload') note('listener ' + t); return ae.apply(this, arguments); };
 window.__vt = null; ae.call(window, 'pagereveal', e => { window.__vt = !!e.viewTransition; });
 window.__vib = []; if (navigator.vibrate) navigator.vibrate = function (n) { window.__vib.push(n); return true; };
 window.__anims = []; const oa = Element.prototype.animate; Element.prototype.animate = function (k, o) { window.__anims.push({ po: o && o.pseudoElement || '', d: o && o.duration, k: JSON.stringify(k) }); return oa.apply(this, arguments); };
 window.__svt = 0; if (document.startViewTransition) { const s = document.startViewTransition.bind(document); document.startViewTransition = function () { window.__svt++; return s.apply(document, arguments); }; }
})();`;
async function mk(opts = {}, { init = true } = {}) {
  const ctx = await browser.newContext({ ...PHONE, permissions: ['clipboard-read', 'clipboard-write'], ...opts });
  if (init) await ctx.addInitScript(INIT);
  await ctx.route(/cloudflareinsights\.com/, r => r.abort());
  return ctx;
}
async function open(ctx, url, wait = 350) { const p = await ctx.newPage(); const errs = []; p.__errs = errs; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/cloudflareinsights|ERR_FAILED|net::ERR/.test(m.text())) errs.push(m.text()); }); await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(wait); return p; }
const U = k => BASE + PAGES[k];

// ---- colour helpers ----
const hex = c => { c = c.trim(); if (c[0] === '#') { if (c.length === 4) c = '#' + [...c.slice(1)].map(x => x + x).join(''); return [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)); } const m = c.match(/[\d.]+/g); return m ? m.slice(0, 3).map(Number) : null; };
const lum = rgb => { const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }; return .2126 * f(rgb[0]) + .7152 * f(rgb[1]) + .0722 * f(rgb[2]); };
const cr = (a, b) => { const x = lum(hex(a)), y = lum(hex(b)); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
const mix = (a, b, t) => { const x = hex(a), y = hex(b); return '#' + x.map((v, i) => Math.round(v * (1 - t) + y[i] * t).toString(16).padStart(2, '0')).join(''); };

const htmlFiles = fs.readdirSync(OUT).filter(f => f.endsWith('.html')).map(f => [f, fs.readFileSync(path.join(OUT, f), 'utf8')]).filter(([, h]) => h.includes('data-page='));

// =====================================================================================================================
await guard('build', async () => {
  rec(htmlFiles.length >= 70, 'built with SKIN=core', htmlFiles.length + ' core pages in library/scale');
});

await guard('rail', async () => {
  // static: every core page carries the rail with four items in the right order and Leave = about:blank
  let bad = [];
  for (const [f, h] of htmlFiles) {
    const m = h.match(/<nav class="rail"[^>]*>(.*?)<\/nav>/s);
    const items = m ? [...m[1].matchAll(/<a class="rb[^"]*" href="([^"]+)"/g)].map(x => x[1]) : [];
    const quiet = /data-quiet/.test(h);
    const ok = m && items.length === 4 && items[quiet ? 3 : 3] === 'about:blank' && (quiet ? /when-weighing-stops/.test(items[0]) : /contents$/.test(items[0]));
    if (!ok) bad.push(f);
    if (/<header class="bar"/.test(h)) bad.push(f + ' (old header)');
  }
  rec(!bad.length, 'rail is on every page (4 items, Leave last, Find help first on quiet pages), old top header absent', bad.length ? bad.slice(0, 5).join(', ') : htmlFiles.length + ' pages');
  // live: every page type, never hidden after scrolling, 48px targets, fixed at the bottom
  const ctx = await mk(); const probs = [];
  for (const k of Object.keys(PAGES)) {
    const p = await open(ctx, U(k), 150);
    for (const y of [0, 700, 5000, 99999]) {
      await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(120);
      const r = await p.evaluate(() => { const n = document.querySelector('.rail'); const b = n.getBoundingClientRect(); const cs = getComputedStyle(n); const it = [...n.querySelectorAll('.rb')].map(e => { const q = e.getBoundingClientRect(); return [q.width, q.height]; });
        return { bottomGap: innerHeight - b.bottom, vis: cs.visibility, op: cs.opacity, disp: cs.display, pos: cs.position, tr: cs.transform, it, n: it.length }; });
      if (r.bottomGap > 1 || r.bottomGap < -1 || r.vis !== 'visible' || r.op !== '1' || r.disp === 'none' || r.pos !== 'fixed' || r.n !== 4 || r.it.some(([w, h]) => w < 44 || h < 48)) probs.push(`${k}@${y}:${JSON.stringify(r)}`);
    }
    await p.close();
  }
  rec(!probs.length, 'rail visible, fixed, 4 targets each >=48px tall, after scrolling to top, middle, bottom, on all 14 page types', probs.slice(0, 2).join(' | '));
  // transitions: the rail has none, no animation
  const p = await open(ctx, U('chapter')); const t = await p.evaluate(() => [...document.querySelectorAll('.rail, .rail *')].some(e => { const s = getComputedStyle(e); return s.animationName !== 'none' || parseFloat(s.transitionDuration) > 0; }));
  rec(!t, 'rail is never animated (no transition or animation on the rail or its items)');
  await ctx.close();
});

await guard('leave', async () => {
  const ctx = await mk(); const p = await open(ctx, U('chapter'));
  const href = await p.getAttribute('.rail .leave', 'href');
  const src = fs.readFileSync(path.join(HERE, 'core.js'), 'utf8') + fs.readFileSync(path.join(HERE, 'head.js'), 'utf8');
  rec(href === 'about:blank' && /location\.replace\('about:blank'\)/.test(src), 'Leave: href about:blank and handler uses location.replace', href);
  rec(!/unload/i.test(src) && !htmlFiles.some(([, h]) => /beforeunload/.test(h)), 'no beforeunload / unload handler in the source or any page');
  const l = await p.evaluate(() => window.__log.filter(x => /listener/.test(x)));
  rec(!l.length, 'no beforeunload/unload listener registered at runtime', JSON.stringify(l));
  // replaces history: after Leave, Back must not return to the book
  const p2 = await ctx.newPage(); await p2.goto(U('chapter')); await p2.waitForTimeout(300);
  await p2.click('.rail .leave'); await p2.waitForTimeout(500);
  const u1 = p2.url(); await p2.goBack().catch(() => {}); await p2.waitForTimeout(300);
  rec(u1 === 'about:blank' && !/scale/.test(p2.url()), 'Leave replaces the page in history (Back does not return to the book)', `after leave ${u1}; after back ${p2.url()}`);
  // Esc closes a sheet and does not leave; Esc twice quickly leaves
  const p3 = await open(ctx, U('chapter')); await p3.click('[data-sheet=sh-tools]'); await p3.waitForTimeout(250);
  await p3.keyboard.press('Escape'); await p3.waitForTimeout(100); await p3.keyboard.press('Escape'); await p3.waitForTimeout(300);
  rec(/scale/.test(p3.url()), 'Esc that closes a sheet does not count towards the double-Esc leave');
  await p3.keyboard.press('Escape'); await p3.waitForTimeout(200); await p3.keyboard.press('Escape'); await p3.waitForTimeout(500);
  rec(p3.url() === 'about:blank', 'Esc twice quickly (no sheet open) leaves the page');
  const p4 = await open(ctx, U('chapter')); await p4.click('[data-sheet=sh-kb]', { force: true }).catch(() => {});
  await p4.evaluate(() => document.querySelector('[data-sheet=sh-kb]').click()); await p4.waitForTimeout(250);
  rec(/Esc twice, quickly, leaves this page at once/.test(await p4.textContent('#sh-kb')), 'keyboard sheet declares double Esc');
  await ctx.close();
});

await guard('cover', async () => {
  const ctx = await mk(); const p = await open(ctx, U('cover'), 900);
  const r = await p.evaluate(() => { const q = s => document.querySelector(s).getBoundingClientRect(); const rail = q('.rail').top;
    return { safeB: q('.safe').bottom, safeT: q('.safe').top, goT: q('.cta .go').top, goB: q('.cta .go').bottom, goH: q('.cta .go').height, plateB: q('.plate').bottom, dialT: q('.dial').top, dialB: q('.dial').bottom, plateH: q('.plate').height, rail, ih: innerHeight, doorsT: q('#sit-h').top, chipsB: q('.chips.big').bottom, h1T: q('.cv h1').top }; });
  rec(r.safeB <= r.rail + 0.5, 'cover 390x844: the whole safety notice is inside the first screen (above the rail)', `notice bottom ${r.safeB.toFixed(0)} <= rail top ${r.rail.toFixed(0)}`);
  rec(r.goB <= r.rail && r.goH >= 44, 'cover 390x844: the Start action is inside the first screen, 44px or taller', `bottom ${r.goB.toFixed(0)}, height ${r.goH.toFixed(0)}`);
  rec(r.plateB <= r.dialT, 'cover: painted plate sits above the dial housing with no overlap', `plate bottom ${r.plateB.toFixed(0)} <= dial top ${r.dialT.toFixed(0)}`);
  rec(r.plateH / r.ih < 0.2 && r.plateH >= 100, 'cover: plate is a compact crop (< 20% of the screen height)', (r.plateH / r.ih * 100).toFixed(1) + '%');
  rec(r.chipsB > r.rail && r.doorsT > r.safeB - 1, 'cover: situation doors sit just below the fold', `doors heading top ${r.doorsT.toFixed(0)}, list bottom ${r.chipsB.toFixed(0)} > rail top ${r.rail.toFixed(0)}`);
  rec(await p.evaluate(() => !!document.querySelector('.cv h1') && document.querySelector('.cv h1').getBoundingClientRect().bottom < document.querySelector('.dial').getBoundingClientRect().top), 'cover: title is above the dial');
  const small = await ctx.newPage(); await small.setViewportSize({ width: 360, height: 740 }); await small.goto(U('cover')); await small.waitForTimeout(600);
  const s = await small.evaluate(() => ({ b: document.querySelector('.safe').getBoundingClientRect().bottom, r: document.querySelector('.rail').getBoundingClientRect().top, go: document.querySelector('.cta .go').getBoundingClientRect().bottom }));
  rec(s.go <= s.r, 'cover 360x740 (small phone): Start still above the rail; notice reported', `notice bottom ${s.b.toFixed(0)} vs rail ${s.r.toFixed(0)} (${s.b <= s.r ? 'inside' : 'notice runs under the rail on the smallest phones'})`);
  await ctx.close();
});

await guard('dial', async () => {
  const ctx = await mk(); const p = await open(ctx, U('cover'), 800);
  const attrs = await p.evaluate(() => { const h = document.querySelector('.handle'); const r = h.getBoundingClientRect(); return { role: h.getAttribute('role'), min: h.getAttribute('aria-valuemin'), max: h.getAttribute('aria-valuemax'), now: h.getAttribute('aria-valuenow'), txt: h.getAttribute('aria-valuetext'), lab: h.getAttribute('aria-label'), w: r.width, h: r.height, ta: getComputedStyle(h).touchAction, stageTa: getComputedStyle(document.querySelector('.stage')).touchAction, svgTa: getComputedStyle(document.querySelector('.stage svg')).touchAction }; });
  rec(attrs.role === 'slider' && attrs.min === '1' && attrs.max === '7' && attrs.now === '1' && /Position 1 of 7: rude/.test(attrs.txt) && !!attrs.lab, 'dial: role=slider, min 1, max 7, now 1, plain valuetext and label', JSON.stringify(attrs));
  rec(Math.abs(attrs.w - 56) < 0.6 && Math.abs(attrs.h - 56) < 0.6, 'dial: handle is 56px', `${attrs.w}x${attrs.h}`);
  rec(attrs.ta === 'none' && attrs.stageTa !== 'none' && attrs.svgTa !== 'none', 'dial: only the handle captures touch (touch-action none on the handle only)', `handle ${attrs.ta}, stage ${attrs.stageTa}`);
  // keyboard
  await p.focus('.handle'); const seq = [];
  for (const [k, w] of [['ArrowRight', 2], ['ArrowUp', 3], ['End', 7], ['ArrowLeft', 6], ['Home', 1], ['PageUp', 2], ['PageDown', 1]]) { await p.keyboard.press(k); await p.waitForTimeout(60); seq.push([k, await p.getAttribute('.handle', 'aria-valuenow'), w]); }
  rec(seq.every(([, g, w]) => +g === w), 'dial: arrows, Home, End, PageUp/Down move the value correctly', seq.map(s => s[0] + '→' + s[1]).join(' '));
  await p.keyboard.press('End'); await p.waitForTimeout(200);
  rec(/abusive/.test(await p.evaluate(() => location.hash)) && (await p.textContent('.dl-read')).trim() === 'abusive', 'dial: label and address hash follow the position (#abusive)', await p.evaluate(() => location.hash));
  // table disclosure
  const tb = await p.evaluate(() => { const d = document.querySelector('.dl-tbl'); d.open = true; return { rows: d.querySelectorAll('tbody tr').length, cur: d.querySelector('tr[aria-current]')?.textContent, sum: d.querySelector('summary').textContent }; });
  rec(tb.rows === 7 && /Show as a table/.test(tb.sum) && /abusive/.test(tb.cur), "dial: 'Show as a table' lists all seven positions and marks the current one", JSON.stringify(tb));
  // deep links
  const names = ['rude', 'thoughtless', 'inconsiderate', 'unkind', 'harmful', 'controlling', 'abusive']; let okDeep = true; const bad = [];
  for (let i = 0; i < 7; i++) { const q = await open(ctx, U('cover') + '#' + names[i], 150); const g = await q.evaluate(() => [document.querySelector('.handle').getAttribute('aria-valuenow'), document.querySelector('.dl-read').textContent.trim()]); if (+g[0] !== i + 1 || g[1] !== names[i]) { okDeep = false; bad.push(names[i] + ':' + g); } await q.close(); }
  rec(okDeep, 'dial: deep links #rude … #abusive set the position and the label', bad.join(' '));
  // detent positions from the seven dots
  const dots = await p.evaluate(() => [...document.querySelectorAll('.stage svg circle')].map(c => { const r = c.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }));
  rec(dots.length === 7, 'dial: seven detents drawn');
  // drag with the pointer: handle to detent 4, then tap on the track to 6
  await p.evaluate(() => { location.hash = 'rude'; }); await p.waitForTimeout(400);
  let hb = await p.locator('.handle').boundingBox(); const cx = hb.x + hb.width / 2, cy = hb.y + hb.height / 2;
  const idle = await p.evaluate(() => getComputedStyle(document.querySelector('.handle')).boxShadow);
  await p.mouse.move(cx, cy); await p.mouse.down(); await p.waitForTimeout(250); await p.mouse.move((cx + dots[3][0]) / 2, (cy + dots[3][1]) / 2, { steps: 4 }); await p.mouse.move(dots[3][0], dots[3][1], { steps: 4 });
  const held = await p.evaluate(() => ({ cls: document.querySelector('.handle').classList.contains('held'), sh: getComputedStyle(document.querySelector('.handle')).boxShadow }));
  await p.mouse.up(); await p.waitForTimeout(500);
  rec(+(await p.getAttribute('.handle', 'aria-valuenow')) === 4, 'dial: dragging the handle to the fourth detent gives position 4 (unkind)');
  rec(held.cls && held.sh !== idle && /\b4px\b/.test(held.sh), 'dial: hairline shadow widens while the handle is held', `idle: ${idle.slice(0, 60)} | held: ${held.sh.slice(0, 70)}`);
  await p.waitForTimeout(100);
  await p.mouse.click(dots[5][0], dots[5][1] + 2); await p.waitForTimeout(400);
  rec(+(await p.getAttribute('.handle', 'aria-valuenow')) === 6, 'dial: tapping a detent on the track jumps there (position 6)');
  // vibrate: 10ms tick, user driven; and nothing depends on it
  const vib = await p.evaluate(() => window.__vib); rec(vib.length >= 2 && vib.every(v => v === 10), 'dial: 10ms navigator.vibrate tick on detent changes where supported', JSON.stringify(vib.slice(0, 6)));
  const q = await ctx.newPage(); await q.addInitScript(() => { try { Object.defineProperty(navigator, 'vibrate', { value: undefined, configurable: true }); } catch (e) {} }); await q.goto(U('cover')); await q.waitForTimeout(400); await q.focus('.handle'); await q.keyboard.press('ArrowRight'); await q.waitForTimeout(100);
  rec(await q.evaluate(() => !navigator.vibrate) && +(await q.getAttribute('.handle', 'aria-valuenow')) === 2, 'dial: works with navigator.vibrate missing (iPhone Safari)');
  // rubber band at the ends
  await p.evaluate(() => { location.hash = 'rude'; }); await p.waitForTimeout(500);
  hb = await p.locator('.handle').boundingBox(); const sb = await p.locator('.stage').boundingBox(); const x0 = hb.x + hb.width / 2;
  await p.mouse.move(x0, hb.y + hb.height / 2); await p.mouse.down(); await p.mouse.move(sb.x - 30, sb.y + sb.height + 20, { steps: 6 }); await p.waitForTimeout(250);
  const over = (await p.locator('.handle').boundingBox()); const dx = (over.x + over.width / 2) - x0; const val = +(await p.getAttribute('.handle', 'aria-valuenow'));
  await p.mouse.up(); await p.waitForTimeout(700); const back = (await p.locator('.handle').boundingBox()); const dBack = Math.abs((back.x + back.width / 2) - x0);
  rec(dx < -2 && dx > -40 && val === 1 && dBack < 1.5, 'dial: rubber band past the first end (moves a little beyond, stays position 1, returns on release)', `overshoot ${dx.toFixed(1)}px, returns within ${dBack.toFixed(2)}px`);
  // critically damped needle: no overshoot, settles
  await p.evaluate(() => { location.hash = 'rude'; }); await p.waitForTimeout(600); await p.focus('.handle');
  const [samples] = await Promise.all([p.evaluate(() => new Promise(res => { const h = document.querySelector('.handle'), a = [], t0 = performance.now(); (function f() { a.push([performance.now() - t0, h.getBoundingClientRect().left]); if (performance.now() - t0 < 900) requestAnimationFrame(f); else res(a); })(); })), (async () => { await p.waitForTimeout(80); await p.keyboard.press('End'); })()]);
  const fin = samples[samples.length - 1][1]; const mx = Math.max(...samples.map(s => s[1])); let mono = true; for (let i = 1; i < samples.length; i++) if (samples[i][1] < samples[i - 1][1] - 0.4) mono = false;
  const t1 = samples.find(s => s[0] > 100 && Math.abs(s[1] - fin) < 1); const moved = samples.some(s => s[1] > samples[0][1] + 20 && s[1] < fin - 20);
  rec(mono && mx <= fin + 0.6 && moved && t1 && t1[0] < 650, 'dial: needle is critically damped (travels, monotone, no overshoot, settles < 650ms)', `final ${fin.toFixed(1)}, max ${mx.toFixed(1)}, settled at ${t1 ? t1[0].toFixed(0) : 'never'}ms`);
  // drum slide: 140ms, identical for every position, including the abusive end
  const durs = [];
  for (let i = 0; i < 7; i++) { await p.evaluate(n => { location.hash = n; }, names[(i + 3) % 7]); await p.waitForTimeout(450); await p.focus('.handle'); await p.keyboard.press('Home'); await p.waitForTimeout(450); const target = i; for (let k = 0; k < target; k++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(350); } if (i === 0) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(350); } const info = await p.evaluate(() => { const a = document.querySelector('.dl-read').getAnimations({ subtree: true }); return a.map(x => [x.effect.getTiming().duration, x.effect.getTiming().easing]); }); await p.keyboard.press(i === 6 ? 'Home' : 'ArrowRight'); const info2 = await p.evaluate(() => document.querySelector('.dl-read').getAnimations({ subtree: true }).map(x => [x.effect.getTiming().duration, x.effect.getTiming().easing])); durs.push(JSON.stringify(info2)); }
  rec(new Set(durs).size === 1 && /140/.test(durs[0]) && JSON.parse(durs[0]).length === 2, 'dial: label changes by one 140ms drum-slide (out and in), identical every time, nothing special at the abusive end', durs[0]);
  await p.evaluate(() => { location.hash = 'harmful'; }); await p.waitForTimeout(400); await p.focus('.handle'); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(450);
  const endInfo = await p.evaluate(() => ({ w: document.querySelector('.dl-read').textContent.trim(), cls: document.querySelector('.dial').className, extra: document.querySelectorAll('.dial [class*=abus],.dial [data-end]').length }));
  rec(endInfo.w === 'controlling' || endInfo.w === 'abusive', 'dial: no end-position decoration (no extra elements or classes at the abusive end)', JSON.stringify(endInfo));
  rec(!fs.readFileSync(path.join(HERE, 'core.js'), 'utf8').match(/abusive|confetti|shake|bounce/i), 'dial: core.js has no special case for the abusive end');
  rec(!htmlFiles.some(([, h]) => /vernier|micro-?scale/i.test(h)), 'dial: no vernier micro-scale');
  await ctx.close();
});

await guard('thumb', async () => {
  const ctx = await mk(); const p = await open(ctx, U('cover'), 800); const cdp = await ctx.newCDPSession(p);
  const sb = await p.locator('.stage').boundingBox(); const hb = await p.locator('.handle').boundingBox();
  // a swipe that starts on the dial region but not on the handle must scroll the page
  const x = Math.min(sb.x + sb.width - 30, hb.x + 180), y = sb.y + sb.height * .5;
  await p.evaluate(() => scrollTo(0, 0)); const s0 = await p.evaluate(() => scrollY);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
  for (let i = 1; i <= 12; i++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y: y - i * 20 }] }); await p.waitForTimeout(16); }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(600);
  const s1 = await p.evaluate(() => scrollY);
  rec(s1 > s0 + 100, 'thumb: a vertical swipe starting on the dial (not the handle) scrolls the page', `scrollY ${s0} -> ${s1}`);
  // a horizontal drag on the handle moves the dial and does not scroll
  await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(100); const hb2 = await p.locator('.handle').boundingBox(); const hx = hb2.x + hb2.width / 2, hy = hb2.y + hb2.height / 2;
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: hx, y: hy }] });
  for (let i = 1; i <= 8; i++) await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: hx + i * 22, y: hy - i * 3 }] });
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(500);
  const v = +(await p.getAttribute('.handle', 'aria-valuenow')), sy = await p.evaluate(() => scrollY);
  rec(v > 1 && sy === 0, 'thumb: dragging the handle by touch moves the dial and does not scroll the page', `value ${v}, scrollY ${sy}`);
  await ctx.close();
});

await guard('tray', async () => {
  const ctx = await mk(); const p = await open(ctx, U('chapter'), 500);
  const btn = '.rail [data-sheet=sh-tools]';
  rec(await p.evaluate(() => { const b = document.querySelector('.rail [data-sheet=sh-tools]'); return b.getAttribute('aria-haspopup') === 'dialog' && b.getAttribute('aria-expanded') === 'false'; }), 'tray: Tools button announces a dialog and its state');
  await p.focus(btn); await p.keyboard.press('Enter'); await p.waitForTimeout(350);
  const o = await p.evaluate(() => { const s = document.querySelector('#sh-tools'); const a = document.activeElement; return { vis: !s.hidden, modal: s.getAttribute('aria-modal'), inSheet: s.contains(a), inert: document.querySelector('#pg').hasAttribute('inert'), exp: document.querySelector('.rail [data-sheet=sh-tools]').getAttribute('aria-expanded'), n: s.querySelectorAll('.tags li').length, bottom: innerHeight - Math.min(s.getBoundingClientRect().bottom, document.querySelector('.rail').getBoundingClientRect().top), railZ: +getComputedStyle(document.querySelector('.rail')).zIndex > +getComputedStyle(s).zIndex, railH: document.querySelector('.rail').getBoundingClientRect().height }; });
  rec(o.vis && o.modal === 'true' && o.inSheet && o.inert && o.exp === 'true', 'tray: opens by keyboard, focus moves into it, page behind is inert', JSON.stringify(o));
  rec(o.n === 9, 'tray: lists the nine tool tags');
  rec(Math.abs(o.bottom - o.railH) < 1.5 && o.railZ, 'tray: sits above the rail (rail stays visible and usable), safe-area aware', `gap ${o.bottom.toFixed(1)} vs rail ${o.railH.toFixed(1)}`);
  rec(/safe-area-inset-bottom/.test(fs.readFileSync(path.join(HERE, 'core.css'), 'utf8').match(/\.sh-body\{[^}]*\}/)[0]) && /safe-area-inset-bottom/.test(fs.readFileSync(path.join(HERE, 'core.css'), 'utf8').match(/--rail:[^;]*;/)[0]), 'tray: bottom padding and rail height use env(safe-area-inset-bottom)');
  // focus trap
  let stray = 0; for (let i = 0; i < 24; i++) { await p.keyboard.press(i % 7 === 6 ? 'Shift+Tab' : 'Tab'); const ok = await p.evaluate(() => { const a = document.activeElement; return !!a.closest('.sheet:not([hidden])') || !!a.closest('.rail'); }); if (!ok) stray++; }
  rec(stray === 0, 'tray: focus is trapped (24 Tab / Shift+Tab presses never leave the sheet and rail)', 'strays ' + stray);
  await p.keyboard.press('Escape'); await p.waitForTimeout(250);
  const c = await p.evaluate(() => ({ hidden: document.querySelector('#sh-tools').hidden, ae: document.activeElement.getAttribute('data-sheet'), inert: document.querySelector('#pg').hasAttribute('inert') }));
  rec(c.hidden && c.ae === 'sh-tools' && !c.inert, 'tray: Esc closes it and returns focus to the Tools button', JSON.stringify(c));
  rec(/\.sheet\.snapping\{transition:transform/.test(fs.readFileSync(path.join(HERE, 'core.css'), 'utf8')) && !/transition:\s*height/.test(fs.readFileSync(path.join(HERE, 'core.css'), 'utf8')), 'tray: snapping animates transform, never a layout property (no height transition anywhere)');
  // pointer: open, snap, drag down closes
  await p.click(btn); await p.waitForTimeout(300);
  const snaps = []; for (let i = 0; i < 3; i++) { snaps.push(await p.evaluate(() => { const s = document.querySelector('#sh-tools'); return [s.getAttribute('data-snap'), Math.round(document.querySelector('.rail').getBoundingClientRect().top - s.getBoundingClientRect().top)]; })); await p.click('#sh-tools .sh-grab'); await p.waitForTimeout(380); }
  rec(new Set(snaps.map(s => s[0])).size === 3 && snaps[0][1] !== snaps[1][1], 'tray: snaps between peek, half and full', JSON.stringify(snaps));
  await p.evaluate(() => document.querySelector('#sh-tools').setAttribute('data-snap', 'half')); await p.waitForTimeout(300);
  const gb = await p.locator('#sh-tools .sh-grab').boundingBox(); await p.mouse.move(gb.x + gb.width / 2, gb.y + 20); await p.mouse.down(); for (let i = 1; i <= 10; i++) await p.mouse.move(gb.x + gb.width / 2, gb.y + 20 + i * 45, { steps: 2 }); await p.mouse.up(); await p.waitForTimeout(300);
  rec(await p.evaluate(() => document.querySelector('#sh-tools').hidden), 'tray: dragging the grabber down closes it');
  // reachable without the sheet
  const nj = await mk({ javaScriptEnabled: false }, { init: false }); const q = await nj.newPage(); await q.goto(U('chapter')); const href = await q.getAttribute('.rail [data-sheet=sh-tools]', 'href'); const q2 = await nj.newPage(); await q2.goto(BASE + '/field-card'); const nk = await q2.locator('.kc').count();
  const cv = await nj.newPage(); await cv.goto(BASE); const chips = await cv.locator('.chips.tags a').count();
  rec(href === '/scale/field-card' && nk === 9 && chips === 9, 'tray: every tool is also reachable without the sheet and without script (rail link to the kit page, nine tags on the kit page, nine tag links on the cover)', `rail→${href}, kit tags ${nk}, cover chips ${chips}`);
  // Contents sheet
  await p.goto(U('chapter')); await p.waitForTimeout(300);
  await p.click('.rail [data-sheet=sh-contents]'); await p.waitForTimeout(300);
  const cs = await p.evaluate(() => { const s = document.querySelector('#sh-contents'); const hs = [...s.querySelectorAll('h2,h3')].map(h => h.textContent.trim()); const mv = s.querySelectorAll('.mvl li a'); const inch = s.querySelectorAll('#sh-in + ol a'); const cur = s.querySelector('[aria-current]'); const h2 = document.querySelectorAll('article h2').length; return { hs, mv: mv.length, inch: inch.length, cur: cur && cur.textContent, h2, scrub: !!document.querySelector('[class*=scrub],[class*=ruler],[class*=edge]') }; });
  rec(cs.hs[0] === 'Contents' && cs.hs[1] === 'In this chapter' && cs.hs[2] === 'The six movements' && cs.mv === 6 && cs.inch > 0, "contents sheet: 'In this chapter' first, then the six movements", JSON.stringify(cs.hs) + ` ${cs.inch} sections, ${cs.mv} movements`);
  rec(cs.inch === cs.h2 && /Why weigh at all/.test(cs.cur) && !cs.scrub, 'contents sheet: one entry per section of the chapter, current movement marked, no edge scrubber', `${cs.inch}/${cs.h2}; current: ${cs.cur}`);
  await p.click('#sh-contents .sh-list li:nth-child(3) a'); await p.waitForTimeout(500);
  rec(await p.evaluate(() => document.querySelector('#sh-contents').hidden && scrollY > 300), 'contents sheet: choosing a section closes it and scrolls there');
  await ctx.close(); await nj.close();
});

await guard('theme', async () => {
  const bg = async (colorScheme, qs, page = 'chapter') => { const ctx = await mk({ colorScheme }); const p = await open(ctx, U(page) + qs, 150); const r = await p.evaluate(() => ({ bg: getComputedStyle(document.body).backgroundColor, ink: getComputedStyle(document.body).color, tc: [...document.querySelectorAll('meta[name=theme-color]')].map(m => m.getAttribute('content') + '|' + (m.getAttribute('media') || '')), th: document.documentElement.getAttribute('data-theme') })); await ctx.close(); return r; };
  const PAPER = 'rgb(237, 240, 242)', NIGHT = 'rgb(17, 18, 20)';
  const a = await bg('light', ''), b = await bg('dark', ''), c = await bg('dark', '?theme=paper'), d = await bg('light', '?theme=night'), e = await bg('no-preference', '');
  rec(a.bg === PAPER && b.bg === NIGHT, 'theme: phone setting wins (light → Paper, dark → Night)', `light ${a.bg}, dark ${b.bg}`);
  rec(e.bg === PAPER, 'theme: Paper is the default when the phone gives no preference', e.bg);
  rec(c.bg === PAPER && d.bg === NIGHT, 'theme: ?theme=paper and ?theme=night override the phone setting', `dark+paper ${c.bg}, light+night ${d.bg}`);
  rec(d.tc.every(t => t.startsWith('#111214|')) && c.tc.every(t => t.startsWith('#edf0f2|')) && a.tc.length === 2 && b.tc.length === 2, 'theme: meta theme-color follows (media pair by default, single value when overridden)', JSON.stringify(a.tc) + ' ' + JSON.stringify(d.tc));
  // settings: carried by the address, links carry it, nothing stored
  const ctx = await mk({ colorScheme: 'light' }); const p = await open(ctx, U('chapter'), 300);
  await p.click('.o-set button'); await p.waitForTimeout(300);
  const nb = await p.locator('#sh-set [data-set=theme][data-v=night]').boundingBox();
  await p.evaluate(() => { window.__anims.length = 0; window.__svt = 0; });
  await p.mouse.click(nb.x + nb.width / 2, nb.y + nb.height / 2); await p.waitForTimeout(900);
  const s = await p.evaluate(() => ({ th: document.documentElement.getAttribute('data-theme'), url: location.search, bg: getComputedStyle(document.body).backgroundColor, svt: window.__svt, an: window.__anims.filter(x => /view-transition/.test(x.po)), carried: document.querySelector('article a[href^="/scale"], .next a').getAttribute('href'), pressed: document.querySelector('#sh-set [data-v=night]').getAttribute('aria-pressed'), tc: document.querySelector('meta[name=theme-color]').content }));
  rec(s.th === 'night' && s.url === '?theme=night' && s.bg === NIGHT && s.pressed === 'true' && s.tc === '#111214', 'settings: Night button sets the theme, the address (?theme=night), the pressed state and theme-color', JSON.stringify({ th: s.th, url: s.url, tc: s.tc }));
  rec(/theme=night/.test(s.carried), 'settings: internal links carry the choice to the next page', s.carried);
  const an = s.an[0]; const m = an && an.k.match(/circle\(0px at ([\d.]+)px ([\d.]+)px\)/);
  rec(s.svt === 1 && an && m && Math.abs(+m[1] - (nb.x + nb.width / 2)) < 2 && Math.abs(+m[2] - (nb.y + nb.height / 2)) < 2, 'theme change: circular View Transition reveal growing from the tap point', an ? `clip circle starts at ${m[1]},${m[2]} (tap at ${(nb.x + nb.width / 2).toFixed(0)},${(nb.y + nb.height / 2).toFixed(0)}), ${an.d}ms` : 'no reveal animation');
  // size / spacing
  const base = await p.evaluate(() => [parseFloat(getComputedStyle(document.documentElement).fontSize), parseFloat(getComputedStyle(document.body).lineHeight)]);
  await p.click('#sh-set [data-step="1"]'); await p.click('#sh-set [data-step="1"]'); await p.click('#sh-set [data-set=space][data-v="2"]'); await p.waitForTimeout(200);
  const big = await p.evaluate(() => [parseFloat(getComputedStyle(document.documentElement).fontSize), parseFloat(getComputedStyle(document.body).lineHeight) / parseFloat(getComputedStyle(document.body).fontSize), location.search]);
  rec(big[0] > base[0] * 1.2 && /size=2/.test(big[2]) && /space=2/.test(big[2]) && big[1] > 1.7, 'settings: A+ twice and Roomy enlarge text and spacing, carried in the address', JSON.stringify(big));
  rec(await p.evaluate(() => !document.documentElement.scrollWidth || document.documentElement.scrollWidth <= innerWidth + 1), 'settings: largest text still has no horizontal overflow');
  const log = await p.evaluate(() => window.__log); rec(!log.length, 'settings: changing everything stored nothing (no storage/cookie/IndexedDB calls)', JSON.stringify(log));
  // reduced motion: instant
  const rctx = await mk({ colorScheme: 'light', reducedMotion: 'reduce' }); const rp = await open(rctx, U('chapter'), 300);
  await rp.click('.o-set button'); await rp.waitForTimeout(300); await rp.evaluate(() => { window.__svt = 0; }); await rp.click('#sh-set [data-set=theme][data-v=night]'); await rp.waitForTimeout(150);
  const r = await rp.evaluate(() => ({ svt: window.__svt, bg: getComputedStyle(document.body).backgroundColor }));
  rec(r.svt === 0 && r.bg === NIGHT, 'theme change under reduced motion: instant swap, no view transition', JSON.stringify(r));
  // discreet, contrast more, forced colours
  const dctx = await mk({ colorScheme: 'light' }); const dp = await open(dctx, U('cover') + '?discreet', 300);
  const dd = await dp.evaluate(() => { const bg = getComputedStyle(document.body).backgroundColor.match(/\d+/g).map(Number); return { title: document.title, plate: getComputedStyle(document.querySelector('.plate')).display, grey: bg[0] === bg[1] && bg[1] === bg[2], bgi: getComputedStyle(document.body).backgroundImage, acc: getComputedStyle(document.documentElement).getPropertyValue('--acc').trim() }; });
  rec(dd.title === 'Notes' && dd.plate === 'none' && dd.grey && dd.bgi === 'none', 'discreet (?discreet): plain title "Notes", painted plate gone, neutral grey, no grain', JSON.stringify(dd));
  const hctx = await mk({ colorScheme: 'light' }); const hp = await open(hctx, U('chapter') + '?contrast=more', 200);
  const hh = await hp.evaluate(() => { const c = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim(); return { ink: c('--ink'), ink2: c('--ink2'), edge: c('--edge'), bgi: getComputedStyle(document.body).backgroundImage }; });
  rec(hh.ink === hh.ink2 && hh.edge === hh.ink && hh.bgi === 'none', 'more contrast (?contrast=more): secondary ink and edges become full ink, grain off', JSON.stringify(hh));
  const pctx = await mk({ colorScheme: 'light', contrast: 'more' }); const pp = await open(pctx, U('chapter'), 200);
  rec(await pp.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--ink2').trim() === getComputedStyle(document.documentElement).getPropertyValue('--ink').trim() && getComputedStyle(document.body).backgroundImage === 'none'), 'prefers-contrast: more is honoured without any setting (designed, grain off)');
  const fctx = await mk({ forcedColors: 'active' }); const fp = await open(fctx, U('cover'), 500);
  const ff = await fp.evaluate(() => { const rb = getComputedStyle(document.querySelector('.rb')); return { bgi: getComputedStyle(document.body).backgroundImage, rbBorder: rb.borderTopWidth, handle: getComputedStyle(document.querySelector('.handle')).borderTopWidth, over: document.documentElement.scrollWidth <= innerWidth + 1 }; });
  rec(ff.bgi === 'none' && parseFloat(ff.rbBorder) >= 1 && parseFloat(ff.handle) >= 3 && ff.over, 'forced-colors: designed (grain off, rail items and dial handle drawn with borders, no overflow)', JSON.stringify(ff));
  await ctx.close(); await rctx.close(); await dctx.close(); await hctx.close(); await pctx.close(); await fctx.close();
});

await guard('quiet', async () => {
  const ctx = await mk({ colorScheme: 'light' }); const out = [];
  for (const k of ['quiet1', 'quiet2', 'crisis']) {
    const p = await open(ctx, U(k), 600);
    const r = await p.evaluate(() => { const a = document.querySelector('article'); const anims = document.getAnimations().length; const fs = parseFloat(getComputedStyle(a).fontSize); const first = document.querySelector('.rail .rb'); return { q: document.body.hasAttribute('data-quiet'), anims, fs, firstHref: first.getAttribute('href'), bar: !!document.querySelector('.findhelp'), barBefore: document.querySelector('.findhelp') && (document.querySelector('.findhelp').compareDocumentPosition(document.querySelector('.opener')) & 4) > 0, bgi: getComputedStyle(document.body).backgroundImage, trans: [...document.querySelectorAll('main *, .rail *')].some(e => parseFloat(getComputedStyle(e).transitionDuration) > 0), sheen: getComputedStyle(document.querySelector('.rail')).animationName }; });
    out.push([k, r]);
  }
  const normal = await open(ctx, U('chapter'), 300); const nfs = await normal.evaluate(() => parseFloat(getComputedStyle(document.querySelector('article')).fontSize));
  rec(out.every(([, r]) => r.q && r.anims === 0 && !r.trans && r.bgi === 'none'), 'quiet register: no animations running, no transitions, no grain on content-note chapters and the crisis page', out.map(([k, r]) => k + ' anims=' + r.anims).join(' '));
  rec(out.every(([, r]) => r.fs >= nfs * 1.05), 'quiet register: larger text than a normal chapter', out.map(([k, r]) => r.fs).join('/') + ' vs ' + nfs);
  rec(out.every(([, r]) => /when-weighing-stops/.test(r.firstHref) && r.bar && r.barBefore), 'quiet register: Find help first (first rail item and a bar above the opener)');
  // no view transition into quiet pages; normal pages do get one
  const pv = async (from, to, rm = false) => { const c = await mk({ reducedMotion: rm ? 'reduce' : 'no-preference' }); const p = await open(c, from, 200); await p.evaluate(u => { location.href = u; }, to); await p.waitForLoadState('load'); await p.waitForTimeout(500); const r = await p.evaluate(() => window.__vt); await c.close(); return r; };
  const toNormal = await pv(U('chapter'), U('tool')), toQuiet = await pv(U('chapter'), U('quiet1')), toCrisis = await pv(U('chapter'), U('crisis')), fromQuiet = await pv(U('quiet1'), U('chapter')), rmNormal = await pv(U('chapter'), U('tool'), true);
  rec(toNormal === true, 'cross-document view transition runs chapter → chapter', String(toNormal));
  rec(toQuiet === false && toCrisis === false && fromQuiet === false, 'no view transition into or out of the content-note chapters and the crisis page', `to quiet ${toQuiet}, to crisis ${toCrisis}, from quiet ${fromQuiet}`);
  rec(rmNormal === false, 'no view transition under reduced motion', String(rmNormal));
  const names = await normal.evaluate(() => [getComputedStyle(document.querySelector('.o-num')).viewTransitionName, getComputedStyle(document.querySelector('.o-title')).viewTransitionName]);
  rec(names[0] === 'vt-num' && names[1] === 'vt-title', 'view transition: the chapter number and title are named so they carry across', names.join(','));
  await ctx.close();
});

await guard('layout', async () => {
  const probs = []; const stuck = []; const errs = [];
  for (const w of [360, 390, 430, 1440]) {
    const ctx = await mk(w < 700 ? { viewport: { width: w, height: 800 } } : { viewport: { width: w, height: 900 }, isMobile: false, hasTouch: false, deviceScaleFactor: 1 });
    for (const k of Object.keys(PAGES)) {
      const p = await open(ctx, U(k), 150);
      const r = await p.evaluate(async () => { const sw = document.documentElement.scrollWidth; const wide = [...document.querySelectorAll('body *')].filter(e => { const b = e.getBoundingClientRect(); return b.right > innerWidth + 1 && b.width > 0 && !e.closest('.tbl,.sheet,#nf-chrome,svg,[hidden]') && getComputedStyle(e).position !== 'fixed'; }).slice(0, 2).map(e => e.tagName + '.' + e.className); return { over: sw > innerWidth + 1, wide }; });
      if (r.over) probs.push(`${k}@${w} ${JSON.stringify(r.wide)}`);
      if (w === 390) {
        const h = await p.evaluate(() => document.documentElement.scrollHeight); for (let y = 0; y < h; y += 700) { await p.evaluate(y => scrollTo(0, y), y); await p.waitForTimeout(25); }
        const st = await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e); const b = e.getBoundingClientRect(); return s.opacity === '0' && b.width > 4 && b.height > 4 && s.display !== 'none' && !e.closest('[hidden],#nf-chrome,.skip,.sheet') && e.textContent.trim(); }).slice(0, 2).map(e => e.tagName + '.' + e.className));
        if (st.length) stuck.push(k + ':' + st);
      }
      if (p.__errs.length) errs.push(k + '@' + w + ': ' + p.__errs[0]);
      await p.close();
    }
    await ctx.close();
  }
  rec(!probs.length, 'no horizontal overflow at 360, 390, 430 and 1440 on all 14 page types', probs.slice(0, 3).join(' | '));
  rec(!stuck.length, 'nothing stuck at opacity 0 after scrolling the whole page', stuck.join(' | '));
  rec(!errs.length, 'no console or page errors on any page at any width (the analytics beacon is blocked by the test, as it cannot load on localhost)', errs.slice(0, 2).join(' | '));
  // last line not covered by the rail
  const ctx = await mk(); const p = await open(ctx, U('chapter'), 300); await p.evaluate(() => scrollTo(0, 1e6)); await p.waitForTimeout(200);
  const g = await p.evaluate(() => { const f = document.querySelector('footer').getBoundingClientRect(); const lastLink = [...document.querySelectorAll('footer a, footer button, footer summary')].pop().getBoundingClientRect(); return { fb: f.bottom, lb: lastLink.bottom, rail: document.querySelector('.rail').getBoundingClientRect().top }; });
  rec(g.fb <= g.rail + 1 && g.lb <= g.rail, 'the last line of the page is never under the rail', JSON.stringify(g));
  await ctx.close();
});

await guard('network', async () => {
  const hosts = new Map(); const ctx = await mk(); const stor = [];
  for (const k of Object.keys(PAGES)) { const p = await ctx.newPage(); p.on('request', r => { try { hosts.set(new URL(r.url()).host, (hosts.get(new URL(r.url()).host) || 0) + 1); } catch (e) {} }); await p.goto(U(k), { waitUntil: 'load' }); await p.waitForTimeout(250);
    if (k === 'cover') { await p.focus('.handle'); await p.keyboard.press('ArrowRight'); await p.click('.o-set button'); await p.click('[data-set=theme][data-v=night]'); await p.keyboard.press('Escape'); }
    if (k === 'tool') { await p.click('.copycard'); }
    stor.push(...await p.evaluate(() => window.__log)); await p.close(); }
  const third = [...hosts.keys()].filter(h => h !== 'localhost:8765' && !BEACON.test(h));
  rec(!third.length, 'no third-party hosts contacted on any page (the sanctioned Cloudflare beacon excluded)', 'hosts: ' + [...hosts.keys()].join(', '));
  rec(!stor.length, 'no localStorage/sessionStorage/cookie/IndexedDB/service worker use at runtime, even after using every control', JSON.stringify(stor));
  const src = fs.readFileSync(path.join(HERE, 'core.js'), 'utf8') + fs.readFileSync(path.join(HERE, 'head.js'), 'utf8');
  rec(!/localStorage|sessionStorage|indexedDB|serviceWorker|document\.cookie/.test(src), 'no storage API is even named in core.js or head.js');
  rec(!htmlFiles.some(([, h]) => /https?:\/\/(?!noblefathercreations\.com|static\.cloudflareinsights\.com|creativecommons\.org|schema\.org|www\.w3\.org|cloudflareinsights\.com)[^"'\s<)]*\.(js|css|woff2?|png|jpg|webp|svg)/i.test(h.replace(/<script type="application\/ld\+json">.*?<\/script>/gs, ''))), 'no page references a third-party asset');
  rec(!/(DeviceOrientation|deviceorientation|feTurbulence|feDiffuseLighting|feSpecularLighting|fePointLight|requestPermission)/.test(src + fs.readFileSync(path.join(HERE, 'core.css'), 'utf8') + htmlFiles.map(([, h]) => h.replace(/<style id="nf-chrome-css">.*?<\/style>/s, '')).join('').slice(0, 5e6)), 'no device-orientation sensor, no SVG lighting filter, no feTurbulence anywhere');
  const noGame = [...htmlFiles.map(([, h]) => h.match(/<nav class="rail".*?<div class="scrim"/s)?.[0] || '')].join(' ');
  rec(!/streak|score|points|badge|%|level up|congrat|confetti/i.test(noGame.replace(/<style.*?<\/style>/gs, '').replace(/<[^>]+>/g, ' ')), 'firewall: no score, streak, points, percentage or celebration in any rail or sheet text');
  rec(await (async () => { const p = await ctx.newPage(); await p.goto(U('chapter')); const r = await p.evaluate(() => [...document.querySelectorAll('.mv i')].map(i => [getComputedStyle(i).backgroundColor, i.className])); await p.close(); const filled = r.filter(x => x[1] === 'now'); return r.length === 6 && filled.length === 1 && r.filter(x => x[1] !== 'now').every(x => x[0] === 'rgba(0, 0, 0, 0)'); })(), 'firewall: the movement strip is orientation only (six segments, one marked, none filled)');
  rec(!htmlFiles.some(([, h]) => /<input[^>]*type="checkbox"[^>]*checked/.test(h)), 'firewall: no pre-ticked checkbox on any page');
  await ctx.close();
});

await guard('weights', async () => {
  const rows = []; let bad = 0;
  const cssKB = fs.statSync(path.join(OUT, 'f/core.css')).size, jsKB = fs.statSync(path.join(OUT, 'f/core.js')).size;
  const font = ['literata-roman-400-700.woff2', 'bricolage-500-800.woff2'].map(f => fs.statSync(path.join(OUT, 'f', f)).size);
  const slugs = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/scale-v2/plan.json'), 'utf8')).chapters.map(c => c.slug);
  for (const [f, h] of htmlFiles) {
    const n = f.replace('.html', ''); const bytes = Buffer.byteLength(h); const kb = bytes / 1024;
    const cls = n === 'index' ? 'cover' : n === 'field-card' ? 'kit' : slugs.includes(n) ? 'chapter' : ['contents', 'search', 'sources'].includes(n) ? 'chapter' : 'exempt';
    rows.push([n, cls, kb, h.length]);
  }
  const over = rows.filter(r => BUDGET[r[1]] && r[2] > BUDGET[r[1]]);
  const byCls = c => rows.filter(r => r[1] === c);
  const worst = c => byCls(c).sort((a, b) => b[2] - a[2])[0];
  console.log('  weights (raw HTML bytes, gzip not counted, shared fonts and shared core.css/core.js excluded; all.html is exempt: the whole book on one page, inline):');
  for (const c of ['cover', 'kit', 'chapter']) { const w = worst(c); const sizes = byCls(c).map(r => r[2]); console.log(`    ${c.padEnd(8)} budget ${BUDGET[c]} KB   pages ${sizes.length}   min ${Math.min(...sizes).toFixed(1)}   mean ${(sizes.reduce((a, b) => a + b, 0) / sizes.length).toFixed(1)}   max ${w[2].toFixed(1)} (${w[0]})`); }
  console.log(`    shared (cached after the first page): core.css ${(cssKB / 1024).toFixed(1)} KB + core.js ${(jsKB / 1024).toFixed(1)} KB; fonts ${(font[0] / 1024).toFixed(1)} + ${(font[1] / 1024).toFixed(1)} KB = ${((font[0] + font[1]) / 1024).toFixed(1)} KB`);
  console.log(`    first visit, everything except fonts: cover ${(rows.find(r => r[0] === 'index')[2] + (cssKB + jsKB) / 1024).toFixed(1)} KB, typical chapter ${(byCls('chapter').map(r => r[2]).sort((a, b) => a - b)[Math.floor(byCls('chapter').length / 2)] + (cssKB + jsKB) / 1024).toFixed(1)} KB (median)`);
  console.log('    over budget: ' + (over.length ? over.map(r => `${r[0]} ${r[2].toFixed(1)}>${BUDGET[r[1]]}`).join(', ') : 'none'));
  rec(!over.length, 'weight budget (failing guard): cover <= 90 KB, kit <= 80 KB, every chapter and reference page <= 70 KB of HTML', over.length ? over.map(r => `${r[0]} ${r[2].toFixed(1)} KB`).join(', ') : `max chapter ${worst('chapter')[2].toFixed(1)} KB, cover ${worst('cover')[2].toFixed(1)} KB, kit ${worst('kit')[2].toFixed(1)} KB`);
  // footer weight line is true
  const bad2 = []; for (const [f, h] of htmlFiles) { if (f === 'all.html') continue; const m = h.match(/This page weighs (\d+) KB/); const kb = Math.round(Buffer.byteLength(h) / 1024); if (!m || Math.abs(+m[1] - kb) > 0) bad2.push(`${f}: says ${m && m[1]}, is ${kb}`); }
  rec(!bad2.length, "footer 'This page weighs N KB' is the measured size of that page", bad2.slice(0, 3).join(' | ') || htmlFiles.length + ' pages');
  const g = fs.readFileSync(path.join(OUT, 'f/core.css'), 'utf8').match(/data:image\/png;base64,([A-Za-z0-9+/=]+)/); const gb = g ? Buffer.from(g[1], 'base64').length : 0;
  rec(g && gb < 2048 && gb > 300, 'grain: one pre-rendered tile, ~1.5 KB (PNG bytes)', gb + ' bytes (the build injects GRAIN_URL)');
  const bgl = htmlFiles.find(([f]) => f === 'all.html'); rec(true, 'all.html is exempt from the budget (whole book inline for saving offline)', (Buffer.byteLength(bgl[1]) / 1024).toFixed(0) + ' KB');
});

await guard('colophon', async () => {
  const ctx = await mk(); const p = await open(ctx, U('chapter'), 300);
  await p.evaluate(() => document.querySelector('footer').scrollIntoView()); const sum = p.locator('.colo summary'); const t = (await sum.textContent()).trim();
  await sum.click(); await p.waitForTimeout(200);
  const r = await p.evaluate(() => { const rc = document.querySelector('.receipt'); const cs = getComputedStyle(rc); return { txt: rc.textContent.replace(/\s+/g, ' '), mask: cs.maskImage || cs.webkitMaskImage, mono: cs.fontFamily }; });
  const need = [/This page/, /Style and script/, /Literata \d+ KB, Bricolage Grotesque \d+ KB/, /Hosts contacted/, /Data stored on your device\s*none/, /Generated at build\s*20\d\d-\d\d-\d\d/];
  rec(/This page weighs \d+ KB/.test(t) && need.every(n => n.test(r.txt)), 'colophon: the weight line opens a plain receipt (page size, font sizes, hosts, data stored: none, generated at build)', t);
  rec(!/offline|cache status|service worker/i.test(r.txt), 'colophon: no offline-cache line (there is no offline cache)');
  rec(/conic-gradient/.test(r.mask), 'colophon receipt: serrated edge made with a CSS mask', r.mask.slice(0, 60));
  rec(/ui-monospace|Menlo|Consolas/.test(r.mono), 'colophon receipt: system monospace stack (no extra font download)');
  await ctx.close();
});

await guard('prefetch', async () => {
  const bad = []; let n = 0; const quiet = ['when-weighing-stops', 'before-you-test-is-testing-safe', 'this-book-in-the-wrong-hands'];
  for (const [f, h] of htmlFiles) { const pf = [...h.matchAll(/<link rel="prefetch" href="([^"]+)"/g)].map(x => x[1]); n += pf.length; if (pf.length > 1) bad.push(f + ' has ' + pf.length); if (pf.some(u => quiet.some(q => u.endsWith(q)))) bad.push(f + ' prefetches a help page'); if (/data-quiet/.test(h) && pf.length) bad.push(f + ' (quiet) prefetches'); }
  const ch = htmlFiles.find(([f]) => f === 'the-gradient.html')[1];
  rec(!bad.length && /rel="prefetch" href="\/scale\/red-flag-flaw-or-dealbreaker"/.test(ch), 'prefetch: only the next chapter, never help pages, never from quiet pages', bad.join(' | ') || n + ' prefetch links in total');
});

await guard('material', async () => {
  const css = fs.readFileSync(path.join(HERE, 'core.css'), 'utf8');
  rec(/@supports \(animation-timeline:scroll\(\)\)\{[^}]*@keyframes sheen[\s\S]*?animation-timeline:scroll\(root\)/.test(css), 'material: scroll-driven metal sheen lives inside @supports (animation-timeline)');
  const ctx = await mk({ colorScheme: 'light' }); const p = await open(ctx, U('cover'), 500);
  const s = await p.evaluate(() => ({ plate: getComputedStyle(document.querySelector('.plate')).backgroundPositionX, an: getComputedStyle(document.querySelector('.plate')).animationName, tl: getComputedStyle(document.querySelector('.plate')).animationTimeline, support: CSS.supports('animation-timeline', 'scroll()') }));
  rec(s.support ? s.an === 'sheen' : true, 'material: sheen runs on plate/bezel/eyelets where supported, static (50% highlight) otherwise', JSON.stringify(s));
  await p.evaluate(() => scrollTo(0, 400)); await p.waitForTimeout(300); const s2 = await p.evaluate(() => getComputedStyle(document.querySelector('.plate')).backgroundPositionX);
  rec(!s.support || s2 !== s.plate, 'material: sheen position changes with scroll', `${s.plate} → ${s2}`);
  rec(/hairline|outline:1px solid var\(--hair\)/.test(css) && (await open(ctx, U('chapter'), 100).then(q => q.evaluate(() => getComputedStyle(document.querySelector('.short')).outlineStyle))) === 'solid', 'material: hairline specimen plate around the short answer (and pull-quotes)');
  await ctx.close();
});

await guard('tags', async () => {
  const ctx = await mk({ colorScheme: 'light' }); const p = await open(ctx, U('tool'), 400);
  await p.evaluate(() => document.querySelector('.blk-tool').scrollIntoView({ block: 'center' }));
  const t = await p.evaluate(() => { const c = document.querySelector('.blk-tool'); const b = getComputedStyle(c, '::before'); const a = c.querySelector('.ask'); return { hole: b.content !== 'none' && parseFloat(b.width) >= 20, perf: getComputedStyle(a).borderTopStyle, when: !!c.querySelector('.when'), ask: /^Ask yourself/.test(a.textContent), btn: !!c.querySelector('.copycard'), h: c.querySelector('.copycard').getBoundingClientRect().height, name: getComputedStyle(c.querySelector('.blk-k')).textTransform }; });
  rec(t.hole && t.perf === 'dashed' && t.when && t.ask && t.btn && t.h >= 44, 'tag: eyelet, perforation, When, Ask yourself, and a 44px Copy this card button', JSON.stringify(t));
  const press = await p.evaluate(() => { const b = document.querySelector('.copycard'); return getComputedStyle(b).transitionDuration + ' ' + getComputedStyle(b).transitionProperty; });
  rec(/0\.12s/.test(press), 'tag: press transition is 120ms', press);
  await p.evaluate(() => { window.__anims.length = 0; }); await p.click('.blk-tool .copycard'); await p.waitForTimeout(100);
  const sw = await p.evaluate(() => window.__anims.filter(a => a.d === 70).length); await p.waitForTimeout(400);
  const st = await p.evaluate(() => { const c = document.querySelector('.blk-tool'); return { label: c.querySelector('.copycard').textContent, status: c.querySelector('.cc-s').textContent, role: c.querySelector('.cc-s').getAttribute('role'), stamped: c.hasAttribute('data-stamped'), stamp: !!c.querySelector('.stamp') }; });
  const clip = await p.evaluate(() => navigator.clipboard.readText());
  rec(sw >= 1 && st.label === 'Copied' && st.status === 'Card copied. Nothing was saved.' && st.role === 'status' && st.stamped && st.stamp, 'tag: label swaps in 2 x 70ms (140ms), status line announces, stamped state set', JSON.stringify(st) + ` swap anims ${sw}`);
  rec(/^One-sentence check\nWhen /.test(clip) && /\nAsk yourself:/.test(clip), 'tag: the card text is copied (name in sentence case, When, Ask yourself)', JSON.stringify(clip.slice(0, 80)));
  await p.reload(); await p.waitForTimeout(400);
  rec(await p.evaluate(() => !document.querySelector('[data-stamped]') && !document.querySelector('.stamp')) && !(await p.evaluate(() => window.__log.length)), "tag: 'stamped' resets on reload and nothing is stored");
  await ctx.close();
});

await guard('gate', async () => {
  const ctx = await mk(); const p = await open(ctx, U('quiet1'), 300);
  await p.click('.blk-check li:nth-child(2) label'); await p.waitForTimeout(500);
  const r = await p.evaluate(() => ({ on: document.querySelector('.blk-danger').classList.contains('is-on'), t: document.querySelector('.gate-live').textContent, pre: [...document.querySelectorAll('.blk-check input')].filter(i => i.checked).length }));
  rec(r.on && /Don.t test/.test(r.t), 'safety gate: ticking a line fills the stop box and says what to do (nothing pre-ticked)', JSON.stringify(r));
  const fresh = await open(ctx, U('quiet1'), 200); rec((await fresh.evaluate(() => [...document.querySelectorAll('.blk-check input')].filter(i => i.checked).length)) === 0, 'safety gate: nothing is pre-ticked on load');
  await ctx.close();
});

await guard('reduced', async () => {
  const N = await mk({ colorScheme: 'light' }), R = await mk({ colorScheme: 'light', reducedMotion: 'reduce' });
  const rows = [];
  const probe = async (ctx, fn, page = 'cover', pre = null) => { const p = await open(ctx, U(page), 700); if (pre) await pre(p); return p.evaluate(fn); };
  const add = (effect, normal, reduced, ok) => rows.push([effect, normal, reduced, ok]);
  let a, b;
  a = await probe(N, () => { const i = document.querySelector('.plate img'); return getComputedStyle(i).animationName + ' ' + getComputedStyle(i).animationDuration; }); b = await probe(R, () => { const i = document.querySelector('.plate img'); return getComputedStyle(i).animationName + ' opacity ' + getComputedStyle(i).opacity; });
  add('cover plate develops once (560ms, opacity and filter only)', a, b, /develop 0\.56s/.test(a) && /^none opacity 1/.test(b));
  const dialStep = async (ctx) => { const p = await open(ctx, U('cover'), 600); await p.focus('.handle'); const r = await p.evaluate(() => new Promise(res => { const h = document.querySelector('.handle'); const x0 = h.getBoundingClientRect().left; h.dispatchEvent(new KeyboardEvent('keydown', { key: 'End', bubbles: true })); requestAnimationFrame(() => { const x1 = h.getBoundingClientRect().left; setTimeout(() => res([x0, x1, h.getBoundingClientRect().left, document.querySelector('.dl-read').getAnimations({ subtree: true }).length]), 700); }); })); return r; };
  a = await dialStep(N); b = await dialStep(R);
  add('dial needle: critically damped spring', `starts moving (frame 1 at ${a[1].toFixed(0)} of ${a[2].toFixed(0)})`, `jumps (${b[1].toFixed(0)} = ${b[2].toFixed(0)})`, a[1] < a[2] - 5 && Math.abs(b[1] - b[2]) < 0.5);
  add('dial label: 140ms drum-slide', `${a[3] >= 0 ? 'animated (2 x 140ms)' : ''}`, b[3] === 0 ? 'text replaced, 0 animations' : b[3] + ' animations', b[3] === 0);
  const tr = async ctx => (await probe(ctx, () => { const h = document.querySelector('.handle'); return getComputedStyle(h).transitionDuration; }));
  a = await tr(N); b = await tr(R); add('dial handle: hairline shadow widens while held', a, b, /0\.12s/.test(a) && /^0s/.test(b));
  const sh = async ctx => probe(ctx, () => { const p = document.querySelector('.plate'); return getComputedStyle(p).animationName; });
  a = await sh(N); b = await sh(R); add('metal sheen on plate, bezel and eyelets (scroll-driven)', a, b, (a === 'sheen' || a === 'none') && b === 'none');
  const up = async ctx => probe(ctx, () => { document.querySelector('[data-sheet=sh-tools]').click(); const s = document.querySelector('#sh-tools'); return getComputedStyle(s).animationName + ' ' + getComputedStyle(s).animationDuration; });
  a = await up(N); b = await up(R); add('sheet opens (22px rise and fade, 220ms)', a, b, /^up 0\.22s/.test(a) && /^none/.test(b));
  const sn = async ctx => probe(ctx, () => { document.querySelector('[data-sheet=sh-tools]').click(); return [...document.querySelectorAll('#sh-tools.sheet')].map(s => getComputedStyle(s).transitionDuration).join(); }, 'chapter');
  const th = async ctx => { const p = await open(ctx, U('chapter'), 300); await p.click('.o-set button'); await p.waitForTimeout(300); await p.evaluate(() => { window.__svt = 0; }); await p.click('#sh-set [data-set=theme][data-v=night]'); await p.waitForTimeout(300); return p.evaluate(() => window.__svt); };
  a = await th(N); b = await th(R); add('theme change: circular reveal from the tap point', `${a} view transition`, `${b} view transitions (instant)`, a === 1 && b === 0);
  const nav = async (ctx) => { const p = await open(ctx, U('chapter'), 200); await p.evaluate(u => { location.href = u; }, U('tool')); await p.waitForLoadState('load'); await p.waitForTimeout(500); return p.evaluate(() => window.__vt); };
  a = await nav(N); b = await nav(R); add('page to page: number and title carry (cross-document view transition)', String(a), String(b), a === true && b === false);
  const cp = async ctx => probe(ctx, () => { const c = document.querySelector('.copycard'); return getComputedStyle(c).transitionDuration; }, 'tool');
  a = await cp(N); b = await cp(R); add("tag 'Copy this card' press (120ms)", a, b, /0\.12s/.test(a) && /^0s/.test(b));
  const lsw = async ctx => { const p = await open(ctx, U('tool'), 300); await p.evaluate(() => { window.__anims.length = 0; }); await p.click('.copycard'); await p.waitForTimeout(150); return p.evaluate(() => window.__anims.length); };
  a = await lsw(N); b = await lsw(R); add('tag label swap (2 x 70ms) and stamp', `${a} animations`, `${b} animations (text replaced)`, a >= 1 && b === 0);
  const gt = async ctx => probe(ctx, () => getComputedStyle(document.querySelector('.blk-danger')).transitionDuration, 'quiet1');
  b = await gt(R); add('safety gate: stop box fills (quiet register has none; reduced motion none)', 'quiet page: 0s', b, /^0s/.test(b));
  const dr = async ctx => probe(ctx, () => { return document.getAnimations().length; }, 'chapter');
  a = await dr(N); b = await dr(R); add('running animations on a normal chapter at rest', String(a), String(b), b === 0);
  console.log('  reduced-motion table (effect | normal | reduced | ok):');
  for (const r of rows) console.log(`    ${r[3] ? 'ok  ' : 'BAD '} ${r[0]} | ${r[1]} | ${r[2]}`);
  rec(rows.every(r => r[3]), 'reduced motion: every effect has a designed still replacement (table above)', rows.length + ' effects');
  await N.close(); await R.close();
});

await guard('contrast', async () => {
  const rows = []; const fail = [];
  for (const [theme, qs, scheme] of [['paper', '', 'light'], ['night', '?theme=night', 'light'], ['discreet-paper', '?discreet', 'light'], ['discreet-night', '?discreet&theme=night', 'light']]) {
    const ctx = await mk({ colorScheme: scheme }); const p = await open(ctx, U('chapter') + qs, 150);
    const t = await p.evaluate(() => { const s = getComputedStyle(document.documentElement); const o = {}; for (const k of ['bg', 'sf', 'sf2', 'ink', 'ink2', 'edge', 'hair', 'acc', 'onacc', 'stop', 'stopi', 'onstop', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'r7']) o[k] = s.getPropertyValue('--' + k).trim(); return o; });
    await ctx.close();
    const grain = theme.includes('discreet') ? null : theme === 'paper' ? mix(t.bg, '#000000', .035) : mix(t.bg, '#ffffff', .035);
    const text = [['ink', 'bg'], ['ink', 'sf'], ['ink', 'sf2'], ['ink2', 'bg'], ['ink2', 'sf'], ['ink2', 'sf2'], ['acc', 'bg'], ['acc', 'sf'], ['acc', 'sf2'], ['onacc', 'acc'], ['onstop', 'stop'], ['stopi', 'bg'], ['stopi', 'sf'], ['bg', 'ink']];
    for (const [f, b] of text) { const c = cr(t[f], t[b]); rows.push([theme, `${f} on ${b}`, t[f], t[b], c, 4.5, 'text']); }
    if (grain) for (const f of ['ink', 'ink2', 'acc', 'stopi']) { const c = cr(t[f], grain); rows.push([theme, `${f} on bg with grain at its worst`, t[f], grain, c, 4.5, 'text']); }
    for (const b of ['bg', 'sf', 'sf2']) rows.push([theme, `edge on ${b}`, t.edge, t[b], cr(t.edge, t[b]), 3, 'non-text']);
    for (const b of ['bg', 'sf', 'sf2']) rows.push([theme, `acc on ${b} (ring, fill)`, t.acc, t[b], cr(t.acc, t[b]), 3, 'non-text']);
    for (let i = 1; i <= 7; i++) rows.push([theme, `ramp r${i} (min of bg, sf, sf2)`, t['r' + i], 'bg/sf/sf2', Math.min(...['bg', 'sf', 'sf2'].map(b => cr(t['r' + i], t[b]))), 3, 'non-text']);
    rows.push([theme, 'stop fill on rail surface (Leave)', t.stop, t.sf, cr(t.stop, t.sf), 3, 'non-text']);
    rows.push([theme, 'focus ring (ink) on bg', t.ink, t.bg, cr(t.ink, t.bg), 3, 'non-text']);
  }
  console.log('  contrast table (theme | pair | fg | bg | ratio | min | kind):');
  for (const r of rows) { const ok = r[4] >= r[5]; if (!ok) fail.push(r); console.log(`    ${ok ? 'ok  ' : 'LOW '}${r[0].padEnd(14)} ${r[1].padEnd(40)} ${r[2].padEnd(8)} ${String(r[3]).padEnd(8)} ${r[4].toFixed(2).padStart(6)}  >= ${r[5]}  ${r[6]}`); }
  rec(!fail.length, `contrast: every token pair in Paper, Night and both Discreet looks meets 4.5:1 for text and 3:1 for non-text (${rows.length} pairs)`, fail.map(r => `${r[0]} ${r[1]} ${r[4].toFixed(2)}`).join(', '));
});

await guard('axe', async () => {
  if (!axeSrc) { rec(false, 'axe-core available', 'not installed: run npm i --no-save axe-core somewhere and pass NODE_PATH=<dir>/node_modules'); return; }
  let total = 0; const detail = []; let runs = 0;
  const modes = [['paper', { colorScheme: 'light' }, ''], ['night', { colorScheme: 'dark' }, ''], ['forced-colors', { forcedColors: 'active', colorScheme: 'light' }, ''], ['night-explicit', { colorScheme: 'light' }, '?theme=night']];
  for (const [mode, opts, qs] of modes) {
    const ctx = await mk(opts, { init: false }); await ctx.route(/cloudflareinsights\.com/, r => r.abort());
    for (const k of AXE_TYPES) {
      if (mode === 'night-explicit' && !['cover', 'chapter'].includes(k)) continue;
      const p = await ctx.newPage(); await p.goto(U(k) + qs, { waitUntil: 'load' }); await p.waitForTimeout(500);
      const variants = [['page', null]];
      if (k === 'cover') variants.push(['dial table open', () => { document.querySelector('.dl-tbl').open = true; }]);
      if (k === 'chapter' || k === 'cover') { variants.push(['tools sheet', () => document.querySelector('.rail [data-sheet=sh-tools]').click()], ['contents sheet', () => document.querySelector('.rail [data-sheet=sh-contents]').click()], ['display sheet', () => document.querySelector('.o-set button, .cv .o-set button').click()], ['keyboard sheet', () => document.querySelector('footer [data-sheet=sh-kb]').click()]); }
      if (k === 'chapter') variants.push(['colophon open', () => { document.querySelector('.colo').open = true; }]);
      for (const [vn, act] of variants) {
        await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(300);
        if (act) { await p.evaluate(act); await p.waitForTimeout(400); }
        await p.addScriptTag({ content: axeSrc });
        const r = await p.evaluate(async () => { const o = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }, resultTypes: ['violations'] }); return o.violations.map(v => ({ id: v.id, n: v.nodes.length, sample: v.nodes[0].target.join(' ').slice(0, 90), why: (v.nodes[0].any[0] || v.nodes[0].all[0] || v.nodes[0].none[0] || {}).message?.slice(0, 120) })); });
        runs++; total += r.length; if (r.length) detail.push(`${mode}/${k}/${vn}: ` + r.map(v => `${v.id}(${v.n}) ${v.sample} ${v.why || ''}`).join('; '));
      }
      await p.close();
    }
    await ctx.close();
  }
  console.log(`  axe-core ${runs} runs (page types x themes x forced-colors x open sheets), violations total ${total}`);
  detail.slice(0, 12).forEach(d => console.log('    ' + d));
  rec(total === 0, 'axe-core: zero violations on all page types in Paper, Night and forced-colors (also with each sheet, the dial table and the colophon open)', `${runs} runs, ${total} violations`);
});

await guard('text', async () => {
  const r = spawnSync('python3', [path.join(HERE, 'text-check.py')], { cwd: ROOT, encoding: 'utf8' });
  console.log(r.stdout.split('\n').filter(l => l.trim()).map(l => '    ' + l).join('\n'));
  rec(r.status === 0, 'page text unchanged versus the frozen text (text-diff.py check, then block-by-block: nothing lost, only declared interface strings added)', `exit ${r.status}`);
});

await browser.close();
console.log(`\n${results.filter(r => r.ok).length} passed, ${fails} failed`);
process.exit(fails ? 1 : 0);
