#!/usr/bin/env node
// Offline check that every .mcp.json server has a runnable launcher here. --apply moves failures to "_disabled" (ignored by clients).
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), F = path.join(ROOT, '.mcp.json');
const cfg = JSON.parse(fs.readFileSync(F, 'utf8')); const bad = {}; const ok = [];
const which = (c) => { try { return execFileSync('sh', ['-c', 'command -v "$0"', c], { encoding: 'utf8' }).trim(); } catch { return null; } };
for (const [name, s] of Object.entries(cfg.mcpServers)) {
  const why = [];
  if (!which(s.command)) why.push(`command not found: ${s.command}`);
  for (const a of s.args || []) if (/\.(py|mjs|js)$/.test(a) && !fs.existsSync(path.join(ROOT, a))) why.push(`missing file: ${a}`);
  if (s.command.startsWith('python') && !why.length) { try { execFileSync(s.command, ['-c', 'import mcp'], { stdio: 'ignore' }); } catch { why.push('python module "mcp" not importable'); } }
  if (why.length) bad[name] = why; else ok.push(name);
}
console.log(JSON.stringify({ ok, disabled: bad }));
if (process.argv.includes('--apply') && Object.keys(bad).length) { cfg._disabled = { ...(cfg._disabled || {}) }; for (const n of Object.keys(bad)) { cfg._disabled[n] = cfg.mcpServers[n]; delete cfg.mcpServers[n]; } fs.writeFileSync(F, JSON.stringify(cfg, null, 2) + '\n'); }
process.exit(Object.keys(bad).length ? 1 : 0);
