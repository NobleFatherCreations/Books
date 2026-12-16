/* THE LOOP — reading instrument. Inlined by scripts/build-loop.py.
   Everything here is in memory. No storage, no cookies, no network, no timers that nag.
   It only narrows what is shown; every chapter is already in the document as plain HTML. */
(function () {
  'use strict';
  var BOOK = /*__BOOK__*/{};
  var root = document.documentElement;
  var rule = document.getElementById('viewrule');
  var NCH = 47;
  var current = null;
  var returnPoint = null;
  var invoker = null;

  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function mq(q) { return window.matchMedia && window.matchMedia(q).matches; }
  function mvOf(n) { for (var i = 0; i < BOOK.mv.length; i++) { if (BOOK.mv[i].c.indexOf(n) > -1) return BOOK.mv[i]; } return null; }

  /* ───────── routes ───────── */
  function viewOf(hash) {
    var h = (hash || '').replace(/^#/, '');
    if (!h || h === '/') return { view: 'home' };
    var m = /^\/?c\/(\d+)$/.exec(h) || /^chapter-(\d+)$/.exec(h);
    if (m && +m[1] >= 1 && +m[1] <= NCH) return { view: 'chapter-' + (+m[1]), canon: '#chapter-' + (+m[1]) };
    if (/^\/?(card|limits|help)$/.test(h)) { var v = h.replace('/', ''); return { view: v, canon: '#' + v }; }
    if (document.getElementById(h)) return { view: ['updates', 'crisis', 'site-nav'].indexOf(h) > -1 ? null : 'home', anchor: h };
    return { view: 'home' };
  }

  function titleOf(view) {
    var m = /^chapter-(\d+)$/.exec(view);
    if (m) return BOOK.ch[m[1]].t + ' — The Loop';
    if (view === 'card') return 'The counter-card — The Loop';
    if (view === 'limits') return 'The limits of this book — The Loop';
    if (view === 'help') return 'Help, if you need it now — The Loop';
    return 'The Loop — the machine that learns you';
  }

  function coordHTML(view) {
    var m = /^chapter-(\d+)$/.exec(view);
    if (m) {
      var n = +m[1], mv = mvOf(n);
      return '<b>Chapter ' + n + '</b> · Movement ' + (mv ? mv.r : '') + ' <span class="sec" id="sec"></span>';
    }
    if (view === 'card') return '<b>Appendix A</b> · The counter-card';
    if (view === 'limits') return '<b>Appendix C</b> · Limits of this book';
    if (view === 'help') return '<b>Help</b> · If you need it now';
    return '<b>The Loop</b> · Index of forty-seven chapters';
  }

  function show(view, opts) {
    opts = opts || {};
    if (!view) return;
    rule.textContent = '[data-view="' + view + '"]{display:block}';
    var changed = view !== current;
    current = view;
    document.title = titleOf(view);
    var c = $('#coord'); if (c) c.innerHTML = coordHTML(view);
    $$('[aria-current="location"]').forEach(function (e) { e.removeAttribute('aria-current'); });
    $$('a[href="#' + view + '"]').forEach(function (e) {
      if (e.classList.contains('tile') || e.closest('.idx-list')) e.setAttribute('aria-current', 'location');
    });
    if (changed && !opts.keepScroll) window.scrollTo(0, 0);
    if (changed && !opts.initial) {
      var h = $('[data-view="' + view + '"] [data-focus]');
      if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    }
    spy();
  }

  function route(opts) {
    opts = opts || {};
    var r = viewOf(location.hash);
    if (r.canon && location.hash !== r.canon) history.replaceState(null, '', r.canon);
    var target = r.view || current || 'home';
    if (target !== current) show(target, opts);
    if (r.anchor) { var el = document.getElementById(r.anchor); if (el) el.scrollIntoView(); }
  }

  /* navigate without adding history entries */
  function go(hash, opts) {
    opts = opts || {};
    if (location.hash !== hash) history.replaceState(null, '', hash);
    route(opts);
    if (!opts.keepReturn) clearReturn();
  }

  /* ───────── return chip: back to where you were after a cross-reference ───────── */
  var ret = $('#ret'), retBtn = $('#ret-go'), retLbl = $('#ret-lbl');
  function setReturn() {
    if (!ret || !current || current === 'home') return;
    returnPoint = { view: current, y: window.pageYOffset };
    var m = /^chapter-(\d+)$/.exec(current);
    retLbl.textContent = 'Return to ' + (m ? 'chapter ' + m[1] : current === 'card' ? 'the counter-card' : current === 'limits' ? 'the limits' : 'where you were');
    ret.hidden = false;
  }
  function clearReturn() { returnPoint = null; if (ret) ret.hidden = true; }
  if (retBtn) retBtn.addEventListener('click', function () {
    var p = returnPoint; if (!p) return;
    clearReturn();
    history.replaceState(null, '', '#' + p.view);
    show(p.view, { keepScroll: true, initial: true });
    window.scrollTo(0, p.y);
    var h = $('[data-view="' + p.view + '"] [data-focus]'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
  });
  var retX = $('#ret-x'); if (retX) retX.addEventListener('click', clearReturn);

  /* ───────── scroll-spy: the section you are in (a location, not a progress measure) ───────── */
  var spyQueued = false, spyLast = null;
  function spy() {
    if (spyQueued) return;
    spyQueued = true;
    requestAnimationFrame(function () {
      spyQueued = false;
      var sec = $('#sec'); if (!sec) return;
      var m = /^chapter-(\d+)$/.exec(current || ''); if (!m) { sec.textContent = ''; spyLast = null; return; }
      var hs = $$('.body h3', document.getElementById('chapter-' + m[1]));
      var line = 56 + window.innerHeight * 0.35, label = '';
      for (var i = 0; i < hs.length; i++) { if (hs[i].getBoundingClientRect().top <= line) label = hs[i].textContent; else break; }
      if (label !== spyLast) { spyLast = label; sec.textContent = label ? '· § ' + label : ''; }
    });
  }
  window.addEventListener('scroll', spy, { passive: true });

  /* ───────── dialogs ───────── */
  var idxDlg = $('#index-dlg'), calDlg = $('#cal-dlg');
  function openDlg(dlg, btn) {
    if (!dlg.showModal) return;
    invoker = btn || document.activeElement;
    dlg.showModal();
  }
  function closeDlg(dlg) { if (dlg.open) dlg.close(); }
  [idxDlg, calDlg].forEach(function (d) {
    if (!d) return;
    d.addEventListener('close', function () {
      if (btnFor(d)) btnFor(d).setAttribute('aria-expanded', 'false');
      if (invoker && invoker.focus) invoker.focus();
    });
    d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
  });
  function btnFor(d) { return d === idxDlg ? $('#idx-btn') : $('#cal-btn'); }

  /* chapter index: grouped list + instant filter over titles, summaries and full text */
  var texts = null, built = false;
  function buildIndex() {
    if (built) return; built = true;
    var h = '';
    BOOK.mv.forEach(function (m) {
      h += '<section class="idx-group" data-mv="' + m.r + '"><h3>Movement ' + m.r + ' · ' + esc(m.t) + '</h3><ol class="idx-list">';
      m.c.forEach(function (n) {
        var c = BOOK.ch[n];
        h += '<li data-n="' + n + '"><a href="#chapter-' + n + '"><span class="n">' + pad(n) + '</span><span><span class="t">' + esc(c.t) + '</span><span class="snip" hidden></span></span></a></li>';
      });
      h += '</ol></section>';
    });
    h += '<section class="idx-group" data-mv="app"><h3>In the book</h3><ol class="idx-list">' +
      '<li data-app="card"><a href="#card"><span class="n">A</span><span class="t">The counter-card</span></a></li>' +
      '<li data-app="limits"><a href="#limits"><span class="n">C</span><span class="t">The limits of this book</span></a></li>' +
      '<li data-app="help"><a href="#help"><span class="n">?</span><span class="t">Help, if you need it now</span></a></li></ol></section>';
    h += '<section class="idx-group idx-site" data-mv="site"><h3>Noble Father Creations</h3><ol class="idx-list">' +
      BOOK.site.map(function (s) {
        var ext = /^https?:|^\//.test(s[1]);
        return '<li><a href="' + s[1] + '"' + (ext ? ' rel="noopener noreferrer"' : '') + '><span class="t">' + esc(s[0]) + '</span></a></li>';
      }).join('') + '</ol></section>';
    $('#idx-groups').innerHTML = h;
  }
  function fullText() {
    if (texts) return texts; texts = {};
    for (var n = 1; n <= NCH; n++) {
      var b = $('#chapter-' + n + ' .body'); texts[n] = b ? b.textContent.replace(/\s+/g, ' ') : '';
    }
    return texts;
  }
  function filter() {
    var q = $('#idx-q').value.trim().toLowerCase(), any = 0;
    var li = $$('#idx-groups li[data-n]');
    li.forEach(function (el) {
      var n = +el.getAttribute('data-n'), c = BOOK.ch[n], snip = $('.snip', el), hit = !q, why = '';
      if (q) {
        var hay = (c.t + ' ' + c.d + ' ' + (c.dec || []).map(function (d) { return d[1]; }).join(' ')).toLowerCase();
        if (hay.indexOf(q) > -1) hit = true;
        else if (q.length > 2) {
          var i = fullText()[n].toLowerCase().indexOf(q);
          if (i > -1) {
            hit = true; var t = fullText()[n];
            var a = Math.max(0, i - 48), b = Math.min(t.length, i + q.length + 72);
            why = (a ? '…' : '') + esc(t.slice(a, i)) + '<mark>' + esc(t.slice(i, i + q.length)) + '</mark>' + esc(t.slice(i + q.length, b)) + (b < t.length ? '…' : '');
          }
        }
      }
      el.hidden = !hit; if (hit) any++;
      if (why) { snip.innerHTML = why; snip.hidden = false; } else { snip.hidden = true; snip.textContent = ''; }
    });
    $$('#idx-groups .idx-group').forEach(function (g) {
      var k = g.getAttribute('data-mv');
      if (k === 'app' || k === 'site') { g.hidden = !!q; return; }
      g.hidden = !$$('li:not([hidden])', g).length;
    });
    $('#idx-empty').hidden = !!any || !q;
    $('#idx-status').textContent = q ? (any + (any === 1 ? ' chapter matches' : ' chapters match')) : '';
  }
  var idxQueued = false;
  $('#idx-q').addEventListener('input', function () { if (idxQueued) return; idxQueued = true; requestAnimationFrame(function () { idxQueued = false; filter(); }); });
  $('#idx-btn').addEventListener('click', function () {
    buildIndex();
    $('#idx-q').value = ''; filter();
    $$('#idx-groups a[aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); });
    var cur = $('#idx-groups a[href="#' + current + '"]'); if (cur) cur.setAttribute('aria-current', 'location');
    this.setAttribute('aria-expanded', 'true');
    openDlg(idxDlg, this);
    if (mq('(pointer:fine)')) $('#idx-q').focus();
    if (cur) cur.scrollIntoView({ block: 'center' });
  });
  $('#idx-close').addEventListener('click', function () { closeDlg(idxDlg); });
  $('#idx-groups').addEventListener('click', function (e) {
    var a = e.target.closest('a'); if (!a) return;
    var href = a.getAttribute('href');
    if (href.charAt(0) !== '#') return;
    e.preventDefault(); invoker = null; closeDlg(idxDlg); go(href);
  });

  /* ───────── calibrate: surface, scale, calm — nothing persists ───────── */
  function pressed(group, val) { $$('#' + group + ' button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === val)); }); }
  function setSurface(v) { root.setAttribute('data-surface', v); pressed('cal-surface', v); var t = $('meta[name="theme-color"]'); if (t) t.setAttribute('content', v === 'paper' ? '#F4EFE4' : '#0B0E12'); }
  function setScale(v) { root.setAttribute('data-scale', v); pressed('cal-scale', v); }
  var osCalm = mq('(prefers-reduced-motion: reduce)');
  function setCalm(v) { root.setAttribute('data-calm', v); pressed('cal-calm', v); }
  setSurface(root.getAttribute('data-surface') || 'instrument'); setScale(root.getAttribute('data-scale') || 'standard'); setCalm(osCalm ? 'on' : 'off');
  if (osCalm) { var off = $('#cal-calm [data-v="off"]'); off.disabled = true; $('#cal-calm-note').hidden = false; }
  $('#cal-btn').addEventListener('click', function () { this.setAttribute('aria-expanded', 'true'); openDlg(calDlg, this); });
  $('#cal-close').addEventListener('click', function () { closeDlg(calDlg); });
  $('#cal-surface').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) setSurface(b.getAttribute('data-v')); });
  $('#cal-scale').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) { setScale(b.getAttribute('data-v')); spy(); } });
  $('#cal-calm').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b && !b.disabled) setCalm(b.getAttribute('data-v')); });

  /* ───────── peek: inspect a cross-referenced chapter without losing your place ───────── */
  var peek = $('#peek');
  function peekOpen(a, n) {
    var c = BOOK.ch[n], mv = mvOf(n);
    var dec = (c.dec || []).map(function (d) {
      return '<a href="https://noblefathercreations.com/playbook/' + d[0] + '" rel="noopener noreferrer">' + esc(d[1]) + '</a>';
    }).join(' · ');
    peek.innerHTML = '<p class="k">Chapter ' + n + ' · Movement ' + (mv ? mv.r : '') + ' · ' + c.m + ' min</p>' +
      '<h2 id="peek-t">' + esc(c.t) + '</h2><p class="d">' + esc(c.d) + '</p>' +
      (dec ? '<p class="dec">In the Pattern Decoder: ' + dec + '</p>' : '') +
      '<div class="acts"><button type="button" class="ctl" data-open="' + n + '">Open chapter ' + n + '</button>' +
      '<button type="button" class="ctl" data-stay>Stay here</button></div>';
    peek.setAttribute('aria-labelledby', 'peek-t');
    peek.setAttribute('role', 'dialog');
    invoker = a;
    peek.showPopover();
    if (window.innerWidth >= 700) {
      var r = a.getBoundingClientRect(), w = peek.offsetWidth, h = peek.offsetHeight;
      var left = Math.min(Math.max(12, r.left), window.innerWidth - w - 12);
      var top = r.bottom + 8; if (top + h > window.innerHeight - 12) top = Math.max(12, r.top - h - 8);
      peek.style.left = left + 'px'; peek.style.top = top + 'px';
    } else { peek.style.left = ''; peek.style.top = ''; }
    var f = $('[data-open]', peek); if (f) f.focus();
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('#peek button');
    if (b) {
      if (b.hasAttribute('data-stay')) { peek.hidePopover(); return; }
      var n = b.getAttribute('data-open');
      if (n) { setReturn(); invoker = null; peek.hidePopover(); go('#chapter-' + n, { keepReturn: true }); }
      return;
    }
    var a = e.target.closest('a[href^="#"]');
    if (!a || e.defaultPrevented || e.button) return;
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    var href = a.getAttribute('href');
    if (href === '#') return;
    var r = viewOf(href);
    if (a.closest('#idx-groups')) return;                      /* handled by the index */
    e.preventDefault();
    var m = /^#chapter-(\d+)$/.exec(href);
    if (m && a.closest('.body') && peek && peek.showPopover) { peekOpen(a, +m[1]); return; }
    if (!r.view && r.anchor) { var el = document.getElementById(r.anchor); if (el) el.scrollIntoView(); return; }
    if (a.closest('.body') && r.view && r.view !== 'home') setReturn(); else clearReturn();
    go(href, { keepReturn: true });
    if (r.view === 'home' && r.anchor === undefined) clearReturn();
  });

  /* ───────── leave now: Esc or the button; replace() so Back cannot return ───────── */
  function leave() {
    try { root.style.visibility = 'hidden'; } catch (x) { /* nothing to do */ }
    window.location.replace('https://google.com');
  }
  $$('[data-leave]').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); leave(); }); });
  function overlayOpen() {
    if ($('dialog[open]')) return true;
    try { if (peek && peek.matches(':popover-open')) return true; } catch (x) { /* popover unsupported */ }
    return false;
  }
  document.addEventListener('keydown', function (e) {
    if (e.isComposing || e.repeat) return;
    if (e.key === 'Escape') { if (!overlayOpen()) leave(); return; }
    if ((e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !e.ctrlKey && !e.metaKey && !e.altKey && !e.shiftKey) {
      var t = e.target; if (t && (/^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(t.tagName) || t.closest && t.closest('.cmp-table,dialog'))) return;
      var m = /^chapter-(\d+)$/.exec(current || ''); if (!m || overlayOpen()) return;
      var n = +m[1] + (e.key === 'ArrowRight' ? 1 : -1);
      if (BOOK.ch[n]) go('#chapter-' + n);
    }
  });

  /* ───────── disclosure: what this page can read, shown live, kept nowhere ───────── */
  function put(k, v) { var e = $('[data-d="' + k + '"]'); if (e) e.textContent = v; }
  function disclose() {
    put('win', window.innerWidth + ' × ' + window.innerHeight + ' px, ' + (window.devicePixelRatio || 1) + '×');
    put('pointer', mq('(pointer:coarse)') ? 'Touch (coarse)' : mq('(pointer:fine)') ? 'Mouse or trackpad (fine)' : 'Unknown');
    put('scheme', mq('(prefers-color-scheme: dark)') ? 'Dark' : 'Light');
    put('motion', mq('(prefers-reduced-motion: reduce)') ? 'Reduce' : 'No preference');
    put('lang', navigator.language || 'unknown');
    var tz = 'unknown'; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || tz; } catch (x) { /* ignore */ }
    put('tz', tz);
    var s = 'unreadable', row = $('[data-d="stored"]');
    try { var n = localStorage.length + sessionStorage.length + document.cookie.length; s = n === 0 ? '0 bytes written' : n + ' items found'; row.parentNode.classList.toggle('zero', n === 0); }
    catch (x) { s = 'storage is blocked by your browser'; row.parentNode.classList.add('zero'); }
    put('stored', s);
  }
  var dq = false;
  function discoverSoon() { if (dq) return; dq = true; requestAnimationFrame(function () { dq = false; disclose(); }); }
  window.addEventListener('resize', discoverSoon);
  ['(pointer:coarse)', '(prefers-color-scheme: dark)', '(prefers-reduced-motion: reduce)'].forEach(function (q) {
    var m = window.matchMedia(q); if (m.addEventListener) m.addEventListener('change', discoverSoon);
  });
  disclose();

  /* ───────── reticle: pointer devices only, never on touch, never in Calm ───────── */
  var obj = $('.cover-obj'), ret2 = $('.reticle');
  if (obj && ret2 && mq('(hover:hover) and (pointer:fine)')) {
    var raf = 0, px = 0, py = 0, out = $('output', ret2);
    obj.addEventListener('pointermove', function (e) {
      if (root.getAttribute('data-calm') === 'on') return;
      var r = obj.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top;
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = 0; ret2.style.transform = 'translate(' + px + 'px,' + py + 'px)';
        out.value = 'x ' + (px / r.width).toFixed(2) + ' · y ' + (py / r.height).toFixed(2);
      });
    }, { passive: true });
  }

  window.addEventListener('hashchange', function () { route(); });
  window.addEventListener('beforeprint', function () { /* inactive chapters are already display:none; nothing to prepare */ });
  route({ initial: true });
  if (location.hash && /^#chapter-\d+$/.test(location.hash)) spy();
})();
