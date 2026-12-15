#!/usr/bin/env node
// One-command health check: `npm run doctor`. Run before every commit. Offline, read-only.
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const sh = (c) => spawnSync('sh', ['-c', c], { cwd: ROOT, encoding: 'utf8', maxBuffer: 1 << 28 });
const rows = []; const add = (n, ok, d) => rows.push([n, ok, d]);
const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
const TOTAL = walk(path.join(ROOT, 'content/tomes')).filter((f) => f.endsWith('.md')).length;
{ const a = sh('node scripts/prose-hashes.mjs').stdout.trim().split('\n').pop(), m = a.match(/^PASS (\d+)/); add('Prose hashes', m && +m[1] === TOTAL && TOTAL === 2398, m ? `${m[1]} / ${TOTAL} (need 2398)` : a); }
{ const a = sh('node scripts/audit-mcp.mjs'); let j = null; try { j = JSON.parse(a.stdout.trim().split('\n').pop()); } catch {} const n = Object.keys(JSON.parse(fs.readFileSync(path.join(ROOT, '.mcp.json'), 'utf8')).mcpServers).length; add('MCP servers', j && n === 6 && j.ok.length === 6 && !Object.keys(j.disabled).length, j ? `${j.ok.length} / ${n} runnable` : 'audit failed'); }
{ const dir = path.join(ROOT, '.claude/skills'), want = ['session-navigator', 'tome-archiver', 'wikilink-mesh', 'steelman-audit', 'design-director', 'asset-forge', 'media-deck-studio', 'nfc-route-manager', 'seo-aeo-sentinel', 'motion-audit', 'svg-motion-craft', 'video-factory', 'voice-caption-studio', 'behavioral-ux-architect', 'visual-art-director', 'a11y-trauma-guardian', 'vanilla-microapp-craft', 'typography-editorial-craft', 'conversion-sanctuary-architect'];
  const ok = want.filter((s) => { const f = path.join(dir, s, 'SKILL.md'); if (!fs.existsSync(f)) return false; const t = fs.readFileSync(f, 'utf8'), nm = (t.match(/^name:\s*(.+)$/m) || [])[1]?.trim(), d = (t.match(/^description:\s*(.+)$/m) || [])[1] || ''; return t.startsWith('---') && nm === s && d.length > 80 && /\bUse\b/.test(d) && !/: /.test(d) && (s === 'design-director' ? true : /AUTO-CHAIN SKILLS SILENTLY/.test(t)); });
  add('Skills', ok.length === want.length && want.length >= 19, `${ok.length} / ${want.length} valid${ok.length < want.length ? '; bad ' + want.filter((x) => !ok.includes(x)).join(',') : ''}`); }
{ const allowed = (f) => f === 'hub/catalogue-redesign.html' || /^hub\/(h|f|media\/v18)\//.test(f); // the homepage + the scripts, fonts and images it loads (owner, 2026-12-15)
  const ch = sh("git diff --name-only origin/main -- hub; git ls-files --others --exclude-standard -- hub").stdout.split('\n').filter(Boolean), out = ch.filter((f) => !allowed(f));
  add('hub/ scope', !out.length, out.length ? 'outside scope: ' + out.slice(0, 3).join(', ') : `${ch.length} file(s) changed, all homepage files`); }
{ const hits = walk(path.join(ROOT, 'hub')).filter((f) => !/\.(woff2|png|jpg|webp|avif|mp3|mp4|ico)$/.test(f) && /rose.?lotus/i.test(fs.readFileSync(f, 'utf8'))); add('Rose Lotus in hub/', !hits.length, hits.length ? hits.map((f) => path.relative(ROOT, f)).join(', ') : '0 matches'); }
{ const bad = ['src', 'astro.config.mjs', 'dist'].filter((p) => fs.existsSync(path.join(ROOT, p))); add('Astro removed', !bad.length && !/astro/.test(fs.readFileSync(path.join(ROOT, 'package.json'), 'utf8')), bad.length ? 'still present: ' + bad.join(', ') : 'none left'); }
console.log('| Check | Result | Detail |\n|---|---|---|'); for (const [n, ok, d] of rows) console.log(`| ${n} | ${ok ? 'PASS' : 'FAIL'} | ${d} |`);
const bad = rows.filter((r) => !r[1]).length; console.log(`\n${bad ? 'NOT HEALTHY' : 'HEALTHY'}: ${rows.length - bad}/${rows.length} checks pass`); process.exit(bad ? 1 : 0);
