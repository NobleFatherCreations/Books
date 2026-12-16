// Build-time only: turn each pen path into a pressure-tapered filled outline with perfect-freehand (MIT, 0 deps).
// Run: NODE_PATH=<dir with node_modules/perfect-freehand> node design/atwill-v2/tools/pen-ink.mjs  -> design/atwill-v2/pen-ink.json
// Nothing from this runs in a reader's browser: the skin inlines the resulting paths as data-URI SVG.
import { createRequire } from 'module'; import fs from 'fs';
const require = createRequire(process.env.NODE_PATH + '/');
const { getStroke } = require('perfect-freehand'); const { chromium } = createRequire('/opt/node22/lib/node_modules/')('playwright');
// key: [d, size]  (size in viewBox units, tuned to the size each mark is drawn at)
const SHAPES = {
  u1: ['M2 9.5C25 6.5 60 9 95 7C106 6.4 113 4.6 118 2.2', 3.2],
  u2: ['M2 6.5C40 4.5 80 8 118 5M14 11.8C45 10 82 12.4 106 10.6', 2.4],
  u3: ['M7 3.5C2.5 6.5 3.5 10 12 9.6C40 8 80 11 118 7.6', 2.9],
  ring: ['M23 4.5C11 3 3.5 12 4.5 22C5.5 32 14 37.5 23.5 36C33 34.5 37.5 26 36 17C34.5 9 27 4 15 7.5', 2.4],
  oval: ['M34 6C12 8 2.5 16 4 24C7 34 60 37.5 112 36.5C162 35.5 197.5 30 196 18C194.5 8 150 3 100 3C68 3 38 5.5 20 10', 2.3],
  arrow: ['M3 5C14 1 27 5 31 15C33 21 31 25 29 27M22.5 21.5L29 27.6L34.5 21', 2.6],
  d1: ['M2 8C14 5 28 9 44 6M7 14C18 12 30 15 40 13', 2.9],
  d2: ['M12 2L12 18M5 5.5L19 14.5M19 5.5L5 14.5', 2.9],
  d3: ['M13 2L15.6 7.8L22 8.3L17.1 12.4L18.6 18.6L13 15.3L7.4 18.6L8.9 12.4L4 8.3L10.4 7.8L12.6 2.6', 2.5],
  d4: ['M3 10L9 16.5L21 2.5M27 15L40 15', 2.9],
  d5: ['M2 14C8 4 14 4 12 12C10 18 18 18 22 10C26 2 32 4 30 12C28 18 38 18 46 7', 2.6],
  tick: ['M3 4.5C8 3.8 13 4.2 17 4.6C17.6 9 17.2 14 17.2 18.4C12.4 18.9 7.4 18.6 3.2 18.4C2.6 13.6 2.9 9 3 4.5M6.5 11L10 15.2L22 1.8', 2.7],
  quotes: ['M9 3C4.5 5.5 4 10 6.5 13.5M18 3C13.5 5.5 13 10 15.5 13.5', 4.4],
  here: ['M2 8.5C8 7 14 9 20 7.6M14.5 2.8L21 7.6L15.2 13', 2.4],
};
const b = await chromium.launch(); const p = await b.newPage();
const pts = await p.evaluate((S) => {
  const NS = 'http://www.w3.org/2000/svg', out = {};
  for (const [k, [d]] of Object.entries(S)) {
    out[k] = d.split(/(?=M)/).map(sub => {
      const e = document.createElementNS(NS, 'path'); e.setAttribute('d', sub);
      const L = e.getTotalLength(), n = Math.max(8, Math.ceil(L / 1.2)), a = [];
      for (let i = 0; i <= n; i++) { const q = e.getPointAtLength(L * i / n); a.push([q.x, q.y]); }
      return a;
    });
  }
  return out;
}, SHAPES);
await b.close();
const f = v => +v.toFixed(2);
const res = {};
for (const [k, subs] of Object.entries(pts)) {
  const size = SHAPES[k][1];
  res[k] = subs.map((a, i) => {
    let L = 0; for (let j = 1; j < a.length; j++) L += Math.hypot(a[j][0] - a[j-1][0], a[j][1] - a[j-1][1]);
    // the pen lands heavy on the first stroke of a mark, lighter on the rest; every stroke lifts off at the end
    const o = getStroke(a, { size, thinning: 0.62, smoothing: 0.6, streamline: 0.35, simulatePressure: true,
      start: { taper: Math.min(i ? size * 3 : size * 1.2, L * .15), cap: true }, end: { taper: Math.min(size * 6, L * .35), cap: true }, last: true });
    return 'M' + o.map(([x, y]) => f(x) + ' ' + f(y)).join('L') + 'Z';
  }).join('');
}
fs.writeFileSync(new URL('../pen-ink.json', import.meta.url), JSON.stringify(res));
for (const [k, v] of Object.entries(res)) console.log(k, v.length);
