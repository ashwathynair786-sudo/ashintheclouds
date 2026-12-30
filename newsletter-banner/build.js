// LinkedIn newsletter banner, 1920x1080. Run: node build.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]);
// diary built from real stacked layers, so the page edges and rounded corners are true 3D
const D=78,lay=(z,c,st='')=>`<i class="${c}" style="transform:translateZ(${z}px);${st}"></i>`;
let book='';
for(let z=0;z<7;z++)book+=lay(z,'cv',`background:${z==6?'#d9430f':'#b5370b'}`);
for(let z=7;z<D;z++)book+=lay(z,'pg',`background:${['#f4f0e4','#e4dfd0','#faf7ee','#d3cdbc'][z%4]}`);
const M='JFMAMJJASOND'.split('');
book+=M.map((m,k)=>`<b class="tab${k?'':' on'}" style="top:${44+k*64}px;transform:translateZ(${D-6-k*5}px)">${m}</b>`).join('');
for(let z=D;z<D+8;z++)book+=lay(z,'cv',`background:${z==D+7?'#FF5722':'#c43d0e'}`);
book+=`<div class="front" style="transform:translateZ(${D+8}px)"><svg viewBox="150 60 520 690" preserveAspectRatio="xMidYMid slice"><path d="${P.join(' ')}"/></svg><div class=hinge></div><div class=yr>20<br>27</div><div class=light></div></div><div class=band style="transform:translateZ(${D+10}px)"></div>`;
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.ct{left:420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.34);stroke-width:.8}
.fade{inset:0;background:linear-gradient(90deg,#020109 12%,#020109b8 42%,#02010926 60%,#020109b8 82%)}
.logo{left:110px;top:92px;height:56px}
h1{left:104px;top:286px;font:500 148px/1.04 BG;letter-spacing:-5px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
p{left:110px;bottom:98px;font:400 40px/1.35 G;letter-spacing:-.4px;color:#d2d2d8}
.glow{left:1000px;top:0;width:920px;height:1080px;background:radial-gradient(closest-side,#13255dcc,#13255d00)}
.scene{left:1218px;top:112px;width:570px;height:820px;perspective:2600px;perspective-origin:20% 40%}
.book{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(16deg) rotateY(-25deg) rotateZ(7deg)}
.book>*{position:absolute}
.cv{inset:0;border-radius:10px 30px 30px 10px}.pg{inset:9px 11px 9px 4px;border-radius:4px 22px 22px 4px}
.front{inset:0;border-radius:10px 30px 30px 10px;overflow:hidden;background:#FF5722}
.front svg{position:absolute;inset:0;width:100%;height:100%;fill:none;stroke:#a83208;stroke-opacity:.5;stroke-width:.9}
.hinge{position:absolute;left:44px;top:0;bottom:0;width:9px;background:linear-gradient(90deg,#a83208aa,#ff8a5c88)}
.yr{position:absolute;left:80px;top:142px;font:600 332px/.8 BG;letter-spacing:-17px;color:#FBF9F3}
.light{position:absolute;inset:0;background:linear-gradient(115deg,#ffffff38 0%,#ffffff00 38%,#00000000 60%,#02010938 100%)}
.band{right:56px;top:-1px;bottom:-1px;width:20px;background:linear-gradient(90deg,#000,#26262e 45%,#020109)}
.tab{right:-34px;width:64px;height:50px;border-radius:0 9px 9px 0;background:#FBF9F3;color:#13255D;font:600 22px/50px G;text-align:right;padding-right:12px}.tab.on{background:#C7F252;color:#020109}
.rib{left:150px;top:800px;width:26px;height:112px;background:linear-gradient(180deg,#7f9f2c,#C7F252 45%);clip-path:polygon(0 0,100% 0,100% 100%,50% 84%,0 100%)}
</style><svg class=ct viewBox="0 0 800 796"><path d="${P.join(' ')}"/></svg><div class=fade></div><div class=glow></div>
<img class=logo src="../Logo-Light.svg"><h1>2026 Changed<br>Hiring. What Will<br><em>2027</em> Bring?</h1>
<p>From AI adoption to the next era of intelligent interviews.</p>
<div class=scene><div class=book><div class=rib style="transform:translateZ(${D/2}px)"></div>${book}</div></div>`;
(async()=>{const h=path.join(__dirname,'b.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('h1,p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [q.right,q.top,q.bottom]})));
await p.screenshot({path:path.join(__dirname,'linkedin-newsletter-banner.png')});await b.close();fs.unlinkSync(h)})();
