#!/usr/bin/env node
// WCAG contrast for each atmosphere in src/styles/theme.css (reads the CSS, no hard-coded colours) + forced-colors presence.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const css = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../src/styles/theme.css'), 'utf8');
const lum = (h) => { const c = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4)); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
const blocks = { obsidian: /:root, :root\[data-atmosphere="obsidian"\] \{([^}]*)\}/, dusk: /:root\[data-atmosphere="dusk"\] \{([^}]*)\}/, parchment: /:root\[data-atmosphere="parchment"\] \{([^}]*)\}/ };
const PAIRS = [['text', 'bg', 7], ['text', 'surface', 7], ['muted', 'bg', 4.5], ['muted', 'surface', 4.5], ['muted', 'raise', 4.5], ['gold-ink', 'bg', 4.5], ['gold-ink', 'surface', 4.5], ['gold-ink', 'raise', 4.5], ['bg', 'gold-ink', 4.5], ['text', 'raise', 7]];
let bad = 0;
for (const [name, re] of Object.entries(blocks)) {
  const m = css.match(re); if (!m) { console.log(`FAIL ${name}: block missing`); bad++; continue; }
  const v = Object.fromEntries([...m[1].matchAll(/--([\w-]+):\s*(#[0-9a-f]{6})/gi)].map((x) => [x[1], x[2]]));
  const out = PAIRS.map(([a, b, min]) => { const r = ratio(v[a], v[b]); if (r < min) bad++; return `${a}/${b} ${r.toFixed(1)}${r < min ? ' FAIL(<' + min + ')' : ''}`; });
  console.log(`${name}: ${out.join(' | ')}`);
}
const fc = /@media \(forced-colors: active\)/.test(css); if (!fc) bad++;
const tr = /letter-spacing: \.3em; text-transform: uppercase/.test(css) && /tabular-nums/.test(css); if (!tr) bad++;
console.log(`forced-colors block: ${fc ? 'present' : 'MISSING'}; 0.3em eyebrow + tabular-nums: ${tr ? 'present' : 'MISSING'}`);
console.log(bad ? `FAIL ${bad}` : 'PASS'); process.exit(bad ? 1 : 0);
