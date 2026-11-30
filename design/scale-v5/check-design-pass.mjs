// Guards for the 2026-11-30 design pass (design-director law 2: each fix has a check that failed first).
// usage: node design/scale-v5/check-design-pass.mjs [base]   (default http://localhost:8765/scale)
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

// 2. header hides on scroll down, returns on scroll up (and on focus)
await p.goto(BASE + '/the-gradient'); await p.waitForTimeout(200);
await p.evaluate(() => scrollTo(0, 600)); await p.waitForTimeout(80); await p.evaluate(() => scrollTo(0, 900)); await p.waitForTimeout(300);
ok('header hides when scrolling down', await p.evaluate(() => document.body.classList.contains('bar-hide')));
await p.evaluate(() => scrollTo(0, 700)); await p.waitForTimeout(300);
ok('header returns when scrolling up', await p.evaluate(() => !document.body.classList.contains('bar-hide')));
await p.evaluate(() => scrollTo(0, 1400)); await p.waitForTimeout(300);
await p.focus('.bar .leave'); await p.waitForTimeout(100);
ok('header returns when something in it takes focus', await p.evaluate(() => !document.body.classList.contains('bar-hide')));
ok('Leave stays reachable in the dock', await p.evaluate(() => { const d = document.querySelector('.dock .leave'); if (!d) return false; const r = d.getBoundingClientRect(); return r.bottom <= innerHeight + 1 && r.height >= 44; }));

// 3. reduced motion: no header transition
const rp = await mk({ reducedMotion: 'reduce' });
await rp.goto(BASE + '/the-gradient');
ok('reduced motion: header has no transition', await rp.evaluate(() => getComputedStyle(document.querySelector('.bar')).transitionDuration.split(',').every(x => parseFloat(x) === 0)));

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
ok('cover image has a phone-sized source', await p.evaluate(() => /cover-360\.webp 360w/.test(document.querySelector('.cover img').getAttribute('srcset') || '')));
ok('cover shows the danger notice inside the first screen', await p.evaluate(() => { const n = document.querySelector('p.safe'); return !!n && n.getBoundingClientRect().top < innerHeight; }));

// 8. about the author: on the cover page and the last page
ok('cover page carries About the author', await p.evaluate(() => /About the author/.test(document.body.innerText) && /Shae/.test(document.body.innerText)));
await p.goto(BASE + '/limits');
ok('last page carries the short author text', await p.evaluate(() => !!document.querySelector('.aboutauthor')));

await b.close();
console.log(fails ? `\n${fails} FAILED` : '\nALL GUARDS PASS');
process.exit(fails ? 1 : 0);
