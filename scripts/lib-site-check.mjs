// Shared checks used by scripts/doctor.mjs and scripts/release-gate.mjs: internal links, orphans, redirect rules.
import fs from 'node:fs'; import path from 'node:path';
export const walk = (d, o = []) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); e.isDirectory() ? walk(p, o) : o.push(p); } return o; };
export function loadPages(D) { const H = new Map(); for (const f of walk(D)) if (f.endsWith('.html')) H.set('/' + path.relative(D, f).split(path.sep).join('/').replace(/index\.html$/, ''), fs.readFileSync(f, 'utf8')); return H; }
// Broken internal <a href> targets (inline <script> text is ignored) and pages unreachable from "/" by static links.
export function linkReport(D, H) {
  const exists = (u) => H.has(u) || H.has(u.replace(/\/$/, '') + '/') || (fs.existsSync(path.join(D, u)) && fs.statSync(path.join(D, u)).isFile());
  // The shell is served under /tomes/; dist/ is unprefixed. A root path outside /tomes/ would land on the hub, so it counts as broken here.
  const norm = (href, from) => { try { const u = new URL(href, 'http://x/tomes' + from); if (u.origin !== 'http://x') return null; const p = decodeURIComponent(u.pathname); return p === '/tomes' || p.startsWith('/tomes/') ? p.slice(6) || '/' : '/!outside-shell' + p; } catch { return null; } };
  const broken = [], edges = new Map();
  for (const [p, h0] of H) { const h = h0.replace(/<script[\s\S]*?<\/script>/g, ''), out = new Set();
    for (const m of h.matchAll(/<a\s[^>]*?href="([^"#][^"]*)"/g)) { if (/^(mailto:|tel:|javascript:)/.test(m[1])) continue; const t = norm(m[1].replace(/&amp;/g, '&'), p); if (!t) continue; out.add(t); if (!exists(t)) broken.push(`${p} -> ${t}`); }
    edges.set(p, out); }
  const seen = new Set(['/']), q = ['/']; while (q.length) { const p = q.shift(); for (const t of edges.get(p) || []) { const k = t.endsWith('/') ? t : t + '/'; if (H.has(k) && !seen.has(k)) { seen.add(k); q.push(k); } } }
  return { broken, orphans: [...H.keys()].filter((p) => !seen.has(p) && !/^\/404/.test(p)) };
}
// Redirect rules: self-loops, chains (a 3xx target that is itself a 3xx source), duplicate sources, placeholders, and 301s shadowed by an earlier splat/exact rule.
// A 200 proxy rule (e.g. /atwill -> https://...netlify.app/) is a rewrite, not a redirect, so it cannot form a loop with a 301.
export function redirectReport(files) {
  const problems = []; let total = 0, redirects = 0;
  for (const f of files) { if (!fs.existsSync(f)) continue; const rules = [];
    fs.readFileSync(f, 'utf8').split('\n').forEach((l, i) => { const w = l.trim().split(/\s+/); if (!l.trim() || l.trim().startsWith('#') || w.length < 2) return; rules.push({ from: w[0], to: w[1], st: parseInt(w[2] || '301', 10), line: i + 1 }); });
    total += rules.length; const r3 = rules.filter((r) => r.st >= 300 && r.st < 400); redirects += r3.length; const src = new Map();
    for (const r of r3) { if (src.has(r.from)) problems.push(`${path.basename(f)}:${r.line} duplicate source ${r.from}`); src.set(r.from, r); }
    for (const r of r3) { if (r.from === r.to) problems.push(`${path.basename(f)}:${r.line} self-loop ${r.from}`); else if (src.has(r.to)) problems.push(`${path.basename(f)}:${r.line} chain ${r.from} -> ${r.to}`); }
    // a redirect is shadowed if an earlier rule already matches its source (same exact source, or a splat whose prefix covers it)
    rules.forEach((r, i) => { if (!(r.st >= 300 && r.st < 400)) return; const hit = rules.slice(0, i).find((e) => e.from === r.from || (e.from.includes('*') && r.from.startsWith(e.from.slice(0, e.from.indexOf('*'))))); if (hit) problems.push(`${path.basename(f)}:${r.line} 301 ${r.from} is shadowed by ${hit.from} (line ${hit.line})`); });
    if (/<PUBLIC_[A-Z_]+>|%3CPUBLIC_/.test(fs.readFileSync(f, 'utf8').split('\n').filter((l) => !l.trim().startsWith('#')).join('\n'))) problems.push(`${path.basename(f)} contains a <PUBLIC_...> placeholder`);
  }
  return { total, redirects, problems };
}
