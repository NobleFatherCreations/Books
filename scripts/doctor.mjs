#!/usr/bin/env node
// One-command health check: `npm run doctor`. Run it before every commit. Reads dist/ (run `npm run build` first, or pass --build).
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { loadPages, linkReport, redirectReport, walk } from './lib-site-check.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), D = path.join(ROOT, 'dist');
const sh = (c) => spawnSync('sh', ['-c', c], { cwd: ROOT, encoding: 'utf8', maxBuffer: 1 << 28 });
if (process.argv.includes('--build')) { const b = sh('npm run build'); if (b.status) { console.log(b.stdout.slice(-1500)); console.log('build failed'); process.exit(1); } }
const TOTAL = fs.readdirSync(path.join(ROOT,'content/tomes'),{recursive:true}).filter((f)=>String(f).endsWith('.md')).length;
const rows = []; const add = (name, ok, detail) => rows.push([name, ok, detail]);
const have = fs.existsSync(path.join(D, 'index.html'));
const newest = Math.max(...['src', 'public', 'scripts/build-seo.mjs', 'astro.config.mjs', 'netlify.toml'].flatMap((p) => { const f = path.join(ROOT, p); return fs.existsSync(f) ? (fs.statSync(f).isDirectory() ? walk(f) : [f]).map((x) => fs.statSync(x).mtimeMs) : []; }));
const stale = have && fs.statSync(path.join(D, 'index.html')).mtimeMs < newest;

{ const a = sh('node scripts/prose-hashes.mjs').stdout.trim().split('\n').pop(), m = a.match(/^PASS (\d+)/); add('Prose hashes', m && +m[1] === TOTAL, m ? `${m[1]} / ${TOTAL}` : a); }
{ if (!have || stale) add('Shell headroom', false, have ? 'dist is older than the source: run npm run build' : 'no dist: run npm run build');
  else { const r = sh('node scripts/check-build.mjs'); let j = null; try { j = JSON.parse(r.stdout.slice(0, r.stdout.lastIndexOf('}') + 1)); } catch {} add('Shell headroom', j && j.chapters_over_35kb_shell === 0 && j.max_chapter_shell_kb <= 35 && j.max_non_chapter_page_plus_assets_kb < 150 && j.verbatim_mismatches === 0, j ? `chapter ${j.max_chapter_shell_kb} KB (<35), showcase ${j.max_non_chapter_page_plus_assets_kb} KB (<150)` : 'check-build failed'); } }
{ const a = sh('node scripts/audit-mcp.mjs'); let j = null; try { j = JSON.parse(a.stdout.trim().split('\n').pop()); } catch {} add('MCP servers', j && j.ok.length === 6 && !Object.keys(j.disabled).length, j ? `${j.ok.length} / 6 runnable${Object.keys(j.disabled).length ? '; broken ' + Object.keys(j.disabled).join(',') : ''}` : 'audit failed'); }
{ const S = ['tome-archiver', 'wikilink-mesh', 'steelman-audit', 'design-director', 'asset-forge', 'media-deck-studio', 'nfc-route-manager', 'seo-aeo-sentinel', 'session-navigator', 'motion-audit', 'svg-motion-craft', 'video-factory', 'voice-caption-studio'];
  const ok = S.filter((s) => { const f = path.join(ROOT, '.claude/skills', s, 'SKILL.md'); if (!fs.existsSync(f)) return false; const t = fs.readFileSync(f, 'utf8'), nm = (t.match(/^name:\s*(.+)$/m) || [])[1]?.trim(), d = (t.match(/^description:\s*(.+)$/m) || [])[1] || ''; return t.startsWith('---') && nm === s && d.length > 80 && /\bUse\b/.test(d) && (s === 'design-director' ? /Auto-chain/.test(fs.readFileSync(path.join(ROOT, '.claude/skills/design-director/CODEX-TOKENS.md'), 'utf8')) : /Auto-invoke it silently|AUTO-INVOKE/.test(d) && /AUTO-CHAIN SKILLS SILENTLY/.test(t)) && !/: /.test(d); });
  add('Skill triggers', ok.length === S.length, `${ok.length} / ${S.length} valid${ok.length < 9 ? '; bad ' + S.filter((x) => !ok.includes(x)).join(',') : ''}`); }
{ const pub = fs.existsSync(path.join(ROOT, 'public/llms.txt')) ? fs.readFileSync(path.join(ROOT, 'public/llms.txt'), 'utf8') : '', hub = fs.readFileSync(path.join(ROOT, 'hub/llms.txt'), 'utf8');
  const reg = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index/registry.json'), 'utf8')).volumes, cat = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index/catalogue-index.json'), 'utf8')).tomes;
  const missHub = reg.filter((v) => v.status === 'live' && v.url && v.url.startsWith('https://noblefathercreations.com/') && !hub.includes(v.url)).map((v) => v.id), missPub = cat.filter((t) => !pub.includes(`/tomes/${t.slug}/`)).map((t) => t.slug);
  add('llms.txt parity', Buffer.byteLength(pub) < 4096 && !missHub.length && !missPub.length && /\/llms\.txt\)/.test(pub), `public ${Buffer.byteLength(pub)} B, ${cat.length - missPub.length}/${cat.length} volumes; hub lists ${reg.filter((v) => v.status === 'live').length - missHub.length} live books${missHub.length ? '; hub missing ' + missHub.join(',') : ''}`); }
{ const t = fs.readFileSync(path.join(ROOT, 'netlify.toml'), 'utf8'); add('Indexable', /^\s*PUBLIC_INDEXABLE\s*=\s*"true"/m.test(t) && /^\s*PUBLIC_SITE_URL\s*=\s*"https:\/\/noblefathercreations\.com"/m.test(t), 'netlify.toml PUBLIC_INDEXABLE = "true"'); }
{ const rr = redirectReport([path.join(ROOT, 'hub/catalogue-redesign._redirects'), path.join(ROOT, 'staging/_redirects'), path.join(D, '_redirects')]); let lr = { broken: [], orphans: [] }, n = 0;
  if (have && !stale) { const H = loadPages(D); n = H.size; lr = linkReport(D, H); }
  const hr = sh('node scripts/hub-reconcile.mjs'); let hj = null; try { hj = JSON.parse(hr.stdout); } catch {}
  add('Links & redirects', hj?.ok && have && !stale && !lr.broken.length && !lr.orphans.length && !rr.problems.length, `${n} pages, ${lr.broken.length} broken links, ${lr.orphans.length} orphans, ${rr.redirects} redirects, ${rr.problems.length} redirect problems${rr.problems[0] ? ': ' + rr.problems[0] : ''}, hub/shell reconcile ${hj?.ok ? 'ok' : 'FAIL'}`); }
console.log('| Check | Result | Detail |\n|---|---|---|'); for (const [n, ok, d] of rows) console.log(`| ${n} | ${ok ? 'PASS' : 'FAIL'} | ${d} |`);
const bad = rows.filter((r) => !r[1]).length; console.log(`\n${bad ? 'NOT HEALTHY' : 'HEALTHY'}: ${rows.length - bad}/${rows.length} checks pass`); process.exit(bad ? 1 : 0);
