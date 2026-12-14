// Interaction checks on the v2 preview (serve design/atwill-v2/preview at :8766): node design/atwill-v2/interact.js
const {chromium}=require('playwright');const O='design/atwill-v2/shots/v3i/';const U='http://localhost:8766/atwill/being-managed-out.html';
(async()=>{const b=await chromium.launch();const log=(...a)=>console.log(...a);
// 1 Keep a copy by keyboard, light phone
let c=await b.newContext({viewport:{width:390,height:844}});let p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(U);const lift=p.locator('.aw-lift').first();await lift.scrollIntoViewIfNeeded();await p.evaluate(()=>scrollBy(0,-200));
await lift.focus();await p.keyboard.press('Enter');await p.waitForTimeout(900);
log('keep: expanded',await lift.getAttribute('aria-expanded'),'label',await lift.textContent());
await p.screenshot({path:O+'keep-open.png'});
// drag back closed
const bb=await lift.boundingBox();await p.mouse.move(bb.x+bb.width/2,bb.y+bb.height/2);await p.mouse.down();await p.mouse.move(bb.x+bb.width/2,bb.y+bb.height/2-300,{steps:8});await p.mouse.up();await p.waitForTimeout(900);
log('keep after push-up: expanded',await lift.getAttribute('aria-expanded'));
{const b2=await lift.boundingBox();await p.mouse.move(b2.x+b2.width/2,b2.y+b2.height/2);await p.mouse.down();await p.mouse.move(b2.x+b2.width/2,b2.y+b2.height/2+160,{steps:10});await p.screenshot({path:O+'keep-mid-drag.png'});await p.mouse.up();await p.waitForTimeout(600);
log('keep after pull-down: expanded',await lift.getAttribute('aria-expanded'));await p.screenshot({path:O+'keep-dragged-open.png'});}
// 2 first tab stop + storage
await p.goto(U);await p.keyboard.press('Tab');log('first tab:',await p.evaluate(()=>document.activeElement.className+' '+document.activeElement.textContent));
log('storage',await p.evaluate(()=>[localStorage.length,sessionStorage.length,document.cookie]));
// small targets
log('targets<44',await p.evaluate(()=>[...document.querySelectorAll('a,button,summary,input')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&(r.height<44||r.width<44)&&getComputedStyle(e).display!=='inline'}).map(e=>e.className+':'+e.textContent.trim().slice(0,20)+':'+Math.round(e.getBoundingClientRect().height)).slice(0,15)));
// 3 Discreet
await p.locator('.st-read summary').click();await p.locator('.tray [data-discreet]').click();await p.waitForTimeout(300);
log('discreet title',await p.title());await p.screenshot({path:O+'discreet.png'});await p.screenshot({path:O+'discreet-full.png',fullPage:true});
// 4 Leave
await p.locator('.bar .leave').click();await p.waitForTimeout(500);log('after leave',p.url());
log('errors',errs);await c.close();
// 5 reduced motion dark
c=await b.newContext({viewport:{width:390,height:844},colorScheme:'dark',reducedMotion:'reduce'});p=await c.newPage();await p.goto(U);await p.waitForTimeout(300);
await p.screenshot({path:O+'reduced-dark.png'});
const l2=p.locator('.aw-lift').first();await l2.scrollIntoViewIfNeeded();await l2.click();await p.waitForTimeout(100);await p.evaluate(()=>scrollBy(0,-250));await p.screenshot({path:O+'reduced-keep.png'});
log('hidden<0.05 opacity',await p.evaluate(()=>[...document.querySelectorAll('main *')].filter(e=>+getComputedStyle(e).opacity<.05&&e.getBoundingClientRect().height>0).length));
await c.close();
// 6 no JS
c=await b.newContext({viewport:{width:390,height:844},javaScriptEnabled:false});p=await c.newPage();await p.goto(U);
log('nojs leave href',await p.locator('.bar .leave').getAttribute('href'));
const t=p.locator('.blk-try').first();await t.scrollIntoViewIfNeeded();await p.screenshot({path:O+'nojs-try.png'});
await p.goto('http://localhost:8766/atwill/documentation-starting-today.html').catch(()=>{});await c.close();
// 7 200% zoom ~ 195px wide viewport
c=await b.newContext({viewport:{width:640,height:800},deviceScaleFactor:1});p=await c.newPage();await p.goto(U);await p.evaluate(()=>document.body.style.zoom='2');await p.waitForTimeout(300);
log('zoom200 overflow',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));await p.screenshot({path:O+'zoom200.png'});
await b.close()})();
