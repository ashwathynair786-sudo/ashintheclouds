// Visual 2: three shifts, 1920x1080. Edit SHIFTS to change the card copy. Run: node build-shifts.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]);
const person=(x,y,k=1)=>`<g transform="translate(${x} ${y}) scale(${k})"><circle cx="0" cy="-30" r="17"/><path d="M-32 34v-8a32 32 0 0 1 64 0v8z"/></g>`;
const spark=(x,y,r)=>`<path class="a" d="M${x} ${y-r}Q${x+r*.16} ${y-r*.16} ${x+r} ${y}Q${x+r*.16} ${y+r*.16} ${x} ${y+r}Q${x-r*.16} ${y+r*.16} ${x-r} ${y}Q${x-r*.16} ${y-r*.16} ${x} ${y-r}Z"/>`;
const SHIFTS=[
 ['AI skills in<br>every role','Not just on AI teams',person(48,118)+person(130,118)+person(212,118)+[48,130,212].map(x=>spark(x,38,20)).join('')],
 ['Proof over<br>résumés','Skills shown, not claimed',`<path d="M52 12h92l44 44v100a12 12 0 0 1-12 12H64a12 12 0 0 1-12-12z"/><path d="M142 14v44h44M80 62h34M80 92h66M80 122h44"/><circle class="k" cx="186" cy="138" r="40"/><circle class="a" cx="186" cy="138" r="32"/><path class="w" d="M171 139l11 11 20-23"/>`],
 ['Interviews<br>led by AI','People make the final call',`<path d="M44 14h172a16 16 0 0 1 16 16v88a16 16 0 0 1-16 16H112l-34 34v-34H44a16 16 0 0 1-16-16V30a16 16 0 0 1 16-16z"/>`+[14,34,58,40,66,30,46,18].map((h,i)=>`<path class="s" d="M${67+i*18} ${74-h/2}v${h}"/>`).join('')]];
const card=([t,s,ic],i)=>`<section><b class=tab>${i+1}</b><div class=pg></div><div class="pg p2"></div><div class=card><div class=holes>${'<i></i>'.repeat(9)}</div><svg viewBox="0 0 260 180">${ic}</svg><h2>${t}</h2><p>${s}</p></div></section>`;
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.ct{left:420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.34);stroke-width:.8}
.fade{inset:0;background:linear-gradient(90deg,#020109 12%,#020109b8 50%,#02010959 100%)}
.logo{left:110px;top:80px;height:50px}
h1{left:106px;top:172px;font:500 104px/1.04 BG;letter-spacing:-3.6px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
main{left:110px;right:122px;top:458px;height:532px;display:grid;grid-template-columns:repeat(3,1fr);gap:52px}
section{position:relative}
.card,.pg{position:absolute;inset:0;border-radius:10px 26px 26px 10px;background:#FBF9F3;color:#020109}
.pg{background:#cfc9b8;transform:translate(12px,12px)}.p2{background:#e6e1d2;transform:translate(6px,6px)}
.card{padding:48px 36px 0 84px}
.holes{position:absolute;left:28px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:space-evenly}.holes i{width:18px;height:18px;border-radius:50%;background:#020109}
.tab{position:absolute;right:44px;top:-42px;width:72px;height:60px;border-radius:12px 12px 0 0;background:#C7F252;color:#020109;font:600 32px/46px BG;text-align:center}
svg:not(.ct){display:block;width:266px;height:184px;margin-left:-28px;fill:none;stroke:#13255D;stroke-width:7;stroke-linecap:round;stroke-linejoin:round}
section:nth-child(1) svg{margin-left:-16px}
section:nth-child(2) svg{margin-left:-49px}
.a{fill:#FF5722;stroke:none}.k{fill:#FBF9F3;stroke:none}.w{stroke:#fff;stroke-width:8}.s{stroke:#FF5722;stroke-width:8}
h2{font:500 74px/1.02 BG;letter-spacing:-2.6px;margin-top:32px;white-space:nowrap}
.card p{font:400 31px/1.3 G;letter-spacing:-.3px;color:#4b4b54;margin-top:18px;white-space:nowrap}
</style><svg class=ct viewBox="0 0 800 796"><path d="${P.join(' ')}"/></svg><div class=fade></div>
<img class=logo src="../Logo-Light.svg"><h1>Three Shifts That Will Shape<br>Technical Hiring in <em>2027</em></h1><main>${SHIFTS.map(card).join('')}</main>`;
(async()=>{const h=path.join(__dirname,'s.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.card')].map(c=>{const q=c.getBoundingClientRect();return [...c.querySelectorAll('h2,p')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const z=r.getBoundingClientRect();return [Math.round(q.right-z.right),Math.round(q.bottom-z.bottom)]})})));
await p.screenshot({path:path.join(__dirname,'visual-2-three-shifts.png')});await b.close();fs.unlinkSync(h)})();
