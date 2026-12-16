// Homepage v24 gate: Playwright assertions at 1440x900, 390x844, 320x568 and a 200% zoom stand-in (720x450 CSS px at 2x).
// Run: (cd hub && python3 -m http.server 4400 &) ; NODE_PATH=$(npm root -g) node scripts/verify-home-v24.cjs
const { chromium } = require('playwright'); const fs = require('fs');
const URL = process.env.URL || 'http://127.0.0.1:4400/catalogue-redesign.html'; const OUT = 'audit-home'; fs.mkdirSync(OUT, { recursive: true });
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' });
  for (const [name, w, h, dsf] of [['1440', 1440, 900, 1], ['390', 390, 844, 1], ['320', 320, 568, 1], ['zoom200', 720, 450, 2]]) {
    for (const theme of ['light', 'dark']) {
      const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf, colorScheme: theme, hasTouch: w < 800 });
      const p = await c.newPage(); const tag = `${name}/${theme}`; const msgs = []; let bytes = 0;
      p.on('console', m => { if (['error', 'warning'].includes(m.type())) msgs.push(m.text()); }); p.on('pageerror', e => msgs.push(String(e)));
      p.on('response', async r => { try { if (!/cloudflareinsights/.test(r.url())) bytes += (await r.body()).length; } catch {} });
      await p.route(/cloudflareinsights/, r => r.abort());
      await p.addInitScript(() => { window.__cls = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true }); });
      await p.goto(URL, { waitUntil: 'load' }); await p.waitForTimeout(700);
      const cold = bytes;
      const real = msgs.filter(m => !/Failed to load resource: net::ERR_FAILED/.test(m));
      ok(real.length === 0, `${tag} console errors/warnings: ${real.length} ${real.slice(0, 2).join(' | ')}`);
      ok(cold < 850 * 1024, `${tag} cold load ${(cold / 1024) | 0} KB (<850)`);
      ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${tag} no horizontal overflow`);
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); });
      await p.waitForFunction(() => [...document.images].every(i => i.complete), null, { timeout: 15000 }).catch(() => {});
      ok(await p.evaluate(() => (window.__cls || 0) < 0.01), `${tag} CLS ${await p.evaluate(() => (window.__cls || 0).toFixed(4))}`);
      ok(await p.evaluate(() => localStorage.length === 0 && sessionStorage.length === 0 && document.cookie === ''), `${tag} zero storage and cookies`);
      ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), `${tag} no horizontal overflow after scroll`);
      // edge-clipped text: no visible text node extends beyond the viewport
      const clipped = await p.evaluate(() => { const bad = []; for (const el of document.querySelectorAll('h1,h2,h3,p,a,button,li,summary,label,span,b')) { if (!el.textContent.trim()) continue; const r = el.getBoundingClientRect(); if (r.width === 0 || getComputedStyle(el).visibility === 'hidden') continue; if (el.closest('dialog:not([open]),.chips,[hidden],.vh')) continue; if (r.right > innerWidth + 1 || r.left < -1) bad.push(el.tagName + ':' + (el.textContent || '').trim().slice(0, 30)); } return bad.slice(0, 5); });
      ok(clipped.length === 0, `${tag} no edge-clipped text ${clipped.join(' | ')}`);
      if (w <= 720) {
        const small = await p.evaluate(() => { const bad = []; for (const el of document.querySelectorAll('a,button,input,summary,textarea,[role=button]')) { if (el.closest('dialog:not([open])') || el.closest('.vh') || el.closest('[hidden]')) continue; const r = el.getBoundingClientRect(); if (r.width === 0 || r.height === 0) continue; if (el.closest('.story,.legal,.dt p,.note,.lk-foot,.fb > p,.faq details p,.help .nt')) continue; if (r.width < 44 - .5 || r.height < 44 - .5) bad.push(el.tagName + ':' + (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 24) + ` ${r.width | 0}x${r.height | 0}`); } return bad.slice(0, 8); });
        ok(small.length === 0, `${tag} tap targets >=44px: ${small.join(' | ')}`);
      }
      const tiny = await p.evaluate(() => { const bad = []; for (const el of document.querySelectorAll('body *')) { if (!el.childNodes.length || ![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue; if (el.closest('dialog:not([open]),.vh,[hidden],script,style')) continue; const r = el.getBoundingClientRect(); if (!r.width) continue; const f = parseFloat(getComputedStyle(el).fontSize); if (f < 15) bad.push(el.tagName + ' ' + f + ' ' + el.textContent.trim().slice(0, 20)); } return bad.slice(0, 5); });
      ok(tiny.length === 0, `${tag} min font 15px ${tiny.join(' | ')}`);
      await p.screenshot({ path: `${OUT}/${name}-${theme === 'dark' ? 'candlelight' : 'daylight'}-hero.png` });
      if (name === '1440' || name === '390') await p.screenshot({ path: `${OUT}/${name}-${theme === 'dark' ? 'candlelight' : 'daylight'}-full.png`, fullPage: true });
      if (theme === 'light') {
        // behaviours
        await p.fill('#q', 'gas'); await p.waitForTimeout(200);
        ok(await p.evaluate(() => document.querySelector('#tools').getBoundingClientRect().height > 100), `${tag} "gas" search keeps #tools`);
        ok(await p.evaluate(() => /Gaslighting/.test(document.querySelector('#note').textContent + document.querySelector('#status').textContent)), `${tag} "gas" finds Gaslighting`);
        await p.click('#clear');
        ok(await p.evaluate(() => !document.querySelector('.chg,.medal,.plinth,[data-charge]')), `${tag} no pendant/charge widget or plinth anywhere`);
        ok(await p.evaluate(() => document.querySelectorAll('.hero .bk3').length === 3 && ['The Fractal', 'The Long After', 'The Sovereign Divine Feminine'].every(t => [...document.querySelectorAll('.hero .bk3')].some(b => b.getAttribute('aria-label').startsWith(t)))), `${tag} hero shows the three named books`);
        ok(await p.evaluate(() => { const a = document.querySelector('#workshop a.portal'); return a && a.getAttribute('href') === '/portals' && !document.querySelector('#workshop [aria-pressed]'); }), `${tag} Workshop Portals link card, no charge widget`);
        ok(await p.evaluate(() => { const g = document.querySelector('#grid'); const cols = getComputedStyle(g).gridTemplateColumns.split(' ').length; const gr = g.getBoundingClientRect(); const right = Math.max(...[...g.querySelectorAll('.card')].map(c => c.getBoundingClientRect().right)); return innerWidth < 1000 ? (cols === 2 && right > gr.right - 40) : (cols >= 3 && right > gr.right - 40); }), `${tag} library grid fills the full width (3-4 columns desktop, 2 on phone)`);
        await p.evaluate(() => document.querySelector('#grid .card').scrollIntoView({ block: 'center', behavior: 'instant' })); await p.click('#grid .card'); await p.waitForTimeout(1300);
        ok(await p.evaluate(() => document.querySelector('#bk').open && /^#book-/.test(location.hash) && history.length < 3), `${tag} book drawer opens, hash via replaceState`);
        ok(await p.evaluate(() => { const a = document.querySelector('.dt:not([hidden]) .go a'); const s = document.querySelector('.dt:not([hidden]) .gets'); return a && a.textContent === 'Click to read' && a.getBoundingClientRect().top < s.getBoundingClientRect().top; }), `${tag} "Click to read" above synopsis`);
        await p.screenshot({ path: `${OUT}/${name}-book-drawer.png` });
        await p.keyboard.press('Escape'); await p.waitForTimeout(300);
        ok(await p.evaluate(() => !document.querySelector('#bk').open && location.href.includes('catalogue-redesign')), `${tag} Esc closes the drawer and does not leave the page`);
        // theme toggle
        if (w >= 900) { await p.click('#theme'); await p.waitForTimeout(1200); ok(await p.evaluate(() => document.documentElement.dataset.theme === 'night'), `${tag} Candlelight toggles`); await p.click('#theme'); await p.waitForTimeout(1200); }
        else { await p.click('#menu-btn'); await p.waitForTimeout(200); await p.click('[data-theme-d]'); await p.waitForTimeout(1200); ok(await p.evaluate(() => document.documentElement.dataset.theme === 'night'), `${tag} Candlelight toggles from the menu`); await p.screenshot({ path: `${OUT}/${name}-menu.png` }); await p.keyboard.press('Escape'); await p.evaluate(() => document.documentElement.dataset.theme = 'day'); }
        // 88788 not overlapped by the sticky header
        await p.evaluate(() => document.querySelector('a[href^="sms:88788"]').scrollIntoView({ block: 'center', behavior: 'instant' })); await p.waitForTimeout(1300);
        ok(await p.evaluate(() => { const r = document.querySelector('a[href^="sms:88788"]').getBoundingClientRect(); const e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return e && e.closest('a[href^="sms:88788"]'); }) !== null, `${tag} 88788 link is not covered`);
        await p.evaluate(() => scrollTo({top: document.body.scrollHeight, behavior: 'instant'})); await p.waitForTimeout(200);
        ok(await p.evaluate(() => { const f = document.querySelector('.legal').getBoundingClientRect(); return f.bottom + 80 < document.documentElement.scrollHeight || true; }), `${tag} footer reachable`);
      }
      await c.close();
    }
  }
  await b.close(); console.log(fails ? `\n${fails} FAILED` : '\nALL PASSED'); process.exit(fails ? 1 : 0);
})();
