#!/usr/bin/env node
// Compact, git-tracked prose guard.  node scripts/prose-hashes.mjs --write  |  node scripts/prose-hashes.mjs  (verify)
// Per tome: SHA-256 (base64url, the full 32-byte digest) of every chapter body, in sorted-filename order, plus a digest of the slug list.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), T = path.join(ROOT, 'content/tomes'), OUT = path.join(ROOT, 'content/index/prose-hashes.json');
const h = (s) => crypto.createHash('sha256').update(s, 'utf8').digest('base64url');
function compute() {
  const tomes = {};
  for (const t of fs.readdirSync(T).sort()) {
    const files = fs.readdirSync(path.join(T, t)).filter((f) => f.endsWith('.md')).sort();
    tomes[t] = { n: files.length, slugs: h(files.join('\n')), h: files.map((f) => { const x = fs.readFileSync(path.join(T, t, f), 'utf8'); const m = x.match(/^---\n[\s\S]*?\n---\n/); return h(m ? x.slice(m[0].length) : x); }) };
  }
  return tomes;
}
const cur = compute();
if (process.argv.includes('--write')) {
  fs.writeFileSync(OUT, JSON.stringify({ algo: 'sha256 base64url (43 chars = full digest)', body: 'everything after the closing --- of the frontmatter, UTF-8', order: 'h[i] is the i-th file of the tome in sorted filename order; slugs = digest of the sorted file list joined by newlines', tomes: cur }) + '\n');
  console.log(`wrote ${(fs.statSync(OUT).size / 1024).toFixed(1)} KB, ${Object.values(cur).reduce((a, t) => a + t.n, 0)} chapters`); process.exit(0);
}
const lock = JSON.parse(fs.readFileSync(OUT, 'utf8')).tomes; let bad = 0, n = 0;
for (const t of new Set([...Object.keys(lock), ...Object.keys(cur)])) {
  if (!lock[t] || !cur[t]) { console.log(`FAIL ${t}: tome ${lock[t] ? 'missing' : 'not in lock'}`); bad++; continue; }
  if (lock[t].slugs !== cur[t].slugs) { console.log(`FAIL ${t}: chapter list/slugs changed`); bad++; continue; }
  const d = cur[t].h.reduce((a, x, i) => (x === lock[t].h[i] ? a : [...a, i + 1]), []); n += cur[t].n;
  if (d.length) { console.log(`FAIL ${t}: body changed in chapters ${d.slice(0, 10).join(',')}`); bad++; }
}
console.log(bad ? `FAIL ${bad} tome(s)` : `PASS ${n} chapters verbatim`); process.exit(bad ? 1 : 0);
