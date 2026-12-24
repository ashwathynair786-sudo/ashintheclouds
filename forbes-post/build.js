// Renders the Forbes feature post: node build.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const W=1080,H=1350;let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;
// torn edge: slow drift + fine jitter, sloping down to the left
const edge=[];let d=0;for(let x=-10;x<=W+10;x+=5){d=d*.93+(r()-.5)*7;edge.push([x,648-x*.06+Math.sin(x/95)*7+d+(r()-.5)*5]);}
let f=16;const fibre=edge.map(([x,y])=>{f=Math.max(7,Math.min(27,f+(r()-.5)*7));return[x,y+f+(r()-.5)*3]});
const P=p=>`M-10,-10 L${p.map(a=>a.map(n=>n.toFixed(1)).join(',')).join(' L')} L${W+10},-10Z`;
const bar=(x,y,w,h=11,c='#d3d0c8')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h/2}" fill="${c}"/>`;
let cv='';
cv+=bar(72,522,150,14,'#b4b1aa');[430,398,415,370,420,300].forEach((w,i)=>cv+=bar(72,557+i*26,w));
cv+=bar(590,522,120,14,'#b4b1aa');[400,372,410,330,385].forEach((w,i)=>cv+=bar(590,557+i*26,w));
const torn=Array.from({length:81},(_,i)=>`${100-i*1.25}% calc(100% - ${(3+Math.sin(i/6)*3+r()*5).toFixed(1)}px)`).join(',');
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf");font-weight:400}
@font-face{font-family:G;src:url("../Geist-Medium.ttf");font-weight:500}
@font-face{font-family:G;src:url("../Geist-SemiBold.ttf");font-weight:600}
*{margin:0;box-sizing:border-box}body{width:${W}px;height:${H}px;background:#020109;position:relative;overflow:hidden;font-family:G;color:#fff}
body>*{position:absolute}svg.sheet{inset:0}
.logo{left:72px;top:62px;height:42px}
h1{left:72px;top:146px;white-space:nowrap;font:500 86px/1 BG;letter-spacing:-2.8px;color:#020109}
h1 em{font-style:normal;color:#FF5722}
.q{left:72px;top:694px;width:940px;font:500 54px/1.13 BG;letter-spacing:-1.1px}
.q b{font-weight:500;color:#C7F252}
.pic{left:72px;top:966px;width:226px;height:226px;border:8px solid #fff;object-fit:cover;object-position:50% 12%;transform:rotate(1.6deg)}
.who{left:72px;bottom:62px}.who p{font:600 34px/1.2 G;letter-spacing:-.5px}.who span{font:400 26px/1.4 G;color:#b9b9c0}
.clip{right:62px;bottom:62px;width:580px;transform:rotate(-1.8deg);filter:drop-shadow(0 10px 12px #000)}
.clip div{background:#fff;color:#231f20;padding:24px 30px 34px;clip-path:polygon(0 0,100% 0,${torn})}
.clip small{display:block;font:500 21px/1 G;color:#545459;margin-bottom:12px}
.clip img{width:236px;display:block}
.clip h2{white-space:nowrap;font:600 27.5px/1.18 BG;letter-spacing:-.4px;margin:18px 0 14px;padding-top:18px;border-top:2px solid #231f20}
.clip p{font:400 20px/1.35 G;color:#545459}
</style>
<svg class=sheet width=${W} height=${H}><defs>
<filter id=sh x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx=0 dy=12 stdDeviation=14 flood-color="#000" flood-opacity=".9"/></filter>
<filter id=tx><feTurbulence type=fractalNoise baseFrequency=.75 numOctaves=3 seed=4 /><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .2  0 0 0 0 .12  0 0 0 .5 -.2"/></filter>
<clipPath id=c><path d="${P(edge)}"/></clipPath><clipPath id=c2><path d="${P(fibre)}"/></clipPath></defs>
<path d="${P(fibre)}" fill="#fff" filter="url(#sh)"/>
<g clip-path="url(#c2)"><rect width=${W} height=800 filter="url(#tx)" opacity=.5 /></g>
<g clip-path="url(#c)"><rect width=${W} height=800 fill="#FBF9F3"/>${cv}<rect width=${W} height=800 filter="url(#tx)" opacity=.28 /></g></svg>
<img class=logo src="../Logo Dark.svg">
<h1>What if hiring focused<br>on what candidates can<br><em>actually do,</em> rather than<br>what their CV says?</h1>
<div class=q>“AI would outperform humans<br>almost all the time because it’s<br>judging <b>the actual work</b> instead<br>of guessing from a CV.”</div>
<img class=pic src="vikas.webp"><div class=who><p>Vikas Aditya</p><span>CEO, HackerEarth</span></div>
<div class=clip><div><small>Featured in</small><img src="forbes-logo.webp"><h2>Human Judgment In AI: The Governance<br>Questions Leaders Should Ask</h2><p>By Heather Wishart-Smith · December 21, 2026</p></div></div>`;
(async()=>{const h=path.join(__dirname,'post.html');fs.writeFileSync(h,html);const b=await chromium.launch();
const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,'forbes-feature-post.png')});await b.close();fs.unlinkSync(h)})();
