// Guards for the 2026-11-30 design pass (design-director law 2: each fix has a check that failed first).
// usage: node design/scale-v5/check-design-pass.mjs [base]   (default http://localhost:8765/scale)
// v7 note (2026-11-30): run against SKIN=core, the old top header, its hide-on-scroll, the dock and the side rail no longer exist. Guards that encoded those
// are rewritten below as the equivalent guard on the bottom rail (marked "v7 core"). Guards about the text, the kit, safety and print are unchanged.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BASE = process.argv[2] || 'http://localhost:8765/scale';
const b = await chromium.launch();
let fails = 0;
const ok = (name, cond, info = '') => { console.log((cond ? 'PASS ' : 'FAIL ') + name + (info ? ' ' + info : '')); if (!cond) fails++; };
const mk = async (opts = {}) => (await b.newPage({ viewport: { width: 390, height: 844 }, ...opts }));

// 1. search with no match: the message reads as one line of text, the link stays inline
let p = await mk();
await p.goto(BASE + '/search'); await p.fill('#sq', 'qqzzxv'); await p.click('#sb'); await p.waitForTimeout(200);
const nm = await p.evaluate(() => { const a = document.querySelector('#res li.nomatch a'); return a ? getComputedStyle(a).display : 'none'; });
ok('search no-match link is inline', nm === 'inline', nm);

// 2. v7 core: the bottom rail replaces the header and the dock. It never hides, on scroll down or up, and Leave is always inside the screen.
await p.goto(BASE + '/the-gradient'); await p.waitForTimeout(200);
await p.evaluate(() => scrollTo(0, 600)); await p.waitForTimeout(80); await p.evaluate(() => scrollTo(0, 900)); await p.waitForTimeout(300);
const railOk = () => p.evaluate(() => { const r = document.querySelector('.rail').getBoundingClientRect(); const l = document.querySelector('.rail .leave').getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.top < innerHeight && l.height >= 44 && getComputedStyle(document.querySelector('.rail')).opacity === '1'; });
ok('v7 core: rail stays when scrolling down', await railOk());
await p.evaluate(() => scrollTo(0, 700)); await p.waitForTimeout(300);
ok('v7 core: rail stays when scrolling up', await railOk());
ok('v7 core: Leave stays reachable in the rail (44px or taller)', await p.evaluate(() => { const d = document.querySelector('.rail .leave'); if (!d) return false; const r = d.getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.height >= 44; }));

// 3. reduced motion: no header transition
const rp = await mk({ reducedMotion: 'reduce' });
await rp.goto(BASE + '/the-gradient');
ok('v7 core: reduced motion: nothing on the rail transitions', await rp.evaluate(() => [...document.querySelectorAll('.rail, .rail *')].every(e => getComputedStyle(e).transitionDuration.split(',').every(x => parseFloat(x) === 0))));

// 4. safety note badge is a real tap target
await p.goto(BASE + '/the-gut-sensor-or-smoke-alarm');
const sz = await p.evaluate(() => { const a = document.querySelector('a.safe-tag'); if (!a) return null; const r = a.getBoundingClientRect(); return [r.width, r.height]; });
ok('safety note badge exists and is at least 44px tall', !!sz && sz[1] >= 44, JSON.stringify(sz));

// 5. kit: nine cards, one-page print
await p.goto(BASE + '/field-card');
ok('kit shows nine tool cards', (await p.$$('.kc')).length === 9);
await p.emulateMedia({ media: 'print' });
const pdf = await p.pdf({ format: 'A4' });
const pages = (pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g) || []).length;
ok('kit prints on one page', pages === 1, 'pages=' + pages);
await p.emulateMedia({ media: 'screen' });

// 6. crisis page: Find help action sits above the short answer
await p.goto(BASE + '/when-weighing-stops');
ok('crisis page has the Find help action above the short answer', await p.evaluate(() => { const f = document.querySelector('.findhelp a'), s = document.querySelector('.short'); return !!f && !!s && f.getBoundingClientRect().top < s.getBoundingClientRect().top && f.getBoundingClientRect().top < innerHeight && f.getAttribute('href') === '/longafter/find-help'; }));

// 7. cover: phone-sized image and the danger notice both in the first screen
await p.goto(BASE);
ok('cover image has a phone-sized source', await p.evaluate(() => /cover-360\.webp 360w/.test(document.querySelector('.plate img').getAttribute('srcset') || '')));
ok('cover shows the danger notice inside the first screen', await p.evaluate(() => { const n = document.querySelector('p.safe'); return !!n && n.getBoundingClientRect().top < innerHeight; }));

// 8. about the author: on the cover page and the last page
ok('cover page carries About the author', await p.evaluate(() => /About the author/.test(document.body.innerText) && /Shae/.test(document.body.innerText)));
await p.goto(BASE + '/limits');
ok('last page carries the short author text', await p.evaluate(() => !!document.querySelector('.aboutauthor')));


// ---- critic fixes ----
// 9. the catalogue seal never pulses; v7 core: it sits at the top right and scrolls away with the page (position absolute), so it never covers text further down
await p.goto(BASE + '/when-weighing-stops'); await p.waitForTimeout(200);
ok('seal has no idle animation on this book', await p.evaluate(() => getComputedStyle(document.querySelector('.nf-seal')).animationName === 'none'));
await p.evaluate(() => scrollTo(0, 600)); await p.waitForTimeout(80); await p.evaluate(() => scrollTo(0, 1000)); await p.waitForTimeout(450);
ok('v7 core: seal scrolls away with the page (never sits on the text)', await p.evaluate(() => document.querySelector('.nf-seal').getBoundingClientRect().bottom < 0));
// 10. v7 core: there is no header; the rail's four items fit inside the viewport and none is under another
await p.goto(BASE + '/the-gradient'); await p.waitForTimeout(200);
ok('v7 core: rail items fit inside the viewport and do not overlap', await p.evaluate(() => { const r = [...document.querySelectorAll('.rail .rb')].map(e => e.getBoundingClientRect()); return r.length === 4 && r.every(q => q.left >= 0 && q.right <= innerWidth) && r.every((q, i) => i === 0 || q.left >= r[i - 1].right - 1); }));
// 11. v7 core: crisis page rail has Find help first and Leave
await p.goto(BASE + '/when-weighing-stops');
ok('crisis page rail has Find help first and Leave', await p.evaluate(() => { const r = [...document.querySelectorAll('.rail .rb')]; return /when-weighing-stops/.test(r[0].getAttribute('href')) && !!document.querySelector('.rail .leave'); }));
// 12. desktop: the find-help bar stays in the text column, off the side rail
const dp = await b.newPage({ viewport: { width: 1440, height: 900 } });
await dp.goto(BASE + '/when-weighing-stops'); await dp.waitForTimeout(200);
ok('v7 core: desktop find-help bar does not overlap the catalogue seal', await dp.evaluate(() => { const f = document.querySelector('.findhelp a').getBoundingClientRect(), r = document.querySelector('.nf-seal'); if (!r) return true; const q = r.getBoundingClientRect(); return f.right <= q.left + 1 || f.left >= q.right - 1 || f.bottom <= q.top || f.top >= q.bottom; }));
// 13. cover: a way in above the fold; ramp is yellow steps only
await p.goto(BASE);
ok('cover has a Start here action in the first screen', await p.evaluate(() => { const a = document.querySelector('.cta .go'); return !!a && a.getBoundingClientRect().bottom < document.querySelector('.rail').getBoundingClientRect().top && a.getBoundingClientRect().height >= 44; }));
ok('cover still shows the danger notice in the first screen', await p.evaluate(() => document.querySelector('p.safe').getBoundingClientRect().bottom < document.querySelector('.rail').getBoundingClientRect().top));
// 14. v7 core: the gradient list is seven rows, each with a swatch from the ramp, readable on phones
await p.goto(BASE + '/the-gradient');
ok('v7 core: gradient list shows seven rows with a swatch each', await p.evaluate(() => { const l = [...document.querySelectorAll('.blk-gradient li')]; return l.length === 7 && l.every(li => { const c = getComputedStyle(li, '::before'); return c.content !== 'none' && parseFloat(c.width) >= 24 && c.backgroundColor !== 'rgba(0, 0, 0, 0)'; }); }));
ok('v7 core: gradient swatches are seven different colours', await p.evaluate(() => new Set([...document.querySelectorAll('.blk-gradient li')].map(li => getComputedStyle(li, '::before').backgroundColor)).size === 7));
// 15. labels that tell you what to do are visible text
await p.goto(BASE + '/trust-as-a-skill-you-rebuild');
ok('try-block labels are bold and body-sized or larger', await p.evaluate(() => { const k = document.querySelector('.blk-try .blk-k'); const s = getComputedStyle(k); return +s.fontWeight >= 700 && parseFloat(s.fontSize) >= 15; }));
// 16. tables keep readable columns
ok('phone tables have a minimum width and scroll', await p.evaluate(() => { const t = document.querySelector('.tbl table'); return !t || t.getBoundingClientRect().width >= 480; }));
// 17. print: kit links are black
await p.goto(BASE + '/field-card'); await p.emulateMedia({ media: 'print' });
ok('print: links are black', await p.evaluate(() => getComputedStyle(document.querySelector('main a')).color === 'rgb(0, 0, 0)'));
await p.emulateMedia({ media: 'screen' });

// ---- design enhancements ----
await p.goto(BASE + '/the-gradient'); await p.waitForTimeout(900);
ok('every chapter shows where you are: six segments, one marked (v7 core: orientation only, no fill)', await p.evaluate(() => { const m = document.querySelector('.opener .mv'); return !!m && m.querySelectorAll('i').length === 6 && m.querySelectorAll('i.now').length === 1 && /Movement \d of 6/.test(m.getAttribute('aria-label')); }));
ok('tool card is a tag with a punched hole and a perforated question line', await p.evaluate(() => { const c = document.querySelector('.blk-tool'); const b = getComputedStyle(c, '::before'); const a = getComputedStyle(c.querySelector('.ask')); return b.content !== 'none' && parseFloat(b.width) >= 14 && a.borderTopStyle === 'dashed'; }));
await p.goto(BASE + '/before-you-test-is-testing-safe'); await p.waitForTimeout(300);
await p.click('.blk-check li:nth-child(2) label'); await p.waitForTimeout(500);
ok('ticking a gate line fills the stop box and says what to do', await p.evaluate(() => document.querySelector('.blk-danger').classList.contains('is-on') && /Don.t test/.test(document.querySelector('.gate-live').textContent)));
await p.click('.blk-check li:nth-child(2) label'); await p.waitForTimeout(300);
ok('unticking clears it', await p.evaluate(() => !document.querySelector('.blk-danger').classList.contains('is-on') && document.querySelector('.gate-live').textContent === ''));
await p.goto(BASE); await p.waitForTimeout(300);
ok('v7 core: contents lists six movements as details with a chapter count each', await p.evaluate(() => document.querySelectorAll('.path > li > details > summary .cnt').length === 6));

await b.close();
console.log(fails ? `\n${fails} FAILED` : '\nALL GUARDS PASS');
process.exit(fails ? 1 : 0);
