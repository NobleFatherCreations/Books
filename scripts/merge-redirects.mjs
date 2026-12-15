#!/usr/bin/env node
// Merges the verified exact 301s from staging/_redirects into hub/catalogue-redesign._redirects, strictly ABOVE the first splat or proxy rule.
// Idempotent: the block between the BEGIN/END markers is replaced on every run. Lines containing <PUBLIC_...> placeholders are never merged.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), TARGET = path.join(ROOT, 'hub/catalogue-redesign._redirects');
const B = '# ==== BEGIN verified 301s (scripts/merge-redirects.mjs; from staging/_redirects) ====', E = '# ==== END verified 301s ====';
const add = fs.readFileSync(path.join(ROOT, 'staging/_redirects'), 'utf8').split('\n').filter((l) => l.trim() && !l.startsWith('#') && !/<PUBLIC_|%3CPUBLIC_/.test(l));
let t = fs.readFileSync(TARGET, 'utf8').replace(new RegExp(`${B}[\\s\\S]*?${E}\\n\\n?`), '');
const lines = t.split('\n'); let at = lines.findIndex((l) => l.trim() && !l.startsWith('#'));
if (at < 0) at = lines.length; // first real rule (a proxy or splat); the block goes right above it, keeping any comment header above the block
while (at > 0 && lines[at - 1].startsWith('# ----')) at--; // keep a section heading attached to its rules
lines.splice(at, 0, B, ...add, E, '');
fs.writeFileSync(TARGET, lines.join('\n'));
console.log(`merged ${add.length} 301s above line ${at + 1} of hub/catalogue-redesign._redirects`);
