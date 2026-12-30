const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const t of ['cream','dark'])for(const s of [1,2]){const p=await b.newPage({viewport:{width:1200,height:600},deviceScaleFactor:s});
await p.goto('file://'+__dirname+`/banner-${t}.html`);await p.evaluate(()=>document.fonts.ready);
if(s==1)console.log(t,await p.evaluate(()=>[...document.fonts].map(f=>f.family+f.status)+' '+[...document.querySelectorAll('.logo,h1,p')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.right,r.bottom].map(Math.round)}).join(' | ')));
await p.screenshot({path:__dirname+`/banner-${t}-${1200*s}x${600*s}.png`});}
await b.close()})()
