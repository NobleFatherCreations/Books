// One-tap offline save for a volume (used by the home catalogue). Same steps as the volume page: chapters, search index, search text.
export async function saveVolume(slug, title, count, B, say) {
  const key = 'v:' + slug;
  const reg = await navigator.serviceWorker.ready;
  const [j, f] = await Promise.all([fetch(B + '/' + slug + '/chapters.json').then((r) => r.json()), fetch(B + '/pagefind/files.json').then((r) => (r.ok ? r.json() : [])).catch(() => [])]);
  const u = [B + '/', B + '/search-ui.js', B + '/search.json', B + '/cards.json', B + '/' + slug + '/', B + '/' + slug + '/chapters.json'];
  if (count > 150) u.push(B + '/' + slug + '/all/');
  j.all.forEach((c) => u.push(B + '/' + slug + '/' + c + '/'));
  f.forEach((x) => u.push(B + x));
  return new Promise((done) => {
    const on = async (e) => {
      const m = e.data; if (!m || m.key !== key) return;
      if (m.done < m.total) return say('Saving ' + m.done + ' of ' + m.total);
      navigator.serviceWorker.removeEventListener('message', on);
      if (m.failed) { say('Saved with ' + m.failed + ' missing. Try again online.'); return done(false); }
      say('Saving search text');
      try { const pf = await import(B + '/pagefind/pagefind.js'), r = await pf.search(null, { filters: { volume: title } }); let i = 0; const w = async () => { while (i < r.results.length) { try { await r.results[i++].data(); } catch {} } }; await Promise.all([w(), w(), w(), w(), w(), w()]); say('Saved. Works offline.'); } catch { say('Chapters saved. Search text could not be saved.'); }
      done(true);
    };
    navigator.serviceWorker.addEventListener('message', on);
    reg.active.postMessage({ type: 'save', key, urls: [...new Set(u)] });
  });
}
