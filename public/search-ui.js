// Lazy full-text search (Pagefind, built into dist/pagefind). Loaded only when the dock's Find button is pressed.
// Falls back to a title search over /search.json if the index is missing. No storage, no network beyond same-origin files.
const BASE = new URL('./', import.meta.url).pathname; // the folder this file is served from (/tomes/)
let dlg, q, vs, fs, ul, st, ob, pf, titles, tm;
const el = (t, p = {}, k = []) => { const e = Object.assign(document.createElement(t), p); e.append(...k); return e; };
const opt = (s, label, val = '') => s.append(el('option', { value: val, textContent: label }));
async function boot() {
  if (dlg) return;
  q = el('input', { type: 'search', placeholder: 'Search every chapter', autocomplete: 'off', ariaLabel: 'Search the full text' });
  vs = el('select', { ariaLabel: 'Volume' }); fs = el('select', { ariaLabel: 'Tactic family' });
  ul = el('ul'); st = el('p', { className: 'meta', ariaLive: 'polite' });
  ob = el('p', { className: 'meta', role: 'status', textContent: 'Offline Mode — searching saved volumes only', hidden: true });
  const net = () => { ob.hidden = navigator.onLine; }; addEventListener('online', net); addEventListener('offline', net); net();
  const x = el('button', { type: 'button', className: 'x', textContent: 'Close' }); x.onclick = () => dlg.close();
  dlg = el('dialog', { id: 's-dlg', ariaLabel: 'Search chapters' }, [el('div', { className: 'row' }, [el('strong', { textContent: 'Search chapters' }), x]), q, el('div', { className: 'row sf' }, [vs, fs]), ob, st, ul]);
  dlg.setAttribute('data-pagefind-ignore', ''); document.body.append(dlg);
  opt(vs, 'All volumes'); opt(fs, 'All tactic families');
  try {
    pf = await import(BASE + 'pagefind/pagefind.js'); await pf.options({ excerptLength: 22, baseUrl: BASE });
    const f = await pf.filters();
    for (const k of Object.keys(f.volume || {})) opt(vs, k, k);
    for (const k of Object.keys(f.family || {})) opt(fs, k, k);
  } catch { pf = null; fs.hidden = vs.hidden = true; titles = fetch(BASE + 'search.json').then((r) => r.json()); }
  q.oninput = vs.onchange = fs.onchange = () => { clearTimeout(tm); tm = setTimeout(run, 140); };
}
async function run() {
  const s = q.value.trim(); ul.textContent = ''; st.textContent = '';
  if (s.length < 2) return;
  if (pf) {
    const filters = {}; if (vs.value) filters.volume = vs.value; if (fs.value) filters.family = fs.value;
    const r = await pf.search(s, { filters }); if (s !== q.value.trim()) return;
    let shown = 0;
    for (const h of r.results) {
      if (shown === 8) break;
      let d; try { d = await h.data(); } catch { continue; } // offline: only saved volumes have their text cached
      const li = el('li'), a = el('a', { href: d.url.replace(/index\.html$/, ''), textContent: d.meta.title || d.url });
      const ex = el('div', { className: 'meta' }); ex.innerHTML = d.excerpt; li.append(a, ex); ul.append(li); shown++;
    }
    st.textContent = shown ? `${r.results.length} chapters${r.results.length > shown ? `, showing ${shown}` : ''}` : navigator.onLine ? 'Nothing found.' : 'Offline: only volumes you saved can be searched.';
  } else {
    const rows = (await titles).filter((r) => r[1].toLowerCase().includes(s.toLowerCase())).slice(0, 8);
    st.textContent = rows.length ? 'Title matches' : 'Nothing found.';
    for (const [u, t, tt] of rows) ul.append(el('li', {}, [el('a', { href: u, textContent: `${t} (${tt})` })]));
  }
}
export async function open() { await boot(); ob.hidden = navigator.onLine; dlg.showModal(); q.focus(); }
