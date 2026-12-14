// Guards for REGRESSIONS.md rows 1 and 2. Serve design/atwill-v2/preview at :8766. node design/atwill-v2/check-faults.js
const {chromium}=require('playwright');
const GENERIC=/^(inter|public sans|roboto|open sans|newsreader|source serif.*|ibm plex sans|hanken grotesk|system-ui|arial|helvetica|georgia)$/i;
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:390,height:844}})).newPage();let fail=0;
await p.goto('http://localhost:8766/atwill/being-managed-out.html');await p.evaluate(()=>document.fonts.ready);
// row 1: which real faces render the title and the body
const used=await p.evaluate(()=>{const fams=[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family.replace(/["']/g,''));return fams});
const src=require('fs').readFileSync('design/atwill-v2/skin.py','utf8');
const real=[...src.matchAll(/^# FACE (\w+) = (.+)$/gm)].map(m=>[m[1],m[2].trim()]);
if(!real.length){console.log('FAIL 1: skin declares no "# FACE" lines naming the real typefaces');fail++}
for(const fam of ['AWDisp','AWSerif']){if(!used.includes(fam)){console.log('FAIL 1: face',fam,'never loaded on the page');fail++}else console.log('ok 1: loaded',fam)}
for(const [k,v] of real){ if(GENERIC.test(v)){console.log('FAIL 1:',k,'is',v,'(generic)');fail++} else console.log('ok 1:',k,'=',v)}
// row 2: open Keep a copy, wait to rest, measure tilt of text-bearing elements
const lift=p.locator('.aw-lift').first();await lift.scrollIntoViewIfNeeded();await lift.click();await p.waitForTimeout(1200);
const tilt=await p.evaluate(()=>{let worst=0,who='';for(const e of document.querySelectorAll('.aw-kc *, .aw-kc')){if(!e.textContent.trim())continue;
 const t=getComputedStyle(e).transform;if(!t||t==='none'||!t.startsWith('matrix3d'))continue;const m=t.slice(9,-1).split(',').map(Number);
 const a=Math.abs(Math.acos(Math.max(-1,Math.min(1,m[5])))*180/Math.PI);if(a>worst){worst=a;who=e.className}}return [Math.round(worst),who]});
if(tilt[0]>10){console.log('FAIL 2: text tilted',tilt[0],'deg on',tilt[1]);fail++}else console.log('ok 2: max text tilt',tilt[0]);
console.log(fail?'FAULT CHECK FAIL':'FAULT CHECK PASS');await b.close();process.exit(fail?1:0)})();
