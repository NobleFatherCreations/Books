#!/usr/bin/env node
// content/index/playlist.json from instruments/music/MANIFEST.json (read-only), plus content/index/media.json for videos.
// Stores titles and relative file names only; the host comes from PUBLIC_MEDIA_CDN_URL at build time.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), IDX = path.join(ROOT, 'content/index');
const m = JSON.parse(fs.readFileSync(path.join(ROOT, 'instruments/music/MANIFEST.json'), 'utf8'));
const tracks = m.tracks.map((t) => ({ id: t.slug, title: t.title, file: t.file, shelf: t.shelfName, duration: Math.round(t.duration) }));
fs.writeFileSync(path.join(IDX, 'playlist.json'), JSON.stringify({ note: 'file is relative to <PUBLIC_MEDIA_CDN_URL>/audio/. existing public host of the same files: ' + m.audioBase, tracks }) + '\n');
// videos: the six rendered decks that exist in exports/ (kept out of the deploy payload; hosted on R2). Posters live in public/media/posters.
const dir = path.join(ROOT, 'exports'); const vids = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.mp4')).sort() : [];
const title = (f) => f.replace(/\.mp4$/, '').replace(/-/g, ' ').replace(/^./, (c) => c.toUpperCase());
fs.writeFileSync(path.join(IDX, 'media.json'), JSON.stringify({ note: 'src is relative to <PUBLIC_MEDIA_CDN_URL>/video/. transcripts not yet written: null', videos: vids.map((f) => ({ id: f.replace(/\.mp4$/, ''), title: title(f), src: f, poster: fs.existsSync(path.join(ROOT, 'public/media/posters', f.replace(/\.mp4$/, '.avif'))) ? `/media/posters/${f.replace(/\.mp4$/, '.avif')}` : null, transcript: null })) }) + '\n');
console.log(`tracks ${tracks.length}, videos ${vids.length}`);
