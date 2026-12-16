/* Homepage v23. No libraries. Nothing is stored: no cookies, no localStorage, no sessionStorage.
   Audio plays only when someone presses a button. Motion is opacity and transform only and stands down for Calm and for prefers-reduced-motion. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement, rm = matchMedia('(prefers-reduced-motion: reduce)');
  const still = () => rm.matches || root.hasAttribute('data-calm');
  const D = JSON.parse($('#home-data').textContent), by = Object.fromEntries(D.books.map(b => [b.slug, b]));
  root.classList.add('js');
  const live = $('#live'), say = t => { live.textContent = ''; setTimeout(() => live.textContent = t, 40); };
  let audio = null;

  /* ---- Leave now: the button and Esc. Esc closes an open dialog first (the browser does that), and only leaves when nothing is open. ---- */
  const leave = () => { try { $$('audio').forEach(a => a.pause()); root.style.visibility = 'hidden'; } catch (e) {} location.replace('https://google.com'); };
  $$('[data-leave]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); leave(); }));
  addEventListener('keydown', e => { if (e.key === 'Escape' && !$('dialog[open]')) leave(); });

  /* ---- Calm ---- */
  const calmBtn = $('#calm'), pauseAll = () => { if (audio) { audio.pause(); syncMed(); } };
  calmBtn.addEventListener('click', () => { const on = !root.hasAttribute('data-calm'); root.toggleAttribute('data-calm', on); calmBtn.setAttribute('aria-pressed', on); if (on) { pauseAll(); stopRot(); light(1); } else startRot(); say(on ? 'Calm mode on' : 'Calm mode off'); });

  /* ---- Menu dialog ---- */
  const menu = $('#menu'), mbtn = $('#menu-btn');
  mbtn.addEventListener('click', () => { menu.showModal(); mbtn.setAttribute('aria-expanded', 'true'); });
  menu.addEventListener('close', () => { mbtn.setAttribute('aria-expanded', 'false'); mbtn.focus({ preventScroll: true }); });
  menu.addEventListener('click', e => { if (e.target === menu || e.target.closest('[data-close]') || e.target.closest('a[href^="#"]')) menu.close(); });

  /* ---- Guided meditation: plays only on a press ---- */
  const medBtns = $$('[data-med]');
  function syncMed() { const on = audio && !audio.paused; medBtns.forEach(b => { b.setAttribute('aria-pressed', on ? 'true' : 'false'); const w = $('.w', b); if (w && b.id === 'med') w.textContent = on ? 'Pause' : 'Meditate'; }); }
  medBtns.forEach(b => b.addEventListener('click', () => {
    if (!audio) { audio = new Audio('/media/v18/meditation.mp3'); audio.preload = 'none'; audio.addEventListener('ended', syncMed); audio.addEventListener('pause', syncMed); audio.addEventListener('play', syncMed); }
    if (audio.paused) { audio.play().catch(() => say('The meditation could not start')); say('Guided meditation playing, about ten minutes'); } else { audio.pause(); say('Meditation paused'); }
    syncMed();
  }));

  /* ---- Hero: the lamp walks along the shelf; the name under it changes ---- */
  const hbs = $$('.hb'), pairs = $$('.pair'), pool = $('.pool'), rotBtn = $('#rot');
  let cur = 1, timer = null, paused = false;
  function light(i) {
    cur = i;
    hbs.forEach((b, k) => b.classList.toggle('on', k === i));
    pairs.forEach((p, k) => { p.classList.toggle('on', k === i); p.toggleAttribute('inert', k !== i); p.setAttribute('aria-hidden', k !== i); });
    const b = hbs[i]; if (b && pool) { const sh = b.parentElement.getBoundingClientRect(); pool.style.setProperty('--px', (b.offsetLeft + b.offsetWidth / 2 - pool.offsetWidth / 2) + 'px'); }
  }
  function startRot() { stopRot(); if (still() || paused) return; timer = setInterval(() => light((cur + 1) % hbs.length), 6000); }
  function stopRot() { clearInterval(timer); timer = null; }
  light(1);
  hbs.forEach((b, i) => { b.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { stopRot(); light(i); } }); b.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') startRot(); }); b.addEventListener('focus', () => { stopRot(); light(i); }); });
  rotBtn.addEventListener('click', () => { paused = !paused; rotBtn.setAttribute('aria-pressed', paused); $('.rl', rotBtn).textContent = paused ? 'Play the shelf' : 'Pause the shelf'; paused ? stopRot() : startRot(); });
  startRot();
  addEventListener('resize', () => light(cur), { passive: true });
  document.addEventListener('visibilitychange', () => document.hidden ? stopRot() : startRot());

  /* ---- Book dialog ---- */
  const dlg = $('#bk'), arts = $$('.dt', dlg); let opener = null, order = [], flying = null;
  const art = s => arts.find(a => a.dataset.slug === s);
  function rise(a) { if (still()) return; a.classList.add('rise'); $$('.l', a).forEach((el, i) => el.style.setProperty('--d', i)); requestAnimationFrame(() => requestAnimationFrame(() => a.classList.remove('rise'))); }
  function fly(src, a) {
    if (still() || !src) return;
    const img = $('.dt-cov img', a), to = img.getBoundingClientRect(), from = src.getBoundingClientRect();
    if (!to.width || !from.width) return;
    img.classList.add('land');
    const f = new Image(); f.src = img.currentSrc || img.src; f.className = 'fly'; f.style.cssText = `left:${to.left}px;top:${to.top}px;width:${to.width}px;height:${to.height}px`;
    dlg.appendChild(f);
    const sc = from.width / to.width, dx = from.left - to.left, dy = from.top - to.top;
    const k = [{ transform: `translate(${dx}px,${dy}px) scale(${sc})`, offset: 0 },
      { transform: `translate(${dx * .45}px,${dy * .45 - 40}px) rotate(-4deg) scale(${(sc + 1) / 2 * 1.05})`, offset: .38 },
      { transform: 'none', offset: 1 }];
    flying = f.animate(k, { duration: 820, easing: 'cubic-bezier(.23,1,.32,1)' });
    flying.onfinish = flying.oncancel = () => { f.remove(); img.classList.remove('land'); flying = null; };
  }
  function show(slug, src) {
    arts.forEach(a => a.classList.toggle('on', a.dataset.slug === slug)); const a = art(slug); if (!a) return;
    history.replaceState(null, '', '#book-' + slug); dlg.scrollTop = 0;
    fly(src, a); rise(a);
    requestAnimationFrame(() => { const h = $('h3', a); h.tabIndex = -1; h.focus({ preventScroll: true }); });
    document.title = by[slug].title + ' · Noble Father Creations';
  }
  function open(slug, src, from) {
    opener = from || document.activeElement; order = $$('#grid li:not([hidden])').map(l => l.dataset.slug); if (!order.includes(slug)) order = D.books.map(b => b.slug);
    if (!dlg.open) dlg.showModal(); show(slug, src);
  }
  dlg.addEventListener('close', () => { if (flying) flying.cancel(); history.replaceState(null, '', location.pathname + location.search); document.title = D.title; (opener && document.contains(opener) ? opener : $('#books')).focus?.({ preventScroll: true }); });
  dlg.addEventListener('click', e => {
    if (e.target === dlg || e.target.closest('[data-close]')) return dlg.close();
    const n = e.target.closest('[data-next]'); if (n) { const cur = $('.dt.on', dlg).dataset.slug; show(order[(order.indexOf(cur) + 1) % order.length]); }
  });
  $$('.card').forEach(c => c.addEventListener('click', e => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); open(c.dataset.slug, $('img', c), c); }));
  hbs.forEach(b => b.addEventListener('click', () => open(b.dataset.slug, $('.c', b), b)));
  const fromHash = () => { const m = location.hash.match(/^#book-(.+)$/); if (m && by[m[1]] && !dlg.open) open(m[1], null, $('#books')); };
  addEventListener('hashchange', fromHash); fromHash();

  /* ---- Situation chips and search ---- */
  const lis = $$('#grid li'), heads = $$('.shelfhead'), note = $('#note'), q = $('#q'), hits = $('#hits'), empty = $('#empty'), status = $('#status');
  const norm = s => s.toLowerCase().normalize('NFKD').replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
  function apply(set, msg) {
    let n = 0; lis.forEach(li => { const ok = !set || set.has(li.dataset.slug); li.hidden = !ok; if (ok) n++; });
    heads.forEach(h => { const g = $('#grid-' + h.dataset.shelf); h.hidden = !g || ![...g.children].some(c => !c.hidden); });
    $$('.grid').forEach(g => g.hidden = ![...g.children].some(c => !c.hidden));
    empty.hidden = n > 0; status.textContent = msg || (set ? `${n} book${n === 1 ? '' : 's'} shown` : `All ${lis.length} books shown`);
  }
  const chips = $$('.chip');
  function clear() { chips.forEach(c => c.setAttribute('aria-pressed', 'false')); q.value = ''; hits.innerHTML = ''; note.innerHTML = ''; apply(null); }
  chips.forEach(c => c.addEventListener('click', () => {
    const on = c.getAttribute('aria-pressed') === 'true'; chips.forEach(x => x.setAttribute('aria-pressed', 'false')); q.value = ''; hits.innerHTML = '';
    if (on) return clear(); c.setAttribute('aria-pressed', 'true');
    const s = D.situations.find(x => x.id === c.dataset.s); apply(new Set(s.books));
    note.innerHTML = ''; note.append(s.note + ' '); const a = document.createElement('a'); a.href = '/' + s.tool; a.textContent = s.tool === 'playbook' ? 'Look up a pattern in the Pattern Decoder.' : 'Open the Root.'; note.append(a);
  }));
  $('#clear').addEventListener('click', clear);
  let qt; q.addEventListener('input', () => { clearTimeout(qt); qt = setTimeout(() => {
    chips.forEach(x => x.setAttribute('aria-pressed', 'false')); note.textContent = ''; const t = norm(q.value); hits.innerHTML = '';
    if (!t) return apply(null);
    const set = new Set(D.books.filter(b => norm(b.q).includes(t)).map(b => b.slug));
    const tm = D.tactics.filter(x => norm(x[0]).includes(t) || x[2] && norm(x[2]).includes(t)).slice(0, 6);
    tm.forEach(x => { const a = document.createElement('a'); a.href = '/playbook/' + x[1]; a.textContent = x[0] + ' (in the Pattern Decoder)'; hits.append(a); });
    apply(set, `${set.size} book${set.size === 1 ? '' : 's'} and ${tm.length} pattern${tm.length === 1 ? '' : 's'} match`);
    empty.hidden = set.size > 0 || tm.length > 0;
  }, 120); });

  /* ---- Look up a pattern: inline preview ---- */
  const box = $('#lk-box');
  $$('.lk').forEach(b => b.addEventListener('click', () => {
    const on = b.getAttribute('aria-pressed') === 'true'; $$('.lk').forEach(x => x.setAttribute('aria-pressed', 'false'));
    if (on) { box.innerHTML = ''; return; } b.setAttribute('aria-pressed', 'true');
    const t = D.lookups.find(x => x.slug === b.dataset.slug); box.innerHTML = '';
    const h = document.createElement('b'); h.textContent = t.label; const p = document.createElement('p'); p.textContent = t.def; const a = document.createElement('a'); a.href = '/playbook/' + t.slug; a.textContent = 'Open it in the Pattern Decoder';
    box.append(h, p, a);
  }));

  /* ---- Scroll spy and reveal ---- */
  const links = $$('.nav a'), spy = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(a => a.getAttribute('href') === '#' + e.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')); }), { rootMargin: '-45% 0px -50% 0px' });
  $$('main > section[id]').forEach(s => spy.observe(s));
  links.forEach(a => a.removeAttribute('aria-current'));
  if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' }); $$('.rv').forEach(el => io.observe(el)); } else $$('.rv').forEach(el => el.classList.add('in'));
})();
