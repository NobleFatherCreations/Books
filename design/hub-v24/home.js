/* Homepage v24 behaviour. The page reads fully without this script. Nothing is stored (no cookies, no storage). Audio starts only on a tap. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const D = JSON.parse($('#home-data').textContent);
  const root = document.documentElement;
  const mq = matchMedia('(prefers-reduced-motion: reduce)');
  let calm = false;
  const still = () => calm || mq.matches;
  const books = Object.fromEntries(D.books.map(b => [b.slug, b]));
  const live = t => { $('#live').textContent = ''; setTimeout(() => { $('#live').textContent = t; }, 30); };

  /* ---- leave now: the link, and Esc when nothing is open ---- */
  const leave = () => window.location.replace('https://google.com');
  $('[data-leave]').addEventListener('click', e => { e.preventDefault(); leave(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !e.defaultPrevented && !$$('dialog[open]').length) leave(); });

  /* ---- Daylight / Candlelight (this visit only) ---- */
  const themeBtns = () => [$('#theme'), $('[data-theme-d]')];
  const setTheme = night => { root.dataset.theme = night ? 'night' : 'day'; themeBtns().forEach(b => b.setAttribute('aria-pressed', night)); $('meta[name=theme-color]').content = night ? '#14100D' : '#F7F3EB'; };
  themeBtns().forEach(b => b.addEventListener('click', () => {
    const go = () => setTheme(root.dataset.theme !== 'night');
    if (!document.startViewTransition || still()) { go(); return; }
    const r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2, rad = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    const t = document.startViewTransition(go);
    t.ready.then(() => root.animate({ clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${rad}px at ${x}px ${y}px)`] }, { duration: 900, easing: 'cubic-bezier(.16,1,.3,1)', pseudoElement: '::view-transition-new(root)' })).catch(() => {});
  }));
  if (matchMedia('(prefers-color-scheme: dark)').matches) setTheme(true);

  /* ---- Calm: stops movement and sound ---- */
  const setCalm = on => { calm = on; if (on) root.dataset.calm = ''; else delete root.dataset.calm; [$('#calm'), $('[data-calm-d]')].forEach(b => b.setAttribute('aria-pressed', on)); if (on) { audio && audio.pause(); song && song.pause(); sync(); } live(on ? 'Calm mode on. Movement and sound stopped.' : 'Calm mode off.'); };
  [$('#calm'), $('[data-calm-d]')].forEach(b => b.addEventListener('click', () => setCalm(!calm)));

  /* ---- dialogs ---- */
  const lock = (dlg, on) => { document.body.style.overflow = on ? 'hidden' : ''; };
  const open = dlg => { if (!dlg.open) dlg.showModal(); lock(dlg, true); };
  $$('dialog').forEach(dlg => {
    dlg.addEventListener('close', () => lock(dlg, false));
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    $$('[data-close]', dlg).forEach(b => b.addEventListener('click', () => dlg.close()));
  });
  const menu = $('#menu'), mb = $('#menu-btn');
  mb.addEventListener('click', () => { open(menu); mb.setAttribute('aria-expanded', 'true'); });
  menu.addEventListener('close', () => { mb.setAttribute('aria-expanded', 'false'); mb.focus(); });
  $$('a', menu).forEach(a => a.addEventListener('click', () => menu.close()));

  /* ---- meditation: audio is created only when Play is pressed ---- */
  const medp = $('#medp'), play = $('#play'), seek = $('#seek'), left = $('#left');
  let audio = null;
  const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
  const sync = () => {
    const on = audio && !audio.paused;
    play.setAttribute('aria-label', on ? 'Pause the guided meditation' : 'Play the guided meditation');
    play.innerHTML = on ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>' : '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg>';
  };
  const upd = () => { const t = audio ? audio.duration || 577 : 577; const c = audio ? audio.currentTime : 0; seek.max = Math.round(t); seek.value = Math.round(c); left.textContent = `${fmt(Math.max(0, t - c))} left`; };
  $$('[data-med]').forEach(b => b.addEventListener('click', () => { if (menu.open) menu.close(); open(medp); }));
  play.addEventListener('click', () => {
    if (calm) setCalm(false);
    if (!audio) { audio = new Audio('/media/v18/meditation.mp3'); audio.preload = 'auto'; audio.addEventListener('timeupdate', upd); audio.addEventListener('loadedmetadata', upd); audio.addEventListener('ended', sync); audio.addEventListener('pause', sync); audio.addEventListener('play', sync); }
    audio.paused ? audio.play() : audio.pause();
  });
  seek.addEventListener('input', () => { if (!audio) { play.click(); } audio.currentTime = +seek.value; upd(); });
  medp.addEventListener('close', () => { if (audio) audio.pause(); });

  /* ---- Listening Room card: one song, on tap ---- */
  let song = null; const mp = $('#mplay');
  mp.addEventListener('click', () => {
    if (!song) { song = new Audio('/media/now-playing.mp3'); song.preload = 'none'; song.addEventListener('pause', () => mp.setAttribute('aria-pressed', 'false')); song.addEventListener('play', () => mp.setAttribute('aria-pressed', 'true')); }
    if (calm) setCalm(false);
    song.paused ? song.play() : song.pause(); $('#mtitle').textContent = song.paused ? 'Paused.' : 'Playing. Press again to pause.';
  });

  /* ---- scroll-spy ---- */
  const links = $$('.nav a'); const secs = ['books', 'tools', 'workshop', 'music', 'about', 'help'].map(id => $('#' + id));
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) links.forEach(a => a.setAttribute('aria-current', a.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-40% 0px -55% 0px' });
  secs.forEach(s => io.observe(s));
  const hero = $('#welcome'); new IntersectionObserver(([e]) => { if (e.isIntersecting) links.forEach(a => a.setAttribute('aria-current', 'false')); }, { rootMargin: '-40% 0px -55% 0px' }).observe(hero);

  /* ---- section reveals: only elements below the fold animate, only when motion is allowed ---- */
  if ('IntersectionObserver' in window) {
    const rv = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; rv.unobserve(e.target); if (still()) return; e.target.animate([{ opacity: 0, transform: 'translateY(18px)' }, { opacity: 1, transform: 'none' }], { duration: 700, easing: 'cubic-bezier(.22,.8,.24,1)' }); }), { rootMargin: '0px 0px -8% 0px' });
    $$('.sec-head,.twin,.wk,.atelier,.so,.sup,.shelf').forEach(el => { if (el.getBoundingClientRect().top > innerHeight) rv.observe(el); });
    const sg = $('.sigimg'); if (sg) new IntersectionObserver(([e], o) => { if (!e.isIntersecting) return; o.disconnect(); if (!still()) sg.animate([{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 1800, easing: 'cubic-bezier(.5,0,.2,1)' }); }, { threshold: .6 }).observe(sg);
  }

  /* ---- library: situations, search ---- */
  const cards = $$('#grid li'), shelves = $$('#grid .shelf'), note = $('#note'), q = $('#q'), status = $('#status'), empty = $('#empty');
  const sit = Object.fromEntries(D.situations.map(s => [s.id, s]));
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const showAll = () => { cards.forEach(li => { li.hidden = false; li.classList.remove('dim'); $('.card', li).classList.remove('rec'); }); shelves.forEach(s => s.hidden = false); empty.hidden = true; };
  const chips = $$('.chip');
  chips.forEach(ch => ch.addEventListener('click', () => {
    const on = ch.getAttribute('aria-pressed') !== 'true'; chips.forEach(c => c.setAttribute('aria-pressed', 'false')); q.value = ''; showAll(); status.textContent = '';
    if (!on) { note.textContent = ''; return; }
    ch.setAttribute('aria-pressed', 'true'); const s = sit[ch.dataset.s];
    if (s.books.length) { cards.forEach(li => li.classList.toggle('dim', !s.books.includes(li.dataset.slug))); $('.card', cards.find(li => li.dataset.slug === s.books[0])).classList.add('rec'); note.textContent = s.note + ' Start with ' + books[s.books[0]].title + '.'; }
    else note.textContent = 'Everything is here. Look around, or search.';
    status.textContent = note.textContent;
  }));
  const tacticHits = qq => D.tactics.filter(t => norm(t[0] + ' ' + t[2]).includes(qq)).sort((a, b) => (norm(b[0]).startsWith(qq) - norm(a[0]).startsWith(qq)) || a[0].length - b[0].length);
  const search = () => {
    const raw = q.value.trim(); chips.forEach(c => c.setAttribute('aria-pressed', 'false')); note.textContent = '';
    if (!raw) { showAll(); status.textContent = ''; return; }
    const qq = norm(raw); const th = tacticHits(qq);
    let n = 0;
    cards.forEach(li => { const b = books[li.dataset.slug]; const hit = norm(b.q).includes(qq); li.hidden = !hit; li.classList.remove('dim'); if (hit) n++; });
    shelves.forEach(s => s.hidden = !$$('li', s).some(li => !li.hidden));
    empty.hidden = n > 0;
    let msg = `${n} of 14 books match.`;
    if (th.length) { msg += ` The Pattern Decoder has ${th.length} matching ${th.length === 1 ? 'pattern' : 'patterns'}: ${th.slice(0, 3).map(t => t[0]).join(', ')}.`; note.innerHTML = ''; const a = document.createElement('a'); a.href = '/playbook/' + th[0][1]; a.textContent = 'Read about ' + th[0][0] + ' in the Pattern Decoder'; note.append(`${th.length} matching ${th.length === 1 ? 'pattern' : 'patterns'} in the Pattern Decoder. `, a, '.'); }
    status.textContent = msg;
  };
  q.addEventListener('input', search); $('#clear').addEventListener('click', () => { q.value = ''; chips.forEach(c => c.setAttribute('aria-pressed', 'false')); showAll(); note.textContent = ''; status.textContent = 'Showing all 14 books.'; q.focus(); });

  /* ---- book drawer: the cover lifts off the shelf and lands beside its description. replaceState only. ---- */
  const bk = $('#bk'); let cur = null, fly = null;
  const arts = $$('.dt', bk); const order = D.order;
  const rectOf = el => el.getBoundingClientRect();
  const show = (slug, from) => {
    cur = slug; arts.forEach(a => a.hidden = a.dataset.slug !== slug); open(bk); bk.scrollTop = 0;
    history.replaceState(null, '', '#book-' + slug);
    const art = $('.dt:not([hidden])', bk), target = $('.dt-cov', art);
    $('.go a', art).focus({ preventScroll: true });
    if (from && !still()) {
      const s = rectOf(from), t = rectOf(target); const cl = from.cloneNode(true); cl.style.cssText = `position:fixed;left:${s.left}px;top:${s.top}px;width:${s.width}px;height:${s.height}px;margin:0;z-index:99;pointer-events:none;border-radius:2px 5px 5px 2px;overflow:hidden`;
      document.body.append(cl); target.style.visibility = 'hidden'; $$('.dt-tx > *', art).forEach(el => el.animate([{ opacity: 0, transform: 'translateY(12px)' }, { opacity: 1, transform: 'none' }], { duration: 600, delay: 380, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'backwards' }));
      const dx = t.left - s.left, dy = t.top - s.top, sc = t.width / s.width;
      fly = cl.animate([{ transform: 'translate(0,0) scale(1) rotateY(0)', boxShadow: '0 4px 8px rgba(0,0,0,.2)', offset: 0 }, { transform: `translate(${dx * .15}px,${dy * .15 - 28}px) scale(${1 + (sc - 1) * .2 + .05}) rotateY(-14deg)`, boxShadow: '0 40px 50px -14px rgba(0,0,0,.55)', offset: .35 }, { transform: `translate(${dx}px,${dy}px) scale(${sc}) rotateY(0)`, boxShadow: '0 28px 40px -18px rgba(0,0,0,.55)', offset: 1 }], { duration: 950, easing: 'cubic-bezier(.22,.8,.24,1)', fill: 'forwards' });
      fly.onfinish = () => { target.style.visibility = ''; cl.remove(); };
      fly.oncancel = () => { target.style.visibility = ''; cl.remove(); };
    }
  };
  const step = d => { const i = (order.indexOf(cur) + d + order.length) % order.length; if (fly) fly.cancel(); show(order[i]); };
  bk.addEventListener('close', () => { if (fly) fly.cancel(); history.replaceState(null, '', location.pathname + location.search); const c = cur && ($(`#grid [data-slug="${cur}"] a`) || $(`.bk3[data-open="${cur}"]`)); cur = null; if (c) c.focus({ preventScroll: true }); });
  $$('[data-next]', bk).forEach(b => b.addEventListener('click', () => step(1))); $$('[data-prev]', bk).forEach(b => b.addEventListener('click', () => step(-1)));
  $$('#grid .card').forEach(a => a.addEventListener('click', e => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); show(a.dataset.slug, $('.cv', a)); }));
  $$('.bk3').forEach(b => b.addEventListener('click', () => show(b.dataset.open, $('.fr', b))));
  if (location.hash.startsWith('#book-') && books[location.hash.slice(6)]) show(location.hash.slice(6));

  /* ---- tools: decoder toggle, pointer tilt, pattern lookups ---- */
  $$('.seg button').forEach(b => b.addEventListener('click', () => { const seg = b.parentElement; $$('button', seg).forEach(x => x.setAttribute('aria-pressed', x === b)); const body = seg.nextElementSibling; $$('[data-pane]', body).forEach(p => p.hidden = p.dataset.pane !== b.dataset.seg); }));
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) $$('[data-tilt]').forEach(el => {
    el.addEventListener('pointermove', e => { if (still()) return; const r = rectOf(el), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5; el.style.transform = `perspective(1100px) rotateY(${x * 5}deg) rotateX(${-y * 5}deg)`; });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
  const box = $('#lk-box'); const lks = $$('.lk');
  const li = (arr, f) => arr.map(x => `<li>${f(x)}</li>`).join('');
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  lks.forEach(b => b.addEventListener('click', () => {
    const was = b.getAttribute('aria-pressed') === 'true'; lks.forEach(x => x.setAttribute('aria-pressed', 'false')); if (was) { box.innerHTML = ''; return; }
    b.setAttribute('aria-pressed', 'true'); const x = D.lookups.find(l => l.slug === b.dataset.slug);
    box.innerHTML = `<div><h4>What it looks like</h4>${x.says.length ? `<ul>${li(x.says, s => '“' + esc(s) + '”')}</ul>` : ''}<p>${esc(x.def)}</p></div><div><h4>What it isn't</h4>${x.isnt.length ? `<ul>${li(x.isnt, esc)}</ul>` : '<p>Not every hard moment is manipulation. The full entry shows what to rule out.</p>'}</div><div><h4>A safe next step</h4><p>${esc(x.next || 'Step back and write down what happened, in your own words.')}</p></div><p class="lk-foot"><a href="/playbook/${x.slug}">Read the full entry on ${esc(x.label)}</a></p>`;
  }));

  /* ---- v25: hero books follow the pointer; cards light their own edge ---- */
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    const stage = $('.stage');
    if (stage) {
      let pf = 0, px = 0, py = 0;
      const upd = () => { pf = 0; stage.style.setProperty('--ry', (px * 10).toFixed(2) + 'deg'); stage.style.setProperty('--rx', (-py * 6).toFixed(2) + 'deg'); $$('.bk3', stage).forEach(b => { const r = rectOf(b); b.style.setProperty('--mx', ((px * 60 + 50) - 10) + '%'); b.style.setProperty('--my', (py * 40 + 30) + '%'); }); };
      stage.addEventListener('pointermove', e => { if (still()) return; const r = rectOf(stage); px = (e.clientX - r.left) / r.width - .5; py = (e.clientY - r.top) / r.height - .5; if (!pf) pf = requestAnimationFrame(upd); });
      stage.addEventListener('pointerleave', () => { px = 0; py = 0; upd(); });
    }
    $$('.atelier,.tool,.mu-c,.portal').forEach(el => el.addEventListener('pointermove', e => { const r = rectOf(el); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px'); }));
  }

})();
