// CTA banner, 1920x1080. Run: node build-cta-magnifier.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const P=[...fs.readFileSync(path.join(__dirname,'../mt_rainier_wa_10m.svg'),'utf8').matchAll(/<path d="([^"]*)"/g)].map(m=>m[1]).join(' ');
const body='<circle cx="0" cy="-34" r="21"/><path d="M-40 44v-10a40 40 0 0 1 80 0v10z"/>';
let crowd='';for(let r=0;r<8;r++)for(let c=0;c<9;c++){const x=1010+c*118+(r%2)*59,y=70+r*140;crowd+=`<g transform="translate(${x} ${y}) scale(.86)" opacity="${Math.min(1,Math.max(0,(x-1060)/330)).toFixed(2)}">${body}</g>`}
const cx=1452,cy=470,R=318,D=30;
const at=(i)=>`translate(${-i*.55} ${i*.9})`;
let ring='';for(let i=D;i>=0;i--)ring+=`<g transform="${at(i)}"><path d="M${cx+R*.72} ${cy+R*.72}L${cx+R*1.27} ${cy+R*1.27}" stroke="${i?'#8f2c08':'#FF5722'}" stroke-width="76" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="${R}" stroke="${i?'#b93a0b':'#FF5722'}" stroke-width="44"/></g>`;
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf")}
*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#020109;position:relative;overflow:hidden;color:#fff}body>*{position:absolute}
.glow{left:900px;top:-60px;width:1100px;height:1100px;background:radial-gradient(closest-side,#13255de6,#13255d00)}
.art{inset:0}.ct{left:-420px;top:-330px;width:1700px;height:1691px;fill:none;stroke:rgba(255,255,255,.17);stroke-width:.8;-webkit-mask:linear-gradient(90deg,#0005 40%,#000 74%,#0000 90%)}
.a{left:110px;top:104px;font:400 47px/1.28 G;letter-spacing:-.9px;color:#d2d2d8;white-space:nowrap}
h1{left:104px;top:278px;font:500 142px/1.02 BG;letter-spacing:-5px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
.btn{left:110px;bottom:104px;height:112px;border-radius:18px;background:#FF5722;color:#fff;display:flex;align-items:center;gap:30px;padding:0 40px 0 44px;font:500 38px/1 BG;letter-spacing:-.7px;white-space:nowrap}
</style><div class=glow></div><svg class=ct viewBox="0 0 800 796"><path d="${P}"/></svg>
<svg class=art viewBox="0 0 1920 1080" fill="none"><defs><clipPath id=l><circle cx="${cx}" cy="${cy}" r="${R}"/></clipPath><clipPath id=p><g transform="translate(${cx} ${cy+22}) scale(4.6)">${body}</g></clipPath><clipPath id=h><circle cx="${cx}" cy="${cy+22-34*4.6}" r="${21*4.6}"/></clipPath><clipPath id=b><path transform="translate(${cx} ${cy+22}) scale(4.6)" d="M-40 44v-10a40 40 0 0 1 80 0v10z"/></clipPath></defs>
<g stroke="#8d97bd" stroke-width="4" stroke-opacity=".62" stroke-linejoin="round">${crowd}</g>
${ring}
<g clip-path="url(#l)"><rect x="1100" y="100" width="720" height="760" fill="#FBF9F3"/>
${['h','b'].map(k=>`<g clip-path="url(#${k})"><rect x="1100" y="100" width="720" height="760" fill="#13255D"/><svg x="${k=='h'?1212:1080}" y="${k=='h'?100:360}" width="${k=='h'?480:760}" height="${k=='h'?478:756}" viewBox="0 0 800 796"><path d="${P}" stroke="#C7F252" stroke-width="${k=='h'?3.4:2.6}"/></svg></g>`).join('')}
<path d="M${cx-R} ${cy-120}A${R} ${R} 0 0 1 ${cx-60} ${cy-R}" stroke="#fff" stroke-width="60" stroke-opacity=".55"/></g>
<path d="M${cx-R*.94} ${cy-R*.36}A${R} ${R} 0 0 1 ${cx+R*.1} ${cy-R}" stroke="#ff9b78" stroke-width="7" stroke-linecap="round"/></svg>
<p class=a>The future of technical hiring isn’t just<br>about interviewing more candidates.</p>
<h1>It’s about<br><em>understanding<br>talent better.</em></h1>
<div class=btn>Ready to take the next step towards AI-led interviews?<svg width=46 height=34 viewBox="0 0 46 34" fill=none stroke=#fff stroke-width=5 stroke-linecap=round stroke-linejoin=round><path d="M3 17h38M27 3l14 14-14 14"/></svg></div>`;
(async()=>{const h=path.join(__dirname,'c.html');fs.writeFileSync(h,html);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>[...document.querySelectorAll('.a,h1,.btn')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=(e.matches('.btn')?e:r).getBoundingClientRect();return [q.left,q.top,q.right,q.bottom].map(Math.round)+''})));
await p.screenshot({path:path.join(__dirname,'visual-4-cta-magnifier.png')});await b.close();fs.unlinkSync(h)})();
