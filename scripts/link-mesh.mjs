#!/usr/bin/env node
// registry.json, backlinks.json, bridges.json, pathways.json, link-errors.json (all in content/index/). Never touches content/tomes.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { readCrossRef } from './lib-crossref.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), IDX = path.join(ROOT, 'content/index');
const J = (f) => JSON.parse(fs.readFileSync(path.join(IDX, f), 'utf8')), W = (f, o) => fs.writeFileSync(path.join(IDX, f), JSON.stringify(o) + '\n');
const sites = JSON.parse(fs.readFileSync(path.join(ROOT, 'sites.json'), 'utf8'));
const cat = J('catalogue-index.json'), terms = readCrossRef(path.join(IDX, 'cross-ref-map.yaml'));
const tomeJ = Object.fromEntries(cat.tomes.map((t) => [t.slug, J(`tomes/${t.slug}.json`)]));
const errors = [], warnings = [];

// ---- registry
const SITE_OF = { 'pattern-decoder': 'playbook', 'sacred-divide': 'faith', 'festie-codex': 'wook', 'festie-bible': 'festival', 'sovereign-divine-feminine': 'feminine', 'playground-protectors': 'children' };
const siteBySlug = Object.fromEntries(sites.projects.map((p) => [p.slug, p]));
const UNDEPLOYED = { 'fractal-2': 'fractal2-intro' }; // intended routes come from sites.json undeployedRedesigns (read-only)
const volumes = cat.tomes.map((t) => { const s = siteBySlug[SITE_OF[t.slug] || t.slug]; const base = { id: t.slug, title: t.title, roman: t.roman, chapters: t.chapters, words: t.words, index: t.index };
  if (s) return { ...base, url: s.url, status: 'live' };
  const u = (sites.undeployedRedesigns || []).find((x) => x.codename === UNDEPLOYED[t.slug]);
  if (!u) { warnings.push(`volume ${t.slug}: no sites.json project or undeployed entry`); return { ...base, url: null, status: 'unregistered' }; }
  const sub = (sites.undeployedRedesigns || []).find((x) => x.codename === 'fractal2-ent');
  return { ...base, url: null, status: 'built-not-deployed', intended_url: u.intendedUrl, intended_routes: [u.intendedUrl, sub?.intendedUrl].filter(Boolean), source: u.repoPath, route_note: 'chapter pages: <intended_url>/entertainment/... ; proxy needs the owner\'s go-ahead (library/fractal2/redirects/HUB-RULES.txt)' }; });
const siteRows = [];
for (const [k, list] of [['projects', sites.projects], ['otherLiveSites', sites.otherLiveSites || []], ['craftBusiness', sites.craftBusiness || []]])
  for (const p of list) siteRows.push({ group: k, slug: p.slug || null, title: p.title, url: p.url || null, section: p.section || null, source: p.repoPath || p.localSource || null });
const roseLotus = [];
(function scan(o, p) { if (typeof o === 'string') { if (/rose\s*lotus/i.test(o)) roseLotus.push({ at: p, text: o.slice(0, 160) }); } else if (o && typeof o === 'object') for (const [k, v] of Object.entries(o)) if (k !== 'undeployedRedesigns') scan(v, p ? `${p}.${k}` : k); })(sites, '');
for (const t of Object.values(tomeJ)) for (const c of t.chapters) for (const h of [c.title, ...c.headings.map((x) => x[1])]) if (/rose\s*lotus/i.test(h)) roseLotus.push({ at: c.file, text: h });
const reg = fs.readFileSync(path.join(IDX, 'registry.yaml'), 'utf8').split('\n').filter((l) => l.startsWith('  - {')).map((l) => { const m = l.match(/id: ("[^"]*"), name: ("[^"]*"), kind: (\w+), file: ("[^"]*")/); return { id: JSON.parse(m[1]), name: JSON.parse(m[2]), kind: m[3], file: JSON.parse(m[4]) }; });
const lines = {}; for (const t of Object.values(tomeJ)) for (const c of t.chapters) lines[c.file] = c.lines;
for (const r of reg) if (!lines[r.file]) errors.push({ kind: 'registry-file-missing', id: r.id, file: r.file });
for (const s of siteRows) if (s.url && !/^https:\/\/[^\s]+$/.test(s.url)) errors.push({ kind: 'bad-url', slug: s.slug, url: s.url });
W('registry.json', { volumes, sites: siteRows, concepts: reg, rose_lotus: roseLotus });

// ---- backlinks
const files = Object.keys(lines).sort(), fi = Object.fromEntries(files.map((f, i) => [f, i]));
const fwd = {}, back = {}; const seen = new Set(); let nEdges = 0;
for (const t of terms) {
  const to = fi[t.home]; if (to === undefined) { errors.push({ kind: 'home-missing', term: t.id, file: t.home }); continue; }
  for (const m of Object.values(t.mentions)) for (const a of m.at) {
    const i = a.lastIndexOf(':'), f = a.slice(0, i), ln = +a.slice(i + 1);
    if (fi[f] === undefined) { errors.push({ kind: 'pointer-file-missing', term: t.id, pointer: a }); continue; }
    if (!(ln >= 1 && ln <= lines[f])) { errors.push({ kind: 'pointer-line-out-of-range', term: t.id, pointer: a }); continue; }
    const k = fi[f] + '>' + to; if (seen.has(k)) continue; seen.add(k); nEdges++;
    (fwd[fi[f]] ||= []).push(to); (back[to] ||= []).push(fi[f]);
  }
}
W('backlinks.json', { format: 'files[i] is a chapter path; links_to[i] = chapters that file i mentions the home of; linked_from[i] = chapters whose text points at file i', edges: nEdges, files, links_to: fwd, linked_from: back });

// ---- bridges (co-occurrence across volumes)
const pair = {}, conc = [];
for (const t of terms) {
  const ms = Object.entries(t.mentions); if (ms.length < 2) continue;
  const total = ms.reduce((a, [, v]) => a + v.count, 0);
  conc.push({ id: t.id, name: t.name, tomes: ms.map(([k]) => k), score: +(ms.length * Math.log(1 + total)).toFixed(2) });
  for (let i = 0; i < ms.length; i++) for (let j = i + 1; j < ms.length; j++) { const [a, b] = [ms[i][0], ms[j][0]].sort(); const p = (pair[a + '|' + b] ||= { a, b, w: 0, t: [] }); const w = Math.min(ms[i][1].count, ms[j][1].count); p.w += w; p.t.push([t.id, w]); }
}
conc.sort((x, y) => y.score - x.score || x.id.localeCompare(y.id));
const pairs = Object.values(pair).sort((x, y) => y.w - x.w || (x.a + x.b).localeCompare(y.a + y.b)).map((p) => ({ a: p.a, b: p.b, weight: p.w, shared_terms: p.t.length, top_terms: p.t.sort((x, y) => y[1] - x[1] || x[0].localeCompare(y[0])).slice(0, 3).map((x) => x[0]) }));
W('bridges.json', { note: 'weight = sum over shared concepts of min(mentions in A, mentions in B); concepts ranked by tomes x log(1+mentions)', volume_pairs: pairs.slice(0, 40), concepts: conc.slice(0, 60), total_concepts_bridging: conc.length });

// ---- pathways: ordered chapter picks by tome + title regex. Each step resolves to a real chapter or is logged as an error.
const P = (tome, re) => ({ tome, re });
const PATHS = [
  { id: 'crisis-deescalation', title: 'Crisis and de-escalation', steps: [P('sovereign-divine-feminine', /30-Minute Rescue/), P('festie-codex', /Next Twelve Hours/), P('longafter', /Hypervigilance After Abuse/), P('longafter', /How to Document Post-Separation Abuse/), P('silence', /Help for male domestic violence victims/), P('sovereign-divine-feminine', /Harm Ladder/), P('longafter', /Sleep After a Breakup/)] },
  { id: 'high-control-deconstruction', title: 'High-control deconstruction', steps: [P('scale', /three explanations/), P('sovereign-divine-feminine', /Manipulation Cycle/), P('sovereign-divine-feminine', /Cognitive Cage/), P('sovereign-divine-feminine', /High-Control Cage/), P('festie-codex', /Cult That Calls Itself Family/), P('sacred-divide', /^The Sacred Divide$/), P('longafter', /Recovery From Narcissistic Abuse/), P('longafter', /^Grief After Leaving/)] },
  { id: 'festival-grounding', title: 'Festival grounding', steps: [P('festie-codex', /Before We Roll/), P('festie-codex', /Yes Is a Sober Word/), P('festie-codex', /The Group Chat/), P('festie-codex', /Bad Trip Babysitter/), P('festie-codex', /Next Twelve Hours/), P('festie-codex', /Long Comedown/), P('festie-codex', /Re-Entry Window/)] },
  { id: 'sovereign-repair', title: 'Sovereign repair', steps: [P('sovereign-divine-feminine', /Sovereign Framework/), P('sovereign-divine-feminine', /Shame Installation/), P('sovereign-divine-feminine', /Credibility Theft/), P('longafter', /Am I Making It Up/), P('longafter', /Anger After Narcissistic Abuse/), P('longafter', /Therapist for Trauma Bond/), P('longafter', /When to Tell a New Partner/)] },
];
const pathways = PATHS.map((p) => ({ id: p.id, status: 'draft', title: p.title, pacing: 'One step per sitting. Any step can be skipped. Stop whenever you need to; nothing here is a test.', steps: p.steps.map((s, i) => { const c = tomeJ[s.tome]?.chapters.find((c) => s.re.test(c.title)); if (!c) { errors.push({ kind: 'pathway-step-unresolved', pathway: p.id, step: i + 1, tome: s.tome, pattern: String(s.re) }); return null; } return { step: i + 1, tome: s.tome, chapter: c.n, title: c.title, file: c.file, lines: c.lines }; }).filter(Boolean) }));
W('pathways.json', { status: 'draft', note: 'gated until author review; do not surface to readers', pathways });
W('link-errors.json', { errors, warnings });
console.log(JSON.stringify({ entities: volumes.length + siteRows.length + reg.length, volumes: volumes.length, sites: siteRows.length, concepts: reg.length, rose_lotus: roseLotus.length, backlinks: nEdges, bridges: pairs.slice(0, 40).length + Math.min(60, conc.length), pathways: pathways.length, errors: errors.length, warnings: warnings.length }));
