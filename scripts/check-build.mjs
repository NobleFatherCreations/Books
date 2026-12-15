#!/usr/bin/env node
// After `astro build`: page count, max HTML size vs 70 KB, built JS/CSS sizes, and a verbatim check of rendered prose against the .md bodies.
import fs from 'node:fs'; import path from 'node:path'; import zlib from 'node:zlib'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), D = path.join(ROOT, 'dist');
const words = (s) => s.split(/\s+/).filter((t) => /[\p{L}\p{N}]/u.test(t)).length;
const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
const files = walk(D), html = files.filter((f) => f.endsWith('.html'));
const OVER = 35 * 1024; // shell overhead budget per page: page HTML minus the chapter prose, plus the CSS and JS files it links
const sizeOf = (u) => { const f = path.join(D, u.split('?')[0]); return fs.existsSync(f) ? fs.statSync(f).size : 0; };
let maxShell = [0, ''], maxOther = [0, ''], overShell = [], mp4 = files.filter((f) => /\.mp4$/i.test(f));
const assets = files.filter((f) => /\.(js|css)$/.test(f)).map((f) => [path.relative(D, f), fs.statSync(f).size, zlib.gzipSync(fs.readFileSync(f)).length]);
for (const f of html) {
  const h = fs.readFileSync(f, 'utf8'), n = Buffer.byteLength(h), links = [...h.matchAll(/(?:src|href)="(\/_astro\/[^"]+\.(?:js|css))"/g)].map((m) => sizeOf(m[1].slice(1))).reduce((a, b) => a + b, 0);
  const pm = h.match(/<div class="prose reveal"[^>]*>([\s\S]*?)<\/div>\s*<nav class="pager"/);
  if (pm) { const shell = n - Buffer.byteLength(pm[1]) + links; if (shell > maxShell[0]) maxShell = [shell, f]; if (shell > OVER) overShell.push(f); }
  else if (n + links > maxOther[0]) maxOther = [n + links, f];
}
// verbatim: prose words in built page == body words in the .md (title is shown in the header, so it is added back when the body's first line is "# title")
let checked = 0, bad = [], omitted = [];
const dec = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
for (const t of fs.readdirSync(path.join(ROOT, 'content/tomes'))) for (const f of fs.readdirSync(path.join(ROOT, 'content/tomes', t)).sort()) {
  const id = `${t}/${f.replace(/\.md$/, '')}`, page = path.join(D, 'tomes', t, f.replace(/\.md$/, ''), 'index.html');
  const md = fs.readFileSync(path.join(ROOT, 'content/tomes', t, f), 'utf8'); const fm = md.match(/^---\n[\s\S]*?\n---\n/)[0], body = md.slice(fm.length), title = JSON.parse(fm.match(/^title: (.*)$/m)[1]);
  if (!fs.existsSync(page)) { omitted.push({ id, title }); continue; }
  const h = fs.readFileSync(page, 'utf8'), m = h.match(/<div class="prose reveal"[^>]*>([\s\S]*?)<\/div>\s*<nav class="pager"/);
  const src = words(body.split('\n').map((l) => l.replace(/^(#{1,6} |- |> )/, '')).join('\n')), titled = body.split('\n').includes(`# ${title}`) ? words(title) : 0;
  const out = m ? words(dec(m[1].replace(/<\/?button[^>]*>/g, '').replace(/<[^>]+>/g, ' '))) + titled : -1; checked++;
  if (out !== src) bad.push(`${id}: md ${src} vs page ${out}`);
}
const kb = (n) => +(n / 1024).toFixed(1);
console.log(JSON.stringify({ pages: html.length, chapters_compiled: checked, chapters_not_compiled: omitted.length, max_chapter_shell_kb: kb(maxShell[0]), max_chapter_shell_page: path.relative(D, maxShell[1]), chapters_over_35kb_shell: overShell.length, max_non_chapter_page_plus_assets_kb: kb(maxOther[0]), max_non_chapter_page: path.relative(D, maxOther[1]), mp4_in_dist: mp4.length, verbatim_mismatches: bad.length, assets }, null, 1));
if (bad.length) console.log(bad.slice(0, 10).join('\n'));
process.exit(overShell.length || bad.length || mp4.length || omitted.length ? 1 : 0);
