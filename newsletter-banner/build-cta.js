// CTA banner, 1920x1080. Run: node build-cta.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]).join(' ');
const wave=[16,34,58,40,72,46,62,30,48,20].map((h,i)=>`<path d="M${8+i*17} ${40-h/2}v${h}"/>`).join('');
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.ph{left:896px;top:24px;width:1072px;height:1072px;-webkit-mask:linear-gradient(90deg,#0000 0,#000 13%),linear-gradient(0deg,#0000 4%,#000 24%);-webkit-mask-composite:source-in}
.chip{left:1290px;top:160px;width:226px;height:118px;border-radius:26px 26px 26px 6px;background:#C7F252;display:grid;place-items:center}.chip svg{width:160px;height:76px;stroke:#020109;stroke-width:8;stroke-linecap:round}
.ct{left:-420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.17);stroke-width:.8;-webkit-mask:linear-gradient(90deg,#0005 40%,#000 74%,#0000 90%)}
.a{left:110px;top:104px;font:400 47px/1.28 G;letter-spacing:-.9px;color:#d2d2d8;white-space:nowrap}
h1{left:105px;top:290px;font:500 132px/1.04 BG;letter-spacing:-4.6px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
.btn{left:110px;bottom:104px;height:112px;border-radius:18px;background:#FF5722;color:#fff;display:flex;align-items:center;gap:30px;padding:0 40px 0 44px;font:500 38px/1 BG;letter-spacing:-.7px;white-space:nowrap}
</style><svg class=ct viewBox="0 0 800 796"><path d="${P}"/></svg>
<img class=ph src="../Futuristic AI Interview Analysis.png"><div class=chip><svg viewBox="0 0 169 80">${wave}</svg></div>
<p class=a>The future of technical hiring isn’t just<br>about interviewing more candidates.</p>
<h1>It’s about<br><em>understanding<br>talent better.</em></h1>
<div class=btn>Ready to take the next step towards AI-led interviews?<svg width=46 height=34 viewBox="0 0 46 34" fill=none stroke=#fff stroke-width=5 stroke-linecap=round stroke-linejoin=round><path d="M3 17h38M27 3l14 14-14 14"/></svg></div>`;
(async()=>{const h=path.join(__dirname,'c.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.a,h1,.btn')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=(e.matches('.btn')?e:r).getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)+''})));
await p.screenshot({path:path.join(__dirname,'visual-4-cta.png')});await b.close();fs.unlinkSync(h)})();
