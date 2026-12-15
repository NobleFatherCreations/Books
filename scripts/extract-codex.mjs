#!/usr/bin/env node
// Deterministic prose extraction: book HTML -> content/tomes/<tome>/NN-<slug>.md
// No LLM, no dependencies, Node built-ins only. Prose is copied, never rewritten.
//
//   node scripts/extract-codex.mjs            extract everything, write lock + exceptions
//   node scripts/extract-codex.mjs --verify   re-hash content/tomes against prose-lock.json
//
// Output: content/tomes/**, content/index/prose-lock.json, content/index/audit-exceptions.json
// Prose rules: text nodes are copied as-is; only whitespace is collapsed and entities decoded.
// "Words" = whitespace-separated tokens that contain at least one letter or digit.

import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'content/tomes');
const IDX = path.join(ROOT, 'content/index');
const LOCK = path.join(IDX, 'prose-lock.json');
const EXC = path.join(IDX, 'audit-exceptions.json');

// ---------------------------------------------------------------- tome registry
// kind 'pages': one chapter per HTML file. kind 'bodies': BODIES[n] template literals in index.html.
const TOMES = [
  { slug: 'pattern-decoder', title: 'The Pattern Decoder', dir: 'instruments/playbook/site', recursive: true, skip: ['index.html'], note: 'index.html is the interactive app shell; each tactic has its own page' },
  { slug: 'sacred-divide', title: 'The Sacred Divide', dir: 'library/faith' },
  { slug: 'festie-codex', title: 'The Festie Codex', dir: 'library/wook', skip: ['index.html', 'contents.html'], note: 'index.html is the single-file reader (duplicates the chapter pages); contents.html is generated navigation' },
  { slug: 'festie-bible', title: 'The Festie Bible', dir: 'library/festival', skip: ['index.html', 'contents.html'], note: 'index.html is the catalogue shell; contents.html is generated navigation' },
  { slug: 'sovereign-divine-feminine', title: 'The Sovereign Divine Feminine', dir: 'library/feminine', skip: ['index.html', 'contents.html'], note: 'index.html is the single-file reader (duplicates the chapter pages); contents.html is generated navigation' },
  { slug: 'fractal', title: 'The Fractal', dir: 'library/fractal', skip: ['index.html', 'contents.html'], note: 'index.html is the interactive reader; contents.html is generated navigation' },
  { slug: 'fractal-2', title: 'The Fractal 2', dir: 'library/fractal2/site', recursive: true, skipDirs: ['_a'] },
  { slug: 'fractal-entertainment', title: 'The Fractal: Entertainment & Music Industry', dir: 'library/fractal/sectors/ent/site', recursive: true, skipDirs: ['fonts', 'og-src'] },
  { slug: 'fracture', title: 'The Fracture', dir: 'library/fracture', skip: ['index.html', 'contents.html'], note: 'index.html is the single-file reader; contents.html is generated navigation' },
  { slug: 'playground-protectors', title: 'Playground Protectors', dir: 'library/children', skip: ['index.html', 'contents.html'], note: 'index.html is the single-file reader; contents.html is generated navigation' },
  { slug: 'loop', title: 'The Loop', dir: 'library/loop', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
  { slug: 'scale', title: 'The Weighing', dir: 'library/scale', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
  { slug: 'silence', title: 'The Silence', dir: 'library/silence', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
  { slug: 'longafter', title: 'The Long After', dir: 'library/longafter', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
  { slug: 'atwill', title: 'At Will', dir: 'library/atwill', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
  { slug: 'repair', title: 'The Repair', kind: 'bodies', file: 'library/repair/index.html' },
  { slug: 'slowtake', title: 'The Slow Take', dir: 'library/slowtake', skip: ['index.html', 'contents.html', 'all.html'], note: 'main restructured this book into one page per chapter; all.html duplicates them, index and contents are navigation' },
];
const NOT_EXTRACTED = [
  { path: 'instruments/shadowroot/index.html', why: 'The Root is an interactive guided practice (state machine), not prose pages' },
  { path: 'instruments/music/index.html', why: 'The Listening Room is audio, not prose' },
  { path: 'library/_undeployed', why: 'alternate editions, not the live copy' },
];

// ---------------------------------------------------------------- helpers
const roman = (n) => { const m = [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']]; let s = ''; for (const [v, r] of m) while (n >= v) { s += r; n -= v; } return s; };
const sha = (s) => crypto.createHash('sha256').update(s, 'utf8').digest('hex');
const slugify = (s) => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80) || 'untitled';
export const countWords = (s) => { let n = 0; for (const t of s.split(/\s+/)) if (/[\p{L}\p{N}]/u.test(t)) n++; return n; };

const ENT = { amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ', ndash: '–', mdash: '—', hellip: '…', lsquo: '‘', rsquo: '’', ldquo: '“', rdquo: '”', sbquo: '‚', bdquo: '„', laquo: '«', raquo: '»', copy: '©', reg: '®', trade: '™', middot: '·', bull: '•', times: '×', divide: '÷', deg: '°', plusmn: '±', frac12: '½', frac14: '¼', frac34: '¾', sect: '§', para: '¶', dagger: '†', Dagger: '‡', euro: '€', pound: '£', yen: '¥', cent: '¢', larr: '←', rarr: '→', uarr: '↑', darr: '↓', harr: '↔', check: '✓', thinsp: ' ', ensp: ' ', emsp: ' ', zwj: '\u200d', zwnj: '\u200c', shy: '\u00ad', eacute: 'é', egrave: 'è', ecirc: 'ê', euml: 'ë', aacute: 'á', agrave: 'à', acirc: 'â', auml: 'ä', aring: 'å', atilde: 'ã', ccedil: 'ç', iacute: 'í', igrave: 'ì', icirc: 'î', iuml: 'ï', ntilde: 'ñ', oacute: 'ó', ograve: 'ò', ocirc: 'ô', ouml: 'ö', otilde: 'õ', oslash: 'ø', uacute: 'ú', ugrave: 'ù', ucirc: 'û', uuml: 'ü', yacute: 'ý', szlig: 'ß', Eacute: 'É', Aacute: 'Á', Oacute: 'Ó', Uacute: 'Ú', Iacute: 'Í', Ccedil: 'Ç', Ntilde: 'Ñ', Ouml: 'Ö', Uuml: 'Ü', Auml: 'Ä', iexcl: '¡', iquest: '¿', hearts: '♥', infin: '∞', ne: '≠', le: '≤', ge: '≥', minus: '−', sup2: '²', sup3: '³', micro: 'µ' };

const BLOCK = new Set(['p', 'div', 'section', 'article', 'aside', 'header', 'footer', 'main', 'li', 'ul', 'ol', 'dl', 'dt', 'dd', 'blockquote', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'table', 'thead', 'tbody', 'figure', 'figcaption', 'pre', 'details', 'summary', 'hr', 'form', 'fieldset', 'address', 'body']);
const VOID = new Set(['br', 'img', 'hr', 'meta', 'link', 'input', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'track', 'param']);
const SKIP_RAW = ['script', 'style', 'svg', 'template', 'noscript']; // content jumped over entirely
const SKIP_SUB = new Set(['nav', 'button', 'select', 'iframe', 'canvas', 'head']); // UI chrome
const EDGE = new Set(['table', 'pre', 'iframe', 'canvas', 'video', 'audio', 'form', 'input', 'textarea', 'dialog', 'details', 'object', 'embed', 'math', 'ruby', 'figure']);

// ---------------------------------------------------------------- HTML -> lines
// Returns { lines:[{text,kind,level}], sourceWords, edge:{tag:count}, skippedWords, unknownEntities:Set, imgAlt:n, media }
export function htmlToLines(html, opts = {}) {
  const res = { lines: [], sourceWords: 0, edge: {}, skippedWords: 0, unknown: new Set(), imgAlt: 0, media: null };
  const hasMain = !opts.noMain && /<main[\s>]/i.test(html);
  const tagRe = /<!--[\s\S]*?-->|<(\/?)([a-zA-Z][\w:-]*)((?:[^>"']|"[^"]*"|'[^']*')*)>|<!\w[^>]*>|<\?[\s\S]*?\?>|[^<]+|</g;
  const stack = []; // {tag, skip}
  let skipDepth = 0, mainDepth = hasMain ? 0 : 1, liDepth = 0, bqDepth = 0, headLevel = 0, preDepth = 0;
  let buf = '', gap = false, tedge = false; // tedge: last token was an inline tag (open or close) // gap: an inline element just closed with no whitespace after it
  const decode = (s) => s.replace(/&(#x[0-9a-fA-F]+|#\d+|[a-zA-Z][a-zA-Z0-9]*);/g, (m, e) => {
    if (e[0] === '#') { const cp = e[1] === 'x' || e[1] === 'X' ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); try { return cp === 160 ? ' ' : String.fromCodePoint(cp); } catch { res.unknown.add(m); return m; } }
    if (Object.hasOwn(ENT, e)) return ENT[e];
    res.unknown.add(m); return m;
  });
  const flush = () => {
    if (!buf) return;
    const raw = buf; buf = '';
    const text = raw.replace(/\s+/g, ' ').trim();
    if (!text) return;
    res.sourceWords += countWords(raw);
    let kind = 'p', level = 0;
    if (headLevel) { kind = 'h'; level = headLevel; } else if (liDepth) kind = 'li';
    res.lines.push({ text, kind, level, bq: bqDepth > 0 });
  };
  const attr = (a, n) => { const m = a.match(new RegExp('(?:^|\\s)' + n + '\\s*=\\s*(?:"([^"]*)"|\'([^\']*)\'|([^\\s>]+))', 'i')); return m ? (m[1] ?? m[2] ?? m[3] ?? '') : null; };
  const hasAttr = (a, n) => new RegExp('(?:^|\\s)' + n + '(?:\\s|=|$)', 'i').test(a);
  let m, lastIndex = 0;
  tagRe.lastIndex = 0;
  while ((m = tagRe.exec(html)) !== null) {
    const tok = m[0];
    if (tok.startsWith('<!--') || tok.startsWith('<!') || tok.startsWith('<?')) continue;
    if (m[2] === undefined) { // text
      if (tok === '<') { if (skipDepth === 0 && mainDepth > 0) buf += '<'; continue; }
      const t = decode(tok); if (t) gap = false;
      if (skipDepth > 0) { res.skippedWords += countWords(t); continue; }
      if (mainDepth > 0) {
        // text glued to an inline tag: '</b>Next' or 'word<i>Next': a lowercase/punctuation end meeting a capital start is two words
        if (tedge && buf && /[a-z0-9.,;:!?)”’]$/.test(buf) && /^[A-Z]/.test(t)) buf += ' ';
        buf += t;
      }
      tedge = false;
      continue;
    }
    const closing = m[1] === '/', tag = m[2].toLowerCase(), a = m[3] || '';
    if (!closing && SKIP_RAW.includes(tag) && !/\/\s*$/.test(a)) {
      // jump to the matching close tag (svg may nest)
      const closeRe = new RegExp('</' + tag + '\\s*>', 'ig'), openRe = new RegExp('<' + tag + '[\\s>]', 'ig');
      let depth = 1, pos = tagRe.lastIndex;
      while (depth > 0) {
        closeRe.lastIndex = pos; openRe.lastIndex = pos;
        const c = closeRe.exec(html); if (!c) { pos = html.length; break; }
        const o = tag === 'svg' || tag === 'template' ? openRe.exec(html) : null;
        if (o && o.index < c.index) { depth++; pos = o.index + 1; } else { depth--; pos = c.index + c[0].length; }
      }
      tagRe.lastIndex = pos;
      continue;
    }
    if (!closing) {
      if (!BLOCK.has(tag) && tag !== 'br' && !VOID.has(tag)) tedge = true; else tedge = false;
      if (gap && !BLOCK.has(tag) && tag !== 'br' && mainDepth > 0 && skipDepth === 0 && buf && !/\s$/.test(buf)) buf += ' '; // </span><span> : two adjacent labels, not one word
      gap = false;
      if (mainDepth > 0 && skipDepth === 0) {
        if (EDGE.has(tag)) res.edge[tag] = (res.edge[tag] || 0) + 1;
        if (tag === 'img' && (attr(a, 'alt') || '').trim()) res.imgAlt++;
        if ((tag === 'audio' || tag === 'video' || tag === 'source') && !res.media) { const s = attr(a, 'src'); if (s) res.media = (tag === 'source' ? 'media' : tag) + ':' + s; else if (tag !== 'source') res.media = tag; }
      }
      if (tag === 'br' && mainDepth > 0 && skipDepth === 0) { buf += ' '; continue; }
      if (VOID.has(tag)) { if (BLOCK.has(tag) && skipDepth === 0) flush(); continue; }
      const skip = SKIP_SUB.has(tag) || /^true$/i.test(attr(a, 'aria-hidden') || '') || (hasAttr(a, 'hidden') && attr(a, 'hidden') !== 'false');
      stack.push({ tag, skip, aria: !SKIP_SUB.has(tag) && skip });
      if (skip) { if (skipDepth === 0) flush(); skipDepth++; continue; }
      if (skipDepth > 0) continue;
      if (tag === 'main') { flush(); mainDepth++; continue; }
      if (mainDepth === 0) continue;
      if (BLOCK.has(tag)) flush();
      if (/^h[1-6]$/.test(tag)) headLevel = +tag[1];
      else if (tag === 'li' || tag === 'dd' || tag === 'dt') liDepth++;
      else if (tag === 'blockquote') bqDepth++;
      else if (tag === 'pre') preDepth++;
      else if (tag === 'td' || tag === 'th') { if (buf.trim()) buf += ' | '; }
    } else {
      let i = stack.length - 1; while (i >= 0 && stack[i].tag !== tag) i--;
      if (i < 0) continue;
      const popped = stack.splice(i);
      for (const e of popped) {
        if (e.skip) { skipDepth = Math.max(0, skipDepth - 1); continue; }
        if (skipDepth > 0) continue;
        if (e.tag === 'main') { flush(); mainDepth = Math.max(0, mainDepth - 1); continue; }
        if (mainDepth === 0) continue;
        if (BLOCK.has(e.tag)) { flush(); tedge = false; } else { gap = true; tedge = true; }
        if (/^h[1-6]$/.test(e.tag)) headLevel = 0;
        else if (e.tag === 'li' || e.tag === 'dd' || e.tag === 'dt') liDepth = Math.max(0, liDepth - 1);
        else if (e.tag === 'blockquote') bqDepth = Math.max(0, bqDepth - 1);
        else if (e.tag === 'pre') preDepth = Math.max(0, preDepth - 1);
      }
    }
  }
  flush();
  return res;
}

const renderLine = (l) => {
  if (l.kind === 'h') return '#'.repeat(l.level) + ' ' + l.text;
  if (l.bq) return '> ' + l.text;
  if (l.kind === 'li') return '- ' + l.text;
  return l.text;
};

// ---------------------------------------------------------------- JS literal helpers (for BODIES books)
function balanced(src, i) { // src[i] is { or [ ; returns end index (exclusive)
  let depth = 0, q = null;
  for (let j = i; j < src.length; j++) {
    const c = src[j];
    if (q) { if (c === '\\') j++; else if (c === q) q = null; continue; }
    if (c === '"' || c === "'" || c === '`') { q = c; continue; }
    if (c === '{' || c === '[') depth++;
    else if (c === '}' || c === ']') { depth--; if (depth === 0) return j + 1; }
  }
  return -1;
}
const evalJS = (code) => vm.runInNewContext('(' + code + ')', Object.create(null), { timeout: 3000 });

// ---------------------------------------------------------------- front matter
const yamlStr = (s) => JSON.stringify(s ?? '');
function frontMatter(f) {
  return ['---',
    `tome: ${yamlStr(f.tome)}`, `roman_numeral: ${yamlStr(f.roman)}`, `chapter: ${f.chapter}`,
    `title: ${yamlStr(f.title)}`, `slug: ${yamlStr(f.slug)}`, `source_html: ${yamlStr(f.source)}`,
    `word_count: ${f.words}`, `key_concepts: ${JSON.stringify(f.concepts)}`,
    `media_cue: ${f.media ? yamlStr(f.media) : 'null'}`, '---', ''].join('\n');
}
const splitFile = (txt) => { const m = txt.match(/^---\n[\s\S]*?\n---\n/); return m ? { fm: m[0], body: txt.slice(m[0].length) } : { fm: '', body: txt }; };
// Words in an on-disk body, ignoring markdown markers (#, -, >, |)
const bodyWords = (body) => countWords(body.split('\n').map((l) => l.replace(/^(#{1,6} |- |> )/, '')).join('\n'));

// ---------------------------------------------------------------- extraction
const exceptions = [];
const addExc = (e) => exceptions.push(e);
const mdFiles = []; // {rel, tome, words, src}

function writeChapter(tome, tIdx, n, chap) {
  const dir = path.join(OUT, tome.slug); fs.mkdirSync(dir, { recursive: true });
  const body = chap.lines.map(renderLine).join('\n\n') + '\n';
  const concepts = [];
  for (const l of chap.lines) if (l.kind === 'h' && l.level >= 2 && l.level <= 3 && !concepts.includes(l.text) && l.text.length <= 80 && concepts.length < 8) concepts.push(l.text);
  const slug = chap.slug;
  const rel = `content/tomes/${tome.slug}/${String(n).padStart(3, '0')}-${slug}.md`;
  const extractedProbe = bodyWords(body);
  const fm = frontMatter({ tome: tome.slug, roman: roman(tIdx + 1), chapter: n, title: chap.title, slug, source: chap.source, words: extractedProbe, concepts, media: chap.media });
  fs.writeFileSync(path.join(ROOT, rel), fm + '\n' + body);
  // verification reads the file back from disk
  const { body: back } = splitFile(fs.readFileSync(path.join(ROOT, rel), 'utf8'));
  const extracted = bodyWords(back.replace(/^\n/, ''));
  const source = chap.sourceWords;
  const pass = source === extracted;
  if (!pass) addExc({ tome: tome.slug, kind: 'word-count-mismatch', file: rel, source_word_count: source, extracted_word_count: extracted });
  mdFiles.push({ rel, tome: tome.slug, source, extracted, pass });
}

function walk(dir, recursive, skipDirs, base = dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { if (recursive && !skipDirs.includes(e.name) && !e.name.startsWith('.') && e.name !== 'f') walk(p, recursive, skipDirs, base, out); }
    else if (e.name.endsWith('.html')) out.push(path.relative(base, p));
  }
  return out;
}

function orderPages(tome, rels) {
  const cpath = path.join(ROOT, tome.dir, 'contents.html');
  if (!fs.existsSync(cpath)) return rels;
  const order = [];
  for (const h of fs.readFileSync(cpath, 'utf8').matchAll(/href="([^"#?]+)"/g)) {
    let b = h[1].replace(/^https?:\/\/[^/]+/, '').replace(/^\.?\//, '').replace(/\/$/, '').split('/').pop().replace(/\.html$/, '');
    if (b && !order.includes(b)) order.push(b);
  }
  const rank = (r) => { const i = order.indexOf(r.replace(/\.html$/, '').split('/').pop()); return i < 0 ? 1e6 : i; };
  return [...rels].sort((a, b) => rank(a) - rank(b) || a.localeCompare(b));
}

function titleOf(html, lines, fallback) {
  const h1 = lines.find((l) => l.kind === 'h' && l.level === 1);
  if (h1) return h1.text;
  const t = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  if (t) return t[1].replace(/\s+/g, ' ').replace(/&amp;/g, '&').replace(/&#?\w+;/g, '').split(/\s[|–—-]\s/)[0].trim() || fallback;
  const h = lines.find((l) => l.kind === 'h'); return h ? h.text : fallback;
}

function collectEdge(tome, rel, r) {
  for (const [tag, n] of Object.entries(r.edge)) addExc({ tome: tome.slug, kind: 'edge-tag', tag, count: n, file: rel });
  if (r.imgAlt) addExc({ tome: tome.slug, kind: 'img-alt-not-extracted', count: r.imgAlt, file: rel });
  if (r.skippedWords) addExc({ tome: tome.slug, kind: 'aria-hidden-or-ui-text-skipped', words: r.skippedWords, file: rel });
  if (r.unknown.size) addExc({ tome: tome.slug, kind: 'unknown-entity', entities: [...r.unknown], file: rel });
}

function extractPages(tome, tIdx) {
  const base = path.join(ROOT, tome.dir);
  const all = walk(base, !!tome.recursive, tome.skipDirs || []);
  const skipped = all.filter((r) => (tome.skip || []).includes(r));
  const rels = orderPages(tome, all.filter((r) => !skipped.includes(r)));
  for (const s of skipped) addExc({ tome: tome.slug, kind: 'page-not-extracted', file: path.join(tome.dir, s), why: tome.note || 'listed in skip' });
  const used = new Set(); let n = 0;
  for (const rel of rels) {
    const html = fs.readFileSync(path.join(base, rel), 'utf8');
    const r = htmlToLines(html);
    n++;
    let slug = slugify(rel.replace(/\.html$/, '').replace(/[\\/]/g, '-')); if (used.has(slug)) slug += '-' + n; used.add(slug);
    const title = titleOf(html, r.lines, slug);
    if (!r.lines.length) { addExc({ tome: tome.slug, kind: 'empty-page', file: path.join(tome.dir, rel) }); }
    collectEdge(tome, path.join(tome.dir, rel), r);
    writeChapter(tome, tIdx, n, { title, slug, source: path.join(tome.dir, rel), lines: r.lines, sourceWords: r.sourceWords, media: r.media });
  }
  return n;
}

function extractBodies(tome, tIdx) {
  const srcRel = tome.file, src = fs.readFileSync(path.join(ROOT, srcRel), 'utf8');
  const ci = src.indexOf('var CH={'); let CH = {};
  if (ci < 0) addExc({ tome: tome.slug, kind: 'no-CH-object', file: srcRel });
  else { const s = src.indexOf('{', ci); try { CH = evalJS(src.slice(s, balanced(src, s))); } catch (e) { addExc({ tome: tome.slug, kind: 'CH-eval-failed', file: srcRel, error: String(e.message) }); } }
  // front matter: the static HTML outside scripts (hero, notices, updates)
  const front = htmlToLines(src, { noMain: true });
  let n = 0;
  collectEdge(tome, srcRel, front);
  if (front.lines.length) { n++; writeChapter(tome, tIdx, n, { title: 'Front matter', slug: 'front-matter', source: srcRel + '#static', lines: front.lines, sourceWords: front.sourceWords, media: front.media }); }
  const bodies = [];
  const re = /BODIES\[(\d+)\]\s*=\s*`/g; let m;
  while ((m = re.exec(src))) {
    let j = re.lastIndex; while (j < src.length && src[j] !== '`') { if (src[j] === '\\') j++; j++; }
    bodies.push([+m[1], src.slice(re.lastIndex, j)]);
  }
  bodies.sort((a, b) => a[0] - b[0]);
  const keys = Object.keys(CH).map(Number);
  for (const k of keys) if (!bodies.some((b) => b[0] === k)) addExc({ tome: tome.slug, kind: 'chapter-without-body', chapter: k, title: CH[k]?.t });
  for (const [k, rawb] of bodies) {
    let html;
    if (rawb.includes('${')) { addExc({ tome: tome.slug, kind: 'template-interpolation', chapter: k }); html = rawb; }
    else { try { html = vm.runInNewContext('`' + rawb + '`', Object.create(null), { timeout: 3000 }); } catch (e) { addExc({ tome: tome.slug, kind: 'body-eval-failed', chapter: k, error: String(e.message) }); html = rawb; } }
    const r = htmlToLines(html, { noMain: true });
    const title = (CH[k] && CH[k].t) || `Chapter ${k}`;
    const lines = [{ text: title, kind: 'h', level: 1, bq: false }, ...r.lines];
    collectEdge(tome, `${srcRel}#BODIES[${k}]`, r);
    n++;
    writeChapter(tome, tIdx, n, { title, slug: slugify(title), source: `${srcRel}#BODIES[${k}]`, lines, sourceWords: r.sourceWords + countWords(title), media: r.media });
  }
  return n;
}

// ---------------------------------------------------------------- lock + verify
function buildLock() {
  const files = {}; let paragraphs = 0, words = 0;
  for (const f of mdFiles) {
    const { body } = splitFile(fs.readFileSync(path.join(ROOT, f.rel), 'utf8'));
    const paras = body.split('\n').filter((l) => l.trim());
    const w = bodyWords(body);
    files[f.rel] = { words: w, body_sha256: sha(body), paragraphs: paras.map(sha) };
    paragraphs += paras.length; words += w;
  }
  return { algo: 'sha256', note: 'paragraph = one non-empty body line of a tome file, hashed as UTF-8', totals: { files: mdFiles.length, paragraphs, words }, files };
}

function verify() {
  if (!fs.existsSync(LOCK)) { console.error('FAIL no prose-lock.json'); process.exit(2); }
  const lock = JSON.parse(fs.readFileSync(LOCK, 'utf8')); let bad = 0; const byTome = {};
  const onDisk = new Set();
  const walkMd = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); if (e.isDirectory()) walkMd(p); else if (e.name.endsWith('.md')) onDisk.add(path.relative(ROOT, p)); } };
  if (fs.existsSync(OUT)) walkMd(OUT);
  const report = (rel, msg) => { bad++; const t = rel.split('/')[2]; (byTome[t] ||= []).push(`${rel}: ${msg}`); };
  for (const [rel, l] of Object.entries(lock.files)) {
    if (!onDisk.has(rel)) { report(rel, 'missing'); continue; }
    onDisk.delete(rel);
    const { body } = splitFile(fs.readFileSync(path.join(ROOT, rel), 'utf8'));
    const after = bodyWords(body);
    if (after !== l.words) report(rel, `before_words ${l.words} !== after_words ${after}`);
    if (sha(body) === l.body_sha256) continue;
    const paras = body.split('\n').filter((x) => x.trim()).map(sha);
    const diff = []; const max = Math.max(paras.length, l.paragraphs.length);
    for (let i = 0; i < max && diff.length < 5; i++) if (paras[i] !== l.paragraphs[i]) diff.push(i + 1);
    report(rel, `paragraph hash mismatch (paragraph ${diff.join(',')}${diff.length === 5 ? '...' : ''})`);
  }
  for (const rel of onDisk) report(rel, 'not in lock');
  const slugs = new Set(Object.keys(lock.files).map((r) => r.split('/')[2]));
  for (const t of [...slugs].sort()) console.log(`${(byTome[t] ? 'FAIL' : 'PASS').padEnd(5)}${t}`);
  for (const t of Object.keys(byTome)) for (const x of byTome[t].slice(0, 20)) console.log('  ' + x);
  console.log(bad ? `FAIL ${bad} problem(s)` : `PASS ${mdFiles.length || Object.keys(lock.files).length} files verbatim`);
  process.exit(bad ? 1 : 0);
}

// ---------------------------------------------------------------- main
if (process.argv.includes('--verify')) verify();
else {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(IDX, { recursive: true });
  const summary = [];
  TOMES.forEach((t, i) => {
    const before = mdFiles.length;
    const chapters = t.kind === 'bodies' ? extractBodies(t, i) : extractPages(t, i);
    const mine = mdFiles.slice(before);
    summary.push({ slug: t.slug, title: t.title, roman: roman(i + 1), chapters, source_words: mine.reduce((a, f) => a + f.source, 0), extracted_words: mine.reduce((a, f) => a + f.extracted, 0), verbatim: mine.every((f) => f.pass) ? 'PASS' : 'FAIL' });
  });
  for (const n of NOT_EXTRACTED) addExc({ kind: 'source-not-extracted', file: n.path, why: n.why });
  const lock = buildLock();
  fs.writeFileSync(LOCK, JSON.stringify(lock) + '\n');
  // collapse per-file exception rows into grouped rows so the file stays readable
  const grouped = new Map();
  for (const e of exceptions) {
    const key = [e.tome, e.kind, e.tag, e.why].join('|');
    if (!grouped.has(key) || ['word-count-mismatch', 'template-interpolation', 'body-eval-failed', 'CH-eval-failed', 'chapter-without-body', 'no-CH-object'].includes(e.kind)) { grouped.set(key + (['word-count-mismatch', 'chapter-without-body', 'template-interpolation'].includes(e.kind) ? '|' + (e.file || e.chapter) : ''), { ...e, files: e.file ? [e.file] : undefined, instances: e.count || e.words || 1, pages: 1 }); if (e.file && grouped.get(key + (['word-count-mismatch', 'chapter-without-body', 'template-interpolation'].includes(e.kind) ? '|' + (e.file || e.chapter) : ''))) delete grouped.get(key + (['word-count-mismatch', 'chapter-without-body', 'template-interpolation'].includes(e.kind) ? '|' + (e.file || e.chapter) : '')).file; continue; }
    const g = grouped.get(key); g.pages++; g.instances += e.count || e.words || 1; if (g.files && g.files.length < 3 && e.file) g.files.push(e.file);
  }
  const items = [...grouped.values()];
  fs.writeFileSync(EXC, JSON.stringify({ generated_by: 'scripts/extract-codex.mjs', mismatches: summary.filter((s) => s.verbatim === 'FAIL').length, tomes: summary, items }, null, 1) + '\n');
  for (const s of summary) console.log(`${s.verbatim} ${s.roman.padEnd(5)} ${s.slug.padEnd(28)} ${String(s.chapters).padStart(4)} ch  src ${s.source_words} / out ${s.extracted_words}`);
  console.log(`total ${mdFiles.length} files, ${lock.totals.words} words, ${lock.totals.paragraphs} paragraphs; exceptions ${items.length} groups`);
}
