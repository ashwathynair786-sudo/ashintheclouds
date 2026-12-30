// Visual 3: OnScreen product banner, 1920x1080. Run: node build-onscreen.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]);
const D=34;let slab='';for(let z=0;z<D;z++)slab+=`<i style="transform:translateZ(${z}px);background:${z<D-5?(z<3?'#8f2c08':'#d9470f'):'#FF5722'}"></i>`;
const wave=[16,34,58,40,72,46,62,30,48,20].map((h,i)=>`<path d="M${8+i*17} ${40-h/2}v${h}"/>`).join('');
const POINTS=['Always-on interviews.','Adaptive questioning.','Evidence-backed evaluation.'];
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.ct{left:420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.34);stroke-width:.8}
.fade{inset:0;background:linear-gradient(0deg,#020109 17%,#02010900 30%),linear-gradient(90deg,#020109 12%,#020109b8 42%,#02010926 60%,#02010980 90%)}
.glow{left:900px;top:-60px;width:1100px;height:1000px;background:radial-gradient(closest-side,#13255dcc,#13255d00)}
.logo{left:110px;top:92px;height:56px}
.prod{left:446px;top:92px;height:56px;border-left:2px solid #ffffff4d;padding-left:30px;font:500 42px/52px BG;letter-spacing:-1px}
h1{left:105px;top:226px;font:500 126px/1.03 BG;letter-spacing:-4.4px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
ul{left:110px;right:110px;bottom:84px;display:grid;grid-template-columns:repeat(3,1fr);gap:44px;list-style:none;padding:0}
li{border-top:2px solid #ffffff40;padding-top:24px;font:400 38px/1.2 G;letter-spacing:-.6px;white-space:nowrap;position:relative}
li:before{content:"";position:absolute;left:0;top:-4px;width:64px;height:6px;background:#C7F252}
.scene{left:1010px;top:222px;width:1080px;height:608px;perspective:2400px;perspective-origin:10% 50%}
.dev{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(9deg) rotateY(21deg) rotateZ(-3deg)}.dev>*{position:absolute}
.dev i{inset:-16px;border-radius:30px}
.scr{inset:0;border-radius:16px;overflow:hidden;background:#05080c}.scr img{width:100%;display:block}.scr:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,#ffffff1f,#ffffff00 32%)}
.chip{left:-92px;top:-128px;width:236px;height:124px;border-radius:26px 26px 26px 6px;background:#C7F252;display:grid;place-items:center;box-shadow:0 20px 40px #0008}
.chip svg{width:170px;height:80px;stroke:#020109;stroke-width:8;stroke-linecap:round}
</style><svg class=ct viewBox="0 0 800 796"><path d="${P.join(' ')}"/></svg><div class=fade></div><div class=glow></div>
<div class=scene><div class=dev>${slab}<div class=scr style="transform:translateZ(${D+1}px)"><img src="../6a22c828aa7a66ddff2c96c1_1 (5).webp"></div><div class=chip style="transform:translateZ(90px)"><svg viewBox="0 0 169 80">${wave}</svg></div></div></div>
<img class=logo src="../Logo-Light.svg"><div class=prod>OnScreen</div>
<h1>Meet the Next<br>Generation of<br><em>AI-Powered</em><br><em>Interviews.</em></h1><ul>${POINTS.map(t=>`<li>${t}</li>`).join('')}</ul>`;
(async()=>{const h=path.join(__dirname,'o.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('h1,li,.scr,.logo')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=(e.matches('h1,li')?r:e).getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)+''})));
await p.screenshot({path:path.join(__dirname,'visual-3-onscreen.png')});await b.close();fs.unlinkSync(h)})();
