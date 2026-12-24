// Envelope version: node build-envelope.js
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const html=`<!doctype html><meta charset=utf8><style>
@font-face{font-family:BG;src:url("../BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf");font-weight:200 800}
@font-face{font-family:G;src:url("../Geist-Regular.ttf");font-weight:400}
@font-face{font-family:G;src:url("../Geist-Medium.ttf");font-weight:500}
@font-face{font-family:G;src:url("../Geist-SemiBold.ttf");font-weight:600}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#FBF9F3;position:relative;overflow:hidden;font-family:G;color:#fff}
body>*{position:absolute}svg{inset:0}
.clip{left:152px;top:68px;width:776px;height:640px;background:#fff;color:#231f20;padding:34px 44px;transform:rotate(-2deg);box-shadow:0 2px 5px #0004,0 14px 34px #0005}
.clip small{display:block;font:500 28px/1 G;color:#545459;margin-bottom:14px}.clip img{width:430px;display:block}
.clip h2{font:600 38px/1.14 BG;letter-spacing:-.6px;margin:24px 0 14px;padding-top:22px;border-top:3px solid;white-space:nowrap}
.clip p{font:400 25px/1.3 G;color:#545459}
h1{left:92px;top:632px;font:500 71px/1.01 BG;letter-spacing:-2.2px;white-space:nowrap}h1 em{font-style:normal;color:#FF5722}
.q{left:92px;top:948px;font:400 39px/1.2 BG;letter-spacing:-.6px;white-space:nowrap;color:#e9e9ee}.q b{font-weight:400;color:#C7F252}
.pic{left:92px;top:1130px;width:136px;height:136px;border:5px solid #fff;object-fit:cover;object-position:50% 12%}
.who{left:252px;top:1158px}.who p{font:600 32px/1.2 G;letter-spacing:-.5px}.who span{font:400 25px/1.4 G;color:#b9b9c0}
.logo{right:92px;top:1178px;height:42px}
</style>
<svg width=1080 height=1350><defs><filter id=s x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx=0 dy=14 stdDeviation=16 flood-color="#1a1030" flood-opacity=".38"/></filter>
<linearGradient id=l x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#FF6A38"/><stop offset=.75 stop-color="#FF5722"/><stop offset=1 stop-color="#c93a0c"/></linearGradient></defs>
<path d="M36 512L500 92Q540 60 580 92L1044 512V1296Q1044 1314 1026 1314H54Q36 1314 36 1296Z" fill="#0d0e18" filter="url(#s)"/>
<path d="M62 512L506 112Q540 84 574 112L1018 512V680H62Z" fill="url(#l)"/></svg>
<div class=clip><small>Featured in</small><img src="forbes-logo.webp"><h2>Human Judgment In AI: The Governance<br>Questions Leaders Should Ask</h2><p>By Heather Wishart-Smith · December 21, 2026</p></div>
<svg width=1080 height=1350><defs><filter id=p x="-10%" y="-20%" width="120%" height="130%"><feDropShadow dx=0 dy=-5 stdDeviation=9 flood-color="#000" flood-opacity=".5"/></filter>
<linearGradient id=b x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#14151f"/><stop offset=.35 stop-color="#0a0a12"/><stop offset=1 stop-color="#0a0a12"/></linearGradient></defs>
<path d="M36 506L506 594Q540 600 574 594L1044 506V1296Q1044 1314 1026 1314H54Q36 1314 36 1296Z" fill="url(#b)" filter="url(#p)"/>
<path d="M36 507L506 595Q540 601 574 595L1044 507" fill=none stroke="#4a4d66" stroke-width=2 />
</svg>
<h1>What if hiring focused<br>on what candidates can<br><em>actually do,</em> rather than<br>what their CV says?</h1>
<div class=q>“AI would outperform humans almost all<br>the time because it’s judging <b>the actual work</b><br>instead of guessing from a CV.”</div>
<img class=pic src="vikas.webp"><div class=who><p>Vikas Aditya</p><span>CEO, HackerEarth</span></div><img class=logo src="../Logo-Light.svg">`;
(async()=>{const h=path.join(__dirname,'e.html');fs.writeFileSync(h,html);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(__dirname,'forbes-feature-envelope.png')});await b.close();fs.unlinkSync(h)})();
