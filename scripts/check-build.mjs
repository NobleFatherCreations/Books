#!/usr/bin/env node
// After `astro build`: page count, max HTML size vs 70 KB, built JS/CSS sizes, and a verbatim check of rendered prose against the .md bodies.
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), D = path.join(ROOT, 'dist'), LIMIT = 70 * 1024;
const words = (s) => s.split(/\s+/).filter((t) => /[\p{L}\p{N}]/u.test(t)).length;
const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
const files = walk(D), html = files.filter((f) => f.endsWith('.html'));
let max = [0, ''], over = [];
for (const f of html) { const n = fs.statSync(f).size; if (n > max[0]) max = [n, f]; if (n >= LIMIT) over.push(f); }
const assets = files.filter((f) => /\.(js|css)$/.test(f)).map((f) => [path.relative(D, f), fs.statSync(f).size, zlib.gzipSync(fs.readFileSync(f)).length]);
// verbatim: prose words in built page == body words in the .md (title is shown in the header, so it is added back when the body's first line is "# title")
let checked = 0, bad = [], omitted = [];
const dec = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
for (const t of fs.readdirSync(path.join(ROOT, 'content/tomes'))) for (const f of fs.readdirSync(path.join(ROOT, 'content/tomes', t)).sort()) {
  const id = `${t}/${f.replace(/\.md$/, '')}`, page = path.join(D, 'tomes', t, f.replace(/\.md$/, ''), 'index.html');
  const md = fs.readFileSync(path.join(ROOT, 'content/tomes', t, f), 'utf8'); const fm = md.match(/^---\n[\s\S]*?\n---\n/)[0], body = md.slice(fm.length), title = JSON.parse(fm.match(/^title: (.*)$/m)[1]);
  if (!fs.existsSync(page)) { omitted.push({ id, title, words: +fm.match(/^word_count: (\d+)/m)[1] }); continue; }
  const h = fs.readFileSync(page, 'utf8'), m = h.match(/<div class="prose reveal"[^>]*>([\s\S]*?)<\/div>\s*<nav class="pager"/);
  const src = words(body.split('\n').map((l) => l.replace(/^(#{1,6} |- |> )/, '')).join('\n')), titled = body.split('\n').includes(`# ${title}`) ? words(title) : 0;
  const out = m ? words(dec(m[1].replace(/<\/?button[^>]*>/g, '').replace(/<[^>]+>/g, ' '))) + titled : -1; checked++;
  if (out !== src) bad.push(`${id}: md ${src} vs page ${out}`);
}
fs.writeFileSync(path.join(ROOT, 'content/index/oversize-chapters.json'), JSON.stringify({ note: 'chapters not compiled by the Astro reader because their rendered article exceeds the page budget', count: omitted.length, chapters: omitted }) + '\n');
console.log(JSON.stringify({ pages: html.length, max_kb: +(max[0] / 1024).toFixed(1), max_page: path.relative(D, max[1]), over_70kb: over.length, chapters_compiled: checked, chapters_omitted: omitted.length, verbatim_mismatches: bad.length, assets }, null, 1));
if (bad.length) console.log(bad.slice(0, 10).join('\n'));
process.exit(over.length || bad.length ? 1 : 0);
