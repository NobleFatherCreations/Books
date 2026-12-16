import {createRequire} from 'module';
const require=createRequire(process.env.PWDIR+'/');
const {chromium}=require('playwright');
import path from 'path';
const H=path.dirname(new URL(import.meta.url).pathname);
const br=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
const sets=['a','b','c'], names=['cover','contents','chapter','hard'];
const cap={desktop:{cover:900,contents:2300,chapter:2100,hard:2100},mobile:{cover:844,contents:2600,chapter:2600,hard:2600}};
for(const s of sets)for(const n of names)for(const v of ['desktop','mobile']){
  const mob=v==='mobile';
  const ctx=await br.newContext({viewport:mob?{width:390,height:844}:{width:1440,height:900},deviceScaleFactor:mob?2:1,hasTouch:mob});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));
  await p.goto('file://'+H+`/${s}-${n}.html`);await p.evaluate(()=>document.fonts.ready);
  const ovf=await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1);
  const full=n!=='cover';
  const h=Math.min(cap[v][n],await p.evaluate(()=>document.documentElement.scrollHeight));
  if(full&&mob)await p.evaluate(h=>{const d=document.querySelector('.dock');if(d){d.style.position='absolute';d.style.top=(h-60)+'px';d.style.bottom='auto'}},h);
  await p.screenshot({path:H+`/shots/${s}-${n}-${mob?390:1440}.png`,clip:{x:0,y:0,width:mob?390:1440,height:full?h:(mob?844:900)},fullPage:full});
  console.log(s,n,v,'overflowX',ovf,'errs',errs.length,'h',h);
  await ctx.close();
}
await br.close();
