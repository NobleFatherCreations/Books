#!/usr/bin/env node
// Go/No-Go release gate. Run after `npm run build` (npm run release:gate does both). Deterministic, offline, read-only.
// Eight criteria; any FAIL is NO-GO. Output is one compact table; details go to staging/release-gate.json.
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { createRequire } from 'node:module'; import { execSync, spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { linkReport, redirectReport } from './lib-site-check.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), D = path.join(ROOT, 'dist');
const SITE = (process.env.PUBLIC_SITE_URL || 'https://noblefathercreations.com').replace(/\/$/, '');
const BASE = process.env.GATE_BASE || 'origin/main'; // integration target (hub v20); override with GATE_BASE
const TOTAL = fs.readdirSync(path.join(ROOT, 'content/tomes'), { recursive: true }).filter((f) => String(f).endsWith('.md')).length;
const sh = (c, o = {}) => spawnSync('sh', ['-c', c], { cwd: ROOT, encoding: 'utf8', maxBuffer: 1 << 28, ...o });
const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
const R = []; const add = (n, name, ok, detail, extra) => R.push({ n, name, ok: !!ok, detail, extra });
if (!fs.existsSync(path.join(D, 'index.html'))) { console.error('dist/ missing: run npm run build first'); process.exit(2); }
const files = walk(D), rel = (f) => '/' + path.relative(D, f).split(path.sep).join('/');
const htmlFiles = files.filter((f) => f.endsWith('.html')), H = new Map(htmlFiles.map((f) => [rel(f).replace(/index\.html$/, ''), fs.readFileSync(f, 'utf8')]));
const pageOf = (p) => H.has(p) ? p : null;

// ---- 1 Prose lock
{ const a = sh('node scripts/prose-hashes.mjs').stdout.trim().split('\n').pop(), b = sh('node scripts/extract-codex.mjs --verify').stdout.trim().split('\n').pop();
  const ma = a.match(/^PASS (\d+)/), mb = b.match(/^PASS (\d+)/);
  add(1, 'Prose lock', ma && mb && +ma[1] === TOTAL && +mb[1] === TOTAL, ma && mb ? `${ma[1]} / ${TOTAL} hashes, ${mb[1]} / ${TOTAL} files` : `${a} | ${b}`); }

// ---- 2 Shell budget
{ const r = sh('node scripts/check-build.mjs'), j = (() => { try { return JSON.parse(r.stdout.slice(0, r.stdout.lastIndexOf('}') + 1)); } catch { return null; } })();
  const f2 = fs.statSync(path.join(D, 'fractal-2/index.html')).size / 1024;
  add(2, 'Shell budget', j && j.chapters_over_35kb_shell === 0 && j.max_chapter_shell_kb <= 35 && j.max_non_chapter_page_plus_assets_kb < 150 && j.verbatim_mismatches === 0 && f2 < 15, j ? `chapter shell ${j.max_chapter_shell_kb} KB (<35), showcase ${j.max_non_chapter_page_plus_assets_kb} KB (<150), fractal-2 contents ${f2.toFixed(1)} KB (<15), ${j.chapters_compiled} chapters verbatim` : 'check-build failed'); }

// ---- 3 Links, orphans, redirects, placeholders
{ const lr = linkReport(D, H), rr = redirectReport([path.join(ROOT, 'hub/catalogue-redesign._redirects'), path.join(ROOT, 'staging/_redirects'), path.join(D, '_redirects')]);
  const ph = []; for (const f of files) if (!f.includes('/pagefind/') && /\.(html|json|js|css|txt|xml|webmanifest)$|_redirects$|_headers$/.test(f)) { const t = fs.readFileSync(f, 'utf8'); if (/<PUBLIC_[A-Z_]+>|%3CPUBLIC_[A-Z_]+%3E/.test(t)) ph.push(rel(f)); }
  const hr = spawnSync('node', ['scripts/hub-reconcile.mjs'], { cwd: ROOT, encoding: 'utf8' }); let hj = null; try { hj = JSON.parse(hr.stdout); } catch {}
  add(3, 'Links & redirects', hj?.ok && !lr.broken.length && !lr.orphans.length && !rr.problems.length && !ph.length && rr.redirects > 0, `${H.size} pages, ${lr.broken.length} broken links, ${lr.orphans.length} orphans, ${rr.redirects} redirects (${rr.problems.length} problems), ${ph.length} placeholders in dist, hub/shell reconcile ${hj?.ok ? 'ok' : 'FAIL ' + (hj?.problems || []).join('; ')}`, { broken: lr.broken.slice(0, 10), orphans: lr.orphans.slice(0, 10), problems: rr.problems.slice(0, 5), placeholders: ph }); }

// ---- browser (criteria 4 and 5)
let browser = null, pw = null, server = null, port = 0;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.xml': 'application/xml', '.txt': 'text/plain', '.png': 'image/png', '.webmanifest': 'application/manifest+json', '.avif': 'image/avif', '.webp': 'image/webp' };
try {
  const g = execSync('npm root -g', { encoding: 'utf8' }).trim(); pw = createRequire(path.join(g, 'x.js'))('playwright');
  server = http.createServer((req, res) => { let p = decodeURIComponent(req.url.split('?')[0]); if (p !== '/tomes' && !p.startsWith('/tomes/')) { res.writeHead(404).end('outside shell'); return; } p = p.slice(6) || '/'; let f = path.join(D, p); if (!f.startsWith(D)) { res.writeHead(403).end(); return; } if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
    if (!fs.existsSync(f)) { res.writeHead(404).end('nf'); return; } res.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }).end(fs.readFileSync(f)); });
  await new Promise((r) => server.listen(0, r)); port = server.address().port;
  browser = await pw.chromium.launch({ executablePath: process.env.CHROMIUM || '/opt/pw-browsers/chromium' });
} catch (e) { console.error('browser unavailable:', String(e).slice(0, 120)); }
const B = () => `http://localhost:${port}`;
const bad = (e) => !/favicon/.test(e);

// ---- 4 Accessibility & safety
{ const det = []; let ok = true; const fail = (m) => { ok = false; det.push(m); };
  const c = sh('node scripts/check-contrast.mjs'); if (c.status !== 0) fail('contrast'); else det.push('contrast AA x3');
  const css = files.filter((f) => f.endsWith('.css')).map((f) => fs.readFileSync(f, 'utf8')).join(''); if (!/forced-colors:\s*active/.test(css)) fail('no forced-colors'); else det.push('forced-colors rules');
  if (!browser) fail('no browser'); else {
    for (const [name, opts] of [['reduced-motion', { reducedMotion: 'reduce' }], ['forced-colors', { forcedColors: 'active' }]]) {
      const ctx = await browser.newContext({ viewport: { width: 375, height: 800 }, ...opts }), p = await ctx.newPage(), errs = []; p.on('pageerror', (e) => errs.push(String(e)));
      for (const u of ['/tomes/', '/tomes/fractal-2/', '/tomes/loop/003-nobody-designed-this/']) { await p.goto(B() + u); await p.evaluate(() => scrollTo(0, 99999)); await p.waitForTimeout(300);
        const r = await p.evaluate(() => ({ ov: document.documentElement.scrollWidth > innerWidth + 1, hid: [...document.querySelectorAll('.reveal')].filter((e) => getComputedStyle(e).opacity === '0').length, anim: document.getAnimations().filter((a) => a.playState === 'running').length }));
        if (r.ov || r.hid || (name === 'reduced-motion' && r.anim)) fail(`${name} ${u} ${JSON.stringify(r)}`); }
      if (errs.length) fail(`${name} errors`); await ctx.close(); }
    const ctx = await browser.newContext({ viewport: { width: 375, height: 800 } }), p = await ctx.newPage(); await ctx.route('**://www.google.com/**', (r) => r.fulfill({ status: 200, contentType: 'text/html', body: '<title>g</title>' }));
    await p.goto(B() + '/tomes/loop/'); await p.keyboard.press('Escape'); await p.waitForURL(/google\.com/, { timeout: 5000 }).catch(() => {}); if (!/google\.com/.test(p.url())) fail('Esc quick-exit'); else det.push('Esc exit'); await ctx.close(); }
  add(4, 'Accessibility & safety', ok, det.join('; ')); }

// ---- 5 Offline & search
{ const det = []; let ok = true; const fail = (m) => { ok = false; det.push(m); };
  const ent = path.join(D, 'pagefind/pagefind-entry.json'); let pages = 0; if (fs.existsSync(ent)) pages = Object.values(JSON.parse(fs.readFileSync(ent, 'utf8')).languages || {}).reduce((a, l) => a + (l.page_count || 0), 0);
  const STUBS = fs.readdirSync(path.join(ROOT, 'content/tomes'), { recursive: true }).filter((f) => String(f).endsWith('.md') && /^title: "This page has moved"$/m.test(fs.readFileSync(path.join(ROOT, 'content/tomes', String(f)), 'utf8'))).length; if (pages < TOTAL - STUBS) fail(`pagefind pages ${pages} (expected ${TOTAL - STUBS}: ${STUBS} redirect stub(s) are noindex)`); else det.push(`pagefind ${pages} pages (+${STUBS} noindex redirect stub)`);
  const sw = path.join(D, 'sw.js'); if (!fs.existsSync(sw) || !/codex-v1/.test(fs.readFileSync(sw, 'utf8'))) fail('sw.js');
  if (!browser) fail('no browser'); else {
    const ctx = await browser.newContext({ viewport: { width: 375, height: 800 } }), p = await ctx.newPage(), errs = []; p.on('pageerror', (e) => errs.push(String(e))); p.on('console', (m) => m.type() === 'error' && bad(m.text()) && errs.push(m.text()));
    try {
      await p.goto(B() + '/tomes/loop/'); await p.evaluate(() => navigator.serviceWorker.ready); await p.reload(); await p.waitForSelector('.save:not([hidden])');
      await p.click('#d-search'); await p.waitForSelector('#s-dlg[open]'); await p.fill('#s-dlg input[type=search]', 'isolation'); await p.waitForSelector('#s-dlg li a', { timeout: 10000 });
      const t = await p.$eval('#s-dlg li a', (a) => [a.textContent, a.getAttribute('href')]); if (!t[0] || /^\/tomes\//.test(t[0]) || !/^\/tomes\/[^/]+\/[^/]+\/$/.test(t[1])) fail('search title/url ' + t.join(' ')); else det.push('search ok'); await p.click('#s-dlg .x');
      await p.click('.sv'); await p.waitForFunction(() => /Saved\./.test(document.querySelector('.sv-s').textContent), null, { timeout: 120000 });
      await ctx.setOffline(true);
      const offCh = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index/tomes/loop.json'), 'utf8')).chapters[2], offSlug = path.basename(offCh.file, '.md'); await p.goto(B() + `/tomes/loop/${offSlug}/`); if ((await p.textContent('h1')).trim() !== offCh.title.trim() || !(await p.$('link[href*="_astro"]'))) fail('offline chapter'); else det.push('offline chapter');
      await p.click('#d-search'); await p.waitForSelector('#s-dlg[open]'); const badge = await p.$eval('#s-dlg [role=status]:not(.meta + .meta)', () => null).catch(() => null);
      const vis = await p.evaluate(() => [...document.querySelectorAll('#s-dlg p')].some((e) => !e.hidden && /Offline Mode — searching saved volumes only/.test(e.textContent))); if (!vis) fail('offline badge');
      await p.fill('#s-dlg input[type=search]', 'algorithm'); await p.waitForSelector('#s-dlg li a', { timeout: 15000 }); det.push('offline search + badge');
    } catch (e) { fail('flow: ' + String(e).split('\n')[0].slice(0, 80)); }
    if (errs.length) fail(`${errs.length} console errors: ${errs[0].slice(0, 60)}`); else det.push('0 console errors'); await ctx.close(); }
  add(5, 'Offline & search', ok, det.join('; ')); }
if (browser) await browser.close(); if (server) server.close();

// ---- 6 SEO & schema
{ const det = []; let ok = true; const fail = (m) => { ok = false; det.push(m); }; const types = {}; let badCanon = 0, noOg = 0, badLd = 0, canonPages = 0;
  for (const [p, h] of H) { if (p === '/404/' || p === '/404.html') continue; const exp = SITE + '/tomes' + p.replace(/^(\/[^/]+\/)all\/$/, '$1'); const cs = [...h.matchAll(/<link rel="canonical" href="([^"]*)"/g)].map((m) => m[1]);
    if (cs.length !== 1 || cs[0] !== exp) badCanon++; else canonPages++; if (!/property="og:title"/.test(h)) noOg++;
    for (const m of h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) { try { const j = JSON.parse(m[1]); if (j['@context'] !== 'https://schema.org') throw 0; for (const n of j['@graph'] || [j]) types[n['@type']] = (types[n['@type']] || 0) + 1; } catch { badLd++; } } }
  if (badCanon) fail(`${badCanon} bad canonicals`); if (noOg) fail(`${noOg} missing og`); if (badLd) fail(`${badLd} invalid JSON-LD`);
  const cards = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index/smart-cards.json'), 'utf8')).cards.length;
  if (types.Book !== 17 || types.Chapter !== TOTAL || types.DefinedTerm !== cards) fail(`schema counts ${JSON.stringify(types)}`);
  const sm = fs.existsSync(path.join(D, 'sitemap.xml')) ? [...fs.readFileSync(path.join(D, 'sitemap.xml'), 'utf8').matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]) : [];
  const expect = [...H.keys()].filter((p) => !/\/all\/$|^\/404/.test(p)); const miss = sm.filter((u) => !H.has(u.replace(SITE + '/tomes', ''))), dup = sm.length - new Set(sm).size;
  if (sm.length !== expect.length || miss.length || dup) fail(`sitemap ${sm.length}/${expect.length}, ${miss.length} dead, ${dup} dup`); else det.push(`sitemap ${sm.length} URLs`);
  const ll = path.join(D, 'llms.txt'), lb = fs.existsSync(ll) ? fs.statSync(ll).size : 0; if (!lb || lb >= 4096 || !fs.existsSync(path.join(D, 'llms-full.txt'))) fail(`llms.txt ${lb} B`); else { const dead = [...fs.readFileSync(ll, 'utf8').matchAll(/\]\((https?:[^)]+)\)/g)].map((m) => m[1].replace(SITE, '')).filter((u) => !/sitemap|llms/.test(u) && !H.has(u.replace(/^\/tomes/, ''))); if (dead.length) fail(`llms.txt dead links ${dead.length}`); else det.push(`llms.txt ${lb} B`); }
  det.unshift(`${canonPages} canonicals, JSON-LD ${JSON.stringify(types)}`); add(6, 'SEO & schema', ok, det.join('; ')); }

// ---- 7 Drafts & media
{ const det = []; let ok = true; const fail = (m) => { ok = false; det.push(m); };
  const drafts = process.env.PUBLIC_ENABLE_DRAFTS === 'true'; const pw = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/index/pathways.json'), 'utf8'));
  if (pw.status !== 'draft' || pw.pathways.some((x) => x.status !== 'draft')) fail('pathways not all draft');
  const leak = files.filter((f) => /preview\/|pathways\.json/.test(rel(f))); if (!drafts && leak.length) fail(`draft file in dist: ${leak.map(rel)[0]}`);
  if (!drafts) { const ids = pw.pathways.map((x) => x.id); for (const f of files) if (/\.(html|json|js|txt)$/.test(f) && !f.includes('/pagefind/')) { const t = fs.readFileSync(f, 'utf8'); if (ids.some((i) => t.includes(`"${i}"`)) || t.includes('"status":"draft"')) { fail(`draft data in ${rel(f)}`); break; } } }
  if (files.some((f) => /\.mp4$/i.test(f))) fail('mp4 in dist');
  const added = sh(`git diff --name-only --diff-filter=A ${BASE}...HEAD -- '*.mp4'; git diff --name-only --diff-filter=A HEAD -- '*.mp4'; git ls-files --others --exclude-standard -- '*.mp4'`).stdout.split('\n').filter(Boolean); if (added.length) fail(`new mp4: ${added[0]}`);
  const tracked = sh("git ls-files '*.mp4'").stdout.split('\n').filter(Boolean).length; const baseMp4 = sh(`git ls-tree -r --name-only ${BASE} | grep -c '\.mp4$'`).stdout.trim() | 0; if (tracked > baseMp4) fail(`${tracked} tracked mp4 (base has ${baseMp4})`);
  det.push(drafts ? 'drafts ENABLED for this build' : 'drafts excluded', `${tracked} tracked mp4 vs base, 0 new`); add(7, 'Draft & media hygiene', ok, det.join('; ')); }

// ---- 8 MCP & skills
{ const det = []; let ok = true; const fail = (m) => { ok = false; det.push(m); };
  const a = sh('node scripts/audit-mcp.mjs'); let j = null; try { j = JSON.parse(a.stdout.trim().split('\n').pop()); } catch {}
  const cfg = JSON.parse(fs.readFileSync(path.join(ROOT, '.mcp.json'), 'utf8')); const n = Object.keys(cfg.mcpServers).length;
  if (!j || Object.keys(j.disabled).length || j.ok.length !== n) fail(`mcp ${JSON.stringify(j?.disabled)}`); else det.push(`${n} MCP servers runnable`);
  const md = cfg.mcpServers.mcpdoc; if (!md || !md.args.some((x) => /^Codex:public\/llms\.txt$/.test(x)) || !fs.existsSync(path.join(ROOT, 'public/llms.txt'))) fail('mcpdoc target');
  const S = ['tome-archiver', 'wikilink-mesh', 'steelman-audit', 'asset-forge', 'media-deck-studio', 'nfc-route-manager', 'seo-aeo-sentinel', 'design-director', 'session-navigator', 'motion-audit', 'svg-motion-craft', 'video-factory', 'voice-caption-studio'];
  const badS = S.filter((s) => { const f = path.join(ROOT, '.claude/skills', s, 'SKILL.md'); if (!fs.existsSync(f)) return true; const t = fs.readFileSync(f, 'utf8'); const nm = (t.match(/^name:\s*(.+)$/m) || [])[1]?.trim(); return !t.startsWith('---') || nm !== s || !/^description:\s*\S/m.test(t); });
  if (badS.length) fail(`skills: ${badS.join(',')}`); else det.push(`${S.length}/${S.length} skills`);
  const prot = sh(`git diff --stat ${BASE}...HEAD -- sites.json hub/ ':!hub/catalogue-redesign._redirects' .claude/skills/design-director/SKILL.md`).stdout.trim(); if (prot) fail('protected paths changed vs base'); else det.push('sites.json, hub/ (except the merged 301s), design-director untouched');
  add(8, 'MCP & skill integrity', ok, det.join('; ')); }

// ---- report
const go = R.every((r) => r.ok);
console.log('| # | Criterion | Result | Detail |\n|---|---|---|---|');
for (const r of R) console.log(`| ${r.n} | ${r.name} | ${r.ok ? 'PASS' : 'FAIL'} | ${r.detail} |`);
console.log(`\n${go ? 'GO' : 'NO-GO'}: ${R.filter((r) => r.ok).length}/8 criteria pass`);
fs.mkdirSync(path.join(ROOT, 'staging'), { recursive: true }); fs.writeFileSync(path.join(ROOT, 'staging/release-gate.json'), JSON.stringify({ go, results: R }, null, 1));
process.exit(go ? 0 : 1);
