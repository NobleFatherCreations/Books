// Offline reading cache. Same-origin GETs only. Cache Storage is functional storage for offline reading; no tracking, no cookies.
const V = 'codex-v1', TIMEOUT = 3000, SCOPE = new URL('./', self.location).pathname; // /tomes/
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== V).map((k) => caches.delete(k)))).then(() => self.clients.claim())));
const fresh = async (req) => { const r = await fetch(req); if (r.ok) (await caches.open(V)).put(req, r.clone()); return r; };
const networkFirst = (req) => new Promise((ok) => {
  let done = false; const hit = () => caches.match(req, { ignoreSearch: true }).then((c) => c || caches.match(SCOPE));
  const t = setTimeout(async () => { const c = await hit(); if (c && !done) { done = true; ok(c); } }, TIMEOUT);
  fresh(req).then((r) => { clearTimeout(t); if (!done) { done = true; ok(r); } }, async () => { clearTimeout(t); if (!done) { done = true; ok((await hit()) || Response.error()); } });
});
const cacheFirst = async (req) => (await caches.match(req, { ignoreSearch: true })) || fresh(req);
self.addEventListener('fetch', (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.startsWith(SCOPE + '_astro/') || u.pathname.startsWith(SCOPE + 'pagefind/')) e.respondWith(cacheFirst(r));
  else e.respondWith(networkFirst(r));
});
self.addEventListener('message', (e) => {
  const m = e.data; if (!m || m.type !== 'save') return;
  const urls = [...new Set(m.urls)], total = urls.length; let done = 0, failed = 0, i = 0;
  const say = async () => { for (const c of await self.clients.matchAll()) c.postMessage({ key: m.key, done, total, failed }); };
  e.waitUntil((async () => {
    const cache = await caches.open(V);
    const worker = async () => { while (i < total) { const u = urls[i++]; try { if (!(await cache.match(u))) { const r = await fetch(u); if (!r.ok) throw 0; await cache.put(u, r); } } catch { failed++; } done++; if (done % 8 === 0 || done === total) await say(); } };
    await Promise.all(Array.from({ length: 6 }, worker)); await say();
  })());
});
