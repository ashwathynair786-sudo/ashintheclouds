// LinkedIn newsletter banner, 1920x1080. Run: node build-counter.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]);
const ticks=Array.from({length:55},(_,i)=>{const t=(i/54-.5)*Math.PI*.96,y=540+Math.sin(t)*560;return `<rect x="0" y="${y}" width="${i%5?16:30}" height="${Math.max(1,3.4*Math.cos(t))}"/>`}).join('');
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.ct{left:420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.34);stroke-width:.8}
.fade{inset:0;background:linear-gradient(90deg,#020109 12%,#020109b8 42%,#02010900 66%)}
.logo{left:110px;top:92px;height:56px}
h1{left:104px;top:286px;font:500 148px/1.04 BG;letter-spacing:-5px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
p{left:110px;bottom:98px;font:400 40px/1.35 G;letter-spacing:-.4px;color:#d2d2d8}
.drum{left:1236px;top:-10px;width:574px;height:1100px;background:#FBF9F3;overflow:hidden}
.drum span{position:absolute;left:0;width:100%;text-align:center;font:600 860px/1 BG;letter-spacing:-30px;color:#020109}
.six{top:-372px;transform:scaleY(.72)}.sev{top:206px;color:#FF5722!important}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,#020109 0%,#020109c4 9%,#02010966 21%,#02010914 36%,#02010900 48%,#02010900 70%,#02010926 84%,#02010999 96%,#020109d9 100%)}
.drum svg{position:absolute;top:10px;fill:#020109}
</style><svg class=ct viewBox="0 0 800 796"><path d="${P.join(' ')}"/></svg><div class=fade></div>
<img class=logo src="../Logo-Light.svg"><h1>2026 Changed<br>Hiring. What Will<br><em>2027</em> Bring?</h1>
<p>From AI adoption to the next era of intelligent interviews.</p>
<div class=drum><span class=six>6</span><span class=sev>7</span><svg style="left:0" width=30 height=1080>${ticks}</svg><svg style="right:0;transform:scaleX(-1)" width=30 height=1080>${ticks}</svg><div class=sh></div></div>`;
(async()=>{const h=path.join(__dirname,'b.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('h1,p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [q.right,q.top,q.bottom]})));
await p.screenshot({path:path.join(__dirname,'linkedin-newsletter-banner-counter.png')});await b.close();fs.unlinkSync(h)})();
