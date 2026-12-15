#!/usr/bin/env node
// Proves the Astro shell and hub/ can share noblefathercreations.com without either replacing the other.
// The shell publishes ONLY under /tomes/ (Astro base). This script (1) checks hub/ owns no /tomes path, (2) simulates the go-live patch
// (robots Sitemap line, llms.txt section, proxy rules) in memory and checks nothing from the live hub files is lost, loops, or shadowed.
// `--apply --site <netlify-site-name>` writes the patch into hub/ (production-facing: only with the owner's go-ahead).
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { fileURLToPath } from 'node:url'; import { redirectReport } from './lib-site-check.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), H = (f) => path.join(ROOT, 'hub', f), S = (f) => path.join(ROOT, 'staging/hub-integration', f), rd = (f) => fs.readFileSync(f, 'utf8');
const arg = (n) => { const i = process.argv.indexOf(n); return i > -1 ? process.argv[i + 1] : null; }, apply = process.argv.includes('--apply'), site = arg('--site') || 'example-shell';
const BEGIN = '# ==== BEGIN codex shell proxy (scripts/hub-reconcile.mjs) ====', END = '# ==== END codex shell proxy ====';
const problems = [];
// patched contents (pure functions of the live hub files + staged patches)
const robots = (t) => (t.includes('/tomes/sitemap.xml') ? t : t.replace(/\n*$/, '\n') + rd(S('robots.append.txt')));
const llms = (t) => (t.includes('/tomes/llms.txt') ? t : t.replace(/\n*$/, '\n') + rd(S('llms.append.txt')));
const redirects = (t) => { t = t.replace(new RegExp(`${BEGIN}[\\s\\S]*?${END}\\n\\n?`), ''); const lines = t.split('\n'); const proxy = rd(S('_redirects.proxy.txt')).split('\n').filter((l) => l.trim() && !l.startsWith('#')).map((l) => l.replace('<SHELL_NETLIFY_SITE>', site));
  let at = lines.findIndex((l, i) => /END verified 301s/.test(l)); at = at >= 0 ? at + 2 : lines.findIndex((l) => l.trim() && !l.startsWith('#')); lines.splice(at, 0, BEGIN, ...proxy, END, ''); return lines.join('\n'); };
const out = { 'robots.txt': robots(rd(H('robots.txt'))), 'llms.txt': llms(rd(H('llms.txt'))), 'catalogue-redesign._redirects': redirects(rd(H('catalogue-redesign._redirects'))) };
// 1. hub owns nothing under /tomes
if (fs.existsSync(H('tomes'))) problems.push('hub/ has a tomes entry');
const liveRules = rd(H('catalogue-redesign._redirects')).split('\n').filter((l) => /^\/tomes(\/|\s)/.test(l.trim()) && !l.trim().startsWith('#')); if (liveRules.length && !liveRules.every((l) => /shell proxy|netlify\.app/.test(l))) problems.push('hub redirects already claim /tomes');
// 2. nothing lost: every original line survives in the patched file (robots, llms), redirects only gain lines
for (const f of ['robots.txt', 'llms.txt', 'catalogue-redesign._redirects']) { const orig = rd(H(f)).split('\n').filter((l) => l.trim() && !l.includes('codex shell proxy')), kept = new Set(out[f].split('\n')); const lost = orig.filter((l) => !kept.has(l) && !/^\/tomes/.test(l)); if (lost.length) problems.push(`${f}: ${lost.length} original lines lost`); }
// 3. patched redirects: no loops, no shadowing, proxy rules sit above nothing they could hide and hide nothing
const tmp = path.join(os.tmpdir(), 'hub-sim._redirects'); fs.writeFileSync(tmp, out['catalogue-redesign._redirects']); const rr = redirectReport([tmp]); problems.push(...rr.problems.map((p) => 'redirects: ' + p));
const rules = out['catalogue-redesign._redirects'].split('\n').filter((l) => l.trim() && !l.startsWith('#')).map((l) => l.trim().split(/\s+/)), ti = rules.findIndex((r) => r[0] === '/tomes/*'), shadow = rules.slice(0, ti).filter((r) => r[0].includes('*') && '/tomes/x'.startsWith(r[0].slice(0, r[0].indexOf('*'))));
if (ti < 0) problems.push('proxy rule missing'); if (shadow.length) problems.push(`/tomes/* is shadowed by ${shadow[0][0]}`);
// 4. every root hub asset is untouched by the shell: the shell has no root-level published file
const dist = path.join(ROOT, 'dist'); let rootClash = [];
if (fs.existsSync(dist)) { const shellTop = fs.readdirSync(dist); const hubTop = new Set(fs.readdirSync(path.join(ROOT, 'hub')).map((n) => n.replace(/\.html$/, ''))); rootClash = shellTop.filter((n) => hubTop.has(n.replace(/\.html$/, '')) && n !== '_astro'); }
// (dist/ is unprefixed on disk but served only at /tomes/*, so a same-named top-level entry is NOT a clash; it is reported for information)
const ok = problems.length === 0;
if (apply && ok) { for (const [f, t] of Object.entries(out)) fs.writeFileSync(H(f), t); }
console.log(JSON.stringify({ ok, applied: apply && ok, site, problems, hub_root_entries: fs.readdirSync(path.join(ROOT, 'hub')).length, redirects: rr.redirects, shell_prefix: '/tomes/', same_name_top_level_on_disk_only: rootClash }));
process.exit(ok ? 0 : 1);
