const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
for(const n of ['A1','A2','A3','B1','B2','B3','C1','C2','C3']){const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',n,e.message));
await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.screenshot({path:n+'.png'});await p.close()}
await b.close()})()
