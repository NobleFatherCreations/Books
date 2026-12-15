// Turns one tome's extracted markdown into staging/print/<slug>.json for templates/tome-print.typ. Text is passed through untouched.
import fs from 'node:fs'; import path from 'node:path';
const slug = process.argv[2]; if (!slug) { console.error('usage: node scripts/build-print-data.mjs <tome-slug>'); process.exit(1); }
const cat = JSON.parse(fs.readFileSync('content/index/catalogue-index.json', 'utf8')), t = cat.tomes.find((x) => x.slug === slug);
if (!t) { console.error('unknown tome ' + slug); process.exit(1); }
const dir = path.join('content/tomes', slug), chapters = [];
for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.md')).sort()) {
  const raw = fs.readFileSync(path.join(dir, f), 'utf8'), title = (raw.match(/^title: "(.*)"$/m) || [])[1] || f;
  let body = raw.replace(/^---\n[\s\S]*?\n---\n/, '').split('\n'); if (body.find((l) => l.trim())?.startsWith('# ')) body.splice(body.findIndex((l) => l.trim()), 1);
  const blocks = [];
  for (const l of body) { if (!l.trim()) continue; const h = l.match(/^(#{2,6}) (.*)/); if (h) blocks.push({ k: 'h' + (h[1].length - 1), t: h[2] }); else if (l.startsWith('> ')) blocks.push({ k: 'q', t: l.slice(2) }); else if (l.startsWith('- ')) blocks.push({ k: 'li', t: l.slice(2) }); else blocks.push({ k: 'p', t: l }); }
  chapters.push({ title: title.replace(/\\"/g, '"'), blocks });
}
fs.mkdirSync('staging/print', { recursive: true });
fs.writeFileSync(`staging/print/${slug}.json`, JSON.stringify({ title: t.title, roman: t.roman, chapters }));
console.log(`${slug}: ${chapters.length} chapters -> staging/print/${slug}.json`);
