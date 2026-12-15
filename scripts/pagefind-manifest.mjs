// Lists every file Pagefind wrote, so the offline-save button can cache the whole search index. Output: dist/pagefind/files.json
import fs from 'node:fs'; import path from 'node:path';
const root = 'dist/pagefind', out = [];
const walk = (d) => { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, f.name); f.isDirectory() ? walk(p) : out.push(p); } };
walk(root);
const rows = out.filter((p) => !p.endsWith('files.json')).map((p) => ['/' + path.relative('dist', p).split(path.sep).join('/'), fs.statSync(p).size]);
// Offline save needs the search index and engine, not every chapter's fragment (those are fetched per volume) or the unused stock UI.
const core = rows.map((r) => r[0]).filter((u) => !u.includes('/fragment/') && !/ui|highlight/.test(u.split('/').pop()));
fs.writeFileSync(path.join(root, 'files.json'), JSON.stringify(core));
const kb = rows.reduce((a, r) => a + r[1], 0) / 1024;
const ckb = rows.filter((r) => core.includes(r[0])).reduce((a, r) => a + r[1], 0) / 1024;
console.log(`pagefind: ${rows.length} files, ${kb.toFixed(0)} KB total; ${core.length} files, ${ckb.toFixed(0)} KB cached by Save Volume (plus that volume's fragments)`);
