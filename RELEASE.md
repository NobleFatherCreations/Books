# Release runbook

Mobile-friendly. Nothing here runs by itself; every step needs you.

## Where the shell goes live (read first)
The main site is the hub, deployed by Netlify CLI from `hub/` (no git link). The Codex shell must never replace it, so it lives only under `/tomes/` as its own Netlify site, proxied by the hub like every other book. Nothing in the hub changes until you do this:
1. Netlify: new site from this repo, build `npm run build`, publish `dist` (settings come from `netlify.toml`). Note its name, for example `noble-codex`.
2. Check: `node scripts/hub-reconcile.mjs` must print `"ok":true`.
3. Patch the hub (adds the `/tomes` proxy, one Sitemap line, one llms.txt section): `node scripts/hub-reconcile.mjs --apply --site noble-codex`
4. Deploy the hub as you normally do. Only then do `/tomes/` pages appear.

## 0. Check first
```
npm run release:gate
```
Must print `GO: 8/8`. If not, stop.

## 1. Merge (one line)
```
git fetch origin && git checkout claude/funny-cerf-d2ezik && git merge --no-ff feat/codex-sovereign-os -m "Merge Codex reading shell" && git push origin claude/funny-cerf-d2ezik
```
This is a manual step. Nothing merges automatically.

## 2. Netlify settings (all optional)
Site settings, Environment variables, then add any of these and redeploy:

| Variable | What it does | If unset |
|---|---|---|
| `PUBLIC_MEDIA_CDN_URL` | R2 public host, no trailing slash. Turns on video and audio | Videos show "not published yet", audio bar on standby |
| `PUBLIC_COMPANION_AUDIO` | One audio file URL for the bar | Falls back to the CDN playlist |
| `PUBLIC_VENMO_URL` | Venmo link in the support band | Link hidden |
| `PUBLIC_CASHAPP_URL` | Cash App link in the support band | Link hidden |
| `PUBLIC_SITE_URL` | Base for canonicals and sitemap | `https://noblefathercreations.com` |
| `PUBLIC_INDEXABLE=true` | Removes `noindex` so search engines can index | Pages stay `noindex` |
| `PUBLIC_ENABLE_DRAFTS=true` | Builds the draft pathways preview (`/?preview=pathways`) | Drafts never reach the build |

Build command: `npm run build`. Publish directory: `dist`.

## 3. Media
Upload the 9 tracked MP4s to R2 under `video/` (list: `staging/r2-offload-manifest.json`). Then paste `staging/_redirects.r2-media.txt` into the deploy `_redirects` after replacing `<PUBLIC_MEDIA_CDN_URL>`. The gate fails if the placeholder reaches `dist/`. MP4s stay in Git until you say otherwise.

## 4. Rollback (one line)
```
git revert -m 1 HEAD && git push origin claude/funny-cerf-d2ezik
```
Or in Netlify: Deploys, pick the last good deploy, Publish deploy.
