// Screenshots of the v2 preview: node design/atwill-v2/shoot.js [tag]  (serve design/atwill-v2/preview at :8766 first)
const {chromium}=require('playwright');
const pages=[['index','atwill/'],['chapter','atwill/being-managed-out'],['safety','atwill/if-youre-not-safe-at-work'],['contents','atwill/contents']];
const views=[['390',{width:390,height:844}],['360',{width:360,height:780}],['1440',{width:1440,height:900}]];
const tag=process.argv[2]||'v2';
(async()=>{const b=await chromium.launch();
for(const scheme of ['light','dark']) for(const [vn,vp] of views){
 const ctx=await b.newContext({viewport:vp,deviceScaleFactor:1,colorScheme:scheme});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 for(const [pn,u] of pages){ if(vn==='360'&&pn!=='index'&&pn!=='chapter')continue;
  await p.goto('http://localhost:8766/'+u+(u.endsWith('/')?'':'.html'),{waitUntil:'load'});await p.waitForTimeout(700);
  const f=`design/atwill-v2/shots/${tag}/${pn}-${vn}-${scheme}`;
  await p.screenshot({path:f+'-first.png'});
  if(vn!=='360'){await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)});await p.waitForTimeout(500);} if(vn!=='360') await p.screenshot({path:f+'-full.png',fullPage:true});
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  console.log(pn,vn,scheme,'overflow',ov,'errors',errs.length?errs:'none');errs.length=0;}
 await ctx.close();}
await b.close()})();
