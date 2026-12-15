#!/usr/bin/env node
// SEO/AEO outputs. Two phases around `astro build`:
//   --pre   writes public/llms.txt (<4 KB routing index) and public/llms-full.txt (framework + tactic summary)
//   (post)  injects canonical, og:* and JSON-LD into every dist/**/*.html, writes dist/sitemap.xml
// Data comes only from content/index/{registry,catalogue-index,smart-cards,bridges,media,playlist}.json. Nothing is invented.
import fs from 'node:fs'; import path from 'node:path'; import { execSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), D = path.join(ROOT, 'dist');
const SITE = (process.env.PUBLIC_SITE_URL || 'https://noblefathercreations.com').replace(/\/$/, '');
const J = (f) => JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index', f), 'utf8'));
const reg = J('registry.json'), cat = J('catalogue-index.json'), cards = J('smart-cards.json').cards, bridges = J('bridges.json');
const live = Object.fromEntries(reg.volumes.map((v) => [v.id, v]));
const BASE = '/tomes'; // the shell lives under /tomes/ (own Netlify site proxied by the hub); dist/ itself is unprefixed
const vurl = (slug) => `${SITE}${BASE}/${slug}/`;
const cardUrl = (c) => { const m = c.at.match(/content\/tomes\/([^/]+)\/(.+)\.md/); return `${SITE}/tomes/${m[1]}/${m[2]}/`; };
const AUTHOR = { '@type': 'Person', name: 'Shae Stovell' }, LICENSE = 'https://creativecommons.org/licenses/by-nc-nd/4.0/';

if (process.argv.includes('--pre')) {
  const vols = cat.tomes.map((t) => `- [${t.title}](${vurl(t.slug)}): ${t.chapters} chapters`).join('\n');
  const idx = `# The Codex by Noble Father Creations

> Free books on manipulation and coercive control by Shae Stovell. Every volume is free to read and share (CC BY-NC-ND 4.0): cite it, do not alter it. Chapters are plain text with stable URLs.

## Where to start
- [Full framework and tactic summary](${SITE}${BASE}/llms-full.txt): volumes, tactic families, cross-volume concepts
- [Sitemap](${SITE}${BASE}/sitemap.xml): every chapter URL
- [Live books](${SITE}/llms.txt): the main site's own map of each live book and tool (served by the hub)
- Each volume page lists its chapters; each chapter URL is /tomes/<volume>/<NNN-slug>/

## Volumes
${vols}
`;
  fs.writeFileSync(path.join(ROOT, 'public/llms.txt'), idx);
  const fam = {}; for (const c of cards) if (c.cat && c.ind) (fam[c.cat] ||= []).push(c);
  const full = `# The Codex: framework and tactic summary

> ${cat.tomes.length} free volumes on manipulation and coercive control by Shae Stovell (CC BY-NC-ND 4.0). Titles and structure only; read the chapter URL for the text.

## Volumes
${cat.tomes.map((t) => `- ${t.roman}. [${t.title}](${vurl(t.slug)}): ${t.chapters} chapters, ${t.words.toLocaleString('en-US')} words${live[t.slug]?.status === 'live' ? `; live book: ${live[t.slug].url}` : ''}`).join('\n')}

## Concepts that appear across volumes
${bridges.concepts.slice(0, 25).map((c) => `- ${c.name}: ${c.tomes.length} volumes`).join('\n')}

## Pattern Decoder tactics by family (${Object.values(fam).reduce((a, b) => a + b.length, 0)})
${Object.entries(fam).sort().map(([k, v]) => `\n### ${k} (${v.length})\n${v.map((c) => `- [${c.t}](${cardUrl(c)})`).join('\n')}`).join('\n')}
`;
  fs.writeFileSync(path.join(ROOT, 'public/llms-full.txt'), full);
  console.log(`llms.txt ${Buffer.byteLength(idx)} B, llms-full.txt ${(Buffer.byteLength(full) / 1024).toFixed(1)} KB`); process.exit(0);
}

// ---- post-build
const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
const pages = walk(D).filter((f) => f.endsWith('.html')), esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
const gitDate = (f) => { try { return execSync(`git log --diff-filter=A --format=%cs -- "${f}"`, { cwd: ROOT, encoding: 'utf8' }).trim().split('\n').pop() || null; } catch { return null; } };
const cdn = (process.env.PUBLIC_MEDIA_CDN_URL || '').replace(/\/$/, ''), one = process.env.PUBLIC_COMPANION_AUDIO || '';
const cardByAt = Object.fromEntries(cards.map((c) => [cardUrl(c).replace(SITE + BASE, ''), c]));
const urls = []; let injected = 0, ld = 0;
for (const f of pages) {
  const rel = '/' + path.relative(D, f).split(path.sep).join('/').replace(/index\.html$/, '');
  let h = fs.readFileSync(f, 'utf8'); if (!/<\/head>/.test(h)) continue; // not a real page (e.g. redirect stubs)
  const isAll = /^\/[^/]+\/all\/$/.test(rel), canon = SITE + BASE + (isAll ? rel.replace(/all\/$/, '') : rel);
  if (!isAll && rel !== '/404.html') urls.push(canon);
  if (/rel="canonical"/.test(h)) continue;
  const title = (h.match(/<title>([^<]*)<\/title>/) || [])[1] || 'The Codex', desc = (h.match(/<meta name="description" content="([^"]*)"/) || [])[1] || '';
  const parts = rel.split('/').filter(Boolean), isChapter = parts.length === 2 && !isAll && !['preview'].includes(parts[0]), isTome = parts.length === 1 && !['media', 'artifacts'].includes(parts[0]);
  const graph = [];
  if (rel === '/') {
    graph.push({ '@type': 'WebSite', name: 'The Codex', url: SITE + BASE + '/', inLanguage: 'en', publisher: { '@type': 'Organization', name: 'Noble Father Creations' } });
    if (one || cdn) {
      const up = gitDate('instruments/music/MANIFEST.json'), tr = one ? [{ title: 'Companion audio', file: null, duration: null }] : J('playlist.json').tracks;
      for (const t of tr) graph.push({ '@type': 'AudioObject', name: t.title, contentUrl: one || `${cdn}/audio/${t.file}`, encodingFormat: 'audio/mpeg', ...(t.duration ? { duration: `PT${t.duration}S` } : {}), ...(up ? { uploadDate: up } : {}) });
    }
  } else if (isTome && cat.tomes.find((t) => t.slug === parts[0])) {
    const t = cat.tomes.find((x) => x.slug === parts[0]), lv = live[t.slug];
    graph.push({ '@type': 'Book', name: t.title, url: canon, author: AUTHOR, inLanguage: 'en', isAccessibleForFree: true, license: LICENSE, bookFormat: 'https://schema.org/EBook', ...(lv?.status === 'live' ? { sameAs: lv.url } : {}) });
  } else if (isChapter) {
    const t = cat.tomes.find((x) => x.slug === parts[0]), n = +parts[1].match(/^(\d+)-/)?.[1];
    graph.push({ '@type': 'Chapter', name: title.replace(/ · .*$/, ''), position: n, isPartOf: { '@type': 'Book', name: t.title, url: vurl(t.slug) } });
    const c = parts[0] === 'pattern-decoder' && cardByAt[rel];
    if (c) graph.push({ '@type': 'DefinedTerm', name: c.t, ...(c.cat ? { description: `A pattern in the “${c.cat}” family of the Pattern Decoder.` } : {}), inDefinedTermSet: { '@type': 'DefinedTermSet', name: 'The Pattern Decoder' } });
  } else if (rel === '/media/' && cdn) {
    for (const v of J('media.json').videos) { const up = gitDate('exports/' + v.src); graph.push({ '@type': 'VideoObject', name: v.title, contentUrl: `${cdn}/video/${v.src}`, thumbnailUrl: SITE + BASE + v.poster, ...(up ? { uploadDate: up } : {}) }); }
  }
  let head = `<link rel="canonical" href="${canon}"><meta property="og:type" content="${isChapter ? 'article' : 'website'}"><meta property="og:title" content="${title}">${desc && !/^A free library/.test(desc) ? `<meta property="og:description" content="${desc}">` : ''}`;
  if (graph.length) { head += `<script type="application/ld+json">${JSON.stringify(graph.length === 1 ? { '@context': 'https://schema.org', ...graph[0] } : { '@context': 'https://schema.org', '@graph': graph }).replace(/</g, '\\u003c')}</script>`; ld++; }
  fs.writeFileSync(f, h.replace('</head>', head + '</head>')); injected++;
}
urls.sort();
fs.writeFileSync(path.join(D, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map((u) => `<url><loc>${esc(u)}</loc></url>`).join('\n')}\n</urlset>\n`);
console.log(`seo: ${injected} pages tagged, ${ld} with JSON-LD, sitemap ${urls.length} URLs`);
