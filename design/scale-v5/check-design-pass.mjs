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


// ---- critic fixes ----
// 9. the catalogue seal never pulses and leaves with the header
await p.goto(BASE + '/when-weighing-stops'); await p.waitForTimeout(200);
ok('seal has no idle animation on this book', await p.evaluate(() => getComputedStyle(document.querySelector('.nf-seal')).animationName === 'none'));
await p.evaluate(() => scrollTo(0, 600)); await p.waitForTimeout(80); await p.evaluate(() => scrollTo(0, 1000)); await p.waitForTimeout(450);
ok('seal leaves with the header (never sits on the text)', await p.evaluate(() => getComputedStyle(document.querySelector('.nf-seal')).opacity === '0'));
// 10. header: nothing touches the wordmark on a phone
await p.goto(BASE + '/the-gradient'); await p.waitForTimeout(200);
ok('header buttons clear of the wordmark', await p.evaluate(() => { const h = document.querySelector('.bar .home').getBoundingClientRect(); return [...document.querySelectorAll('.bar a.b, .bar .leave')].every(e => e.getBoundingClientRect().left >= h.right - 1); }));
ok('header controls fit inside the viewport', await p.evaluate(() => [...document.querySelectorAll('.bar a.b, .bar .leave')].every(e => e.getBoundingClientRect().right <= innerWidth)));
// 11. crisis dock carries Find help
await p.goto(BASE + '/when-weighing-stops');
ok('crisis page dock has Find help and Leave', await p.evaluate(() => !!document.querySelector('.dock a.dock-help[href="/longafter/find-help"]') && !!document.querySelector('.dock .leave')));
// 12. desktop: the find-help bar stays in the text column, off the side rail
const dp = await b.newPage({ viewport: { width: 1440, height: 900 } });
await dp.goto(BASE + '/when-weighing-stops'); await dp.waitForTimeout(200);
ok('desktop find-help bar does not overlap the side rail', await dp.evaluate(() => { const f = document.querySelector('.findhelp a').getBoundingClientRect(), r = document.querySelector('.rail'); if (!r) return true; const q = r.getBoundingClientRect(); return f.right <= q.left + 1 || f.left >= q.right - 1 || f.bottom <= q.top || f.top >= q.bottom; }));
// 13. cover: a way in above the fold; ramp is yellow steps only
await p.goto(BASE);
ok('cover has a Start here action in the first screen', await p.evaluate(() => { const a = document.querySelector('.cover .cta a'); return !!a && a.getBoundingClientRect().bottom < innerHeight && a.getBoundingClientRect().height >= 44; }));
ok('cover still shows the danger notice in the first screen', await p.evaluate(() => document.querySelector('p.safe').getBoundingClientRect().top < innerHeight));
// 14. gradient ramp on phones is drawn left to right and bright enough
await p.goto(BASE + '/the-gradient');
ok('gradient list is preceded by a horizontal ramp on phones', await p.evaluate(() => { const c = getComputedStyle(document.querySelector('.blk-gradient ul'), '::before'); return c.content !== 'none' && parseFloat(c.height) >= 12; }));
ok('gradient first swatch is at least half strength', await p.evaluate(() => parseFloat(getComputedStyle(document.querySelector('.blk-gradient li'), '::before').opacity) >= 0.5));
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
ok('every chapter shows where you are: six ticks, one lit', await p.evaluate(() => { const m = document.querySelector('.sky .mv'); return !!m && m.querySelectorAll('i').length === 6 && m.querySelectorAll('i.now').length === 1 && /Movement \d of 6/.test(m.getAttribute('aria-label')); }));
ok('tool card is a tag with a punched hole and a perforated question line', await p.evaluate(() => { const c = document.querySelector('.blk-tool'); const b = getComputedStyle(c, '::before'); const a = getComputedStyle(c.querySelector('.ask')); return b.content !== 'none' && parseFloat(b.width) >= 14 && a.borderTopStyle === 'dashed'; }));
await p.goto(BASE + '/before-you-test-is-testing-safe'); await p.waitForTimeout(300);
await p.click('.blk-check li:nth-child(2) label'); await p.waitForTimeout(500);
ok('ticking a gate line fills the stop box and says what to do', await p.evaluate(() => document.querySelector('.blk-danger').classList.contains('is-on') && /Don.t test/.test(document.querySelector('.gate-live').textContent)));
await p.click('.blk-check li:nth-child(2) label'); await p.waitForTimeout(300);
ok('unticking clears it', await p.evaluate(() => !document.querySelector('.blk-danger').classList.contains('is-on') && document.querySelector('.gate-live').textContent === ''));
await p.goto(BASE); await p.waitForTimeout(300);
ok('contents shows the movement ramp under each movement heading', await p.evaluate(() => document.querySelectorAll('.path > li > .mv').length === 6));

await b.close();
console.log(fails ? `\n${fails} FAILED` : '\nALL GUARDS PASS');
process.exit(fails ? 1 : 0);
