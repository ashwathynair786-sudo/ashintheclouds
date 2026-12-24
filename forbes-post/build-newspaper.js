// Newspaper version: python3 halftone.py && node build-newspaper.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
let s=29;const r=()=>(s=(s*16807)%2147483647)/2147483647;
const SW=1004,SH=1278;
// pinking-cut top and bottom like a real newsprint sheet
const pts=[];for(let x=0;x<=SW;x+=6)pts.push([x,(x/6%2?5:0)+r()*1.5]);for(let x=1002;x>=0;x-=6)pts.push([x,SH-(x/6%2?5:0)-r()*1.5]);
const poly=pts.map(p=>p.map(n=>n.toFixed(1)+'px').join(' ')).join(',');
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:GL;src:url(fonts/gloock-latin-400-normal.woff2)}
@font-face{font-family:N;src:url(fonts/newsreader-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:N;src:url(fonts/newsreader-latin-500-normal.woff2);font-weight:500}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#FF5722;position:relative;overflow:hidden}
.wrap{position:absolute;left:38px;top:36px;width:${SW}px;height:${SH}px;transform:rotate(-1.3deg);filter:drop-shadow(0 3px 3px #7a1d0088) drop-shadow(0 20px 26px #7a1d00aa)}
.under{position:absolute;inset:0;background:#ddd5c3;clip-path:polygon(${poly});transform:rotate(2.1deg)}
.sheet{position:absolute;inset:0;background:#F3EEE1;clip-path:polygon(${poly});padding:46px 50px;color:#1c1918;font-family:N}
.top{display:flex;justify-content:space-between;align-items:center;height:62px}
.top .he{height:40px}.top span{display:flex;align-items:center;gap:16px;font-size:25px}.top span img{height:52px;mix-blend-mode:multiply}
.meta{display:flex;justify-content:space-between;border-top:5px solid;margin-top:16px;padding:9px 0 8px;font-size:21px;line-height:1.3;position:relative;border-bottom:1.5px solid}
h1{font:400 85px/1.09 GL;letter-spacing:-1.2px;margin-top:26px;white-space:nowrap}
.mark{position:relative;display:inline-block}.mark svg{position:absolute;overflow:visible;pointer-events:none}
.low{display:grid;grid-template-columns:410px minmax(0,1fr);gap:36px;margin-top:34px}.ph{display:block;width:410px;height:601px}
.col{display:flex;flex-direction:column;justify-content:space-between}
.q{font:500 48.5px/1.2 N;margin-top:-8px;letter-spacing:-.8px;white-space:nowrap}
.q .mark svg{z-index:-1}.q{position:relative;z-index:0}
.by{border-top:1.5px solid;padding-top:16px}.by b{display:block;font:400 40px/1.05 GL}.by i{display:block;font:400 26px/1.25 N;margin-top:6px}
.tex{position:absolute;inset:0;pointer-events:none}
</style><div class=wrap><div class=under></div><div class=sheet>
<div class=top><img class=he src="../Logo Dark.svg"><span>Featured in <img src="forbes-logo.webp"></span></div>
<div class=meta><span>Human Judgment In AI: The Governance Questions Leaders Should Ask</span><span>December 21, 2026</span></div>
<h1>What if&thinsp; hiring focused<br>on what candidates can<br><span class=mark>actually do,<svg style="left:-24px;top:-3px" width=478 height=104 viewBox="0 0 500 112" preserveAspectRatio=none fill=none stroke="#FF5722" stroke-width=6.5 stroke-linecap=round><path d="M452 20C360-6 130-4 44 22-14 42-10 88 70 101 190 118 400 112 468 78 512 52 470 18 330 7"/></svg></span> &hairsp;rather than<br>what their CV says?</h1>
<div class=low><img class=ph src="vikas-halftone.png"><div class=col><div class=q>“AI would outperform<br>humans almost all<br>the time because<br>it’s judging<br><span class=mark>the actual work<svg style="left:-9px;top:2px" width=336 height=56 viewBox="0 0 312 50" preserveAspectRatio=none><path d="M3 9L70 5 180 7 309 2 306 18 311 32 305 45 190 44 90 48 5 46 8 30 1 22Z" fill="#C7F252"/></svg></span><br>instead of guessing<br>from a CV.”</div>
<div class=by><b>Vikas Aditya</b><i>CEO, HackerEarth</i></div></div></div>
<svg class=tex width=${SW} height=${SH} style="mix-blend-mode:multiply"><filter id=g><feTurbulence type=fractalNoise baseFrequency=.8 numOctaves=3 seed=8 /><feColorMatrix values="0 0 0 0 .3 0 0 0 0 .24 0 0 0 0 .14 0 0 0 .75 -.28"/></filter><filter id=m><feTurbulence type=fractalNoise baseFrequency=.006 numOctaves=4 seed=3 /><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .4 0 0 0 0 .22 0 0 0 .7 -.27"/></filter><rect width=100% height=100% filter="url(#g)" opacity=.55 /><rect width=100% height=100% filter="url(#m)" opacity=.6 /></svg>
<div class=tex style="background:linear-gradient(180deg,#0000 49%,#5a48281f 49.9%,#fff3 50.05%,#fff0 51.5%),linear-gradient(90deg,#0000 47%,#5a48281c 49.9%,#fff2 50.1%,#fff0 52%),linear-gradient(115deg,#fff3,#0000 45%,#5a482818)"></div>
</div></div>`;
(async()=>{const h=path.join(__dirname,'n.html');fs.writeFileSync(h,html);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(__dirname,'forbes-feature-newspaper.png')});await b.close();fs.unlinkSync(h)})();
