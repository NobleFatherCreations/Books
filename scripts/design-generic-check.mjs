#!/usr/bin/env node
// Fails a design whose BIG surfaces are generic, in light AND dark. Added 2026-12-15 after the owner asked,
// about At Will v2: "Why does the dark look generic? WTF keeps your checks allowing this?"
// The other gates measured breakage (overlap, overflow, contrast) and paperwork (ledger rows). None measured
// what fills 95% of the screen: the ground, the container surfaces and the text ink. Small details
// (highlighters, markers, stamps) cannot rescue a page whose surfaces are stock.
//
//   node scripts/design-generic-check.mjs <outdir> <url> [<url> ...] [--css a.css,b.css]   (--css: test a comp as an override)
//
// For each url, phone 390x844, light and dark, three screens (0, 1, 2 viewport heights):
//   G1 neutral surfaces: the two largest colours (ground and container) are both near-neutral
//      (OKLCH chroma < 0.035). Off-white + white is every template; a coloured nav bar does not rescue it.
//   G2 generic dark: the dark ground is a low-chroma slate/navy/charcoal (L < 0.32 and C < 0.07).
//   G3 surfaces don't separate: the two largest surfaces differ by less than 0.06 in OKLab, so
//      containers read as "a slightly different box" instead of a different material.
//   G4 stock ink: body text colour is a neutral (C < 0.03) black/white/grey in both themes.
// Writes <outdir>/<n>-<theme>.png and prints each measure. Exit 1 on any FAIL.
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const argv = process.argv.slice(2), ci = argv.indexOf('--css');
const extraCss = ci >= 0 ? argv.splice(ci, 2)[1].split(',').map(f => fs.readFileSync(f, 'utf8')).join('\n') : '';
const [out, ...urls] = argv;
if (!out || !urls.length) { console.error('usage: design-generic-check.mjs <outdir> <url>...'); process.exit(2); }
fs.mkdirSync(out, { recursive: true });

const toLin = c => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
function oklab([r, g, b]) {
  const R = toLin(r), G = toLin(g), B = toLin(b);
  const l = Math.cbrt(0.4122214708 * R + 0.5363325363 * G + 0.0514459929 * B);
  const m = Math.cbrt(0.2119034982 * R + 0.6806995451 * G + 0.1073969566 * B);
  const s = Math.cbrt(0.0883024619 * R + 0.2817188376 * G + 0.6299787005 * B);
  const L = 0.2104542553 * l + 0.793617785 * m - 0.0040720468 * s;
  const a = 1.9779984951 * l - 2.428592205 * m + 0.4505937099 * s;
  const bb = 0.0259040371 * l + 0.7827717662 * m - 0.808675766 * s;
  return [L, a, bb, Math.hypot(a, bb)];
}
const dist = (x, y) => Math.hypot(x[0] - y[0], x[1] - y[1], x[2] - y[2]);
const hex = c => '#' + c.map(v => v.toString(16).padStart(2, '0')).join('');

let fails = 0;
const b = await chromium.launch();
for (const [ui, url] of urls.entries()) {
  for (const theme of ['light', 'dark']) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 }, colorScheme: theme });
    await p.goto(url, { waitUntil: 'networkidle' });
    if (extraCss) await p.addStyleTag({ content: extraCss });
    await p.waitForTimeout(400);
    const ink = await p.evaluate(() => {
      const el = document.querySelector('article p') || document.querySelector('main p');
      return el ? getComputedStyle(el).color.match(/\d+/g).slice(0, 3).map(Number) : null;
    });
    const counts = new Map();
    for (let i = 0; i < 3; i++) {
      await p.evaluate(y => scrollTo(0, y), i * 844);
      await p.waitForTimeout(250);
      const file = path.join(out, `${ui}-${theme}-${i}.png`);
      await p.screenshot({ path: file });
      // quantise in the page: draw the screenshot on a canvas and count 4-bit-per-channel colours
      const data = fs.readFileSync(file).toString('base64');
      const q = await p.evaluate(async d => {
        const img = new Image(); img.src = 'data:image/png;base64,' + d; await img.decode();
        const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
        const x = c.getContext('2d'); x.drawImage(img, 0, 0);
        const px = x.getImageData(0, 0, c.width, c.height).data, m = {};
        for (let k = 0; k < px.length; k += 16) {
          const key = (px[k] >> 3) + ',' + (px[k + 1] >> 3) + ',' + (px[k + 2] >> 3);
          m[key] = (m[key] || 0) + 1;
        }
        return m;
      }, data);
      for (const [k, v] of Object.entries(q)) counts.set(k, (counts.get(k) || 0) + v);
    }
    await p.close();
    const total = [...counts.values()].reduce((a, c) => a + c, 0);
    // merge buckets closer than 0.035 in OKLab (one gradient ground is one surface), then take the three largest
    const merged = [];
    for (const [k, v] of [...counts.entries()].sort((a, c) => c[1] - a[1])) {
      const rgb = k.split(',').map(n => n * 8 + 4), lab = oklab(rgb);
      const hit = merged.find(m => dist(m.lab, lab) < 0.035);
      if (hit) hit.share += v / total; else merged.push({ rgb, lab, share: v / total });
    }
    const top = merged.sort((a, c) => c.share - a.share).slice(0, 3);
    const tag = `${url.replace(/^https?:\/\/[^/]+/, '')} ${theme}`;
    const say = (ok, id, msg) => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${id} ${tag}: ${msg}`); if (!ok) fails++; };
    console.log(`     ${tag}: top surfaces ` + top.map(t => `${hex(t.rgb)} ${(t.share * 100).toFixed(0)}% C=${t.lab[3].toFixed(3)}`).join(', '));
    const big = top.slice(0, 2), neutral = big.every(t => t.lab[3] < 0.035);
    say(!neutral, 'G1', 'two largest surfaces ' + (neutral ? 'are both neutral (fixed chrome like a nav bar does not count)' : 'include a book colour'));
    if (theme === 'dark') {
      const g = top[0].lab;
      say(!(g[0] < 0.32 && g[3] < 0.07), 'G2', `dark ground L=${g[0].toFixed(2)} C=${g[3].toFixed(3)}`);
    }
    if (top.length > 1) {
      const d = dist(top[0].lab, top[1].lab);
      say(d >= 0.06, 'G3', `two largest surfaces differ by ${d.toFixed(3)}`);
    }
    if (ink) { const c = oklab(ink)[3]; say(theme === 'light' || c >= 0.03 || globalThis.__inkLight >= 0.03, 'G4', `body ink ${hex(ink)} C=${c.toFixed(3)}`); if (theme === 'light') globalThis.__inkLight = c; }
  }
}
await b.close();
console.log(fails ? `GENERIC CHECK FAIL (${fails})` : 'GENERIC CHECK PASS');
process.exit(fails ? 1 : 0);
