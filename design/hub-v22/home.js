/* Homepage v22. No libraries. Nothing is stored (no localStorage, no sessionStorage, no cookies). Audio plays only when someone presses a button.
   Motion is opacity and transform only, and all of it stands down for Calm and for prefers-reduced-motion. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement, reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const calm = () => reduce.matches || root.hasAttribute('data-calm');
  const D = JSON.parse($('#home-data').textContent), bookBy = Object.fromEntries(D.books.map(b => [b.slug, b]));
  root.classList.add('js');

  /* ---------- Leave now: a button, and Esc (Esc first closes whatever is open) ---------- */
  let med = null;   // the meditation audio, created on the first press
  const leave = () => { try { if (med) med.pause(); $$('audio').forEach(a => a.pause()); } catch (e) {} try { document.title = ''; root.style.visibility = 'hidden'; } catch (e) {} window.location.replace('https://google.com'); };
  $$('[data-leave]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); leave(); }));
  addEventListener('keydown', e => { if (e.key === 'Escape' && !e.defaultPrevented) leave(); });

  /* ---------- Calm: no movement, no sound ---------- */
  { const btns = [$('#calm-top'), $('#calm-btn')].filter(Boolean);
    const set = on => { root.toggleAttribute('data-calm', on); btns.forEach(b => b.setAttribute('aria-pressed', String(on))); if (on && med) med.pause(); };
    btns.forEach(b => b.addEventListener('click', () => { set(!root.hasAttribute('data-calm')); announce(root.hasAttribute('data-calm') ? 'Calm mode on' : 'Calm mode off'); })); }
  const live = document.createElement('p'); live.className = 'vh'; live.setAttribute('role', 'status'); document.body.appendChild(live);
  const announce = t => { live.textContent = ''; setTimeout(() => { live.textContent = t; }, 40); };

  /* ---------- Menu: the Catalogue drawer from the header ---------- */
  { const mt = $('#menu-top'), seal = $('.nf-seal'), chrome = $('#nf-chrome');
    if (mt && seal && chrome) { mt.addEventListener('click', () => seal.click());
      new MutationObserver(() => { const open = chrome.classList.contains('nf-open'); mt.setAttribute('aria-expanded', String(open)); if (!open) mt.focus({ preventScroll: true }); }).observe(chrome, { attributes: true, attributeFilter: ['class'] }); } }

  /* ---------- Guided meditation ---------- */
  { const box = $('#med'), go = $('#med-go'), top = $('#med-top'); if (go && top) {
    const label = $('.med-l', go), bar = $('.med-bar i', box), w = $('.ico-w', top);
    const paint = () => { const on = !!med && !med.paused, mid = !!med && med.currentTime > 1 && !med.ended;
      [go, top].forEach(b => b.setAttribute('aria-pressed', String(on))); box.classList.toggle('is-on', on); top.classList.toggle('is-on', on);
      label.textContent = on ? 'Pause' : (mid ? 'Resume' : 'Click here'); if (w) w.textContent = on ? 'Pause' : 'Meditate';
      top.setAttribute('aria-label', on ? 'Pause the guided meditation' : (mid ? 'Resume the guided meditation' : 'Play the guided meditation, about ten minutes')); };
    const toggle = () => {
      if (!med) { med = new Audio('/media/v18/meditation.mp3'); med.preload = 'auto';
        med.addEventListener('play', paint); med.addEventListener('pause', paint);
        med.addEventListener('ended', () => { med.currentTime = 0; bar.style.transform = 'scaleX(0)'; paint(); });
        med.addEventListener('timeupdate', () => { if (med.duration) bar.style.transform = 'scaleX(' + (med.currentTime / med.duration).toFixed(4) + ')'; });
        med.addEventListener('error', () => { label.textContent = 'Could not load'; setTimeout(() => { med = null; paint(); }, 2500); }); }
      if (med.paused) med.play().catch(paint); else med.pause(); paint(); };
    go.addEventListener('click', toggle); top.addEventListener('click', toggle); } }

  /* ---------- Pendants: press to see each one glow in the dark ---------- */
  $$('.pend').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true'))));

  /* ---------- Scroll: progress line, current section, section reveals (one pass each, nothing is hidden until JS is running) ---------- */
  { const bar = $('.progress i'); let f = 0;
    const draw = () => { f = 0; const m = root.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (m > 0 ? Math.min(1, scrollY / m) : 0).toFixed(4) + ')'; };
    addEventListener('scroll', () => { if (!f) f = requestAnimationFrame(draw); }, { passive: true }); draw(); }
  { const links = $$('.nav a'), secs = $$('main [data-nav]');
    const io = new IntersectionObserver(es => { es.forEach(e => { if (!e.isIntersecting) return; const k = e.target.dataset.nav; links.forEach(a => { const on = a.dataset.nav === k; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); }); }); }, { rootMargin: '-45% 0px -50% 0px' });
    secs.forEach(s => io.observe(s)); }
  { const els = $$('.sec-head, .tool, .pends li, .wk-grid > *, .band, .so-wrap, .support .wrap, .help .wrap');
    els.forEach(e => e.classList.add('rv'));
    if (!('IntersectionObserver' in window)) els.forEach(e => e.classList.add('in'));
    else { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' }); els.forEach(e => io.observe(e)); } }

  /* ---------- The library: one sideways reel with every book, shelf filter, search, a situation chooser, and the book panel ---------- */
  { const strip = $('#cat-strip'), pill = $('.seg-pill', strip), q = $('#lib-q'), st = $('#lib-status'), track = $('#reel-track'), lis = $$('li', track), detail = $('#detail'), arts = $$('.dt', detail),
      bar = $('.reel-prog i'), prev = $('.reel-nav.prev'), next = $('.reel-nav.next'), hint = $('#reel-count'), empty = $('#lib-empty'), note = $('#triage-note'), total = lis.length;
    let cat = 'all', cur = '', raf = 0, centers = [], dragged = false, only = null;
    const smooth = () => calm() ? 'auto' : 'smooth';
    const shown = () => lis.filter(li => !li.hidden);
    const place = () => { const b = $('.cat[aria-pressed=true]', strip); if (b) { strip.classList.add('ready'); pill.style.setProperty('--x', b.offsetLeft + 'px'); pill.style.setProperty('--w', b.offsetWidth + 'px'); } };
    const measure = () => { centers = lis.map(li => li.hidden ? 1e9 : li.offsetLeft + li.offsetWidth / 2); };
    // coverflow: the book in the middle faces you, the ones either side turn away a little (transforms only, once per frame)
    const tilt = () => { raf = 0; const w = track.clientWidth, sl = track.scrollLeft, max = track.scrollWidth - w, flat = calm();
      lis.forEach((li, i) => { if (li.hidden) return; const k = Math.max(-1, Math.min(1, (centers[i] - sl - w / 2) / (w * .5)));
        li.style.setProperty('--ry', flat ? '0deg' : (k * -14).toFixed(1) + 'deg'); li.style.setProperty('--sc', flat ? '1' : (1 - Math.abs(k) * .08).toFixed(3)); });
      const vis = max > 0 ? w / track.scrollWidth : 1; bar.style.width = (vis * 100).toFixed(1) + '%'; bar.style.transform = 'translateX(' + (max > 0 ? sl / max * (1 / vis - 1) * 100 : 0).toFixed(1) + '%)';
      prev.disabled = sl < 4; next.disabled = max <= 0 || sl > max - 4; };
    const queue = () => { if (!raf) raf = requestAnimationFrame(tilt); };
    track.addEventListener('scroll', queue, { passive: true });
    const refresh = () => { measure(); place(); tilt(); }; addEventListener('resize', refresh); if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
    const page = dir => track.scrollBy({ left: dir * Math.max(240, track.clientWidth * .8), behavior: smooth() });
    const nudge = dir => { if (calm() || !track.animate) return; track.animate([{ translate: '0 0' }, { translate: (dir * -10) + 'px 0', offset: .4 }, { translate: '0 0' }], { duration: 320, easing: 'cubic-bezier(.23,1,.32,1)' }); };
    prev.addEventListener('click', () => page(-1)); next.addEventListener('click', () => page(1));
    // dragging with a mouse (touch and trackpads already scroll sideways natively)
    track.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button) return; const x0 = e.clientX, l0 = track.scrollLeft; dragged = false;
      const mv = m => { const dx = m.clientX - x0; if (!dragged && Math.abs(dx) > 5) { dragged = true; track.classList.add('is-drag'); } if (dragged) track.scrollLeft = l0 - dx; };
      const up = () => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); track.classList.remove('is-drag'); setTimeout(() => { dragged = false; }, 0); };
      addEventListener('pointermove', mv); addEventListener('pointerup', up); addEventListener('pointercancel', up); });
    track.addEventListener('dragstart', e => e.preventDefault());
    track.addEventListener('keydown', e => { const keys = { ArrowRight: 1, ArrowLeft: -1, Home: -9, End: 9 }; if (!(e.key in keys)) return;
      if (e.key === 'ArrowLeft' && track.scrollLeft < 4) nudge(-1); else if (e.key === 'ArrowRight' && track.scrollLeft > track.scrollWidth - track.clientWidth - 4) nudge(1);
      const links = shown().map(li => $('a', li)), i = links.indexOf(document.activeElement); if (i < 0) return; e.preventDefault();
      const n = Math.abs(keys[e.key]) === 9 ? (keys[e.key] > 0 ? links.length - 1 : 0) : Math.max(0, Math.min(links.length - 1, i + keys[e.key])); links[n].focus({ preventScroll: true }); links[n].closest('li').scrollIntoView({ inline: 'center', block: 'nearest', behavior: smooth() }); });

    // the book panel: cover beside the full description. History is never added to (replaceState only), so Back never reveals which book was read.
    const setSel = slug => { cur = slug; lis.forEach(li => { const on = li.dataset.slug === slug; li.classList.toggle('is-sel', on); $('a', li).setAttribute('aria-expanded', String(on)); }); };
    const rise = art => { let i = 0; $$('.dt-eyebrow,h3,.dt-hook,.dt-about p,.dt-k,.dt-gets li,.dt-for,.dt-act', art).forEach(el => el.style.setProperty('--d', i++)); art.classList.add('is-in'); };
    const prime = li => { const b = bookBy[li.dataset.slug]; if (b && !li._p) { li._p = 1; new Image().src = b.imgLg; } };
    track.addEventListener('pointerover', e => { const li = e.target.closest('li'); if (li) prime(li); }); track.addEventListener('focusin', e => { const li = e.target.closest('li'); if (li) prime(li); });
    const out = (art, cb) => { if (calm() || !art || art.hidden || !art.animate) return cb(); art.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(10px) scale(.985)' }], { duration: 160, easing: 'cubic-bezier(.4,0,1,1)' }).finished.then(cb, cb); };
    const url = h => { try { history.replaceState(null, '', h ? '#' + h : location.pathname + location.search); } catch (e) {} };
    // pulling a book off the shelf: its cover lifts out of the reel, turns a little in the air and lands where the panel's cover sits
    const open = (slug, go, from) => { const art = $('#dt-' + slug, detail), li = lis.find(x => x.dataset.slug === slug); if (!art || !li) return;
      if (li.hidden) { setCat('all'); q.value = ''; only = null; apply(); }
      const flat = calm(), srcImg = $('.cov img', li), r0 = srcImg.getBoundingClientRect(), dst = $('.dt-cov img', art), fly = !!(go && from && !flat && r0.width && !art.dataset.flying);
      arts.forEach(x => { x.hidden = x !== art; x.classList.remove('is-in', 'is-flying'); });
      art.style.setProperty('--hue', getComputedStyle($('a', li)).getPropertyValue('--hue') || '#c9a24a'); dst.loading = 'eager';
      detail.inert = false; detail.removeAttribute('aria-hidden'); setSel(slug); url('book-' + slug);
      if (fly) detail.style.transition = 'none'; detail.classList.add('is-open');
      const head = $('.top') ? $('.top').offsetHeight : 68, target = Math.max(0, detail.getBoundingClientRect().top + scrollY - head - 12);
      track.scrollTo({ left: li.offsetLeft + li.offsetWidth / 2 - track.clientWidth / 2, behavior: smooth() });
      if (go) scrollTo({ top: target, behavior: smooth() });
      const focusTitle = () => { const h = $('h3', art); h.tabIndex = -1; h.focus({ preventScroll: true }); };
      if (!fly) { rise(art); if (go) setTimeout(focusTitle, 400); return; }
      const rr = dst.getBoundingClientRect(), r1 = { left: rr.left, top: rr.top + scrollY - target, width: rr.width, height: rr.height };
      const cl = srcImg.cloneNode(); cl.removeAttribute('loading'); cl.removeAttribute('id'); cl.className = 'dt-flyer'; cl.alt = '';
      Object.assign(cl.style, { left: r1.left + 'px', top: r1.top + 'px', width: r1.width + 'px', height: r1.height + 'px' }); document.body.appendChild(cl); art.classList.add('is-flying'); art.dataset.flying = '1';
      const dx = (r0.left + r0.width / 2) - (r1.left + r1.width / 2), dy = (r0.top + r0.height / 2) - (r1.top + r1.height / 2), sx = r0.width / r1.width, sy = r0.height / r1.height, L = (a, b, t) => a + (b - a) * t;
      const anim = cl.animate([
        { transform: `translate(${dx}px,${dy}px) scale(${sx},${sy})`, offset: 0, easing: 'cubic-bezier(.3,0,.2,1)' },
        { transform: `translate(${dx * .55}px,${dy * .55 - 36}px) rotate(-4deg) scale(${L(sx, 1, .45) * 1.07},${L(sy, 1, .45) * 1.07})`, offset: .38, easing: 'cubic-bezier(.2,.7,.2,1)' },
        { transform: 'translate(0,0) rotate(0deg) scale(1,1)', offset: 1 }], { duration: 820, fill: 'forwards' });
      const rt = setTimeout(() => rise(art), 430);
      const done = () => { clearTimeout(rt); cl.remove(); delete art.dataset.flying; art.classList.remove('is-flying'); if (!art.classList.contains('is-in')) rise(art); detail.style.transition = ''; focusTitle(); };
      anim.finished.then(done, done); };
    const shut0 = back => { detail.classList.remove('is-open'); detail.inert = true; detail.setAttribute('aria-hidden', 'true'); const was = cur; setSel(''); url(''); arts.forEach(a => { a.hidden = true; });
      if (back) { const li = lis.find(x => x.dataset.slug === was); scrollTo({ top: track.getBoundingClientRect().top + scrollY - ($('.top') ? $('.top').offsetHeight : 68) - 24, behavior: smooth() }); if (li) $('a', li).focus({ preventScroll: true }); } };
    const shut = back => out(arts.find(a => !a.hidden), () => shut0(back));
    track.addEventListener('click', e => { const a = e.target.closest('a.bk'); if (!a) return; if (dragged) { e.preventDefault(); return; } if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault(); open(a.closest('li').dataset.slug, true, true); });
    detail.addEventListener('click', e => { if (e.target.closest('.dt-x')) shut(true); else if (e.target.closest('.dt-next')) { const v = shown(), i = v.findIndex(li => li.dataset.slug === cur); if (v.length) out(arts.find(a => !a.hidden), () => open(v[(i + 1) % v.length].dataset.slug, false)); } });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && cur && detail.contains(document.activeElement)) { e.preventDefault(); shut(true); } });
    if (matchMedia('(hover:hover) and (pointer:fine)').matches) { let f = 0, tgt = null, px = 0, py = 0;
      const set = () => { f = 0; if (!tgt) return; const r = tgt.getBoundingClientRect(); tgt.style.setProperty('--ry', (((px - r.left) / r.width - .5) * 14).toFixed(2) + 'deg'); tgt.style.setProperty('--rx', ((.5 - (py - r.top) / r.height) * 10).toFixed(2) + 'deg'); tgt.style.setProperty('--gx', ((px - r.left) / r.width * 100).toFixed(0) + '%'); tgt.style.setProperty('--gy', ((py - r.top) / r.height * 100).toFixed(0) + '%'); };
      detail.addEventListener('pointermove', e => { if (calm()) return; const c = e.target.closest('.dt-cov'); if (tgt && tgt !== c) { ['--rx', '--ry'].forEach(k => tgt.style.removeProperty(k)); } tgt = c; px = e.clientX; py = e.clientY; if (c && !f) f = requestAnimationFrame(set); });
      detail.addEventListener('pointerleave', () => { if (tgt) { ['--rx', '--ry'].forEach(k => tgt.style.removeProperty(k)); tgt = null; } }); }

    // filter, search, situation: every book stays in the page; these only hide and show
    const setCat = c => { cat = c; $$('.cat', strip).forEach(x => x.setAttribute('aria-pressed', String(x.dataset.cat === c))); place(); };
    function apply() { const t = q.value.trim().toLowerCase(); let n = 0;
      const flat = calm(), was = new Map(); if (!flat) shown().forEach(li => was.set(li, li.getBoundingClientRect().left));
      lis.forEach(li => { const show = (cat === 'all' || li.dataset.shelf === cat) && (!only || only.includes(li.dataset.slug)) && (!t || li.dataset.q.includes(t)); li.hidden = !show; if (show) n++; });
      measure(); track.scrollTo({ left: 0, behavior: 'auto' }); tilt();
      // the covers that stay glide to their new places; new ones rise in (the individual `translate` property leaves the coverflow tilt alone)
      if (!flat && was.size) { let k = 0; shown().slice(0, 9).forEach(li => { const o = was.get(li), x = li.getBoundingClientRect().left; if (!li.animate) return;
          if (o != null) { if (Math.abs(o - x) > 2) li.animate([{ translate: (o - x) + 'px 0' }, { translate: '0 0' }], { duration: 360, easing: 'cubic-bezier(.32,.72,0,1)' }); }
          else li.animate([{ translate: '0 14px', opacity: 0 }, { translate: '0 0', opacity: 1 }], { duration: 320, delay: 30 * k++, easing: 'cubic-bezier(.23,1,.32,1)', fill: 'backwards' }); }); }
      if (cur && lis.find(li => li.dataset.slug === cur).hidden) shut0(false);
      empty.hidden = n > 0;
      const why = cat !== 'all' && !t ? 'No book on this shelf.' : 'No book matches that.';
      hint.textContent = n ? (n === total ? total + ' books. ' : n + (n === 1 ? ' book shown. ' : ' books shown. ')) + 'Swipe, drag or use the arrows. Choose one to read about it.' : why;
      empty.firstChild.textContent = why + ' '; st.textContent = n ? n + (n === 1 ? ' book shown' : ' books shown') : why; }
    strip.addEventListener('click', e => { const b = e.target.closest('.cat'); if (!b) return; only = null; clearChips(); setCat(b.dataset.cat); apply(); });
    q.addEventListener('input', apply);
    $('#lib-clear').addEventListener('click', () => { q.value = ''; only = null; clearChips(); setCat('all'); apply(); q.focus(); });
    const chips = $$('.chip'); const clearChips = () => { chips.forEach(c => c.setAttribute('aria-pressed', 'false')); note.textContent = ''; };
    chips.forEach(c => c.addEventListener('click', () => { const on = c.getAttribute('aria-pressed') !== 'true'; clearChips(); setCat('all'); q.value = '';
      if (!on) { only = null; apply(); return; }
      const s = D.situations.find(x => x.id === c.dataset.s); c.setAttribute('aria-pressed', 'true'); only = s.books;
      const tool = s.tool && D.tools.find(t => t.slug === s.tool);
      note.innerHTML = ''; note.append(s.note + ' '); if (tool) { const a = document.createElement('a'); a.href = '/' + tool.slug; a.textContent = 'Also try ' + tool.title + '.'; note.append(a); }
      apply(); }));
    // footer shelf links pick that shelf
    $$('a[data-shelf]').forEach(a => a.addEventListener('click', () => { only = null; clearChips(); q.value = ''; setCat(a.dataset.shelf); apply(); }));
    // #book-<slug> opens that book; #shelf-<id> picks a shelf
    const reveal = () => { const h = location.hash; if (!h || h.length < 2) return; let id; try { id = decodeURIComponent(h.slice(1)); } catch (x) { return; }
      if (id.startsWith('book-')) open(id.slice(5), true); else if (id.startsWith('shelf-')) { q.value = ''; setCat(id.slice(6)); apply(); }
      else { const el = document.getElementById(id), d = el && el.closest('details'); if (d) d.open = true; } };
    addEventListener('hashchange', reveal); measure(); place(); tilt(); reveal(); }

  // opening the About story: a #about link reveals its closed details
  { const m = $('#about-more'); if (m && location.hash === '#about') m.open = true; }
})();
