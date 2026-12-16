/* Homepage v18 behaviour. Content works without this script; it only adds the interactions.
   Motion layers on the hero book (never two tweens on one property):
   .book-in  = entrance + short float (y, opacity)   .book-tilt = mouse tilt (rotationY)
   .book3d   = scroll tilt                            #hero-face = scroll cover swing   .leaf = answer turn */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const D = JSON.parse($('#home-data').textContent);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const hasG = typeof window.gsap !== 'undefined';
  const smooth = () => (calm() ? 'auto' : 'smooth');
  const bookBy = Object.fromEntries(D.books.map(b => [b.slug, b]));
  const toolBy = Object.fromEntries(D.tools.map(t => [t.slug, t]));

  /* ---------- v19 foundations: Still switch, sound (off until tapped), haptics, device tier ----------
     Still stops every self-running effect and every sound for this visit. Nothing is saved (no storage, no cookies). */
  const root = document.documentElement;
  let still = false, rebuild = () => {};
  /* performance governor: watches real frame times while the page scrolls. On a machine that cannot hold the frame rate it drops only the decorative canvases (skin, lamp, dust); every other effect stays. */
  { let last = 0, moved = 0, n = 0, bad = 0;
    addEventListener('scroll', () => { moved = performance.now(); }, { passive: true });
    const tick = now => { if (last && now - moved < 150 && !document.hidden) { n++; if (now - last > 26) bad++; if (n >= 40) { if (bad / n > .3) { root.dataset.perf = 'lite'; return; } n = bad = 0; } } last = now; requestAnimationFrame(tick); };
    requestAnimationFrame(tick); }

  const calm = () => reduce.matches || still;
  root.dataset.tier = (() => { try { const ok = !!document.createElement('canvas').getContext('webgl2'); return ok && (navigator.deviceMemory || 8) >= 4 && (navigator.hardwareConcurrency || 8) >= 4 ? 'high' : 'low'; } catch (e) { return 'low'; } })();

  // sound: synthesised in the page (no files), created only by a tap on the Sound switch (browser rule + homepage rule 5)
  const snd = (() => {
    let ac = null, out = null, on = false;
    const ensure = () => {
      if (!ac) { const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null; ac = new AC(); out = ac.createGain(); out.gain.value = .55; out.connect(ac.destination); }
      if (ac.state === 'suspended') ac.resume(); return ac;
    };
    const tone = (f, dur, type = 'sine', vol = .15, to) => {
      const t = ac.currentTime, o = ac.createOscillator(), g = ac.createGain();
      o.type = type; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + dur);
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
      o.connect(g).connect(out); o.start(t); o.stop(t + dur + .02);
    };
    const noise = (dur, f, q, vol, sweep) => {
      const t = ac.currentTime, len = Math.ceil(ac.sampleRate * dur), b = ac.createBuffer(1, len, ac.sampleRate), d = b.getChannelData(0);
      for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
      const src = ac.createBufferSource(), bp = ac.createBiquadFilter(), g = ac.createGain();
      src.buffer = b; bp.type = 'bandpass'; bp.frequency.setValueAtTime(f, t); if (sweep) bp.frequency.exponentialRampToValueAtTime(sweep, t + dur); bp.Q.value = q;
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + dur * .2); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
      src.connect(bp).connect(g).connect(out); src.start(t);
    };
    const kit = {
      tick: () => tone(2200, .035, 'triangle', .05),
      press: () => { tone(140, .14, 'sine', .3, 55); noise(.05, 900, 1.2, .08); },
      page: () => noise(.22, 3200, .8, .09, 1400),
      door: () => { noise(.7, 260, .6, .12, 520); tone(70, .6, 'sine', .08, 90); },
      full: () => tone(1320, .09, 'sine', .07),
      chime: () => { tone(660, 1.6, 'sine', .07); tone(990, 1.9, 'sine', .035); tone(1485, 2.2, 'sine', .015); }
    };
    return {
      get on() { return on; },
      set(v) { on = v && !still; if (on) ensure(); else if (ac) ac.suspend(); },
      play(name) { if (!on || still || !ac) return; try { kit[name](); } catch (e) {} },
      // a held tone that rises with the charge; returns a handle the Portals drive
      hum() {
        if (!on || still || !ac) return { set() {}, stop() {} };
        const t = ac.currentTime, o = ac.createOscillator(), o2 = ac.createOscillator(), g = ac.createGain();
        o.type = 'sine'; o2.type = 'triangle'; o.frequency.value = 110; o2.frequency.value = 220.7;
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.06, t + .08);
        o.connect(g); o2.connect(g); g.connect(out); o.start(); o2.start();
        return {
          set(p) { const n = ac.currentTime; o.frequency.setTargetAtTime(110 + p * 330, n, .05); o2.frequency.setTargetAtTime(220.7 + p * 660, n, .05); g.gain.setTargetAtTime(.04 + p * .05, n, .05); },
          stop() { const n = ac.currentTime; g.gain.setTargetAtTime(0, n, .06); o.stop(n + .4); o2.stop(n + .4); }
        };
      },
      kill() { on = false; try { if (ac) ac.close(); } catch (e) {} ac = null; }
    };
  })();

  // haptics: Android/Chrome vibrate; iPhone has no vibration API, so a hidden native switch gives one system tick on a real tap
  const isIOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  let tickLabel = null;
  const buzz = (p = 8) => {
    if (still) return;
    if ('vibrate' in navigator) { try { navigator.vibrate(p); } catch (e) {} return; }
    if (!isIOS) return;
    if (!tickLabel) {
      tickLabel = document.createElement('label'); tickLabel.setAttribute('aria-hidden', 'true');
      tickLabel.style.cssText = 'position:fixed;left:-9999px;top:0;width:1px;height:1px;overflow:hidden;opacity:0;pointer-events:none';
      const i = document.createElement('input'); i.type = 'checkbox'; i.setAttribute('switch', ''); i.tabIndex = -1; tickLabel.appendChild(i); document.body.appendChild(tickLabel);
    }
    const had = document.activeElement; tickLabel.click(); if (had && had.focus) had.focus({ preventScroll: true });
  };

  { const h = new Date().getHours(); if (h >= 21 || h < 6) root.classList.add('after-dark'); }
  // chips: a hidden copy of the label rolls in on hover (aria-hidden, so the name is read once)
  $$('.chip').forEach(c => { const t = c.textContent; c.innerHTML = `<span class="rl"><span>${t}</span><span aria-hidden="true">${t}</span></span>`; });
  const stillBtns = $$('#still-btn, #sheet-still'), soundBtns = $$('#sound-btn, #sheet-sound');
  const showSound = () => soundBtns.forEach(b => b.setAttribute('aria-pressed', String(snd.on)));
  soundBtns.forEach(b => b.addEventListener('click', () => { if (still && !snd.on) setStill(false); snd.set(!snd.on); showSound(); snd.play('tick'); buzz(6); }));
  const setStill = v => {
    still = v; stillBtns.forEach(b => b.setAttribute('aria-pressed', String(b.id === 'still-btn' ? !v : v))); root.classList.toggle('is-still', v);
    if (v) { snd.set(false); showSound(); if (window.__nfAudio) window.__nfAudio.pause(); }
    rebuild();
  };
  stillBtns.forEach(b => b.addEventListener('click', () => { buzz(6); setStill(!still); }));
  // any tap on a real control gets a quiet tick (sound only when Sound is on)
  document.addEventListener('click', e => { if (e.target.closest('.chip, .btn, .pick, .bk a, .tool, .nav a, .menu-btn, .redo, .card a')) snd.play('tick'); });

  /* ---------- Introduction film: full screen, silent, slowly zooms out, then dissolves into the homepage. Skippable; never on reload, back, a #link, Save-Data or reduced motion. ---------- */
  { const el = $('#intro'); if (el && root.classList.contains('has-intro')) {
      const v = $('#intro-video', el), skip = $('.intro-skip', el), others = [...document.body.children].filter(c => c !== el && c.tagName !== 'SCRIPT'); let done = false, started = false;
      if (window.gsap) gsap.globalTimeline.pause();   // the page's own entrance waits until the film has gone
      others.forEach(c => { c.inert = true; }); skip.focus({ preventScroll: true });
      const finish = () => { if (done) return; done = true; if (window.gsap) gsap.globalTimeline.resume(); others.forEach(c => { c.inert = false; }); el.classList.add('is-out');
        const end = () => { el.remove(); root.classList.remove('has-intro'); const m = $('#main'); if (m) { m.tabIndex = -1; m.focus({ preventScroll: true }); } }; el.addEventListener('transitionend', e => { if (e.target === el) end(); }); setTimeout(end, 1800); };
      v.addEventListener('playing', () => { if (started) return; started = true; el.classList.add('is-on'); const dur = (v.duration || 9.5) * 1000;
        if (v.animate) v.animate([{ transform: 'scale(1.34)' }, { transform: 'scale(1)' }], { duration: dur, easing: 'cubic-bezier(.3,.12,.25,1)', fill: 'forwards' }); });
      v.addEventListener('timeupdate', () => { if (v.duration && v.currentTime > v.duration - 1.25) finish(); });
      v.addEventListener('ended', finish); v.addEventListener('error', finish);
      const p = v.play(); if (p && p.catch) p.catch(finish);
      setTimeout(() => { if (!started) finish(); }, 4000); setTimeout(finish, 14000);   // never stuck: no playback in 4s, or any hang, and the page just opens
      skip.addEventListener('click', finish); el.addEventListener('click', finish);
    } }

  /* ---------- Leave: one tap (or Esc twice) to a neutral page, replacing this one in history ---------- */
  const leave = () => { try { snd.kill(); document.querySelectorAll('audio').forEach(a => a.pause()); if (window.__nfAudio) window.__nfAudio.pause(); if (window.gsap) gsap.globalTimeline.pause(); } catch (e) {} try { document.title = ''; document.documentElement.style.visibility = 'hidden'; } catch (e) {} location.replace('https://www.google.com/search?q=weather'); };
  $$('[data-leave]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); leave(); }));
  addEventListener('keydown', e => { if (e.key === 'Escape' && !e.defaultPrevented) leave(); });

  /* ---------- Start here: answer -> books + tool; the hero book turns to the first one, then the answer comes into view ---------- */
  const result = $('#result'), heroImg = $('#hero-cover'), leaf = $('#hero-leaf'), book = $('.book3d'), status = $('#result-status');
  let turnT;
  const pickHTML = (k, item, href) => `<a class="pick" href="${href}"><img src="${item.img}" alt="" width="96" height="143" loading="lazy" decoding="async"><span><span class="k">${k}</span><b>${item.title}</b><small>${item.line}</small></span></a>`;
  // bring only the top of the card into view, never a long jump
  const reveal = () => { const first = $('#result-grid .pick'); if (!first) return; const over = first.getBoundingClientRect().bottom + 24 - innerHeight; if (over > 0) scrollBy({ top: Math.min(over, Math.round(innerHeight * .46)), behavior: smooth() }); };
  const swapCover = (src, alt, ar, done) => {
    if (heroImg.getAttribute('src') === src) { done(); return; }
    if (!hasG || calm()) { book.style.setProperty('--ar', ar); heroImg.src = src; heroImg.alt = alt; done(); return; }
    if (turnT) turnT.progress(1).kill();
    const pages = $$('.riffle i', book);
    turnT = gsap.timeline({ onComplete: () => { book.classList.remove('is-turning'); gsap.set(pages, { rotateY: 0 }); done(); } })
      .add(() => { book.classList.add('is-turning'); snd.play('page'); buzz(6); })
      .to(leaf, { rotateY: -100, duration: .3, ease: 'power2.in' })
      .fromTo(pages, { rotateY: 0, z: .5 }, { rotateY: -178, duration: .34, stagger: .055, ease: 'power1.inOut' }, '-=.05')
      .add(() => { book.style.setProperty('--ar', ar); heroImg.src = src; heroImg.alt = alt; snd.play('page'); }, '-=.12')
      .to(leaf, { rotateY: 0, duration: .5, ease: 'back.out(1.3)' }, '-=.08');
  };
  // the answer heading decodes from press type into the words (about 0.5 s)
  const GLYPHS = 'abcdefghijklmnopqrstuvwxyz§¶†‡';
  let scrT;
  const scramble = (el, text) => {
    clearInterval(scrT); let f = 0; const n = 14;
    scrT = setInterval(() => {
      f++; const k = Math.floor(text.length * f / n);
      el.innerHTML = text.slice(0, k) + '<span class="sc" aria-hidden="true">' + [...text.slice(k)].map(ch => ch === ' ' ? ' ' : GLYPHS[Math.floor(Math.random() * GLYPHS.length)]).join('') + '</span>';
      if (f >= n) { clearInterval(scrT); el.textContent = text; }
    }, 36);
  };
  const setOpen = open => { result.toggleAttribute('data-open', open); result.inert = !open; };
  setOpen(false);
  $$('.chip').forEach(chip => chip.addEventListener('click', () => {
    const s = D.situations.find(x => x.id === chip.dataset.s);
    $$('.chip').forEach(c => c.setAttribute('aria-pressed', String(c === chip))); buzz(8);
    if (!s.books.length) {
      // collapse instantly so the scroll lands on the library, not mid-way
      result.style.transition = 'none'; setOpen(false); void result.offsetHeight;
      $('#library').scrollIntoView({ behavior: smooth() });
      requestAnimationFrame(() => { result.style.transition = ''; });
      status.textContent = ''; return;
    }
    const [a, b] = s.books.map(x => bookBy[x]); const t = toolBy[s.tool];
    $('#result-title').textContent = `For “${s.label.toLowerCase()}”`;
    $('#result-note').textContent = s.note;
    $('#result-grid').innerHTML = pickHTML('Start here', a, '/' + a.slug) + pickHTML('Or', b, '/' + b.slug) + pickHTML('Then try', t, '/' + t.slug);
    status.textContent = `Three suggestions for ${s.label.toLowerCase()}: ${a.title}, ${b.title}, and ${t.title}.`;
    setOpen(true);
    if (hasG && !calm()) {
      const br = book.getBoundingClientRect(), bx = br.left + br.width / 2, by = br.top + br.height / 2;
      $$('#result-grid .pick').forEach((pk, i) => {
        const r = pk.getBoundingClientRect();
        gsap.from(pk, { x: bx - (r.left + r.width / 2), y: by - (r.top + r.height / 2), rotation: -10 + i * 7, scale: .35, opacity: 0, duration: .75, delay: .18 + i * .09, ease: 'expo.out', clearProps: 'all' });
      });
      scramble($('#result-title'), `For “${s.label.toLowerCase()}”`);
    }
    swapCover(a.imgLg, a.title + ', cover', a.w + '/' + a.h, () => setTimeout(reveal, calm() ? 0 : 120));
  }));
  $$('.chip').forEach(c => c.addEventListener('pointerdown', e => {
    if (calm() || !hasG) return;
    const r = c.getBoundingClientRect(), ring = document.createElement('span');
    ring.className = 'seal'; ring.style.left = (e.clientX - r.left) + 'px'; ring.style.top = (e.clientY - r.top) + 'px'; c.appendChild(ring);
    gsap.fromTo(ring, { scale: .2, opacity: 1 }, { scale: Math.max(r.width, r.height) / 6, opacity: 0, duration: .6, ease: 'power2.out', onComplete: () => ring.remove() });
  }));
  $('#redo').addEventListener('click', () => { const c = $('.chip[aria-pressed="true"]') || $('.chip'); $('#ask').scrollIntoView({ behavior: smooth(), block: 'center' }); c.focus({ preventScroll: true }); });

  /* The bigger picture: its three books show openly, like the other shelves (owner, 13 Dec 2026; the hold-to-open door is gone). */
  $$('.shelf .books').forEach(ul => ul.addEventListener('scrollend', () => { if (ul.scrollWidth > ul.clientWidth + 4) { buzz(4); snd.play('tick'); } }));


  // the opening cover montage sits exactly over the door tiles, wherever the text above them ends
  { const deck = $('.deck'), grid = $('.door-grid'); if (deck && grid) { const fit = () => { const p = deck.offsetParent || deck.parentElement; deck.style.top = Math.round(grid.getBoundingClientRect().top - p.getBoundingClientRect().top) + 'px'; }; fit(); addEventListener('resize', fit); if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit); } }

  /* ---------- Guided meditation: one tap starts it; it keeps playing while the visitor scrolls. Audio loads only on tap, nothing is stored. ---------- */
  (() => {
    const box = $('#med'), go = $('#med-go'), top = $('#med-top'); if (!go || !top) return;
    const label = $('.med-l', go), bar = $('.med-bar i', box); let a = null;
    const paint = () => {
      const on = !!a && !a.paused, started = !!a;
      [go, top].forEach(b => b.setAttribute('aria-pressed', on)); box.classList.toggle('is-on', on); top.classList.toggle('is-on', on);
      label.textContent = on ? 'Pause' : (started && a.currentTime > 1 && !a.ended ? 'Resume' : 'Click here');
      top.setAttribute('aria-label', on ? 'Pause the guided meditation' : (started && !a.ended ? 'Resume the guided meditation' : 'Play the guided meditation'));
      const w = top.querySelector('.ico-w'); if (w) w.textContent = on ? 'Pause' : 'Meditate';
    };
    const toggle = () => {
      if (!a) {
        a = new Audio('/media/v18/meditation.mp3'); a.preload = 'auto';
        a.addEventListener('play', paint); a.addEventListener('pause', paint); a.addEventListener('ended', () => { a.currentTime = 0; paint(); bar.style.transform = 'scaleX(0)'; });
        a.addEventListener('timeupdate', () => { if (a.duration) bar.style.transform = 'scaleX(' + (a.currentTime / a.duration).toFixed(4) + ')'; });
        a.addEventListener('error', () => { label.textContent = 'Could not load'; setTimeout(() => { a = null; paint(); }, 2500); });
      }
      if (a.paused) a.play().catch(() => paint()); else a.pause();
      paint();
    };
    go.addEventListener('click', toggle); top.addEventListener('click', toggle);
    // Quick exit must silence it too
    document.addEventListener('click', e => { if (e.target.closest('[data-leave]') && a) a.pause(); }, true);
  })();

  /* ---------- v19 batch 5: footer, counter, support, motif, the glow secret ---------- */
  // back to the light: up to the top (the burn reverses with the scroll)
  $('#up').addEventListener('click', () => { buzz(8); snd.play('page'); scrollTo({ top: 0, behavior: smooth() }); setTimeout(() => $('.brand').focus({ preventScroll: true }), calm() ? 0 : 900); });
  // support: a few coins jump from the button (it still opens the link)
  $$('.pay .btn').forEach(a => a.addEventListener('click', () => {
    buzz([6, 30, 6]); snd.play('full');
    if (calm() || !hasG) return;
    const r = a.getBoundingClientRect();
    for (let i = 0; i < 9; i++) {
      const c = document.createElement('span'); c.className = 'coin'; document.body.appendChild(c);
      gsap.fromTo(c, { x: r.left + r.width / 2, y: r.top + r.height / 2, scale: .6 }, { x: `+=${(Math.random() - .5) * 180}`, y: `-=${70 + Math.random() * 110}`, scale: 1, duration: .5, ease: 'power2.out', onComplete: () => gsap.to(c, { y: '+=160', opacity: 0, duration: .55, ease: 'power2.in', onComplete: () => c.remove() }) });
    }
  }));
  // the visit counter (filled on the real domain) rolls its digits into place when it comes into view
  // the counter block is added after this script by scripts/visit-counter.py, so wait for the page to finish parsing
  const setupVisits = () => { const visits = document.getElementById('nf-visits');
  if (visits) {
    const roll = () => {
      const m = visits.textContent.match(/^([\d,]+)(.*)$/); if (!m || visits.querySelector('.odo')) return;
      visits.setAttribute('aria-label', visits.textContent);
      const cols = [...m[1]].map(ch => /\d/.test(ch) ? `<span data-d="${ch}">${'0123456789'.split('').map(n => `<b>${n}</b>`).join('')}</span>` : `<span><b>${ch}</b></span>`).join('');
      visits.innerHTML = `<span class="odo" aria-hidden="true">${cols}</span><span aria-hidden="true">${m[2]}</span>`;
      const go = () => visits.querySelectorAll('.odo>span[data-d]').forEach((c, i) => { c.style.transitionDelay = (i * 90) + 'ms'; c.style.transform = `translateY(-${c.dataset.d * 1.5}em)`; });
      if (calm()) { visits.querySelectorAll('.odo>span').forEach(c => c.style.transition = 'none'); go(); return; }
      new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); requestAnimationFrame(go); } }).observe(visits);
    };
    new MutationObserver(roll).observe(visits, { childList: true, characterData: true, subtree: true, attributes: true, attributeFilter: ['hidden'] });
  } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setupVisits); else setupVisits();
  // a small seal mark recurs in each section title (decorative; it turns as the page scrolls)
  const SEAL = '<svg viewBox="0 0 64 64"><path fill="currentColor" d="M32 4l4.6 3.4 5.6-.9 2.6 5 5.3 2-.3 5.7 3.9 4.1-2.4 5.2 2.4 5.2-3.9 4.1.3 5.7-5.3 2-2.6 5-5.6-.9L32 60l-4.6-3.4-5.6.9-2.6-5-5.3-2 .3-5.7-3.9-4.1 2.4-5.2-2.4-5.2 3.9-4.1-.3-5.7 5.3-2 2.6-5 5.6.9z"/></svg>';
  $$('.sec-head h2, .workshop h3, .support h2').forEach(h => h.insertAdjacentHTML('beforeend', `<span class="motif" aria-hidden="true">${SEAL}</span>`));
  // the glow secret: type "glow" (or tap "Alive in the dark." three times) and the lights go out for a moment
  const egg = document.createElement('div'); egg.className = 'egg'; egg.setAttribute('aria-hidden', 'true'); document.body.appendChild(egg);
  for (let k = 0; k < 4; k++) { const i = document.createElement('i'), dots = []; for (let n = 0; n < 6; n++) { const r = (.7 + Math.random() * 1.2).toFixed(1); dots.push(`radial-gradient(circle at ${Math.round(Math.random() * 100)}% ${Math.round(Math.random() * 100)}%,#86ecd2 0 ${r}px,#0000 ${(+r + 1).toFixed(1)}px)`); } i.style.backgroundImage = dots.join(','); i.style.backgroundSize = `${180 + k * 53}px ${150 + k * 41}px`; egg.appendChild(i); }
  let eggOn = false;
  const lightsOut = () => {
    if (eggOn || calm() || !hasG) return; eggOn = true; buzz([10, 60, 10, 60, 30]); snd.play('chime');
    gsap.timeline({ onComplete: () => { eggOn = false; } })
      .to(egg, { opacity: .96, duration: .6, ease: 'power2.out' })
      .fromTo(egg.children, { opacity: 0 }, { opacity: 1, duration: .5, stagger: .35, ease: 'power1.out' }, .3)
      .to(egg, { opacity: 0, duration: 1.4, ease: 'power2.inOut' }, '+=1.8');
  };
  let typed = '';
  addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input,textarea,[contenteditable]')) return; typed = (typed + (e.key || '')).slice(-4).toLowerCase(); if (typed === 'glow') lightsOut(); });
  let taps = [];
  $('.glowline').addEventListener('pointerup', () => { const n = performance.now(); taps = taps.filter(t => n - t < 700); taps.push(n); if (taps.length >= 3) { taps = []; lightsOut(); } });

  /* music:start (left out of the page while data.json music.hidden is true) */
  /* ---------- Music: every song can be found and played here; a small bar keeps it going while you read ---------- */
  const audio = new Audio(); audio.preload = 'none'; let cur = null; window.__nfAudio = audio;
  const fmt = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
  const PLAYI = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1l10 6-10 6z"/></svg>', PAUSEI = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M3 1h3v12H3zM8 1h3v12H8z"/></svg>';
  const nowbar = $('#nowbar'), npPlay = $('#np-play'), npTitle = $('#np-title'), npProg = $('#np-prog'), note = $('#music-note');
  const rows = () => $$('.trk[data-src]');
  const setIcon = (row, playing) => { const b = $('.play', row); if (!b) return; b.innerHTML = playing ? PAUSEI : PLAYI; b.setAttribute('aria-label', (playing ? 'Pause ' : 'Play ') + row.dataset.title); };
  const start = row => {
    if (cur && cur !== row) { cur.classList.remove('is-playing'); setIcon(cur, false); }
    if (cur !== row) { cur = row; audio.src = row.dataset.src; }
    audio.play().catch(() => { if (note) note.textContent = 'That song could not start. Try another, or open the Listening Room.'; });
  };
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('.trk .play'); if (!b) return;
    const row = b.closest('.trk'); if (cur === row && !audio.paused) audio.pause(); else start(row);
  });
  npPlay.addEventListener('click', () => { if (!cur) return; if (audio.paused) audio.play().catch(() => {}); else audio.pause(); });
  const next = () => { const all = rows(); const i = all.indexOf(cur); const n = all[(i + 1) % all.length]; if (n) start(n); };
  $('#np-next').addEventListener('click', next);
  audio.addEventListener('play', () => { root.classList.add('is-playing'); cur.classList.add('is-playing'); setIcon(cur, true); nowbar.hidden = false; npTitle.textContent = cur.dataset.title; npPlay.innerHTML = PAUSEI; npPlay.setAttribute('aria-label', 'Pause ' + cur.dataset.title); if (note) note.textContent = ''; });
  audio.addEventListener('pause', () => { if (!cur) return; setIcon(cur, false); npPlay.innerHTML = PLAYI; npPlay.setAttribute('aria-label', 'Play ' + cur.dataset.title); });
  audio.addEventListener('timeupdate', () => { if (!cur || !audio.duration) return; const k = audio.currentTime / audio.duration * 100; const bar = $('.bar i', cur); if (bar) bar.style.width = k + '%'; npProg.style.width = k + '%'; const t = $('time', cur); if (t) t.textContent = fmt(audio.currentTime); });
  audio.addEventListener('ended', next);
  audio.addEventListener('error', () => { if (note) note.textContent = 'That song could not start. Try another, or open the Listening Room.'; });
  // all songs, by shelf: built the first time someone opens the list
  const allBtn = $('#all-btn'), allBox = $('#all-songs');
  allBtn.addEventListener('click', () => {
    const open = allBox.hidden;
    if (open && !allBox.childElementCount) {
      const S = D.songs, esc = x => x.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
      allBox.innerHTML = S.shelves.map((name, si) => `<h3>${esc(name)}</h3><ul class="tracks">` + S.t.filter(t => t[3] === si).map(t =>
        `<li class="trk" data-src="/music/audio/${esc(t[1])}" data-title="${esc(t[0])}"><button class="play" type="button" aria-label="Play ${esc(t[0])}">${PLAYI}</button><span><span class="t">${esc(t[0])}</span><span class="s">${esc(name)}</span></span><time>${fmt(t[2])}</time><span class="bar" aria-hidden="true"><i></i></span></li>`).join('') + '</ul>').join('');
    }
    allBox.hidden = !open; allBtn.setAttribute('aria-expanded', String(open));
    allBtn.textContent = open ? 'Show fewer songs' : `Show all ${D.songs.t.length} songs`;
    if (!open) $('#music').scrollIntoView({ behavior: smooth() });
  });

  /* music:end */

  /* ---------- Where am I: nav marker + header turns to night in the Workshop ---------- */
  const navLinks = $$('.nav a'); const top = $('.top'), pill = $('.nav .pill');
  const movePill = () => {
    const a = $('.nav a[aria-current="true"]'); if (!a || !pill || !a.offsetParent) { if (pill) pill.style.opacity = 0; return; }
    $('.nav').classList.add('has-pill');
    const to = { x: a.offsetLeft, width: a.offsetWidth, opacity: 1 };
    if (hasG && !calm() && pill.style.opacity === '1') gsap.to(pill, { ...to, duration: .45, ease: 'expo.out', overwrite: true }); else { gsap ? gsap.set(pill, to) : 0; pill.style.opacity = 1; }
  };
  addEventListener('resize', () => { const a = $('.nav a[aria-current="true"]'); if (a && pill && hasG) gsap.set(pill, { x: a.offsetLeft, width: a.offsetWidth }); });
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const id = e.target.dataset.nav;
    navLinks.forEach(a => a.setAttribute('aria-current', String(a.dataset.nav === id)));
    movePill();
    top.classList.toggle('is-night', e.target.dataset.night === '1');
  }), { rootMargin: '-45% 0px -50% 0px' });
  $$('[data-nav]').forEach(s => s.matches('section') && io.observe(s));

  /* ---------- Hero helpers (called inside the motion build; each returns its cleanup) ---------- */
  const stage = $('.stage');
  function dust() {
    const cv = document.createElement('canvas'); cv.className = 'dust'; cv.setAttribute('aria-hidden', 'true'); stage.prepend(cv);
    const g = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1);
    let W = 0, H = 0, raf = 0, on = true, t = 0;
    const N = root.dataset.tier === 'high' ? 46 : 22, motes = [];
    const cap = $('figcaption', stage);
    const size = () => { const r = stage.getBoundingClientRect(), ch = cap && cap.offsetParent ? cap.offsetHeight + 16 : 0; if (Math.round(r.width) === W && Math.round(r.height - ch) === H) return; W = Math.round(r.width); H = Math.round(r.height - ch); cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px';
    };
    size();
    for (let i = 0; i < N; i++) motes.push({ x: Math.random(), y: Math.random(), r: .5 + Math.random() * 1.4, v: .00025 + Math.random() * .0006, ph: Math.random() * 6.28, a: .15 + Math.random() * .45 });
    const glow = root.classList.contains('after-dark') ? '134,236,210' : '231,199,125';
    const draw = () => {
      raf = requestAnimationFrame(draw); if (!on || root.dataset.perf === 'lite') return; t += 1;
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      for (const m of motes) {
        m.y -= m.v; if (m.y < -.05) { m.y = 1.05; m.x = Math.random(); }
        const x = (m.x + Math.sin(t * .006 + m.ph) * .02) * W, y = m.y * H;
        const d = Math.hypot(x / W - .5, y / H - .45), lit = Math.max(0, 1 - d * 1.9);   // brighter inside the lamp's circle
        g.fillStyle = `rgba(${glow},${(m.a * (.25 + lit)).toFixed(3)})`; g.beginPath(); g.arc(x, y, m.r, 0, 6.283); g.fill();
      }
    };
    const io = new IntersectionObserver(([e]) => { on = e.isIntersecting && !document.hidden; }); io.observe(stage);
    const vis = () => { on = !document.hidden; }; document.addEventListener('visibilitychange', vis);
    const ro = new ResizeObserver(size); ro.observe(stage);
    draw();
    return () => { cancelAnimationFrame(raf); io.disconnect(); ro.disconnect(); document.removeEventListener('visibilitychange', vis); cv.remove(); };
  }
  /* ---------- Hero scene: the lamp. Warm motes in the light, mint motes alive in the dark, split along the same slanted seam as the night field.
     The lamp eases toward the pointer or finger; motes scatter from it; scrolling away deepens the dusk (--dusk on .doors). Not built under Still or Calm. ---------- */
  function lamp() {
    const doors = $('.doors'), grid = $('.door-grid'); if (!doors || !grid) return () => {};
    const cv = document.createElement('canvas'); cv.className = 'lamp-cv'; cv.setAttribute('aria-hidden', 'true'); doors.appendChild(cv);
    const g = cv.getContext('2d'), dpr = Math.min(1.25, devicePixelRatio || 1), fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
    const clip = document.createElement('div'); clip.className = 'lamp-clip'; clip.setAttribute('aria-hidden', 'true'); const bl = document.createElement('div'); bl.className = 'lamp-bloom'; clip.appendChild(bl); doors.insertBefore(clip, cv);
    let W = 0, H = 0, gy = 0, R = 0, raf = 0, on = true, dusk = 0, px = -1, py = -1, lx = .16, ly = .24, tx = lx, ty = ly, t = 0;
    const N = root.dataset.tier === 'high' ? 96 : 52, M = [];
    const size = () => { const r = doors.getBoundingClientRect(), gr = grid.getBoundingClientRect(); W = Math.round(r.width); H = Math.round(r.height); gy = gr.top - r.top; cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px';
      R = Math.max(W, H) * .55; bl.style.width = bl.style.height = (R * 2) + 'px'; clip.style.height = Math.max(0, gy - 20) + 'px'; };
    size();
    for (let i = 0; i < N; i++) M.push({ x: Math.random(), y: Math.random(), r: .6 + Math.random() * 1.8, v: .00016 + Math.random() * .0006, ph: Math.random() * 6.28, a: .25 + Math.random() * .6, vx: 0, vy: 0 });
    const draw = () => {
      raf = requestAnimationFrame(draw); if (!on || root.dataset.perf === 'lite') return; t++;
      lx += (tx - lx) * .06; ly += (ty - ly) * .06;
      bl.style.transform = `translate3d(${(lx * W - R).toFixed(1)}px,${(ly * H - R).toFixed(1)}px,0)`;   // the lamp's bloom moves on the compositor, not in the canvas
      if (t & 1) return;
      const par = root.dataset.theme === 'parchment', warm = par ? '168,118,32' : '231,199,125', mint = par ? '12,120,96' : '134,236,210';
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      for (const m of M) {
        m.y -= m.v * (1 + dusk * .7); if (m.y < -.03) { m.y = 1.03; m.x = Math.random(); }
        let x = (m.x + Math.sin(t * .004 + m.ph) * .018) * W + m.vx, y = m.y * H + m.vy;
        if (px >= 0) { const dx = x - px, dy = y - py, d = Math.hypot(dx, dy) || 1; if (d < 120) { const f = (1 - d / 120) * 1.8; m.vx += dx / d * f; m.vy += dy / d * f; } }
        m.vx *= .93; m.vy *= .93;
        const below = y > gy - 40 * (x / W), tw = .75 + .25 * Math.sin(t * .03 + m.ph);
        if (below) {
          const a = m.a * (.4 + dusk * .6) * tw;
          g.fillStyle = `rgba(${mint},${(a * .13).toFixed(3)})`; g.beginPath(); g.arc(x, y, m.r * 4.2, 0, 6.283); g.fill();
          g.fillStyle = `rgba(${mint},${a.toFixed(3)})`; g.beginPath(); g.arc(x, y, m.r, 0, 6.283); g.fill();
        } else {
          const lit = Math.max(0, 1 - Math.hypot(x / W - lx, (y / H - ly) * (H / W)) * 1.8), a = m.a * (.2 + lit) * (1 - dusk * .6) * tw;
          g.fillStyle = `rgba(${warm},${a.toFixed(3)})`; g.beginPath(); g.arc(x, y, m.r, 0, 6.283); g.fill();
        }
      }
    };
    const io = new IntersectionObserver(([e]) => { on = e.isIntersecting && !document.hidden; }); io.observe(doors);
    const vis = () => { on = !document.hidden; }; document.addEventListener('visibilitychange', vis);
    const ro = new ResizeObserver(size); ro.observe(doors); ro.observe(grid);
    const at = e => { const r = doors.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; tx = Math.min(.9, Math.max(.06, px / W)); ty = Math.min(.5, Math.max(.1, py / H)); };
    const away = () => { px = py = -1; tx = .16; ty = .24; };
    doors.addEventListener('pointermove', at, { passive: true }); doors.addEventListener('pointerleave', away); doors.addEventListener('pointercancel', away); doors.addEventListener('pointerup', e => { if (e.pointerType !== 'mouse') away(); });
    const st = ScrollTrigger.create({ trigger: doors, start: 'top top', end: 'bottom top', onUpdate: s => { dusk = s.progress; bl.style.opacity = (1 - dusk * .85).toFixed(3); doors.style.setProperty('--dusk', dusk.toFixed(3)); } });
    // the doors lean toward the pointer (mouse only; the phone form is the art drifting as you scroll, in CSS)
    const tiles = $$('.door-t'), offs = [];
    if (fine) tiles.forEach(el => {
      let f = 0;
      const mv = e => { if (f) return; f = requestAnimationFrame(() => { f = 0; const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height; el.style.setProperty('--ry', ((x - .5) * 9).toFixed(2) + 'deg'); el.style.setProperty('--rx', ((.5 - y) * 9).toFixed(2) + 'deg'); }); };
      const lv = () => { el.style.removeProperty('--rx'); el.style.removeProperty('--ry'); };
      el.addEventListener('pointermove', mv, { passive: true }); el.addEventListener('pointerleave', lv);
      offs.push(() => { el.removeEventListener('pointermove', mv); el.removeEventListener('pointerleave', lv); lv(); });
    });
    draw();
    return () => { cancelAnimationFrame(raf); st.kill(); io.disconnect(); ro.disconnect(); document.removeEventListener('visibilitychange', vis); doors.removeEventListener('pointermove', at); doors.removeEventListener('pointerleave', away); doors.removeEventListener('pointercancel', away); offs.forEach(f => f()); doors.style.removeProperty('--dusk'); cv.remove(); };
  }

  /* The page that edits itself: the homepage does, gently, what the books teach readers to notice. */
  function notice() {
    const line = $('#notice-line'), btn = $('#notice-btn'), note = $('#notice-note'), doors = $('.doors-head');
    if (!line || !btn) return () => {};
    const html0 = line.innerHTML, label = line.textContent;
    const parts = [{ t: 'Every book here is free. You owe ' }, { a: 'us nothing.', b: 'it to yourself.' }, { t: ' Read ' }, { a: 'at your own pace.', b: 'before it’s too late.' }];
    line.setAttribute('aria-label', label); line.setAttribute('role', 'text');
    line.innerHTML = parts.map(p => p.t ? `<span class="nt" aria-hidden="true">${p.t}</span>` : `<span class="ns" aria-hidden="true"><span class="na">${p.a}</span><span class="nb">${p.b}</span></span>`).join('');
    const slots = $$('.ns', line); btn.removeAttribute('aria-hidden'); btn.removeAttribute('tabindex'); btn.classList.add('on');
    const mm = gsap.timeline({ paused: true });
    gsap.set($$('.nb', line), { autoAlpha: 0, yPercent: 55 });
    const meas = () => slots.forEach(s => { s.style.width = ''; s.style.width = Math.ceil(Math.max($('.na', s).offsetWidth, $('.nb', s).offsetWidth)) + 'px'; }); meas();
    const rise = (s, at) => { const a = $('.na', s), b = $('.nb', s);
      mm.to(a, { autoAlpha: 0, yPercent: -55, duration: .9, ease: 'power3.inOut' }, at)
        .to(b, { autoAlpha: 1, yPercent: 0, duration: 1.1, ease: 'expo.out' }, at + .35); };
    rise(slots[0], 0); rise(slots[1], 2.6);
    mm.call(() => { btn.classList.add('is-ready'); }, null, 4.6);
    const t0 = gsap.delayedCall(2, () => { mm.play(0); });
    (document.fonts && document.fonts.ready || Promise.resolve()).then(() => { if (!mm.progress()) meas(); });
    let marked = false;
    const mark = on => { marked = on; line.classList.toggle('is-marked', on); btn.setAttribute('aria-pressed', String(on));
      btn.textContent = on ? 'Hide the marks' : 'Notice what changed';
      if (on) { slots.forEach(s => { s.style.width = 'auto'; });
        gsap.set($$('.na,.nb', line), { autoAlpha: 1, yPercent: 0 });
        gsap.fromTo($$('.na', line), { '--strike': 0 }, { '--strike': 1, duration: .8, stagger: .5, ease: 'power3.inOut' });
        gsap.fromTo($$('.nb', line), { '--under': 0 }, { '--under': 1, duration: .8, stagger: .5, delay: .4, ease: 'power3.inOut' });
        gsap.fromTo(doors, { '--flare': 0 }, { '--flare': 1, duration: 1.2, ease: 'power2.out', yoyo: true, repeat: 1 });
        note.hidden = false; note.textContent = 'Two lines changed while you read, and nothing announced it. Pressure rarely does. The books teach you to see it.';
        gsap.fromTo(note, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: .9, ease: 'expo.out', delay: .9 });
      } else { gsap.set($$('.na', line), { autoAlpha: 0, '--strike': 0 }); gsap.set($$('.nb', line), { autoAlpha: 1, '--under': 0 });
        meas(); note.hidden = true; } };
    const click = () => { mm.progress(1); t0.kill(); mark(!marked); };
    btn.addEventListener('click', click);
    return () => { t0.kill(); mm.kill(); btn.removeEventListener('click', click); line.innerHTML = html0; line.removeAttribute('aria-label'); line.removeAttribute('role'); btn.setAttribute('aria-hidden', 'true'); btn.tabIndex = -1; btn.classList.remove('on'); note.hidden = true; line.classList.remove('is-marked'); };
  }


  /* The skin: a field of pigment cells over the whole page. It swells with scroll, ripples where you touch, and flashes mint when a signal crosses. */
  function skin() {
    const cv = document.createElement('canvas'); cv.className = 'skin-cv'; cv.setAttribute('aria-hidden', 'true'); document.body.appendChild(cv);
    const g = cv.getContext('2d'), dpr = .5, phone = matchMedia('(max-width:767px)').matches, S = phone ? 28 : 30;   // half resolution: the cells are soft, and a quarter of the pixels is a quarter of the cost
    let W = 0, H = 0, raf = 0, on = true, t = 0, sy = scrollY, vel = 0, still = 0, fade = 0; const rip = [];
    const size = () => { W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; }; size();
    const rs = () => size(); addEventListener('resize', rs);
    const rgb = s => { const m = (s || '').match(/\d+/g); return m && m.length >= 3 ? m.slice(0, 3).map(Number) : null; };
    const hueAt = (x, y) => { const el = document.elementFromPoint(x, y), h = el && el.closest('.bk,.tool,.portal,.so-art'); return h ? rgb(getComputedStyle(h).getPropertyValue('--hue')) : null; };
    let amb = [226, 150, 84], ambT = amb, scT = 0;
    const near = () => { scT = 0; let best = null, bd = 1e9; document.querySelectorAll('#library .bk, .tool, .so-art').forEach(h => { const b = h.getBoundingClientRect(); if (b.bottom < 0 || b.top > innerHeight) return; const d = Math.abs(b.top + b.height / 2 - innerHeight * .5); if (d < bd) { bd = d; best = h; } });
      ambT = (best && bd < innerHeight * .4 && rgb(getComputedStyle(best).getPropertyValue('--hue'))) || [226, 150, 84]; };
    const sc = () => { if (!scT) scT = setTimeout(near, 120); }; addEventListener('scroll', sc, { passive: true });
    const add = (x, y, a) => { rip.push({ x, y, r: 0, a, c: hueAt(x, y) }); if (rip.length > 8) rip.shift(); };
    let lastAdd = 0;
    const pm = e => { const n = performance.now(); if (n - lastAdd > 90) { lastAdd = n; add(e.clientX, e.clientY, .7); } };
    const pd = e => add(e.clientX, e.clientY, 1);
    addEventListener('pointermove', pm, { passive: true }); addEventListener('pointerdown', pd, { passive: true });
    const io = () => { on = !document.hidden; }; document.addEventListener('visibilitychange', io);
    const draw = () => {
      raf = requestAnimationFrame(draw); if (!on || root.dataset.perf === 'lite') return; t++; const ny = scrollY, moving = Math.abs(ny - sy) > 1; if (t % (moving ? 8 : 3)) return;   // 20 fps at rest, ~7 fps while the page scrolls (the field swells slowly)
       vel += (Math.abs(ny - sy) - vel) * .12; sy = ny;
      for (let i = 0; i < 3; i++) amb[i] += (ambT[i] - amb[i]) * .06;
      const par = root.dataset.theme === 'parchment', mint = par ? '8,110,88' : '134,236,210', ember = par ? '120,72,20' : amb.map(Math.round).join(',');
      g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      for (const r of rip) { r.r += 5 + vel * .3; r.a *= .965; } while (rip.length && rip[0].a < .03) rip.shift();
      still += ((root.dataset.skin === 'still' ? 1 : 0) - still) * .06; fade += ((root.dataset.skin === 'off' ? 1 : 0) - fade) * .1; g.globalAlpha = 1 - fade; if (fade > .98) return; const ph = t * .016 * (1 - still) + sy * .004 * (1 - still), ang = .55 + sy * .0004, ca = Math.cos(ang), sa = Math.sin(ang);
      const B = [new Path2D(), new Path2D(), new Path2D(), new Path2D()], MP = new Path2D(); let anyMint = false;
      for (let y = S / 2; y < H; y += S) for (let x = S / 2 + ((y / S | 0) % 2) * S / 2; x < W; x += S) {
        let w = .5 + .5 * Math.sin((x * ca + y * sa) * .016 - ph) * Math.sin((y * ca - x * sa) * .011 + ph * .6);
        let flash = 0;
        for (const r of rip) { const d = Math.hypot(x - r.x, y - r.y), k = Math.exp(-((d - r.r) * (d - r.r)) / 1800); w += k * r.a * .9; flash += k * r.a; }
        w = w * (1 - still) + .22 * still; w = Math.min(1, Math.max(0, w)); const rad = S * .5 * (.05 + .5 * w * w * w);
        if (rad < .6) continue;
        const p = flash > .35 ? MP : B[Math.min(3, w * 4 | 0)]; if (p === MP) anyMint = true;
        p.moveTo(x + rad, y); p.arc(x, y, rad, 0, 6.2832);
      }
      B.forEach((p, i) => { g.fillStyle = `rgba(${ember},${.02 + i * .014})`; g.fill(p); });
      if (anyMint) { const rc = rip.length && rip[rip.length - 1].c; g.fillStyle = `rgba(${rc ? rc.join(',') : mint},.2)`; g.fill(MP); }
    };
    const st = setTimeout(draw, 700);
    return () => { clearTimeout(st); cancelAnimationFrame(raf); removeEventListener('resize', rs); removeEventListener('scroll', sc); clearTimeout(scT); removeEventListener('pointermove', pm); removeEventListener('pointerdown', pd); document.removeEventListener('visibilitychange', io); cv.remove(); };
  }


  /* chromatophores: every cover, tool and pendant takes its colour from its own picture, the way skin takes the colour of what it rests on */
  function tint() {
    const cv = document.createElement('canvas'); cv.width = cv.height = 8; const x = cv.getContext('2d', { willReadFrequently: true });
    const one = img => { try { x.clearRect(0, 0, 8, 8); x.drawImage(img, 0, 0, 8, 8); const d = x.getImageData(0, 0, 8, 8).data; let r = 0, g = 0, b = 0, w = 0;
      for (let i = 0; i < d.length; i += 4) { const mx = Math.max(d[i], d[i + 1], d[i + 2]), mn = Math.min(d[i], d[i + 1], d[i + 2]), s = mx - mn + 1, k = s * s * (mx + 30); r += d[i] * k; g += d[i + 1] * k; b += d[i + 2] * k; w += k; }
      r /= w; g /= w; b /= w; { const a = (r + g + b) / 3; r = Math.max(0, a + (r - a) * 1.7); g = Math.max(0, a + (g - a) * 1.7); b = Math.max(0, a + (b - a) * 1.7); } const f = Math.min(1.7, 210 / (Math.max(r, g, b) || 1)); return `rgb(${Math.min(255, r * f) | 0} ${Math.min(255, g * f) | 0} ${Math.min(255, b * f) | 0})`; } catch (e) { return null; } };
    const set = img => { const host = img.closest('.bk,.tool,.portal,.so-art'); if (!host || host.style.getPropertyValue('--hue')) return; const c = one(img); if (c) host.style.setProperty('--hue', c); };
    const q = $$('.bk img, .tool-art img, .portal .night, .so-cover img'); let tm = 0;
    const step = () => { const t0 = performance.now(); while (q.length && performance.now() - t0 < 6) { const img = q.shift(); if (img.complete && img.naturalWidth) set(img); else img.addEventListener('load', () => set(img), { once: true }); } if (q.length) tm = setTimeout(step, 50); };
    step();
    return () => clearTimeout(tm);
  }

  /* pull a book off the shelf: a cover or tool lifts out of its slot and grows into a reading sheet (View Transitions).
     One extra tap on purpose: the sheet carries the book's own line, then Start reading. Calm and Still, and any browser without the API, go straight to the book as before. */
  function bookSheet() {
    if (!document.startViewTransition) return () => {};
    const sh = document.createElement('div'); sh.className = 'bk-sheet'; sh.hidden = true; sh.setAttribute('role', 'dialog'); sh.setAttribute('aria-modal', 'true'); sh.setAttribute('aria-labelledby', 'bks-t');
    sh.innerHTML = '<div class="bks-in"><img class="bks-cov" alt="" width="320" height="480"><div class="bks-txt"><h3 id="bks-t"></h3><p class="bks-p"></p><a class="btn bks-go" href="#">Start reading</a><button type="button" class="bks-x">Back to the shelf</button></div></div>';
    document.body.appendChild(sh);
    const $t = $('#bks-t', sh), $p = $('.bks-p', sh), $go = $('.bks-go', sh), $x = $('.bks-x', sh), $c = $('.bks-cov', sh);
    let host = null, pushed = false, closing = false;
    const still = () => calm() || root.hasAttribute('data-calm');
    const run = fn => { if (still()) { fn(); return; } const vt = document.startViewTransition(fn); vt.finished.finally(() => { $$('[style*="view-transition-name"]').forEach(e => { if (e !== $c || sh.hidden) e.style.viewTransitionName = ''; }); }); };
    const fill = h => {
      const img = $('img', h), isTool = h.classList.contains('tool');
      $t.textContent = $(isTool ? 'h3' : 'b', h).textContent.trim(); $p.textContent = ($(isTool ? 'p' : 'small', h) || {}).textContent || '';
      $c.src = img.currentSrc || img.src; $go.href = h.getAttribute('href'); $go.textContent = isTool ? 'Open it' : 'Start reading';
      const hue = getComputedStyle(h).getPropertyValue('--hue'); sh.style.setProperty('--hue', hue || '#c9a24a');
    };
    const open = h => {
      host = h; const cov = $('.cov', h) || $('.tool-art img', h) || $('img', h); cov.style.viewTransitionName = 'bkc';
      run(() => { cov.style.viewTransitionName = ''; fill(h); sh.hidden = false; root.classList.add('has-sheet'); $c.style.viewTransitionName = 'bkc'; });
      history.pushState({ bks: 1 }, ''); pushed = true; setTimeout(() => $go.focus({ preventScroll: true }), 80);
    };
    const shut = fromPop => {
      if (sh.hidden || closing) return; closing = true; const cov = host && ($('.cov', host) || $('.tool-art img', host) || $('img', host));
      run(() => { $c.style.viewTransitionName = ''; if (cov) cov.style.viewTransitionName = 'bkc'; sh.hidden = true; root.classList.remove('has-sheet'); closing = false; });
      if (pushed && !fromPop) { pushed = false; history.back(); } else pushed = false;
      if (host) host.focus({ preventScroll: true });
    };
    const click = e => { const h = e.target.closest('.tools .tool'); if (!h || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || still()) return; e.preventDefault(); open(h); };
    const pop = () => { if (!sh.hidden) { pushed = false; shut(true); } };
    const key = e => { if (sh.hidden || e.key !== 'Tab') return; const f = [$go, $x]; const i = f.indexOf(document.activeElement); if (e.shiftKey && i <= 0) { e.preventDefault(); f[1].focus(); } else if (!e.shiftKey && i === 1) { e.preventDefault(); f[0].focus(); } else if (i < 0) { e.preventDefault(); $go.focus(); } };
    $x.addEventListener('click', () => shut(false)); document.addEventListener('click', click); addEventListener('popstate', pop); document.addEventListener('keydown', key);
    return () => { document.removeEventListener('click', click); removeEventListener('popstate', pop); document.removeEventListener('keydown', key); sh.remove(); root.classList.remove('has-sheet'); };
  }

  /* the seal says what it is, once: after the reader has scrolled past the first screen (or waited a while), a small label fades in beside it and fades out again. Nothing is stored. */
  function sealHint() {
    const h = $('.nf-hint'), seal = $('.nf-seal'); if (!h || !seal) return () => {};
    let done = false, t1 = 0, t2 = 0;
    const show = () => { if (done) return; done = true; removeEventListener('scroll', onScroll); h.classList.add('show'); t2 = setTimeout(() => h.classList.remove('show'), 5000); };
    const onScroll = () => { if (scrollY > innerHeight * .8) show(); };
    const hide = () => { done = true; h.classList.remove('show'); clearTimeout(t1); clearTimeout(t2); };
    t1 = setTimeout(show, 9000); addEventListener('scroll', onScroll, { passive: true }); seal.addEventListener('click', hide);
    return () => { clearTimeout(t1); clearTimeout(t2); removeEventListener('scroll', onScroll); seal.removeEventListener('click', hide); h.classList.remove('show'); };
  }

  /* tool names decode into place the first time they are reached */
  function decode() {
    const hs = $$('.tool h3'); if (!hs.length || !('IntersectionObserver' in window)) return () => {};
    const G = 'abcdefghijklmnopqrstuvwxyz', raf = []; const done = new WeakSet();
    const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting || done.has(e.target)) return; done.add(e.target); io.unobserve(e.target);
      const el = e.target, txt = el.textContent; el.setAttribute('aria-label', txt); const t0 = performance.now(), dur = 520 + txt.length * 26;
      const step = now => { const k = Math.min(1, (now - t0) / dur), n = Math.floor(k * txt.length);
        el.textContent = txt.split('').map((ch, i) => i < n || ch === ' ' ? ch : G[Math.random() * 26 | 0]).join(''); if (k < 1) raf.push(requestAnimationFrame(step)); else { el.textContent = txt; el.removeAttribute('aria-label'); } };
      raf.push(requestAnimationFrame(step)); }), { threshold: .6 });
    hs.forEach(h => io.observe(h));
    return () => { io.disconnect(); raf.forEach(cancelAnimationFrame); };
  }

  function peek() {
    let x0 = null, w = 1, id = null, maxed = false;
    const ry = gsap.quickTo(leaf, 'rotateY', { duration: .25, ease: 'power3.out' });
    const down = e => { if ((turnT && turnT.isActive()) || e.button > 0) return; x0 = e.clientX; w = book.getBoundingClientRect().width; id = e.pointerId; maxed = false; book.classList.add('is-peek'); gsap.killTweensOf(leaf); };
    const move = e => { if (x0 === null || e.pointerId !== id) return; const a = gsap.utils.clamp(-80, 0, (e.clientX - x0) / w * 110); if (a < -20) { try { book.setPointerCapture(id); } catch (x) {} } ry(a); if (a <= -79 && !maxed) { maxed = true; buzz(10); snd.play('page'); } };
    const up = () => { if (x0 === null) return; x0 = null; gsap.to(leaf, { rotateY: 0, duration: .9, ease: 'elastic.out(1,.55)', overwrite: true, onComplete: () => book.classList.remove('is-peek') }); };
    book.addEventListener('pointerdown', down); book.addEventListener('pointermove', move); book.addEventListener('pointerup', up); book.addEventListener('pointercancel', up); book.addEventListener('lostpointercapture', up);
    return () => { ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'lostpointercapture'].forEach((ev, i) => book.removeEventListener(ev, [down, move, up, up, up][i])); gsap.set(leaf, { rotateY: 0 }); book.classList.remove('is-peek'); };
  }

  // batch 6.2: as you scroll down from the hero, a copy of the cover flies and lands on its own place on the shelf
  function flight() {
    const ghost = document.createElement('img'); ghost.className = 'ghost'; ghost.alt = ''; ghost.setAttribute('aria-hidden', 'true'); document.body.appendChild(ghost);
    let tgt = null, tgtImg = null, src = ''; const desk = matchMedia('(min-width: 901px)');
    const pick = () => {
      if (heroImg.getAttribute('src') === src) return tgt; src = heroImg.getAttribute('src');
      const bk = D.books.find(b => b.imgLg === src); tgt = bk ? $(`.shelf .bk[href="/${bk.slug}"] .cov`) : null; tgtImg = tgt && $('img', tgt);
      if (tgt) ghost.src = $('img', tgt).currentSrc || $('img', tgt).src; return tgt;
    };
    const cap = $('.stage figcaption');
    const show = (inFlight) => { ghost.style.visibility = inFlight ? 'visible' : 'hidden'; if (cap) cap.style.visibility = inFlight ? 'hidden' : ''; book.style.visibility = inFlight ? 'hidden' : ''; if (tgtImg) tgtImg.style.visibility = inFlight ? 'hidden' : ''; };
    const near = () => { const t = pick(); if (!t) return false; const gap = t.getBoundingClientRect().top - $('.hero').getBoundingClientRect().bottom; return gap < innerHeight * 1.6; };
    const st = ScrollTrigger.create({ trigger: '.hero', start: 'bottom 75%', end: () => '+=' + Math.round(innerHeight * .9), onUpdate: s => {
      const p = s.progress;
      if (p <= 0 || p >= 1 || !near()) { show(false); return; }
      const a = book.getBoundingClientRect(), b = tgt.getBoundingClientRect(), e = gsap.parseEase('power2.inOut')(p);
      if (!desk.matches && (a.bottom > 0 || b.top > innerHeight)) { show(false); return; }
      const chips = $('.chips').getBoundingClientRect();
      if (chips.bottom > 0 && chips.top < innerHeight && !desk.matches) { show(false); return; }
      ghost.style.opacity = Math.min(1, p * 6).toFixed(2);
      const w = a.width + (b.width - a.width) * e, x = a.left + (b.left - a.left) * e, y = a.top + (b.top - a.top) * e;
      ghost.style.width = b.width + 'px'; ghost.style.height = b.height + 'px';
      ghost.style.transform = `translate(${x}px,${y}px) scale(${w / b.width}) rotate(${(-6 * (1 - e)).toFixed(2)}deg)`;
      show(true);
    }, onLeave: () => show(false), onLeaveBack: () => show(false) });
    return () => { st.kill(); show(false); ghost.remove(); };
  }
  // (batch 6.3 "glide" removed 16 Dec 2026: a non-passive wheel listener that called scrollTo every frame kept the browser from scrolling on the compositor thread, which was the stutter. Native wheel scrolling is already smooth.)

  /* ---------- Motion (GSAP). Reduced motion: nothing self-running; scroll-linked motion stays. ---------- */
  if (!hasG) return;
  gsap.registerPlugin(ScrollTrigger, SplitText, DrawSVGPlugin);
  let mm = gsap.matchMedia(), firstBuild = true;
  const build = () => mm.add({ motion: '(prefers-reduced-motion: no-preference)', still: '(prefers-reduced-motion: reduce)' }, ctx => {
    const motion = ctx.conditions.motion && !still, entrance = motion && firstBuild;
    const cleanups = [];
    if (entrance) {
      // the opening montage: the logo figures are dealt one after another, then the ones that stand for each door fly into place.
      // Under five seconds, any tap, scroll, key or focus skips straight to the doors.
      const doorsEl = $('.doors'), deckImgs = $$('.deck img'), tiles = $$('.door-t');
      // a slow phone that only gets here late has already painted the doors: never replay over them, just keep the doors
      const late = performance.now() > 1400 || scrollY > 40;
      if (!late) doorsEl.classList.add('is-montage');
      const mt = gsap.timeline({ paused: late, onComplete: () => { doorsEl.classList.remove('is-montage'); deckImgs.forEach(i => gsap.set(i, { clearProps: 'all' })); off(); } });
      // the first figure is on screen at once (it is the page's largest picture); each later one lands a touch smaller, so none outgrows it
      gsap.set(deckImgs[0], { xPercent: -50, yPercent: -50, rotation: -6, autoAlpha: 1 });
      deckImgs.slice(1).forEach((im, n) => { const k = n + 1; mt.fromTo(im, { xPercent: -50, yPercent: -46, scale: .98, rotation: k % 2 ? 4 : -4, autoAlpha: 0 },
        { yPercent: -50, scale: .96, rotation: k % 2 ? 2.5 : -2.5, autoAlpha: 1, duration: .32, ease: 'power3.out' }, .3 + (k - 1) * .38); });
      mt.add(() => {
        const box = doorsEl.getBoundingClientRect();
        tiles.forEach(t => {
          const im = $(`.deck img[data-logo="${t.dataset.logo}"]`), r = t.getBoundingClientRect(), ir = im.getBoundingClientRect();
          gsap.to(im, { x: r.left + r.width / 2 - (ir.left + ir.width / 2), y: r.top + r.height / 2 - (ir.top + ir.height / 2), scaleX: r.width / ir.width * (im._gsap.scaleX || 1), scaleY: r.height / ir.height * (im._gsap.scaleY || 1), rotation: 0, borderRadius: 12, duration: .75, ease: 'expo.inOut' });
        });
        deckImgs.filter(im => !tiles.some(t => t.dataset.logo === im.dataset.logo)).forEach(im => gsap.to(im, { autoAlpha: 0, scale: .9, duration: .4 }));
      }, '+=.15');
      mt.to({}, { duration: .78 });
      const skip = () => { if (mt.progress() < 1) mt.progress(1); };
      if (late) mt.progress(1);
      const evs = ['pointerdown', 'wheel', 'keydown', 'touchstart'];
      const off = () => { evs.forEach(ev => removeEventListener(ev, skip)); removeEventListener('scroll', skip); doorsEl.removeEventListener('focusin', skip); };
      evs.forEach(ev => addEventListener(ev, skip, { passive: true })); addEventListener('scroll', skip, { passive: true }); doorsEl.addEventListener('focusin', skip);
      cleanups.push(() => { mt.progress(1); off(); });
      // the book's own entrance now plays when the Library opening scrolls into view
      const h1 = $('.hero .h1'), lns = $$('.hero .h1 .ln');
      h1.setAttribute('aria-label', h1.textContent.replace(/\s+/g, ' ').trim()); lns.forEach(l => l.setAttribute('aria-hidden', 'true'));
      const hs = SplitText.create('.hero .h1 .ln>span', { type: 'words,chars', aria: 'none' });
      const unsplit = () => { hs.revert(); h1.removeAttribute('aria-label'); lns.forEach(l => l.removeAttribute('aria-hidden')); };
      cleanups.push(unsplit);
      const ent = gsap.timeline({ paused: true, onComplete: unsplit })
        .from(hs.chars, { yPercent: 115, duration: .9, stagger: .022, ease: 'expo.out' }, 0)
        .from(hs.chars, { color: '#e7c77d', duration: 1.3, stagger: .022, ease: 'power1.in' }, .25)
        .from('.lede, .ask, .chips', { y: 18, duration: .8, stagger: .1, ease: 'expo.out' }, .55)
        .from('.book-in', { y: -70, opacity: 0, duration: 1.1, ease: 'expo.out' }, .35)
        .from('.book-tilt', { rotationY: -34, duration: 1.4, ease: 'expo.out' }, .35)
        .from('.floor', { opacity: 0, scale: .4, duration: 1.1, ease: 'expo.out' }, .35)
        .fromTo('.book-tilt', { rotationX: 0 }, { rotationX: -6, duration: .55, ease: 'power2.inOut', yoyo: true, repeat: 1 }, 1.45)
        .to('.book-in', { y: -10, duration: 1.1, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 1.55)
        .to('.floor', { scale: .82, opacity: .65, duration: 1.1, ease: 'sine.inOut', yoyo: true, repeat: 3 }, 1.55);
      ScrollTrigger.create({ trigger: '.hero', start: 'top 75%', once: true, onEnter: () => ent.play() });
      // the title strip drifts in once on arrival (4 s, then it follows the scroll)
      gsap.from('.ribbon-track', { x: 220, duration: 4, ease: 'power2.out' });
      // shelf books arrive one at a time, once; hidden before the first paint of the shelf so they never blink
      gsap.set('.shelf .bk, .door .bk', { opacity: 0, y: 28, rotate: -1.5 });
      ScrollTrigger.batch('.shelf .bk, .door .bk', { start: 'top 92%', once: true,
        onEnter: els => { gsap.to(els, { opacity: 1, y: 0, rotate: 0, duration: .6, stagger: .08, ease: 'power3.out', overwrite: true });
          gsap.fromTo(els.map(e => $('.glint', e)), { xPercent: -130 }, { xPercent: 130, duration: 1.1, stagger: .08, ease: 'power2.inOut', delay: .35 }); } });
      // section headings and ledes rise once as each section arrives (opacity and transform only; nothing is hidden until it is about to play)
      ScrollTrigger.batch('main h2:not(.h1), .sec .lede, .sec>.wrap>.muted, .sec .blurb', { start: 'top 90%', once: true,
        onEnter: els => gsap.from(els, { y: 24, opacity: 0, duration: .6, stagger: .08, ease: 'power3.out', clearProps: 'transform,opacity' }) });
      // the reel's covers arrive in a short wave the first time the library scrolls into view
      ScrollTrigger.create({ trigger: '#reel-track', start: 'top 88%', once: true, onEnter: () => {
        const vis = $$('#reel-track>li').filter(li => !li.hidden && li.getBoundingClientRect().left < innerWidth).slice(0, 8);
        gsap.from(vis, { y: 30, opacity: 0, duration: .6, stagger: .06, ease: 'power3.out', clearProps: 'translate,opacity', overwrite: false }); } });
    }
    if (entrance) {
      const onFocus = e => { const bk = e.target.closest && e.target.closest('.shelf .bk, .door .bk'); if (bk) gsap.to(bk, { opacity: 1, y: 0, rotate: 0, duration: .2, overwrite: true }); };
      document.addEventListener('focusin', onFocus); cleanups.push(() => document.removeEventListener('focusin', onFocus));
    }
    if (motion) {
      const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
      // the title strip leans with scroll speed
      const sk = gsap.quickTo('.ribbon-track', 'skewX', { duration: .5, ease: 'power3.out' });
      ScrollTrigger.create({ trigger: document.body, start: 'top top', end: 'bottom bottom', onUpdate: st => sk(gsap.utils.clamp(-8, 8, st.getVelocity() / -300)) });
      // the decoder scans its page once when it arrives, and again on hover
      const scan = () => gsap.fromTo('.tool .scan', { top: '0%', opacity: 1 }, { top: '100%', duration: 1.1, ease: 'power1.inOut', onComplete: () => gsap.set('.tool .scan', { opacity: 0 }) });
      ScrollTrigger.create({ trigger: '.tool-playbook', start: 'top 80%', once: true, onEnter: scan });
      const tp = $('.tool-playbook'); if (tp && fine) { tp.addEventListener('pointerenter', scan); cleanups.push(() => tp.removeEventListener('pointerenter', scan)); }
      if (fine) {
        // shelf spotlight + covers turn toward the pointer
        $$('.shelf').forEach(sh => {
          const covs = $$('.cov', sh);
          const mv = e => { const r = sh.getBoundingClientRect(); sh.style.setProperty('--sx', (e.clientX - r.left) + 'px'); sh.style.setProperty('--sy', (e.clientY - r.top) + 'px');
            covs.forEach(c => { const cr = c.getBoundingClientRect(); const k = gsap.utils.clamp(-1, 1, (e.clientX - (cr.left + cr.width / 2)) / 400); c.style.setProperty('--ty', (k * 10).toFixed(2) + 'deg'); }); };
          const lv = () => { sh.style.removeProperty('--sx'); sh.style.removeProperty('--sy'); covs.forEach(c => c.style.removeProperty('--ty')); };
          sh.addEventListener('pointermove', mv); sh.addEventListener('pointerleave', lv);
          cleanups.push(() => { sh.removeEventListener('pointermove', mv); sh.removeEventListener('pointerleave', lv); lv(); });
        });
        // tool cards tilt with a glare that follows the pointer
        $$('.tool').forEach(t => {
          const mv = e => { const r = t.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
            t.style.setProperty('--ry', ((x - .5) * 6).toFixed(2) + 'deg'); t.style.setProperty('--rx', ((.5 - y) * 6).toFixed(2) + 'deg'); t.style.setProperty('--gx', (x * 100) + '%'); t.style.setProperty('--gy', (y * 100) + '%'); };
          const lv = () => ['--rx', '--ry'].forEach(k => t.style.removeProperty(k));
          t.addEventListener('pointermove', mv); t.addEventListener('pointerleave', lv);
          cleanups.push(() => { t.removeEventListener('pointermove', mv); t.removeEventListener('pointerleave', lv); lv(); });
        });
      }
      // dust in the lamplight around the book (canvas sized in pixels from the stage box; pauses off-screen and under Still)
      cleanups.push(dust());
      cleanups.push(lamp());
      cleanups.push(notice());
      cleanups.push(skin());
      { let tn = null; const tt = setTimeout(() => { tn = tint(); }, 1800); cleanups.push(() => { clearTimeout(tt); if (tn) tn(); }); } { let bs = null; const bt = setTimeout(() => { bs = bookSheet(); }, 2000); cleanups.push(() => { clearTimeout(bt); if (bs) bs(); }); } cleanups.push(sealHint());
      $$('.so-art, .portals, .cinema').forEach(so => { ScrollTrigger.create({ trigger: so, start: 'top 90%', end: 'bottom 10%', onToggle: st => { if (st.isActive) root.dataset.skin = 'off'; else if (root.dataset.skin === 'off') delete root.dataset.skin; } }); });
      // when the author speaks plainly the page stops performing: the skin goes still and the words light up as they are read
      { const ab = $('.about'); if (ab) {
        ScrollTrigger.create({ trigger: ab, start: 'top 70%', end: 'bottom 30%', onToggle: st => { if (st.isActive) root.dataset.skin = 'still'; else delete root.dataset.skin; } });
        cleanups.push(() => { delete root.dataset.skin; });
        $$('.about h2, .ab-body > p:nth-of-type(-n+2), .support h2').forEach(el => { const sp = SplitText.create(el, { type: 'words' }); cleanups.push(() => sp.revert());
          gsap.fromTo(sp.words, { opacity: .55 }, { opacity: 1, ease: 'none', stagger: .08, scrollTrigger: { trigger: el, start: 'top 88%', end: 'bottom 60%', scrub: true } }); });
      } }

      // drag the cover open by hand (mouse or a sideways swipe); it springs shut when let go
      cleanups.push(peek());
      if (!fine) {
        // phones: a carousel turn. Covers and pendants turn toward the centre of their row as the thumb scrolls it,
        // the one in front sits a little larger, and the phone ticks when a row settles.
        const rows = [...$$('.shelf .books').map(ul => [ul, $$('.cov', ul), 'cov']), ...$$('.pairs').map(ul => [ul, $$('.portal', ul), 'portal'])];
        rows.forEach(([ul, items, kind]) => {
          let raf = 0;
          const turn = () => {
            raf = 0; const r = ul.getBoundingClientRect(), mid = r.left + (kind === 'cov' ? r.width * .25 : r.width * .45);
            items.forEach(el => { const b = el.getBoundingClientRect(), k = gsap.utils.clamp(-1, 1, (b.left + b.width / 2 - mid) / (r.width * .6));
              if (kind === 'cov') { el.style.setProperty('--ty', (k * -22).toFixed(2) + 'deg'); el.style.setProperty('--cs', (1 - Math.abs(k) * .08).toFixed(3)); }
              else el.style.setProperty('--ps', (1 - Math.abs(k) * .07).toFixed(3)); });
          };
          const on = () => { if (!raf) raf = requestAnimationFrame(turn); };
          ul.addEventListener('scroll', on, { passive: true }); turn();
          const settle = () => { buzz(4); snd.play('tick'); };
          if (kind === 'portal') ul.addEventListener('scrollend', settle);
          cleanups.push(() => { ul.removeEventListener('scroll', on); ul.removeEventListener('scrollend', settle); items.forEach(el => ['--ty', '--cs', '--ps'].forEach(v => el.style.removeProperty(v))); });
        });
        // tools: a band of light crosses each card as it passes through the screen, and the card settles flat
        $$('.tool').forEach(t => {
          gsap.fromTo(t, { '--gx': '0%', '--go': 0 }, { '--gx': '100%', ease: 'none', scrollTrigger: { trigger: t, start: 'top 90%', end: 'bottom 20%', scrub: .4,
            onUpdate: st => t.style.setProperty('--go', (Math.sin(st.progress * Math.PI) * .9).toFixed(3)) } });
          gsap.fromTo(t, { '--rx': '8deg' }, { '--rx': '0deg', ease: 'none', scrollTrigger: { trigger: t, start: 'top 95%', end: 'top 60%', scrub: .4 } });
        });
      }
      // The Press stamps down; The Casting pours and its figure rises
      const [sealIco, castIco] = $$('.mk .mk-ico');
      ScrollTrigger.create({ trigger: '.making', start: 'top 85%', once: true, onEnter: () => {
        if (sealIco) gsap.timeline().fromTo(sealIco, { scale: 1.6, rotation: -25, opacity: 0 }, { scale: .88, rotation: 0, opacity: 1, duration: .35, ease: 'power3.in' }).to(sealIco, { scale: 1, duration: .5, ease: 'elastic.out(1,.4)' }).add(() => buzz(6), '<');
        if (castIco) { const ps = $$('path', castIco); gsap.fromTo(ps, { drawSVG: '0%' }, { drawSVG: '100%', duration: .9, stagger: .15, ease: 'power2.inOut', delay: .2 }); }
      } });
      cleanups.push(flight());
      // page turn: Tools and the support panel arrive with a diagonal edge sweeping down, like a turning page (clip-path, once per section)
      if (matchMedia('(min-width: 901px)').matches) $$('#tools, #support').forEach(sec => gsap.fromTo(sec, { clipPath: 'polygon(0% 0%, 100% 0%, 100% 0%, 0% 35%)' }, { clipPath: 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 135%)', ease: 'none',
        scrollTrigger: { trigger: sec, start: 'top 95%', end: 'top 25%', scrub: .4, onLeave: () => gsap.set(sec, { clipPath: 'none' }), onEnterBack: () => {} } }));
      // section titles rise line by line into a mask as they arrive (once), on every screen
      $$('.sec-head h2, .workshop h3, .support h2').forEach(h => {
        const sp = SplitText.create(h, { type: 'lines', mask: 'lines', aria: 'none' });
        gsap.from(sp.lines, { yPercent: 105, duration: .9, stagger: .1, ease: 'expo.out', scrollTrigger: { trigger: h, start: 'top 88%', once: true }, onComplete: () => sp.revert() });
        cleanups.push(() => sp.revert());
      });
      if (fine) {
        // chips lean toward the pointer
        $$('.chip').forEach(c => {
          const mx = gsap.quickTo(c, '--mx', { duration: .4, ease: 'power3.out', unit: 'px' }), my = gsap.quickTo(c, '--my', { duration: .4, ease: 'power3.out', unit: 'px' });
          const mv = e => { const r = c.getBoundingClientRect(); mx((e.clientX - r.left - r.width / 2) * .22); my((e.clientY - r.top - r.height / 2) * .3); };
          const lv = () => { mx(0); my(0); };
          c.addEventListener('pointermove', mv); c.addEventListener('pointerleave', lv);
          cleanups.push(() => { c.removeEventListener('pointermove', mv); c.removeEventListener('pointerleave', lv); c.style.removeProperty('--mx'); c.style.removeProperty('--my'); });
        });
      } else if ('DeviceOrientationEvent' in window && typeof DeviceOrientationEvent.requestPermission !== 'function') {
        // phones that allow it without asking (Android): tilting the phone tilts the book
        const gy = gsap.quickTo('.book-tilt', 'rotationY', { duration: .9, ease: 'power3.out' }), gx = gsap.quickTo('.book-tilt', 'rotationX', { duration: .9, ease: 'power3.out' });
        let live = false; const t0 = setTimeout(() => { live = true; }, 3000);
        const or = e => { if (!live || e.gamma == null) return; gy(gsap.utils.clamp(-14, 14, e.gamma * .5)); gx(gsap.utils.clamp(-8, 8, (e.beta - 45) * -.2)); };
        addEventListener('deviceorientation', or);
        cleanups.push(() => { clearTimeout(t0); removeEventListener('deviceorientation', or); });
      }
      if (fine) {
        // desktop: a ring follows the pointer, grows over anything you can press, and turns green in the dark
        const cur = document.createElement('div'); cur.className = 'cur'; cur.setAttribute('aria-hidden', 'true'); document.body.appendChild(cur);
        const cx = gsap.quickTo(cur, 'x', { duration: .2, ease: 'power3.out' }), cy = gsap.quickTo(cur, 'y', { duration: .2, ease: 'power3.out' });
        const cm = e => { cur.classList.add('is-on'); cx(e.clientX); cy(e.clientY); cur.classList.toggle('is-big', !!(e.target.closest && e.target.closest('a,button,.portal,.book3d'))); cur.classList.toggle('is-night', !!(e.target.closest && e.target.closest('[data-night]'))); };
        const cl = () => cur.classList.remove('is-on');
        addEventListener('pointermove', cm); document.addEventListener('pointerleave', cl);
        cleanups.push(() => { removeEventListener('pointermove', cm); document.removeEventListener('pointerleave', cl); cur.remove(); });
        const tx = gsap.quickTo('.book-tilt', 'rotationY', { duration: .8, ease: 'power3.out' }), face = $('#hero-face'), hero = $('.hero');
        const fx = gsap.quickTo('.floor', 'x', { duration: .8, ease: 'power3.out' });
        const onMove = e => { const k = e.clientX / innerWidth; face.style.setProperty('--sheen', (100 - k * 100) + '%'); tx((k - .5) * 10); fx((k - .5) * -24); };
        hero.addEventListener('pointermove', onMove); cleanups.push(() => hero.removeEventListener('pointermove', onMove));
      }
    }
    if (!CSS.supports('animation-timeline: scroll()')) gsap.fromTo('.progress i', { scaleX: 0 }, { scaleX: 1, ease: 'none', scrollTrigger: { trigger: document.documentElement, start: 'top top', end: 'bottom bottom', scrub: .3 } });
    ScrollTrigger.create({ start: 200, end: 'max', onToggle: st => top.classList.toggle('is-compact', st.isActive) });
    $$('.shelf .rule path').forEach(pth => gsap.fromTo(pth, { drawSVG: '0%' }, { drawSVG: '100%', ease: 'none', scrollTrigger: { trigger: pth.closest('.shelf'), start: 'top 85%', end: 'top 55%', scrub: .5 } }));
    gsap.fromTo('.tool .roots path', { drawSVG: '0%' }, { drawSVG: '100%', stagger: .08, ease: 'none', scrollTrigger: { trigger: '.tool-shadowroot', start: 'top 85%', end: 'bottom 60%', scrub: .5 } });
    // the guide's cover lifts like a page as it arrives; the signature writes itself across as the footer comes up
    gsap.fromTo('.card.guide img', { rotateX: 14, transformPerspective: 900 }, { rotateX: 0, ease: 'none', scrollTrigger: { trigger: '.card.guide', start: 'top 95%', end: 'top 45%', scrub: .5 } });
    gsap.fromTo('.sig', { '--sig': '100%' }, { '--sig': '0%', ease: 'none', scrollTrigger: { trigger: 'footer', start: 'top 95%', end: 'top 50%', scrub: .5 } });
    gsap.to('.motif', { rotation: 360, ease: 'none', scrollTrigger: { trigger: document.documentElement, start: 'top top', end: 'bottom bottom', scrub: 1 } });
    const ls = SplitText.create('.lede', { type: 'words', aria: 'none' });
    gsap.fromTo(ls.words, { '--lit': 0 }, { '--lit': 1, stagger: .1, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top 60%', end: '30% top', scrub: .5 } });
    gsap.to('.ribbon-track', { xPercent: -45, ease: 'none', scrollTrigger: { trigger: document.body, start: 'top top', end: () => '+=' + innerHeight * 1.6, scrub: .8 } });
    // the spine catches more light as the book turns toward the reader
    gsap.fromTo('.book3d', { rotateY: -30, rotateX: 7, rotateZ: -3, '--spl': .75 }, { rotateY: -8, rotateX: 2, rotateZ: 0, '--spl': 1.25, ease: 'none', immediateRender: false,
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 } });
    gsap.fromTo('#hero-face', { rotateY: 0, '--sheen': '100%' }, { rotateY: -42, '--sheen': '0%', ease: 'none', immediateRender: false,
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom 30%', scrub: .6, onUpdate: st => book.classList.toggle('is-open', st.progress > .02) } });
    gsap.fromTo('.glowline', { opacity: .82 }, { opacity: 1, ease: 'none', scrollTrigger: { trigger: '.threshold', start: 'top 80%', end: 'center center', scrub: true } });
    {
      const th = $('.threshold'), burn = $('.threshold .burn'), gl = $('.glowline'), lit = $('.threshold .lit');
      // stars of phosphor: six layers of tiny dots (plain CSS backgrounds), each layer comes out as the dark deepens
      const layers = Array.from({ length: 6 }, (_, k) => {
        // a small tile of dots repeated; each layer has its own tile size so the repeat never lines up
        const i = document.createElement('i'), n = 4, dots = [], tw = 260 + k * 47, thh = 210 + k * 39;
        for (let d = 0; d < n; d++) { const r = (.6 + Math.random() * 1.1).toFixed(1); dots.push(`radial-gradient(circle at ${Math.round(Math.random() * 100)}% ${Math.round(Math.random() * 100)}%,#86ecd2cc 0 ${r}px,#0000 ${(+r + .8).toFixed(1)}px)`); }
        i.style.backgroundImage = dots.join(','); i.style.backgroundSize = `${tw}px ${thh}px`; $('.threshold .stars').appendChild(i); return { i, t: .12 + k * .13 };
      });
      const drawStars = p => layers.forEach(L => { L.i.style.opacity = gsap.utils.clamp(0, 1, (p - L.t) * 5).toFixed(3); });
      ScrollTrigger.create({ trigger: th, start: 'top 85%', end: 'bottom 70%', scrub: true, onUpdate: st => {
        const p = st.progress;
        burn.style.setProperty('--b', (130 - p * 145).toFixed(1));
        gl.style.setProperty('--gl', p.toFixed(3));
        lit.style.color = `rgb(${Math.round(236 - p * 60)},${Math.round(226 - p * 58)},${Math.round(207 - p * 54)})`;
        drawStars(p);
      }, onRefresh: st => drawStars(st.progress) });
    }
    firstBuild = false;
    return () => cleanups.forEach(f => f());
  });
  rebuild = () => { mm.revert(); mm = gsap.matchMedia(); build(); };
  requestAnimationFrame(() => setTimeout(build, 0));   // the first paint (headline, doors, dock) never waits for the scroll choreography

  /* ---------- v20: Atmosphere, Calm, dock, library filter, seal sheet, cinema, sheen (nothing saved: no storage, no cookies) ---------- */
  const live = document.createElement('p'); live.className = 'vh'; live.setAttribute('role', 'status'); document.body.appendChild(live);
  const announce = t => { live.textContent = ''; setTimeout(() => { live.textContent = t; }, 40); };
  { const themes = [['obsidian', 'Obsidian', '#16110d'], ['dusk', 'Dusk', '#1b1626'], ['parchment', 'Warm Parchment', '#efe5d0']];
    const tb = $('#theme-btn'), meta = $('meta[name=theme-color]'), cs = $('meta[name=color-scheme]');
    let ti = 0;
    const paint = () => { const [id, name, c] = themes[ti]; root.dataset.theme = id; tb.setAttribute('aria-label', 'Atmosphere: ' + name); tb.title = 'Atmosphere: ' + name + '. Tap for the next one (this visit only).'; if (meta) meta.content = c; if (cs) cs.content = id === 'parchment' ? 'light' : 'dark'; };
    tb.addEventListener('click', () => { ti = (ti + 1) % themes.length; paint(); snd.play('tick'); buzz(6); announce('Atmosphere: ' + themes[ti][1]); });
    paint(); }
  { const cb = $('#calm-btn'), ct = $('#calm-top'); let was = false;
    if (ct) { ct.addEventListener('click', () => cb.click()); new MutationObserver(() => ct.setAttribute('aria-pressed', cb.getAttribute('aria-pressed'))).observe(cb, { attributes: true, attributeFilter: ['aria-pressed'] }); }
    cb.addEventListener('click', () => { const on = cb.getAttribute('aria-pressed') !== 'true'; cb.setAttribute('aria-pressed', String(on)); root.toggleAttribute('data-calm', on);
      if (on) { was = still; setStill(true); } else setStill(was);
      announce(on ? 'Calm mode on' : 'Calm mode off'); buzz(6); }); }
  // keep the dock and seal out of the way of the phone keyboard
  { const inputs = 'input:not([type=hidden]),textarea,select';
    const kb = () => root.classList.toggle('kb-up', !!(document.activeElement && document.activeElement.matches && document.activeElement.matches(inputs)) || (window.visualViewport && visualViewport.height < innerHeight * .78));
    addEventListener('focusin', kb); addEventListener('focusout', () => setTimeout(kb, 60)); if (window.visualViewport) visualViewport.addEventListener('resize', kb); }
  // library: one sideways reel with every book, a shelf filter, search, and a full description beside the cover of the book you choose.
  { const strip = $('#cat-strip'), pill = $('.seg-pill', strip), q = $('#lib-q'), st = $('#lib-status'), track = $('#reel-track'), lis = $$('li', track), detail = $('#detail'), arts = $$('.dt', detail),
      bar = $('.reel-prog i'), prev = $('.reel-nav.prev'), next = $('.reel-nav.next'), hint = $('#reel-count'), total = lis.length;
    let cat = 'all', cur = '', raf = 0, centers = [], dragged = false;
    const smooth = () => (reduce.matches || root.hasAttribute('data-calm') || still) ? 'auto' : 'smooth';
    const shown = () => lis.filter(li => !li.hidden);
    const place = () => { const b = $('.cat[aria-pressed=true]', strip); if (b) { strip.classList.add('ready'); pill.style.setProperty('--x', b.offsetLeft + 'px'); pill.style.setProperty('--w', b.offsetWidth + 'px'); } };
    const measure = () => { centers = lis.map(li => li.hidden ? 1e9 : li.offsetLeft + li.offsetWidth / 2); };
    // coverflow: the book in the middle faces you, the ones either side turn away a little (transforms only, once per frame)
    const tilt = () => { raf = 0; const w = track.clientWidth, sl = track.scrollLeft, max = track.scrollWidth - w, flat = reduce.matches || root.hasAttribute('data-calm') || still;
      lis.forEach((li, i) => { if (li.hidden) return; const k = Math.max(-1, Math.min(1, (centers[i] - sl - w / 2) / (w * .5)));
        li.style.setProperty('--ry', flat ? '0deg' : (k * -14).toFixed(1) + 'deg'); li.style.setProperty('--sc', flat ? '1' : (1 - Math.abs(k) * .08).toFixed(3)); });
      const vis = max > 0 ? w / track.scrollWidth : 1; bar.style.width = (vis * 100).toFixed(1) + '%'; bar.style.transform = 'translateX(' + (max > 0 ? sl / max * (1 / vis - 1) * 100 : 0).toFixed(1) + '%)';
      prev.disabled = sl < 4; next.disabled = max <= 0 || sl > max - 4; };
    const queue = () => { if (!raf) raf = requestAnimationFrame(tilt); };
    track.addEventListener('scroll', queue, { passive: true });
    const refresh = () => { measure(); place(); tilt(); }; addEventListener('resize', refresh); if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
    const page = dir => track.scrollBy({ left: dir * Math.max(240, track.clientWidth * .8), behavior: smooth() });
    const nudge = dir => { if (reduce.matches || root.hasAttribute('data-calm') || still || !track.animate) return; track.animate([{ translate: '0 0' }, { translate: (dir * -10) + 'px 0', offset: .4 }, { translate: '0 0' }], { duration: 320, easing: 'cubic-bezier(.23,1,.32,1)' }); };
    prev.addEventListener('click', () => page(-1)); next.addEventListener('click', () => page(1));
    // keyboard against either end: a small elastic nudge instead of a dead stop
    track.addEventListener('keydown', e => { if (e.key === 'ArrowLeft' && track.scrollLeft < 4) nudge(-1); else if (e.key === 'ArrowRight' && track.scrollLeft > track.scrollWidth - track.clientWidth - 4) nudge(1); });
    // dragging with a mouse (touch and trackpads already scroll sideways natively)
    track.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button) return; const x0 = e.clientX, l0 = track.scrollLeft; dragged = false;
      const mv = m => { const dx = m.clientX - x0; if (!dragged && Math.abs(dx) > 5) { dragged = true; track.classList.add('is-drag'); } if (dragged) track.scrollLeft = l0 - dx; };
      const up = () => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); track.classList.remove('is-drag'); setTimeout(() => { dragged = false; }, 0); };
      addEventListener('pointermove', mv); addEventListener('pointerup', up); addEventListener('pointercancel', up); });
    track.addEventListener('dragstart', e => e.preventDefault());
    track.addEventListener('keydown', e => { const keys = { ArrowRight: 1, ArrowLeft: -1, Home: -9, End: 9 }; if (!(e.key in keys)) return; const links = shown().map(li => $('a', li)), i = links.indexOf(document.activeElement); if (i < 0) return;
      e.preventDefault(); const n = Math.abs(keys[e.key]) === 9 ? (keys[e.key] > 0 ? links.length - 1 : 0) : Math.max(0, Math.min(links.length - 1, i + keys[e.key])); links[n].focus({ preventScroll: true }); links[n].closest('li').scrollIntoView({ inline: 'center', block: 'nearest', behavior: smooth() }); });
    // choose a book: its panel opens below the reel
    const setSel = slug => { cur = slug; lis.forEach(li => { const on = li.dataset.slug === slug; li.classList.toggle('is-sel', on); $('a', li).setAttribute('aria-expanded', String(on)); }); };
    // the text of a panel rises in line by line (each element waits its turn through --d)
    const rise = art => { let i = 0; $$('.dt-eyebrow,h3,.dt-hook,.dt-about p,.dt-k,.dt-gets li,.dt-for,.dt-act', art).forEach(el => el.style.setProperty('--d', i++)); art.classList.add('is-in'); };
    const prime = li => { const b = bookBy[li.dataset.slug]; if (b && !li._p) { li._p = 1; new Image().src = b.imgLg; } };   // fetch the large cover while the pointer is still on its way
    track.addEventListener('pointerover', e => { const li = e.target.closest('li'); if (li) prime(li); }); track.addEventListener('focusin', e => { const li = e.target.closest('li'); if (li) prime(li); });
    // pulling a book off the shelf: its cover lifts out of the reel, turns a little in the air and lands where the panel's cover sits, while the page scrolls to meet it
    const open = (slug, go, from) => { const art = $('#dt-' + slug, detail), li = lis.find(x => x.dataset.slug === slug); if (!art || !li) return;
      if (li.hidden) { setCat('all'); apply(); }
      const flat = reduce.matches || root.hasAttribute('data-calm') || still, srcImg = $('.cov img', li), r0 = srcImg.getBoundingClientRect(), dst = $('.dt-cov img', art), fly = !!(go && from && !flat && r0.width && !art.dataset.flying);
      arts.forEach(x => { x.hidden = x !== art; x.classList.remove('is-in', 'is-flying'); });
      art.style.setProperty('--hue', getComputedStyle($('a', li)).getPropertyValue('--hue') || '#c9a24a'); dst.loading = 'eager';
      detail.inert = false; detail.removeAttribute('aria-hidden'); setSel(slug); root.dataset.skin = 'still';
      if (fly) detail.style.transition = 'none'; detail.classList.add('is-open');
      const head = $('.top') ? $('.top').offsetHeight : 64, target = Math.max(0, detail.getBoundingClientRect().top + scrollY - head - 12);
      track.scrollTo({ left: li.offsetLeft + li.offsetWidth / 2 - track.clientWidth / 2, behavior: smooth() });
      if (go) scrollTo({ top: target, behavior: smooth() });
      if (!fly) { rise(art); if (go) setTimeout(() => { const h = $('h3', art); h.tabIndex = -1; h.focus({ preventScroll: true }); }, 400); return; }
      const rr = dst.getBoundingClientRect(), r1 = { left: rr.left, top: rr.top + scrollY - target, width: rr.width, height: rr.height };
      const cl = srcImg.cloneNode(); cl.removeAttribute('loading'); cl.removeAttribute('id'); cl.className = 'dt-flyer'; cl.alt = '';
      Object.assign(cl.style, { left: r1.left + 'px', top: r1.top + 'px', width: r1.width + 'px', height: r1.height + 'px' }); document.body.appendChild(cl); art.classList.add('is-flying'); art.dataset.flying = '1';
      const dx = (r0.left + r0.width / 2) - (r1.left + r1.width / 2), dy = (r0.top + r0.height / 2) - (r1.top + r1.height / 2), sx = r0.width / r1.width, sy = r0.height / r1.height, L = (a, b, t) => a + (b - a) * t;
      const anim = cl.animate([
        { transform: `translate(${dx}px,${dy}px) scale(${sx},${sy})`, offset: 0, easing: 'cubic-bezier(.3,0,.2,1)' },
        { transform: `translate(${dx * .55}px,${dy * .55 - 36}px) rotate(-4deg) scale(${L(sx, 1, .45) * 1.07},${L(sy, 1, .45) * 1.07})`, offset: .38, easing: 'cubic-bezier(.2,.7,.2,1)' },
        { transform: 'translate(0,0) rotate(0deg) scale(1,1)', offset: 1 }], { duration: 820, fill: 'forwards' });
      const rt = setTimeout(() => rise(art), 430);
      const done = () => { clearTimeout(rt); cl.remove(); delete art.dataset.flying; art.classList.remove('is-flying'); if (!art.classList.contains('is-in')) rise(art); detail.style.transition = ''; const h = $('h3', art); h.tabIndex = -1; h.focus({ preventScroll: true }); };
      anim.finished.then(done, done); };
    const out = (art, cb) => { const flat = reduce.matches || root.hasAttribute('data-calm') || still; if (flat || !art || art.hidden || !art.animate) return cb();
      art.animate([{ opacity: 1, transform: 'none' }, { opacity: 0, transform: 'translateY(10px) scale(.985)' }], { duration: 160, easing: 'cubic-bezier(.4,0,1,1)' }).finished.then(cb, cb); };
    const shut = back => { out(arts.find(a => !a.hidden), () => shut0(back)); };
    const shut0 = back => { detail.classList.remove('is-open'); if (root.dataset.skin === 'still') delete root.dataset.skin; detail.inert = true; detail.setAttribute('aria-hidden', 'true'); const was = cur; setSel(''); arts.forEach(a => { a.hidden = true; });
      if (back) { const li = lis.find(x => x.dataset.slug === was); scrollTo({ top: track.getBoundingClientRect().top + scrollY - ($('.top') ? $('.top').offsetHeight : 64) - 24, behavior: smooth() }); if (li) $('a', li).focus({ preventScroll: true }); } };
    track.addEventListener('click', e => { const a = e.target.closest('a.bk'); if (!a) return; if (dragged) { e.preventDefault(); return; } if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault(); open(a.closest('li').dataset.slug, true, true); snd.play('tick'); buzz(6); });
    detail.addEventListener('click', e => { if (e.target.closest('.dt-x')) shut(true); else if (e.target.closest('.dt-next')) { const v = shown(), i = v.findIndex(li => li.dataset.slug === cur); if (v.length) out(arts.find(a => !a.hidden), () => open(v[(i + 1) % v.length].dataset.slug, false)); } });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && cur && detail.contains(document.activeElement)) { e.preventDefault(); shut(true); } });
    if (matchMedia('(hover:hover) and (pointer:fine)').matches) { let f = 0, tgt = null, px = 0, py = 0;
      const set = () => { f = 0; if (!tgt) return; const r = tgt.getBoundingClientRect(); tgt.style.setProperty('--ry', (((px - r.left) / r.width - .5) * 14).toFixed(2) + 'deg'); tgt.style.setProperty('--rx', ((.5 - (py - r.top) / r.height) * 10).toFixed(2) + 'deg'); tgt.style.setProperty('--gx', ((px - r.left) / r.width * 100).toFixed(1) + '%'); tgt.style.setProperty('--gy', ((py - r.top) / r.height * 100).toFixed(1) + '%'); };
      detail.addEventListener('pointermove', e => { if (reduce.matches || root.hasAttribute('data-calm') || still) return; const c = e.target.closest('.dt-cov'); if (tgt && tgt !== c) { tgt.style.removeProperty('--rx'); tgt.style.removeProperty('--ry'); } tgt = c; if (!c) return; px = e.clientX; py = e.clientY; if (!f) f = requestAnimationFrame(set); }, { passive: true });
      detail.addEventListener('pointerleave', () => { if (tgt) { tgt.style.removeProperty('--rx'); tgt.style.removeProperty('--ry'); tgt = null; } }); }
    // filter + search. Every book stays in the page; the filter only hides.
    const setCat = c => { cat = c; $$('.cat', strip).forEach(x => x.setAttribute('aria-pressed', String(x.dataset.cat === c))); place(); };
    function apply() { const t = q.value.trim().toLowerCase(); let n = 0;
      const flat = reduce.matches || root.hasAttribute('data-calm') || still, was = new Map(); if (!flat) shown().forEach(li => was.set(li, li.getBoundingClientRect().left));
      lis.forEach(li => { const show = (cat === 'all' || li.dataset.shelf === cat) && (!t || li.dataset.q.includes(t)); li.hidden = !show; if (show) n++; });
      root.classList.toggle('is-filtered', cat !== 'all' || !!t); measure(); track.scrollTo({ left: 0, behavior: 'auto' }); tilt();
      // the covers that stay glide to their new places; the ones that arrive rise in (the individual `translate` property, so the coverflow tilt is left alone)
      if (!flat && was.size) { let k = 0; shown().slice(0, 9).forEach(li => { const o = was.get(li), x = li.getBoundingClientRect().left; if (!li.animate) return;
          if (o != null) { if (Math.abs(o - x) > 2) li.animate([{ translate: (o - x) + 'px 0' }, { translate: '0 0' }], { duration: 360, easing: 'cubic-bezier(.32,.72,0,1)' }); }
          else li.animate([{ translate: '0 14px', opacity: 0 }, { translate: '0 0', opacity: 1 }], { duration: 320, delay: 30 * k++, easing: 'cubic-bezier(.23,1,.32,1)', fill: 'backwards' }); }); }
      if (cur && lis.find(li => li.dataset.slug === cur).hidden) shut(false);
      const msg = n ? (n === total ? total + ' books. ' : n + (n === 1 ? ' book shown. ' : ' books shown. ')) + 'Swipe, drag or use the arrows. Choose one to read about it.' : 'No book matches. Clear the search to see them all.';
      hint.textContent = msg; st.textContent = n ? n + (n === 1 ? ' book shown' : ' books shown') : msg; }
    strip.addEventListener('click', e => { const b = e.target.closest('.cat'); if (!b) return; setCat(b.dataset.cat); apply(); snd.play('tick'); });
    q.addEventListener('input', apply);
    // a link to #book-<slug> opens that book; #shelf-<id> / #door pick the shelf; the About text opens first so a #hash always lands on something visible
    const reveal = () => { const h = location.hash; if (!h || h.length < 2) return; let id; try { id = decodeURIComponent(h.slice(1)); } catch (x) { return; }
      if (id.startsWith('book-')) { open(id.slice(5), true); return; }
      if (id.startsWith('shelf-') || id === 'door') { q.value = ''; setCat(id === 'door' ? 'bigger' : id.slice(6)); apply(); }
      const el = document.getElementById(id); if (!el) return; const d = el.closest('details'); if (d) d.open = true; requestAnimationFrame(() => el.scrollIntoView()); };
    addEventListener('hashchange', reveal); measure(); place(); tilt(); reveal(); }
  // seal -> phone sheet: the browser Back gesture closes it
  { const nf = $('#nf-chrome'), small = matchMedia('(max-width:767px)'); let pushed = false, closing = false;
    if (nf) { new MutationObserver(() => { const open = nf.classList.contains('nf-open');
        if (open && small.matches && !pushed) { history.pushState({ nfSheet: 1 }, ''); pushed = true; }
        if (!open && pushed && !closing) { pushed = false; if (history.state && history.state.nfSheet) history.back(); } }).observe(nf, { attributes: true, attributeFilter: ['class'] });
      addEventListener('popstate', () => { if (pushed && nf.classList.contains('nf-open')) { closing = true; pushed = false; $('.nf-close', nf).click(); closing = false; } else pushed = false; }); } }
  // specular sheen on the gold frames: pointer position written once per frame, only while a fine pointer is over one
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) { let f = 0, el = null, x = 0, y = 0;
    const set = () => { f = 0; if (el) { el.style.setProperty('--mx', x + 'px'); el.style.setProperty('--my', y + 'px'); } };
    document.addEventListener('pointermove', e => { const t = e.target.closest && e.target.closest('.bk .cov, .frame, .tool, .door-t'); if (!t || root.hasAttribute('data-calm') || root.classList.contains('is-still')) { el = null; return; }
      const r = t.getBoundingClientRect(); el = t; x = e.clientX - r.left; y = e.clientY - r.top; if (!f) f = requestAnimationFrame(set); }, { passive: true }); }
})();
