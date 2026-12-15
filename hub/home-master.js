/* Noble Father Creations homepage. Vanilla, no dependencies, nothing stored in the browser. */
(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); }, root = document.documentElement;
  var esc = function (s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); };
  /* Quick-Exit: Escape or the tap target. replace() keeps this page out of the history, so Back does not return here. */
  function leave() { window.location.replace('https://google.com'); }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') leave(); });
  $('#exit').addEventListener('click', leave);
  /* Atmospheres and Calm Mode last only for this visit. Nothing is written to the browser. */
  var sw = $$('[data-theme-set]');
  function theme(t) { root.setAttribute('data-theme', t); sw.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.themeSet === t)); }); var m = $('meta[name=theme-color]'); if (m) m.content = { obsidian: '#12100d', dusk: '#17162a', parchment: '#f2e8d4' }[t]; }
  var cur = (window.matchMedia && matchMedia('(prefers-color-scheme: light)').matches) ? 'parchment' : 'obsidian'; sw.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.themeSet === cur)); });
  sw.forEach(function (b) { b.addEventListener('click', function () { theme(b.dataset.themeSet); }); });
  var calm = $('#calm'); calm.addEventListener('click', function () { var on = !root.hasAttribute('data-calm'); on ? root.setAttribute('data-calm', '') : root.removeAttribute('data-calm'); calm.setAttribute('aria-pressed', String(on)); });
  /* The lamp follows the pointer on desktop. Off in Calm Mode and with reduced motion. */
  var lamp = $('.lamp'), still = matchMedia('(prefers-reduced-motion: reduce)').matches, raf = 0;
  if (!still && matchMedia('(pointer: fine)').matches) document.addEventListener('pointermove', function (e) { if (raf || root.hasAttribute('data-calm')) return; raf = requestAnimationFrame(function () { raf = 0; lamp.style.setProperty('--mx', (e.clientX / innerWidth * 100).toFixed(1) + '%'); lamp.style.setProperty('--my', (e.clientY / innerHeight * 100).toFixed(1) + '%'); }); });
  /* Everything below needs the data file. It loads after first paint; the page already reads and links without it. */
  fetch('/home-data.json').then(function (r) { return r.json(); }).then(function (D) {
    var by = {}; D.books.concat(D.tools).forEach(function (b) { by[b.slug] = b; });
    /* what is happening: choice, then the next step */
    var ans = $('#answer'), sits = $$('.sit');
    sits.forEach(function (b) { b.addEventListener('click', function () {
      var s = D.situations.filter(function (x) { return x.id === b.dataset.id; })[0]; sits.forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
      var l = s.books.map(function (k) { return by[k]; }).filter(Boolean); if (s.tool && by[s.tool]) l.push(by[s.tool]);
      if (!l.length) l = [{ slug: '', title: 'Browse the whole library' }];
      ans.style.animation = 'none'; void ans.offsetWidth; ans.style.animation = '';
      ans.innerHTML = (s.note ? '<p class="note">' + esc(s.note) + '</p>' : '') + '<ul>' + l.map(function (x) { return '<li><a href="' + (x.slug ? '/' + x.slug : '#library') + '">' + esc(x.title) + '</a></li>'; }).join('') + '</ul>';
    }); });
    /* pattern card */
    var c = $('#card'), last = -1;
    function draw() { var n; do { n = Math.floor(Math.random() * D.cards.length); } while (n === last && D.cards.length > 1); last = n; var k = D.cards[n];
      $('.cat', c).textContent = D.cats[k[1]]; $('.ct', c).textContent = k[0]; $('.ground', c).textContent = k[3]; $('.more', c).href = '/playbook/' + k[2]; $('.step', c).open = false;
      c.classList.remove('swap'); void c.offsetWidth; c.classList.add('swap'); }
    $('#draw').addEventListener('click', draw); draw();
    /* constellation: precomputed layout, no physics. Tap anywhere; the nearest star answers. */
    var G = D.graph, svg = $('#map'), NS = 'http://www.w3.org/2000/svg', pad = 90, xs = G.nodes.map(function (n) { return n[2]; }), ys = G.nodes.map(function (n) { return n[3]; });
    var x0 = Math.min.apply(0, xs) - pad, y0 = Math.min.apply(0, ys) - pad, w = Math.max.apply(0, xs) - x0 + pad, h = Math.max.apply(0, ys) - y0 + pad, at = {};
    svg.setAttribute('viewBox', x0 + ' ' + y0 + ' ' + w + ' ' + h); G.nodes.forEach(function (n) { at[n[0]] = n; });
    var out = G.edges.map(function (e) { var a = at[e[0]], b = at[e[1]]; return a && b ? '<line class="edge" x1="' + a[2] + '" y1="' + a[3] + '" x2="' + b[2] + '" y2="' + b[3] + '" stroke-width="' + Math.max(1.5, Math.min(7, Math.log10(e[2] + 1) * 2)).toFixed(1) + '"/>' : ''; }).join('');
    var boxes = [];
    function fits(n, r, fs) { var bw = n[5].length * fs * 0.56, b = [n[2] + r + 8, n[3] - fs, n[2] + r + 8 + bw, n[3] + fs * 0.5]; for (var j = 0; j < boxes.length; j++) { var o = boxes[j]; if (b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]) return false; } if (b[2] > x0 + w) return false; boxes.push(b); return true; }
    out += G.nodes.map(function (n, i) { var r = n[1] ? w / 70 : w / 150, fs = w / 46, lab = n[1] && fits(n, r, fs); return '<g class="node" data-i="' + i + '"' + (n[1] ? ' tabindex="0" role="button" aria-label="' + esc(n[5]) + '"' : '') + '><circle cx="' + n[2] + '" cy="' + n[3] + '" r="' + r.toFixed(1) + '" fill="var(--c' + n[4] + ')"' + (n[1] ? '' : ' class="twinkle" style="animation-delay:' + (i % 7) * .6 + 's"') + '/>' + (lab ? '<text x="' + (n[2] + r + 8) + '" y="' + (n[3] + fs / 3) + '" font-size="' + fs.toFixed(1) + '">' + esc(n[5]) + '</text>' : '') + '</g>'; }).join('');
    svg.innerHTML = out;
    var card = $('#skycard'), sel;
    function pick(n, el) { if (sel) sel.classList.remove('sel'); sel = el; if (el) el.classList.add('sel'); $('strong', card).textContent = n[5]; var linked = G.nodes.filter(function (m) { return m !== n && G.edges.some(function (e) { return (e[0] === n[0] && e[1] === m[0]) || (e[1] === n[0] && e[0] === m[0]); }); }).length;
      $('.meta', card).textContent = n[1] ? 'A volume. It shares ideas with ' + linked + ' others on this map.' : 'An idea that crosses the books. It touches ' + linked + ' on this map.'; var a = $('a', card); if (n[6]) { a.href = n[6]; a.textContent = 'Open ' + n[5]; a.hidden = false; } else a.hidden = true; card.hidden = false; }
    svg.addEventListener('click', function (e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; var q = p.matrixTransform(svg.getScreenCTM().inverse()), best = null, d = 1e9;
      G.nodes.forEach(function (n, i) { var dd = Math.hypot(n[2] - q.x, n[3] - q.y); if (dd < d) { d = dd; best = i; } }); if (d < w * 0.09) pick(G.nodes[best], svg.querySelectorAll('.node')[best]); });
    svg.addEventListener('keydown', function (e) { var g = e.target.closest && e.target.closest('.node'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); pick(G.nodes[+g.dataset.i], g); } });
    /* every project */
    $('#sites').innerHTML = D.sites.map(function (s) { return '<li><a href="' + esc(s[2].replace(/^https:\/\/noblefathercreations\.com/, '')) + '"><b>' + esc(s[0]) + '</b><span>' + esc(s[1]) + '</span></a></li>'; }).join('');
  }).catch(function () { /* the books, tools, feedback and exit all work without the data file */ });
  /* anonymous visit count, only on the real domain */
  var v = $('#nf-visits'); if (v && /(^|\.)noblefathercreations\.com$/.test(location.hostname)) fetch('/api/visits').then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { if (d && d.visits > 0) { v.textContent = d.visits.toLocaleString('en-US') + ' visits to Noble Father Creations'; v.hidden = false; } }).catch(function () {});
})();
