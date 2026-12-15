#!/usr/bin/env node
// cross-ref-map.yaml -> content/index/terms/<letter>.json (+ -2, -3 when a letter exceeds 3k tokens) + term-directory.json
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { readCrossRef, tokens } from './lib-crossref.mjs';
const IDX = path.join(path.dirname(fileURLToPath(import.meta.url)), '../content/index'), DIR = path.join(IDX, 'terms');
const terms = readCrossRef(path.join(IDX, 'cross-ref-map.yaml'));
fs.rmSync(DIR, { recursive: true, force: true }); fs.mkdirSync(DIR, { recursive: true });
const FMT = 'term id -> {n: name, h: home file, m: {tome: [count, "NNN-slug.md:line", ...]}}; full path = content/tomes/<tome>/<NNN-slug.md>; h is relative to content/tomes/';
const strip = (p) => p.replace(/^content\/tomes\//, '');
const groups = {};
for (const t of terms) { const c = t.id[0].toLowerCase(); (groups[/[a-z]/.test(c) ? c : 'other'] ||= []).push(t); }
const dir = {}; const sizes = [];
const letters = [...'abcdefghijklmnopqrstuvwxyz', 'other'];
for (const L of letters) {
  const list = groups[L] || []; let part = 1, cur = {}, curTok = 150;
  const flush = (last) => {
    const name = part === 1 ? L : `${L}-${part}`;
    if (!Object.keys(cur).length && !(last && part === 1)) return;
    const obj = { _format: FMT, terms: cur }; fs.writeFileSync(path.join(DIR, name + '.json'), JSON.stringify(obj) + '\n');
    sizes.push([name, tokens(obj), Object.keys(cur).length]); cur = {}; curTok = 150; part++;
  };
  for (const t of list) {
    const e = { n: t.name, h: strip(t.home), m: Object.fromEntries(Object.entries(t.mentions).map(([k, v]) => [k, [v.count, ...v.at.map((a) => a.replace(new RegExp('^content/tomes/' + k + '/'), ''))]])) };
    const tk = tokens(e) + 4;
    if (curTok + tk > 2900) flush(false);
    cur[t.id] = e; curTok += tk; dir[t.id] = `content/index/terms/${part === 1 ? L : L + '-' + part}.json`;
  }
  flush(true);
}
fs.writeFileSync(path.join(IDX, 'term-directory.json'), JSON.stringify(dir) + '\n');
console.log(`shards ${sizes.length}, terms ${terms.length}, max shard ${Math.max(...sizes.map((s) => s[1]))} tokens, directory ${tokens(dir)} tokens`);
