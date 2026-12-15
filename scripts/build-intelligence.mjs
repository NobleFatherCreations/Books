#!/usr/bin/env node
// graph-coords.json, voice-profile.json, smart-cards.json (content/index/). Read-only over content/tomes. Deterministic.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { fileURLToPath } from 'node:url';
import { tokens } from './lib-crossref.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), IDX = path.join(ROOT, 'content/index');
const J = (f) => JSON.parse(fs.readFileSync(path.join(IDX, f), 'utf8')), W = (f, o) => fs.writeFileSync(path.join(IDX, f), JSON.stringify(o) + '\n');
const cat = J('catalogue-index.json'), br = J('bridges.json');

// ---- graph: cluster centres on a circle, volumes on a small ring, concepts at the weighted centre of their volumes
const CL = { analysis: ['pattern-decoder', 'fractal', 'fractal-2', 'fractal-entertainment', 'fracture', 'loop', 'scale'], recovery: ['sovereign-divine-feminine', 'silence', 'longafter', 'repair', 'atwill', 'slowtake'], festival: ['festie-codex', 'festie-bible'], faith_and_young: ['sacred-divide', 'playground-protectors'] };
const COLOR = { analysis: '#8fa8c8', recovery: '#c89f8f', festival: '#b58fc8', faith_and_young: '#c8bf8f' };
const h = (s) => parseInt(crypto.createHash('sha256').update(s).digest('hex').slice(0, 8), 16) / 0xffffffff;
const r1 = (n) => Math.round(n * 10) / 10; const pos = {}; const nodes = []; const cn = Object.keys(CL);
cn.forEach((c, ci) => { const a = (ci / cn.length) * 2 * Math.PI - Math.PI / 2, cx = 400 * Math.cos(a), cy = 400 * Math.sin(a); CL[c].forEach((v, vi) => { const b = (vi / CL[c].length) * 2 * Math.PI, x = cx + 110 * Math.cos(b), y = cy + 110 * Math.sin(b); pos[v] = [x, y]; const t = cat.tomes.find((t) => t.slug === v); nodes.push({ id: v, t: 'v', x: r1(x), y: r1(y), c: COLOR[c], r: Math.round(6 + Math.sqrt(t.words) / 40) }); }); });
const clusterOf = Object.fromEntries(Object.entries(CL).flatMap(([c, vs]) => vs.map((v) => [v, c])));
for (const k of br.concepts.slice(0, 40)) { const ps = k.tomes.filter((t) => pos[t]); const x = ps.reduce((a, t) => a + pos[t][0], 0) / ps.length + (h(k.id + 'x') - 0.5) * 60, y = ps.reduce((a, t) => a + pos[t][1], 0) / ps.length + (h(k.id + 'y') - 0.5) * 60; const top = ps.map((t) => clusterOf[t]).sort((a, b) => ps.filter((t) => clusterOf[t] === b).length - ps.filter((t) => clusterOf[t] === a).length)[0]; nodes.push({ id: k.id, t: 'c', x: r1(x), y: r1(y), c: COLOR[top], r: 3 }); }
const edges = br.volume_pairs.slice(0, 30).map((p) => [p.a, p.b, p.weight]);
const graph = { note: 'static layout, no runtime physics. nodes t: v=volume c=bridge concept; edges [from,to,weight]', clusters: COLOR, nodes, edges };
W('graph-coords.json', graph);

// ---- voice profile (author voice: skip the two Fractal 2 / entertainment duplicates and the tactic pages)
const STOP = new Set('the a an and or but of to in on at for with from by as is are was were be been it its this that these those you your i me my we our they them their he she his her not no so if then than too very can could would should will just about into out up down over more most some any all each there here what when where who how why do does did have has had one'.split(' '));
let sents = [], paras = 0, words = 0, contr = 0, you = 0, qn = 0, freq = new Map(); const opener = new Map();
for (const t of cat.tomes) { if (['fractal-2', 'fractal-entertainment', 'pattern-decoder'].includes(t.slug)) continue;
  for (const f of fs.readdirSync(path.join(ROOT, 'content/tomes', t.slug))) { const txt = fs.readFileSync(path.join(ROOT, 'content/tomes', t.slug, f), 'utf8').split('\n'); let inFm = 0;
    for (const l of txt) { if (l === '---') { inFm++; continue; } if (inFm < 2 || !l || /^(#|- |> )/.test(l)) continue; paras++;
      for (const s of l.split(/(?<=[.!?])\s+(?=[“"‘']?[A-Z])/)) { const w = s.split(/\s+/).filter((x) => /[\p{L}\p{N}]/u.test(x)); if (!w.length) continue; sents.push(w.length); words += w.length; if (s.trim().endsWith('?')) qn++; const o = w[0].toLowerCase().replace(/[^\p{L}']/gu, ''); opener.set(o, (opener.get(o) || 0) + 1);
        for (const x of w) { const k = x.toLowerCase().replace(/[^\p{L}']/gu, ''); if (/['’]/.test(k)) contr++; if (k === 'you' || k === 'your') you++; if (k.length > 3 && !STOP.has(k)) freq.set(k, (freq.get(k) || 0) + 1); } } } } }
sents.sort((a, b) => a - b); const pct = (p) => sents[Math.floor(p * (sents.length - 1))];
const per1k = (n) => Math.round((n / words) * 1000 * 10) / 10;
const top = (m, n) => [...m.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, n);
const voice = { basis: 'prose of 14 volumes, excluding Pattern Decoder tactic pages and the two Fractal 2 copies', words, sentences: sents.length, sentence_len: { mean: Math.round((words / sents.length) * 10) / 10, p10: pct(.1), median: pct(.5), p90: pct(.9) }, short_sentence_share_le6: Math.round((sents.filter((x) => x <= 6).length / sents.length) * 100) / 100, words_per_paragraph: Math.round((words / paras) * 10) / 10, per_1000_words: { you_your: per1k(you), contractions: per1k(contr), questions: Math.round((qn / sents.length) * 1000) / 10 + ' per 1000 sentences' }, signature_words: top(freq, 40).map((x) => x[0]), sentence_openers: top(opener, 12).map((x) => x[0]) };
W('voice-profile.json', voice);

// ---- smart cards: Pattern Decoder, fields lifted verbatim from the chapter text
const pd = J('tomes/pattern-decoder.json'); const cards = [];
for (const c of pd.chapters) {
  const lines = fs.readFileSync(path.join(ROOT, c.file), 'utf8').split('\n'); const H = (name) => c.headings.find((x) => x[1] === name);
  const firstAfter = (hd, re, n) => { if (!hd) return []; const out = []; for (let i = hd[2]; i < Math.min(hd[3], lines.length) && out.length < n; i++) { const l = lines[i]; if (l && !l.startsWith('#') && (!re || re.test(l))) out.push([i + 1, l.replace(/^- /, '')]); } return out; };
  const cm = lines.slice(12, 20).join(' ').match(/on the (.+?) line\./); const sg = firstAfter(H('Signs it might be this'), /^- /, 3), st = firstAfter(H('Step back'), null, 1);
  cards.push({ t: c.title, cat: cm ? cm[1] : null, ind: sg.map((x) => x[1]), ground: st[0] ? st[0][1].replace(/^- /, '') : null, at: `${c.file}:${H('Signs it might be this') ? H('Signs it might be this')[2] : 13}`, g: st[0] ? `${c.file}:${st[0][0]}` : null });
}
W('smart-cards.json', { note: 'fields are verbatim lines. cat = line/category named in the entry; ind = first 3 "Signs it might be this"; ground = first line under "Step back"; at/g = file:line of each', cards });
console.log(JSON.stringify({ graph_nodes: nodes.length, graph_kb: +(fs.statSync(path.join(IDX, 'graph-coords.json')).size / 1024).toFixed(1), voice_tokens: tokens(voice), cards: cards.length, cards_missing_ind: cards.filter((c) => !c.ind.length).length, cards_missing_ground: cards.filter((c) => !c.ground).length }));
