// Inventory every tracked MP4 and write the Cloudflare R2 offload manifest plus ready-to-paste _redirects lines.
// Read-only: deletes nothing, uploads nothing. Output: staging/r2-offload-manifest.json
import { execSync } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto';
const files = execSync("git ls-files '*.mp4'", { encoding: 'utf8' }).split('\n').filter(Boolean);
const HOST = '<PUBLIC_MEDIA_CDN_URL>'; // e.g. https://media.example.com, the R2 public bucket or custom domain
const SERVED = { 'hub/media/intro.mp4': '/media/intro.mp4', 'library/wook/video/companion.mp4': '/wook/video/companion.mp4' }; // paths the live site actually serves
const items = files.map((f) => {
  const b = fs.readFileSync(f), name = path.basename(f), key = 'video/' + name;
  return { path: f, bytes: b.length, mb: +(b.length / 1048576).toFixed(2), sha256: crypto.createHash('sha256').update(b).digest('hex'), r2_key: key, served_at: SERVED[f] || null, redirect: SERVED[f] ? `${SERVED[f]}  ${HOST}/${key}  301` : null };
});
const total = items.reduce((a, i) => a + i.bytes, 0);
const m = { generated_by: 'scripts/audit-media-offload.mjs', note: 'Nothing is deleted or uploaded by this script. Upload with the owner\'s go-ahead, then replace the placeholder host.', tracked_mp4: items.length, total_mb: +(total / 1048576).toFixed(2), redirects: items.filter((i) => i.redirect).map((i) => i.redirect), items };
fs.mkdirSync('staging', { recursive: true }); fs.writeFileSync('staging/r2-offload-manifest.json', JSON.stringify(m, null, 1));
// The placeholder lines live ONLY here, never in dist/_redirects; the release gate fails if one reaches dist/.
fs.writeFileSync('staging/_redirects.r2-media.txt', '# Paste into the deploy _redirects ONLY after replacing <PUBLIC_MEDIA_CDN_URL> with the real bucket host.\n' + m.redirects.join('\n') + '\n');
console.log(`${items.length} tracked MP4s, ${m.total_mb} MB inventoried -> staging/r2-offload-manifest.json`);
