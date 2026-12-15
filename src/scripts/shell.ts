// One shared, cacheable script for the reading shell: dock, card drawer, companion audio, bridge-note fold.
export {};
const BASE = import.meta.env.BASE_URL; // '/tomes/'
// ActionDock
{
  // Quick exit: Escape or tap. Replaces the history entry so Back does not return here.
  const EXIT = 'https://www.google.com/';
  const R = document.documentElement, $ = (i: string) => document.getElementById(i) as HTMLElement;
  const AT = ['obsidian', 'dusk', 'parchment'], NAME = ['Obsidian', 'Dusk', 'Parchment'], SHORT = ['Obs', 'Dusk', 'Parch'];
  const put = (k: string, v: string | null) => { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} };
  const sync = () => {
    const a = Math.max(0, AT.indexOf(R.dataset.atmosphere || 'obsidian'));
    $('d-atmo').firstElementChild!.textContent = SHORT[a]; $('d-atmo').setAttribute('aria-label', `Atmosphere: ${NAME[a]}. Press to change`);
    const c = R.hasAttribute('data-calm'); $('d-calm').setAttribute('aria-pressed', String(c));
  };
  const leave = () => location.replace(EXIT);
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); leave(); } }, true);
  document.addEventListener('click', (e) => {
    const b = (e.target as HTMLElement).closest('button'); if (!b) return;
    if (b.id === 'd-exit') leave();
    else if (b.id === 'd-atmo') { R.dataset.atmosphere = AT[(AT.indexOf(R.dataset.atmosphere || 'obsidian') + 1) % 3]; put('codex_atmosphere', R.dataset.atmosphere); sync(); }
    else if (b.id === 'd-calm') { put('codex_calm', R.toggleAttribute('data-calm') ? '1' : null); sync(); }
    else if (b.id === 'd-search') import(/* @vite-ignore */ BASE + 'search-ui.js').then((m) => m.open());
  });
  // carry atmosphere and calm into the next page
  document.addEventListener('astro:before-swap', (e: any) => { const d = e.newDocument.documentElement; for (const k of ['atmosphere']) if (R.dataset[k]) d.dataset[k] = R.dataset[k]; R.hasAttribute('data-calm') ? d.setAttribute('data-calm', '') : d.removeAttribute('data-calm'); });
  document.addEventListener('astro:after-swap', sync);
  sync();
  if (location.protocol !== 'file:') addEventListener('load', () => navigator.serviceWorker?.register(BASE + 'sw.js').catch(() => {}));
}
// SmartCardDrawer
{
    let data: Promise<Record<string, any>> | null = null;
    const set = (id: string, v: string) => (document.getElementById(id)!.textContent = v || '');
    document.addEventListener('click', async (e) => {
      const dlg = document.getElementById('card-dlg') as HTMLDialogElement | null; if (!dlg) return;
      const el = e.target as HTMLElement, b = el.closest('.term') as HTMLElement | null;
      if (b) {
        const id = b.dataset.term!; data ||= fetch(BASE + 'cards.json').then((r) => r.json());
        const c = (await data)[id]; if (!c) return;
        set('card-t', c[0]); set('card-cat', c[1]); set('card-g', c[3] || 'No grounding step recorded for this entry.');
        const ul = document.getElementById('card-ind')!; ul.textContent = ''; for (const i of c[2]) { const li = document.createElement('li'); li.textContent = i; ul.append(li); }
        const [tm, ch] = id.split('/'); (document.getElementById('card-link') as HTMLAnchorElement).href = `${BASE}${tm}/${ch}/`;
        dlg.showModal();
      } else if (el.id === 'card-close' || el === dlg) dlg.close();
    });
}
// CompanionAudio
{
  const bar = document.getElementById('companion-audio'), sel = document.getElementById('ca-sel') as HTMLSelectElement | null, au = document.getElementById('ca-a') as HTMLAudioElement | null;
  if (bar && sel && au) {
    const { one } = bar.dataset; let loaded = false;
    if (one) { sel.hidden = true; au.src = one; }
    const load = async () => {
      if (loaded || one) return; loaded = true; sel.add(new Option('Choose a track', ''));
      const pl = await (await fetch(BASE + 'playlist.json')).json();
      for (const t of pl.tracks) sel.add(new Option(`${t.title} (${Math.round(t.duration / 60)} min)`, t.url));
    };
    sel.addEventListener('focus', load); sel.addEventListener('pointerdown', load);
    sel.addEventListener('change', () => { if (sel.value) { au.src = sel.value; au.play().catch(() => {}); } });
  }
}
// BridgeNotes
{
  const fold = () => { if (innerWidth < 1120) document.querySelectorAll<HTMLDetailsElement>('[data-bridge]').forEach((d) => (d.open = false)); };
  document.addEventListener('astro:page-load', fold); fold();
}
