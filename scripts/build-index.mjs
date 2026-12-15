#!/usr/bin/env node
// Deterministic recall indices over content/tomes (no LLM). Run after extract-codex.mjs.
//   content/index/catalogue-index.json   tiny: one row per tome, points at per-tome indices
//   content/index/tomes/<slug>.json      per chapter: file, lines, words, summary, headings with start/end line
//   content/index/registry.yaml          concept registry (Pattern Decoder tactics, Sacred Divide traditions)
//   content/index/cross-ref-map.yaml     registry terms that occur in 2+ tomes -> exact file:line pointers
//   llms.txt                             AI-discovery map
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TOMES = path.join(ROOT, 'content/tomes'), IDX = path.join(ROOT, 'content/index');
const SITE = 'https://noblefathercreations.com';
// tome slug -> public path (from sites.json / hub/llms.txt). flat = chapter URL is base/<page stem>
const PUB = {
  'pattern-decoder': { base: '/playbook' }, 'sacred-divide': { base: '/faith', flat: 1 }, 'festie-codex': { base: '/wook', flat: 1 },
  'festie-bible': { base: '/festival', flat: 1 }, 'sovereign-divine-feminine': { base: '/feminine', flat: 1 }, fractal: { base: '/fractal', flat: 1 },
  fracture: { base: '/fracture', flat: 1 }, 'playground-protectors': { base: '/children', flat: 1 }, loop: { base: '/loop' }, scale: { base: '/scale' },
  silence: { base: '/silence' }, longafter: { base: '/longafter' }, atwill: { base: '/atwill' }, repair: { base: '/repair' }, slowtake: { base: '/slowtake' },
};
const fm = (t) => { const m = t.match(/^---\n([\s\S]*?)\n---\n/); const o = {}; if (m) for (const l of m[1].split('\n')) { const i = l.indexOf(':'); try { o[l.slice(0, i)] = JSON.parse(l.slice(i + 1)); } catch { o[l.slice(0, i)] = l.slice(i + 1).trim(); } } return { o, len: m ? m[0].split('\n').length - 1 : 0 }; };
const clip = (s, n) => (s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '') + '…' : s);
const q = (s) => JSON.stringify(s);

const tomeDirs = fs.readdirSync(TOMES).sort();
const data = []; const freq = new Map();
for (const slug of tomeDirs) {
  const files = fs.readdirSync(path.join(TOMES, slug)).filter((f) => f.endsWith('.md')).sort();
  const chapters = files.map((f) => {
    const rel = `content/tomes/${slug}/${f}`; const text = fs.readFileSync(path.join(ROOT, rel), 'utf8'); const lines = text.split('\n');
    if (lines.at(-1) === '') lines.pop();
    const { o } = fm(text);
    for (const l of lines) if (l && !l.startsWith('#') && l.split(' ').length >= 10) freq.set(l, (freq.get(l) || 0) + 1);
    return { rel, lines, o };
  });
  data.push({ slug, chapters });
}
const isBoiler = (l) => (freq.get(l) || 0) > 20;
const tomeIdx = [];
for (const t of data) {
  const chs = t.chapters.map((c, i) => {
    const heads = [];
    c.lines.forEach((l, k) => { const m = l.match(/^(#{1,3}) (.*)/); if (m && k > 8) heads.push({ level: m[1].length, text: m[2], start_line: k + 1 }); });
    heads.forEach((h, i2) => { let e = c.lines.length; for (let j = i2 + 1; j < heads.length; j++) if (heads[j].level <= h.level) { e = heads[j].start_line - 1; break; } h.end_line = e; });
    const sum = c.lines.slice(9).find((l) => l && !l.startsWith('#') && !l.startsWith('- ') && l.split(' ').length >= 10 && !isBoiler(l)) || '';
    return { n: c.o.chapter, file: c.rel, title: c.o.title, lines: c.lines.length, words: c.o.word_count, summary: clip(sum, 140), headings: heads.map((h) => [h.level, h.text, h.start_line, h.end_line]) };
  });
  fs.mkdirSync(path.join(IDX, 'tomes'), { recursive: true });
  fs.writeFileSync(path.join(IDX, 'tomes', t.slug + '.json'), JSON.stringify({ tome: t.slug, headings_format: '[level, text, start_line, end_line] (1-based, whole-file lines incl. frontmatter)', chapters: chs }) + '\n');
  tomeIdx.push({ slug: t.slug, title: t.chapters[0].o.title && t.chapters[0].o.tome, roman: t.chapters[0].o.roman_numeral, chapters: chs.length, words: chs.reduce((a, c) => a + c.words, 0), index: `content/index/tomes/${t.slug}.json` });
}
const TITLES = JSON.parse(fs.readFileSync(path.join(IDX, 'audit-exceptions.json'), 'utf8')).tomes;
for (const r of tomeIdx) { const x = TITLES.find((s) => s.slug === r.slug); r.title = x.title; }
const cat = { read_me: 'Open the tome index named in `index`, pick the chapter and heading, then read only [start_line,end_line] of that file. Never open whole files.', cross_refs: 'content/index/cross-ref-map.yaml', tomes: tomeIdx };
fs.writeFileSync(path.join(IDX, 'catalogue-index.json'), JSON.stringify(cat) + '\n');

// ---- registry + cross-ref
const reg = [];
const pd = data.find((t) => t.slug === 'pattern-decoder');
for (const c of pd.chapters) reg.push({ id: c.o.slug, name: c.o.title, kind: 'tactic', file: c.rel });
const sd = data.find((t) => t.slug === 'sacred-divide');
for (const c of sd.chapters) reg.push({ id: c.o.slug, name: c.o.title, kind: 'tradition', file: c.rel });
fs.writeFileSync(path.join(IDX, 'registry.yaml'), '# Generated by scripts/build-index.mjs. id = chapter slug; name = chapter title.\nentries:\n' + reg.map((r) => `  - {id: ${q(r.id)}, name: ${q(r.name)}, kind: ${r.kind}, file: ${q(r.file)}}`).join('\n') + '\n');

const corpus = [];
for (const t of data) for (const c of t.chapters) corpus.push({ tome: t.slug, rel: c.rel, low: c.lines.map((l) => (l && !l.startsWith('---') ? l.toLowerCase() : '')) });
const isW = (s, i, n) => !/[\p{L}\p{N}]/u.test(s[i - 1] || ' ') && !/[\p{L}\p{N}]/u.test(s[i + n] || ' ');
let out = '# Generated by scripts/build-index.mjs. Terms (registry names, parentheticals removed) that appear in 2+ tomes.\n# pointers are file:line, max 2 per tome per term, own chapter excluded.\nterms:\n';
let nTerms = 0;
for (const r of reg) {
  const term = r.name.replace(/\s*\(.*?\)\s*/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();
  if (term.length < 6) continue;
  const per = {};
  for (const c of corpus) {
    if (c.rel === r.file) continue;
    for (let k = 0; k < c.low.length; k++) {
      const s = c.low[k]; if (!s) continue; let i = s.indexOf(term);
      while (i >= 0 && !isW(s, i, term.length)) i = s.indexOf(term, i + 1);
      if (i < 0) continue;
      const p = (per[c.tome] ||= { n: 0, ptr: [] }); p.n++; if (p.ptr.length < 2) p.ptr.push(`${c.rel}:${k + 1}`);
    }
  }
  const tomes = Object.keys(per); if (tomes.length < 2) continue;
  nTerms++;
  out += `  ${q(r.id)}:\n    name: ${q(r.name)}\n    home: ${q(r.file)}\n    mentions:\n` + tomes.map((t) => `      ${t}: {count: ${per[t].n}, at: [${per[t].ptr.map(q).join(', ')}]}`).join('\n') + '\n';
}
fs.writeFileSync(path.join(IDX, 'cross-ref-map.yaml'), out);

// ---- llms.txt
let L = `# Noble Father Creations: library map for AI agents\n\n> Free books and tools on manipulation and coercive control by Shae Stovell. All works are free to read, CC BY-NC-ND 4.0: cite, do not alter. Plain-text mirrors of every chapter live in the repository under content/tomes/. For retrieval, read content/index/catalogue-index.json first, then only the line range you need.\n\nSite: ${SITE}\nExisting hub map: ${SITE}/llms.txt (hub/llms.txt)\n\n`;
for (const r of tomeIdx) {
  const t = data.find((d) => d.slug === r.slug), p = PUB[r.slug];
  L += `## ${r.title} (${r.chapters} chapters, ${r.words.toLocaleString('en-US')} words)\n\n` + (p ? `- Live: ${SITE}${p.base}\n` : `- Live: not yet registered in sites.json\n`) + `- Text: content/tomes/${r.slug}/\n- Index: ${r.index}\n`;
  if (p && p.flat) for (const c of t.chapters) { const stem = c.o.source_html.split('/').pop().replace(/\.html$/, ''); L += `- [${c.o.title}](${SITE}${p.base}/${stem})\n`; }
  L += '\n';
}
fs.writeFileSync(path.join(ROOT, 'llms.txt'), L);
const tok = (f) => Math.round(fs.statSync(f).size / 4);
console.log(`catalogue-index.json ~${tok(path.join(IDX, 'catalogue-index.json'))} tokens; cross-ref-map.yaml ~${tok(path.join(IDX, 'cross-ref-map.yaml'))} tokens (${nTerms} terms); llms.txt ${L.split('\n').length} lines`);
